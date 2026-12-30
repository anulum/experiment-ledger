# SPDX-License-Identifier: AGPL-3.0-or-later
# Commercial license available
# © Concepts 1996–2026 Miroslav Šotek. All rights reserved.
# © Code 2020–2026 Miroslav Šotek. All rights reserved.
# ORCID: 0009-0009-3560-0851
# Contact: www.anulum.li | protoscience@anulum.li
# EXPERIMENT-LEDGER — repository identity and validation foundation

"""Qualify real selected native originals, cache refusals and explicit HTTPS bootstrap."""

import hashlib
import json
import os
import socket
import subprocess
import sys
import time
import urllib.error
from collections.abc import Iterator
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
from typing import cast

import pytest

from ledger_validation.inputs import CheckFailure, Json
from ledger_validation.native_tools import (
    NATIVE_SOURCES,
    NativeSource,
    ensure_tool,
    retrieve,
    unpack_archive,
    verify_binary,
)

from .provenance_support import CHILD_SECONDS, SOURCE


def _invoke(root: Path, *arguments: str, unavailable_proxy: bool = False) -> dict[str, Json]:
    environment = dict(os.environ)
    if unavailable_proxy:
        environment.update(
            HTTPS_PROXY="http://127.0.0.1:1",
            NO_PROXY="",
            https_proxy="http://127.0.0.1:1",
            no_proxy="",
        )
    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "coverage",
            "run",
            "--parallel-mode",
            "--branch",
            "--source=" + str(SOURCE / "tools") + "," + str(SOURCE / "tests"),
            str(SOURCE / "tools/bootstrap_native_tools.py"),
            "--root",
            str(root),
            "--json",
            *arguments,
        ],
        cwd=SOURCE,
        env=environment,
        capture_output=True,
        text=True,
        timeout=CHILD_SECONDS,
    )
    assert not result.stderr, result.stderr
    report = cast(dict[str, Json], json.loads(result.stdout))
    assert report["exit_code"] == result.returncode
    assert report["status"] == {0: "passed", 2: "refused", 3: "unavailable"}[result.returncode]
    assert report["scope"] == "local_scaffold_native_tools"
    return report


@pytest.fixture(scope="module")
def archives() -> dict[str, bytes]:
    """Retrieve and verify each exact official original once for public archive API cases.

    Returns
    -------
    dict[str, bytes]
        Complete original release archives, independently verified before use.
    """
    originals = {}
    for name, source in NATIVE_SOURCES.items():
        raw = retrieve(source)
        verify_binary(name, unpack_archive(name, raw))
        originals[name] = raw
    return originals


@pytest.mark.parametrize("name", ["actionlint", "gitleaks", "shellcheck", "uv"])
def test_selected_original_archive_and_binary_identities(
    archives: dict[str, bytes], name: str
) -> None:
    """Each actual official archive yields exactly the already qualified native executable."""
    raw = unpack_archive(name, archives[name])
    assert raw == (SOURCE / f".tool-cache/native/{name}/{name}").read_bytes()


@pytest.mark.parametrize("name", ["actionlint", "uv"])
@pytest.mark.parametrize("change", ["length", "digest"])
def test_changed_actual_archive_refuses_before_parsing(
    archives: dict[str, bytes], change: str, name: str
) -> None:
    """Truncation and equal-length alteration of the original cannot enter the archive parser."""
    raw = archives[name]
    changed = raw[:-1] if change == "length" else bytes([raw[0] ^ 1]) + raw[1:]
    with pytest.raises(CheckFailure) as error:
        unpack_archive(name, changed)
    assert error.value.code == "native_archive_mismatch"


@pytest.mark.parametrize("name", ["actionlint", "uv"])
@pytest.mark.parametrize("change", ["length", "digest"])
def test_changed_actual_binary_refuses(change: str, name: str) -> None:
    """Actual executable length and byte identity are both mandatory."""
    raw = (SOURCE / f".tool-cache/native/{name}/{name}").read_bytes()
    changed = raw[:-1] if change == "length" else bytes([raw[0] ^ 1]) + raw[1:]
    with pytest.raises(CheckFailure) as error:
        verify_binary(name, changed)
    assert error.value.code == "native_source_mismatch"


def test_all_actual_cached_tools_qualify_without_network() -> None:
    """Verification alone accepts all selected original executable bytes without retrieving anything."""
    assert _invoke(SOURCE)["findings"] == []


