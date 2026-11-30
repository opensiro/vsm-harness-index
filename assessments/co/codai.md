---
harness_id: codai
project_name: Codai
repository: https://github.com/meysamhadeli/codai
review_ref: 4bcf61110a259dcd2c1c17fe223e70368df2faba
reviewed_at: 2026-11-30
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: —
autonomy_s3: —
autonomy_s3_star: C
autonomy_s4: —
autonomy_s5: —
---

# Codai

## Review boundary

- System in focus: The Codai terminal client, application session and built-in model/tool runtime.
- Purpose and identity: Investigate and implement software tasks in a trusted workspace under operator-selected execution settings.
- Relevant environment: A local .NET workspace, a configured model provider, optional user-installed MCP integrations and the local shell.
- Standard-distribution boundary: Installed Codai terminal/global tool and its shipped interactive and headless modes, local session state and optional shipped delegation features.
- Credited operating / distribution surfaces: Terminal entry, CodeSession, model tool invocation, operating modes, task persistence, background specialists and shipped review/update actions.
- Adjacent first-party surfaces excluded from ownership: Repository contributor instructions, release automation, test fixtures, and arbitrary third-party skills, hooks and MCP servers.
- First-party operating / deployment modes considered: Interactive Plan and Agent modes, headless operation, isolated read-only subagents and optional background specialist teams.
- Recursion level: One Codai workspace session with its subordinate investigations.
- Reviewed revision: 4bcf61110a259dcd2c1c17fe223e70368df2faba
- Observation date: 2026-11-30
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

