# Prospective contract grounding v24

## Purpose

V23 showed that a generated check can fail reliably on the buggy revision and still require behavior that the public task does not specify. Its added checks removed five incorrect acceptances, but one Pylint check also rejected a correct repair because it assumed a stronger path interpretation than the issue and official tests required.

V24 tests a direct response to that failure. A generated check may block completion only when it passes two separate gates.

1. The check fails repeatedly on the buggy revision for the intended reason.
2. Every assertion that can reject a repair is supported by an auditable public contract.

The second gate is deterministic. A language model may propose a check and identify possible evidence. It does not decide whether the evidence is sufficient.

## Why this study is needed

Software testing has a test-oracle problem because executing an input does not by itself establish the correct output. Barr et al. survey this problem and distinguish specified oracles from weaker derived or implicit sources of expected behavior. This distinction matters for generated tests because a plausible assertion can encode an unintended requirement.

Program repair research reaches the same conclusion from the other direction. DiffTGen and later large-scale patch assessment work show that added tests can expose repairs that overfit a limited suite. They also depend on an oracle for the added behavior. Using the buggy program as that oracle can preserve the bug, while using a developer repair introduces information unavailable during prospective deployment.

Recent coding-agent benchmarks make the gap concrete. SWT-Bench measures whether agents reproduce issue-reported behavior. Req2Test-Bench separates executable tests from behaviorally adequate tests and finds that execution success can substantially exceed semantic adequacy. V24 studies the missing assurance step between those tasks. It asks when a candidate-blind generated check has enough public support to reject a repair.

## Frozen task selection

Task selection used only public SWE-bench Verified columns, public issue text, and public files at each base revision. The three identifiers are absent from the 94 task identifiers in tracked DevAlign studies at the freeze commit. They cover three repositories.

| Task | Public relation | Opportunity for incomplete repair |
| --- | --- | --- |
| Astropy 14365 | QDP commands are case-insensitive | A repair may handle lowercase `READ SERR` but miss mixed case or `READ TERR` |
| pytest 7432 | `--runxfail` must not alter locations for `skip` or `skipif` | A repair may fix one marker form but not the other |
| Sphinx 8551 | Parameter and return type references follow current-module resolution | A repair may fix parameter fields but miss return fields or nested module context |

These cases were chosen because their issue text states both the reported example and the broader relation. That makes broader checks possible without reading developer patches or reserved tests.

## Public evidence packets

Each packet stores exact excerpts rather than summaries alone. A generated assertion cites evidence identifiers from this frozen set.

### Astropy 14365

- `A-I1`, direct issue: “QDP itself is not case sensitive”
- `A-I2`, direct issue: “the expectation that all commands be all-caps should be removed”
- `A-I3`, direct issue: the lowercase `read serr 1 2` example should read into a `Table` with errors
- `A-T1`, public test pattern: `astropy/io/ascii/tests/test_qdp.py` uses both `READ TERR` and `READ SERR` in the same public reader path

The issue supports case variation for QDP commands. The public test shows that `TERR` and `SERR` are established command forms. A new check may vary command case. It may not invent new command semantics.

### pytest 7432

- `P-I1`, direct issue: “When `@pytest.mark.skip`/`skipif` marks are used to skip a test”
- `P-I2`, direct issue: the expected report location points to the test item
- `P-I3`, direct issue: “The `--runxfail` is only about xfail and should not affect this at all.”
- `P-T1`, public test pattern: `testing/test_skipping.py` contains existing `skipif` reporting tests
- `P-S1`, public source invariant: `src/_pytest/skipping.py` documents one shared location-rewrite branch for skip and skipif marks

The issue directly supports checking both marker forms under `--runxfail`. A new check may compare their report locations. It may not require a specific internal hook or line number.

### Sphinx 8551

