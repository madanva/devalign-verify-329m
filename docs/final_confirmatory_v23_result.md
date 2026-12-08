# Final confirmatory study v23

V23 tests whether candidate-blind validation checks can reject naturally incorrect coding-agent repairs that pass issue-level validation without rejecting correct repairs. The study froze three new SWE-bench Verified tasks, two check-generation attempts per task, twelve natural repair attempts, and both policy decisions before official correctness evidence was opened.

All three gold controls passed in the final environments. The Pylint image required `tomlkit==0.10.1` because its newer installed dependency broke two unchanged tests. This amendment used only the failed gold control. The original invalid run remains tracked.

## Main result

The sample contains two correct and ten incorrect repairs.

| Policy | Correct repairs accepted | Incorrect repairs accepted |
| --- | ---: | ---: |
| Issue-level validation | 2 of 2 | 5 of 10 |
| All admitted checks | 1 of 2 | 0 of 10 |

The added checks removed five incorrect acceptances. They also rejected one correct repair. V23 therefore does not meet its predeclared positive criterion, which required at least one removed incorrect acceptance and no removed correct acceptance.

The result still identifies a meaningful operating tradeoff. Incorrect acceptance fell from 50 percent to 0 percent in this sample. Correct repair retention fell from 100 percent to 50 percent. The sample is small, so the Wilson intervals remain wide. The interval for incorrect acceptance is 0.237 to 0.763 under issue-level validation and 0 to 0.278 under all admitted checks.

## What happened by repository

The pytest task produced one correct and three incorrect repairs. Its issue-reproduction check was the only admitted check, so the two policies were identical. Both accepted the correct repair and rejected all three incorrect repairs.

The Pylint task produced one correct and three incorrect repairs. Issue-level validation accepted the correct repair and one incorrect repair. The added nested-directory check rejected both. The officially correct patch handled the repository's required ignore behavior, but the generated check also required an anchored regular expression to match a relative nested path. The implementation matched the configured expression against an absolute path. The reserved tests accepted that behavior. The generated check therefore imposed a stronger path interpretation than the official task required.

The SymPy task produced four incorrect repairs. The issue-reproduction attempt did not fail on the buggy revision and was rejected during admission. The added check exercised the public `from_sequence` factory. All four generated repairs fixed direct subclass construction but left that factory hard-coded to return the base class. Issue-level validation accepted all four. The added factory check rejected all four.

## Scientific takeaway

Repeated failure on the buggy revision is necessary but not sufficient for a trustworthy generated check. It shows that a check can detect the existing bug. It does not show that the check is entailed by the issue, repository documentation, or established behavior. V23 exposes both sides of this distinction. The SymPy factory check found a real incomplete repair. The Pylint path check overreached.

The next system rule is therefore sharper than adding more tests. A generated check should pass two gates before it can block completion.

1. It must fail repeatedly on the buggy revision for the intended reason.
2. Its expected behavior must be justified by public contract evidence such as the issue text, documentation, an established public test pattern, or a stable API invariant.

Customer preferences still matter after this assurance gate. A learned customer model can value additional evidence, execution cost, delay, and review. It should not decide whether an unsupported behavior becomes mandatory. Software criticality and organizational policy can require stronger evidence, but the evidence must remain contract-grounded.

## Relation to the earlier studies

V19 remains the primary positive prospective result. Its state-owner checks reduced incorrect acceptances from three of three to one of three while retaining all three correct repairs. V22 then retained six of six correct repairs but contained no incorrect repair. V23 supplies the missing mixed sample across three fresh repositories. It shows that broader behavioral checks can remove more false acceptances, while also revealing that automatic check admission needs a contract-grounding gate.

The final project claim is consequently specific and useful. Candidate-blind behavioral checks can expose incomplete coding-agent repairs that ordinary validation misses. Reliable deployment requires separating bug sensitivity from contract validity, then using learned customer preferences only within the valid set of executable checks.

## Reproduction

```bash
PYTHONPATH=src:. python scripts/summarize_final_confirmatory_v23.py \
  data/evaluation_v23/final_confirmatory_v23/official_labels.json \
  data/evaluation_v23/final_confirmatory_v23/summary.json
```

The frozen protocol, candidate sample, sealed decisions, official labels, failed gold-control run, amended Pylint run, and machine-readable summary are tracked under `configs/experiments/` and `data/evaluation_v23/final_confirmatory_v23/`.
