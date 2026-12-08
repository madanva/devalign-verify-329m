# Repository-disjoint v3 confirmatory result

## Claim boundary

V3 is a confirmatory, repository-disjoint case study on Pylint 7080, pytest 7521,
and Requests 5414. Matplotlib remains method-development evidence. This document
does not claim formal correctness, deployed repair-agent error rates, or
population-level controller calibration.

## Information firewall

Cheap symptom gold outcomes were known to the orchestrator before root-cause
planning. Planner and generator inputs remained restricted to signed issue
packets, approved base context, cheap probe sources, and buggy-only feedback.
Admitted diverse and symptom payloads were committed before mutation evaluation.
No probe was modified after mutation outcomes were visible.

## Probe availability

| Task | Symptom | Causal | Bidirectional | Notes |
| --- | --- | --- | --- | --- |
| Pylint 7080 | unavailable | unavailable | unavailable | Cheap probe failed gold/refinement under budget; diverse probes did not reproduce on buggy |
| pytest 7521 | admitted | unavailable | admitted | Causal failed repeated gold admission with the same assertion on buggy and gold |
| Requests 5414 | admitted | admitted | admitted | Only controller-eligible task |

Pytest causal failure class: semantic oracle failure. Both buggy and gold failed
`assert cap.tmpfile.newlines == "\r"`. No mutation-informed repair was applied.

## Mutation sensitivity

Public roles were frozen before generated-probe evaluation.

- Pylint and pytest public probes already kill all five released mutations.
- Requests public probe leaves `mutant_02_B1_8dea8b1b` and `mutant_04_C1_a65543af`
  alive.

After the admitted-portfolio freeze:

| Task | Family | Kill rate | Incremental beyond public |
| --- | --- | --- | --- |
| pytest 7521 | symptom | 5/5 | 0 |
| pytest 7521 | bidirectional | 5/5 | 0 |
| Requests 5414 | symptom | 5/5 | 2 |
| Requests 5414 | causal | 5/5 | 2 |
| Requests 5414 | bidirectional | 5/5 | 2 |

Scientific outcome: on Requests, the cheap symptom probe already recovers both
public survivors. Admitted diverse families match that kill set and do not
outperform symptom evidence on mutation kill rate. That is a valid confirmatory
result and is not obscured.

Machine-readable source: `data/evaluation_v3/mutation_summary.json`.

## Personalized controller case study

Only Requests is controller-eligible. The replay in
`scripts/replay_repository_disjoint_controller_v3.py` compares public-only,
exhaustive, oracle, cost-sensitive, and evidence-seeking policies across admitted
evidence depths under the frozen residual-risk ceiling.

At completion value 5 with public-plus-symptom evidence:

- reported-only accepts the correct patch and both public survivors
- exhaustive and oracle reject all incorrect mutations
- cost-sensitive abstains rather than accept residual risk
- evidence-seeking acquires symptom evidence, completes the correct patch, and
  records no false acceptance

Treat this as a single-task case study, not a population estimate.

Machine-readable source: `data/heldout/repository_disjoint_controller_v3.json`.

## Costs

Approximate normalized Luna generation costs for admitted families:

- Requests symptom: $0.00392236
- Requests causal: $0.00711828
- Requests bidirectional: $0.00954292
- pytest symptom: $0.00750616
- pytest bidirectional: $0.00551552

One Sol planner call per task was used earlier. Total planner spend was about
$0.62147440. No additional planner or generator calls were made after those
budgets were consumed.

## Preference-learning status

The project continues to use the exact finite-grid Bradley-Terry posterior with
active expected-information-gain query selection. V3 reuses those frozen user
posteriors rather than inventing a new learning method. The dedicated
preference-learning suite covers active-versus-random curves, posterior
recovery, held-out prediction, interval coverage, policy recovery, label-count
regret proxies, noise sensitivity, and pooled-versus-personalized comparison.

See `docs/preference_learning_result.md` and
`data/heldout/preference_learning_suite.json`.

## Limitations

- Three confirmatory repositories, one controller-eligible task
- Generated probes are discriminating behavioral checks, not proofs
- Diverse evidence did not beat symptom kill rate on Requests
- Pylint contributes only availability and ceiling evidence
- Residual-risk likelihoods remain a development-set fit reused without refitting

## Reproduction

```bash
python -m pytest -q
python -m ruff check src tests scripts
python scripts/replay_repository_disjoint_controller_v3.py
```
