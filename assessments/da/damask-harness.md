---
harness_id: damask-harness
project_name: Damask Harness
repository: https://github.com/maximus2526/damask-harness
review_ref: b3d774aa056c1f93b8415fc02a765e6fbc5ec92a
reviewed_at: 2026-12-08
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: —
autonomy_s3: P
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---

# Damask Harness

## Review boundary

- System in focus: One Damask desktop harness and active session.
- Purpose and identity: User-directed software engineering through a model and tools.
- Relevant environment: Workspace, OS, configured inference server, MCP, model inventory and operator.
- Standard-distribution boundary: Rust GUI, agent loop, tool implementations, checkpoints, session persistence, model discovery/management; external MCP behavior excluded.
- Credited operating / distribution surfaces: src/main.rs, src/gui, src/agent.rs, src/tools.rs, src/checkpoint.rs, src/config.rs, src/project.rs, src/discover.rs, src/models.rs, src/backends.rs and src/mcp.rs.
- Adjacent first-party surfaces excluded from ownership: Benchmark, fixtures, development plans, external Damask Engine and provider internals.
- First-party operating / deployment modes considered: Normal chat, plan-first and reviewed execution, immediate/timed/round-bounded autonomous mode, Ask and Auto.
- Recursion level: One installed desktop harness, one active worker; saved conversations do not establish concurrent autonomous organizations.
- Reviewed revision: b3d774aa056c1f93b8415fc02a765e6fbc5ec92a
- Observation date: 2026-12-08
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

