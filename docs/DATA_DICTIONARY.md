# Data dictionary

## Preference study

- `human_preference_study_v3_public.json` contains deidentified choices and contextual ratings.
- `human_preference_study_v3_analysis.json` contains participant-level predictions, aggregate metrics, and sensitivity analyses.

## Historical and controlled studies

- `external_patch_replay_multi_v1.json` aggregates two fixed public coding-agent submissions.
- `repository_disjoint_controller_v3.json` records policy trajectories for the controlled Requests variants.
- `data/evaluation_v3/mutation_results/` contains the frozen mutation outcomes used by the controlled study.

## Prospective studies

Each prospective directory contains public task packets, generated candidate patches, validation checks, pre-label decisions, official labels, and a result summary when available.

- `evaluation_v19/prospective_contract_scaling_v19` is the state-owner study.
- `evaluation_v23/final_confirmatory_v23` is the mixed-portfolio study.
- `evaluation_v24/prospective_contract_grounding_v24` is the contract-gate stress test.

The version labels identify frozen experiment configurations. The paper uses descriptive study names in its main text.
