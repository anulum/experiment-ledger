# SPDX-License-Identifier: AGPL-3.0-or-later
# Commercial license available
# © Concepts 1996–2026 Miroslav Šotek. All rights reserved.
# © Code 2020–2026 Miroslav Šotek. All rights reserved.
# ORCID: 0009-0009-3560-0851
# Contact: www.anulum.li | protoscience@anulum.li
# EXPERIMENT-LEDGER — repository identity and validation foundation

"""Check the closed initial workflow graph and its read-only execution contracts."""

from pathlib import Path
from typing import cast

import yaml
from yaml.nodes import MappingNode, Node, ScalarNode, SequenceNode

from .inputs import CheckFailure, Json, read_bytes

type Yaml = str | list[Yaml] | dict[str, Yaml]

CHECKOUT = "actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1"
PYTHON = "actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0"
CODEQL = "github/codeql-action/{}@536ab0cf61cdc964bbc218ac93b5274e7c297b2c"
CODEQL_ARCHIVE = ".tool-cache/codeql/codeql-bundle-python-linux64.tar.zst"
CODEQL_DOWNLOAD = (
    "mkdir -p .tool-cache/codeql\n"
    "test ! -e .tool-cache/codeql/codeql-bundle-python-linux64.tar.zst\n"
    "test ! -L .tool-cache/codeql/codeql-bundle-python-linux64.tar.zst\n"
    "curl --fail --silent --show-error --location --proto '=https' --proto-redir '=https' --connect-timeout 15 --max-time 120 --retry 2 --retry-connrefused --retry-max-time 180 --max-filesize 111376644 --output .tool-cache/codeql/codeql-bundle-python-linux64.tar.zst https://github.com/github/codeql-action/releases/download/codeql-bundle-v2.27.7/codeql-bundle-python-linux64.tar.zst\n"
    "printf '%s  %s\\n' b64de518545115d428d2acce0f500bf9e34e29f29f92c782863cce59e4f290e8 .tool-cache/codeql/codeql-bundle-python-linux64.tar.zst | sha256sum --check --strict"
)
SCORECARD = (
    "docker://ghcr.io/ossf/scorecard-action@sha256:"
    "7a62770a1e88f3bcaed20cbf9a57206c6531eb77653e415ca3c3c6e8d140877b"
)
SCORECARD_EVENT = (
    "${{ github.event_name == 'pull_request' || "
    "github.ref == format('refs/heads/{0}', github.event.repository.default_branch) }}"
)
DEVELOPMENT_ENVIRONMENT = {
    "UV_LINK_MODE": "hardlink",
    "UV_CACHE_DIR": "${{ github.workspace }}/.tool-cache/uv",
    "PRE_COMMIT_HOME": "${{ github.workspace }}/.tool-cache/pre-commit",
}
BOOTSTRAP = "python -S tools/bootstrap_native_tools.py --root . --only uv --download --json"
INSTALL = (
    "mkdir -p .tool-cache/tmp\n"
    ".tool-cache/native/uv/uv venv --python 3.13.18 --no-python-downloads .venv\n"
    ".tool-cache/native/uv/uv pip sync --python .venv/bin/python --require-hashes "
    "--build-constraints requirements-dev.txt --link-mode hardlink requirements-dev.txt\n"
    "make native-tools"
)
COMMANDS = {
    "ci": ("validation", "make ci"),
    "docs": ("documentation", "make docs"),
    "pre-commit": (
        "hooks",
        ".venv/bin/python -m pre_commit run --all-files --show-diff-on-failure",
    ),
    "sbom": (
        "inventory",
        "mkdir -p .tool-cache/sbom\n"
        "env -u SOURCE_DATE_EPOCH .venv/bin/python -m cyclonedx_py requirements requirements-dev.txt "
        "--output-reproducible --validate --of JSON -o .tool-cache/sbom/development.cdx.json",
    ),
    "security-audit": ("source-audit", "make source-audit"),
}


def _decode(node: Node | None) -> Yaml:
    if isinstance(node, ScalarNode):
        return cast(str, node.value)
    if isinstance(node, SequenceNode):
        return [_decode(child) for child in node.value]
    if isinstance(node, MappingNode):
        result: dict[str, Yaml] = {}
        for key, value in node.value:
            if not isinstance(key, ScalarNode) or key.value in result:
                raise ValueError("Non-scalar or duplicate YAML member")
            result[key.value] = _decode(value)
        return result
    raise ValueError("Missing YAML document")


def _action(uses: str, options: dict[str, Json]) -> dict[str, Json]:
    return {"uses": uses, "with": options}


def _job(steps: list[Json], timeout: str = "20") -> dict[str, Json]:
    return {"runs-on": "ubuntu-24.04", "timeout-minutes": timeout, "steps": steps}


