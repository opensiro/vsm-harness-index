---
harness_id: abacus
project_name: Abacus
repository: https://github.com/empero-org/abacus
review_ref: f14a3292680867dd619a44e437b2d31b3b34f623
reviewed_at: 2026-11-29
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: A
autonomy_s3: A(P)
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---

# Abacus

## Review boundary

- System in focus: One Abacus coding session, including the worktree workers it directly launches.
- Purpose and identity: Carry out a workspace coding objective through the shipped model and tool loop.
- Relevant environment: Local terminal or desktop/app-server client, a Git workspace for workers, and an eligible inference provider.
- Standard-distribution boundary: The Rust binary, its built-in services and worker runtime, plus hooks shipped in the native session.
- Credited operating / distribution surfaces: Terminal and headless entries, model and tool loop, worktree workers, goal state and local control paths.
- Adjacent first-party surfaces excluded from ownership: Repository CI, contributor governance, optional external MCP/plugin implementations and remote service internals.
- First-party operating / deployment modes considered: Terminal AUTO and YOLO, terminal persistent goal and HEADLESS goal execution. The app server corroborates exposure of the same runtime.
- Recursion level: One coding session with subordinate worktree operations.
- Reviewed revision: f14a3292680867dd619a44e437b2d31b3b34f623
- Observation date: 2026-11-29
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The Rust runtime runs provider turns, dispatches tool calls and returns execution results to the transcript. Standard services expose workspace tools, persistent goals, memories, optional profiles and delegation. An optional isolated worktree worker receives a narrow role and returns a report and patch. The application stores goal state and can start a further model turn after an ordinary turn ends.

## Operational model

The main agent owns its coding actions. General workers own their assigned worktree operations. The runtime supplies worktree isolation, patch applicability checks and the repeat-turn machinery. The local operator provides the starting objective and holds a separate current-goal intervention path.

## S1 — Operations

