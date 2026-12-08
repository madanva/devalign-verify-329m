# DevAlign Verify

DevAlign Verify learns how much validation a customer wants, then selects among the checks allowed by the repository's assurance policy. The system treats validation as an evidence-collection decision after a coding agent proposes a repair.

This repository is the focused research release for **DevAlign Verify: Learning Customized Validation Policies for Coding Agents**. It contains deidentified study data, frozen software-evaluation artifacts, analysis code, tests, and the figure-generation pipeline.

## Main findings

- Four contextual choices improved held-out preference prediction for all nine participants in an exploratory study.
- In a prospective six-repair study across three repositories, added behavioral checks reduced incorrect acceptance from 3/3 to 1/3 and retained all three correct repairs.
- In a larger mixed portfolio, the policy removed five incorrect acceptances and rejected one correct repair.
- A final stress test found that public contract support alone was insufficient. Reliable blocking checks also required executable validity and alignment with the evaluation target.

The results support customized evidence collection and identify check admission as the main unresolved systems problem. This release is a research prototype, not an autonomous release gate.

## Reproduce the release

Use Python 3.11 or newer.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt -r requirements-dev.txt
python scripts/reproduce_release.py
```

The final command regenerates the deidentified human-study analysis, validates the reported decision counts, and recreates the report figures in `outputs/figures/`.

## Validate the artifact

```bash
pytest -q
ruff check scripts src tests
```

The focused tests verify the human-study release, the prospective information firewall, candidate and label coverage, and the reported V19 and V23 outcomes. `scripts/verify_release.py` checks every headline number used by the figures.

## Evaluation package

| Study | Released evidence | Role |
| --- | --- | --- |
| Human preference study | Deidentified choices and analysis | Customer fit from limited feedback |
| Historical replay | 19 public coding-agent patches | Breadth and validation-cost tradeoff |
| Controlled Requests study | Frozen incorrect variants and controller output | Prospective mechanism test |
| State-owner study | Six natural repairs across three repositories | Positive fresh-repository test |
| Mixed portfolio | Twelve natural repairs across three repositories | Completion-risk tradeoff |
| Contract gate | Twelve natural repairs across three repositories | Check-admission stress test |

The prospective software studies preserve candidate patches, public evidence, checks, sealed decisions, official labels, and source hashes. Their original study identifiers remain in the artifact for exact reproduction. Local home-directory prefixes in diagnostic output were replaced with neutral placeholders before publication. This change does not affect commands, decisions, labels, or results.

## Repository structure

- `configs/` contains the frozen experiment and evaluation configurations.
- `data/heldout/` contains deidentified preference results and replay summaries.
- `data/external/` contains the public patches used by the historical replay.
- `data/evaluation_v3/` contains the controlled Requests variants.
- `data/evaluation_v19/`, `data/evaluation_v23/`, and `data/evaluation_v24/` contain the prospective software studies.
- `docs/` contains the frozen study protocols and result notes.
- `scripts/` contains analysis, verification, and figure-generation entry points.
- `src/devalign_verify/` contains the released preference and statistics code.
- `tests/` contains focused integrity and result checks.

## Data handling

The human-study release contains participant labels that do not encode recruitment order. It excludes names, contact information, access codes, and private response-storage configuration. Software artifacts contain public repository tasks and generated candidate patches. See `THIRD_PARTY_NOTICES.md` for source and license guidance.

## Reusing the system

The current policy separates customer preferences from assurance requirements. A team or organization can supply the customer profile, while repository rules define the minimum admissible evidence. Production use should add independent fixture validation, explicit target-alignment checks, and human review for consequential decisions.
