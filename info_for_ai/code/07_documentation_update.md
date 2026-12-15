# Repository documentation update

## Activation

Use this module when creating, documenting, materially changing, stabilizing, or preparing a repository for publication. The goal is for users and maintainers to understand and operate it without superfluous documentation.

## Operational README standard

**Default:** Write the root `README.md` for a first-time user who may have
no familiarity with the project's tooling. Optimize for time to first
successful use, not for documenting every implementation detail in one file.

- Lead with a short purpose, intended audience, prerequisites and a linked
  "Quick start / Commands" index when there are several common operations.
  State explicitly when no installation is needed.
- Give each supported user goal its own descriptive heading and visibly
  separated, language-tagged Markdown fenced code block (triple backticks).
  Include the actual commands, in execution order, from download/clone or
  package installation through configuration and first successful use.
  Separate first-time setup, updates, routine operations, launch/stop,
  tests and deployment or remote access when applicable. For GUI-only
  workflows give equally concrete numbered actions; do not invent a CLI.
- Make each block independently copyable from its stated working directory,
  shell and prerequisites. Include required variables or safe prompts in
  that block; mark unavoidable placeholders and how to obtain their values.
  Do not include shell prompts, sample output or explanatory prose in
  executable blocks. Distinguish alternatives from steps to run in order.
  Keep separate terminals/processes in separate labeled blocks; say what
  must stay running and how to stop it.
- Explain just before a block what it does and what authorization, data,
  configuration or credentials it requires; immediately after, show the
  expected observable result (file, URL, command output or success check).
  Document supported platforms and shell differences; provide separate
  commands when syntax differs materially. Include a safe synthetic/demo
  path where feasible, and a concise troubleshooting or verification route.
- Keep routine commands directly in the README rather than requiring users
  to reconstruct them from long guides. Link detailed architecture,
  algorithms, advanced configuration, security and deployment to the
  existing docs. Keep navigation headings stable, concise and scannable;
  use whitespace and separators where they help, not decoration.
- For optional remote access, tunnels or external services, describe the
  actual prerequisites, installation, startup order, authentication,
  connectivity check, shutdown and testing versus production boundaries.
  Never expose secrets, bypass authorization, overwrite existing user
  data or present unverified commands as tested. Preserve repository
  security, explicit consent and approval requirements.
- Adapt coverage to the repository: a library needs a minimal import/API
  example, an application needs startup and access steps, and research
  code needs a reproducible experiment sequence. Do not prescribe irrelevant
  technologies or commands merely to fill a template.
- Before completing work, trace at least the fresh-install/first-use and
  normal-use paths against the actual entry points and supported environments.
  Run safe representative commands when available; identify precisely which
  platforms, steps or live providers remain unverified. Keep the README
  synchronized with changes in dependencies, commands and configuration.

## Minimum coverage

Check and update the following, reusing the existing structure when reasonable:

1. **What it is and how to start:** purpose, intended audience, scope and limits, requirements, installation, and quick start. For scientific experiments or papers, include the exact commands, data, seeds, environment, and order needed for reproduction.
2. **How to use it:** features, public API or CLI, configuration, inputs and outputs, complete examples, and common errors.
3. **How to maintain it:** operational architecture, testing, quality, debugging, versions, deployment or packaging when applicable, and what to inspect when something fails or changes.
4. **Algorithms:** algorithms, assumptions, complexity, limitations, references, and numerical or data decisions that affect results.
5. **Repository map:** the architecture and relevant directories and files needed to locate code manually or with AI. Do not enumerate generated artifacts, caches, or trivial details.

## Procedure

1. Inventory existing documentation, entry points, APIs, tests, configuration, and user flows. Identify gaps and contradictions.
2. Choose the most natural location: README for quick start, `docs/` for extensive material, and references near code when they reduce ambiguity. Do not create a file merely to satisfy a list when a clear section in an existing document is enough.
3. Apply the operational README standard to the affected user flows. Write copyable commands and run them or mark them explicitly as unverified. Do not invent results, datasets, or performance claims.
4. Keep links, file names, APIs, and examples synchronized with code and manifests.
5. Finish with a coverage matrix showing where each minimum item is documented and what remains pending.