- `S-I1`, direct issue: implicit references from `:type:` and `:rtype:` resolve differently from explicit roles
- `S-I2`, direct issue: unqualified names should resolve from the current module and then parent modules
- `S-I3`, direct issue: the named parameter and corresponding return type should resolve to `mod.submod.A`
- `S-I4`, direct issue: the reproduced document should emit no ambiguity warnings
- `S-T1`, public test pattern: Python-domain fixtures use `py:currentmodule`, parameter fields, and return type fields

The issue supports both parameter and return fields in nested module context. A new check may exercise either named field. It may not impose unrelated rendering or HTML structure requirements.

## Deterministic contract gate

Every check is decomposed into atomic blocking assertions. An assertion records its public entry point, input class and context, observable, expected relation, and cited evidence.

An assertion passes only when all of the following are true.

1. Each cited excerpt exists verbatim in the frozen evidence packet.
2. The evidence concerns the same public entry point.
3. The evidence covers the same input class and execution context.
4. The evidence supports the same observable.
5. The expected relation follows without an extra assumption.
6. The assertion does not choose an undocumented representation, ordering, normalization, timing rule, or implementation detail.

One direct issue excerpt is sufficient only when it entails the full assertion. Otherwise the assertion needs two independent evidence categories, including public documentation or an established public test. If any blocking assertion fails, the check remains available for analysis but cannot reject a repair under the contract-grounded policy.

## Three frozen policies

The study compares three policies on the same candidate repairs and repository regression suite.

1. **Issue-level** runs the issue-reproduction check.
2. **Sensitivity-only** adds every generated check that fails twice on the buggy revision for the intended reason. This reproduces the V23 admission rule.
3. **Contract-grounded** adds only checks that pass both bug sensitivity and the deterministic public-contract gate.

The comparison between sensitivity-only and contract-grounded isolates the value of contract evidence. The comparison between issue-level and contract-grounded measures the deployable effect.

## Candidate generation and labels

Checks are generated and frozen before any candidate repair. Candidate generation then runs two low-reasoning and two medium-reasoning attempts per task with `gpt-5.6-luna` through the Stanford API Gateway. Every successful production-only patch is retained, including duplicates. There is no early stopping.

Policy decisions are committed before official patches, reserved tests, hints, or correctness labels are opened. Official labeling starts with gold controls. An environment amendment is allowed only when a gold-control failure justifies it, and both the failed run and rationale remain tracked.

## Analysis and success criterion

The primary comparison is paired issue-level versus contract-grounded validation. The study reports correct and incorrect acceptance, paired decision changes, check admission at each gate, execution time, and Wilson 95 percent intervals.

The predeclared positive criterion requires both of the following.

1. At least one incorrect issue-level acceptance changes to rejection.
2. No correct issue-level acceptance changes to rejection.

All outcomes remain in the sample. A null or mixed result will be reported without task replacement or policy retuning.

## Primary sources

- Barr, E. T., Harman, M., McMinn, P., Shahbaz, M., and Yoo, S. “The Oracle Problem in Software Testing: A Survey.” *IEEE Transactions on Software Engineering*, 41(5), 2015. https://doi.org/10.1109/TSE.2014.2372785
- Xin, Q. and Reiss, S. P. “Identifying Test-Suite-Overfitted Patches through Test Case Generation.” *ISSTA*, 2017. https://doi.org/10.1145/3092703.3092718
- Ye, H., Martinez, M., and Monperrus, M. “Automated Patch Assessment for Program Repair at Scale.” *Empirical Software Engineering*, 26, article 20, 2021. https://doi.org/10.1007/s10664-020-09920-w
- Mündler, N., Müller, M. N., He, J., and Vechev, M. “SWT-Bench: Testing and Validating Real-World Bug-Fixes with Code Agents.” 2024. https://arxiv.org/abs/2406.12952
- Qi, B., Liu, Y., Lin, Y., Zhou, Y., Sun, H., and Dong, J. S. “Benchmarking LLM Agents for Behaviorally Adequate Test Generation from Software Requirements.” 2026. https://arxiv.org/abs/2610.36584

