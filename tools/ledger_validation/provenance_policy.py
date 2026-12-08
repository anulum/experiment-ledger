# SPDX-License-Identifier: AGPL-3.0-or-later
# Commercial license available
# © Concepts 1996–2026 Miroslav Šotek. All rights reserved.
# © Code 2020–2026 Miroslav Šotek. All rights reserved.
# ORCID: 0009-0009-3560-0851
# Contact: www.anulum.li | protoscience@anulum.li
# EXPERIMENT-LEDGER — repository identity and validation foundation

"""Selected original licence, asset and project notice identities."""

HEADER = [
    "SPDX-" + "License-Identifier: AGPL-3.0-or-later",
    "Commercial license available",
    "© Concepts 1996–2026 Miroslav Šotek. All rights reserved.",
    "© Code 2020–2026 Miroslav Šotek. All rights reserved.",
    "ORCID: 0009-0009-3560-0851",
    "Contact: www.anulum.li | protoscience@anulum.li",
    "EXPERIMENT-LEDGER — repository identity and validation foundation",
]
SIDECAR = (
    "\n".join(
        [
            *HEADER,
            "SPDX-"
            + "FileCopyrightText: 1996-2026 Miroslav Šotek <protoscience@anulum.li> (concepts)",
            "SPDX-" + "FileCopyrightText: 2020-2026 Miroslav Šotek <protoscience@anulum.li> (code)",
        ]
    )
    + "\n"
).encode("utf-8")

LICENCE_SHA256 = "d8a6cc31abc16b6748c7a21f21611f5a1ec33f67d22ca23d7da1c19b95496bee"
REUSE_SHA256 = "b86c7e5b17e4f462b0cfa4a064dd8e8118f4f865744b13524e3922c5f53887f7"
BINARY_SOURCES = {
    "docs/assets/anulum_logo_company.jpg": "d98a731a2b4b3b8880979d2e2f2c5cb722cc45d3f75b988e81c301902c7d1143",
    "docs/assets/anulum_logo.png": "fe4b3b24226e87045d4aac09284f30ee8a83bd95f9af0509272a063e284067d3",
    "docs/assets/fortis_studio_logo.jpg": "844c5d764c8ad0a030e8f7b83c7e878bb4ebec42ea6e40223f65f344769568c0",
    "LICENSES/LicenseRef-Owner-Supplied-Emblem.txt": "8b48186fbe7642ede80da256e7e52ee07470835921d27084035c1d7bf609b85e",
    "docs/assets/brand/PROTOSCIENCE.svg": "4e9ce3e8daad06abfd40adaacf6cc1eb0fb9d5de54ce870f6811716f6cba4763",
    "docs/assets/brand/PROTOSCIENCE_transparent.png": "30f0222e291d0d5fb141b181615ce74253101a41618358bb174e1ea575c62ed5",
    "docs/assets/brand/SC-NCS_emblem_black.svg": "c48710c41eb3fd6fb08349c24a24676edd172063aab7076d8f10c8bbd054c2cc",
    "docs/assets/brand/SC-NCS_emblem_black_2048.png": "93f9a33046a4945f93a34bb9ce2e6a25ef4c921b29935eea3b813c66c8a3c732",
    "docs/assets/brand/SC-NCS_emblem_white.svg": "2d27586071c1d5047c043f19a30382fbb321f02fd139633dd148e6ae88ea6c5b",
    "docs/assets/brand/SC-NCS_emblem_white_2048.png": "1a13e4b1dfcacca0d9e278ed425b5be3dd25f64b3cdadb922b9b00d0b7110e1d",
    "docs/assets/brand/SC-NCS_logo_with_title_black.svg": "d09b6ddb592d9462c6fdaf67635b913169d75c8fe6c29fd930ea481bf1414649",
    "docs/assets/brand/SC-NCS_logo_with_title_black_2048.png": "7738fd4943a899e60952e1d83745cd17b9cc87e2f00019363f7cf04f24e7b157",
    "docs/assets/brand/SC-NCS_logo_with_title_white.svg": "2a99fdebd4631f83e995414e29feddf5e5c16321fd69ae68af7b365c74ad7754",
    "docs/assets/brand/SC-NCS_logo_with_title_white_2048.png": "13bc7ef9f4e8915df05cf431f6561da558b9adf9a80f31f0c37304fe693cfc17",
    "docs/assets/brand/anulum_aaa.svg": "350b0de8ade43bc49fcc36a3970f9fc6bbcc0e4f263f379d660f88e31cb30115",
    "docs/assets/brand/anulum_aaa_transparent.png": "0c0be64d1d1c0d8675cb92a9560fdd9cae9dcd3ec70359b46d1e004d6149ca9a",
    "docs/assets/experiment-ledger_header.png": "b03211a99143549e6a0d478e4a5abe2321b393c758044ad45586cc7da7f93ac8",
    "docs/assets/protoscience_logo.png": "562aba05550a6cd7b346147f04ea6dd0469f3968317d0f6cc4fa1c2de89b3f5e",
    "docs/assets/sc_neurocore_board_protection_records.svg": "1f59bf092dc2ab0da6728d06599f5328e91f63425c3935ff62ce13deba946c54",
    "docs/assets/sc_neurocore_capability_proof_matrix.svg": "cca61c36600f7325ae9cd5231a93c662616b96b29fadb1765c502b3463625ca3",
    "docs/assets/sc_neurocore_circuit_platform_map.svg": "883b5295131b8a12c2645bf8daf01eabc67956e8d5e59842860a4aab3b4cbe77",
    "docs/assets/sc_neurocore_delivery_status_2026.svg": "e91a63fdd1feb2aa2043dfec5207749dd90f53415d71b6a1ae58fd4b58394ea5",
    "docs/assets/sc_neurocore_design_lifecycle.svg": "2d381466d3e98014ee9496fdfd5157b0396d8a14f594af74ecc9d97d783f1790",
    "docs/assets/sc_neurocore_group_map.svg": "d6e969f3ee7900e9590afaa1bec76f2900d57fe4d8acd105111a1e6993c9e108",
    "docs/assets/sc_neurocore_moats_pipeline.svg": "09b562c4f20712f2d31fd35f89760fccfa53560e7d998fa8acfe4256abd4a7c1",
    "docs/assets/sc_neurocore_partner_entry_map.svg": "43eb9593a813d227df508b64c76a299d00f630f80590bfdcc9deea4e91b8e809",
    "docs/assets/sc_neurocore_process_map.svg": "f37378eb71267b0b0b138cc0ac4b78cfc8d1b099f0e03f4a09173f31c1bb983b",
    "docs/assets/sc_neurocore_programme_trajectory.svg": "481f95f4ea67e6976dafbc90a4f08f6417e3335371c566f96fb3dccf6f719074",
    "docs/assets/sc_neurocore_repository_standard.svg": "0c84e50d7bd0fbd7270e1263a6b7a27f7eed698aa29e3f66040011ff2c4c8964",
    "docs/assets/sc_neurocore_roadmap_layers_gates.svg": "557cafec3c7ce0726538b567eaac97e309958725bd6ddbcff2d6f08e76a98cc2",
    "docs/assets/sc_neurocore_studio_evidence.svg": "911bcebe2078f1499f52681f3f1a1cbe1dbb3053c13783a2f9a07fe2edaa727b",
    "docs/assets/sc_neurocore_studio_first_experiment.svg": "f88d96c0cf1138b0e93f2cf12c5b66526f6b29cedda1d51bf01ee36d71d0200d",
    "docs/assets/sc_neurocore_studio_workflow.svg": "2d42c0b3415d6a14fe004f64b07b16df9b0897010b8bd36c3e5202ff89e73b56",
    "docs/assets/sc_neurocore_target_state.svg": "2d1891201c8864152e42e9723120c6e709e588d9ef4f47d2e8d92cbd9774b2d0",
}

