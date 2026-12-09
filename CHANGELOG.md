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

No runtime or release is available.
