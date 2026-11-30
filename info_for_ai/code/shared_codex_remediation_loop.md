# Shared Codex-first remediation loop for intensive code audits

## Activation and ownership

Use this module only for the direct post-inventory workflow of `#BUG`, `#DEAD`, `#OPT`, and `#REFACT`. Load it after the initial inventory when the user replies with an isolated `ok`, and reuse it when resuming a human checkpoint. The first audit response remains inventory-only under `shared_intensive_audit.md`. Do not load GitHub integration or prompting responsibilities during that first turn solely in anticipation of later remediation.

**Invariant:** This module owns the direct-command continuation state machine. The specialized audit module owns finding semantics, priority, correction safety, measurement or equivalence requirements, verification and technical stopping criteria. Do not activate this module merely because an audit module is reused by `#FIX`, `#CYCLE`, `#REFAC`, or another delegating workflow unless that workflow explicitly selects it.

## Isolated ok and direct execution

**Invariant:** In direct continuation of the same audit, an isolated `ok` (case-insensitive, ignoring surrounding whitespace) authorizes Codex to continue remediation directly over the current actionable inventory, including in-scope code, tests, documentation, verification and routine safe remote publication or integration permitted by the specialized workflow. It does not authorize unrelated changes, unauthorized public-contract changes, protection bypasses or unresolved human decisions.

The isolated `ok` is an executable state transition, not a conversational acknowledgment: begin work in the same turn, do not merely confirm and do not wait for another user message before starting work. If the user adds other text, selects findings, changes repository or objective, or introduces another responsibility, interpret that message normally.

Apply the Codex-first and model-selection contract in `AGENTS.md`. Keep inventory, technical reasoning, implementation, local tests, remote verification and authorized integration in the same Codex context. No mandatory ChatGPT review, prompt handoff, ZIP or context transfer is required. If invoked from Chat, use the global execution policy; an explicit independent review or necessary context transfer does not expand authorization.

For each bounded correction unit:

1. Select the highest-priority safely actionable finding or a tightly related group; reuse the inventory and accepted decisions.
2. Establish the current repository state and apply the specialized correction, compatibility, measurement and verification contract.
3. Make the smallest coherent change and execute appropriate local checks, benchmarks and repository-native remote CI or checks when required.
4. Review the complete diff, actual results and scope before publishing. Preserve unrelated work.
5. When publication or integration is authorized, load the GitHub integration responsibility only when needed and use the repository's normal safe flow. Verify the current head and checks; never reuse CI evidence for a changed SHA.
6. Preserve the integration barrier between independent correction units. Integrate a verified unit when authorized and safe; freshly verify that the default branch contains the intended correction before selecting the next independent finding. After integration, refresh the actual default branch and base the next unit on that updated state. Do not create sibling task branches from the same stale base. If integration is blocked, stop at that checkpoint rather than opening or advancing an independent sibling branch from stale history.

Continue automatically over safely actionable findings; do not require another `ok` per unit. Each unit remains independently reviewable even when several are completed in one checkpoint.

## Stopping conditions and human checkpoint

Stop when the specialized audit's practical completion criterion is met, a material user decision is required, a necessary capability or integration check is blocked, or continuing would risk losing a coherent verified checkpoint. Preserve or publish the safest task-related state when authorized and safe. Report completed findings, exact verification evidence, current branch/PR/commit when relevant, remaining IDs, and next priority or blocker. A later isolated `ok` resumes this same loop without rebuilding the audit.

Ask for manual action only when indispensable; give the exact minimal action, repository, branch, working directory and expected evidence when known. An incomplete verification is not success. Do not downgrade checks to fit the available budget; recommend an appropriate model/effort escalation when complexity or repeated failure warrants it.

## Completion

Perform final bounded verification against the original actionable inventory and the current repository state. Report resolved, rejected, accepted, blocked and remaining findings according to the specialized contract. Declare completion only when no remaining finding meets the applicable practical stopping criterion, with any limitations made explicit.
