# Prospective contract-grounding study v24

V24 tests whether public-contract review makes generated validation checks safer on fresh coding-agent repairs. The study froze three repository-disjoint SWE-bench Verified tasks, two check-generation attempts per task, twelve natural repair attempts, and three validation policies before official correctness evidence was opened.

The three policies were:

1. the public issue reproduction and repository regression tests
2. the same checks plus every generated check that failed on the buggy revision
3. the same checks plus only generated checks whose blocking assertions passed the public-contract rubric

All three developer-patch gold controls passed. No environment amendment was needed.

## Primary result

The sample contains seven officially correct and five officially incorrect repairs. Every policy made the same decisions.

| Policy | Correct repairs accepted | Incorrect repairs accepted |
| --- | ---: | ---: |
| Issue-level validation | 0 of 7 | 4 of 5 |
| Bug-sensitive generated checks | 0 of 7 | 4 of 5 |
| Contract-grounded generated checks | 0 of 7 | 4 of 5 |

The contract-grounded policy changed no decisions. It removed no incorrect acceptance and no correct acceptance. V24 therefore does not meet its predeclared positive criterion.

The sample is small and contains duplicate repairs. The Wilson interval for correct acceptance is 0 to 0.354. The interval for incorrect acceptance is 0.376 to 0.964. These intervals describe the retained repair attempts and do not imply population prevalence.

## What happened by repository

### Astropy

All four repair attempts produced the same patch. The patch makes `READ SERR` and `READ TERR` case-insensitive, so it satisfies the exact lowercase-command example in the public issue. Every frozen check accepted it.

The reserved test also lowercases a `NO` data marker. The candidate patch does not make that marker case-insensitive, so the benchmark labels all four attempts incorrect. The public issue discusses commands and never names lowercase data markers. This is a benchmark-contract mismatch. Under the predeclared benchmark label, the four decisions are incorrect acceptances. Under the literal public issue, the repair is a plausible complete solution.

### pytest

All four repairs pass the official tests. The public issue check rejects each repair because it requires `test_foo.py:3`, while the generated file places the function definition on line 2. The repair correctly reports the item location as line 2. The hard-coded line number turns the intended relational requirement into an invalid exact-value oracle.

The generated contract-grounded check repeats the same construction error. Its assertions are supported by the issue, but its fixture does not preserve the claimed line number.

### Sphinx

Three repairs pass the official tests and one fails them. The issue-level and contract-grounded checks reject all four. Both checks pass a legacy `LocalPath` object to a helper that requires `pathlib.Path`. They raise `AttributeError` before exercising Python reference resolution.

The buggy revision also fails this way. The frozen admission implementation treated any repeated nonzero exit as bug sensitivity and did not verify the intended failure reason. The incorrect repair is rejected, but not for evidence about the reported bug.

## Scientific takeaway

V24 separates three properties that earlier studies treated too closely.

1. **Contract support** asks whether a blocking assertion follows from public evidence.
2. **Executable validity** asks whether the test reaches that assertion and measures the intended behavior.
3. **Label alignment** asks whether the benchmark tests and the public contract define the same required behavior.

The public-contract rubric improved the first property. It correctly rejected exact output representations that the issues did not require. It did not establish the second or third properties. A supported assertion can still be embedded in a broken fixture, and a benchmark can test behavior beyond the public issue.

The next admission rule should therefore require a typed failure signature. A check may block completion only when the buggy revision reaches the named assertion and fails with the predeclared semantic mismatch. Collection failures, setup exceptions, and unrelated tracebacks must invalidate the check. Relational oracles should be preferred when the public contract states that one setting must preserve another setting's behavior. Exact line numbers and output fragments require separate public support and fixture verification.

These rules are method-development conclusions from the opened V24 labels. They are not a retrospective correction to the V24 policy and require a new prospective study.

## Relation to earlier results

V19 remains the clean positive prospective result. Its state-owner checks reduced incorrect acceptance from three of three to one of three while retaining all three correct repairs. V23 showed that bug-sensitive checks can remove five incorrect acceptances while also rejecting one correct repair. V24 tested the proposed public-contract gate on fresh tasks.

V24 does not validate that gate as a complete assurance mechanism. It shows why the gate must be paired with executable validity and explicit label-alignment analysis. This negative result narrows the system claim and supplies a concrete design requirement for the next version.

## Reproduction

```bash
PYTHONPATH=src:. python scripts/summarize_contract_grounding_v24.py \
  data/evaluation_v24/prospective_contract_grounding_v24/official_labels.json \
  data/evaluation_v24/prospective_contract_grounding_v24/candidate_decisions.json \
  data/evaluation_v24/prospective_contract_grounding_v24/summary.json
```

The frozen protocol, public evidence, generated checks, contract reviews, admitted portfolios, natural repairs, sealed policy decisions, gold controls, official labels, and machine-readable summary are tracked under `configs/experiments/` and `data/evaluation_v24/prospective_contract_grounding_v24/`.