def test_missing_cache_requires_explicit_download(tmp_path: Path) -> None:
    """Default verification cannot implicitly fetch a missing native dependency."""
    report = _invoke(tmp_path)
    assert report["exit_code"] == 3 and not (tmp_path / ".tool-cache").exists()


def test_actual_https_bootstrap_and_repeat_verification(tmp_path: Path) -> None:
    """Explicitly download all selected originals, then verify and execute native version help."""
    assert _invoke(tmp_path, "--download")["findings"] == []
    assert _invoke(tmp_path)["findings"] == []
    for name in NATIVE_SOURCES:
        path = tmp_path / f".tool-cache/native/{name}/{name}"
        assert path.read_bytes() == (SOURCE / f".tool-cache/native/{name}/{name}").read_bytes()
        result = subprocess.run(
            [str(path), "--version"], capture_output=True, timeout=CHILD_SECONDS
        )
        assert result.returncode == 0 and result.stdout
        assert list(path.parent.iterdir()) == [path]


@pytest.mark.parametrize("state", ["wrong-bytes", "nonexecutable", "directory", "symlink"])
def test_existing_invalid_destination_is_never_overwritten(tmp_path: Path, state: str) -> None:
    """Explicit download permission cannot replace an operator's invalid existing input."""
    path = tmp_path / ".tool-cache/native/actionlint/actionlint"
    path.parent.mkdir(parents=True)
    if state == "directory":
        path.mkdir()
    elif state == "symlink":
        path.symlink_to(SOURCE / ".tool-cache/native/actionlint/actionlint")
    else:
        path.write_bytes(
            b"unselected bytes"
            if state == "wrong-bytes"
            else (SOURCE / ".tool-cache/native/actionlint/actionlint").read_bytes()
        )
    report = _invoke(tmp_path, "--only", "actionlint", "--download")
    assert report["exit_code"] in (2, 3) and report["findings"]
    if state == "wrong-bytes":
        assert path.read_bytes() == b"unselected bytes"
    elif state == "nonexecutable":
        assert report["findings"] == [{"code": "native_not_executable", "location": "actionlint"}]


def test_escaping_cache_is_refused(tmp_path: Path) -> None:
    """The bootstrap cannot follow an actual cache symlink outside its repository."""
    root = tmp_path / "repository"
    root.mkdir()
    outside = tmp_path / "outside"
    outside.mkdir()
    (root / ".tool-cache").symlink_to(outside, target_is_directory=True)
    report = _invoke(root, "--download")
    assert report["exit_code"] == 2 and list(outside.iterdir()) == []


def test_unavailable_cache_type_is_unavailable(tmp_path: Path) -> None:
    """A file blocking the native cache prevents download and remains intact."""
    (tmp_path / ".tool-cache").write_bytes(b"retained invalid cache")
    assert _invoke(tmp_path, "--download")["exit_code"] == 3
    assert (tmp_path / ".tool-cache").read_bytes() == b"retained invalid cache"


def test_actual_unavailable_https_proxy_cannot_produce_tool_bytes(tmp_path: Path) -> None:
    """A real refused HTTPS connection yields unavailable with no partial native file."""
    report = _invoke(tmp_path, "--download", "--only", "actionlint", unavailable_proxy=True)
    assert report["exit_code"] == 3
    assert list((tmp_path / ".tool-cache/native/actionlint").iterdir()) == []


CONTENT = b"the complete archive"


@contextmanager
def _server(*statuses: int, port: int = 0) -> Iterator[tuple[NativeSource, list[str]]]:
    """Serve these answers in turn, the last one for good, and list the requested paths."""
    requests: list[str] = []

    class Handler(BaseHTTPRequestHandler):
        """Answer with the next status and send the content only with a 200."""

        def do_GET(self) -> None:
            """Send one answer."""
            status = statuses[min(len(requests), len(statuses) - 1)]
            requests.append(self.path)
            body = CONTENT if status == 200 else b"not the archive"
            self.send_response(status)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, format: str, *args: object) -> None:
            """Keep the test output free of the server's own lines."""

    server = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    thread = Thread(target=server.serve_forever)
    thread.start()
    try:
        yield _local(server.server_port), requests
    finally:
        server.shutdown()
        thread.join()
        server.server_close()


def _local(port: int) -> NativeSource:
    """Describe the file of the local server; an archive has no other place in these tests."""
    identity = hashlib.sha256(CONTENT).hexdigest()
    size = len(CONTENT)
    return NativeSource(f"http://127.0.0.1:{port}/file", size, identity, size, identity, "file")


