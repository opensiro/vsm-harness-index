---
harness_id: freehand
project_name: FreeHand
repository: https://github.com/microsoft/FreeHand
review_ref: ba4c0a5cd185b03b1cec4a973429ff9d2a06ff0f
reviewed_at: 2026-12-03
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: —
autonomy_s3: P
autonomy_s3_star: —
autonomy_s4: A
autonomy_s5: —
---

# FreeHand

## Review boundary

- System in focus: One FreeHand installation with its headless, terminal, browser and desktop session runtimes.
- Purpose and identity: Model-directed coding with a minimal harness and user-owned workspace.
- Relevant environment: User, repositories, shell, providers and optional MCP servers.
- Standard-distribution boundary: Shipped Python runtime, session manager, local service and workbench; not other AgentOpt projects.
- Credited operating / distribution surfaces: Model/bash loop, editable transcript, interactive session portfolio and built-in commands.
- Adjacent first-party surfaces excluded from ownership: Research benchmarks, external AgentOpt projects, development/release workflows.
- First-party operating / deployment modes considered: Headless CLI, terminal, browser/desktop with concurrent sessions.
- Recursion level: One installation and its sessions, not Microsoft or repository maintainers.
- Reviewed revision: ba4c0a5cd185b03b1cec4a973429ff9d2a06ff0f
- Observation date: 2026-12-03
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

