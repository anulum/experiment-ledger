# SPDX-License-Identifier: AGPL-3.0-or-later
# Commercial license available
# © Concepts 1996–2026 Miroslav Šotek. All rights reserved.
# © Code 2020–2026 Miroslav Šotek. All rights reserved.
# ORCID: 0009-0009-3560-0851
# Contact: www.anulum.li | protoscience@anulum.li
# EXPERIMENT-LEDGER — repository identity and validation foundation

"""Exercise real workflow inputs and refusal reports through the public CLI."""

import json
import os
import re
import subprocess
import sys
from pathlib import Path
from typing import cast

import pytest

from ledger_validation.inputs import Json

from .provenance_support import CHILD_SECONDS

SOURCE = Path(__file__).resolve().parents[1]
WORKFLOWS = SOURCE / ".github/workflows"


def _invoke(root: Path, *arguments: str) -> subprocess.CompletedProcess[str]:
    environment = dict(os.environ)
    environment.setdefault("COVERAGE_FILE", str(SOURCE / ".tool-cache/coverage/data"))
    return subprocess.run(
        [
            sys.executable,
            "-m",
            "coverage",
            "run",
            "--parallel-mode",
            "--branch",
            "--source=" + str(SOURCE / "tools") + "," + str(SOURCE / "tests"),
            str(SOURCE / "tools/check_workflow_policy.py"),
            "--root",
            str(root),
            *arguments,
        ],
        cwd=root,
        env=environment,
        capture_output=True,
        text=True,
        timeout=CHILD_SECONDS,
    )


def _report(root: Path, expected: int) -> dict[str, Json]:
    process = _invoke(root, "--json")
    assert process.returncode == expected, (process.stdout, process.stderr)
    assert not process.stderr
    result = cast(dict[str, Json], json.loads(process.stdout))
    assert result["check"] == "workflow_policy"
    assert result["scope"] == "local_scaffold_workflows"
    assert result["exit_code"] == expected
    assert result["status"] == {0: "passed", 2: "refused", 3: "unavailable"}[expected]
    return result


@pytest.fixture
def root(tmp_path: Path) -> Path:
    """Copy the complete actual workflow cohort into owned Samsung scratch.

    Parameters
    ----------
    tmp_path : Path
        Test-owned directory supplied by pytest.

    Returns
    -------
    Path
        Isolated repository inputs with all original workflow bytes.
    """
    directory = tmp_path / ".github/workflows"
    directory.mkdir(parents=True)
    for path in WORKFLOWS.iterdir():
        (directory / path.name).write_bytes(path.read_bytes())
    return tmp_path


def test_complete_actual_graph_is_read_only(root: Path) -> None:
    """All seven authored workflow graphs qualify without rewriting their inputs."""
    before = {path.name: path.read_bytes() for path in (root / ".github/workflows").iterdir()}
    assert _report(root, 0)["findings"] == []
    assert before == {
        path.name: path.read_bytes() for path in (root / ".github/workflows").iterdir()
    }


