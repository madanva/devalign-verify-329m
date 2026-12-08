# Multi-submission external patch replay protocol

## Purpose

The first external replay contains one correct locally executable patch and eight incorrect locally executable patches. A second public source can improve candidate diversity without changing the twelve task environments.

## Frozen source rule

The extension uses `20240620_sweagent_claude3.5sonnet` from the official SWE-bench experiments repository. It uses the same open SWE-agent harness as the first replay, a different model, and one attempt per task. The replay keeps the same twelve task ids. No task is selected or removed using its result.

This source choice supports a controlled comparison across two public submissions while keeping the agent harness fixed. It does not make the candidates independent because both submissions use the same tasks and harness.

## Outcomes

Each available patch is replayed against the same public boundary probe, hidden reserved issue test, and scoped regression. The hidden test is used only for audit. It is never passed to the validation controller.

The aggregate report will show each source separately and together. Candidate-level Wilson intervals may be shown as descriptive intervals, but repeated tasks and a shared harness violate an independence interpretation. The report must preserve source and task identifiers.

## Boundaries

Both submissions are historical and retrospective. They do not represent the current frontier or deployment prevalence. Official SWE-bench outcomes remain test-based labels rather than semantic proofs. The value of the extension is a larger set of real agent patches under a fixed replay protocol.
