# Multi-submission external patch replay

## Result

The extension adds a second official one-attempt SWE-agent submission while preserving the same twelve task ids and local replay environments.

| Source | Executable | Correct | Incorrect | Incorrect public survivors | Incorrect all-local survivors |
| --- | ---: | ---: | ---: | ---: | ---: |
| SWE-agent with GPT-4 1106 | 9 | 1 | 8 | 1 | 1 |
| SWE-agent with Claude 3.5 Sonnet | 10 | 3 | 7 | 1 | 0 |
| Combined | 19 | 4 | 15 | 2 | 1 |

All four correct patches pass the public probe. Two of fifteen incorrect patches also pass it. The incorrect public-survival rate is 13.3 percent, with a descriptive 95 percent Wilson interval from 3.7 to 37.9 percent. The hidden reserved issue test rejects one of those two survivors. The remaining Flask patch passes all three narrow local probes.

The scoped regression passes twelve of fifteen incorrect patches. This confirms that a small nearby regression is usually weak evidence in this task set. The public boundary probe is more discriminating, but it is not sufficient for autonomous acceptance in every case.

Both incorrect public survivors now have controller-visible affected-feature modules. The Flask module runs the existing blueprint test file. The pytest module runs the existing capture test file selected from the modified production component name. Each broad module rejects its external patch and accepts the corresponding gold patch.

| Retrospective method | Correct accepts | False accepts | Mean normalized cost |
| --- | ---: | ---: | ---: |
| Always accept | 4 | 15 | 0.00 |
| Public probe only | 4 | 2 | 1.00 |
| Public then scoped regression | 4 | 2 | 1.32 |
| Public, scoped, then available affected-feature module | 4 | 0 | 2.58 |
| Always abstain | 0 | 0 | 0.00 |

The final row with affected-feature evidence is post hoc. Broad modules exist only for the two observed public survivors. It demonstrates that deeper controller-visible evidence can remove both observed false acceptances. It does not yet define a complete module generator for unseen tasks.

## Why this strengthens the study

The first replay could have been dismissed as one unusual model run. The second run uses the same open agent harness with a different model and reproduces the main pattern. Cheap evidence removes most incorrect patches, but a nonzero set of plausible failures survives. The exact survivor changes across sources. The validation environment therefore has to reason about evidence coverage rather than memorize one failure.

The extension also improves the completion side of the analysis. Four correct external patches now pass the cheap public probe. The study can report correct completion and false acceptance together rather than relying on one correct external patch.

## Limits

The candidates are not independent. Both submissions share tasks and the SWE-agent harness. The sources are historical and do not represent current deployment prevalence. The official correctness label remains test based. The intervals describe candidate-level counts only.

## Reproduction

```bash
python scripts/import_external_swebench_patches_v1.py \
  --config configs/experiments/external_patch_replay_claude35_v1.json
python scripts/evaluate_external_patch_replay_v1.py \
  --manifest data/external/external_patch_replay_claude35_v1/manifest.json \
  --destination data/heldout/external_patch_replay_claude35_v1.json
python scripts/summarize_external_patch_replay_multi_v1.py
```
