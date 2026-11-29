---
harness_id: kander
project_name: Kander
repository: https://github.com/dualface/kander
review_ref: 9818ed6414919aa97ceafc43098dc22e4460da90
reviewed_at: 2026-11-29
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: A
autonomy_s3: A(P)
autonomy_s3_star: A
autonomy_s4: —
autonomy_s5: P
---

# Kander

## Review boundary

- System in focus: A Kander-managed delivery group with active Git, task-group and review modules.
- Purpose and identity: Deliver a user-confirmed group of code changes through bounded worker, coordinator and reviewer roles.
- Relevant environment: Local Git worktrees, Kander CLI and board, configured supported agent CLIs and terminal launcher.
- Standard-distribution boundary: Shipped Kander binary, installed rules, role prompts, task ledger, review and integration gates.
- Credited operating / distribution surfaces: Native orchestrate/start/subscribe/notify/review/coordinator flow, rule injection and parent decision interfaces.
- Adjacent first-party surfaces excluded from ownership: Development and test fixtures, repository-specific AGENTS exceptions and independently installed CLI internals.
- First-party operating / deployment modes considered: Agent-run delivery, supported independent review, and bounded user-supervised recovery, policy and topology changes.
- Recursion level: One delivery group and its task cells. The project operator is the parent authority.
- Reviewed revision: 9818ed6414919aa97ceafc43098dc22e4460da90
- Observation date: 2026-11-29
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Kander launches role-bound sessions with installed workflow rules. Task cards and Git worktrees delimit execution. The board stores dependencies, ownership, receipts and coordinator state. The orchestrator session subscribes to group changes, controls releases and native delivery/repair commands, and closes the group under integration authorization. The review command launches a separately scoped reviewer over pinned Git evidence and returns findings into a controlled disposition pipeline.

## Operational model

Each executing agent owns one card's implementation, verification and delivery. The coordinator owns group ordering and bounded intervention, and never implements a member's change. The review agent owns independent finding judgment. The parent authorizes the governing contract and reserved recovery or policy moves.

## S1 — Operations

