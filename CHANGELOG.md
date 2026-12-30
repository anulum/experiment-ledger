<!--
SPDX-License-Identifier: AGPL-3.0-or-later
Commercial license available
© Concepts 1996–2026 Miroslav Šotek. All rights reserved.
© Code 2020–2026 Miroslav Šotek. All rights reserved.
ORCID: 0009-0009-3560-0851
Contact: www.anulum.li | protoscience@anulum.li
EXPERIMENT-LEDGER — repository identity and validation foundation
-->

# Changelog

## [Unreleased]

- Establish the Experiment Ledger repository foundation with project-specific governance, planned architecture and empty capability metadata.
- Record the boundary between native Ledger storage and the shared Common verification supplier.
- Refuse conflicting optional JSON ownership declarations while preserving nested component licences.
- Supervise native validation children with owned process groups, finite deadlines and repository-local output spools.
- Verify native tool archives and executable bytes before explicitly bootstrapping missing validation dependencies.
- Expose strict bounded JSON decoding for original in-memory bytes.
- Move virtualenv to 21.14.13 in the development lock, which fixes PYSEC-2026-4402 (GHSA-cx6f-vjhg-g3cc, CVE-2026-115586): its bash activation script could copy an unescaped `--prompt` value into PS1. virtualenv is a transitive development tool only. The source selection records the new wheel, its metadata and licence files and a fresh audit observation of the new lock, and the development provenance is regenerated from it. No other package moves.
- Classify unearned service links in public documentation by their parsed host instead of by substrings. DOI and Shields hosts now match in any letter case, DOI resolver subdomains such as `dx.doi.org` are refused, and a service name that appears only in another host's path no longer refuses a link. The two support badges must use `https` on the Shields host. A link that cannot be parsed is refused as invalid wherever public text is checked, including rendered pages.

- Wire all foundation validators, reviewed native gates, complete profile and workflow execution contracts.
- Verify ShellCheck alongside Actionlint before native workflow analysis.

- Generate schema-validated dependency inventory with reproducible bytes and controlled timestamp inputs.
- Regenerate capability inventory through its owning public command and reject byte drift in metadata checks.
- Bind declared licence and dependency descriptions to the original installed package metadata.
- Regenerate complete development provenance from separately reviewed source identities and original installed bytes, with enforced output drift checks.

- Constrain isolated source-build dependencies with the complete hash lock during development and CI installation.

- Verify the uv installer through the owned native bootstrap before environment creation, dependency installation or compatibility checks.

- Refuse executable roots, languages and build manifests outside the qualified source inventory.

- Verify the selected CodeQL bundle before passing its local archive to the pinned analysis action.