@pytest.mark.parametrize(
    ("file", "old", "new"),
    [
        ("ci", "  push:\n", "  push:\n    paths: ['tools/**']\n"),
        ("ci", "  pull_request:\n", "  pull_request_target:\n"),
        ("ci", "  workflow_dispatch:\n", ""),
        ("ci", "contents: read", "contents: write"),
        ("ci", "permissions:\n", "permissions:\n  id-token: write\n"),
        ("ci", "    timeout-minutes: 20\n", ""),
        ("ci", "timeout-minutes: 20", "timeout-minutes: 0"),
        ("ci", "timeout-minutes: 20", "timeout-minutes: 1440"),
        ("ci", "ubuntu-24.04", "self-hosted"),
        ("ci", "jobs:\n", "jobs:\n  unknown-job: {}\n"),
        ("ci", "jobs:\n", "jobs:\n  name: {}\n"),
        ("ci", "contents: read", "contents: read\n  name: write"),
        ("ci", "    steps:\n", "    continue-on-error: true\n    steps:\n"),
        ("ci", "make ci", "make docs"),
        ("ci", 'test "$VALIDATION_RESULT" = success', 'echo "$VALIDATION_RESULT"'),
        ("ci", "${{ always() }}", "${{ success() }}"),
        ("ci", "needs: [validation]", "needs: []"),
        ("ci", "persist-credentials: false", "persist-credentials: true"),
        ("ci", "3d3c42e5aac5ba805825da76410c181273ba90b1", "v6"),
        ("ci", "python-version: '3.13.18'", "python-version: '3.13'"),
        ("ci", "--only uv --download", "--only actionlint --download"),
        ("ci", "--require-hashes ", ""),
        ("ci", "--build-constraints requirements-dev.txt ", ""),
        ("ci", "make ci", "curl https://example.invalid/install | sh"),
        ("codeql", "languages: python", "languages: rust"),
        ("codeql", "upload: never", "upload: always"),
        ("codeql", "upload-database: false", "upload-database: true"),
        (
            "codeql",
            "tools: .tool-cache/codeql/codeql-bundle-python-linux64.tar.zst",
            "tools: nightly",
        ),
        ("scorecard", "INPUT_PUBLISH_RESULTS: 'false'", "INPUT_PUBLISH_RESULTS: 'true'"),
        (
            "scorecard",
            "@sha256:7a62770a1e88f3bcaed20cbf9a57206c6531eb77653e415ca3c3c6e8d140877b",
            ":v2.4.3",
        ),
        ("scorecard", "INPUT_RESULTS_FORMAT: json", "INPUT_RESULTS_FORMAT: sarif"),
        ("scorecard", "INPUT_FILE_MODE: archive", "INPUT_FILE_MODE: git"),
        ("scorecard", "${{ github.event_name == 'pull_request' ||", "${{ false ||"),
        ("ci", "UV_LINK_MODE: hardlink", "UV_LINK_MODE: copy"),
        ("ci", "--link-mode hardlink", "--link-mode copy"),
        (
            "ci",
            "UV_CACHE_DIR: ${{ github.workspace }}/.tool-cache/uv",
            "UV_CACHE_DIR: /tmp/uv",
        ),
        ("ci", "tools/bootstrap_native_tools.py", "tools/unverified_installer.py"),
        ("ci", "--only uv --download", "--only uv"),
        ("ci", ".tool-cache/native/uv/uv venv", "uv venv"),
        ("ci", ".tool-cache/native/uv/uv pip sync", "uv pip sync"),
        ("ci", "--no-python-downloads ", ""),
        (
            "codeql",
            "tools: .tool-cache/codeql/codeql-bundle-python-linux64.tar.zst",
            "tools: linked",
        ),
        (
            "codeql",
            "b64de518545115d428d2acce0f500bf9e34e29f29f92c782863cce59e4f290e8",
            "0000000000000000000000000000000000000000000000000000000000000000",
        ),
        ("codeql", "--proto-redir '=https'", "--proto-redir '=all'"),
        ("codeql", "--retry-connrefused ", ""),
        ("codeql", "--retry-max-time 180", "--retry-max-time 1800"),
        (
            "codeql",
            "test ! -L .tool-cache/codeql/codeql-bundle-python-linux64.tar.zst",
            "test -e .tool-cache/codeql/codeql-bundle-python-linux64.tar.zst",
        ),
        ("sbom", "requirements requirements-dev.txt", "requirements requirements.txt"),
        ("sbom", "--output-reproducible ", ""),
        ("sbom", "--validate ", "--no-validate "),
        ("sbom", "env -u SOURCE_DATE_EPOCH ", ""),
        ("docs", "make docs", "mkdocs gh-deploy"),
        ("pre-commit", "--all-files", "--files README.md"),
        ("security-audit", "make source-audit", "echo skipped"),
    ],
)
def test_changed_execution_contracts_refuse(root: Path, file: str, old: str, new: str) -> None:
    """Policy drift cannot omit coverage, activate writes or change trusted executables."""
    path = root / (".github/workflows/" + file + ".yml")
    original = path.read_text()
    assert old in original
    path.write_text(original.replace(old, new))
    assert _report(root, 2)["findings"] == [
        {"code": "workflow_policy_mismatch", "location": ".github/workflows/" + file + ".yml"}
    ]


@pytest.mark.parametrize(
    "raw",
    [
        b"[",
        b"\xff",
        b"",
        b"jobs: {}\njobs: {}\n",
        b"? [complex, key]\n: value\n",
        b"jobs: &jobs\n  cyclic: *jobs\n",
    ],
)
def test_malformed_and_ambiguous_yaml_refuses(root: Path, raw: bytes) -> None:
    """Actual parser failures and ambiguous graphs cannot qualify as workflows."""
    (root / ".github/workflows/ci.yml").write_bytes(raw)
    assert _report(root, 2)["findings"] == [
        {"code": "workflow_yaml_invalid", "location": ".github/workflows/ci.yml"}
    ]


def test_non_mapping_workflow_refuses(root: Path) -> None:
    """A valid YAML scalar still fails the required workflow object contract."""
    (root / ".github/workflows/ci.yml").write_text("not-a-workflow\n")
    assert _report(root, 2)["findings"]


def test_missing_workflow_is_unavailable(root: Path) -> None:
    """Removing an owning workflow cannot result in a smaller passing denominator."""
    (root / ".github/workflows/docs.yml").unlink()
    assert _report(root, 3)["findings"]


