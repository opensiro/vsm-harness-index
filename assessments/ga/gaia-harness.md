---
harness_id: gaia-harness
project_name: Gaia Harness
repository: https://github.com/renonreis/gaia-harness
review_ref: d7c47aa2c8de051ed8fcb7ea4e68303a7a42e977
reviewed_at: 2026-12-27
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: —
autonomy_s3: P
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---

# Gaia Harness

## Review boundary

- System in focus: Gaia Rust task-to-PR runtime and documented operator controls at one-project task recursion.
- Purpose and identity: Turn an approved repository task into a checked PR, preserving a record and stopping for owner decisions.
- Relevant environment: Local Git worktree, SQLite task record, configured layer/agent CLI, project verification and GitHub PR/CI through gh, project operator.
- Standard-distribution boundary: Native application, stage routes, documented model adapter, controlled change transfer, separate project checks and operator control commands.
- Credited operating / distribution surfaces: Approved issue pickup, planning and execute/fix model calls, check and PR/CI lifecycle, run recovery and human junctions.
- Adjacent first-party surfaces excluded from ownership: External provider/hosting internals, target project governance and tests, product merge performed outside automation, planned second reviewer and fleet queue.
- First-party operating / deployment modes considered: CLI run and restart/resume, stage and check retry paths, person answer/status/cancel, GitHub ready-label and final person merge.
- Recursion level: One accepted task across the entire plan, implement, verify and PR journey. A state lock limits concurrent Gaia work.
- Reviewed revision: d7c47aa2c8de051ed8fcb7ea4e68303a7a42e977
- Observation date: 2026-12-27
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Gaia picks an approved issue and pins base and task text in SQLite. The Rust host invokes a coding CLI in a planning layer with a contract schema. Planning can ask the operator and waits for a recorded answer before proceeding. A new stage executes the contract in a working copy. Host collects the diff, compares changed files and proof to contract and applies the diff to a clean check layer without a model token. Check and review failures are retained and passed to a new attempt. Publishing recomputes risk from actual changed files, requires a human decision for protected changes, opens or updates the PR and watches CI. Nonvisual failures may trigger a bounded correction. Visual/limit cases can return to the operator. Human ownership of merge is explicit.

