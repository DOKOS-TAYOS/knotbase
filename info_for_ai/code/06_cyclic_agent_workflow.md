# Cyclic agent workflow

## Activation

Use this module together with another `code/` module when iterative improvement through independent assessment and correction batches is requested. It does not replace safety rules, human review, or Git protections.

**Invariant:** Apply the subagent policy in `AGENTS.md` across the whole cycle. The coordinator owns all roles and may delegate only bounded parts that meet that policy.

## Roles

- **Evaluation:** inspect the current state, apply the selected module, and produce a prioritized evidence-backed report before making fixes. For every `MEDIUM` or `LOW` finding, state whether correction is recommended in the current cycle and briefly justify the recommendation.
- **Correction:** fix each independent batch with tests and diff review under the established evaluation criteria. Share only relevant findings with any eligible subagent assigned to a batch.
- **Reevaluation:** assess the integrated state against the same criteria using fresh repository evidence. When an eligible subagent can independently verify a bounded finding, give it a fresh context with only the repository scope and criteria. If the coordinator reevaluates directly, verify against the current files and test results before comparing with the earlier diagnosis.

## Cycle

1. Evaluate the current state and retain the report for traceability.
2. Split all `CRITICAL` and `HIGH` findings, together with every `MEDIUM` or `LOW` finding that the evaluator recommends correcting in the current cycle, into non-overlapping batches. Execute eligible independent work under the subagent policy and handle the remaining batches directly.
3. Integrate only changes that pass relevant tests and conflict review.
4. Reevaluate the integrated state.
5. Stop when the new evaluation contains no `CRITICAL` or `HIGH` findings and no `MEDIUM` or `LOW` findings recommended for correction in the current cycle. Otherwise continue with another batch. Never exceed ten correction batches; at the limit, deliver the residual report and request a human decision.

## Coordination rules

- Do not edit the same file in parallel unless regions are divided or changes are sequenced. Resolve conflicts before reevaluation.
- Each corrector must report addressed findings, changes, tests, limits, and untreated findings; it must not mark unverified work as fixed.
- The evaluator reopens a finding when the problem remains; the new report supersedes the previous label.
- Record each batch's finding count by severity, correctors used, verification, and stopping reason.
- A `MEDIUM` or `LOW` finding may remain untreated only when the current evaluator explicitly does not recommend correcting it in this cycle, or when a blocker or the batch limit prevents correction. Record the reason rather than silently converting recommended work into debt.

## Closing result

Provide a table by batch and a final state. Present remaining `MEDIUM` or `LOW` items as prioritized debt with the evaluator's reason for not recommending correction in the current cycle, or with the blocker that prevented correction. If the batch limit, a blocker, or risk leaves any `CRITICAL`, `HIGH`, or recommended `MEDIUM` or `LOW` findings, put them at the start of the report.