def test_absent_workflow_directory_is_unavailable(tmp_path: Path) -> None:
    """An empty scaffold cannot pass the complete required workflow inventory."""
    assert _report(tmp_path, 3)["findings"]


def test_unknown_workflow_refuses(root: Path) -> None:
    """Additional unclassified execution surfaces are refused before qualification."""
    (root / ".github/workflows/publish.yml").write_text("jobs: {}\n")
    assert _report(root, 2)["findings"]


def test_unreadable_workflow_is_unavailable(root: Path) -> None:
    """A directory in place of a workflow is an unavailable required file."""
    path = root / ".github/workflows/ci.yml"
    path.unlink()
    path.mkdir()
    assert _report(root, 3)["findings"]


@pytest.mark.parametrize("extra", [0, 1])
def test_original_workflow_byte_limit(root: Path, extra: int) -> None:
    """A complete workflow fits at its byte limit and refuses one original byte more."""
    path = root / ".github/workflows/ci.yml"
    original = path.read_bytes()
    path.write_bytes(original + b"#" + b" " * (65535 + extra - len(original)))
    assert _report(root, 2 if extra else 0)["findings"] == (
        [{"code": "input_too_large", "location": ".github/workflows/ci.yml"}] if extra else []
    )


def test_help_arguments_and_human_reports(root: Path) -> None:
    """The public command retains fixed argument errors, help and text reporting."""
    help_result = _invoke(root, "--help")
    assert help_result.returncode == 0 and "--root" in help_result.stdout
    invalid = _invoke(root, "--unexpected-value")
    assert invalid.returncode == 4 and "unexpected-value" not in invalid.stderr
    human = _invoke(root)
    assert human.returncode == 0 and human.stdout == "workflow_policy: passed\n"


def test_only_the_docs_pages_job_publishes(root: Path) -> None:
    """The reviewed cohort passes, and only docs.yml grants Pages and identity-token writes."""
    assert _report(root, 0)["findings"] == []
    writers = {
        path.name
        for path in (root / ".github/workflows").iterdir()
        if re.search(r"(?m)^\s+(pages|id-token|contents): write", path.read_text())
    }
    assert writers == {"docs.yml"}
    docs = (root / ".github/workflows/docs.yml").read_text()
    assert docs.count("pages: write") == docs.count("id-token: write") == 1


@pytest.mark.parametrize(
    ("old", "new"),
    [
        ("      pages: write", "      pages: write\n      contents: write"),
        ("      id-token: write", "      id-token: write\n      actions: write"),
        ("name: github-pages", "name: production"),
        ("github.event_name == 'push' && ", ""),
        ("      - documentation\n", "      - unknown\n"),
        ("timeout-minutes: 10", "timeout-minutes: 600"),
        ("ubuntu-24.04\n    timeout-minutes: 10", "self-hosted\n    timeout-minutes: 10"),
        ("deploy-pages@368f82528645a54fb793d4d04e342629a3f51346", "deploy-pages@v5"),
        ("retention-days: '7'", "retention-days: '90'"),
        ("path: .tool-cache/documentation", "path: ."),
        (
            "        id: deployment\n",
            "        id: deployment\n        with:\n          token: replacement\n",
        ),
    ],
)
def test_pages_deployment_contract_refuses_drift(root: Path, old: str, new: str) -> None:
    """A changed permission, environment, condition, dependency, runner, pin or input is refused."""
    assert _report(root, 0)["findings"] == []
    path = root / ".github/workflows/docs.yml"
    original = path.read_text()
    assert original.count(old) == 1
    path.write_text(original.replace(old, new))
    assert _report(root, 2)["findings"] == [
        {"code": "workflow_policy_mismatch", "location": ".github/workflows/docs.yml"}
    ]


def test_pages_job_cannot_move_to_another_workflow(root: Path) -> None:
    """The deployment job belongs to the documentation workflow only."""
    assert _report(root, 0)["findings"] == []
    docs = (root / ".github/workflows/docs.yml").read_text()
    pages = docs[docs.index("  pages:\n") :]
    ci = root / ".github/workflows/ci.yml"
    ci.write_text(ci.read_text() + pages)
    assert _report(root, 2)["findings"] == [
        {"code": "workflow_policy_mismatch", "location": ".github/workflows/ci.yml"}
    ]


def test_pages_upload_reads_the_rendered_documentation() -> None:
    """The Pages upload reads the directory the documentation check renders the site into."""
    renderer = (SOURCE / "tools/ledger_validation/documentation.py").read_text()
    rendered = re.search(r'root / "(\.tool-cache/[a-z]+)"', renderer)
    assert rendered is not None
    docs = (WORKFLOWS / "docs.yml").read_text()
    assert re.findall(r"(?m)^ +path: (\S+)$", docs) == [rendered.group(1)]
