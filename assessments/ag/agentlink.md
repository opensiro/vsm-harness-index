---
harness_id: agentlink
project_name: AgentLink
repository: https://github.com/reefbarman/agentlink
review_ref: 65ba9b07d462d4fec6b34e5fcd3279a87b994ac2
reviewed_at: 2026-12-05
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: C
autonomy_s3: A(P)
autonomy_s3_star: A
autonomy_s4: P
autonomy_s5: —
---

# AgentLink

## Review boundary

- System in focus: An AgentLink-managed coding workspace in the native VS Code or self-hosted Assistant mode.
- Purpose and identity: Implement and verify coding changes with paced model work, scoped delegation and operator supervision.
- Relevant environment: Workspace/repository, model providers, developer/operator, editor support and external plugin sources.
- Standard-distribution boundary: Native VS Code extension and supported Assistant server, packaged runner and review tool paths.
- Credited operating / distribution surfaces: Model-action loop, foreground and background control, workspace mutation coordination, server exact-commit review and VS Code plugin adoption.
- Adjacent first-party surfaces excluded from ownership: Provider internals, external ACP product governance, AgentLink contributor CI, and narrower Desktop/CLI and Node SDK previews are outside the credited modes.
- First-party operating / deployment modes considered: Native VS Code Orchestrate and ordinary coding, and self-hosted Assistant with isolated repository tasks.
- Recursion level: One coding workspace and its leased or isolated subordinate task sessions.
- Reviewed revision: 65ba9b07d462d4fec6b34e5fcd3279a87b994ac2
- Observation date: 2026-12-05
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The main tool kernel acts through native host capabilities and persists session state. The VS Code manager gates workspace mutation by write scope, while the self-hosted server can run a separate coding task and different-provider reviewer in its clone. The extension supports reviewed package adoption. [packages/core/src/turnKernel.ts](https://github.com/reefbarman/agentlink/blob/65ba9b07d462d4fec6b34e5fcd3279a87b994ac2/packages/core/src/turnKernel.ts#L1182-L1290), [src/agent/AgentSessionManager.ts](https://github.com/reefbarman/agentlink/blob/65ba9b07d462d4fec6b34e5fcd3279a87b994ac2/src/agent/AgentSessionManager.ts#L1740-L1817), [apps/server/README.md](https://github.com/reefbarman/agentlink/blob/65ba9b07d462d4fec6b34e5fcd3279a87b994ac2/apps/server/README.md#L694-L708), [resources/builtin-skills/documentation/references/customization.md](https://github.com/reefbarman/agentlink/blob/65ba9b07d462d4fec6b34e5fcd3279a87b994ac2/resources/builtin-skills/documentation/references/customization.md#L67-L85)

## Operational model

A foreground model chooses how to implement or delegate workspace work. Scoped agents perform substantial subordinate tasks. The human operator can see activity and stop or redirect current commitments, and the server reviewer has a distinct claim and context. [packages/core/src/systemPromptSections.ts](https://github.com/reefbarman/agentlink/blob/65ba9b07d462d4fec6b34e5fcd3279a87b994ac2/packages/core/src/systemPromptSections.ts#L397-L410), [packages/core/src/systemPromptSections.ts](https://github.com/reefbarman/agentlink/blob/65ba9b07d462d4fec6b34e5fcd3279a87b994ac2/packages/core/src/systemPromptSections.ts#L1032-L1048), [apps/server/README.md](https://github.com/reefbarman/agentlink/blob/65ba9b07d462d4fec6b34e5fcd3279a87b994ac2/apps/server/README.md#L615-L635), [apps/server/src/taskRunner.ts](https://github.com/reefbarman/agentlink/blob/65ba9b07d462d4fec6b34e5fcd3279a87b994ac2/apps/server/src/taskRunner.ts#L588-L646)

## S1 — Operations

- State: A
- Function: Complete a requested coding change or source investigation from observed workspace state.
- Disturbance / variety regulated: Code structure, diagnostic observations, tools, tests, and task-dependent execution errors.
- Decisive decision or feedback right: Select concrete workspace actions and finish or continue based on observed tool outcomes.
- Decision owner: The active coding model in the foreground or commissioned task session.
- Supporting / enforcement mechanisms: Agent kernel, native file/terminal tools, diagnostics, session store and approvals.
- Closure path: The kernel executes admissible tool calls and includes results in the subsequent model turn. The server task records its concrete changes and branch outcome.
- Boundary reachability: The same main agent capability is bound to the native extension and the installed self-hosted task flows.
- Why this is / is not agent-owned: Without the operating model the host executes and records typed actions, but cannot select a task-specific next action.
- Evidence: [README.md](https://github.com/reefbarman/agentlink/blob/65ba9b07d462d4fec6b34e5fcd3279a87b994ac2/README.md#L17-L33), [packages/core/src/turnKernel.ts](https://github.com/reefbarman/agentlink/blob/65ba9b07d462d4fec6b34e5fcd3279a87b994ac2/packages/core/src/turnKernel.ts#L1182-L1290), [apps/server/README.md](https://github.com/reefbarman/agentlink/blob/65ba9b07d462d4fec6b34e5fcd3279a87b994ac2/apps/server/README.md#L695-L701)
- Basis: structural
- Confidence: high
- Caveats: Credentials and configured providers are environmental dependencies. The described operator gates continue to constrain individual actions.

## S2 — Coordination

- State: C
- Function: Attenuate competing mutation by independently acting writers in a common workspace.
- Disturbance / variety regulated: An ancestor's broad mutation lease or another agent's overlapping delegated paths can block a child writer or cause conflicting edits.
- Decisive decision or feedback right: Structure separate assignments with scoped ownership, then use runtime admission and leases to defer conflicting writers or reject an unscoped child.
- Decision owner: The foreground composer selects owned paths for subordinate assignments, and the host enforces lease settlement.
- Supporting / enforcement mechanisms: Per-writer declared paths, ancestor lease checks, overlap-sensitive queue, and visible waiting status.
- Closure path: Conflicting unscoped acquisition returns a concrete scope/wait distinction. A queued writer receives blocker state and can proceed after its lease is acquired.
- Boundary reachability: The VS Code session manager uses the same workspace coordinator during foreground and background mutation paths.
- Why this is / is not agent-owned: The host supplies a function-specific interference feedback mechanism around composed write scopes. Generic parallel launch is outside the S2 witness.
- Evidence: [packages/core/src/systemPromptSections.ts](https://github.com/reefbarman/agentlink/blob/65ba9b07d462d4fec6b34e5fcd3279a87b994ac2/packages/core/src/systemPromptSections.ts#L397-L408), [src/agent/AgentSessionManager.ts](https://github.com/reefbarman/agentlink/blob/65ba9b07d462d4fec6b34e5fcd3279a87b994ac2/src/agent/AgentSessionManager.ts#L1740-L1817), [apps/server/README.md](https://github.com/reefbarman/agentlink/blob/65ba9b07d462d4fec6b34e5fcd3279a87b994ac2/apps/server/README.md#L606-L622)
- Basis: structural
- Confidence: medium
- Caveats: The positive VS Code witness concerns path-level mutation interference. It does not imply semantic patch conflict resolution across arbitrary tasks.

- Distinct S1 units: Foreground and delegated model-owned writer sessions with separate task scopes.
- Inter-S1 disturbance: Two active decision-makers could mutate overlapping paths or a broad ancestor lease could block a child.
- Attenuating coordination relation: Enforce scoped mutation leases, disjoint owned paths and a returned conflict when an unscoped descendant cannot write.
- Feedback into subsequent S1 behaviour: Queue status names the blocker. Release enables a waiting writer, and ancestor conflict feedback tells the foreground to rescope or wait.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The lease and feedback turn another operating unit's occupied scope into an explicit condition for the writer's subsequent behavior.

## S3 — Inside-and-now control

- State: A(P)
- Function: Regulate the current workspace undertaking across live agent work and commitments.
- Disturbance / variety regulated: A delegated lane can become obsolete, conflict, stall or require redirection. A server task can run too long or need intervention.
- Decisive decision or feedback right: Choose which current lane continues independently, is stopped, or is integrated or followed up.
- Decision owner: The native foreground orchestrator model in AgentLink mode. The authorized operator holds a separate intervention path.
- Supporting / enforcement mechanisms: Agent status and bounded results, activity shelf, server task board and Inbox, scoped stop, steering and resumption.
- Closure path: Foreground controls apply to real child sessions and return outcomes. Operator Stop, Resume or Keep going changes active commitments or monitoring state.
- Boundary reachability: Native agent tools are shipped with the foreground guide. The server and editor expose corresponding populated operator supervision surfaces.
- Why this is / is not agent-owned: The foreground model selects commitments under its current view. The operator path obtains current status and supplies its own separate action.
- Evidence: [packages/core/src/systemPromptSections.ts](https://github.com/reefbarman/agentlink/blob/65ba9b07d462d4fec6b34e5fcd3279a87b994ac2/packages/core/src/systemPromptSections.ts#L397-L408), [packages/core/src/systemPromptSections.ts](https://github.com/reefbarman/agentlink/blob/65ba9b07d462d4fec6b34e5fcd3279a87b994ac2/packages/core/src/systemPromptSections.ts#L1032-L1048), [apps/server/README.md](https://github.com/reefbarman/agentlink/blob/65ba9b07d462d4fec6b34e5fcd3279a87b994ac2/apps/server/README.md#L615-L635), [apps/server/README.md](https://github.com/reefbarman/agentlink/blob/65ba9b07d462d4fec6b34e5fcd3279a87b994ac2/apps/server/README.md#L703-L711)
- Basis: structural
- Confidence: medium
- Caveats: The claim applies to active task/workspace control. Final external repository publication and maintainer acceptance have separate authority.

- Whole-system current view: Foreground goal, committed tasks, child phase/status and results, with the owner-facing tasks and Inbox projections in the parent mode.
- Current-control decision scope: Continue, stop, rescope or revise active work and choose further commitment based on current outcomes.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Foreground native orchestrator model | Live child status or returned result changes the work plan | Model checks current state and decides to kill, integrate or continue a lane. The native runtime changes child lifecycle or presents the result. | [packages/core/src/systemPromptSections.ts](https://github.com/reefbarman/agentlink/blob/65ba9b07d462d4fec6b34e5fcd3279a87b994ac2/packages/core/src/systemPromptSections.ts#L397-L408), [packages/core/src/systemPromptSections.ts](https://github.com/reefbarman/agentlink/blob/65ba9b07d462d4fec6b34e5fcd3279a87b994ac2/packages/core/src/systemPromptSections.ts#L1041-L1044) |
| Parent (`P`) | Authorized workspace operator | Active status, stuck notification, or result needing direction | Operator stops or steers a child, or stops or resumes a listed task. The result is retained in the task and activity view. | [apps/server/README.md](https://github.com/reefbarman/agentlink/blob/65ba9b07d462d4fec6b34e5fcd3279a87b994ac2/apps/server/README.md#L615-L635), [apps/server/README.md](https://github.com/reefbarman/agentlink/blob/65ba9b07d462d4fec6b34e5fcd3279a87b994ac2/apps/server/README.md#L703-L711) |

## S3* — Complementary audit

- State: A
- Function: Independently audit whether the currently accepted implementation commit satisfies its coding task.
- Disturbance / variety regulated: The implementation chat can report completion while actual files omit required behavior or contain defects.
- Decisive decision or feedback right: Read the implementation's actual diff and relevant files and choose evidence-backed blocking findings or approval.
- Decision owner: A fresh reviewer model on a different configured provider in the server task mode.
- Supporting / enforcement mechanisms: Commit-bound source diff, separate read-only session, structured evidence and bounded corrective runner.
- Closure path: Blocking findings feed a corrective implementation turn. Any replacement commit gets newly bound validation/review, and open results remain visible.
- Boundary reachability: The server task runner instantiates this route normally after implementation and obtains the reviewer from configured providers.
- Why this is / is not agent-owned: The runner enforces read-only context and carries the verdict. The distinct reviewer makes the audit judgment.
- Evidence: [apps/server/src/taskReview.ts](https://github.com/reefbarman/agentlink/blob/65ba9b07d462d4fec6b34e5fcd3279a87b994ac2/apps/server/src/taskReview.ts#L11-L44), [apps/server/src/taskReview.ts](https://github.com/reefbarman/agentlink/blob/65ba9b07d462d4fec6b34e5fcd3279a87b994ac2/apps/server/src/taskReview.ts#L67-L116), [apps/server/src/taskRunner.ts](https://github.com/reefbarman/agentlink/blob/65ba9b07d462d4fec6b34e5fcd3279a87b994ac2/apps/server/src/taskRunner.ts#L588-L650), [apps/server/src/taskRunner.ts](https://github.com/reefbarman/agentlink/blob/65ba9b07d462d4fec6b34e5fcd3279a87b994ac2/apps/server/src/taskRunner.ts#L748-L772), [apps/server/README.md](https://github.com/reefbarman/agentlink/blob/65ba9b07d462d4fec6b34e5fcd3279a87b994ac2/apps/server/README.md#L700-L706)
- Basis: structural
- Confidence: high
- Caveats: The reviewer must be available. The runtime can reach a ready state with open findings after bounded fixes, and a distinct authorized manual publish choice exists.

- Claim being audited: The implementation commit is fit for the task objective and follow-up constraints.
- Ordinary reporting path: Implementation chat final response, task state and ordinary validation output.
- Complementary access path: Read-only direct access to the actual clone/files, commit range and diff.
- Independence boundary: New chat on a different provider, with the original objective and direct Git evidence. It does not share the implementer's interaction history.
- Who acts on findings: The task runner returns blocking findings for bounded rework and gates automatic publication on exact-head approved review.

## S4 — Outside-and-then intelligence

- State: P
- Function: Adopt external plugin capabilities for subsequent VS Code workspace work.
- Disturbance / variety regulated: An external repository or archive can provide new tools and workflows or alter an installed package's observed contents and requested components.
- Decisive decision or feedback right: Select an inspected candidate generation, decide its scope and whether to activate it, and choose a rollback when required.
- Decision owner: The VS Code workspace operator.
- Supporting / enforcement mechanisms: Bounded staged acquisition, manifest and digest evidence, explicit preview, package store and enabled-generation registry.
- Closure path: The returned Install and Enable choice records the selected digest as enabled and later runtime surfaces load the managed immutable generation.
- Boundary reachability: The built-in Agent Plugin manager supports install, update and rollback in the credited extension mode.
- Why this is / is not agent-owned: The registry verifies and enacts the selection. The human decides whether the external capability enters future operation.
- Evidence: [resources/builtin-skills/documentation/references/customization.md](https://github.com/reefbarman/agentlink/blob/65ba9b07d462d4fec6b34e5fcd3279a87b994ac2/resources/builtin-skills/documentation/references/customization.md#L67-L85), [src/agent/AgentPluginManagerHost.ts](https://github.com/reefbarman/agentlink/blob/65ba9b07d462d4fec6b34e5fcd3279a87b994ac2/src/agent/AgentPluginManagerHost.ts#L417-L455), [src/agent/AgentPluginManagerHost.ts](https://github.com/reefbarman/agentlink/blob/65ba9b07d462d4fec6b34e5fcd3279a87b994ac2/src/agent/AgentPluginManagerHost.ts#L477-L555), [src/core/agentPlugins/runtimeProjection.ts](https://github.com/reefbarman/agentlink/blob/65ba9b07d462d4fec6b34e5fcd3279a87b994ac2/src/core/agentPlugins/runtimeProjection.ts#L12-L34)
- Basis: structural
- Confidence: medium
- Caveats: This grade concerns reviewed extension adoption. Server watches can surface external changes but their notification does not itself adopt a future operating change.

- External distinction: External plugin manifests and revisions with potentially changed skills, hooks and MCP components.
- Future / prospective distinction: The owner previews whether the capability should be available on subsequent workspace runs.
- Adaptation option generated: An inspected package generation with a digest, component list, project or global scope, and enablement or rollback decision.
- Path back into current capability / S3: The enabled registry generation determines the managed extension components the runtime can use.

## S5 — Policy and identity

- State: —
- Function: No supplied adjudication of ultimate workspace identity or policy was established.
- Disturbance / variety regulated: The workspace may need to resolve inconsistent long-term objectives or a contested mandate.
- Decisive decision or feedback right: No supported distinct identity-level adjudication decision and return was found.
- Decision owner: No S5 owner established for the credited workspace modes.
- Supporting / enforcement mechanisms: Operator configuration, scoped approvals, repository-specific validation and publishing terms, and workspace instructions.
- Closure path: Persisted settings affect task dispatch, approval and publication about present work. Project directions enter tool context.
- Boundary reachability: Local and server configuration can be changed through their supplied paths.
- Why this is / is not agent-owned: Available choices grant current authority or add particular capabilities. The reviewed loop has no distinct ultimate mandate decision.
- Evidence: [apps/server/README.md](https://github.com/reefbarman/agentlink/blob/65ba9b07d462d4fec6b34e5fcd3279a87b994ac2/apps/server/README.md#L579-L604), [apps/server/README.md](https://github.com/reefbarman/agentlink/blob/65ba9b07d462d4fec6b34e5fcd3279a87b994ac2/apps/server/README.md#L694-L705), [resources/builtin-skills/documentation/references/customization.md](https://github.com/reefbarman/agentlink/blob/65ba9b07d462d4fec6b34e5fcd3279a87b994ac2/resources/builtin-skills/documentation/references/customization.md#L61-L85)
- Basis: structural
- Confidence: medium
- Caveats: Human and organizational authority for the underlying repositories remains real but sits beyond this workspace evidence.

### Absence scope

- Surfaces inspected: Workspace authorization and approval modes, repository task/publish configuration, instructions, package declarations and enablement.
- Plausible first-party paths checked: Workspace authority and persistent publishing terms as potential ultimate-policy cases, plus extension and scope changes.
- Why no material first-party path remains: The reviewed paths set local access, task checks and capability choices and enforce them in work. They do not adjudicate a dispute about the workspace's enduring purpose or policy owner.

## Recursion

The foreground and each bounded background writer operate at a task recursion. The managed task reviewer has distinct scope and access. Provider and hosting organization decisions fall outside the workspace system.

## Variety and escalation

Native diagnostic and tool results feed S1. Path-lease conflicts and task settlement expose interference or control exceptions. Exact-commit findings return corrective variety to the implementer.

## Evidence gaps

Pinned static source only. No live model, hosted task, marketplace fetch or external publication was exercised. The scope does not borrow functionality from the preview clients.
