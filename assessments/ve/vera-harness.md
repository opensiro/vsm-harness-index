---
harness_id: vera-harness
project_name: Vera Harness
repository: https://github.com/Aiden-ML/Vera-Harness
review_ref: f8c21e97230aa7092f6f6cf905d2f134416ec47c
reviewed_at: 2026-12-04
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: —
autonomy_s3: P
autonomy_s3_star: C
autonomy_s4: —
autonomy_s5: —
---

# Vera Harness

## Review boundary

- System in focus: An installed VERA task cell, including the main agent and explicitly composed delegated roles.
- Purpose and identity: Perform user-directed workspace and assistant tasks through the shared Python Runtime.
- Relevant environment: Operator, task workspace, model provider, shell or chosen sandbox, and optional channel/memory/tool providers.
- Standard-distribution boundary: First-party CLI, desktop service, terminal and channel/scheduler entry points using the shared Runtime.
- Credited operating / distribution surfaces: Default tool-calling agent, role configuration and desktop reviewer template, session state and interruption, scheduling adapters and optional memory.
- Adjacent first-party surfaces excluded from ownership: Evolution runs a separate source experiment with its own optimizer, archive and selection. Its accepted candidates do not enter the installed Runtime directly. Benchmarks, test fixtures and production release authority are adjacent.
- First-party operating / deployment modes considered: Terminal and desktop interactive turns, read-only planning, configured subagents, incoming channels and configured scheduled turns. Examined optional taskboard adapter and versioned evolution boundary.
- Recursion level: One main-agent task cell with its delegated children, not the software project or experiment fleet.
- Reviewed revision: f8c21e97230aa7092f6f6cf905d2f134416ec47c
- Observation date: 2026-12-04
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The Runtime binds a model, environment and registry before launching the DefaultAgent-derived loop. The desktop tracks one worker per active session. When roles are composed, subagent_run blocks until an independently initialized child returns. CLI, desktop, channel and schedules share tools and execution abstractions. [docs/architecture.md](https://github.com/Aiden-ML/Vera-Harness/blob/f8c21e97230aa7092f6f6cf905d2f134416ec47c/docs/architecture.md); [src/vera/runtime.py](https://github.com/Aiden-ML/Vera-Harness/blob/f8c21e97230aa7092f6f6cf905d2f134416ec47c/src/vera/runtime.py#L100-L180); [src/vera/agents/default.py](https://github.com/Aiden-ML/Vera-Harness/blob/f8c21e97230aa7092f6f6cf905d2f134416ec47c/src/vera/agents/default.py#L113-L204); [src/vera/agents/subagents.py](https://github.com/Aiden-ML/Vera-Harness/blob/f8c21e97230aa7092f6f6cf905d2f134416ec47c/src/vera/agents/subagents.py#L168-L235); [docs/frontend-integration.md](https://github.com/Aiden-ML/Vera-Harness/blob/f8c21e97230aa7092f6f6cf905d2f134416ec47c/docs/frontend-integration.md#L70-L86)

## Operational model

The parent model selects task actions and optional delegation. Each configured child independently chooses its own tool actions within the delegated task. Tool dispatch, budgets and queueing enforce constraints. Desktop users can interrupt the present task and prioritize a new input. [src/vera/agents/default.py](https://github.com/Aiden-ML/Vera-Harness/blob/f8c21e97230aa7092f6f6cf905d2f134416ec47c/src/vera/agents/default.py#L161-L204); [src/vera/agents/subagents.py](https://github.com/Aiden-ML/Vera-Harness/blob/f8c21e97230aa7092f6f6cf905d2f134416ec47c/src/vera/agents/subagents.py#L168-L235); [src/vera/desktop/sessions.py](https://github.com/Aiden-ML/Vera-Harness/blob/f8c21e97230aa7092f6f6cf905d2f134416ec47c/src/vera/desktop/sessions.py#L176-L213)

## S1 — Operations

- State: A
- Function: Complete user-directed workspace tasks via native tool use.
- Disturbance / variety regulated: Task uncertainty, tool results and execution failures.
- Decisive decision or feedback right: Choose actions from the model context and continue on their observed outputs.
- Decision owner: Active task agent in a configured tool-calling model.
- Supporting / enforcement mechanisms: Runtime registry, workspace/sandbox, approval callbacks, limit checks and saved trajectories.
- Closure path: The model produces actions, the registry executes them and outputs return as observation messages for the next step. A submitted result yields a terminal receipt.
- Boundary reachability: Task cells use the shared default loop. Interactive, configured delegated and scheduled workers instantiate supported modes.
- Why this is / is not agent-owned: The registry cannot choose the sequence of actions when model discretion is removed.
- Evidence: [src/vera/agents/default.py](https://github.com/Aiden-ML/Vera-Harness/blob/f8c21e97230aa7092f6f6cf905d2f134416ec47c/src/vera/agents/default.py#L113-L159); [src/vera/agents/default.py](https://github.com/Aiden-ML/Vera-Harness/blob/f8c21e97230aa7092f6f6cf905d2f134416ec47c/src/vera/agents/default.py#L161-L204); [src/vera/runtime.py](https://github.com/Aiden-ML/Vera-Harness/blob/f8c21e97230aa7092f6f6cf905d2f134416ec47c/src/vera/runtime.py#L100-L180)
- Basis: structural
- Confidence: medium
- Caveats: Independent model availability and permissions bound actual execution.

## S2 — Coordination

- State: —
- Function: No supplied inter-unit regulation demonstrated in the declared task cell.
- Disturbance / variety regulated: Potential conflict among agents over workspace/actions.
- Decisive decision or feedback right: No distinct inter-unit corrective decision surfaced.
- Decision owner: No evidenced owner.
- Supporting / enforcement mechanisms: Synchronous subagent dispatch, parent permission reuse, job occurrence claiming and per-task duplicate guard.
- Closure path: Child results return to the parent as task outputs. Duplicate scheduling is prevented by a deterministic reservation.
- Boundary reachability: No material S2 closure found between autonomous work units.
- Why this is / is not agent-owned: Subagent dispatch waits at the caller and uses one delegated task. Job claims prevent re-running the same occurrence without assessing conflict among distinct unit commitments.
- Evidence: [docs/subagents.md](https://github.com/Aiden-ML/Vera-Harness/blob/f8c21e97230aa7092f6f6cf905d2f134416ec47c/docs/subagents.md#L43-L47); [src/vera/agents/subagents.py](https://github.com/Aiden-ML/Vera-Harness/blob/f8c21e97230aa7092f6f6cf905d2f134416ec47c/src/vera/agents/subagents.py#L168-L235); [src/vera/scheduler/store.py](https://github.com/Aiden-ML/Vera-Harness/blob/f8c21e97230aa7092f6f6cf905d2f134416ec47c/src/vera/scheduler/store.py#L181-L235); [src/vera/desktop/taskboard_execution.py](https://github.com/Aiden-ML/Vera-Harness/blob/f8c21e97230aa7092f6f6cf905d2f134416ec47c/src/vera/desktop/taskboard_execution.py#L47-L69)
- Basis: structural
- Confidence: medium
- Caveats: Shared environments could experience contention across independently configured runs.

### Absence scope

- Surfaces inspected: Subagents, independent desktop workers, persistent scheduler and optional taskboard execution.
- Plausible first-party paths checked: Synchronous delegation on a shared workspace, scheduling collisions and board re-dispatch.
- Why no material first-party path remains: Blocking returns a child result to the main S1. Claims and duplicate guards regulate execution of a single job or task identity and supply no returned inter-unit coordination decision.

## S3 — Inside-and-now control

- State: P
- Function: Regulate current task-cell commitments when progress requires intervention.
- Disturbance / variety regulated: An ongoing task may consume time or pursue a commitment contrary to the operator's current priorities.
- Decisive decision or feedback right: Abort current execution and prioritize a different instruction for the cell.
- Decision owner: Desktop operator with decision right over the task session.
- Supporting / enforcement mechanisms: Streamed task/tool output, session state, cancellation tree and persisted priority queue.
- Closure path: Interrupt places the incoming instruction at the front of the queue, stops the active worker, settles its pending approvals and operates on the prioritized instruction next.
- Boundary reachability: The first-party session API and desktop frontend expose active task observation and interruption in ordinary use.
- Why this is / is not agent-owned: The operator chooses the replacement commitment. Limits and worker lifecycle enforce it, and the task agent chooses its operational actions.
- Evidence: [docs/frontend-integration.md](https://github.com/Aiden-ML/Vera-Harness/blob/f8c21e97230aa7092f6f6cf905d2f134416ec47c/docs/frontend-integration.md#L70-L86); [src/vera/desktop/sessions.py](https://github.com/Aiden-ML/Vera-Harness/blob/f8c21e97230aa7092f6f6cf905d2f134416ec47c/src/vera/desktop/sessions.py#L176-L213); [src/vera/desktop/sessions.py](https://github.com/Aiden-ML/Vera-Harness/blob/f8c21e97230aa7092f6f6cf905d2f134416ec47c/src/vera/desktop/sessions.py#L459-L509)
- Basis: structural
- Confidence: medium
- Caveats: The parent mode is local to the task. Approval of one tool or scheduler capacity is insufficient by itself.
- Whole-system current view: Current session input, worker state, streamed task/tool history and pending work. A synchronous child is inside the owned worker lifecycle.
- Current-control decision scope: Stop or continue a current task-cell commitment and give a replacement input priority over queued work.

## S3* — Complementary audit

- State: C
- Function: Construct a complementary inspection of the main agent's implementation using a separate role.
- Disturbance / variety regulated: Producer-reported completion may conceal defects, untested paths or broken invariants.
- Decisive decision or feedback right: Issue independent source-based findings on a named change, returned to the supervising task for action.
- Decision owner: Opt-in Code reviewer child, composed and invoked by an operator or main task with review scope.
- Supporting / enforcement mechanisms: Packaged Code reviewer preset, fresh model/context, project readers and subagent result channel.
- Closure path: A user applies and enables the reviewer template. A scoped review request is delegated to the child. The child reads artifacts directly, returns line-level findings via subagent_finish, and its result is available to the main task to revise work or take the findings to the operator.
- Boundary reachability: The desktop preset maps Read, Glob and Grep into the role. The shared Runtime registers project readers and the subagent tool when the role is enabled.
- Why this is / is not agent-owned: The reviewer model issues the judgment. The user must compose the role and review input; a default session has no mandatory review trigger.
- Evidence: [desktop/src/renderer/src/components/settings/subagents/subagent-presets.ts](https://github.com/Aiden-ML/Vera-Harness/blob/f8c21e97230aa7092f6f6cf905d2f134416ec47c/desktop/src/renderer/src/components/settings/subagents/subagent-presets.ts#L48-L66); [desktop/src/renderer/src/components/settings/subagents/SubagentEditor.tsx](https://github.com/Aiden-ML/Vera-Harness/blob/f8c21e97230aa7092f6f6cf905d2f134416ec47c/desktop/src/renderer/src/components/settings/subagents/SubagentEditor.tsx#L32-L91); [src/vera/runtime.py](https://github.com/Aiden-ML/Vera-Harness/blob/f8c21e97230aa7092f6f6cf905d2f134416ec47c/src/vera/runtime.py#L151-L178); [docs/subagents.md](https://github.com/Aiden-ML/Vera-Harness/blob/f8c21e97230aa7092f6f6cf905d2f134416ec47c/docs/subagents.md#L3-L18); [src/vera/agents/subagents.py](https://github.com/Aiden-ML/Vera-Harness/blob/f8c21e97230aa7092f6f6cf905d2f134416ec47c/src/vera/agents/subagents.py#L168-L235)
- Basis: structural
- Confidence: medium
- Caveats: The shared workspace and provider are compatible with fresh review context. Read access is scoped by the role, and the closure depends on composition of a task with a review and response obligation.
- Claim being audited: Correctness of the main agent's identified change, including defects and missing test coverage.
- Ordinary reporting path: Main task transcript and result returned from its own model tool loop.
- Complementary access path: Preset Read, Glob and Grep enable direct examination of named source and surrounding callers independently of the producer's report.
- Independence boundary: Fresh model instance, independent context and review-specific role with artifact readers using the same workspace.
- Who acts on findings: The calling task gets severity-ordered findings as its subagent observation. It can revise the change or return findings to the operator within an explicitly composed review task.

## S4 — Outside-and-then intelligence

- State: —
- Function: No supplied prospective intelligence closure over this cell's current operational capability.
- Disturbance / variety regulated: Changing external tool/model ecosystem and revisions to harness capability.
- Decisive decision or feedback right: No live task actor decides and returns a prospective harness adaptation.
- Decision owner: No decision owner established in this boundary.
- Supporting / enforcement mechanisms: Optional Hindsight context, Skills and models, separately invoked evolution experiment.
- Closure path: Memory and tools inform current task execution. Experimental selection feeds the next experimental optimizer and does not change installed VERA.
- Boundary reachability: No adoption link from the experiment into the running task cell is provided.
- Why this is / is not agent-owned: Experiment capability selection applies to its own archived generations. Promotion of a product change specifically follows an external PR and release process.
- Evidence: [src/vera/agents/hindsight.py](https://github.com/Aiden-ML/Vera-Harness/blob/f8c21e97230aa7092f6f6cf905d2f134416ec47c/src/vera/agents/hindsight.py#L45-L85); [docs/frontend-integration.md](https://github.com/Aiden-ML/Vera-Harness/blob/f8c21e97230aa7092f6f6cf905d2f134416ec47c/docs/frontend-integration.md#L58-L66); [docs/evolution.md](https://github.com/Aiden-ML/Vera-Harness/blob/f8c21e97230aa7092f6f6cf905d2f134416ec47c/docs/evolution.md#L3-L15); [docs/evolution.md](https://github.com/Aiden-ML/Vera-Harness/blob/f8c21e97230aa7092f6f6cf905d2f134416ec47c/docs/evolution.md#L121-L144)
- Basis: structural
- Confidence: medium
- Caveats: The documented experiment is itself a materially different candidate system-in-focus.

### Absence scope

- Surfaces inspected: Runtime context and Skills, desktop configuration, externally operated evolution command, evaluator and export boundary.
- Plausible first-party paths checked: Reflect memory, prospective source rewrites, validation selection and export into a production task branch.
- Why no material first-party path remains: Task context augments existing work. Experimental winner selection returns only to the next archived experiment. The installed task cell receives no built-in policy decision or capability transplant from it.

## S5 — Policy and identity

- State: —
- Function: No supplied adjudication of ultimate policy or identity within the cell.
- Disturbance / variety regulated: Disagreement about purpose, governing rules or acceptable scope.
- Decisive decision or feedback right: No runtime path that elevates an identity issue to an ultimate authority and applies that decision.
- Decision owner: No evidenced S5 owner in this cell.
- Supporting / enforcement mechanisms: User-authored rules, model and necessary permission policy, plan/goal constraints and configuration overlays.
- Closure path: Saved rules can be rendered into task input. Tool approval governs local action and cancellation governs a current task.
- Boundary reachability: No documented runtime identity decision loop.
- Why this is / is not agent-owned: The owner supplies task rules and permissions as configuration, while individual approvals and task redirections concern current work.
- Evidence: [docs/frontend-integration.md](https://github.com/Aiden-ML/Vera-Harness/blob/f8c21e97230aa7092f6f6cf905d2f134416ec47c/docs/frontend-integration.md#L60-L66); [src/vera/user_context.py](https://github.com/Aiden-ML/Vera-Harness/blob/f8c21e97230aa7092f6f6cf905d2f134416ec47c/src/vera/user_context.py#L96-L111); [docs/frontend-integration.md](https://github.com/Aiden-ML/Vera-Harness/blob/f8c21e97230aa7092f6f6cf905d2f134416ec47c/docs/frontend-integration.md#L76-L97); [src/vera/runtime.py](https://github.com/Aiden-ML/Vera-Harness/blob/f8c21e97230aa7092f6f6cf905d2f134416ec47c/src/vera/runtime.py#L69-L83)
- Basis: structural
- Confidence: medium
- Caveats: Rules may reflect decisions made externally. That does not evidence an in-boundary escalation and return contract.

### Absence scope

- Surfaces inspected: Global rules/memory, runtime config, task approval/interrupt and explicit plan/goal workflows.
- Plausible first-party paths checked: Persistent rule editing, model/permission assignment and operator clarifications.
- Why no material first-party path remains: These set constraints or settle actions. No first-party owner receives and resolves an identity dispute as such and returns that authoritative resolution to the running task cell.

## Recursion

The main task cell includes the explicitly delegated child when it is configured. Standalone worker management, replay tools, the external taskboard and project release governance are outside this cell's operational authority.

## Variety and escalation

The desktop can show pending approvals and status for the current agent. Operator intervention can stop and reprioritize the active cell. Child results return to the invoking context; there is no separate identity-level escalation path evidenced.

## Evidence gaps

Static source assessment at the frozen revision. No live model or desktop run was used. Reviewer C is supported in the opt-in project-reader configuration. The source experiment was reviewed only to verify its separation from live installed capability.