def _expected_jobs(stem: str) -> dict[str, Json]:
    checkout = _action(CHECKOUT, {"persist-credentials": "false"})
    if stem == "codeql":
        return {
            "python-analysis": _job(
                [
                    checkout,
                    {"run": CODEQL_DOWNLOAD},
                    _action(
                        CODEQL.format("init"),
                        {
                            "languages": "python",
                            "build-mode": "none",
                            "tools": CODEQL_ARCHIVE,
                            "ram": "2048",
                            "threads": "1",
                        },
                    ),
                    _action(
                        CODEQL.format("analyze"),
                        {
                            "upload": "never",
                            "upload-database": "false",
                            "output": ".tool-cache/codeql-results",
                        },
                    ),
                ]
            )
        }
    if stem == "scorecard":
        return {
            "scorecard": {
                **_job(
                    [
                        checkout,
                        {"run": "mkdir -p .tool-cache/scorecard"},
                        {
                            "uses": SCORECARD,
                            "env": {
                                "INPUT_RESULTS_FILE": ".tool-cache/scorecard/results.json",
                                "INPUT_RESULTS_FORMAT": "json",
                                "INPUT_PUBLISH_RESULTS": "false",
                                "INPUT_FILE_MODE": "archive",
                                "INPUT_REPO_TOKEN": "${{ github.token }}",
                                "INPUT_INTERNAL_DEFAULT_TOKEN": "${{ github.token }}",
                            },
                        },
                    ],
                    "15",
                ),
                "if": SCORECARD_EVENT,
            }
        }
    job, command = COMMANDS[stem]
    jobs = {
        job: _job(
            [
                checkout,
                _action(PYTHON, {"python-version": "3.13.18"}),
                {"run": BOOTSTRAP},
                {"run": INSTALL},
                {"run": command},
            ]
        )
    }
    jobs[job]["env"] = dict(DEVELOPMENT_ENVIRONMENT)
    if stem == "docs":
        # The read-only documentation job uploads the site it built; the one job that publishes deploys it after
        # that job, for a push to main only.
        # The pins stay inline so that no reviewed source-pattern finding above this point moves.
        upload_pages = "actions/upload-pages-artifact@184611a949513b20f61dfa428290541c8711cfdf"
        deploy_pages = "actions/deploy-pages@368f82528645a54fb793d4d04e342629a3f51346"
        cast(list[Json], jobs[job]["steps"]).append(
            _action(upload_pages, {"path": ".tool-cache/documentation", "retention-days": "7"})
        )
        jobs["pages"] = {
            **_job([{"id": "deployment", "uses": deploy_pages}], "10"),
            "needs": [job],
            "if": "github.event_name == 'push' && github.ref == 'refs/heads/main'",
            "permissions": {"pages": "write", "id-token": "write"},
            "environment": {
                "name": "github-pages",
                "url": "${{ steps.deployment.outputs.page_url }}",
            },
        }
    if stem == "ci":
        jobs["ci-gate"] = {
            **_job(
                [
                    {
                        "env": {"VALIDATION_RESULT": "${{ needs.validation.result }}"},
                        "run": 'test "$VALIDATION_RESULT" = success',
                    }
                ],
                "2",
            ),
            "needs": ["validation"],
            "if": "${{ always() }}",
        }
    return dict(jobs)


def _normalise(value: Yaml, path: tuple[str, ...] = ()) -> Yaml:
    if isinstance(value, dict):
        display_names = (
            not path
            or (len(path) == 2 and path[0] == "jobs")
            or (len(path) == 4 and path[0] == "jobs" and path[2] == "steps")
        )
        return {
            key: _normalise(item, (*path, key))
            for key, item in value.items()
            if key != "name" or not display_names
        }
    if isinstance(value, list):
        return [_normalise(item, (*path, "*")) for item in value]
    return value.removesuffix("\n")


def verify(root: Path) -> None:
    """Verify every initial workflow against the selected source execution policy.

    Parameters
    ----------
    root : Path
        Repository containing all seven maintained workflow definitions.

    Raises
    ------
    CheckFailure
        For unavailable, oversized or malformed input, duplicate YAML members,
        an unknown workflow/job, filtered triggers, altered execution commands,
        changed action/tool pins, write permissions or unbounded jobs.

    Notes
    -----
    This is a closed local-scaffold policy: changing responsibilities requires
    a reviewed policy change. It does not run actions, establish hosted service
    settings or replace native actionlint and zizmor checks.
    """
    directory = root / ".github/workflows"
    required = {*COMMANDS, "codeql", "scorecard"}
    actual = {path.name for path in directory.iterdir()} if directory.is_dir() else set()
    expected = {stem + ".yml" for stem in required}
    if expected - actual:
        raise CheckFailure("workflow_inputs_unavailable", ".github/workflows", unavailable=True)
    if actual - expected:
        raise CheckFailure("workflow_inventory_mismatch", ".github/workflows")
    for stem in sorted(required):
        name = ".github/workflows/" + stem + ".yml"
        raw = read_bytes(root, name, 65536)
        try:
            value = _normalise(_decode(yaml.compose(raw.decode("utf-8"), Loader=yaml.BaseLoader)))
        except (ValueError, RecursionError, yaml.YAMLError) as error:
            raise CheckFailure("workflow_yaml_invalid", name) from error
        wanted: dict[str, Json] = {
            "on": {"push": "", "pull_request": "", "workflow_dispatch": ""},
            "permissions": {"contents": "read"},
            "concurrency": {
                "group": "${{ github.workflow }}-${{ github.ref }}",
                "cancel-in-progress": "true",
            },
            "jobs": _expected_jobs(stem),
        }
        if value != wanted:
            raise CheckFailure("workflow_policy_mismatch", name)
