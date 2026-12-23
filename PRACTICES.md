<!--
SPDX-License-Identifier: AGPL-3.0-or-later
Commercial license available
© Concepts 1996–2026 Miroslav Šotek. All rights reserved.
© Code 2020–2026 Miroslav Šotek. All rights reserved.
ORCID: 0009-0009-3560-0851
Contact: www.anulum.li | protoscience@anulum.li
EXPERIMENT-LEDGER — repository identity and validation foundation
-->
<!-- tier0v2:hand-written pending-regeneration -->

# Engineering practices

**Repository:** Experiment Ledger. **Written:** 2026-12-08, by hand from measured facts, as the rights holder decided on 2026-12-06
(decision record sha256:6c2bcf36491ad424836860706d2c30f301b1649e7bbd8d1c423e87b103527cf0); it will be replaced by a generated document that reads the configuration and the CI results. Status is `implements`
(the practice runs, with the evidence named) or `planned`, with the condition that brings it in. Repository-level practices
are introduced in waves; practices that need runtime code, a package or a release arrive with them.

| Area | Practice | Status | Evidence |
|---|---|---|---|
| Correctness | Static typing: mypy in strict mode over the tooling and the tests | implements | `make types` (preflight check `strict_types`) |
| Correctness | Linting and formatting: Ruff | implements | `make lint`, `make format-check` |
| Correctness | Tests of every repository control through real entry points | implements | `tests/`, `make test` (in `make ci`) |
| Correctness | Statement and branch coverage gated at 100 % | implements | `make test` (`coverage report --fail-under=100`, branch coverage) |
| Correctness | Mutation testing | planned | with the first runtime code |
| Correctness | Property-based testing | planned | with the first runtime code |
| Correctness | Fuzzing | planned | with the first runtime code that reads external input |
| Correctness | Benchmarks with tracked results | planned | with the first runtime code |
| Security | Code scanning: CodeQL on every push | implements | `.github/workflows/codeql.yml` |
| Security | Static security analysis: Bandit | implements | `make source-patterns` in `make source-audit` (security audit workflow) |
| Security | Secret scanning: Gitleaks | implements | `make credentials` in `make source-audit` (security audit workflow) |
| Security | Dependency advisories: pip-audit over every lock; Dependabot | implements | `make vulnerabilities` in `make source-audit` (security audit workflow), `.github/dependabot.yml` |
| Security | Hash-pinned dependency locks | implements | `requirements-dev.txt` installed with `--require-hashes` |
| Security | Software bill of materials (CycloneDX) | implements | the SBOM workflow (`cyclonedx_py`) |
| Security | Signed releases and build provenance | planned | with the first release |
| Security | Signed commits | planned | when the signing keys are issued |
| Security | Hardened CI runners, OSV vulnerability scanning and dependency review of changes | planned | repository-level; introduced in the current practice waves |
| Security | Published OpenSSF Scorecard results | planned | repository-level; introduced in the current practice waves |
| Reproducibility | Pinned toolchain and locked environments, rebuilt as in CI | implements | `dependency-provenance.json`; every workflow action pinned by commit or digest |
| Reproducibility | Byte-identical rebuilds of distributions | planned | with the first distribution |
| Reproducibility | Reproducible development environment (dev container) | planned | repository-level; introduced in the current practice waves |
| Review and process | Author's review of every change against the written rules before it lands | implements | records kept by the maintainers |
| Review and process | Pre-commit hooks | implements | `.pre-commit-config.yaml` |
| Review and process | Licence and copyright on every file (REUSE) | implements | preflight check `source_licences` |
| Documentation | Documentation site built with link and content checks, published on GitHub Pages | implements | `make docs`; the `pages` job of `.github/workflows/docs.yml` |
| Documentation | Changelog with an `[Unreleased]` section | implements | [CHANGELOG.md](CHANGELOG.md) |
| Documentation | Citation metadata | implements | [CITATION.cff](CITATION.cff) |
| Process | OpenSSF Best Practices criteria | implements | [project 17620](https://www.bestpractices.dev/projects/17620), passing level |
