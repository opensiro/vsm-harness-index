---
harness_id: codant
project_name: Codant
repository: https://github.com/devnomad-byte/codant
review_ref: d129353b7e98ad7b584dd7f226f481b280c5fb55
reviewed_at: 2026-12-08
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: A
autonomy_s3: A(P)
autonomy_s3_star: A
autonomy_s4: —
autonomy_s5: —
---

# Codant

## Review boundary

- System in focus: A local Codant swarm executing a root task and its descendants, using its daemon-owned task bus and supported operator controls.
- Purpose and identity: Deliver repository investigations and checked code changes through role-specific model agents and durable task evidence.
- Relevant environment: User goals, workspace files and Git, model endpoints, configured check adapters, tool sandbox and operator.
- Standard-distribution boundary: Shipped core ant runtime, API daemon wiring, pheromone/task bus, checker and memory/skill mechanisms, CLI/TUI; external model and MCP internals excluded.
- Credited operating / distribution surfaces: packages/core/src/ant, bus, model, memory, skills, sandbox; packages/api/src/default-swarm.ts and scout/session/task RPC surfaces; packages/cli/src/tui.
- Adjacent first-party surfaces excluded from ownership: Upstream development, tests and release tooling; optional external systems' internal agents.
- First-party operating / deployment modes considered: Read-only plan/scout, worker sessions and checked hunt tasks, bounded delegated child swarm, direct operator session controls, optional background memory and skill operations.
- Recursion level: Root task swarm and its operational units within one locally operated runtime; not the upstream maintainer organization or unrelated root tasks.
- Reviewed revision: d129353b7e98ad7b584dd7f226f481b280c5fb55
- Observation date: 2026-12-08
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Daemon composition initializes the task bus, model client, registry, scheduler, memory and ScoutRuntime. Root/child workers receive role-appropriate tools, task/acceptance, execution leases and model context. The parent model proposes bounded assignments via spawn_ant, observes wait receipts and may retry with changed method or abandon a failed required child. Scheduler evaluates capacity, write reservations, budget, alarm concentration and learned thresholds deterministically; finalization deposits result facts and trail/doubt back into the parent. Collaboration tools allow permitted peers to exchange findings, with receipts distinguishing delivery from actual inclusion. A separate Soldier receives the complete task/candidate diff in a fresh request and returns structured verdicts; critical findings block validation before publication. TUI exposes the original task tree and evidence, and session controls allow intervention. [packages/api/src/default-swarm.ts](https://github.com/devnomad-byte/codant/blob/d129353b7e98ad7b584dd7f226f481b280c5fb55/packages/api/src/default-swarm.ts); [packages/core/src/ant/worker-task.ts](https://github.com/devnomad-byte/codant/blob/d129353b7e98ad7b584dd7f226f481b280c5fb55/packages/core/src/ant/worker-task.ts); [packages/api/src/scout-subtasks.ts](https://github.com/devnomad-byte/codant/blob/d129353b7e98ad7b584dd7f226f481b280c5fb55/packages/api/src/scout-subtasks.ts); [packages/api/src/scout-subtask-finalization.ts](https://github.com/devnomad-byte/codant/blob/d129353b7e98ad7b584dd7f226f481b280c5fb55/packages/api/src/scout-subtask-finalization.ts); [packages/api/src/scout-review.ts](https://github.com/devnomad-byte/codant/blob/d129353b7e98ad7b584dd7f226f481b280c5fb55/packages/api/src/scout-review.ts); [packages/cli/src/tui/task-view.ts](https://github.com/devnomad-byte/codant/blob/d129353b7e98ad7b584dd7f226f481b280c5fb55/packages/cli/src/tui/task-view.ts).

## Operational model

Distinct worker and scout agents own coding and investigation outcomes; each works with a task scope, role and live lease. Parent model has discretion over decomposition and recovery of its current commitment. Deterministic scheduler and bus enforce scope, budgets, cancellation and acceptance, not autonomous model judgment. Human operator can observe the task tree and direct/cancel work. Nurse memory is supporting learning infrastructure; separate Soldier owns complementary review judgment.

## S1 — Operations

- State: A
- Function: Produce code changes and read-only investigations against task acceptance.
- Disturbance / variety regulated: Unknown source state, tool errors, changing findings and task requirements.
- Decisive decision or feedback right: Choose investigation, edits, commands and subsequent responses to tool observations.
- Decision owner: Each operational worker/scout model.
- Supporting / enforcement mechanisms: Native task loop, role tool scope, model binding, leases, permissions and sandbox.
- Closure path: WorkerTask binds model, constructs task context, sends model request, records tool calls/results and continues toward answer or bounded completion.
- Boundary reachability: Default swarm wires ScoutRuntime and TaskExecutor; worker factory creates WorkerAnt and worker invokes native runWorkerTask; no custom external agent needed.
- Why this is / is not agent-owned: Model chooses task actions; bus and policy enforce authority and completion constraints.
- Evidence: [packages/api/src/default-swarm.ts](https://github.com/devnomad-byte/codant/blob/d129353b7e98ad7b584dd7f226f481b280c5fb55/packages/api/src/default-swarm.ts); [packages/api/src/scout-worker.ts](https://github.com/devnomad-byte/codant/blob/d129353b7e98ad7b584dd7f226f481b280c5fb55/packages/api/src/scout-worker.ts); [packages/core/src/ant/worker.ts](https://github.com/devnomad-byte/codant/blob/d129353b7e98ad7b584dd7f226f481b280c5fb55/packages/core/src/ant/worker.ts); [packages/core/src/ant/worker-task.ts](https://github.com/devnomad-byte/codant/blob/d129353b7e98ad7b584dd7f226f481b280c5fb55/packages/core/src/ant/worker-task.ts); [packages/core/src/ant/caste.ts](https://github.com/devnomad-byte/codant/blob/d129353b7e98ad7b584dd7f226f481b280c5fb55/packages/core/src/ant/caste.ts)
- Basis: explicit
- Confidence: high
- Caveats: Configured model and relevant sandbox/check support required; no live execution trial.

## S2 — Coordination

- State: A
- Function: Coordinate distinct agents operating on shared repository and task-tree dependencies.
- Disturbance / variety regulated: Intersecting write reservations and parent/ancestor scope conflicts; agents lacking findings obtained by peers.
- Decisive decision or feedback right: Parent model chooses child role, task and declared write scope; on conflicting/rejected work, choose parent execution, changed method or abandonment. Authorized agents decide which findings to hand off to related workers.
- Decision owner: Parent worker and collaborating models for discretionary scope/handoff decisions; deterministic scheduler for gate enforcement.
- Supporting / enforcement mechanisms: File scope reservations, scheduler queue, lease, parent feedback, direct messaging with receipts and bounded threshold updates.
- Closure path: Agent submits spawn_ant with explicit files and acceptance. Native scheduler queues intersecting work or rejects ancestor conflict, returns reason. Parent can revise task decomposition or choose own execution; child result facts return to parent; eligible peers can send findings that become recipient model input. Released reservations trigger queue re-evaluation.
- Boundary reachability: Default daemon injects delegation bridge and collaboration when enabled; worker role exposes native tools; ScoutSubtasks evaluates/reserves actual write domain and returns status; model-driven scope choice is shipped.
- Why this is / is not agent-owned: The parent selects scopes and corrective response, and peers select actual coordination messages. The scheduler's learned threshold, file mutex and capacity gate are deterministic mechanisms, not credited as agentic owners.
- Evidence: [packages/core/src/ant/delegate.ts 131-212](https://github.com/devnomad-byte/codant/blob/d129353b7e98ad7b584dd7f226f481b280c5fb55/packages/core/src/ant/delegate.ts#L131-L212); [packages/core/src/ant/scheduler.ts 233-310](https://github.com/devnomad-byte/codant/blob/d129353b7e98ad7b584dd7f226f481b280c5fb55/packages/core/src/ant/scheduler.ts#L233-L310); [packages/api/src/scout-subtasks.ts 407-510](https://github.com/devnomad-byte/codant/blob/d129353b7e98ad7b584dd7f226f481b280c5fb55/packages/api/src/scout-subtasks.ts#L407-L510); [packages/api/src/scout-subtask-decisions.ts 292-379](https://github.com/devnomad-byte/codant/blob/d129353b7e98ad7b584dd7f226f481b280c5fb55/packages/api/src/scout-subtask-decisions.ts#L292-L379); [packages/api/src/scout-subtask-finalization.ts](https://github.com/devnomad-byte/codant/blob/d129353b7e98ad7b584dd7f226f481b280c5fb55/packages/api/src/scout-subtask-finalization.ts); [packages/core/src/ant/collaboration.ts](https://github.com/devnomad-byte/codant/blob/d129353b7e98ad7b584dd7f226f481b280c5fb55/packages/core/src/ant/collaboration.ts); [packages/core/src/ant/caste.ts](https://github.com/devnomad-byte/codant/blob/d129353b7e98ad7b584dd7f226f481b280c5fb55/packages/core/src/ant/caste.ts)
- Basis: structural
- Confidence: medium
- Caveats: A is scoped to model-selected inter-agent task/scope adaptation and handoffs, not deterministic admission timing. Delivery receipt does not prove comprehension; no live conflict test.
- Distinct S1 units: Independent worker/scout child agents with their own task, model execution and role scope.
- Inter-S1 disturbance: Parallel writes can collide; required child may request an ancestor-held write domain; findings needed by a sibling.
- Attenuating coordination relation: Scope-aware task declarations, explicit conflict feedback, parent rescoping/own execution and model-selected peer evidence handoff; serial reservations enforce.
- Feedback into subsequent S1 behaviour: Queue/decline reason and returned child facts guide next parent action; accepted peer data can enter recipient model request; reservation release changes ensuing execution.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The native delegation contract specifically requests files for parallel-write protection and returns intersecting scope reasons; the parent can choose how to resolve that interaction.

## S3 — Inside-and-now control

- State: A(P)
- Function: Control current root-task commitments and recover or terminate failed task-tree work.
- Disturbance / variety regulated: Failed required children, budget/capacity pressure, unresolved alarms, changing current requirements and interrupted work.
- Decisive decision or feedback right: Root parent model selects assignments and, after a failed required child, chooses changed-method retry or explicit abandonment of the commitment. In supervised mode operator observes root/descendants and chooses interruption, steering or changed follow-up work.
- Decision owner: Parent worker model for bounded delegated task tree; legitimate workspace operator in parent-controlled mode.
- Supporting / enforcement mechanisms: Task history, leases, current child status/receipts, budget and cancellation gates, TUI task browser, session interruption and queued/steered inputs.
- Closure path: Parent receives result/settlement evidence, chooses retry with reason/method change and durable decision ID or abandons; bus atomically replaces effective dependency or records cancellation of parent tree. Parent mode: operator inspects actual task tree, selects interrupt or revised follow-up; native session control applies to current session/task and next operation receives user input.
- Boundary reachability: Native worker tools expose wait/retry/abandon and daemon integrates ScoutSubtasks. CLI task view presents original task state; session control RPC dispatches interruption and input controls into the session runtime.
- Why this is / is not agent-owned: The model chooses how to change or terminate its delegated commitment, not just a fixed retry count. Human in direct mode owns discretionary interruption/revised scope; scheduler and bus only enforce current decisions.
- Evidence: [packages/core/src/ant/delegate.ts](https://github.com/devnomad-byte/codant/blob/d129353b7e98ad7b584dd7f226f481b280c5fb55/packages/core/src/ant/delegate.ts); [packages/api/src/scout-subtask-decisions.ts](https://github.com/devnomad-byte/codant/blob/d129353b7e98ad7b584dd7f226f481b280c5fb55/packages/api/src/scout-subtask-decisions.ts); [packages/api/src/scout-subtask-finalization.ts](https://github.com/devnomad-byte/codant/blob/d129353b7e98ad7b584dd7f226f481b280c5fb55/packages/api/src/scout-subtask-finalization.ts); [packages/api/src/scout-cancellation.ts](https://github.com/devnomad-byte/codant/blob/d129353b7e98ad7b584dd7f226f481b280c5fb55/packages/api/src/scout-cancellation.ts); [packages/api/src/session-control-rpc.ts](https://github.com/devnomad-byte/codant/blob/d129353b7e98ad7b584dd7f226f481b280c5fb55/packages/api/src/session-control-rpc.ts); [packages/api/src/session-input-control.ts](https://github.com/devnomad-byte/codant/blob/d129353b7e98ad7b584dd7f226f481b280c5fb55/packages/api/src/session-input-control.ts); [packages/cli/src/tui/task-view.ts](https://github.com/devnomad-byte/codant/blob/d129353b7e98ad7b584dd7f226f481b280c5fb55/packages/cli/src/tui/task-view.ts)
- Basis: structural
- Confidence: medium
- Caveats: Root task recursion only. Deterministic budget and threshold adaptation not independent S3 agent. Cancellation acceptance is not physical convergence; operator parent mode is actual direct supervision, not per-tool permission.
- Whole-system current view: Current root task, effective child dependencies, attempt histories, retained results, wait/settlement receipts, task tree status and evidence.
- Current-control decision scope: Current task allocation, required dependency recovery, abandonment/cancellation and follow-up changes.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Parent worker model | Child fails or returned status requires revised action | Choose reasoned retry or abandon; bus records replacement dependency or cancellation and returns receipt | [packages/core/src/ant/delegate.ts](https://github.com/devnomad-byte/codant/blob/d129353b7e98ad7b584dd7f226f481b280c5fb55/packages/core/src/ant/delegate.ts); [packages/api/src/scout-subtask-decisions.ts](https://github.com/devnomad-byte/codant/blob/d129353b7e98ad7b584dd7f226f481b280c5fb55/packages/api/src/scout-subtask-decisions.ts) |
| Parent (`P`) | Workspace operator | Observed current root task/child state and desired intervention | Inspect task view, interrupt or submit revised work; session control changes ongoing or subsequent operation | [packages/cli/src/tui/task-view.ts](https://github.com/devnomad-byte/codant/blob/d129353b7e98ad7b584dd7f226f481b280c5fb55/packages/cli/src/tui/task-view.ts); [packages/api/src/session-control-rpc.ts](https://github.com/devnomad-byte/codant/blob/d129353b7e98ad7b584dd7f226f481b280c5fb55/packages/api/src/session-control-rpc.ts); [packages/api/src/session-input-control.ts](https://github.com/devnomad-byte/codant/blob/d129353b7e98ad7b584dd7f226f481b280c5fb55/packages/api/src/session-input-control.ts) |

## S3* — Complementary audit

- State: A
- Function: Challenge producer's candidate correctness and acceptance claims through separate model judgment.
- Disturbance / variety regulated: False completion, hidden regressions, safety/correctness defects and changed candidate identity.
- Decisive decision or feedback right: Soldier issues structured pass/warn/fail findings from actual full candidate diff; fail or critical finding blocks candidate.
- Decision owner: Independent Soldier model request, separate from worker's producing context.
- Supporting / enforcement mechanisms: Candidate/lease identity checks, full diff hash, schema validation, configured checks, certificate and alarm enforcement.
- Closure path: Host constructs actual complete candidate diff, registers Soldier, invokes reviewDiff with task/acceptance and fresh messages, persists hash-bound report; fail/critical deposits alarm and throws before checked candidate publication, otherwise host runs checks on the exact candidate.
- Boundary reachability: Checked hunt path and ScoutReview invoke native reviewDiff automatically before candidate validation; soldier requires no developer-authored reviewer.
- Why this is / is not agent-owned: Model owns the substantive defect judgment; fixed critical/fail rejection and certificate checks enforce its findings.
- Evidence: [packages/api/src/scout-review.ts 101-200](https://github.com/devnomad-byte/codant/blob/d129353b7e98ad7b584dd7f226f481b280c5fb55/packages/api/src/scout-review.ts#L101-L200); [packages/core/src/ant/soldier.ts 47-111](https://github.com/devnomad-byte/codant/blob/d129353b7e98ad7b584dd7f226f481b280c5fb55/packages/core/src/ant/soldier.ts#L47-L111); [packages/api/src/scout-candidate-diff.ts](https://github.com/devnomad-byte/codant/blob/d129353b7e98ad7b584dd7f226f481b280c5fb55/packages/api/src/scout-candidate-diff.ts); [packages/api/src/scout-change-review.ts](https://github.com/devnomad-byte/codant/blob/d129353b7e98ad7b584dd7f226f481b280c5fb55/packages/api/src/scout-change-review.ts)
- Basis: explicit
- Confidence: high
- Caveats: Fresh context means not inherited worker trajectory, not necessarily a different model/provider. Large complete diff can fail closed; no empirical audit reliability claim.
- Claim being audited: Candidate changes satisfy task acceptance without material defects.
- Ordinary reporting path: Worker task response, task acceptance and candidate output.
- Complementary access path: Host builds complete actual candidate diff directly from retained artifacts and binds evidence to candidate hashes, not solely worker report.
- Independence boundary: reviewDiff creates its own system/user messages, no producer history or editing tools; Soldier registered separately.
- Who acts on findings: ScoutReview host enforces critical/fail as alarm and block; producer/parent must address blocked outcome or stop.

## S4 — Outside-and-then intelligence

- State: —
- Function: Prospective environmental intelligence and adaptation of future swarm capability not established.
- Disturbance / variety regulated: Provider failures, task outcomes, lessons and available skills.
- Decisive decision or feedback right: No evidenced prospective capability choice from external environmental alternatives returned to organizational control.
- Decision owner: Not established.
- Supporting / enforcement mechanisms: Threshold reinforcement, capacity adaptation, Nurse memory pipeline, skill import/publication.
- Closure path: Scheduler adjusts bounded dispatch threshold from success/failure; memory and skill packages can affect later task context. No shipped prospective external appraisal/choice-to-capability loop demonstrated.
- Why this is / is not agent-owned: Feedback rules are deterministic; memory extraction and operationally invoked skill tools are not an identified strategic adaptation owner.
- Evidence: [packages/core/src/ant/scheduler.ts](https://github.com/devnomad-byte/codant/blob/d129353b7e98ad7b584dd7f226f481b280c5fb55/packages/core/src/ant/scheduler.ts); [packages/api/src/scout-subtask-finalization.ts](https://github.com/devnomad-byte/codant/blob/d129353b7e98ad7b584dd7f226f481b280c5fb55/packages/api/src/scout-subtask-finalization.ts); [packages/core/src/model/capacity-adaptive.ts](https://github.com/devnomad-byte/codant/blob/d129353b7e98ad7b584dd7f226f481b280c5fb55/packages/core/src/model/capacity-adaptive.ts); [packages/core/src/memory/scheduler.ts](https://github.com/devnomad-byte/codant/blob/d129353b7e98ad7b584dd7f226f481b280c5fb55/packages/core/src/memory/scheduler.ts); [packages/core/src/memory/task-pipeline.ts](https://github.com/devnomad-byte/codant/blob/d129353b7e98ad7b584dd7f226f481b280c5fb55/packages/core/src/memory/task-pipeline.ts); [packages/core/src/ant/skill-import-action.ts](https://github.com/devnomad-byte/codant/blob/d129353b7e98ad7b584dd7f226f481b280c5fb55/packages/core/src/ant/skill-import-action.ts); [packages/core/src/ant/skill-publish-action.ts](https://github.com/devnomad-byte/codant/blob/d129353b7e98ad7b584dd7f226f481b280c5fb55/packages/core/src/ant/skill-publish-action.ts)
- Basis: structural
- Confidence: medium
- Caveats: Memory and skill reuse materially change future inputs, but no specific prospective intelligence decision loop evidenced.

### Absence scope

- Surfaces inspected: Scheduler reinforcement and provider adaptation, Nurse memory extraction/commit, skill registry/import/publication, native worker and role configuration.
- Plausible first-party paths checked: Learned role thresholds, provider capacity feedback, reusable memory/antibody, imported and authored skill packages and user-scope publication.
- Why no material first-party path remains: These handle current execution feedback or persist reusable context/capability on a tool request; no specific prospective environmental option appraisal and organizational adaptation decision-return path is established.

## S5 — Policy and identity

- State: —
- Function: No established ultimate-policy or identity decision loop at root swarm recursion.
- Disturbance / variety regulated: Authority boundaries, permission modes and command approvals constrain work.
- Decisive decision or feedback right: No identity-level conflict resolution or ultimate-purpose decision returned as policy established.
- Decision owner: No S5 owner established; operator owns ordinary tool permissions.
- Supporting / enforcement mechanisms: Role prompts, permission ceilings, user approval, persisted exact command rules and revocation.
- Closure path: Mode changes constrain current tasks; remembered exact command/cwd grants affect future matching commands; neither demonstrates ultimate identity or policy issue resolution.
- Why this is / is not agent-owned: Rule matching is bounded operational authorization, not discretion over purpose/identity. Agent cannot enlarge its inherited ceiling.
- Evidence: [packages/core/src/ant/caste.ts](https://github.com/devnomad-byte/codant/blob/d129353b7e98ad7b584dd7f226f481b280c5fb55/packages/core/src/ant/caste.ts); [packages/core/src/ant/session-permission-modes.ts](https://github.com/devnomad-byte/codant/blob/d129353b7e98ad7b584dd7f226f481b280c5fb55/packages/core/src/ant/session-permission-modes.ts); [packages/api/src/session-control-rpc.ts](https://github.com/devnomad-byte/codant/blob/d129353b7e98ad7b584dd7f226f481b280c5fb55/packages/api/src/session-control-rpc.ts); [packages/api/src/command-rule-rpc.ts](https://github.com/devnomad-byte/codant/blob/d129353b7e98ad7b584dd7f226f481b280c5fb55/packages/api/src/command-rule-rpc.ts); [packages/api/src/scout-approvals.ts](https://github.com/devnomad-byte/codant/blob/d129353b7e98ad7b584dd7f226f481b280c5fb55/packages/api/src/scout-approvals.ts); [packages/core/src/sandbox/command-rule-schema.ts](https://github.com/devnomad-byte/codant/blob/d129353b7e98ad7b584dd7f226f481b280c5fb55/packages/core/src/sandbox/command-rule-schema.ts); [packages/core/src/sandbox/command-rule-store.ts](https://github.com/devnomad-byte/codant/blob/d129353b7e98ad7b584dd7f226f481b280c5fb55/packages/core/src/sandbox/command-rule-store.ts)
- Basis: structural
- Confidence: medium
- Caveats: Persistent exact command grants and revocation are real parent permission mechanisms; not credited as S5 without an ultimate-policy issue and closure.

### Absence scope

- Surfaces inspected: Role configuration, session mode and inherited ceilings, approval bridge, persisted command-rule scope, user skill publication.
- Plausible first-party paths checked: Operator mode selection, durable approvals/revocation, role prompts and user-root publication restriction.
- Why no material first-party path remains: These authorize bounded actions and constrain execution, but do not establish a process to resolve and return binding ultimate purpose or identity decisions at the swarm boundary.

## Recursion

One root-task swarm with parent and child task identities and bounded delegation depth; operational lanes are distinct model runs. Daemon Queen is lifecycle owner in source, not automatically an autonomous metasystem. Nurse memory spans later work, not an independent ultimate policy authority.

## Variety and escalation

Scope-aware task assignment and peer findings attenuate inter-worker interference. Current parent chooses retry/abandon when required work fails; operator direct control remains available. Independent candidate review can block publication. Deterministic lease, budget, alarm and threshold mechanics enforce those paths.

## Evidence gaps

Pinned source review only; no live provider, actual checked hunt, concurrency experiment, independent assessor or platform-specific sandbox trial. No claim of autonomous scheduling discretion, actual model compliance, guaranteed cancellation convergence, or strategic autonomy from memory/skills.