- Exercise native lint, formatting and strict-type failures through the public gate with reviewed configuration and restored source controls.
- The open Dependabot updates are adopted: the development lock moves coverage to 7.17.3, mypy to 2.4.1, pre-commit to 4.7.0, pytest to 9.2.0 and reuse to 6.3.0 and adds ast-serialize 0.13.1. The reviewed source selections and the regenerated dependency receipt record what moved, and every pinned digest follows the changed files.
- Title the archive record "SC NEUROMORPHIC COMPUTING SYSTEMS Experiment Ledger", so it names the group the repository belongs to; only the title changes.
- The development lock moves filelock from 4.2.1 to 4.3.0, which fixes the 30 security advisories pip-audit reports for 4.2.1 (filelock is a development tool dependency). The reviewed source selections and the regenerated dependency receipt record what moved, and every pinned digest follows the changed files.
- The README shows the repository's header image, one badge block (CI, GitHub Sponsors, Buy Me a Coffee, the licence, REUSE, OpenSSF Best Practices), the group map linking `docs/ecosystem.md`, the page the group shares, a Standards section, and the PROTOSCIENCE, ANULUM and Fortis Studio logos at fixed heights; the brand marks are kept in `docs/assets/brand/`. `COMPLIANCE.md` and `PRACTICES.md` state, from measured facts, the standards and practices the repository implements and those planned.
- The brand marks and logos are the shared brand kit's files: their metadata is the house set (title, author, description, copyright, comment) with no tool name, and every repository of every group carries the same bytes. The decoded images are unchanged. The ANULUM logo, the Fortis Studio logo and the ANULUM company logo are owner-supplied marks like the others: `REUSE.toml` places them under `LicenseRef-Owner-Supplied-Emblem` instead of the repository licence, and that licence text names them. Every pinned size and digest follows.
- The source release v0.1.0 is archived on Zenodo. The README shows its DOI (10.5281/zenodo.24989016, all versions), `CITATION.cff` carries the version, the release date and both DOIs, and `COMPLIANCE.md` marks Semantic Versioning as implemented. The documentation policy accepts this one DOI and still refuses every other.
- The open Dependabot updates are adopted: the development lock moves coverage to 7.18.0, markdown to 3.11.4, pyyaml to 6.0.4 and zizmor to 1.33.1. The reviewed source selections and the regenerated dependency receipt record what moved, and every pinned digest follows the changed files.
- The open Dependabot updates are adopted: the development lock moves uv to 0.13.12. The reviewed source selections and the regenerated dependency receipt record what moved, and every pinned digest follows the changed files.
- `codemeta.json` describes the repository in the CodeMeta vocabulary: name, version, DOI, licence, author, repository and keywords, read from `CITATION.cff`, `.zenodo.json` and `repository-domain.json`. A test fails when the files disagree, and the repository policy requires the file and its licence sidecar.
- The documentation is published on GitHub Pages. The read-only documentation job uploads the site it built, and a new `pages` job of `docs.yml`, run after it and only for a push to `main`, deploys it with the pinned `actions/deploy-pages`; it is the only job that holds `pages: write` and `id-token: write`. The workflow policy expects exactly that upload and that job, and refuses any other permission, environment, condition, dependency, runner, action pin or input.
- The Pages upload reads `.tool-cache/documentation`, the directory the documentation check renders the site into, instead of the `site_dir` of `mkdocs.yml`, which the check does not use; a test binds the two paths.
- The open Dependabot updates are adopted: the development lock moves uv to 0.13.13. The reviewed source selections and the regenerated dependency receipt record what moved, and every pinned digest follows the changed files.
- The tests give their child processes 120 seconds, so a busy machine no longer fails them.
- The workflows use checkout 7.0.1, setup-python 7.1.0, upload-pages-artifact 5.0.1, codeql-action 4.39.7 with the CodeQL bundle 2.27.7, and the Scorecard container 2.6.0.
- The development interpreter is CPython 3.13.18, and the shell checks use ShellCheck 0.12.0.
- The dependency chain is up to date: the development lock moves babel to 2.19.0, backrefs to 8.3.3, cachecontrol to 0.15.0, certifi to 2026.11.20, chardet to 7.7.0, charset-normalizer to 3.5.3, click to 8.5.1, cyclonedx-bom to 9.0.2, cyclonedx-python-lib to 11.14.0, distlib to 0.4.5, filelock to 4.7.0, griffelib to 2.5.0, idna to 3.22, iniconfig to 2.3.1, jsonpointer to 3.12, librt to 0.17.0, lxml to 6.2.1, markdown-it-py to 4.4.0, markupsafe to 3.0.4, mkdocs-autorefs to 1.4.5, mkdocs-material to 9.8.3, mkdocstrings to 1.0.8, mkdocstrings-python to 2.0.12, msgpack to 1.2.4, mypy to 2.5.0, mypy-extensions to 1.2.0, nodeenv to 1.12.0, packaging to 26.4, pip to 26.3.1, platformdirs to 4.16.0, pluggy to 1.7.0, py-serializable to 2.2.0, pygments to 2.21.1, pymdown-extensions to 14.0.1, pyparsing to 3.3.4, pytest-xdist to 3.9.0, python-dateutil to 4.0.0, python-discovery to 1.9.15, pyyaml to 6.0.5, rpds-py to 2026.9.1, ruff to 0.17.8, stevedore to 5.10.0, tomli to 2.5.0, tomlkit to 0.15.3, types-jsonschema to 4.26.0.20261220, types-markdown to 3.11.4.20261217, types-pyyaml to 6.0.12.20261220, tzdata to 2026.6, urllib3 to 2.8.1, uv to 0.14.0, virtualenv to 21.19.0 and watchdog to 7.1.1. The reviewed source selections and the regenerated dependency receipt record what moved, and every pinned digest follows the changed files.
- The README, `PRACTICES.md` and `COMPLIANCE.md` state that the author reviews every change; they no longer promise an independent reader.
- The dependency chain is up to date: the development lock moves jsonpointer to 3.13, types-jsonschema to 4.26.0.20261223, types-markdown to 3.11.4.20261223 and types-pyyaml to 6.0.12.20261223. The reviewed source selections and the regenerated dependency receipt record what moved, and every pinned digest follows the changed files.
- The dependency chain is up to date: the development lock moves python-discovery to 1.9.16. The reviewed source selections and the regenerated dependency receipt record what moved, and every pinned digest follows the changed files.
- The dependency chain is up to date: the development lock moves chardet to 7.8.0. The reviewed source selections and the regenerated dependency receipt record what moved, and every pinned digest follows the changed files.
- The page on the validation tooling says that every locked package is selected from its published wheel; it no longer names a source build of REUSE 6.2.0.
- The source check accepts a notice whose end year is any year from 2026 to the current one, in UTC.

No runtime or release is available.
- `repository-domain.json` and its schema no longer have the field `validation_profile`. It named a document that is not published, so no reader could check it. A descriptor that still carries the field is refused.
- The dependency chain is up to date: the development lock moves markdown to 3.11.5, rpds-py to 2026.12.2, types-jsonschema to 4.26.0.20261224 and types-pyyaml to 6.0.12.20261226. The reviewed source selections and the regenerated dependency receipt record what moved, and every pinned digest follows the changed files.
- The licence badge of the README leads to the SPDX page of the licence.
- The dependency chain is up to date: the development lock moves coverage to 7.18.1 and webcolors to 26.12.1. The reviewed source selections and the regenerated dependency receipt record what moved, and every pinned digest follows the changed files.
- The dependency chain is up to date: the development lock moves pymdown-extensions to 14.1. The reviewed source selections and the regenerated dependency receipt record what moved, and every pinned digest follows the changed files.
- `REUSE.toml` says why a path has another licence than the repository, and cites the recorded decision of the rights holder for the marks, the emblem and the logos.
- Downloads of the native tools are repeated up to four times after a lost or refused connection or a passing answer of the server, and the download of the CodeQL bundle after a refused connection too.
- The dependency chain is up to date: the development lock moves python-debian to 1.2.0, types-jsonschema to 4.26.0.20261230, types-markdown to 3.11.5.20261229, types-pyyaml to 6.0.12.20261230 and zizmor to 1.34.0. The reviewed source selections and the regenerated dependency receipt record what moved, and every pinned digest follows the changed files.
