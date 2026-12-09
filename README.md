<!--
SPDX-License-Identifier: AGPL-3.0-or-later
Commercial license available
© Concepts 1996–2026 Miroslav Šotek. All rights reserved.
© Code 2020–2026 Miroslav Šotek. All rights reserved.
ORCID: 0009-0009-3560-0851
Contact: www.anulum.li | protoscience@anulum.li
EXPERIMENT-LEDGER — repository identity and validation foundation
-->

<p align="center">
  <img src="docs/assets/experiment-ledger_header.png" width="1280" alt="Experiment Ledger: Queryable experiment configurations and evidence lineage">
</p>

# Experiment Ledger

[![Repository validation](https://github.com/anulum/experiment-ledger/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/anulum/experiment-ledger/actions/workflows/ci.yml)
[![Sponsor](https://img.shields.io/badge/Sponsor-GitHub%20Sponsors-ea4aaa?logo=githubsponsors&logoColor=white)](https://github.com/sponsors/anulum)
[![Buy Me a Coffee](https://img.shields.io/badge/Buy%20Me%20a%20Coffee-anulum-ffdd00?logo=buymeacoffee&logoColor=black)](https://buymeacoffee.com/anulum)
[![License: AGPL v3](https://img.shields.io/badge/License-AGPL_v3-blue.svg)](https://www.gnu.org/licenses/agpl-3.0)
[![REUSE status](https://api.reuse.software/badge/github.com/anulum/experiment-ledger)](https://api.reuse.software/info/github.com/anulum/experiment-ledger)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/17620/badge)](https://www.bestpractices.dev/projects/17620)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24989016.svg)](https://doi.org/10.5281/zenodo.24989016)

Experiment Ledger is being developed as a local registry of experiment records and evidence references. Its purpose is to make the code, data, model, configuration and evidence behind a result traceable across tools.

Experiment Ledger is part of the **SC Neuromorphic Computing Systems** group (SC-NEUROMORPHIC-COMPUTING-SYSTEMS). The [group and project map](docs/ecosystem.md), shared by every repository of the group, shows the whole programme and where this repository sits in it.

<p align="center">
  <a href="docs/ecosystem.md"><img src="docs/assets/sc_neurocore_group_map.svg" width="960" alt="Group map of the SC Neuromorphic Computing Systems programme: every repository and where it sits"></a>
</p>

The repository foundation is under construction. [Validation tools](docs/validation-tooling.md) cover metadata, source provenance, workflows, installed dependencies, documentation, native commands and source inventory. Complete foundation acceptance remains in progress. No Ledger runtime, Python distribution, Rust library, hosted service or qualified experiment result is available. Public capabilities, claims and qualified schema inventories are empty.

## Planned boundary

The Ledger will retain original record bytes, immutable evidence references, append receipts and protected chain checkpoints. Evidence artefacts remain with their producers; this repository will index their identities rather than copy their contents or run experiments.

Both Python and Rust are intended to implement transactional storage and consumers of the same embedded SQLite protocol. Common verification belongs to Evidence Manifest Toolkit. Rust will use a narrow binding to that same installed supplier for Common verification while retaining native Ledger storage and domain semantics.

The intended user operations are record submission, querying, lineage, reporting and chain verification. These operations are planned and are not installation or usage instructions.

## Repository material

- [Architecture](ARCHITECTURE.md) describes ownership and data flow.
- [Validation](VALIDATION.md) separates selected checks from unfinished qualification.
- [Contributing](CONTRIBUTING.md) explains the development boundary.
- [Security](SECURITY.md) provides the private reporting route.
- [Roadmap](ROADMAP.md) distinguishes planned implementation from current material.

Development tools are described by the hash-locked development requirements. These dependencies do not constitute runtime dependencies or a released package. No performance, durability, scientific correctness, device support or external reproducibility claim is made.

## Licence and citation

Source is available under [AGPL-3.0-or-later](LICENSE). Commercial licensing enquiries go to protoscience@anulum.li. See [NOTICE](NOTICE.md), [contributors](CONTRIBUTORS.md) and [citation metadata](CITATION.cff).

<!-- standards:start -->
<!-- tier0v2:hand-written pending-regeneration -->
## Standards

**Implements:** REUSE · CycloneDX 1.6 · CFF 1.2.0 · OpenSSF Best Practices (passing)

**Practices:** typed (mypy strict) · tested with 100 % statement and branch coverage · CodeQL · Bandit · Gitleaks · dependency-audited · hash-locked dependencies · independently reviewed. Details in [PRACTICES.md](PRACTICES.md); full statement with evidence in [COMPLIANCE.md](COMPLIANCE.md).
<!-- standards:end -->

<p align="center">
  <a href="https://www.anulum.li">
    <img src="docs/assets/protoscience_logo.png" height="44" alt="PROTOSCIENCE">
  </a>
  <br><br>
  <a href="https://www.anulum.li">
    <img src="docs/assets/brand/anulum_aaa_transparent.png" height="70" alt="ANULUM">
  </a>
  &nbsp;&nbsp;&nbsp;&nbsp;
  <a href="https://www.anulum.li">
    <img src="docs/assets/fortis_studio_logo.jpg" height="70" alt="Fortis Studio">
  </a>
  <br>
  <em>Developed by <a href="https://www.anulum.li">ANULUM</a> / Fortis Studio under PROTOSCIENCE</em>
</p>

## Text and data mining reservation

The rightsholder, Miroslav Šotek (ANULUM), expressly reserves the use of the
works in this repository for text and data mining, including the collection of
this content for, and its use in, training, fine-tuning or evaluating machine
learning and artificial intelligence models, in accordance with Article 4(3) of
Directive (EU) 2019/790 and the national provisions transposing it.

No permission for such use has been granted beyond what the licence in
`LICENSE` grants. This reservation does not change that licence: uses the
licence permits remain permitted on its terms, including its attribution and
share-alike conditions.

Reservation made on 2026-10-19. Requests for permission: contact the
rightsholder through the contact listed in this repository.

This notice was added to this repository on 2026-10-20.