- State: A
- Function: Perform user-directed coding work.
- Disturbance / variety regulated: Workspace uncertainty, tool outcomes and execution errors.
- Decisive decision or feedback right: Select workspace actions and decide the response to their results.
- Decision owner: The main coding agent and the worker on its assigned operation.
- Supporting / enforcement mechanisms: Provider client, tool dispatcher, session mode and bounded execution.
- Closure path: Tool results enter the transcript seen by the next model turn, and completion returns the resulting response.
- Boundary reachability: The standard CLI and headless modes call the shipped turn runtime.
- Why this is / is not agent-owned: The turn selects tools and consumes results directly in the installed application.
- Evidence: [src/agent.rs](https://github.com/empero-org/abacus/blob/f14a3292680867dd619a44e437b2d31b3b34f623/src/agent.rs#L517-L549), [src/agent.rs](https://github.com/empero-org/abacus/blob/f14a3292680867dd619a44e437b2d31b3b34f623/src/agent.rs#L613-L825), [src/subagent.rs](https://github.com/empero-org/abacus/blob/f14a3292680867dd619a44e437b2d31b3b34f623/src/subagent.rs#L543-L590).
- Basis: structural
- Confidence: high
- Caveats: Operator configuration and selected tool approvals constrain execution.

## S2 — Coordination

- State: A
- Function: Coordinate contributions of parallel coding workers when their patches compete for the same workspace.
- Disturbance / variety regulated: Workers derived from one baseline can produce overlapping changes that cannot both be applied cleanly.
- Decisive decision or feedback right: Choose work partitioning and which worktree results to integrate or repair when they collide.
- Decision owner: The main coding agent. Workers can also directly contact peers.
- Supporting / enforcement mechanisms: Worktree isolation, a bounded parallel pool, sequential application checks and the worker messaging registry.
- Closure path: An unapplicable patch is reported to the main agent, which can redirect a worker or resolve the overlap before continuing.
- Boundary reachability: The model sees the built-in spawn and messaging tools in the standard workspace session.
- Why this is / is not agent-owned: The parent agent chooses task scopes and repair, while Git checks enforce whether a patch can be applied.
- Evidence: [src/subagent.rs](https://github.com/empero-org/abacus/blob/f14a3292680867dd619a44e437b2d31b3b34f623/src/subagent.rs#L191-L219), [src/subagent.rs](https://github.com/empero-org/abacus/blob/f14a3292680867dd619a44e437b2d31b3b34f623/src/subagent.rs#L268-L312), [src/subagent.rs](https://github.com/empero-org/abacus/blob/f14a3292680867dd619a44e437b2d31b3b34f623/src/subagent.rs#L367-L409), [src/subagent.rs](https://github.com/empero-org/abacus/blob/f14a3292680867dd619a44e437b2d31b3b34f623/src/subagent.rs#L987-L1007), [README.md](https://github.com/empero-org/abacus/blob/f14a3292680867dd619a44e437b2d31b3b34f623/README.md#L377-L386).
- Basis: structural
- Confidence: medium
- Caveats: The source establishes a collision path, with no observed live contention trace.
- Distinct S1 units: Parallel general workers operating in independent worktrees.
- Inter-S1 disturbance: Concurrent edits to the same base can conflict during application to the shared workspace.
- Attenuating coordination relation: The main agent sets separable scopes and optional apply, and can message or resume workers when application feedback identifies conflict.
- Feedback into subsequent S1 behaviour: The failed patch result is returned with worker identity and can change assignments or the next repair action.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The shipped worktree and patch-result path identifies and suppresses a concrete collision between concurrent work products.

## S3 — Inside-and-now control

- State: A(P)
- Function: Regulate the active session-wide goal across turns and subordinate work.
- Disturbance / variety regulated: An ordinary turn can end with the broader goal still open, blocked or fulfilled.
- Decisive decision or feedback right: Decide that the current goal is complete, paused or should continue.
- Decision owner: The model in the goal-agent mode. The session operator separately controls the active goal in the interactive mode.
- Supporting / enforcement mechanisms: Goal persistence, repeat-turn schedule, status display and idle-turn protection.
- Closure path: A model goal-state update or operator pause/resume/edit changes the goal state read before subsequent turns.
- Boundary reachability: The standard terminal and headless goal entry points supply this path.
- Why this is / is not agent-owned: The model evaluates objective state and requests completion or pause. The operator path independently changes the persistent commitment.
- Evidence: [src/goal.rs](https://github.com/empero-org/abacus/blob/f14a3292680867dd619a44e437b2d31b3b34f623/src/goal.rs#L112-L153), [src/goal.rs](https://github.com/empero-org/abacus/blob/f14a3292680867dd619a44e437b2d31b3b34f623/src/goal.rs#L181-L225), [src/headless.rs](https://github.com/empero-org/abacus/blob/f14a3292680867dd619a44e437b2d31b3b34f623/src/headless.rs#L166-L203), [README.md](https://github.com/empero-org/abacus/blob/f14a3292680867dd619a44e437b2d31b3b34f623/README.md#L368-L375).
- Basis: structural
- Confidence: high
- Caveats: The goal guard also pauses idle loops mechanically. It supplies enforcement and failure recovery.
- Whole-system current view: The active goal and its iteration count are loaded into the session prompt, with the session transcript and worker results providing current work status.
- Current-control decision scope: Continue, pause or end the current session-wide commitment. The interactive operator can also revise or clear it.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Main coding agent | The active objective remains open across turn boundaries | The model records completion or pause. Goal state determines whether a further turn starts. | [src/goal.rs](https://github.com/empero-org/abacus/blob/f14a3292680867dd619a44e437b2d31b3b34f623/src/goal.rs#L181-L225), [src/headless.rs](https://github.com/empero-org/abacus/blob/f14a3292680867dd619a44e437b2d31b3b34f623/src/headless.rs#L166-L203) |
| Parent (`P`) | Local session operator | The visible goal requires interruption, revision or resumption | The operator updates persisted goal state and later turns follow it. | [README.md](https://github.com/empero-org/abacus/blob/f14a3292680867dd619a44e437b2d31b3b34f623/README.md#L368-L375), [src/goal.rs](https://github.com/empero-org/abacus/blob/f14a3292680867dd619a44e437b2d31b3b34f623/src/goal.rs#L112-L153) |

## S3* — Complementary audit

- State: —
- Function: Complement regular session reporting with independent inspection of completed operational effects.
- Disturbance / variety regulated: A reported outcome may diverge from what happened in the workspace.
- Decisive decision or feedback right: Independent audit verdict on a realized operational outcome.
- Decision owner: No owner established for a shipped, audit-specific outcome loop.
- Supporting / enforcement mechanisms: AUTO reviewer, worker isolation and read-only explore capabilities.
- Closure path: No dedicated post-action discrepancy loop was found.
- Boundary reachability: The explored facilities are supplied in the standard session.
- Why this is / is not agent-owned: AUTO decides permission from proposed actions and conversation context. Explore is generic delegated investigation.
- Evidence: [src/safety.rs](https://github.com/empero-org/abacus/blob/f14a3292680867dd619a44e437b2d31b3b34f623/src/safety.rs#L374-L451), [src/agent.rs](https://github.com/empero-org/abacus/blob/f14a3292680867dd619a44e437b2d31b3b34f623/src/agent.rs#L1183-L1221), [src/subagent.rs](https://github.com/empero-org/abacus/blob/f14a3292680867dd619a44e437b2d31b3b34f623/src/subagent.rs#L543-L588).
- Basis: structural
- Confidence: medium
- Caveats: An operator can commission an independent read-only inspection task using generic facilities.

### Absence scope

- Surfaces inspected: AUTO reviewer input construction, turn gating and worktree explore role.
- Plausible first-party paths checked: Independent outcome audit via reviewer provider, read-only workers and patch checks.
- Why no material first-party path remains: AUTO gates prospective tool effects. A generic investigate worker and patch applicability checks supply no authored claim-to-reality audit loop.

## S4 — Outside-and-then intelligence

- State: —
- Function: Prospective adaptation of the session's organizational capability to external change.
- Disturbance / variety regulated: Future shifts in the workspace environment or role requirements.
- Decisive decision or feedback right: Choose and install an adaptation in response to outside-and-then evidence.
- Decision owner: No function-specific decision owner found at the session boundary.
- Supporting / enforcement mechanisms: Workspace memory, skill/config editing, model profiles and release update mechanism.
- Closure path: No shipped adaptive decision chain was found connecting an external prospective assessment to a changed operating capability.
- Boundary reachability: These supporting surfaces are present in the installed application.
- Why this is / is not agent-owned: Persisting task facts and exposing deployment controls do not establish the prospective adaptation loop.
- Evidence: [README.md](https://github.com/empero-org/abacus/blob/f14a3292680867dd619a44e437b2d31b3b34f623/README.md#L219-L264), [README.md](https://github.com/empero-org/abacus/blob/f14a3292680867dd619a44e437b2d31b3b34f623/README.md#L388-L409), [src/update.rs](https://github.com/empero-org/abacus/blob/f14a3292680867dd619a44e437b2d31b3b34f623/src/update.rs#L1-L18), [src/agent.rs](https://github.com/empero-org/abacus/blob/f14a3292680867dd619a44e437b2d31b3b34f623/src/agent.rs#L1438-L1453).
- Basis: structural
- Confidence: medium
- Caveats: Local memory can inform later work. Product upgrades and profile picks remain available to the operator.

### Absence scope

- Surfaces inspected: Memory context, model profiles, skills and first-party update command.
- Plausible first-party paths checked: Whether external observations generate a capability option with a decisive owner and return into current operation.
- Why no material first-party path remains: Memory feeds context, profiles and skills are operator/tool settings, and release update discovers and installs a newer package without a session-owned prospective capability decision.

## S5 — Policy and identity

- State: —
- Function: Set and return the assessed session's identity or ultimate policy.
- Disturbance / variety regulated: Conflicts over standing purpose or authority.
- Decisive decision or feedback right: Resolve ultimate policy at the assessed recursion.
- Decision owner: No first-party decisive identity loop established.
- Supporting / enforcement mechanisms: Permission modes, profiles and user task input.
- Closure path: The shipped permission paths shape tool authorization and current operations.
- Boundary reachability: AUTO and YOLO are available in standard operation.
- Why this is / is not agent-owned: Operator permission decisions regulate tool effects, and goal commands regulate the current commitment.
- Evidence: [README.md](https://github.com/empero-org/abacus/blob/f14a3292680867dd619a44e437b2d31b3b34f623/README.md#L88-L100), [README.md](https://github.com/empero-org/abacus/blob/f14a3292680867dd619a44e437b2d31b3b34f623/README.md#L219-L264), [src/agent.rs](https://github.com/empero-org/abacus/blob/f14a3292680867dd619a44e437b2d31b3b34f623/src/agent.rs#L1175-L1221).
- Basis: structural
- Confidence: medium
- Caveats: Maintainer release governance and local operator setup exist outside the claimed session identity loop.

### Absence scope

- Surfaces inspected: Permission modes, profile roles, active goal and user approval.
- Plausible first-party paths checked: Whether the user/reviewer path reaches and changes standing identity or ultimate-policy authority.
- Why no material first-party path remains: Mode changes select enforcement and a reviewer, and the current objective can change without a function-specific ultimate authority loop.

## Distributed OSS parent arrangement

The parent claim applies to the local session operator and current commitment only. Independent contributors and the project maintainers do not supply a shared organizational parent loop for local sessions.

## Self-hosted and non-human modes

Terminal and headless goals use the same source-backed state and repeat-turn machinery. AUTO permissions can refer specific tool decisions to the operator. YOLO changes permission enforcement.

## Recursion

Worker nesting is bounded by the packaged worker role and does not establish an independently viable recursion.

## Variety and escalation

Worktree collision, failed tools, blocked effects, idle goals and missing user decisions are handled through reports, continuation, pause and explicit operator input.

## Evidence gaps

Static first-party source review at the frozen ref. No provider-backed model session, live contention or empirical review reliability measurement was performed.