Primary architecture sources: [src/main.rs](https://github.com/renonreis/gaia-harness/blob/d7c47aa2c8de051ed8fcb7ea4e68303a7a42e977/src/main.rs) · [src/task.rs](https://github.com/renonreis/gaia-harness/blob/d7c47aa2c8de051ed8fcb7ea4e68303a7a42e977/src/task.rs) · [src/agent.rs](https://github.com/renonreis/gaia-harness/blob/d7c47aa2c8de051ed8fcb7ea4e68303a7a42e977/src/agent.rs) · [src/plan.rs](https://github.com/renonreis/gaia-harness/blob/d7c47aa2c8de051ed8fcb7ea4e68303a7a42e977/src/plan.rs) · [src/write.rs](https://github.com/renonreis/gaia-harness/blob/d7c47aa2c8de051ed8fcb7ea4e68303a7a42e977/src/write.rs) · [src/stage.rs](https://github.com/renonreis/gaia-harness/blob/d7c47aa2c8de051ed8fcb7ea4e68303a7a42e977/src/stage.rs) · [src/person.rs](https://github.com/renonreis/gaia-harness/blob/d7c47aa2c8de051ed8fcb7ea4e68303a7a42e977/src/person.rs) · [src/record.rs](https://github.com/renonreis/gaia-harness/blob/d7c47aa2c8de051ed8fcb7ea4e68303a7a42e977/src/record.rs) · [src/publish.rs](https://github.com/renonreis/gaia-harness/blob/d7c47aa2c8de051ed8fcb7ea4e68303a7a42e977/src/publish.rs) · [docs/architecture.md](https://github.com/renonreis/gaia-harness/blob/d7c47aa2c8de051ed8fcb7ea4e68303a7a42e977/docs/architecture.md).

## Operational model

Model roles own the substantive plan and implementation. The host chooses deterministic stages, applies scope/compatibility checks, records handoffs and manages work copies. The operator owns issue approval, expensive decisions, and whether to continue an interrupted delivery. Native project checks and GitHub CI measure changes. The final merge is separately human-controlled.

## S1 — Operations

- State: A
- Function: Transform a ready repository issue into a concrete, checked code change and PR artifact.
- Disturbance / variety regulated: Existing project constraints, missing requirements, defects in plans or patches and failed checks.
- Decisive decision or feedback right: Select code research and contract content in planning, tools/edits in implementation and correction tactics after actual feedback.
- Decision owner: Model invoked by native agent adapter in plan and execute/fix phases.
- Supporting / enforcement mechanisms: Frozen request/base, prompts and typed artifact schemas, controlled execution layer, record, diff/check and publication steps.
- Closure path: Runtime picks issue, passes prompt to planning model, persists contract, invokes implementation model, consumes artifacts and test results, returns failures for bounded rerun or publishes successful work.
- Boundary reachability: Task.advance binds plan and execute stages to Harness.agent; native layer launches supported coding CLI. Execution reports and actual diff are consumed by host.
- Why this is / is not agent-owned: The host predetermines sequence but cannot derive the project-specific solution, emitted patch or corrective tactic without the model.
- Evidence: [src/task.rs](https://github.com/renonreis/gaia-harness/blob/d7c47aa2c8de051ed8fcb7ea4e68303a7a42e977/src/task.rs) · [src/agent.rs](https://github.com/renonreis/gaia-harness/blob/d7c47aa2c8de051ed8fcb7ea4e68303a7a42e977/src/agent.rs) · [src/plan.rs](https://github.com/renonreis/gaia-harness/blob/d7c47aa2c8de051ed8fcb7ea4e68303a7a42e977/src/plan.rs) · [src/write.rs](https://github.com/renonreis/gaia-harness/blob/d7c47aa2c8de051ed8fcb7ea4e68303a7a42e977/src/write.rs) · [src/stage.rs](https://github.com/renonreis/gaia-harness/blob/d7c47aa2c8de051ed8fcb7ea4e68303a7a42e977/src/stage.rs) · [stages/execute.md](https://github.com/renonreis/gaia-harness/blob/d7c47aa2c8de051ed8fcb7ea4e68303a7a42e977/stages/execute.md) · [tests/run.rs](https://github.com/renonreis/gaia-harness/blob/d7c47aa2c8de051ed8fcb7ea4e68303a7a42e977/tests/run.rs)
- Basis: structural
- Confidence: high
- Caveats: Pinned source inspection; live provider execution was not performed.

## S2 — Coordination

- State: —
- Function: Potential coordination among distinct productive units or separate tasks.
- Disturbance / variety regulated: Plan/implementation mismatch and contract violations within one sequential task.
- Decisive decision or feedback right: Planner writes a contract and worker implements it. Checks return mismatches for the one current task. No independently operating units are coordinated across interference.
- Decision owner: Stage-bound model calls and deterministic runtime. The person settles specific requirements.
- Supporting / enforcement mechanisms: Task lock, sequential state transitions, typed contract and retry checks.
- Closure path: Plan becomes input to execute and failures return to the current scope. No inter-unit resolution changes simultaneous commitments.
- Boundary reachability: Default pipeline processes one task and separates stages. Queue or multiple agents on one task are planned.
- Why this is / is not agent-owned: Different stage invocations and structuring a contract do not establish independently operating S1 units or an interference-specific regulator.
- Evidence: [docs/architecture.md](https://github.com/renonreis/gaia-harness/blob/d7c47aa2c8de051ed8fcb7ea4e68303a7a42e977/docs/architecture.md) · [src/task.rs](https://github.com/renonreis/gaia-harness/blob/d7c47aa2c8de051ed8fcb7ea4e68303a7a42e977/src/task.rs) · [src/plan.rs](https://github.com/renonreis/gaia-harness/blob/d7c47aa2c8de051ed8fcb7ea4e68303a7a42e977/src/plan.rs) · [src/write.rs](https://github.com/renonreis/gaia-harness/blob/d7c47aa2c8de051ed8fcb7ea4e68303a7a42e977/src/write.rs) · [src/keep.rs](https://github.com/renonreis/gaia-harness/blob/d7c47aa2c8de051ed8fcb7ea4e68303a7a42e977/src/keep.rs)
- Basis: structural
- Confidence: high
- Caveats: Pinned source inspection; live provider execution was not performed.

### Absence scope

- Surfaces inspected: Task lock, stages, handoff contract, retries and documented multi-agent plans.
- Plausible first-party paths checked: Checked whether planning/coding stage separation or multiple waiting records create an active inter-unit disturbance relation.
- Why no material first-party path remains: There is one active task chain, with serialized plan and implementation. The documented queue is outside the shipped execution scope.

## S3 — Inside-and-now control

- State: P
- Function: Control current commitment and intervention over all stages of the one active task.
- Disturbance / variety regulated: Accumulated costs, stopped/paused stages, unresolved questions, failed checks and protected changes.
- Decisive decision or feedback right: Operator decides to cancel, restart or supply a decision and recommit a waiting task after inspecting its full recorded state.
- Decision owner: Project owner operating Gaia and issue/branch permissions. Host persists and transports the returned decision.
- Supporting / enforcement mechanisms: Status view of stage, costs, answers, PR and trace history; task cancellation/restart/resume, recorded questions, original-approval identity and time/attempt guards.
- Closure path: Operator sees current status and its unresolved decision, answers via terminal or CLI then reruns from persisted stage, or cancels/restarts with the declared bounds. Host applies that decision to subsequent task operation.
- Boundary reachability: Native main maps status, answer, cancel and run. person.status reads whole task and stage record. Plan/publish wait for answers and task startup recognizes stored continuation/restart.
- Why this is / is not agent-owned: The owner governs whether and on what terms the current task proceeds. Yielding according to a fixed budget or retry threshold does not autonomously choose the commitment.
- Evidence: [README.md](https://github.com/renonreis/gaia-harness/blob/d7c47aa2c8de051ed8fcb7ea4e68303a7a42e977/README.md) · [src/main.rs](https://github.com/renonreis/gaia-harness/blob/d7c47aa2c8de051ed8fcb7ea4e68303a7a42e977/src/main.rs) · [src/person.rs#L81-L186](https://github.com/renonreis/gaia-harness/blob/d7c47aa2c8de051ed8fcb7ea4e68303a7a42e977/src/person.rs#L81-L186) · [src/task.rs](https://github.com/renonreis/gaia-harness/blob/d7c47aa2c8de051ed8fcb7ea4e68303a7a42e977/src/task.rs) · [src/plan.rs](https://github.com/renonreis/gaia-harness/blob/d7c47aa2c8de051ed8fcb7ea4e68303a7a42e977/src/plan.rs) · [src/publish.rs](https://github.com/renonreis/gaia-harness/blob/d7c47aa2c8de051ed8fcb7ea4e68303a7a42e977/src/publish.rs) · [docs/runbook.md](https://github.com/renonreis/gaia-harness/blob/d7c47aa2c8de051ed8fcb7ea4e68303a7a42e977/docs/runbook.md)
- Basis: structural
- Confidence: high
- Caveats: Current-control scope is one delivery task with retained stages. The operator cannot cancel through the command while the process holds the execution lock.
- Whole-system current view: Detailed status shows immutable base and current stage/state, risk, cost and usage, contract and answered/open questions, findings, correction history and PR.
- Current-control decision scope: At one-task recursion the operator can cancel a waiting task, explicitly restart it, or answer the whole-task planning decision and recommit staged work through the persisted record.

## S3* — Complementary audit

- State: —
- Function: Potential autonomous complementary judgement of the produced change and return to control.
- Disturbance / variety regulated: Worker completion or compliance claims may disagree with the actual diff, clean checks or external CI.
- Decisive decision or feedback right: Host independently applies the diff and reads separate command/CI outcomes. Rule-based evaluation and human PR review are supplied. An autonomous audit actor or specific binding is not supplied.
- Decision owner: Control host tests deterministic conditions. Project operator inspects protected tree, visual failures and final PR.
- Supporting / enforcement mechanisms: Separate check layer, diff conformance/risk tests, CI logs, human review and bounded feedback stage.
- Closure path: Native verification faults and selected CI failure logs are returned to the next model attempt; protected/visual matters wait for the operator.
- Boundary reachability: Clean copy checks are part of normal write/verify flow. Architecture marks the second model-reviewer as planned.
- Why this is / is not agent-owned: The host obtains direct practical evidence beyond self-report, but applies routine checks. Command slots are deterministic project QA hooks without an exposed autonomous complementary judgement actor or authority.
- Evidence: [src/write.rs#L11-L142](https://github.com/renonreis/gaia-harness/blob/d7c47aa2c8de051ed8fcb7ea4e68303a7a42e977/src/write.rs#L11-L142) · [src/stage.rs](https://github.com/renonreis/gaia-harness/blob/d7c47aa2c8de051ed8fcb7ea4e68303a7a42e977/src/stage.rs) · [src/publish.rs](https://github.com/renonreis/gaia-harness/blob/d7c47aa2c8de051ed8fcb7ea4e68303a7a42e977/src/publish.rs) · [docs/architecture.md](https://github.com/renonreis/gaia-harness/blob/d7c47aa2c8de051ed8fcb7ea4e68303a7a42e977/docs/architecture.md) · [docs/adr/0006-a-person-merges.md](https://github.com/renonreis/gaia-harness/blob/d7c47aa2c8de051ed8fcb7ea4e68303a7a42e977/docs/adr/0006-a-person-merges.md) · [tests/run.rs](https://github.com/renonreis/gaia-harness/blob/d7c47aa2c8de051ed8fcb7ea4e68303a7a42e977/tests/run.rs)
- Basis: structural
- Confidence: high
- Caveats: Pinned source inspection; live provider execution was not performed.

### Absence scope

- Surfaces inspected: Diff review, independent check layer, CI result, protected/visual review and roadmap for a second reviewer.
- Plausible first-party paths checked: Traced whether a distinct model interprets alternate artifact evidence or a supported S3*-specific decision/return construction exists beyond tests and human merge.
- Why no material first-party path remains: First-party check path is explicitly model-free. Human review remains external to autonomous audit ownership, and no separate reviewer construction is bound.

## S4 — Outside-and-then intelligence

- State: —
- Function: Potential prospective sensing and adoption of future organizational capabilities.
- Disturbance / variety regulated: Evolving providers, external tools or project capabilities across later deliveries.
- Decisive decision or feedback right: New technology choices are scoped to a current approved task; the runtime does not make an organizational future-capability adoption decision.
- Decision owner: Project operator sets personal/project standards. Planning model recommends local options.
- Supporting / enforcement mechanisms: Task contract, per-stack settings, current feedback and record of manual corrections.
- Closure path: Prior project rules and operator answers constrain execution. Corrections persist chiefly as records; no supplied path derives and adopts durable new operating capability from them.
- Boundary reachability: Planning reads repository and preferences; program stages and adapter settings are externally configured.
- Why this is / is not agent-owned: Suggesting a dependency for the current deliverable and retaining correction logs do not establish a prospective loop changing Gaia's operating capability.
- Evidence: [stages/plan.md](https://github.com/renonreis/gaia-harness/blob/d7c47aa2c8de051ed8fcb7ea4e68303a7a42e977/stages/plan.md) · [src/task.rs](https://github.com/renonreis/gaia-harness/blob/d7c47aa2c8de051ed8fcb7ea4e68303a7a42e977/src/task.rs) · [src/plan.rs](https://github.com/renonreis/gaia-harness/blob/d7c47aa2c8de051ed8fcb7ea4e68303a7a42e977/src/plan.rs) · [src/person.rs](https://github.com/renonreis/gaia-harness/blob/d7c47aa2c8de051ed8fcb7ea4e68303a7a42e977/src/person.rs) · [src/record.rs](https://github.com/renonreis/gaia-harness/blob/d7c47aa2c8de051ed8fcb7ea4e68303a7a42e977/src/record.rs) · [docs/architecture.md](https://github.com/renonreis/gaia-harness/blob/d7c47aa2c8de051ed8fcb7ea4e68303a7a42e977/docs/architecture.md)
- Basis: structural
- Confidence: high
- Caveats: Pinned source inspection; live provider execution was not performed.

### Absence scope

- Surfaces inspected: Planner decisions about project dependencies, correction records, person-supplied preferences and project settings.
- Plausible first-party paths checked: Checked whether external sensing and recorded corrections alter future runtime capacity by a dedicated feedback path.
- Why no material first-party path remains: The scope-bound request and settings supply current inputs. No future-capability option adoption route is wired.

## S5 — Policy and identity

- State: —
- Function: Potential escalation and authoritative resolution of an ultimate identity or policy issue of the assessed Gaia system.
- Disturbance / variety regulated: Project requests may conflict with existing standards or permissions and require owner input.
- Decisive decision or feedback right: Plan can ask about changing a target project rule and pass the person's answer into the active contract. No separate authority route changes the organizing identity or policies of Gaia itself.
- Decision owner: Project operator owns task-scoped commitments and protected action decisions. Gaia runtime policy and preferences are preexisting instructions/configuration.
- Supporting / enforcement mechanisms: Initial project standards/preferences, planner question schema, record of answers, current task contract and protected-change review.
- Closure path: The answer is returned to the plan and execution request. It can govern the task within the approved repo, while runtime rules and scope stay loaded from the task base and operator settings.
- Boundary reachability: Planner explicitly recognizes project-rule conflicts and asks. The host uses that response for the current contract and does not establish a governing identity revision process for Gaia.
- Why this is / is not agent-owned: A genuine product policy question can reach its owner in a task. At the assessed Gaia recursion this is a target-project question or action approval, rather than a returned policy resolution governing the harness.
- Evidence: [stages/plan.md#L17-L40](https://github.com/renonreis/gaia-harness/blob/d7c47aa2c8de051ed8fcb7ea4e68303a7a42e977/stages/plan.md#L17-L40) · [src/plan.rs](https://github.com/renonreis/gaia-harness/blob/d7c47aa2c8de051ed8fcb7ea4e68303a7a42e977/src/plan.rs) · [src/stage.rs#L158-L173](https://github.com/renonreis/gaia-harness/blob/d7c47aa2c8de051ed8fcb7ea4e68303a7a42e977/src/stage.rs#L158-L173) · [src/task.rs#L201-L223](https://github.com/renonreis/gaia-harness/blob/d7c47aa2c8de051ed8fcb7ea4e68303a7a42e977/src/task.rs#L201-L223) · [src/publish.rs](https://github.com/renonreis/gaia-harness/blob/d7c47aa2c8de051ed8fcb7ea4e68303a7a42e977/src/publish.rs) · [docs/adr/0006-a-person-merges.md](https://github.com/renonreis/gaia-harness/blob/d7c47aa2c8de051ed8fcb7ea4e68303a7a42e977/docs/adr/0006-a-person-merges.md)
- Basis: structural
- Confidence: high
- Caveats: Pinned source inspection; live provider execution was not performed.

### Absence scope

- Surfaces inspected: Planner route for rule conflicts, stored answers and previous standards, protected approval and separate human merge boundary.
- Plausible first-party paths checked: Checked the strongest parent candidate: a project rule question returns into the current contract. Also checked whether it changes Gaia's own ultimate rules or identity on subsequent operations.
- Why no material first-party path remains: Question processing changes the approved project task. The harness governing instructions remain preexisting design/settings and do not have a supported ultimate-policy return mechanism.

## Recursion

Separate planning, coding and checking environments implement stages of one bounded delivery. The runtime has no simultaneously autonomous project units or nested organizational control established by the reviewed revision.

## Variety and escalation

Structured contracts, operator pause, isolation of change collection/checking, policy rules and retry bounds regulate complexity. Actual check and CI failures can return a repair attempt. Waiting notifications and record preserve control for the operator. No automatic multi-task algedonic subsystem is shown.

## Evidence gaps

Evidence uses the pinned Rust source, architecture and test definitions with fake agent/layer/gh. No candidate Cargo suite, live model, container operations, actual external publishing or security adversarial tests were performed. The clean-check paths are credited as structural evidence, with no assurance claim for process isolation.