def test_a_download_outlasts_a_server_that_is_unavailable_twice() -> None:
    """Repeat the request after two answers with 503 and return the complete file only."""
    with _server(503, 503, 200) as (source, requests):
        assert retrieve(source) == CONTENT
    assert len(requests) == 3


def test_a_download_outlasts_a_refused_connection() -> None:
    """Ask again while nothing listens on the port, and return the file once the server is there."""
    started = time.monotonic()
    with socket.socket() as held, ThreadPoolExecutor(1) as pool:
        held.bind(("127.0.0.1", 0))
        port = held.getsockname()[1]
        result = pool.submit(retrieve, _local(port))
        time.sleep(0.5)
        held.close()
        with _server(200, port=port) as (_, requests):
            assert result.result() == CONTENT
    assert len(requests) == 1
    assert time.monotonic() - started >= 1  # the pause that follows a refused first attempt


def test_a_download_outlasts_a_lost_connection() -> None:
    """Ask again after a server that took the connection and closed it without an answer."""
    with ThreadPoolExecutor(1) as pool:
        with socket.create_server(("127.0.0.1", 0)) as first:
            first.settimeout(CHILD_SECONDS)
            port = first.getsockname()[1]
            result = pool.submit(retrieve, _local(port))
            first.accept()[0].close()
        with _server(200, port=port) as (_, requests):
            assert result.result() == CONTENT
    assert len(requests) == 1


def test_a_download_of_a_missing_file_fails_at_once() -> None:
    """Ask once for a file that the server does not have."""
    with _server(404) as (source, requests), pytest.raises(urllib.error.HTTPError) as refused:
        retrieve(source)
    assert refused.value.code == 404
    assert len(requests) == 1


def test_a_download_reads_one_byte_beyond_the_selected_length() -> None:
    """A longer file comes back longer than its description, so its identity check refuses it."""
    with _server(200) as (source, _):
        assert retrieve(source._replace(archive_bytes=3)) == CONTENT[:4]


def test_public_api_rejects_unclassified_tools(tmp_path: Path) -> None:
    """The public implementation cannot bootstrap an arbitrary caller-selected tool URL."""
    with pytest.raises(KeyError):
        ensure_tool(tmp_path, "unknown", download=True)


def test_help_arguments_and_human_report() -> None:
    """The actual public command supplies help, fixed argument refusal and human status."""
    command = [sys.executable, str(SOURCE / "tools/bootstrap_native_tools.py")]
    assert (
        subprocess.run([*command, "--help"], capture_output=True, timeout=CHILD_SECONDS).returncode
        == 0
    )
    assert (
        subprocess.run(
            [*command, "--only", "unknown"], capture_output=True, timeout=CHILD_SECONDS
        ).returncode
        == 4
    )
    result = subprocess.run(
        [*command, "--root", str(SOURCE)], capture_output=True, timeout=CHILD_SECONDS
    )
    assert result.returncode == 0 and result.stdout == b"native_tools: passed\n"


def test_actual_make_bootstrap_target_retains_native_success() -> None:
    """The real Make target reaches the bootstrap with all selected cached originals."""
    result = subprocess.run(
        ["make", "--no-print-directory", "native-tools"],
        cwd=SOURCE,
        capture_output=True,
        text=True,
        timeout=CHILD_SECONDS,
    )
    assert result.returncode == 0 and not result.stderr
    assert json.loads(result.stdout.splitlines()[-1])["status"] == "passed"


def test_first_installer_bootstrap_uses_only_the_standard_library(tmp_path: Path) -> None:
    """The first real uv download verifies bytes with site packages disabled, before execution."""
    environment = dict(os.environ)
    environment.pop("PYTHONPATH", None)
    result = subprocess.run(
        [
            sys.executable,
            "-S",
            str(SOURCE / "tools/bootstrap_native_tools.py"),
            "--root",
            str(tmp_path),
            "--only",
            "uv",
            "--download",
            "--json",
        ],
        cwd=SOURCE,
        env=environment,
        capture_output=True,
        timeout=CHILD_SECONDS,
    )
    assert result.returncode == 0 and not result.stderr, result.stderr
    assert json.loads(result.stdout)["findings"] == []
    installer = tmp_path / ".tool-cache/native/uv/uv"
    assert installer.read_bytes() == (SOURCE / ".tool-cache/native/uv/uv").read_bytes()
    version = subprocess.run(
        [str(installer), "--version"], capture_output=True, timeout=CHILD_SECONDS
    )
    assert version.returncode == 0 and version.stdout.startswith(b"uv 0.14.0")
