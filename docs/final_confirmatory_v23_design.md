# Final confirmatory study v23

## Why one more study is justified

V19 remains the strongest prospective result. A state-owner check rejected two of three incorrect repairs that passed issue-reproduction validation and retained all three correct repairs. V21 then tested a role-provenance extension and found no added policy decision. V22 tested a broader structural basis and retained six correct repairs, but the generator produced no incorrect repair. Repeating the V22 sampling design would measure the same boundary again.

The final study changes the sampling design and the check-generation requirement. It does not change the claim after seeing results.

## Frozen question

Can candidate-blind validation checks that add a distinct behavioral contrast reject naturally incorrect coding-agent repairs missed by issue-reproduction validation without rejecting correct repairs?

The useful unit is an incremental contrast, not an additional test count. A check qualifies only when it distinguishes a different input role, path depth, or state owner from the issue-reproduction check. It must also fail twice on the buggy base before any candidate is generated.

## Candidate sample

The study uses three previously unused SWE-bench Verified task identifiers from pytest, Pylint, and SymPy. Two tasks are rated 1 to 4 hours and one is rated 15 minutes to 1 hour. The candidate generator is `gpt-5.6-luna` through the Stanford gateway. Each task receives two low-reasoning attempts and two medium-reasoning attempts. Every successful production-only patch is retained, including duplicates. The study therefore plans twelve natural repairs across a fixed capability and difficulty design.

This stratification addresses the V22 sampling failure without selecting candidates by outcome. The study runs every attempt and does not add tasks if the final labels are unbalanced.

## Automatic check acquisition

A separate candidate-blind generator receives the public issue and pinned base repository. It proposes one issue-reproduction check and one contrastive check. The contrastive check must state the behavioral distinction it adds. Deterministic admission then requires each relation to fail twice on the buggy base for the intended reason. Candidate files, official tests, developer patches, and benchmark hints remain unavailable.

The baseline combines the admitted issue-reproduction relation with a repository regression. DevAlign combines every admitted nonredundant relation with the same regression. Both policies use the same stability rule and see the same candidate patch.

## Preference-learning connection

The machine-programming comparison isolates validation quality. Customer preferences enter after the executable menu is known. The learned posterior values validation cost, interruption, and completion. It can rank optional checks and decide when to ask. Repository criticality and organizational policy define mandatory relations that the customer model cannot remove.

This separation follows three course principles. Efficient elicitation evaluates a complete procedure at a fixed budget on its intended prediction task. Personalized reward models condition decisions on a user variable instead of averaging divergent preferences. Compound systems encode nonnegotiable constraints in rules and gateways rather than asking a learned preference score to guarantee them.

## Analysis

The primary report is paired and descriptive. It records correct acceptances, incorrect acceptances, incorrect baseline accepts changed to DevAlign rejects, correct baseline accepts changed to DevAlign rejects, and execution time. Wilson intervals describe the observed candidate sample. They are not population guarantees. Preference replay reports expected utility and ask rate across the nine recruited customer posteriors under low and high assurance contexts.

The study is positive only if the added contrast changes at least one incorrect baseline acceptance to reject without changing a correct baseline acceptance to reject. A null or one-sided sample is reported as such. V19 remains the primary positive result unless V23 meets this predeclared condition.

## Research basis

- Jimenez et al. introduced SWE-bench as repository-level issue resolution over real GitHub projects. https://arxiv.org/abs/2310.06770
- Muendler et al. showed that agent-generated tests can filter candidate repairs and reported a substantial precision gain for SWE-Agent. https://arxiv.org/abs/2406.12952
- Qi et al. distinguish executable tests from behaviorally adequate tests and evaluate adequacy through mutation kill completeness. https://arxiv.org/abs/2610.36584
- Poddar et al. model user-specific preferences with a latent variable and use posterior uncertainty for active preference learning. https://arxiv.org/abs/2408.10075
- Nam et al. condition reward prediction on learned textual user summaries and evaluate transfer to new users and contexts. https://arxiv.org/abs/2507.13579
