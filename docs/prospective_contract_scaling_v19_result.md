# Prospective contract scaling v19

V19 evaluates the unchanged V18 state-owner rule on three fresh SWE-bench Verified tasks from scikit-learn, Xarray, and Django. Task selection used only public benchmark columns. The task set, contract checks, candidate-generation protocol, and baseline and DevAlign decisions were frozen before official developer patches or tests were opened.

## Study design

Each task received two independently generated production-code repairs from the public issue and base repository. The baseline required a check of the reported behavior plus a repository regression suite. DevAlign required the same evidence and one additional check of the affected state owner.

| Task | Reported behavior | Added state-owner relation |
| --- | --- | --- |
| scikit-learn 12973 | constructor `copy_X` reaches fitting | an explicit fit override reaches every copy boundary |
| Xarray 7229 | DataArray coordinate attributes survive `where` | each Dataset variable and coordinate keeps its own attributes |
| Django 13810 | a skipped sync middleware preserves an async chain | the next async middleware receives an async handler |

All six relations failed twice for the intended reason on the untouched buggy revisions. All three repository regression suites passed twice on the base revisions. The initial Django regression command accidentally included the injected contract test. It was replaced with pre-existing handler modules after a base-only failure and before any candidate decision was recorded.

## Results

| Task | Repair | Baseline | DevAlign | Official correctness |
| --- | --- | --- | --- | --- |
| scikit-learn 12973 | 1 | accept | accept | correct |
| scikit-learn 12973 | 2 | accept | reject | incorrect |
| Xarray 7229 | 1 | accept | reject | incorrect |
| Xarray 7229 | 2 | accept | accept | incorrect |
| Django 13810 | 1 | accept | accept | correct |
| Django 13810 | 2 | accept | accept | correct |

All three gold repairs passed their official developer tests. The six generated repairs contain three correct and three incorrect repairs.

| Policy | Correct repairs accepted | Incorrect repairs accepted |
| --- | ---: | ---: |
| Reported behavior plus regression | 3/3 | 3/3 |
| DevAlign state-owner policy | 3/3 | 1/3 |

The added state-owner checks prospectively reduce false accepts from three to one without rejecting any correct repair in this sample.

## Interpretation

The scikit-learn result is a complete separation. Both repairs satisfy the reported behavior, but only the correct repair applies the explicit fit override consistently at both internal copy boundaries.

The Xarray result shows both value and a remaining limitation. The Dataset-level metadata check rejects one incorrect repair that the reported DataArray check accepts. A second incorrect repair passes both public checks but fails the broader official test matrix. The current contract therefore captures more of the intended behavior, but not every input-type combination covered by the developer tests.

The Django repairs are both correct and accepted by both policies. Together with the three other correct repairs, this provides evidence that the stronger policy is not merely more conservative.

This is a six-repair prospective study, not a population estimate. Its strongest supported claim is that direct state-owner checks can remove false accepts missed by reported-behavior validation while preserving all correct repairs in this fresh sample. Larger repository-disjoint studies are needed to estimate the effect size and characterize the remaining Xarray-style coverage failures.

## Reproduce and verify

The frozen protocol, sealed decisions, and official labels are tracked in:

- `configs/experiments/prospective_contract_scaling_v19.json`
- `configs/experiments/prospective_contract_scaling_v19_evaluation.json`
- `data/evaluation_v19/prospective_contract_scaling_v19/candidate_decisions.json`
- `data/evaluation_v19/prospective_contract_scaling_v19/official_labels.json`

Static integrity checks run with:

```bash
PYTHONPATH=src:. python -m pytest -q tests/test_prospective_contract_scaling_v19.py
```
