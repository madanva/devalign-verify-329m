# Repository-disjoint v3 confirmatory protocol

## Purpose

V3 tests whether the execution-grounded diverse-evidence cascade developed on
Matplotlib generalizes to untouched repositories. It is the confirmatory stage
for the systems improvement. Matplotlib remains method-development evidence.

## Frozen split

The three evaluation tasks are Pylint 7080, pytest 7521, and Requests 5414.
Their repositories do not occur in development, held-out v1, or evaluation v2.
At split freeze time, none of the three task bundles had been materialized.

Selection used registry metadata only. After excluding all nine repositories
seen earlier, remaining tasks were ranked by mutation-strategy count, gold-patch
size, pass-to-pass count, and instance identifier. Problem statements, patches,
test contents, and runtime outcomes were forbidden selection inputs.

Repeated runtime admission revealed a predeclared-metric limitation in the
released candidate bank. The public Pylint and pytest boundaries kill all five
released mutations for their tasks. Requests leaves two of five wrong repairs
alive, and its reserved issue test rejects both. All three tasks remain eligible
for probe-availability and mutation-sensitivity evaluation. Only Requests is
eligible for the sequential controller comparison because only it contains a
nontrivial decision after public validation. This role assignment is frozen
before any generated probe is evaluated.

## Frozen cascade

For each task, the system follows the same ordered policy.

1. Generate a cheap symptom-reproduction probe with Luna.
2. Execute it only on the buggy repository and permit bounded repair from buggy
   execution feedback.
3. Freeze every base-reproducing candidate before gold admission.
4. If the cheap probe is unavailable or lacks distinct causal and directional
   evidence, permit at most one Sol root-cause planning call.
5. Use Luna to implement the causal-state and metamorphic evidence plans.
6. Freeze the evidence portfolio before gold admission.
7. Require two buggy failures and two gold passes for each admitted probe.
8. Expose the admitted probes to mutations only after their final payloads are
   committed.

Gold admission may reveal an invalid oracle assumption. Any correction must be
narrow, mechanically recorded, supported by repeated gold failures, and labeled
as a post-gold refinement. Mutation feedback may not be used to change a probe.

## Outcomes

The primary systems outcomes are probe availability and mutation kill rate.
The primary comparison is symptom evidence against the diverse-evidence
portfolio. We also report incremental mutant recovery, model cost, execution
cost, and every admission or refinement failure.

The personalized-controller outcome remains secondary but essential to the
joint project. The learned preference posterior chooses among executable
evidence depths under the unchanged residual-risk ceiling. We report correct
completion, false acceptance, abstention, and cost for cost-sensitive and
evidence-seeking users.

## Claim boundary

V3 can support a generalization claim across these three repositories. It cannot
establish formal correctness or estimate the error rate of deployed coding
agents. Mutations are registered plausible faults, not a representative sample
of all incorrect repairs.

Confirmatory outcomes are recorded in `docs/repository_disjoint_v3_result.md`.