One model controls bash commands and edits its own transcript. Runtime persists context, reports usage, enforces optional limits and resumes sessions. The browser/desktop workbench presents independent sessions, usage, files, Git and interruption. Built-in slash commands expand into model messages, including project initialization and review. [src/freehand/runtime/agent.py L1662-L1696](https://github.com/microsoft/FreeHand/blob/ba4c0a5cd185b03b1cec4a973429ff9d2a06ff0f/src/freehand/runtime/agent.py#L1662-L1696); [src/freehand/runtime/agent.py L1793-L1829](https://github.com/microsoft/FreeHand/blob/ba4c0a5cd185b03b1cec4a973429ff9d2a06ff0f/src/freehand/runtime/agent.py#L1793-L1829); [docs/workbench.md L11-L51](https://github.com/microsoft/FreeHand/blob/ba4c0a5cd185b03b1cec4a973429ff9d2a06ff0f/docs/workbench.md#L11-L51); [src/freehand/usercommands.py L19-L29](https://github.com/microsoft/FreeHand/blob/ba4c0a5cd185b03b1cec4a973429ff9d2a06ff0f/src/freehand/usercommands.py#L19-L29).

## Operational model

Each model-directed coding session performs work in a selected workspace; the same installation can host multiple sessions. The operator sets commitments and supervises the active portfolio. Worktree isolation and ordinary review do not independently establish autonomous coordination or audit. The built-in project initialization command specifically writes guidance for future coding sessions.
## S1 — Operations

- State: A
- Function: Perform coding and shell-based work.
- Disturbance / variety regulated: Task, workspace and execution-result uncertainty.
- Decisive decision or feedback right: Choose actions, edit context and determine completion.
- Decision owner: Operating model.
- Supporting / enforcement mechanisms: Bash tool, transcript adoption, provider interface, optional limits and persistence.
- Closure path: Tool result enters next model call; no-tool final reply terminates the turn.
- Boundary reachability: The shipped model loop executes model-selected bash calls and loads transcript edits.
- Why this is / is not agent-owned: Removing model leaves execution and storage but no discretionary task choices.
- Evidence: [src/freehand/runtime/agent.py L999-L1040](https://github.com/microsoft/FreeHand/blob/ba4c0a5cd185b03b1cec4a973429ff9d2a06ff0f/src/freehand/runtime/agent.py#L999-L1040); [src/freehand/runtime/agent.py L1662-L1696](https://github.com/microsoft/FreeHand/blob/ba4c0a5cd185b03b1cec4a973429ff9d2a06ff0f/src/freehand/runtime/agent.py#L1662-L1696); [src/freehand/runtime/agent.py L1793-L1829](https://github.com/microsoft/FreeHand/blob/ba4c0a5cd185b03b1cec4a973429ff9d2a06ff0f/src/freehand/runtime/agent.py#L1793-L1829).
- Basis: structural
- Confidence: Medium
- Caveats: Frozen source inspection; no live provider execution.

## S2 — Coordination

- State: —
- Function: No qualifying inter-session coordination loop established.
- Disturbance / variety regulated: Parallel sessions editing overlapping files or branches.
- Decisive decision or feedback right: No agent-owned or specific constructor decision path regulating inter-session conflicts.
- Decision owner: None established.
- Supporting / enforcement mechanisms: User-selected isolated worktrees, Git conflict display, overlapping-turn undo refusal.
- Closure path: Worktree and undo safeguards constrain effects; operator resolves actual merge conflicts.
- Why this is / is not agent-owned: Isolation and deterministic refusal are safeguards; no native agent negotiation or returned corrective coordination among sessions.
- Evidence: [docs/workbench.md L22-L37](https://github.com/microsoft/FreeHand/blob/ba4c0a5cd185b03b1cec4a973429ff9d2a06ff0f/docs/workbench.md#L22-L37); [docs/workbench.md L62-L81](https://github.com/microsoft/FreeHand/blob/ba4c0a5cd185b03b1cec4a973429ff9d2a06ff0f/docs/workbench.md#L62-L81).
- Basis: structural
- Confidence: Medium
- Caveats: Frozen source inspection; no live provider execution.

### Absence scope

- Surfaces inspected: Workbench Git, worktrees, overlapping snapshot guards and session controller.
- Plausible first-party paths checked: Shared-folder collisions, isolation, merge conflicts and interruption.
- Why no material first-party path remains: The documented paths isolate work or expose conflicts to the person; they do not supply a function-specific agent coordination closure.

## S3 — Inside-and-now control

- State: P
- Function: Parent supervision of current session commitments across installation.
- Disturbance / variety regulated: Concurrent work, failed sessions, resource use and unnecessary running tasks.
- Decisive decision or feedback right: Choose which sessions continue, stop or receive new work from portfolio state.
- Decision owner: Installation operator.
- Supporting / enforcement mechanisms: Activity/task and usage views, session controller and interrupt endpoint.
- Closure path: Operator inspects current tasks and costs, chooses stop or continued work, controller cancels selected active agent or accepts new user messages.
- Boundary reachability: Shipped browser and desktop workbench enumerate sessions and expose stop.
- Whole-system current view: Session rows include busy state, status, model, cost, token counts, steps and active work.
- Current-control decision scope: Current portfolio interventions, continuation or stopping of sessions, not just model-local context management.
- Why this is / is not agent-owned: Runtime enforces interruption and reports state; human chooses portfolio intervention. The local model meter is not a whole-installation decision path.
- Evidence: [src/freehand/workbench.py L322-L348](https://github.com/microsoft/FreeHand/blob/ba4c0a5cd185b03b1cec4a973429ff9d2a06ff0f/src/freehand/workbench.py#L322-L348); [docs/workbench.md L49-L51](https://github.com/microsoft/FreeHand/blob/ba4c0a5cd185b03b1cec4a973429ff9d2a06ff0f/docs/workbench.md#L49-L51); [src/freehand/server.py L1111-L1113](https://github.com/microsoft/FreeHand/blob/ba4c0a5cd185b03b1cec4a973429ff9d2a06ff0f/src/freehand/server.py#L1111-L1113); [src/freehand/control.py L762-L778](https://github.com/microsoft/FreeHand/blob/ba4c0a5cd185b03b1cec4a973429ff9d2a06ff0f/src/freehand/control.py#L762-L778).
- Basis: structural
- Confidence: Medium
- Caveats: Frozen source inspection; no live provider execution.

## S3* — Complementary audit

- State: —
- Function: No separate complementary audit loop established.
- Disturbance / variety regulated: Incorrect completion reports and defects in changed files.
- Decisive decision or feedback right: No native distinct independent audit judgment with returned correction.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Built-in review message, diffs, snapshots, user review comments and optional suggestion model.
- Closure path: Review expands into a message to the selected model; results are ordinary conversation. Suggestions predict next user messages, not audit findings.
- Why this is / is not agent-owned: The review prompt has no separate audit actor, independence guarantee or distinct corrective routing. A human could manually construct independent review, but generic sessions do not themselves implement it.
- Evidence: [src/freehand/usercommands.py L19-L29](https://github.com/microsoft/FreeHand/blob/ba4c0a5cd185b03b1cec4a973429ff9d2a06ff0f/src/freehand/usercommands.py#L19-L29); [src/freehand/usercommands.py L68-L90](https://github.com/microsoft/FreeHand/blob/ba4c0a5cd185b03b1cec4a973429ff9d2a06ff0f/src/freehand/usercommands.py#L68-L90); [docs/workbench.md L33-L37](https://github.com/microsoft/FreeHand/blob/ba4c0a5cd185b03b1cec4a973429ff9d2a06ff0f/docs/workbench.md#L33-L37); [src/freehand/suggestions.py L14-L19](https://github.com/microsoft/FreeHand/blob/ba4c0a5cd185b03b1cec4a973429ff9d2a06ff0f/src/freehand/suggestions.py#L14-L19).
- Basis: structural
- Confidence: Medium
- Caveats: Frozen source inspection; no live provider execution.

### Absence scope

- Surfaces inspected: Review command expansion, diff comments, snapshot safeguards, suggestion model, session creation.
- Plausible first-party paths checked: Fresh-session review, review of actual uncommitted changes, suggestions, ordinary tool checks.
- Why no material first-party path remains: Review is a stored user message; no distinct auditor and returned control relation beyond manually arranging conversations.

## S4 — Outside-and-then intelligence

- State: A
- Function: Adapt later project-specific operation by deriving durable coding guidance from the repository environment.
- Disturbance / variety regulated: Differences or changes in project architecture, commands, conventions and operating requirements.
- Decisive decision or feedback right: Select relevant project knowledge and decide content of new or improved AGENTS.md.
- Decision owner: Model executing built-in /init.
- Supporting / enforcement mechanisms: Built-in command expansion, model-selected bash inspection and writes, trusted project instruction loader.
- Closure path: User invokes /init; model investigates repository and writes or improves root AGENTS.md; subsequent trusted project sessions load that guidance into initial context.
- Boundary reachability: Built-in /init message specifically directs the model to inspect and persist guidance; project instruction loading is shipped.
- External distinction: Repository structure, setup/build/lint/test commands, and conventions outside FreeHand itself.
- Future / prospective distinction: Instructions are explicitly for coding agents that work in this repository later; existing guidance may be improved.
- Adaptation option generated: Model-selected durable project guidance in root AGENTS.md.
- Path back into current capability / S3: Trusted project session initialization imports project instructions, changing subsequent operating repertoire; no separate continuous monitoring claimed.
- Why this is / is not agent-owned: User invokes the procedure, but model determines what project distinctions matter and writes the selected guidance without a separate human content approval. Generic context compaction alone is not S4.
- Evidence: [src/freehand/usercommands.py L19-L29](https://github.com/microsoft/FreeHand/blob/ba4c0a5cd185b03b1cec4a973429ff9d2a06ff0f/src/freehand/usercommands.py#L19-L29); [src/freehand/usercommands.py L68-L90](https://github.com/microsoft/FreeHand/blob/ba4c0a5cd185b03b1cec4a973429ff9d2a06ff0f/src/freehand/usercommands.py#L68-L90); [src/freehand/session.py L878-L900](https://github.com/microsoft/FreeHand/blob/ba4c0a5cd185b03b1cec4a973429ff9d2a06ff0f/src/freehand/session.py#L878-L900); [src/freehand/runtime/agent.py L1793-L1829](https://github.com/microsoft/FreeHand/blob/ba4c0a5cd185b03b1cec4a973429ff9d2a06ff0f/src/freehand/runtime/agent.py#L1793-L1829).
- Basis: structural
- Confidence: Medium
- Caveats: Frozen source inspection; no live provider execution.

## S5 — Policy and identity

- State: —
- Function: No identity or ultimate-policy issue resolution loop established.
- Disturbance / variety regulated: Project trust and configurable instructions.
- Decisive decision or feedback right: None established for runtime ultimate-policy reconciliation.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Folder trust, user/project instructions, settings and shell permission boundary.
- Closure path: Trust flag changes whether project guidance is loaded; settings change execution constraints.
- Why this is / is not agent-owned: Trust and instructions configure operation, but no runtime identity-level conflict escalation and returned ultimate policy decision is evidenced.
- Evidence: [src/freehand/session.py L781-L795](https://github.com/microsoft/FreeHand/blob/ba4c0a5cd185b03b1cec4a973429ff9d2a06ff0f/src/freehand/session.py#L781-L795); [src/freehand/session.py L878-L900](https://github.com/microsoft/FreeHand/blob/ba4c0a5cd185b03b1cec4a973429ff9d2a06ff0f/src/freehand/session.py#L878-L900); [src/freehand/workbench.py L490-L526](https://github.com/microsoft/FreeHand/blob/ba4c0a5cd185b03b1cec4a973429ff9d2a06ff0f/src/freehand/workbench.py#L490-L526).
- Basis: structural
- Confidence: Medium
- Caveats: Frozen source inspection; no live provider execution.

### Absence scope

- Surfaces inspected: Folder trust, settings, project/user instructions, workbench controls.
- Plausible first-party paths checked: Trust decisions, model-selected project guidance, human interruption and manual skills.
- Why no material first-party path remains: These are admission/configuration, adaptation or current control; no separately evidenced identity/ultimate-policy closure.

## Distributed OSS parent arrangement

The local operator governs the installation. Microsoft and contributors are outside the assessed operational boundary.

## Self-hosted and non-human modes

Headless and interactive coding share a model-directed loop; the interactive workbench adds parent-owned portfolio control.

## Recursion

Multiple sessions are operating units at the installation boundary; independently viable nested organizations are not demonstrated.

## Variety and escalation

Tool feedback, context editing, recovery and limits support S1; operator interruption supports S3. No dedicated algedonic route is established.

## Evidence gaps

Static first-party source at the frozen revision only; live model execution, independent semantic review, and external custom compositions are not claimed.
