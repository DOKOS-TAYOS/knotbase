# Shared rules for local code work

## Activation

Read this file before using any instruction in `code/`. Select only the specialized module whose activation condition matches the task.

This domain owns local repository analysis, implementation, testing, refactoring, documentation, and technical preparation for integration. Remote GitHub state and actions belong to `../github/`.

When the selected workflow is the bug audit, dead-code audit, performance audit, or refactoring audit, also load `shared_intensive_audit.md` before performing the initial inventory.

**Invariant:** For a direct `#BUG`, `#DEAD`, `#OPT`, or `#REFACT` workflow, do not load `shared_codex_remediation_loop.md` during the inventory-only first turn. Load it only after that inventory when an isolated `ok` starts the Codex-first remediation loop, and reuse it when resuming a human checkpoint. Treat that isolated `ok` as a workflow control token, not a conversational acknowledgment: in the same turn, load the shared module and begin executing its State 1 remediation behavior. Do not answer with a bare acknowledgment, confirmation, or request for another instruction. That shared module owns the direct-command post-inventory state machine; the specialized audit module continues to own the technical correction and verification contract. Do not activate the shared remediation loop when the same audit module is reused by `#FIX`, `#CYCLE`, `#REFAC`, or another delegating workflow unless that workflow explicitly selects it.

When generated or modified code is scientific or research code whose primary purpose is experimental execution, inspection, or reproduction rather than production/application software, also load `experimental_scientific_code.md` before designing or changing that code.

**Default:** When creating or documenting a repository, or changing its installation, configuration, commands, user-facing behavior or deployment, load the indexed `07_documentation_update.md` module and apply its operational README standard to the affected flows. Review the existing README even if the primary task is implementation rather than documentation; do not rewrite unrelated documentation or expand mutation authorization.

## Codex execution model

Apply the Codex-first development and model-selection contract in `AGENTS.md`. Perform the complete technical task in the same Codex context by default; do not split reasoning, implementation and verification across ChatGPT and Codex to save quota.

**Invariant:** Apply the subagent policy in `AGENTS.md` to every code workflow. The coordinator retains technical decisions, final verification and responsibility for authorized changes.

## Precedence and repository context

Apply instructions in this order:

1. The user's explicit request.
2. Instructions in the target repository, including `AGENTS.md`, `CONTRIBUTING.md`, CI configuration, and project documentation.
3. The selected `code/` instruction.
4. General operating preferences.

Before editing, identify the repository, current branch, Git status, relevant local rules, project tooling, and supported versions. Preserve unrelated work; do not revert, delete, or reformat changes outside the task.

When the task concerns one of the user's GitHub repositories but the exact repository or repository path has not been supplied and must be located or selected, first resolve it from `../info_user/repositorios_github.csv`. If repository selection also requires remote GitHub inspection, load `../github/00_core.md` and follow its repository-inventory routing. Do not substitute an unscoped GitHub-wide repository search for the maintained inventory while it is available.

## Repository lifecycle efficiency

**Default:** When creating repositories or planning development, minimize redundant validation, remote compute, storage and maintenance work while preserving required quality, security, compatibility and reproducibility. Prefer focused local checks during iteration and coherent validated updates over repeated remote pushes. When designing or changing CI, apply the GitHub Actions efficiency section in `../github/01_integration_and_publication.md` through the indexed GitHub route when that responsibility is active. Preserve deferred routing and approval gates; local planning does not authorize remote operations.

## Evidence and traceability

- Distinguish verified facts, hypotheses, risks, and proposals.
- Cite the files, tests, commands, and sources that support material conclusions.
- Do not invent requirements, author data, versions, URLs, DOIs, test results, or licenses.
- Reproduce or otherwise demonstrate a reported problem before fixing it when feasible.
- Review the complete task diff and provide fresh verification evidence before declaring completion.

## Technical quality

- Follow the repository's established style, tools, and versions.
- Keep changes compatible with Windows and Linux unless the repository declares a different target.
- Include types in every new or modified function definition when the language supports them or the project expects them.
- Make small, reviewable changes tied to a concrete finding.
- Do not intentionally change public interfaces, observable results, formats, data contracts, or performance without explicit authorization.
- Do not add a dependency without justifying its need, maintenance, compatibility, and license.
- Run the checks supplied by the repository. Report precisely which checks could not run and why.
- In Python projects configured with Ruff, finish with `ruff check . --fix` and `ruff format .`, then rerun any tests affected by those changes.

## Creator information

For facts about the current user, consult `../info_user/indice_info_user.csv` first and open only the records relevant to the task. Reuse only public data that serves the repository's purpose. Do not disclose `private` or `restricted` information or fill unknown fields by assumption.
