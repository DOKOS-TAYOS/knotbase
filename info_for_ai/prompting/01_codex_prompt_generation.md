# Codex prompt generation

Use this module only when the resolved `target` is `Codex`. Apply `00_core.md` first; this module owns only Codex-specific execution-package behavior.

## Universal applicability and cost objective

**Invariant:** Apply this module to every Codex prompt or stage, regardless of how it originated or how small it appears. There is no exemption for natural-language prompt requests, assistant-proposed corrective prompts, retry prompts, continuation prompts, one-line or localized fixes, prompts embedded in another workflow, or prompts produced without `#PROMPT`.

**Invariant:** Apply the Codex-first development and model-selection contract in `AGENTS.md`. Optimize expected total shared-quota consumption and correct completion, not Codex consumption in isolation. Prompt generation is optional; do not introduce a ChatGPT analysis or design phase solely to prepare cheaper Codex work.

## Problem framing and execution package

Synthesize the user's objective, requirements, established decisions, relevant evidence, scope, non-goals and acceptance criteria under `00_core.md`. Include known paths, symbols, test commands and repository constraints when useful. Preserve unresolved questions as bounded investigation for Codex rather than inventing a design or performing redundant technical reasoning in ChatGPT. Codex owns any necessary analysis, design, implementation, debugging and verification within the assigned scope.

Prefer a single coherent task in the same Codex context; separate stages or add a support ZIP only when the shared delivery-shape criteria justify it. Reuse accessible instructions and established evidence without requiring rediscovery or copying unrelated context. Keep the prompt operational, concise and self-contained.

## Single-agent execution

**Invariant:** Every prompt or stage whose target is Codex must explicitly instruct Codex to work without subagents. State that it must not spawn, invoke, delegate to, or rely on subagents, parallel agents, background agents, agent pools, or equivalent delegated agent workers, and that the user must not be asked to enable them.

The sole exception is a prompt whose explicit task is to execute the repository's `#CYCLE` workflow. Only in that case may the prompt permit subagents according to the loaded cyclic-workflow contract.

## Local Knotbase instruction reuse

**Default:** When a Codex task materially benefits from Knotbase instructions, prefer reusing the current user's authorized Knotbase instance or local checkout instead of duplicating its instructions in the prompt or a support ZIP.

1. Resolve the instance from the user's explicit configuration or supplied checkout path. Never assume a private original-owner checkout, fixed directory, owner, or machine-specific path.
2. Consult it selectively when the task is complex, delicate, convention-sensitive, or materially benefits from a specific instruction; do not require it for small self-contained tasks.
3. When consultation is justified, instruct Codex to read that instance's `AGENTS.md` first and follow its indexed routing; name the applicable responsibility or module when known without bypassing the bootstrap.
4. Treat the instruction checkout as read-only unless the user explicitly authorizes modifying it. Do not synchronize or mutate it merely to consume its instructions.
5. The target repository's own instructions retain their normal precedence.
6. If the authorized instance cannot be located or read, continue from self-contained instructions only when sufficient; otherwise report the missing execution-critical dependency. Never infer an identity or access the original private source.

## Scientific experimental code

**Invariant:** When the Codex task concerns scientific or research code whose main purpose is experimental execution, inspection, or reproduction rather than application or production software, load `../code/experimental_scientific_code.md` and carry its current scientific-experiment minimalism contract into the execution package without reimplementing that contract here.

## Codex model and reasoning recommendation

**Invariant:** For every Codex execution package, recommend the model and reasoning effort using the fixed eligible set, task-fit guidance and total-consumption criterion in `AGENTS.md`. Assess the complete work Codex must perform, including unresolved reasoning and verification. For genuinely separate stages with materially different complexity, recommend configurations independently without creating unnecessary stages. Do not invent availability, supported effort or an automatic model switch.

## Codex output metadata

**Invariant:** Whenever a Codex prompt is displayed directly in chat, put its complete paste-ready body in a fenced Markdown code block tagged `text` (the copyable plain-text block). Immediately below the closing `text` fence, outside the prompt block and before any explanation, display the concrete model and reasoning effort on one line. For Spanish responses, use this exact presentation pattern, substituting the selected verified configuration:

Configuración recomendada: **GPT-6 Luna, razonamiento Low**.

**Invariant:** Render this recommendation as extra-small, subdued secondary text, never as a default-size paragraph or heading. When supported by ChatGPT, use a native text component with `size="xs"` and `color="secondary"`, keeping the model and effort in bold. Use an equivalent small-caption style when necessary. Never display component markup as literal text. Keep the model name and reasoning level together in **bold**, but leave the label unbolded. Do not put the recommendation inside the Codex prompt, separate it from its prompt with a heading, or replace the concrete values with generic tier names. If a brief justification or availability qualification is needed, put it after this recommendation without displacing the line.

- With one prompt and no ZIP, show the recommendation immediately under its `text` block.
- With two or three prompts, repeat this exact block-then-recommendation layout for each prompt, using its own selected configuration.
- With four or more prompts packaged in a ZIP, keep the paste-ready prompt files free of configuration metadata; in `README.md`, place the same bold configuration line immediately below each stage's prompt-file reference, alongside the execution order required by `00_core.md`.
- For non-Spanish user-facing output, translate the label and `razonamiento` naturally while preserving the placement, bold span, and concrete model and effort.