BINARY_LENGTHS = {
    "docs/assets/anulum_logo_company.jpg": 718628,
    "docs/assets/anulum_logo.png": 1132189,
    "docs/assets/fortis_studio_logo.jpg": 46715,
    "LICENSES/LicenseRef-Owner-Supplied-Emblem.txt": 705,
    "docs/assets/brand/PROTOSCIENCE.svg": 30569,
    "docs/assets/brand/PROTOSCIENCE_transparent.png": 208451,
    "docs/assets/brand/SC-NCS_emblem_black.svg": 106141,
    "docs/assets/brand/SC-NCS_emblem_black_2048.png": 190870,
    "docs/assets/brand/SC-NCS_emblem_white.svg": 106141,
    "docs/assets/brand/SC-NCS_emblem_white_2048.png": 173956,
    "docs/assets/brand/SC-NCS_logo_with_title_black.svg": 200385,
    "docs/assets/brand/SC-NCS_logo_with_title_black_2048.png": 102119,
    "docs/assets/brand/SC-NCS_logo_with_title_white.svg": 200385,
    "docs/assets/brand/SC-NCS_logo_with_title_white_2048.png": 93831,
    "docs/assets/brand/anulum_aaa.svg": 11880,
    "docs/assets/brand/anulum_aaa_transparent.png": 900022,
    "docs/assets/experiment-ledger_header.png": 81405,
    "docs/assets/protoscience_logo.png": 157289,
    "docs/assets/sc_neurocore_board_protection_records.svg": 6588,
    "docs/assets/sc_neurocore_capability_proof_matrix.svg": 18503,
    "docs/assets/sc_neurocore_circuit_platform_map.svg": 13827,
    "docs/assets/sc_neurocore_delivery_status_2026.svg": 20791,
    "docs/assets/sc_neurocore_design_lifecycle.svg": 9532,
    "docs/assets/sc_neurocore_group_map.svg": 61225,
    "docs/assets/sc_neurocore_moats_pipeline.svg": 21458,
    "docs/assets/sc_neurocore_partner_entry_map.svg": 31783,
    "docs/assets/sc_neurocore_process_map.svg": 36004,
    "docs/assets/sc_neurocore_programme_trajectory.svg": 37316,
    "docs/assets/sc_neurocore_repository_standard.svg": 13745,
    "docs/assets/sc_neurocore_roadmap_layers_gates.svg": 18794,
    "docs/assets/sc_neurocore_studio_evidence.svg": 8148,
    "docs/assets/sc_neurocore_studio_first_experiment.svg": 19113,
    "docs/assets/sc_neurocore_studio_workflow.svg": 8253,
    "docs/assets/sc_neurocore_target_state.svg": 21705,
}
