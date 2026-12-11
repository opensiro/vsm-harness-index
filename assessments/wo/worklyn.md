---
harness_id: worklyn
project_name: Worklyn
repository: https://github.com/worklyn-ai/worklyn
review_ref: cc7b674a2a8661020eb637cb8a976d6407a9c166
reviewed_at: 2026-12-11
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: C
autonomy_s3: P
autonomy_s3_star: A
autonomy_s4: —
autonomy_s5: —
---
# Worklyn

## Review boundary

- System in focus: Worklyn self-hosted server, review and automation flows, and enrolled workers executing repository jobs.
- Purpose and identity: Deliver software goals through supervised planning, implementation, review and shipping.
- Relevant environment: Project repositories, operator/owner, worker machines and their supported CLI model providers.
- Standard-distribution boundary: First-party server and worker packages, authenticated web/API actions, Git branches, optional flows and approved configuration.
- Credited operating / distribution surfaces: Worker job and workspace executors, goal-plan dispatch, integration conflict return, editable active goals and branch-review automation.
- Adjacent first-party surfaces excluded from ownership: Repository development/CI, product roadmap and external Flow project tracking as a downstream display.
- First-party operating / deployment modes considered: Goal team with a human supervisor and automation flow with an explicit read-only job review. Optional designs and memory were checked for adaptation.
- Recursion level: One active software-goal team and its operating Worklyn deployment, excluding the host business.
- Reviewed revision: cc7b674a2a8661020eb637cb8a976d6407a9c166
- Observation date: 2026-12-11
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The server records goals, tasks and executions. It starts a manager planning task, materializes approved dependencies, assigns specialist tasks to workers and exposes progress. Workers prepare Git checkouts and launch supported agents, capture work as commits/diffs, and emit the results. Configured review flows can start a distinct read-only conversation against a completed branch and route a verdict back to execution. Ordinary shipping remains a distinct owner action or authorized configured workflow. [apps/server/src/services/goals.ts:192-262](https://github.com/worklyn-ai/worklyn/blob/cc7b674a2a8661020eb637cb8a976d6407a9c166/apps/server/src/services/goals.ts#L192-L262), [apps/server/src/services/goals.ts:464-546](https://github.com/worklyn-ai/worklyn/blob/cc7b674a2a8661020eb637cb8a976d6407a9c166/apps/server/src/services/goals.ts#L464-L546), [apps/worker/src/runner.ts:398-431](https://github.com/worklyn-ai/worklyn/blob/cc7b674a2a8661020eb637cb8a976d6407a9c166/apps/worker/src/runner.ts#L398-L431), [apps/server/src/services/flow-runner.ts:574-622](https://github.com/worklyn-ai/worklyn/blob/cc7b674a2a8661020eb637cb8a976d6407a9c166/apps/server/src/services/flow-runner.ts#L574-L622), [apps/server/src/routes/review.ts:237-306](https://github.com/worklyn-ai/worklyn/blob/cc7b674a2a8661020eb637cb8a976d6407a9c166/apps/server/src/routes/review.ts#L237-L306).

## Operational model

Specialist jobs perform implementation or testing against concrete task acceptance criteria. The selected CLI agent chooses repository actions. Runtime assignment, execution records, conflicts and approval are separate sources of constraint and feedback.

## S1 — Operations

- State: A
- Function: Task-owned software implementation and test work.
- Disturbance / variety regulated: Changing repository, code and test observations within a project task.
- Decisive decision or feedback right: Choose edit, investigation and verification actions.
- Decision owner: Agent launched for the assigned job.
- Supporting / enforcement mechanisms: Server task/worker assignment, isolated Git checkout, adapter configuration and attempt records.
- Closure path: Worker passes the task prompt, working folder and tools to a supported agent. It records work and returns its branch/diff or failure. A new attempt can consume review feedback and the updated branch.
- Why this is / is not agent-owned: Neither generated plan nor workflow ordering substitutes for the actual agent-owned repository actions.
- Boundary reachability: The default worker executes configured Claude Code, Codex or Gemini CLI against a project branch. Operator supervision is part of the shipped mode.
- Evidence: [apps/worker/src/runner.ts:167-210](https://github.com/worklyn-ai/worklyn/blob/cc7b674a2a8661020eb637cb8a976d6407a9c166/apps/worker/src/runner.ts#L167-L210), [apps/worker/src/runner.ts:328-350](https://github.com/worklyn-ai/worklyn/blob/cc7b674a2a8661020eb637cb8a976d6407a9c166/apps/worker/src/runner.ts#L328-L350), [apps/worker/src/runner.ts:398-431](https://github.com/worklyn-ai/worklyn/blob/cc7b674a2a8661020eb637cb8a976d6407a9c166/apps/worker/src/runner.ts#L398-L431), [apps/worker/src/runner.ts:487-511](https://github.com/worklyn-ai/worklyn/blob/cc7b674a2a8661020eb637cb8a976d6407a9c166/apps/worker/src/runner.ts#L487-L511)
- Basis: structural
- Confidence: high
- Caveats: Scope is successfully configured agent jobs. No live model or worker fleet was invoked.

## S2 — Coordination

- State: C
- Function: Attenuate incompatible changes and stale dependency assumptions among goal tasks.
- Disturbance / variety regulated: Two active task branches may conflict at integration or rely on another task's code before merge.
- Decisive decision or feedback right: Choose dependency and merge treatment, with a defined bounded conflict return.
- Decision owner: Plan proposes initial relations. Authorized operator or configured workflow owns integration and changes to those relations.
- Supporting / enforcement mechanisms: Separate task branches, dependency gating, merge-conflict detection, retry cap and dispatch.
- Closure path: A merge conflict requeues the producer with the current goal branch. Worker syncs and may repair before a new review. A successful merge unlocks dependents against the advanced goal branch.
- Why this is / is not agent-owned: Local agent edits can fix its assigned conflict. The decision to impose the inter-task relation and feedback is supplied by the approved plan/control path.
- Boundary reachability: Standard goal task acceptance and goal advancement invoke the task merge and same-agent feedback path.
- Evidence: [apps/server/src/services/accept.ts:64-118](https://github.com/worklyn-ai/worklyn/blob/cc7b674a2a8661020eb637cb8a976d6407a9c166/apps/server/src/services/accept.ts#L64-L118), [apps/server/src/services/goals.ts:601-635](https://github.com/worklyn-ai/worklyn/blob/cc7b674a2a8661020eb637cb8a976d6407a9c166/apps/server/src/services/goals.ts#L601-L635), [apps/worker/src/runner.ts:328-352](https://github.com/worklyn-ai/worklyn/blob/cc7b674a2a8661020eb637cb8a976d6407a9c166/apps/worker/src/runner.ts#L328-L352), [apps/worker/src/runner.ts:487-493](https://github.com/worklyn-ai/worklyn/blob/cc7b674a2a8661020eb637cb8a976d6407a9c166/apps/worker/src/runner.ts#L487-L493)
- Basis: structural
- Confidence: high
- Caveats: Rework is capped and applies only after a real integration conflict.
- Distinct S1 units: Separate specialist jobs with their own outcomes and task branches.
- Inter-S1 disturbance: Conflicting edits against the common goal branch and dependent work against stale prerequisites.
- Attenuating coordination relation: Separate branches, completion-dependent release and merge-triggered producer rework against the live shared branch.
- Feedback into subsequent S1 behaviour: The producer receives syncBranch on the new attempt; dependents dispatch only after prerequisite integration.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The same-agent retry reacts to a concrete branch collision and changes the repository baseline of corrective work.

## S3 — Inside-and-now control

- State: P
- Function: Supervision of current commitments across the active software goal.
- Disturbance / variety regulated: A live team goal can need changed scope, dependency relations, capacity or specialist assignment.
- Decisive decision or feedback right: Approve team commitments and revise pending or queued work while the goal runs.
- Decision owner: Authorized human project operator in the supervised goal mode.
- Supporting / enforcement mechanisms: Goal dashboard and current task state, role/model choice, dependency revalidation, transactional queue withdrawal and redispatch.
- Closure path: The human sees work state and revises a pending task's role, criteria or dependencies. The service blocks conflicting updates to started work, changes readiness, updates the queue and dispatches the affected staff against the new goal state.
- Why this is / is not agent-owned: The manager proposes a plan and one configured reviewer can disposition it, but the live whole-goal editing and reallocation path in this mode is human-governed.
- Boundary reachability: Deployed authenticated goal API exposes progress and permits current-goal task edits after approval with runtime queue enforcement.
- Evidence: [apps/server/src/routes/goals.ts:72-117](https://github.com/worklyn-ai/worklyn/blob/cc7b674a2a8661020eb637cb8a976d6407a9c166/apps/server/src/routes/goals.ts#L72-L117), [apps/server/src/services/goal-edits.ts:135-212](https://github.com/worklyn-ai/worklyn/blob/cc7b674a2a8661020eb637cb8a976d6407a9c166/apps/server/src/services/goal-edits.ts#L135-L212), [apps/server/src/services/goals.ts:464-546](https://github.com/worklyn-ai/worklyn/blob/cc7b674a2a8661020eb637cb8a976d6407a9c166/apps/server/src/services/goals.ts#L464-L546)
- Basis: structural
- Confidence: high
- Caveats: Scoped to one current software goal, including its active portfolio of task branches, and to still-mutable work.
- Whole-system current view: One active goal, its live task states, dependencies, work already merged, assignments and outstanding commitments.
- Current-control decision scope: Change the active goal's pending task portfolio (assignment, readiness, criteria and dependencies), with changes returned through the authenticated goal API into dispatch.

## S3* — Complementary audit

- State: A
- Function: Complementary review of a finished job's actual branch under configured automation.
- Disturbance / variety regulated: Producer summaries can miss defects or changes visible only in raw source.
- Decisive decision or feedback right: Judge the completed work against review criteria and decide whether corrective work is needed.
- Decision owner: Distinct review agent in a separately started conversation, with the feedback and round cap enforced by the flow runner.
- Supporting / enforcement mechanisms: Configured review step, read-only ask mode, explicit target task branch, verdict parser and rework queue.
- Closure path: Work completion triggers a review. The reviewer gets direct access to the branch and affected files. A changes verdict queues a new attempt in the producing job and the result goes through review again. Rejection or exhausted rounds fail the step.
- Why this is / is not agent-owned: Configured criteria set the evaluation scope; the reviewer decides the actual verdict and required correction.
- Boundary reachability: A supported automation flow with job then review steps dispatches a branch-bound ask and receives its agent verdict natively.
- Evidence: [apps/server/src/services/flow-runner.ts:536-621](https://github.com/worklyn-ai/worklyn/blob/cc7b674a2a8661020eb637cb8a976d6407a9c166/apps/server/src/services/flow-runner.ts#L536-L621), [apps/server/src/services/flow-runner.ts:649-717](https://github.com/worklyn-ai/worklyn/blob/cc7b674a2a8661020eb637cb8a976d6407a9c166/apps/server/src/services/flow-runner.ts#L649-L717), [apps/worker/src/runner.ts:398-431](https://github.com/worklyn-ai/worklyn/blob/cc7b674a2a8661020eb637cb8a976d6407a9c166/apps/worker/src/runner.ts#L398-L431), [apps/worker/src/runner.ts:495-503](https://github.com/worklyn-ai/worklyn/blob/cc7b674a2a8661020eb637cb8a976d6407a9c166/apps/worker/src/runner.ts#L495-L503)
- Basis: structural
- Confidence: high
- Caveats: Credit is limited to branch review. A summary-only target is insufficient. Shared provider/backend can limit independence for some claims.
- Claim being audited: Correctness of the producer's implemented changes against the review criterion.
- Ordinary reporting path: Producer execution status, summary and recorded diff.
- Complementary access path: Separate, read-only review conversation bound to the implementation branch and able to inspect actual files and diff.
- Independence boundary: Different conversation and role with no producer decision right over the verdict; configured provider may be the same.
- Who acts on findings: Automation routes the verdict to the producer as new work or fails the step. The producer owns its response.

## S4 — Outside-and-then intelligence

- State: —
- Function: No prospective environment-driven capability adaptation loop established.
- Disturbance / variety regulated: Changing software requirements, role coverage and repository conventions.
- Decisive decision or feedback right: Choose future team specialization and accept durable lessons.
- Decision owner: Human defines needs and confirms new role or memory; the assistant drafts.
- Supporting / enforcement mechanisms: Agent Studio, owner-authenticated agent creation, project-memory suggestion harvesting and approval.
- Closure path: Role drafts add target capability when approved. A task may yield a candidate project lesson. Both paths begin with local work or operator instructions and no supplied future environmental model was traced into them.
- Why this is / is not agent-owned: Adaptable configuration and ordinary project learning do not themselves establish an owned external-sensing and option-comparison loop.
- Evidence: [README.md:239-255](https://github.com/worklyn-ai/worklyn/blob/cc7b674a2a8661020eb637cb8a976d6407a9c166/README.md#L239-L255), [apps/server/src/routes/agents.ts:24-44](https://github.com/worklyn-ai/worklyn/blob/cc7b674a2a8661020eb637cb8a976d6407a9c166/apps/server/src/routes/agents.ts#L24-L44), [apps/server/src/services/memory.ts:251-286](https://github.com/worklyn-ai/worklyn/blob/cc7b674a2a8661020eb637cb8a976d6407a9c166/apps/server/src/services/memory.ts#L251-L286), [apps/server/src/services/goals.ts:55-98](https://github.com/worklyn-ai/worklyn/blob/cc7b674a2a8661020eb637cb8a976d6407a9c166/apps/server/src/services/goals.ts#L55-L98)
- Basis: structural
- Confidence: high
- Caveats: The generic flow engine can support custom future-oriented workflows supplied by an operator.

### Absence scope

- Surfaces inspected: Agent Studio, memory, planning, automation and external Flow integration docs.
- Plausible first-party paths checked: Role proposal/approval, project lessons, timed jobs and mirroring external status.
- Why no material first-party path remains: The supplied mechanisms lack a dedicated external-and-prospective decision and return obligation over future operational capability.

## S5 — Policy and identity

- State: —
- Function: No runtime identity-level policy arbitration over the whole assessed team.
- Disturbance / variety regulated: Changes in role definitions and constraints on project execution or release.
- Decisive decision or feedback right: Set permissions, define roles and authorize final delivery.
- Decision owner: Human workspace owner under app role checks.
- Supporting / enforcement mechanisms: Owner-only agent changes, task/goal approval and release endpoint.
- Closure path: A role definition or approval takes effect within a configured agent or goal. The observed paths do not carry a conflict about the team's ultimate identity to authority and back as standing policy.
- Why this is / is not agent-owned: Final merge authority settles shipping of current work, and editable role profiles define a local operating constraint.
- Evidence: [apps/server/src/routes/agents.ts:24-44](https://github.com/worklyn-ai/worklyn/blob/cc7b674a2a8661020eb637cb8a976d6407a9c166/apps/server/src/routes/agents.ts#L24-L44), [apps/server/src/services/agents.ts:191-237](https://github.com/worklyn-ai/worklyn/blob/cc7b674a2a8661020eb637cb8a976d6407a9c166/apps/server/src/services/agents.ts#L191-L237), [apps/server/src/routes/review.ts:237-306](https://github.com/worklyn-ai/worklyn/blob/cc7b674a2a8661020eb637cb8a976d6407a9c166/apps/server/src/routes/review.ts#L237-L306)
- Basis: structural
- Confidence: high
- Caveats: The organization using Worklyn may have additional governance outside the platform.

### Absence scope

- Surfaces inspected: Owner role administration, release authorization and goal role/permission configuration.
- Plausible first-party paths checked: Standing specialist profile edits, shipping escalation and project setup consent.
- Why no material first-party path remains: These decisions remain operational or per-role and do not evidence an ultimate policy loop balancing current regulation and future adaptation.

## Recursion, variety, and escalation

Specialists absorb task-level variety and return attempt artifacts. The active goal supervisor can change pending commitments. Boundaries include read-only review jobs, merge-conflict return and an authorized release gate.

## Evidence gaps

Evidence is from the frozen source, including automation feedback branches. No model, worker fleet, external Flow service, or live review outcome was invoked. Review isolation is scoped to the complementary branch path.