GUI start_for creates one worker with configured ChatTarget, persisted history, todos, MCP and checkpoints. Busy workers queue ordinary messages but not other complex/plan jobs. Model calls drive tools and streaming events. Complex mode cycles plan/execution/verification/improvement, with DONE from the same model as verification sentinel. Plan-first suspends execution for operator review, edit and launch. Rewind restores captured file changes but not arbitrary shell/MCP side effects. [src/gui/mod.rs:413-483](https://github.com/maximus2526/damask-harness/blob/b3d774aa056c1f93b8415fc02a765e6fbc5ec92a/src/gui/mod.rs#L413-L483); [src/gui/mod.rs:1274-1333](https://github.com/maximus2526/damask-harness/blob/b3d774aa056c1f93b8415fc02a765e6fbc5ec92a/src/gui/mod.rs#L1274-L1333); [src/agent.rs:574-660](https://github.com/maximus2526/damask-harness/blob/b3d774aa056c1f93b8415fc02a765e6fbc5ec92a/src/agent.rs#L574-L660); [README.md:44-97](https://github.com/maximus2526/damask-harness/blob/b3d774aa056c1f93b8415fc02a765e6fbc5ec92a/README.md#L44-L97).

## Operational model

One model-directed task worker chooses tools, handles feedback and adjusts task todos. Fixed repeat/step/time/permission restrictions regulate execution. Operator can edit commitments, launch/stop and rewind through explicit GUI surfaces. Model discovery and context mechanisms support work without establishing a separate metasystem.

## S1 — Operations

- State: A
- Function: Produce code investigations, edits, tests and reports for user goals.
- Disturbance / variety regulated: Unknown code, tool outputs, malformed calls and failures.
- Decisive decision or feedback right: Choose the next tool action, revise task plan and respond.
- Decision owner: Primary model in Agent worker.
- Supporting / enforcement mechanisms: ChatTarget, tool registry, permission and context repair, checkpoints.
- Closure path: run_turn sends history/tools to model, normalizes and executes calls, returns tool results to same model.
- Boundary reachability: GUI worker constructs Agent with real streaming chat and MCP binding; Auto mode permits unattended execution.
- Why this is / is not agent-owned: Model owns discretionary task actions; rules and tools constrain it.
- Evidence: [src/agent.rs:227-355](https://github.com/maximus2526/damask-harness/blob/b3d774aa056c1f93b8415fc02a765e6fbc5ec92a/src/agent.rs#L227-L355); [src/agent.rs:356-448](https://github.com/maximus2526/damask-harness/blob/b3d774aa056c1f93b8415fc02a765e6fbc5ec92a/src/agent.rs#L356-L448); [src/gui/mod.rs:1274-1333](https://github.com/maximus2526/damask-harness/blob/b3d774aa056c1f93b8415fc02a765e6fbc5ec92a/src/gui/mod.rs#L1274-L1333)
- Basis: explicit
- Confidence: high
- Caveats: Functional configured model required; static inspection only.

## S2 — Coordination

- State: —
- Function: No inter-S1 coordination relation established.
- Disturbance / variety regulated: Requests queued and tools ordered within one worker.
- Decisive decision or feedback right: No independent inter-unit adjustment right.
- Decision owner: Not applicable.
- Supporting / enforcement mechanisms: Single active worker, ordinary request queue, todo list, saved sessions.
- Closure path: No inter-S1 feedback closure.
- Why this is / is not agent-owned: One worker performs the task; saved sessions and staged work are not separate operational owners.
- Evidence: [src/gui/mod.rs:419-470](https://github.com/maximus2526/damask-harness/blob/b3d774aa056c1f93b8415fc02a765e6fbc5ec92a/src/gui/mod.rs#L419-L470); [src/gui/mod.rs:1274-1333](https://github.com/maximus2526/damask-harness/blob/b3d774aa056c1f93b8415fc02a765e6fbc5ec92a/src/gui/mod.rs#L1274-L1333); [src/agent.rs:574-645](https://github.com/maximus2526/damask-harness/blob/b3d774aa056c1f93b8415fc02a765e6fbc5ec92a/src/agent.rs#L574-L645)
- Basis: structural
- Confidence: high
- Caveats: External MCP internals and separate app installations not credited.

### Absence scope

- Surfaces inspected: GUI dispatch, worker, agent loop, MCP and saved sessions.
- Plausible first-party paths checked: Queued messages, separate saved sessions, staged rounds and todo sequence.
- Why no material first-party path remains: All are single-worker supporting mechanisms, not an inter-S1 relation.

## S3 — Inside-and-now control

- State: P
- Function: Supervise and revise current task commitment and recover current workspace.
- Disturbance / variety regulated: Unsuitable plans, changing priorities, unwanted file edits, limits and observed failure.
- Decisive decision or feedback right: Revise/reorder/remove active plan commitments, start/stop run, rewind current work.
- Decision owner: Workspace operator in first-party GUI.
- Supporting / enforcement mechanisms: Plan-only restriction, persisted todos and tool/event views, cancellation, checkpoint snapshots.
- Closure path: run_plan emits todos; GUI displays and saves operator revisions; execute_plan constructs worker with revised todos; run_complex acts on unfinished items. Rewind restores captured files and truncates history before subsequent turn.
- Boundary reachability: start_autonomous and execute_plan use same worker; plan_tab writes to active session, worker copies its todos.
- Why this is / is not agent-owned: Operator owns discretionary control of commitment; agent todo edits belong to S1 and deterministic round/deadline rules do not own S3.
- Evidence: [src/gui/mod.rs:514-590](https://github.com/maximus2526/damask-harness/blob/b3d774aa056c1f93b8415fc02a765e6fbc5ec92a/src/gui/mod.rs#L514-L590); [src/gui/mod.rs:671-706](https://github.com/maximus2526/damask-harness/blob/b3d774aa056c1f93b8415fc02a765e6fbc5ec92a/src/gui/mod.rs#L671-L706); [src/gui/panels.rs:737-955](https://github.com/maximus2526/damask-harness/blob/b3d774aa056c1f93b8415fc02a765e6fbc5ec92a/src/gui/panels.rs#L737-L955); [src/gui/mod.rs:820-896](https://github.com/maximus2526/damask-harness/blob/b3d774aa056c1f93b8415fc02a765e6fbc5ec92a/src/gui/mod.rs#L820-L896); [src/checkpoint.rs:54-137](https://github.com/maximus2526/damask-harness/blob/b3d774aa056c1f93b8415fc02a765e6fbc5ec92a/src/checkpoint.rs#L54-L137); [src/agent.rs:574-660](https://github.com/maximus2526/damask-harness/blob/b3d774aa056c1f93b8415fc02a765e6fbc5ec92a/src/agent.rs#L574-L660)
- Basis: structural
- Confidence: high
- Caveats: P scoped to GUI supervision, not generic permission. Plan-only shell can run with approval; rewind limited to captured file changes and can fail.
- Whole-system current view: Current single worker, task history, tool errors, plan and status, execution limits.
- Current-control decision scope: Change or reject current plan, choose execution/stop, restore current work.

## S3* — Complementary audit

- State: —
- Function: No independently owned complementary audit loop.
- Disturbance / variety regulated: False completion and defects addressed in normal task verification.
- Decisive decision or feedback right: No separate audit judgment or constructor.
- Decision owner: Same primary model verifies and reports DONE; deterministic sentinel parser handles progression.
- Supporting / enforcement mechanisms: Shell tests/build, verification round, event display.
- Closure path: Same context/model receives verification instruction, chooses tests/fixes and reports DONE.
- Why this is / is not agent-owned: No independent audit judgment apart from operational report.
- Evidence: [src/agent.rs:574-645](https://github.com/maximus2526/damask-harness/blob/b3d774aa056c1f93b8415fc02a765e6fbc5ec92a/src/agent.rs#L574-L645); [src/gui/mod.rs:1274-1333](https://github.com/maximus2526/damask-harness/blob/b3d774aa056c1f93b8415fc02a765e6fbc5ec92a/src/gui/mod.rs#L1274-L1333); [src/tools.rs:106-206](https://github.com/maximus2526/damask-harness/blob/b3d774aa056c1f93b8415fc02a765e6fbc5ec92a/src/tools.rs#L106-L206)
- Basis: structural
- Confidence: high
- Caveats: External auditors or manual inspection are not credited.

### Absence scope

- Surfaces inspected: Complex verification stage, worker model binding, tools, event view, MCP.
- Plausible first-party paths checked: Verification round, real command output, checkpoints, generic extensions.
- Why no material first-party path remains: Same agent verifies; runtime accepts DONE marker rather than distinct audit owner or constructor.

## S4 — Outside-and-then intelligence

- State: —
- Function: No prospective organizational adaptation loop established.
- Disturbance / variety regulated: Available endpoints, model files and local resource conditions.
- Decisive decision or feedback right: No prospective capability decision grounded in environmental appraisal.
- Decision owner: Not applicable.
- Supporting / enforcement mechanisms: Endpoint scan, model catalog/downloads, GPU/disk checks, project skills.
- Closure path: Resource configuration selects/installs available resource; no future option appraisal returned to control.
- Why this is / is not agent-owned: Timed improvement concerns current deliverable; model installation is not strategic intelligence.
- Evidence: [src/gui/mod.rs:1010-1065](https://github.com/maximus2526/damask-harness/blob/b3d774aa056c1f93b8415fc02a765e6fbc5ec92a/src/gui/mod.rs#L1010-L1065); [src/gui/model_manager.rs:298-389](https://github.com/maximus2526/damask-harness/blob/b3d774aa056c1f93b8415fc02a765e6fbc5ec92a/src/gui/model_manager.rs#L298-L389); [src/discover.rs:40-110](https://github.com/maximus2526/damask-harness/blob/b3d774aa056c1f93b8415fc02a765e6fbc5ec92a/src/discover.rs#L40-L110); [src/project.rs:226-285](https://github.com/maximus2526/damask-harness/blob/b3d774aa056c1f93b8415fc02a765e6fbc5ec92a/src/project.rs#L226-L285); [src/agent.rs:574-645](https://github.com/maximus2526/damask-harness/blob/b3d774aa056c1f93b8415fc02a765e6fbc5ec92a/src/agent.rs#L574-L645)
- Basis: structural
- Confidence: medium
- Caveats: Externally formulated strategic choices not credited.

### Absence scope

- Surfaces inspected: Complex-mode prompts, project skills, discovery and model manager.
- Plausible first-party paths checked: Timed improvement, web fetch, provider scan, installation and configuration.
- Why no material first-party path remains: Current task improvement and resource selection do not establish a prospective adaptation decision/return path.

## S5 — Policy and identity

- State: —
- Function: No ultimate identity/policy decision loop established.
- Disturbance / variety regulated: Project instructions, permissions and task objectives bound execution.
- Decisive decision or feedback right: No first-party identity-level conflict settlement right.
- Decision owner: Not applicable.
- Supporting / enforcement mechanisms: System prompt, AGENTS/CLAUDE instructions, permission setting, stop and plan.
- Closure path: Worker applies rules to next model invocation; no ultimate-policy decision return.
- Why this is / is not agent-owned: External instructions and operational permission are not constitutional governance.
- Evidence: [src/agent.rs:96-126](https://github.com/maximus2526/damask-harness/blob/b3d774aa056c1f93b8415fc02a765e6fbc5ec92a/src/agent.rs#L96-L126); [src/agent.rs:426-448](https://github.com/maximus2526/damask-harness/blob/b3d774aa056c1f93b8415fc02a765e6fbc5ec92a/src/agent.rs#L426-L448); [src/gui/mod.rs:1274-1333](https://github.com/maximus2526/damask-harness/blob/b3d774aa056c1f93b8415fc02a765e6fbc5ec92a/src/gui/mod.rs#L1274-L1333); [src/config.rs:312-348](https://github.com/maximus2526/damask-harness/blob/b3d774aa056c1f93b8415fc02a765e6fbc5ec92a/src/config.rs#L312-L348)
- Basis: structural
- Confidence: medium
- Caveats: Externally supplied policy is possible but no dedicated mode evidenced.

### Absence scope

- Surfaces inspected: Prompt construction, config, permissions, plan UI and project skills.
- Plausible first-party paths checked: Project rules, Ask/Auto, current plan change and external instruction edits.
- Why no material first-party path remains: These constrain or revise current tasks; no identity-level decision/feedback or dedicated constructor.

## Recursion

One active worker and persisted sessions; no separate organizational recursion inferred from todos, tool calls or external inference processes.

## Variety and escalation

Tool errors and repeated calls return to the primary model; time and step limits constrain execution. GUI parent revises plan and can stop or rewind. No independent audit or policy escalation established.

## Evidence gaps

Static first-party source inspection only; no live provider trial, independent reviewer, or validation of third-party MCP effects. Checkpoint recovery and test correctness not guaranteed.
