---
harness_id: tower
project_name: Tower
repository: https://github.com/beautifulrem/tower
review_ref: e73f6ef5c5faa3517b20eebb369c07e1ce7cb152
reviewed_at: 2026-12-06
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: C
autonomy_s3: P
autonomy_s3_star: C
autonomy_s4: P
autonomy_s5: —
---

# Tower

## Review boundary

- System in focus: One Tower project with multiple coding goals and its supervisor.
- Purpose and identity: Deliver verified project changes against operator-ratified goal contracts.
- Relevant environment: Project repository, operator, configured model engines, host OS and external review/CI services.
- Standard-distribution boundary: Desktop app, Rust supervisor and store, shipped engines/tool bridge, workspaces, verifier, merge queue and Learning view.
- Credited operating / distribution surfaces: Goal scheduler and isolated workspaces, pinned verification, operator inbox and controls, checked merge queue and ratified project memory.
- Adjacent first-party surfaces excluded from ownership: Tower source CI, future specification work and provider or external repository governance.
- First-party operating / deployment modes considered: Desktop project supervision, native Pi and ACP supported engines, full verification where the platform supports it, operator queue and learning workflows.
- Recursion level: One project portfolio and nested worker goals.
- Reviewed revision: e73f6ef5c5faa3517b20eebb369c07e1ce7cb152
- Observation date: 2026-12-06
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Tower launches an agent for an individual goal and stores the contract, run, observations and lifecycle state. A separate supervisor pins and verifies results and gives the operator a cross-goal view. [README.md](https://github.com/beautifulrem/tower/blob/e73f6ef5c5faa3517b20eebb369c07e1ce7cb152/README.md#L32-L72), [README.md](https://github.com/beautifulrem/tower/blob/e73f6ef5c5faa3517b20eebb369c07e1ce7cb152/README.md#L75-L118), [crates/tower-supervisor/src/verify/mod.rs](https://github.com/beautifulrem/tower/blob/e73f6ef5c5faa3517b20eebb369c07e1ce7cb152/crates/tower-supervisor/src/verify/mod.rs#L246-L276)

## Operational model

Independent goal agents produce project changes. Tower runs the supplied evidence checks and stores results. Operators can steer or pause work, reorder integration and approve candidate rules for future runs. [README.md](https://github.com/beautifulrem/tower/blob/e73f6ef5c5faa3517b20eebb369c07e1ce7cb152/README.md#L99-L146), [crates/tower-supervisor/src/control.rs](https://github.com/beautifulrem/tower/blob/e73f6ef5c5faa3517b20eebb369c07e1ce7cb152/crates/tower-supervisor/src/control.rs#L175-L218), [crates/tower-supervisor/src/learning.rs](https://github.com/beautifulrem/tower/blob/e73f6ef5c5faa3517b20eebb369c07e1ce7cb152/crates/tower-supervisor/src/learning.rs#L217-L288)

## S1 — Operations

- State: A
- Function: Produce a project change against a goal contract.
- Disturbance / variety regulated: Repository state, task constraints, workspace and tool feedback.
- Decisive decision or feedback right: Choose edits, tool operations, tests and what to submit.
- Decision owner: Model in the configured native Pi or supported ACP coding session.
- Supporting / enforcement mechanisms: Tower launch/sandbox/tool bridge, goal contract and persistence.
- Closure path: The model receives results of workspace actions and can revise and submit a candidate snapshot.
- Boundary reachability: The desktop supervisor launches a goal with the shipped tool policy and real model binding.
- Why this is / is not agent-owned: The model selects actions inside the contract while the runtime guards them.
- Evidence: [README.md](https://github.com/beautifulrem/tower/blob/e73f6ef5c5faa3517b20eebb369c07e1ce7cb152/README.md#L89-L109), [README.md](https://github.com/beautifulrem/tower/blob/e73f6ef5c5faa3517b20eebb369c07e1ce7cb152/README.md#L149-L171), [crates/tower-supervisor/src/goal_contract.rs](https://github.com/beautifulrem/tower/blob/e73f6ef5c5faa3517b20eebb369c07e1ce7cb152/crates/tower-supervisor/src/goal_contract.rs#L18-L36), [crates/tower-supervisor/src/run/config.rs](https://github.com/beautifulrem/tower/blob/e73f6ef5c5faa3517b20eebb369c07e1ce7cb152/crates/tower-supervisor/src/run/config.rs#L128-L151)
- Basis: structural
- Confidence: medium
- Caveats: Engine and platform modes differ in available enforcement.

## S2 — Coordination

- State: C
- Function: Coordinate integration of separate goal changes that target a common project base.
- Disturbance / variety regulated: Accepted goal branches may conflict when integrated sequentially.
- Decisive decision or feedback right: Change integration order or send a goal back for conflict resolution/reverification.
- Decision owner: Operator currently owns discretionary ordering and follow-up through the supplied queue.
- Supporting / enforcement mechanisms: Per-goal branches, sequential merge simulation, conflict status and desktop controls.
- Closure path: Reordering reruns the conflict check; reverification updates the queue or removes the goal when acceptance no longer holds.
- Boundary reachability: Desktop Operations exposes the project queue backed by the installed supervisor.
- Why this is / is not agent-owned: The queue supplies a conflict-specific decision and feedback path. An autonomous coordination actor must be composed.
- Evidence: [crates/tower-supervisor/src/merge_queue.rs](https://github.com/beautifulrem/tower/blob/e73f6ef5c5faa3517b20eebb369c07e1ce7cb152/crates/tower-supervisor/src/merge_queue.rs#L19-L79), [crates/tower-supervisor/src/merge_queue.rs](https://github.com/beautifulrem/tower/blob/e73f6ef5c5faa3517b20eebb369c07e1ce7cb152/crates/tower-supervisor/src/merge_queue.rs#L83-L155), [apps/desktop/src-tauri/src/commands_ops.rs](https://github.com/beautifulrem/tower/blob/e73f6ef5c5faa3517b20eebb369c07e1ce7cb152/apps/desktop/src-tauri/src/commands_ops.rs#L105-L136), [README.md](https://github.com/beautifulrem/tower/blob/e73f6ef5c5faa3517b20eebb369c07e1ce7cb152/README.md#L128-L137)
- Basis: structural
- Confidence: medium
- Caveats: A clean predicted merge is distinct from verified integration.

- Distinct S1 units: Separate coding goals with their own model runs and accepted branches.
- Inter-S1 disturbance: Independent edits may clash when applied sequentially to the project base.
- Attenuating coordination relation: Compute conflicts in proposed queue order and let the controlling actor reorder, remove or request revalidation.
- Feedback into subsequent S1 behaviour: The recomputed queue and lost acceptance drive held integration or resumed goal work.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The comparison actually tests interaction of branch results on the shared base and reports the affected goal and paths.

## S3 — Inside-and-now control

- State: P
- Function: Control current commitments across the project's live goals.
- Disturbance / variety regulated: Blocked verification, concurrent work, stalled or unaffordable goals and renewed commitments.
- Decisive decision or feedback right: Decide pause, resume, steer, abandon or reassign work under a changed goal contract.
- Decision owner: Legitimate project operator using the desktop board and inbox.
- Supporting / enforcement mechanisms: Goal and inbox summaries, run/verification state, scheduling slots and action controls.
- Closure path: A pause stops execution. Resume supplies current notes and edits to restarted work; amended terms apply on the next run.
- Boundary reachability: Installed desktop and supervisor expose cross-goal visibility and control actions.
- Why this is / is not agent-owned: Configured caps and retry rules perform enforcement. Operator discretion determines substantive current commitments.
- Evidence: [README.md](https://github.com/beautifulrem/tower/blob/e73f6ef5c5faa3517b20eebb369c07e1ce7cb152/README.md#L32-L45), [README.md](https://github.com/beautifulrem/tower/blob/e73f6ef5c5faa3517b20eebb369c07e1ce7cb152/README.md#L75-L87), [crates/tower-supervisor/src/lib.rs](https://github.com/beautifulrem/tower/blob/e73f6ef5c5faa3517b20eebb369c07e1ce7cb152/crates/tower-supervisor/src/lib.rs#L307-L326), [crates/tower-supervisor/src/control.rs](https://github.com/beautifulrem/tower/blob/e73f6ef5c5faa3517b20eebb369c07e1ce7cb152/crates/tower-supervisor/src/control.rs#L121-L154), [crates/tower-supervisor/src/control.rs](https://github.com/beautifulrem/tower/blob/e73f6ef5c5faa3517b20eebb369c07e1ce7cb152/crates/tower-supervisor/src/control.rs#L175-L218), [crates/tower-supervisor/src/goal_contract.rs](https://github.com/beautifulrem/tower/blob/e73f6ef5c5faa3517b20eebb369c07e1ce7cb152/crates/tower-supervisor/src/goal_contract.rs#L40-L56)
- Basis: structural
- Confidence: medium
- Caveats: Ordinary mechanical scheduling and verification retries do not show a distinct agent-owned S3 mode.

- Whole-system current view: Project goal summaries, lifecycle states, blockers, review/trace and Needs-You inbox.
- Current-control decision scope: Operator controls active commitments and can stop, alter, abandon or resume selected goals after considering the project view.

## S3* — Complementary audit

- State: C
- Function: Audit whether the worker's pinned change satisfies configured acceptance criteria.
- Disturbance / variety regulated: Worker completion or test reports may diverge from the state of the returned artifact.
- Decisive decision or feedback right: Decide which checks are authoritative and how to disposition exceptional failures.
- Decision owner: Project operator composes the applicable verification criteria and holdouts. The verifier derives the configured verdict independently.
- Supporting / enforcement mechanisms: Pinned snapshots, separate checkout, holdout handling, verdict records and rework transitions.
- Closure path: Failed visible checks can relaunch bounded rework. Held-out failures pause for operator action.
- Boundary reachability: Goal submission and retry invoke the installed verifier in the supported execution mode.
- Why this is / is not agent-owned: The supplied verification path can close with authored criteria. It lacks a separate agent that chooses the decisive audit judgment.
- Evidence: [README.md](https://github.com/beautifulrem/tower/blob/e73f6ef5c5faa3517b20eebb369c07e1ce7cb152/README.md#L49-L72), [crates/tower-supervisor/src/verify/mod.rs](https://github.com/beautifulrem/tower/blob/e73f6ef5c5faa3517b20eebb369c07e1ce7cb152/crates/tower-supervisor/src/verify/mod.rs#L246-L276), [crates/tower-supervisor/src/verify/bench.rs](https://github.com/beautifulrem/tower/blob/e73f6ef5c5faa3517b20eebb369c07e1ce7cb152/crates/tower-supervisor/src/verify/bench.rs#L585-L607), [crates/tower-supervisor/src/verify/mod.rs](https://github.com/beautifulrem/tower/blob/e73f6ef5c5faa3517b20eebb369c07e1ce7cb152/crates/tower-supervisor/src/verify/mod.rs#L480-L535)
- Basis: structural
- Confidence: medium
- Caveats: Platform support and the validity of selected tests affect available independent evidence.

- Claim being audited: The submitted change actually satisfies the ratified goal criteria.
- Ordinary reporting path: Worker submission with claims, observations or its own command output.
- Complementary access path: Verifier operates on the recorded pin in a clean checkout and can execute withheld tests.
- Independence boundary: The supervising verifier and held-out inputs are outside the producing worker's normal tool session.
- Who acts on findings: Supervisor routes failures to rework or the project operator's pause/review inbox.

## S4 — Outside-and-then intelligence

- State: P
- Function: Adapt the supported project coding method for subsequent goals.
- Disturbance / variety regulated: Human review directives and repeated independent check failures reveal a need for changed working rules.
- Decisive decision or feedback right: Ratify, edit or discard reusable operating instructions and their scope.
- Decision owner: Project operator through the installed Learning approval path.
- Supporting / enforcement mechanisms: Rule mining over steering and verification evidence, a proposal queue and memory injection.
- Closure path: Approved project/user memory is loaded into later agent sessions' system instructions.
- Boundary reachability: Accepted work triggers mining and the desktop exposes approval. Run configuration reads memory during engine setup.
- Why this is / is not agent-owned: The supervisor derives candidates mechanically. The operator makes the prospective adoption judgment.
- Evidence: [crates/tower-supervisor/src/learning.rs](https://github.com/beautifulrem/tower/blob/e73f6ef5c5faa3517b20eebb369c07e1ce7cb152/crates/tower-supervisor/src/learning.rs#L70-L152), [crates/tower-supervisor/src/learning.rs](https://github.com/beautifulrem/tower/blob/e73f6ef5c5faa3517b20eebb369c07e1ce7cb152/crates/tower-supervisor/src/learning.rs#L217-L288), [crates/tower-supervisor/src/actions.rs](https://github.com/beautifulrem/tower/blob/e73f6ef5c5faa3517b20eebb369c07e1ce7cb152/crates/tower-supervisor/src/actions.rs#L500-L519), [crates/tower-supervisor/src/run/config.rs](https://github.com/beautifulrem/tower/blob/e73f6ef5c5faa3517b20eebb369c07e1ce7cb152/crates/tower-supervisor/src/run/config.rs#L126-L151), [apps/desktop/src-tauri/src/commands_ops.rs](https://github.com/beautifulrem/tower/blob/e73f6ef5c5faa3517b20eebb369c07e1ce7cb152/apps/desktop/src-tauri/src/commands_ops.rs#L52-L69)
- Basis: structural
- Confidence: medium
- Caveats: Candidates can be rejected. Adoption changes the future instructions available to the model rather than guaranteeing compliance.

- External distinction: Operator review expresses requirements outside the producing agent, supplemented by independently observed project-check failures.
- Future / prospective distinction: Learning proposes guidance reusable across later goals, beyond fixing the particular failed submission.
- Adaptation option generated: A candidate project rule derived from a review directive or recurring verification failure.
- Path back into current capability / S3: The operator ratifies project or user memory and the runtime injects it into later supervised sessions.

## S5 — Policy and identity

- State: —
- Function: No supplied project-wide ultimate-purpose or policy adjudication established.
- Disturbance / variety regulated: Possible disputes over enduring project mandate and operating scope.
- Decisive decision or feedback right: Available decisions ratify individual goals, configure projects and adopt working rules.
- Decision owner: The operator owns those actions. No project-level identity adjudication loop is demonstrated.
- Supporting / enforcement mechanisms: Versioned goal contracts, desk-only scope controls and memory approval.
- Closure path: Ratified per-goal terms apply to the next run and approved guidance can apply to future runs.
- Boundary reachability: The operator surfaces are shipped as part of the supervisor.
- Why this is / is not agent-owned: The shown decisions govern goal commitments, access and working practice within the chosen project.
- Evidence: [crates/tower-supervisor/src/goal_contract.rs](https://github.com/beautifulrem/tower/blob/e73f6ef5c5faa3517b20eebb369c07e1ce7cb152/crates/tower-supervisor/src/goal_contract.rs#L18-L56), [crates/tower-supervisor/src/learning.rs](https://github.com/beautifulrem/tower/blob/e73f6ef5c5faa3517b20eebb369c07e1ce7cb152/crates/tower-supervisor/src/learning.rs#L217-L289), [README.md](https://github.com/beautifulrem/tower/blob/e73f6ef5c5faa3517b20eebb369c07e1ce7cb152/README.md#L142-L146)
- Basis: structural
- Confidence: medium
- Caveats: At goal recursion, a contract is constitutive for that goal.

### Absence scope

- Surfaces inspected: Goal ratification and amendment, scope controls, project settings and prospective memory approval.
- Plausible first-party paths checked: Checked parent adjudication of an enduring project mandate through goal contracts or reusable rules.
- Why no material first-party path remains: The routes apply to individual goal commitments or future operating guidance. No formal dispute and returned authority for overarching project identity is supplied.

## Recursion

The project portfolio contains coding goals with separate workspaces. Tower owns the transport and verification machinery while the operator holds ratification and discretionary portfolio decisions.

## Variety and escalation

Queue conflicts, verifier findings, operator cards and approved instructions return to current or later operating turns according to the supported control routes.

## Evidence gaps

Static pinned source only. No engine, provider, target CI or sandbox was executed. Verification support depends on the platform and configured criteria.