- State: A
- Function: Deliver code changes that satisfy a task card.
- Disturbance / variety regulated: Different local code states, tests, dependencies and task-specific failures.
- Decisive decision or feedback right: Choose implementation and verification actions, then publish the task's delivery evidence.
- Decision owner: The task-bound executing agent.
- Supporting / enforcement mechanisms: Agent launcher, card/worktree binding, rules, status and Git verification.
- Closure path: The executing agent observes tests and working-tree state, revises its delivery, and records the linked result for coordinator intake.
- Why this is / is not agent-owned: The shipped start command launches a supported CLI with the card and Kander protocol. Program selection comes from the supported launcher contract.
- Boundary reachability: The native start path binds a supported agent and worktree to the requested card; installed operating rules define the delivery steps.
- Evidence: [internal/launch/start.go](https://github.com/dualface/kander/blob/9818ed6414919aa97ceafc43098dc22e4460da90/internal/launch/start.go#L27-L148), [rules/snippets/execute-group-member.md](https://github.com/dualface/kander/blob/9818ed6414919aa97ceafc43098dc22e4460da90/rules/snippets/execute-group-member.md), [rules/snippets/orchestrate-start.md](https://github.com/dualface/kander/blob/9818ed6414919aa97ceafc43098dc22e4460da90/rules/snippets/orchestrate-start.md#L19-L25).
- Basis: structural
- Confidence: high
- Caveats: Source-backed mode with a configured supported agent CLI.

## S2 — Coordination

- State: A
- Function: Prevent conflicting work or integration between task cells.
- Disturbance / variety regulated: Concurrent edits, hotspots and unmet dependencies could invalidate another card's work.
- Decisive decision or feedback right: Choose ready parallel cells and serialize, defer or resynchronize contending work.
- Decision owner: The orchestration agent, in the supplied task-group mode.
- Supporting / enforcement mechanisms: Worktree isolation, shared dependency graph, board subscription and receipt checks.
- Closure path: Card and integration observations update readiness. The coordinator selects start order or orders owner-side synchronization with new deliveries.
- Why this is / is not agent-owned: The coordinating agent chooses the admissible relationship from project state and enforces it via native commands.
- Boundary reachability: The shipped orchestrate command creates a distinct agent role with the group plan and installed phase rules.
- Distinct S1 units: Separate agents executing different task cards with distinct scopes and worktrees.
- Inter-S1 disturbance: Shared file hotspots and dependencies make one cell's write or integration stale or conflicting for another.
- Attenuating coordination relation: Select disjoint parallel work, serialize shared paths, and dispatch synchronization in dependency order.
- Feedback into subsequent S1 behaviour: Coordinator observes delivery and membership receipts, withholds dependent starts, or authorizes the member to rebase and redeliver.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: Ordering reacts to concrete file or prerequisite interference between accountable workers.
- Evidence: [internal/launch/orchestrate.go](https://github.com/dualface/kander/blob/9818ed6414919aa97ceafc43098dc22e4460da90/internal/launch/orchestrate.go#L48-L139), [rules/KANDER-TASK-GROUP-RULES.md](https://github.com/dualface/kander/blob/9818ed6414919aa97ceafc43098dc22e4460da90/rules/KANDER-TASK-GROUP-RULES.md#L42-L48), [rules/snippets/orchestrate-start.md](https://github.com/dualface/kander/blob/9818ed6414919aa97ceafc43098dc22e4460da90/rules/snippets/orchestrate-start.md#L26-L55), [rules/snippets/orchestrate-start.md](https://github.com/dualface/kander/blob/9818ed6414919aa97ceafc43098dc22e4460da90/rules/snippets/orchestrate-start.md#L63-L74).
- Basis: structural
- Confidence: high
- Caveats: Applies to the shipped group mode with multiple worker cells.

## S3 — Inside-and-now control

- State: A(P)
- Function: Regulate current delivery commitments and intervention across the group.
- Disturbance / variety regulated: Stuck workers, invalid delivery state, conflicting resource use or blockers beyond delegated authority.
- Decisive decision or feedback right: Choose bounded holding, dispatch, verification or integration interventions, or reserve recovery to the user.
- Decision owner: The coordinator in delegated operation and the parent operator for reserved recovery.
- Supporting / enforcement mechanisms: Group snapshot, durable checkpoint, state-change stream, dispatch ledger and protected recovery transition.
- Closure path: The selected action changes current assignments, obligations or readiness. New receipts are reconciled before downstream work advances.
- Why this is / is not agent-owned: The coordinator exercises discretionary intervention within limits. Persistent blocked cases can reach the parent and an authorized recovery changes the board state.
- Boundary reachability: The bundled orchestrator uses group snapshots and native commands. Recovery is shipped as a revision/epoch-bound coordinator transaction.
- Whole-system current view: Full group card states, delivery and membership versions, dependencies and dispatch evidence.
- Current-control decision scope: Hold and release work, reconcile effects, order fixes or sync, choose delivery batches, and accept or reset a blocked member through parent authority.
- Evidence: [rules/snippets/orchestrate-start.md](https://github.com/dualface/kander/blob/9818ed6414919aa97ceafc43098dc22e4460da90/rules/snippets/orchestrate-start.md#L43-L60), [rules/snippets/orchestrate-review.md](https://github.com/dualface/kander/blob/9818ed6414919aa97ceafc43098dc22e4460da90/rules/snippets/orchestrate-review.md#L5-L17), [rules/snippets/orchestrate-sessions.md](https://github.com/dualface/kander/blob/9818ed6414919aa97ceafc43098dc22e4460da90/rules/snippets/orchestrate-sessions.md#L24-L52), [rules/snippets/failure-recovery.md](https://github.com/dualface/kander/blob/9818ed6414919aa97ceafc43098dc22e4460da90/rules/snippets/failure-recovery.md#L30-L38), [internal/board/coordinator_recover.go](https://github.com/dualface/kander/blob/9818ed6414919aa97ceafc43098dc22e4460da90/internal/board/coordinator_recover.go#L103-L155).
- Basis: structural
- Confidence: high
- Caveats: An operator recovery is a distinct supported mode. Routine command refusal is deterministic enforcement.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Orchestration agent | Group snapshot changes or a review finding requires intervention | Select delivery batch or issue bounded dispatch, then reconcile the receipt | Shipped orchestration and review rules |
| Parent (`P`) | Operator with reserved authority | Persistent group blocker from coordinator reconcile | Authorize explicit recovery against the checkpoint, record it and resume under the returned state | Recovery rules and RecoverCoordinator transaction |

## S3* — Complementary audit

- State: A
- Function: Independently examine the evidence behind claimed deliveries.
- Disturbance / variety regulated: A worker can report success despite a semantic defect or incomplete evidence.
- Decisive decision or feedback right: Produce substantive findings directly from the pinned worktree and decide what to report.
- Decision owner: Separately launched configured reviewer agent.
- Supporting / enforcement mechanisms: Review role contract, isolated runtime, pinned Git scope, output validation and durable findings.
- Closure path: The coordinator attributes findings, binds them to a fix dispatch, and the author records test and commit evidence. The completion gate waits on closure.
- Why this is / is not agent-owned: The reviewer model supplies finding judgment. Git and board checks preserve the boundary and evidence chain.
- Boundary reachability: The ordinary review-enabled workflow invokes the native review command and configured reviewer template.
- Claim being audited: Delivered work satisfies the task and verified change requirements at the bound target.
- Ordinary reporting path: Task-card and delivery results supplied by executing agents.
- Complementary access path: Separate review process reading the pinned Git range and target worktree with the review contract.
- Independence boundary: A separate reviewer session and output channel, with supported provider-specific read-only restrictions and post-run worktree verification.
- Who acts on findings: The orchestration agent assigns them and sends bound fix requests. The task owner disposes, and the reviewer can recheck the changed target.
- Evidence: [rules/KANDER-REVIEW-RULES.md](https://github.com/dualface/kander/blob/9818ed6414919aa97ceafc43098dc22e4460da90/rules/KANDER-REVIEW-RULES.md#L8-L33), [internal/review/execute.go](https://github.com/dualface/kander/blob/9818ed6414919aa97ceafc43098dc22e4460da90/internal/review/execute.go#L259-L326), [rules/snippets/orchestrate-review.md](https://github.com/dualface/kander/blob/9818ed6414919aa97ceafc43098dc22e4460da90/rules/snippets/orchestrate-review.md#L5-L17), [internal/board/review_gate.go](https://github.com/dualface/kander/blob/9818ed6414919aa97ceafc43098dc22e4460da90/internal/board/review_gate.go#L243-L287).
- Basis: structural
- Confidence: high
- Caveats: Isolation mechanisms differ by provider. The assessment credits the supplied supported separately reviewed mode.

## S4 — Outside-and-then intelligence

- State: —
- Function: Prospectively adapt group-delivery capability.
- Disturbance / variety regulated: Changes in future delivery needs or environments.
- Decisive decision or feedback right: No shipped environment-to-capability adaptation decision was identified.
- Decision owner: Current operations remain with the workers and coordinator. Parent can change the task plan or configuration.
- Supporting / enforcement mechanisms: Issue refinement, recovery, installed rules, role configuration and product update.
- Closure path: Workset and configuration decisions change available inputs or recover current delivery.
- Why this is / is not agent-owned: Issue refinement creates client work. It provides no shipped loop that anticipates external change and validates a capability change for the harness.
- Evidence: [rules/KANDER-TASK-INTAKE-RULES.md](https://github.com/dualface/kander/blob/9818ed6414919aa97ceafc43098dc22e4460da90/rules/KANDER-TASK-INTAKE-RULES.md#L5-L38), [rules/snippets/orchestrate-start.md](https://github.com/dualface/kander/blob/9818ed6414919aa97ceafc43098dc22e4460da90/rules/snippets/orchestrate-start.md#L77-L110), [rules/KANDER-LOADING-RULES.md](https://github.com/dualface/kander/blob/9818ed6414919aa97ceafc43098dc22e4460da90/rules/KANDER-LOADING-RULES.md#L29-L48).
- Basis: structural
- Confidence: high
- Caveats: Project maintainers may improve Kander outside the assessed deployed delivery group.

### Absence scope

- Surfaces inspected: Intake, delivery/review, recovery and optional module configuration.
- Plausible first-party paths checked: Issue refinement, successor-group planning, workflow/reviewer overrides and updates.
- Why no material first-party path remains: The credible paths serve requested work or current recovery. A prospective intelligence and capability adoption loop is not supplied.

## S5 — Policy and identity

- State: P
- Function: Set and resolve the group cell's governing purpose and ultimate operating limits.
- Disturbance / variety regulated: Contention between frozen scope, desired directions, completion criteria and review/integration constraints.
- Decisive decision or feedback right: Authorize contract, topology and reserved-policy changes that govern subsequent work.
- Decision owner: The project operator acting as legitimate parent under the installed workflow.
- Supporting / enforcement mechanisms: Frozen card sections, decision-scoped updates, plan versioning and role restrictions.
- Closure path: The parent changes the operating contract by a recorded decision. The protocol closes the existing review batch when applicable and returns the new limits into subsequent instructions and checks.
- Why this is / is not agent-owned: The orchestration agent must preserve the current contract or escalate. It supplies no autonomous ultimate policy authority.
- Boundary reachability: The installed Kander rules and native contract update path are active in the group mode.
- Identity / ultimate-policy issue: Whether work outside the frozen group purpose is authorized, and which acceptance and publication limits govern the resulting delivery.
- Ultimate authority in each claimed mode: The parent operator holds the reserved authority. The coordinator and worker remain within the returned contract.
- Return-to-operation path: The signed-off contract change is recorded against before/after sections and governs the new batch, worker instructions and evidence requirements.
- Evidence: [rules/snippets/orchestrate-sessions.md](https://github.com/dualface/kander/blob/9818ed6414919aa97ceafc43098dc22e4460da90/rules/snippets/orchestrate-sessions.md#L35-L52), [rules/KANDER-LOADING-RULES.md](https://github.com/dualface/kander/blob/9818ed6414919aa97ceafc43098dc22e4460da90/rules/KANDER-LOADING-RULES.md#L73-L83), [rules/snippets/orchestrate-start.md](https://github.com/dualface/kander/blob/9818ed6414919aa97ceafc43098dc22e4460da90/rules/snippets/orchestrate-start.md#L77-L91), [internal/board/update.go](https://github.com/dualface/kander/blob/9818ed6414919aa97ceafc43098dc22e4460da90/internal/board/update.go#L156-L212).
- Basis: structural
- Confidence: high
- Caveats: The CLI records a decision reference. The legitimate parent authority is supplied by the role contract and operator, not inferred from a string.

## Recursion

Each member card is a bounded operational cell. The coordinator and reviewer operate at group recursion. The project operator may return binding decisions from the parent boundary.

## Variety and escalation

Subscription snapshots and versioned receipts feed the coordinator's decisions. Unsafe recovery and contract changes follow the reserved parent path.

## Evidence gaps

The assessment traces supported source wiring and delivered operating rules. It does not measure provider compliance, correctness or production reliability.
