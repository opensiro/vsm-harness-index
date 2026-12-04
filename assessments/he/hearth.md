---
harness_id: hearth
project_name: Hearth
repository: https://github.com/haijiawe/hearth
review_ref: 693c5cba0cf8f5e5bc139d83504a577b1224c9f8
reviewed_at: 2026-12-04
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: C
autonomy_s3: P
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---

# Hearth

## Review boundary

- System in focus: Native Hearth local agent host and configured team work group.
- Purpose and identity: Model-directed coding and tool work in a local workspace.
- Relevant environment: User, repositories, model providers, tools and sandbox.
- Standard-distribution boundary: Rust CLI/web resident agent, native team and subagent bridges and operator controls.
- Credited operating / distribution surfaces: Native model loop, team dispatch and task board, operator team view and control.
- Adjacent first-party surfaces excluded from ownership: Repository maintenance, historical Go implementation, developer audits, evals, test fixtures and CI.
- First-party operating / deployment modes considered: Local CLI, resident web, configured expert roster/team and subagent modes.
- Recursion level: One native session or its bounded team; not the host fleet.
- Reviewed revision: 693c5cba0cf8f5e5bc139d83504a577b1224c9f8
- Observation date: 2026-12-04
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Rust native agent with persistent event history, tool dispatch, provider adapters and sandbox policies. Optional expert/team wiring uses native subagent workers. A team has a task board, per-worker transcript and bounded dispatch. [crates/agent/src/agent.rs](https://github.com/haijiawe/hearth/blob/693c5cba0cf8f5e5bc139d83504a577b1224c9f8/crates/agent/src/agent.rs#L1313-L1480); [crates/runtime/src/wiring.rs](https://github.com/haijiawe/hearth/blob/693c5cba0cf8f5e5bc139d83504a577b1224c9f8/crates/runtime/src/wiring.rs#L960-L1115); [crates/runtime/src/bridges.rs](https://github.com/haijiawe/hearth/blob/693c5cba0cf8f5e5bc139d83504a577b1224c9f8/crates/runtime/src/bridges.rs#L496-L759); [crates/runtime/src/bridges.rs](https://github.com/haijiawe/hearth/blob/693c5cba0cf8f5e5bc139d83504a577b1224c9f8/crates/runtime/src/bridges.rs#L788-L880).

## Operational model

Model selects actions on a supplied task and consumes tool results. Configured team workers operate independently within delegated tasks; the dispatcher prevents incompatible task ownership. Human operators observe and change current team commitments; deterministic caps and claims enforce rather than own discretionary decisions.

## S1 — Operations

- State: A
- Function: Execute supplied workspace tasks.
- Disturbance / variety regulated: Uncertain source state, errors and tool observations.
- Decisive decision or feedback right: Choose next tool action and when to finish.
- Decision owner: Native model-backed agent and configured child agents.
- Supporting / enforcement mechanisms: Provider transport, sandbox, permission executor, event log and step budget.
- Closure path: Model selects calls, native loop executes and feeds results into subsequent steps; final response ends turn.
- Boundary reachability: Native agent loop and optional model-backed worker bridge in standard host.
- Why this is / is not agent-owned: Removing model leaves execution machinery without task decisions.
- Evidence: [crates/agent/src/agent.rs](https://github.com/haijiawe/hearth/blob/693c5cba0cf8f5e5bc139d83504a577b1224c9f8/crates/agent/src/agent.rs#L1313-L1480); [crates/runtime/src/wiring.rs](https://github.com/haijiawe/hearth/blob/693c5cba0cf8f5e5bc139d83504a577b1224c9f8/crates/runtime/src/wiring.rs#L960-L1115); [crates/runtime/src/bridges.rs](https://github.com/haijiawe/hearth/blob/693c5cba0cf8f5e5bc139d83504a577b1224c9f8/crates/runtime/src/bridges.rs#L788-L880)
- Basis: structural
- Confidence: high
- Caveats: Static evidence; no live provider run.


## S2 — Coordination

- State: C
- Function: Prevent competing ownership of one team task.
- Disturbance / variety regulated: Two distinct workers attempting to claim the same task; stale board revisions.
- Decisive decision or feedback right: Expose exclusive task claim/refusal and return conflict to caller before dispatch.
- Decision owner: Deterministic claim rule; discretionary reassignment/retry remains to be composed by lead/operator.
- Supporting / enforcement mechanisms: Board revision CAS, task ownership, dispatcher refusal report.
- Closure path: Conflicting claim prevents worker start and records failure; caller can read board and retry/reassign rather than duplicate work.
- Boundary reachability: CLI team dispatch binds worker specs to board tasks; library board and runner exposed in standard distribution.
- Why this is / is not agent-owned: Conflict-specific constructor exists, but no first-party autonomous reconciliation policy established.
- Evidence: [crates/team/src/board.rs](https://github.com/haijiawe/hearth/blob/693c5cba0cf8f5e5bc139d83504a577b1224c9f8/crates/team/src/board.rs#L400-L455); [crates/team/src/run.rs](https://github.com/haijiawe/hearth/blob/693c5cba0cf8f5e5bc139d83504a577b1224c9f8/crates/team/src/run.rs#L230-L365); [crates/cli/src/teamcmd.rs](https://github.com/haijiawe/hearth/blob/693c5cba0cf8f5e5bc139d83504a577b1224c9f8/crates/cli/src/teamcmd.rs#L451-L580); [crates/team/README.md](https://github.com/haijiawe/hearth/blob/693c5cba0cf8f5e5bc139d83504a577b1224c9f8/crates/team/README.md)
- Basis: structural
- Confidence: high
- Caveats: Narrow task ownership only; scope overlap warning is not a lock, and model team tool creates per-call board without binding all specs to task ids. No cross-machine coordination claim.
- Distinct S1 units: Configured model-backed expert workers.
- Inter-S1 disturbance: Competing claims for the same task and stale revision updates.
- Attenuating coordination relation: Exclusive revision-checked board ownership and refusal before worker starts.
- Feedback into subsequent S1 behaviour: Refused worker is not dispatched; report exposes failure for retry or reassignment.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: Explicit competing task owner is rejected, not merely queued.

## S3 — Inside-and-now control

- State: P
- Function: Regulate current team commitments.
- Disturbance / variety regulated: Incomplete or stalled work and excessive pending commitments.
- Decisive decision or feedback right: Choose stop, retry and dispatch concurrency from current board/worker view.
- Decision owner: Human team operator as parent.
- Supporting / enforcement mechanisms: Board projection, worker status and logs, cancellation marker, resume skips completed tasks.
- Closure path: Stop cancels pending workers at boundaries; retry dispatches only remaining tasks; operator chooses new dispatch parallelism.
- Boundary reachability: Web team board with stop/retry callbacks and native CLI resume/cancel implementation.
- Why this is / is not agent-owned: Agent team tool selects initial task decomposition and returns results but no autonomous whole-team intervention policy shown.
- Evidence: [web/src/components/TeamBoards.tsx](https://github.com/haijiawe/hearth/blob/693c5cba0cf8f5e5bc139d83504a577b1224c9f8/web/src/components/TeamBoards.tsx#L242-L389); [crates/cli/src/control.rs](https://github.com/haijiawe/hearth/blob/693c5cba0cf8f5e5bc139d83504a577b1224c9f8/crates/cli/src/control.rs#L553-L643); [crates/cli/src/teamcmd.rs](https://github.com/haijiawe/hearth/blob/693c5cba0cf8f5e5bc139d83504a577b1224c9f8/crates/cli/src/teamcmd.rs#L451-L580); [crates/runtime/src/bridges.rs](https://github.com/haijiawe/hearth/blob/693c5cba0cf8f5e5bc139d83504a577b1224c9f8/crates/runtime/src/bridges.rs#L496-L759)
- Basis: structural
- Confidence: medium
- Caveats: Stop boundary does not promise immediate interruption of already-running workers; no fleet S3 claim.
- Whole-system current view: Team tasks, worker status, counts, diagnostics and background log.
- Current-control decision scope: Stop outstanding work, retry incomplete tasks and choose dispatch concurrency.

## S3* — Complementary audit

- State: —
- Function: No supplied independent complementary audit loop established.
- Disturbance / variety regulated: Mismatch between reported completion and actual workspace.
- Decisive decision or feedback right: No first-party independent audit judgment/return established.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Native verify, agent tool results, expert roles, logs and developer evaluation.
- Closure path: Not applicable.
- Boundary reachability: Not applicable.
- Why this is / is not agent-owned: Routine verification and optional generic experts are not a specific independent audit feedback loop.
- Evidence: [crates/tool/src/builtin/verify.rs](https://github.com/haijiawe/hearth/blob/693c5cba0cf8f5e5bc139d83504a577b1224c9f8/crates/tool/src/builtin/verify.rs); [workbenches/coding/WORKBENCH.md](https://github.com/haijiawe/hearth/blob/693c5cba0cf8f5e5bc139d83504a577b1224c9f8/workbenches/coding/WORKBENCH.md); [crates/runtime/src/bridges.rs](https://github.com/haijiawe/hearth/blob/693c5cba0cf8f5e5bc139d83504a577b1224c9f8/crates/runtime/src/bridges.rs#L496-L759); [crates/cli/src/generaleval.rs](https://github.com/haijiawe/hearth/blob/693c5cba0cf8f5e5bc139d83504a577b1224c9f8/crates/cli/src/generaleval.rs)
- Basis: structural
- Confidence: medium
- Caveats: Read-only experts could be configured; review fixtures are not a standard auditor.

### Absence scope

- Surfaces inspected: Verify tool, coding workbench, team/expert wiring and eval surfaces.
- Plausible first-party paths checked: Declared test/lint/build checks, independent experts and evaluator.
- Why no material first-party path remains: Verification is within task execution; no supplied function-specific independent auditor with return to control identified; evals are adjacent.


## S4 — Outside-and-then intelligence

- State: —
- Function: No first-party prospective capability adaptation loop established.
- Disturbance / variety regulated: External changes and future capability needs.
- Decisive decision or feedback right: No external/prospective decision and capability feedback path established.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Plugin marketplace, workbench configuration, context maintenance and scheduling.
- Closure path: Not applicable.
- Boundary reachability: Not applicable.
- Why this is / is not agent-owned: Operator installs named packages; no first-party prospective option analysis and returned adaptation decision established.
- Evidence: [crates/cli/src/marketcmd.rs](https://github.com/haijiawe/hearth/blob/693c5cba0cf8f5e5bc139d83504a577b1224c9f8/crates/cli/src/marketcmd.rs); [crates/runtime/src/wiring.rs](https://github.com/haijiawe/hearth/blob/693c5cba0cf8f5e5bc139d83504a577b1224c9f8/crates/runtime/src/wiring.rs#L960-L1115); [crates/agent/src/agent.rs](https://github.com/haijiawe/hearth/blob/693c5cba0cf8f5e5bc139d83504a577b1224c9f8/crates/agent/src/agent.rs); [crates/cli/src/schedulecmd.rs](https://github.com/haijiawe/hearth/blob/693c5cba0cf8f5e5bc139d83504a577b1224c9f8/crates/cli/src/schedulecmd.rs)
- Basis: structural
- Confidence: medium
- Caveats: External plugin installation alone is not S4.

### Absence scope

- Surfaces inspected: Market commands, workbench/runtime wiring, context maintenance and scheduled execution.
- Plausible first-party paths checked: Search/install plugin, choose workbench, scheduled tasks and summarization.
- Why no material first-party path remains: These expose capability selection or current work continuity without a supplied external-and-prospective intelligence-to-capability feedback loop.


## S5 — Policy and identity

- State: —
- Function: No runtime ultimate-policy closure established.
- Disturbance / variety regulated: Potential identity/ultimate policy disagreement.
- Decisive decision or feedback right: No supplied identity arbitration path.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Sandbox policy, user approval, configured goals and workbench prompt.
- Closure path: Not applicable.
- Boundary reachability: Not applicable.
- Why this is / is not agent-owned: Tool and goal constraints regulate current work; no distinct identity-level issue resolution.
- Evidence: [crates/runtime/src/wiring.rs](https://github.com/haijiawe/hearth/blob/693c5cba0cf8f5e5bc139d83504a577b1224c9f8/crates/runtime/src/wiring.rs#L960-L1115); [workbenches/coding/WORKBENCH.md](https://github.com/haijiawe/hearth/blob/693c5cba0cf8f5e5bc139d83504a577b1224c9f8/workbenches/coding/WORKBENCH.md); [crates/goal/src/runtime.rs](https://github.com/haijiawe/hearth/blob/693c5cba0cf8f5e5bc139d83504a577b1224c9f8/crates/goal/src/runtime.rs); [crates/cli/src/control.rs](https://github.com/haijiawe/hearth/blob/693c5cba0cf8f5e5bc139d83504a577b1224c9f8/crates/cli/src/control.rs#L553-L643)
- Basis: structural
- Confidence: medium
- Caveats: External human configuration is not itself a closed ultimate-policy mode.

### Absence scope

- Surfaces inspected: Policy wiring, goal lifecycle, workbench prompts and operator controls.
- Plausible first-party paths checked: Tool grants, goal changes, stop/retry and capability configuration.
- Why no material first-party path remains: These are operational controls or static constraints without a separate identity/ultimate-policy closure.


## Recursion

Configured subagents and teams expose bounded operational work units. Delegation depth alone does not establish a nested viable system.

## Variety and escalation

Tool results, error records, permission gates, queue steering and stop/retry controls handle current variety. Board conflicts reject duplicate ownership; overlap warnings do not guarantee isolation.

## Evidence gaps

Static pinned-source assessment; no live provider, sandbox, team or UI test. The scope is the first-party runtime, not archived implementation or developer verification. Current Skills main is 0.3.9; Index active release remains 0.3.8.
