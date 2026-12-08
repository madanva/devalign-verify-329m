# Reproducibility guide

## Fast path

`python scripts/reproduce_release.py` reruns the preference analysis, builds a compact result record from the frozen software artifacts, checks the paper's headline counts, and regenerates the figures.

## What is frozen

The released prospective studies preserve their public evidence packets, candidate manifests, validation checks, decisions, official labels, and hashes. V19 and V23 record that official evidence had not been accessed when candidate decisions were written. The result tests check these ordering constraints.

The public release replaces two machine-specific home-directory prefixes in diagnostic output with `<local-home>` and `<cluster-home>`. Hash links within the public artifact were recomputed after this redaction. No executable command, patch, decision, label, or reported metric was changed.

## What is not rerun locally

The repository-level evaluations used pinned SWE-bench Docker images and repository-specific environments. Recreating every container execution is substantially more expensive than reproducing the analysis. The release therefore includes the executed records and hashes needed to audit those runs. The default reproduction command recomputes all reported aggregates from those records.

## Expected headline results

- Human preference study: mean held-out log-loss improvement of 0.396 across nine participants.
- Historical replay: two of fifteen incorrect patches survive issue-level validation and none survive the deepest post hoc checks.
- Controlled Requests study: two of five incorrect variants survive the issue-level check and none survive the added check.
- State-owner study: incorrect acceptance changes from 3/3 to 1/3, with correct acceptance unchanged at 3/3.
- Mixed portfolio: incorrect acceptance changes from 5/10 to 0/10, while correct acceptance changes from 2/2 to 1/2.
- Contract gate: every tested policy accepts 0/7 correct repairs and 4/5 incorrect repairs.
