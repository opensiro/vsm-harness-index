---
harness_id: entropy-quat3rnion
project_name: Entropy (Quat3rnion)
repository: https://github.com/Quat3rnion/entropy
review_ref: 7bf08fc73f0ccdc57601ad77ba6c671c52884023
reviewed_at: 2026-12-16
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: A
autonomy_s3: C(P)
autonomy_s3_star: A
autonomy_s4: ?
autonomy_s5: P
---
# Entropy (Quat3rnion)

## Review boundary

- System in focus: One enrolled project within the self-hosted Entropy controller, its card workers, orchestration and review services.
- Purpose and identity: Produce verified software changes and controlled system administration work.
- Relevant environment: Operator, enrolled repository, model providers, forge and configured host tools.
- Standard-distribution boundary: Controller, web/CLI clients, native board dispatch, triage, card-run lifecycle, review, goals, permission and publication services.
- Credited operating / distribution surfaces: Model card work, automated triage and dependencies, project board control, separately admitted reviewer, project policy enforcement and operator configuration.
- Adjacent first-party surfaces excluded from ownership: Release CI, developer trials, future product milestones and fixture screenshots; no live Discord deployment credit.
- First-party operating / deployment modes considered: Manual and automatic dispatch, auto-triage with approved reviewer, plan/general chat, patch-only and forge publication, goal heartbeat and operator mode.
- Recursion level: One enrolled project with separately dispatched cards as S1 units; controller-wide administration is a parent when relevant.
- Reviewed revision: 7bf08fc73f0ccdc57601ad77ba6c671c52884023
- Observation date: 2026-12-16
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The controller records kanban cards, attempts, verification evidence and review results. Project settings select dispatch and spending limits; auto-triage invokes a model and materializes card specs or linked children. Worker phases run an agent loop under provider and execution policy. The separate auto-review service receives pinned candidate evidence; verdicts can request bounded rework or proceed under publication policy. The project board and Control Center expose state, priorities and operator intervention. [README.md](https://github.com/Quat3rnion/entropy/blob/7bf08fc73f0ccdc57601ad77ba6c671c52884023/README.md#L3-L7); [docs/kanban-workflow.md](https://github.com/Quat3rnion/entropy/blob/7bf08fc73f0ccdc57601ad77ba6c671c52884023/docs/kanban-workflow.md#L24-L60); [crates/harness/src/card_run_lifecycle/execute.rs](https://github.com/Quat3rnion/entropy/blob/7bf08fc73f0ccdc57601ad77ba6c671c52884023/crates/harness/src/card_run_lifecycle/execute.rs#L3070-L3120); [crates/harness/src/auto_review/sweep.rs](https://github.com/Quat3rnion/entropy/blob/7bf08fc73f0ccdc57601ad77ba6c671c52884023/crates/harness/src/auto_review/sweep.rs#L100-L175); [docs/settings.md](https://github.com/Quat3rnion/entropy/blob/7bf08fc73f0ccdc57601ad77ba6c671c52884023/docs/settings.md#L6-L31).

## Operational model

S1 units are independently claimed cards with model-led implementation; inter-card prerequisites constrain executable bases. Triage decisions populate dependency edges. Project-level board inspection and mutation afford a specific current-control constructor, while operator decisions directly regulate project commitments and resource admission. Review is a separately admitted session over sealed patch/check evidence, not the worker's own narration. Operator retains project publication and execution-policy authority.

## S1 — Operations

- State: A
- Function: Produce verified implementation candidates for cards.
- Disturbance / variety regulated: Task requirements, code state, failed tools and checks.
- Decisive decision or feedback right: Choose semantic edits and tool actions during implementation.
- Decision owner: Card worker model.
- Supporting / enforcement mechanisms: Worktree, provider route, phase context, tool guards and check contract.
- Closure path: Card dispatch claims attempt, worker loop acts in context, output and evidence proceed through verification and review/rework.
- Boundary reachability: Normal card dispatch invokes native worker phase; automatic and manual modes share this path.
- Why this is / is not agent-owned: Model owns implementation choices while deterministic policies enforce restrictions.
- Evidence: [crates/harness/src/card_run_lifecycle/execute.rs](https://github.com/Quat3rnion/entropy/blob/7bf08fc73f0ccdc57601ad77ba6c671c52884023/crates/harness/src/card_run_lifecycle/execute.rs#L3070-L3120); [docs/kanban-workflow.md](https://github.com/Quat3rnion/entropy/blob/7bf08fc73f0ccdc57601ad77ba6c671c52884023/docs/kanban-workflow.md#L87-L110); [docs/kanban-workflow.md](https://github.com/Quat3rnion/entropy/blob/7bf08fc73f0ccdc57601ad77ba6c671c52884023/docs/kanban-workflow.md#L136-L158); [docs/product-scope.md](https://github.com/Quat3rnion/entropy/blob/7bf08fc73f0ccdc57601ad77ba6c671c52884023/docs/product-scope.md#L9-L28)
- Basis: structural
- Confidence: high
- Caveats: Source-only review; no live provider execution.




## S2 — Coordination

- State: A
- Function: Regulate prerequisite interference among independently executable child cards.
- Disturbance / variety regulated: Dependent code work beginning without prerequisite changes.
- Decisive decision or feedback right: Model triage chooses decomposition and dependency positions.
- Decision owner: Native auto-triage model.
- Supporting / enforcement mechanisms: Validated decision, durable claims, child edge records, dependency readiness and verified Git-base gate.
- Closure path: Triage inference returns split; controller inserts children with chosen dependencies; dependent card remains waiting until prerequisite work is integrated in its base.
- Boundary reachability: Auto-triage sweep invokes inference and persists decision automatically; dispatch respects its edges.
- Why this is / is not agent-owned: Without semantic model decision, chosen dependency relationships are lost; deterministic enforcement alone is not the decision owner.
- Evidence: [crates/harness/src/auto_triage/sweep.rs](https://github.com/Quat3rnion/entropy/blob/7bf08fc73f0ccdc57601ad77ba6c671c52884023/crates/harness/src/auto_triage/sweep.rs#L14-L45); [crates/harness/src/auto_triage/inference.rs](https://github.com/Quat3rnion/entropy/blob/7bf08fc73f0ccdc57601ad77ba6c671c52884023/crates/harness/src/auto_triage/inference.rs#L145-L190); [crates/harness/src/board/auto_triage.rs](https://github.com/Quat3rnion/entropy/blob/7bf08fc73f0ccdc57601ad77ba6c671c52884023/crates/harness/src/board/auto_triage.rs#L482-L495); [crates/harness/src/board/auto_triage.rs](https://github.com/Quat3rnion/entropy/blob/7bf08fc73f0ccdc57601ad77ba6c671c52884023/crates/harness/src/board/auto_triage.rs#L754-L797); [docs/kanban-workflow.md](https://github.com/Quat3rnion/entropy/blob/7bf08fc73f0ccdc57601ad77ba6c671c52884023/docs/kanban-workflow.md#L24-L40); [docs/kanban-workflow.md](https://github.com/Quat3rnion/entropy/blob/7bf08fc73f0ccdc57601ad77ba6c671c52884023/docs/kanban-workflow.md#L62-L69)
- Basis: structural
- Confidence: high
- Caveats: Source-only review; no live provider execution.

- Distinct S1 units: Independently dispatched child-card workers.
- Inter-S1 disturbance: Child implementation depends on another child's code, potentially absent from its execution base.
- Attenuating coordination relation: Model-selected dependency positions become edges, and exact prerequisite integration gates later work.
- Feedback into subsequent S1 behaviour: Waiting child becomes eligible only when prerequisite and base conditions are met.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: Edges encode an inter-unit dependency that explicitly prevents premature work; not simply a linear workflow.


## S3 — Inside-and-now control

- State: C(P)
- Function: Adjust current project commitments and resource use.
- Disturbance / variety regulated: Competing ready cards, stalled attempts, spending and available provider capacity.
- Decisive decision or feedback right: Choose priority, readiness or deferment of pending commitments; operator can also adjust project resource limits.
- Decision owner: Configured supervisory agent can be constructed using native board tools; operator is decisive in parent mode.
- Supporting / enforcement mechanisms: Project-scoped board inspection, usage, priority writes, allowed moves, scheduling and spending/concurrency admission.
- Closure path: Inspect project board and usage, return priority/queue or resource decision; saved fields alter next dispatch and limits. Agent current-control loop requires explicit supervisory prompting/schedule and permissions; ordinary operator mode closes directly.
- Boundary reachability: Native project chat exposes board state and mutation tools; operator board and settings are shipped.
- Why this is / is not agent-owned: Agent-facing interface is function-specific, not only generic shell, but a default whole-project discretionary supervisor closure is not established; operator owns the alternative mode.
- Evidence: [docs/kanban-workflow.md](https://github.com/Quat3rnion/entropy/blob/7bf08fc73f0ccdc57601ad77ba6c671c52884023/docs/kanban-workflow.md#L221-L247); [docs/chat.md](https://github.com/Quat3rnion/entropy/blob/7bf08fc73f0ccdc57601ad77ba6c671c52884023/docs/chat.md#L90-L104); [crates/harness/src/board/agent_writes.rs](https://github.com/Quat3rnion/entropy/blob/7bf08fc73f0ccdc57601ad77ba6c671c52884023/crates/harness/src/board/agent_writes.rs#L405-L432); [crates/harness/src/card_run_lifecycle/dispatch.rs](https://github.com/Quat3rnion/entropy/blob/7bf08fc73f0ccdc57601ad77ba6c671c52884023/crates/harness/src/card_run_lifecycle/dispatch.rs#L434-L475); [docs/kanban-workflow.md](https://github.com/Quat3rnion/entropy/blob/7bf08fc73f0ccdc57601ad77ba6c671c52884023/docs/kanban-workflow.md#L87-L129); [docs/settings.md](https://github.com/Quat3rnion/entropy/blob/7bf08fc73f0ccdc57601ad77ba6c671c52884023/docs/settings.md#L6-L31); [docs/settings.md](https://github.com/Quat3rnion/entropy/blob/7bf08fc73f0ccdc57601ad77ba6c671c52884023/docs/settings.md#L49-L61)
- Basis: structural
- Confidence: high
- Caveats: Source-only review; no live provider execution.

- Whole-system current view: One project's cards, states, attempts, usage and configured constraints; cross-project allocation not credited.
- Current-control decision scope: Project pending work ordering/readiness, operator resource and queue intervention; automatic priority sorting and budget enforcement are not agent-owned decisions.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`C`) | Composed project supervisor | Board/usage inspection | Model sets priority via native board update; scheduler reads it; supervisory purpose and invocation must be supplied | [docs/kanban-workflow.md](https://github.com/Quat3rnion/entropy/blob/7bf08fc73f0ccdc57601ad77ba6c671c52884023/docs/kanban-workflow.md#L221-L247); [crates/harness/src/board/agent_writes.rs](https://github.com/Quat3rnion/entropy/blob/7bf08fc73f0ccdc57601ad77ba6c671c52884023/crates/harness/src/board/agent_writes.rs#L405-L432) |
| Parent (`P`) | Project operator/admin | Board, usage and stalled/queued work | Adjust project priorities/holds or admission settings, changing subsequent dispatch | [docs/kanban-workflow.md](https://github.com/Quat3rnion/entropy/blob/7bf08fc73f0ccdc57601ad77ba6c671c52884023/docs/kanban-workflow.md#L87-L129); [docs/settings.md](https://github.com/Quat3rnion/entropy/blob/7bf08fc73f0ccdc57601ad77ba6c671c52884023/docs/settings.md#L6-L31) |


## S3* — Complementary audit

- State: A
- Function: Independently judge verified candidate against acceptance criteria.
- Disturbance / variety regulated: Incomplete or misleading worker completion evidence and semantic defects.
- Decisive decision or feedback right: Approve, request changes or report missing evidence.
- Decision owner: Administrator-approved named reviewer model, in separate read-only session.
- Supporting / enforcement mechanisms: Sealed exact candidate patch, check results, acceptance; independent reviewer session and stale-identity fence.
- Closure path: Prepare sealed evidence, run reviewer without worker transcript/tools, persist terminal verdict; bounded rework or policy-governed completion follows.
- Boundary reachability: Automatic review sweep runs admitted review on eligible verified attempts; changes verdict reserves rework.
- Why this is / is not agent-owned: Model judges semantic acceptance beyond ordinary check result; not deterministic validation alone.
- Evidence: [docs/kanban-workflow.md](https://github.com/Quat3rnion/entropy/blob/7bf08fc73f0ccdc57601ad77ba6c671c52884023/docs/kanban-workflow.md#L42-L60); [crates/harness/src/board/review/automation.rs](https://github.com/Quat3rnion/entropy/blob/7bf08fc73f0ccdc57601ad77ba6c671c52884023/crates/harness/src/board/review/automation.rs#L226-L249); [crates/harness/src/auto_review/sweep.rs](https://github.com/Quat3rnion/entropy/blob/7bf08fc73f0ccdc57601ad77ba6c671c52884023/crates/harness/src/auto_review/sweep.rs#L100-L175); [crates/harness/src/auto_review/sweep.rs](https://github.com/Quat3rnion/entropy/blob/7bf08fc73f0ccdc57601ad77ba6c671c52884023/crates/harness/src/auto_review/sweep.rs#L220-L249); [crates/harness/src/board/review/automation.rs](https://github.com/Quat3rnion/entropy/blob/7bf08fc73f0ccdc57601ad77ba6c671c52884023/crates/harness/src/board/review/automation.rs#L816-L896)
- Basis: structural
- Confidence: high
- Caveats: Source-only review; no live provider execution.

- Claim being audited: Verified candidate actually meets card acceptance criteria.
- Ordinary reporting path: Worker handoff, check records and card status.
- Complementary access path: Independently sealed patch/revision and checks supplied to fresh reviewer without worker transcript.
- Independence boundary: Named approved reviewer, separate read-only session, no tools or publication; no claim of different model weights.
- Who acts on findings: Controller routes changes to bounded rework or leaves card for operator; approval proceeds only under publication policy.


## S4 — Outside-and-then intelligence

- State: ?
- Function: Prospective capability adaptation is plausible but not adjudicated.
- Disturbance / variety regulated: New models or capabilities, future project needs.
- Decisive decision or feedback right: Agent can propose persistent definition/model changes; operator decides exact proposal.
- Decision owner: Operator on proposals; qualified S4 owner unresolved.
- Supporting / enforcement mechanisms: Provider model list, agent edit approvals, scheduled goals and memory consolidation.
- Closure path: Approved edit persists model/prompt for future runs; evidence does not establish a native external sensing and prospective organizational adaptation loop.
- Why this is / is not agent-owned: Configuration proposals provide a concrete capability-change path but external/future distinction and selection as S4 rather than ordinary configuration are unresolved.
- Evidence: [docs/chat.md](https://github.com/Quat3rnion/entropy/blob/7bf08fc73f0ccdc57601ad77ba6c671c52884023/docs/chat.md#L68-L104); [docs/agents-and-models.md](https://github.com/Quat3rnion/entropy/blob/7bf08fc73f0ccdc57601ad77ba6c671c52884023/docs/agents-and-models.md#L125-L165); [crates/harness/src/agent_definition_change.rs](https://github.com/Quat3rnion/entropy/blob/7bf08fc73f0ccdc57601ad77ba6c671c52884023/crates/harness/src/agent_definition_change.rs#L133-L200); [docs/memory.md](https://github.com/Quat3rnion/entropy/blob/7bf08fc73f0ccdc57601ad77ba6c671c52884023/docs/memory.md#L54-L77)
- Basis: unknown
- Confidence: low
- Caveats: No observed or established external strategic sensing-to-adaptation closure; concrete approved agent-change path merits separate deeper review.




## S5 — Policy and identity

- State: P
- Function: Set the enrolled project's binding execution and publication policy.
- Disturbance / variety regulated: Whether autonomous work may mutate or publish, and which constraints govern it.
- Decisive decision or feedback right: Decide project publication mode and execution limits; approve policy changes at authorized role.
- Decision owner: Administrator/owner as legitimate parent authority of enrolled project.
- Supporting / enforcement mechanisms: Control Center, role enforcement, publication policy and exact review routing.
- Closure path: Parent selects binding project policy; persisted policy determines whether reviewed candidates stay local, require approval or route to forge, and constrains inference/publication.
- Boundary reachability: Shipped project settings and controller apply current policy on subsequent attempts and review; no agent may override publication mode via board tools.
- Why this is / is not agent-owned: Human parent owns binding decision about autonomous organization's authority boundary, not the reviewer or dispatcher.
- Evidence: [docs/settings.md](https://github.com/Quat3rnion/entropy/blob/7bf08fc73f0ccdc57601ad77ba6c671c52884023/docs/settings.md#L6-L22); [docs/settings.md](https://github.com/Quat3rnion/entropy/blob/7bf08fc73f0ccdc57601ad77ba6c671c52884023/docs/settings.md#L91-L119); [docs/kanban-workflow.md](https://github.com/Quat3rnion/entropy/blob/7bf08fc73f0ccdc57601ad77ba6c671c52884023/docs/kanban-workflow.md#L57-L60); [docs/kanban-workflow.md](https://github.com/Quat3rnion/entropy/blob/7bf08fc73f0ccdc57601ad77ba6c671c52884023/docs/kanban-workflow.md#L237-L241); [crates/harness/src/board/review/automation.rs](https://github.com/Quat3rnion/entropy/blob/7bf08fc73f0ccdc57601ad77ba6c671c52884023/crates/harness/src/board/review/automation.rs#L848-L896); [crates/harness/src/card_run_lifecycle/dispatch.rs](https://github.com/Quat3rnion/entropy/blob/7bf08fc73f0ccdc57601ad77ba6c671c52884023/crates/harness/src/card_run_lifecycle/dispatch.rs#L476-L485)
- Basis: structural
- Confidence: high
- Caveats: Source-only review; no live provider execution.

- Identity / ultimate-policy issue: Whether the project organization is a patch-producing adviser or may perform forge publication under the parent's chosen mode; binding scope of autonomous action.
- Ultimate authority in each claimed mode: Authorized project administrator/owner. Agent proposals do not replace that authority.
- Return-to-operation path: Stored effective policy is consulted when dispatching and routing approved candidates; incompatible routes stop for operator.


## Recursion

One controller can host several enrolled projects; separate card attempts within a project are operational units. Goal owners can track linked work, but project-wide autonomous current-control ownership is not inferred from a goal-specific heartbeat. The outer administrator defines project policy.

## Variety and escalation

Dependency and Git-base gates prevent premature execution. Failure or unknown review escalates to the operator; bounded rework returns semantic findings. Provider slots, spending and permissions enforce limits without being classified as autonomous decision owners.

## Evidence gaps

Static evidence at the pinned revision only. No live model, hosted provider, forge or Discord run. README explicitly notes an open installed-release gate. S4 requires further evidence for outside-and-then organizational adaptation; no claim that shipped features guarantee viable organization performance.