CodeSession manages the project conversation, modes and durable task checkpoints. The provider adapter selects runtime tool functions and wraps the model client in function invocation. Read-only child investigations have a separate model context and budget. Specialist coordination persists a board and mailbox, and the application can collect their reports. [Session and checkpoints](https://github.com/meysamhadeli/codai/blob/4bcf61110a259dcd2c1c17fe223e70368df2faba/src/Codai.Application/CodeSession.cs#L799-L856) · [Provider tool invocation](https://github.com/meysamhadeli/codai/blob/4bcf61110a259dcd2c1c17fe223e70368df2faba/src/Codai.Adapters/Providers/ChatCompletionService.cs#L64-L138) · [Child tool loop](https://github.com/meysamhadeli/codai/blob/4bcf61110a259dcd2c1c17fe223e70368df2faba/src/Codai.Application/SubAgentRunner.cs#L126-L203) · [Specialist report collection](https://github.com/meysamhadeli/codai/blob/4bcf61110a259dcd2c1c17fe223e70368df2faba/src/Codai.Application/AgentTeamCoordinator.cs#L240-L282)

## Operational model

The foreground model closes a coding request by inspecting project state, choosing applicable actions and incorporating tool results into the delivered answer or workspace change. Specialists supply scoped investigations. The operator owns trust, configuration and optional tool consent. Budget, permissions and checkpoint behavior enforce the selected envelope.

## S1 — Operations

- State: A
- Function: Complete a project investigation or a bounded coding request.
- Disturbance / variety regulated: Uncertain implementation state, tool errors and request-specific requirements.
- Decisive decision or feedback right: Choose the next source read, eligible workspace tool action or final response in light of observations.
- Decision owner: Foreground coding model.
- Supporting / enforcement mechanisms: Mode policy, project tool registry, function invocation middleware and task persistence.
- Closure path: The tool result returns to the model invocation, and CodeSession records the resulting response/task state.
- Boundary reachability: The installed CLI uses CodeSession and the provider adapter for ordinary Plan and Agent turns.
- Why this is / is not agent-owned: The model selects substantive actions and the response. The application mediates and records them.
- Evidence: [Runtime tool callback setup](https://github.com/meysamhadeli/codai/blob/4bcf61110a259dcd2c1c17fe223e70368df2faba/src/Codai.Adapters/Providers/ChatCompletionService.cs#L64-L138) · [Task completion](https://github.com/meysamhadeli/codai/blob/4bcf61110a259dcd2c1c17fe223e70368df2faba/src/Codai.Application/CodeSession.cs#L799-L856) · [Mode-specific access](https://github.com/meysamhadeli/codai/blob/4bcf61110a259dcd2c1c17fe223e70368df2faba/src/Codai.Core/Agents/AgentModePolicy.cs#L18-L55)
- Basis: explicit
- Confidence: high
- Caveats: Workspace trust and configured approvals condition actions. This is source-derived evidence.

## S2 — Coordination

- State: —
- Function: No material agentic inter-unit interference-regulation path established in the workspace session.
- Disturbance / variety regulated: Concurrent specialists can produce overlapping or conflicting reports.
- Decisive decision or feedback right: No supplied mutual adjustment decision with a return into later specialist work.
- Decision owner: No evidenced decisive owner.
- Supporting / enforcement mechanisms: Deterministic member limits, read-only tools, mailbox, board and aggregation.
- Closure path: Reports return to the parent after execution. A board assignment or status update does not change the running specialist instructions.
- Boundary reachability: The team and background manager are shipped. Their concrete paths supply delegation and status aggregation.
- Why this is / is not agent-owned: The documented paths distribute investigations and return reports.
- Evidence: [Team startup](https://github.com/meysamhadeli/codai/blob/4bcf61110a259dcd2c1c17fe223e70368df2faba/src/Codai.Application/AgentTeamCoordinator.cs#L37-L91) · [Board and mailbox](https://github.com/meysamhadeli/codai/blob/4bcf61110a259dcd2c1c17fe223e70368df2faba/src/Codai.Application/AgentTeamCoordinator.cs#L124-L215) · [Collection](https://github.com/meysamhadeli/codai/blob/4bcf61110a259dcd2c1c17fe223e70368df2faba/src/Codai.Application/AgentTeamCoordinator.cs#L240-L282) · [Read-only child boundary](https://github.com/meysamhadeli/codai/blob/4bcf61110a259dcd2c1c17fe223e70368df2faba/src/Codai.Application/SubAgentRunner.cs#L237-L266)
- Basis: structural
- Confidence: moderate
- Caveats: A parent can issue new independent task requests.

### Absence scope

- Surfaces inspected: The specialist startup, board/mailbox, result aggregation and child tool restrictions.
- Plausible first-party paths checked: Concurrent workspace effects, cross-specialist instruction changes, and reuse of colliding assignments in live execution.
- Why no material first-party path remains: Specialists are read-only, and the coordinator records or combines their outputs without a shipped actor-driven inter-specialist adjustment loop.

## S3 — Inside-and-now control

- State: —
- Function: No material whole-session current-control ownership mode independently established.
- Disturbance / variety regulated: Running task commitments, failed tool calls and competing requests for session resources.
- Decisive decision or feedback right: No shipped whole-session resource tradeoff or commitment intervention after a consolidated current operational view.
- Decision owner: No evidenced whole-session decisive owner.
- Supporting / enforcement mechanisms: Per-request governors, stored task states, team cancellation and operator permissions.
- Closure path: The foreground can plan and the application can bound or cancel a request. Those paths close at the scope of a task or selected team.
- Boundary reachability: The governor and cancellation paths are reachable during normal operation.
- Why this is / is not agent-owned: Task completion, team result collection and local permission checks implement bounded execution.
- Evidence: [Task control and checkpoints](https://github.com/meysamhadeli/codai/blob/4bcf61110a259dcd2c1c17fe223e70368df2faba/src/Codai.Application/CodeSession.cs#L799-L880) · [Tool call governor](https://github.com/meysamhadeli/codai/blob/4bcf61110a259dcd2c1c17fe223e70368df2faba/src/Codai.Core/Tools/ToolCallGovernor.cs#L91-L121) · [Team cancellation](https://github.com/meysamhadeli/codai/blob/4bcf61110a259dcd2c1c17fe223e70368df2faba/src/Codai.Application/AgentTeamCoordinator.cs#L217-L239)
- Basis: structural
- Confidence: moderate
- Caveats: An operator can stop activity and select new turns.

### Absence scope

- Surfaces inspected: Session task lifecycle, background leases, cancellation and the model tool-call guard.
- Plausible first-party paths checked: Agent-level resource arbitration, whole-session accountability and operator view-to-intervention.
- Why no material first-party path remains: The supplied paths act on a request, tool call or selected team. No retrospective allocation, reassign or commitment decision using a current whole-session view was traced.

## S3* — Complementary audit

- State: C
- Function: Commission a read-only complementary inspection of a change or implementation claim.
- Disturbance / variety regulated: Potential divergence between the producing session's account and actual repository changes.
- Decisive decision or feedback right: Configure an independent review context and decide how its direct findings change corrective work.
- Decision owner: The reviewing model judges the diff. The invoking operator composes independence and the return to correction.
- Supporting / enforcement mechanisms: The shipped review command sets Plan mode and selects direct Git and workspace evidence. Separate sessions preserve an independence boundary.
- Closure path: Findings reach the operator as a report with source references and corrective actions. The operator routes them to implementation.
- Boundary reachability: The built-in review action can run in a separate new session with the supplied non-mutating tools.
- Why this is / is not agent-owned: The audit-specific route is supplied. Establishing a separate reviewer context and acting on its report require composition.
- Evidence: [Review-specific direct access and findings](https://github.com/meysamhadeli/codai/blob/4bcf61110a259dcd2c1c17fe223e70368df2faba/src/Codai.Application/CodeSession.cs#L183-L221) · [Session modes](https://github.com/meysamhadeli/codai/blob/4bcf61110a259dcd2c1c17fe223e70368df2faba/src/Codai.Application/CodeSession.cs#L588-L639) · [Read-only mode](https://github.com/meysamhadeli/codai/blob/4bcf61110a259dcd2c1c17fe223e70368df2faba/src/Codai.Core/Agents/AgentModePolicy.cs#L18-L35)
- Basis: structural
- Confidence: moderate
- Caveats: Running review in the producing session does not establish the independence boundary.
- Claim being audited: Whether a named change introduces defects or regressions and supports the stated result.
- Ordinary reporting path: The producing session's final answer and completion checkpoint.
- Complementary access path: Git diff, Git status, untracked files and surrounding source/tests read directly in a review invocation.
- Independence boundary: A separately launched or fresh Codai session with the read-only review path and its own context, arranged by the operator.
- Who acts on findings: The operator or invoking integrator routes the report back to the implementing session.

## S4 — Outside-and-then intelligence

- State: —
- Function: No material prospective capability-modeling and adaptation loop established.
- Disturbance / variety regulated: Possible changes in user needs, tools, provider availability and packaged versions.
- Decisive decision or feedback right: No shipped prospective capability choice grounded in an external model of those changes.
- Decision owner: No evidenced decisive adaptation owner.
- Supporting / enforcement mechanisms: Version lookup and installation, provider configuration, project instructions and context compaction.
- Closure path: The update UI can install one externally selected stable version. Project guidance and context state feed the next request.
- Boundary reachability: The CLI includes the updater and workspace guidance. Their paths cover version maintenance and current task context.
- Why this is / is not agent-owned: A stable package version comparison supplies a maintenance action without prospective capability analysis or choice among adaptations.
- Evidence: [Stable-release lookup and install](https://github.com/meysamhadeli/codai/blob/4bcf61110a259dcd2c1c17fe223e70368df2faba/src/Codai.Cli/ApplicationUpdater.cs#L38-L119) · [Mode selection](https://github.com/meysamhadeli/codai/blob/4bcf61110a259dcd2c1c17fe223e70368df2faba/src/Codai.Core/Agents/AgentModePolicy.cs#L35-L55) · [Hooks](https://github.com/meysamhadeli/codai/blob/4bcf61110a259dcd2c1c17fe223e70368df2faba/docs/content/customization/hooks.mdx#L8-L43)
- Basis: structural
- Confidence: moderate
- Caveats: Package updates can change capabilities. The implementation does not model future operating requirements.

### Absence scope

- Surfaces inspected: Package updater, mode policy, project guidance and hook surfaces.
- Plausible first-party paths checked: Version selection from a registry, provider selection, reusable guidance and task-context adaptation.
- Why no material first-party path remains: The described paths do not develop adaptation options from changing external conditions and return an evaluated choice into capability control.

## S5 — Policy and identity

- State: —
- Function: No material identity or ultimate-policy decision loop established.
- Disturbance / variety regulated: Possible conflict between project rules and what the local coding system should become or permit at the ultimate-policy level.
- Decisive decision or feedback right: No shipped authority resolution for an identity/ultimate-policy matter with return into operation.
- Decision owner: No evidenced decisive authority for that distinct function.
- Supporting / enforcement mechanisms: Trust and tool consent, supplied instructions, static mode policy and bounded lifecycle hooks.
- Closure path: The harness enforces operator/workspace choices at runtime within normal requests.
- Boundary reachability: Approvals and policy configuration are shipped controls.
- Why this is / is not agent-owned: The mechanisms condition ordinary execution and workspace access.
- Evidence: [Mode and access policy](https://github.com/meysamhadeli/codai/blob/4bcf61110a259dcd2c1c17fe223e70368df2faba/src/Codai.Core/Agents/AgentModePolicy.cs#L18-L55) · [Workspace and approval description](https://github.com/meysamhadeli/codai/blob/4bcf61110a259dcd2c1c17fe223e70368df2faba/README.md#L27-L35) · [Lifecycle policy hooks](https://github.com/meysamhadeli/codai/blob/4bcf61110a259dcd2c1c17fe223e70368df2faba/docs/content/customization/hooks.mdx#L8-L43)
- Basis: structural
- Confidence: moderate
- Caveats: Repository governance and operator ownership of the machine lie outside this recursion.

### Absence scope

- Surfaces inspected: Modes, permissions, project instruction handling and lifecycle hooks.
- Plausible first-party paths checked: A policy dispute reaching an ultimate owner and a returned identity decision superseding operative constraints.
- Why no material first-party path remains: The inspected paths apply configured constraints or task-level consents. They do not supply a distinct authority loop for identity or ultimate policy.

## Recursion

Read-only specialists operate below the workspace session. Their nested model/tool loops return reports into foreground coding work. The user and the external model provider are outside the assessed session recursion.

## Variety and escalation

Tool allowlists, request budgets, warnings, cancellation and checkpoint state absorb ordinary disturbances. Optional human tool approval returns a local execution decision.

## Evidence gaps

Pinned source and relevant shipped documentation were inspected. No live provider run or independently executed semantic review was used. The audit constructor depends on a fresh review context and an integrator acting on findings.
