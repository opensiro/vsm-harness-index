---
harness_id: liza
project_name: Liza
repository: https://github.com/liza-mas/liza
review_ref: 6d54d61e15d79e5e37c814dfc262ae0e1143ac68
reviewed_at: 2026-11-30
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

# Liza

## Review boundary

- System in focus: Installed Liza multi-agent project supervisor, task graph and doer/reviewer/orchestrator roles.
- Purpose and identity: Deliver a user-specified software goal through reviewed artifacts and integrated changes.
- Relevant environment: Local Git project, user/operator, installed provider CLIs, sandboxed processes and changing worktree evidence.
- Standard-distribution boundary: Shipped Go CLI, embedded workflow contracts, blackboard, supervisor, provider adapters and review/transition commands.
- Credited operating / distribution surfaces: Standard MAS doer/reviewer/orchestrator loops, dependency repair, sprint and human checkpoint controls.
- Adjacent first-party surfaces excluded from ownership: External provider internals, repository dogfood, CI, test fixtures, host administration and product maintainers.
- First-party operating / deployment modes considered: Supervised MAS with human checkpoints and operator-selectable unattended auto-resume. Adversarial pairing was considered as an adjacent narrower run.
- Recursion level: One governed MAS project/sprint including its agent-role cells.
- Reviewed revision: 6d54d61e15d79e5e37c814dfc262ae0e1143ac68
- Observation date: 2026-11-30
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The supervisor supplies role-specific prompts and launch paths. The blackboard tracks operational scope, ownership, task graph and artifact revisions, while Git supplies isolated worktrees. A separate review claim can bind a verdict to the submitted artifact. An orchestrator wakes on current sprint and blocked-task evidence. [README.md](https://github.com/liza-mas/liza/blob/6d54d61e15d79e5e37c814dfc262ae0e1143ac68/README.md#L341-L460) · [internal/agent/strategy_orchestrator.go](https://github.com/liza-mas/liza/blob/6d54d61e15d79e5e37c814dfc262ae0e1143ac68/internal/agent/strategy_orchestrator.go#L151-L227) · [internal/ops/claim_reviewer_task.go](https://github.com/liza-mas/liza/blob/6d54d61e15d79e5e37c814dfc262ae0e1143ac68/internal/ops/claim_reviewer_task.go#L208-L349) · [internal/ops/submit_verdict.go](https://github.com/liza-mas/liza/blob/6d54d61e15d79e5e37c814dfc262ae0e1143ac68/internal/ops/submit_verdict.go#L103-L145) · [docs/liza-hardened-mas.md](https://github.com/liza-mas/liza/blob/6d54d61e15d79e5e37c814dfc262ae0e1143ac68/docs/liza-hardened-mas.md#L334-L379)

## Operational model

Doers choose substantive work and use provider tooling on scoped artifacts. Reviewers directly inspect submissions and own binding verdicts. The orchestrator uses current sprint evidence to repair dependencies or change committed work. The runtime enforces leases, authorization and transitions. The operator can exercise a separately closed sprint-control mode.

## S1 — Operations

- State: A
- Function: Deliver a scoped software task or specification artifact.
- Disturbance / variety regulated: Unknown project facts, implementation mistakes and evolving test/working-tree observations.
- Decisive decision or feedback right: Choose operational investigation, artifact changes, validation and a submission revision.
- Decision owner: A first-party launched doer role backed by a configured coding agent.
- Supporting / enforcement mechanisms: Provider runner, role instructions, worktree isolation, claim lease and submission gate.
- Closure path: The doer writes a scoped artifact, runs relevant checks and submits it at a source commit; subsequent responses address returned feedback.
- Boundary reachability: Standard MAS runtime launches coding and planning doers in a claimed delivery task.
- Why this is / is not agent-owned: Choose operational investigation, artifact changes, validation and a submission revision. Owner in the credited mode: A first-party launched doer role backed by a configured coding agent.
- Evidence: [README.md](https://github.com/liza-mas/liza/blob/6d54d61e15d79e5e37c814dfc262ae0e1143ac68/README.md#L341-L460) · [internal/ops/submit_review.go](https://github.com/liza-mas/liza/blob/6d54d61e15d79e5e37c814dfc262ae0e1143ac68/internal/ops/submit_review.go#L74-L116) · [docs/liza-hardened-mas.md](https://github.com/liza-mas/liza/blob/6d54d61e15d79e5e37c814dfc262ae0e1143ac68/docs/liza-hardened-mas.md#L334-L379)
- Basis: structural
- Confidence: moderate
- Caveats: Inference from pinned first-party code and shipped documentation.

## S2 — Coordination

- State: A
- Function: Regulate interference between parallel delivery units that rely on each other's artifacts.
- Disturbance / variety regulated: Incorrect, superseded, reversed or cycling producer dependencies prevent downstream progress or cause duplicated work.
- Decisive decision or feedback right: Choose the correct prerequisite, lock ordering where needed, or resolve the consumer's conflicting dependency path.
- Decision owner: The active project orchestrator agent.
- Supporting / enforcement mechanisms: Workspace isolation, task graph state, dependency repair operations and runtime guards.
- Closure path: Graph repairs update held or claimable work, and returned verification evidence checks the downstream task's progress.
- Boundary reachability: Normal blocked-task wake gives the orchestrator the specific repair operations and requires verification into the consumer.
- Why this is / is not agent-owned: Choose the correct prerequisite, lock ordering where needed, or resolve the consumer's conflicting dependency path. Owner in the credited mode: The active project orchestrator agent.
- Evidence: [internal/agent/strategy_orchestrator.go](https://github.com/liza-mas/liza/blob/6d54d61e15d79e5e37c814dfc262ae0e1143ac68/internal/agent/strategy_orchestrator.go#L151-L227) · [internal/prompts/templates/wake_blocked_tasks.tmpl](https://github.com/liza-mas/liza/blob/6d54d61e15d79e5e37c814dfc262ae0e1143ac68/internal/prompts/templates/wake_blocked_tasks.tmpl#L14-L74) · [internal/ops/repair_superseded_dependencies.go](https://github.com/liza-mas/liza/blob/6d54d61e15d79e5e37c814dfc262ae0e1143ac68/internal/ops/repair_superseded_dependencies.go#L145-L232)
- Basis: structural
- Confidence: moderate
- Caveats: Isolation and leases enforce settled scopes. The coordinator still selects and verifies substantive graph correction.
- Distinct S1 units: Parallel doer-role instances delivering task artifacts, including planner, writer, coding and integration units at the project recursion.
- Inter-S1 disturbance: A stale or wrong dependency causes a downstream agent to wait on a superseded or incompatible output. Cyclic or reversed repair edges can amplify the blockage.
- Attenuating coordination relation: The orchestrator reasons over the concrete blocker chain, chooses edge repair, replacement or a hold, and records/revalidates the graph transaction.
- Feedback into subsequent S1 behaviour: Updated prerequisites and scoped assignments change subsequent claimability or agent inputs. A check confirms the formerly blocked consumer is eligible or progresses.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The intervention targets an interacting pair of producers and consumers whose actual artifact dependency conflicts with the previous graph.

## S3 — Inside-and-now control

- State: A(P)
- Function: Maintain current coherence and commitments of the whole active sprint.
- Disturbance / variety regulated: Blocking tasks, exhausted paths, drift from current commitments and a sprint stalled on scope or fan-in.
- Decisive decision or feedback right: Choose current recovery scope and allocation, or separately choose how current operations resume or stop after a whole-sprint checkpoint.
- Decision owner: Orchestrator model in autonomous operation; authorized human operator in checkpoint mode.
- Supporting / enforcement mechanisms: Blackboard and dashboard, wake classification, enforced checkpoints and transition operations.
- Closure path: Agent operations change work available to downstream roles. Parent checkpoint decisions persist into resume, replan, pivot or stop paths.
- Boundary reachability: The orchestrator receives the live current view in normal operation and the shipped non-auto-resume mode surfaces a sprint summary and operator decision.
- Why this is / is not agent-owned: Choose current recovery scope and allocation, or separately choose how current operations resume or stop after a whole-sprint checkpoint. Owner in the credited mode: Orchestrator model in autonomous operation; authorized human operator in checkpoint mode.
- Evidence: [internal/agent/orchestrator_dashboard.go](https://github.com/liza-mas/liza/blob/6d54d61e15d79e5e37c814dfc262ae0e1143ac68/internal/agent/orchestrator_dashboard.go#L17-L83) · [internal/agent/strategy_orchestrator.go](https://github.com/liza-mas/liza/blob/6d54d61e15d79e5e37c814dfc262ae0e1143ac68/internal/agent/strategy_orchestrator.go#L151-L227) · [internal/prompts/templates/wake_blocked_tasks.tmpl](https://github.com/liza-mas/liza/blob/6d54d61e15d79e5e37c814dfc262ae0e1143ac68/internal/prompts/templates/wake_blocked_tasks.tmpl#L14-L74) · [specs/protocols/sprint-governance.md](https://github.com/liza-mas/liza/blob/6d54d61e15d79e5e37c814dfc262ae0e1143ac68/specs/protocols/sprint-governance.md#L144-L193)
- Basis: structural
- Confidence: moderate
- Caveats: Auto-resuming a mechanical checkpoint earns no autonomy on its own. S3 base is evidenced by the agent's delegated scope and recovery decisions.
- Whole-system current view: Project sprint, scope, task distribution, anomalies, blocked chain heads, planning readiness and human notes.
- Current-control decision scope: Recommit blocked work, author or hold a prerequisite, rescope a plan, review a stalled sprint and release, replan or stop active work.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Orchestrator model | Active sprint has blocked/colliding commitments | Choose, apply and validate rescoping or prerequisite repair and return availability to agents | [internal/agent/orchestrator_dashboard.go](https://github.com/liza-mas/liza/blob/6d54d61e15d79e5e37c814dfc262ae0e1143ac68/internal/agent/orchestrator_dashboard.go#L17-L83) · [internal/prompts/templates/wake_blocked_tasks.tmpl](https://github.com/liza-mas/liza/blob/6d54d61e15d79e5e37c814dfc262ae0e1143ac68/internal/prompts/templates/wake_blocked_tasks.tmpl#L14-L74) |
| Parent (`P`) | Authorized sprint operator | Whole-sprint checkpoint or stalled scope | Review current commitments and return resume, replan, pivot or stop into running controls | [specs/protocols/sprint-governance.md](https://github.com/liza-mas/liza/blob/6d54d61e15d79e5e37c814dfc262ae0e1143ac68/specs/protocols/sprint-governance.md#L144-L193) |

## S3* — Complementary audit

- State: A
- Function: Provide complementary direct verification of task claims before integration.
- Disturbance / variety regulated: Routine status and supplied tests can miss regressions or coverage gaps in the committed changes.
- Decisive decision or feedback right: Evaluate the actual submitted revision under the review contract and issue an accountable verdict.
- Decision owner: Separately claimed reviewer agent, or eligible reviewer quorum for significant work.
- Supporting / enforcement mechanisms: Independent reviewer role and claim verification, revision binding, verdict transition and integration gate.
- Closure path: Approval or rejection updates the task and constrains merge or subsequent correction.
- Boundary reachability: The shipped role runner takes independent reviewer claims and the source verdict transaction returns the decision to the workflow.
- Why this is / is not agent-owned: Evaluate the actual submitted revision under the review contract and issue an accountable verdict. Owner in the credited mode: Separately claimed reviewer agent, or eligible reviewer quorum for significant work.
- Evidence: [docs/liza-hardened-mas.md](https://github.com/liza-mas/liza/blob/6d54d61e15d79e5e37c814dfc262ae0e1143ac68/docs/liza-hardened-mas.md#L177-L253) · [internal/ops/claim_reviewer_task.go](https://github.com/liza-mas/liza/blob/6d54d61e15d79e5e37c814dfc262ae0e1143ac68/internal/ops/claim_reviewer_task.go#L208-L349) · [internal/agent/strategy_reviewer.go](https://github.com/liza-mas/liza/blob/6d54d61e15d79e5e37c814dfc262ae0e1143ac68/internal/agent/strategy_reviewer.go#L239-L312) · [internal/ops/submit_verdict.go](https://github.com/liza-mas/liza/blob/6d54d61e15d79e5e37c814dfc262ae0e1143ac68/internal/ops/submit_verdict.go#L103-L145) · [docs/liza-hardened-mas.md](https://github.com/liza-mas/liza/blob/6d54d61e15d79e5e37c814dfc262ae0e1143ac68/docs/liza-hardened-mas.md#L334-L379)
- Basis: structural
- Confidence: moderate
- Caveats: Different providers are optional. Operator participation in a different mode does not remove the runtime separation of doer and reviewer roles.
- Claim being audited: The exact submitted result satisfies the goal/task contract and acceptance evidence.
- Ordinary reporting path: Doer checkpoint, declared tests and submission commit.
- Complementary access path: A separately reserved reviewer reads the reviewed source diff and artifacts instead of relying on the checkpoint.
- Independence boundary: Separate roles and claims enforce author/reviewer separation, and significant work can require quorum and configured provider diversity.
- Who acts on findings: Supervisor and state transactions implement the verdict, returning rejections for correction and allowing reviewed results to integrate.

## S4 — Outside-and-then intelligence

- State: —
- Function: No material first-party external/prospective adaptation decision loop at the delivery-harness boundary.
- Disturbance / variety regulated: Possible future changes in external constraints, provider environment or engineering operating model.
- Decisive decision or feedback right: No traced method selecting prospective capability adaptations from a modeled external change.
- Decision owner: No evidenced decisive adaptation owner.
- Supporting / enforcement mechanisms: Project specification changes, retrospective, discovery triage and human notes.
- Closure path: Project spec changes alter future tasks, and retrospective decisions can be recorded. No shipped feedback links prospective outside evidence to adaptation of the harness's capability.
- Boundary reachability: The retrospective and spec evolution protocols are available within the project. Their supplied inputs and outputs concern delivery scope and its operational findings.
- Why this is / is not agent-owned: The inspected reachable paths do not supply the decisive loop described above.
- Evidence: [specs/protocols/sprint-governance.md](https://github.com/liza-mas/liza/blob/6d54d61e15d79e5e37c814dfc262ae0e1143ac68/specs/protocols/sprint-governance.md#L294-L393) · [specs/protocols/sprint-governance.md](https://github.com/liza-mas/liza/blob/6d54d61e15d79e5e37c814dfc262ae0e1143ac68/specs/protocols/sprint-governance.md#L144-L193) · [internal/prompts/templates/wake_blocked_tasks.tmpl](https://github.com/liza-mas/liza/blob/6d54d61e15d79e5e37c814dfc262ae0e1143ac68/internal/prompts/templates/wake_blocked_tasks.tmpl#L14-L74)
- Basis: structural
- Confidence: moderate
- Caveats: Project-spec evolution is meaningful within product delivery and is recorded at the declared harness boundary.

### Absence scope

- Surfaces inspected: Sprint retrospective, specification evolution, discovery/blocked triage and operator control.
- Plausible first-party paths checked: Assessment of changing tool/provider or external future conditions, comparison of prospective operating capabilities and feedback into the harness configuration.
- Why no material first-party path remains: The source-backed path amends the software specification and reprioritizes task delivery. The inspected retrospectives record internal operational lessons without a first-party outside-and-then capability decision closure.

## S5 — Policy and identity

- State: —
- Function: No material first-party ultimate policy or identity loop in the selected project.
- Disturbance / variety regulated: Identity or ultimate-policy dispute beyond a sprint or software specification.
- Decisive decision or feedback right: No traced legitimate identity-level matter adjudication and authoritative return as a new constitutive policy.
- Decision owner: No evidenced decisive owner for such a runtime loop.
- Supporting / enforcement mechanisms: Operator governance, hard stops, role policy and project specification editing.
- Closure path: Current project work and gates respond to parent decisions. No identity-level governing decision route is supplied in those mechanisms.
- Boundary reachability: Sprint checkpoints and operator controls are shipped. They address the goals and commitments of a delivery run.
- Why this is / is not agent-owned: The inspected reachable paths do not supply the decisive loop described above.
- Evidence: [README.md](https://github.com/liza-mas/liza/blob/6d54d61e15d79e5e37c814dfc262ae0e1143ac68/README.md#L341-L460) · [specs/protocols/sprint-governance.md](https://github.com/liza-mas/liza/blob/6d54d61e15d79e5e37c814dfc262ae0e1143ac68/specs/protocols/sprint-governance.md#L144-L193) · [specs/protocols/sprint-governance.md](https://github.com/liza-mas/liza/blob/6d54d61e15d79e5e37c814dfc262ae0e1143ac68/specs/protocols/sprint-governance.md#L294-L393) · [docs/liza-hardened-mas.md](https://github.com/liza-mas/liza/blob/6d54d61e15d79e5e37c814dfc262ae0e1143ac68/docs/liza-hardened-mas.md#L177-L253)
- Basis: structural
- Confidence: moderate
- Caveats: The user is a legitimate parent for certain project decisions; evidence here only credits a closed current-control mode.

### Absence scope

- Surfaces inspected: Project goals and resume/stop, checkpoint/replan, role and tool enforcement, spec evolution.
- Plausible first-party paths checked: Ultimate authority deliberation over the harness's identity or constitutive policy and returned rules into runtime governance.
- Why no material first-party path remains: Reviewed routes decide sprint scope, task constraints and project requirements. Arbitrary edits and contributor governance do not establish a shipped identity-level closure.

## Recursion

Delivery cells and independent review work sit below the MAS project. External coding CLIs supply models and tool execution but their internal governance is outside this boundary.

## Variety and escalation

Repeated failures and blocked work trigger wake or checkpoint paths. Their organizational effect depends on the actual rescoping or intervention returned by the model or operator.

## Evidence gaps

Source-first inspection of the pinned distribution. No live sprint, provider run or independent secondary semantic review was performed. The distinct checkpoint mode is based on the shipped contract and supervisor paths.
