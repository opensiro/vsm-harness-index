---
harness_id: crossnode
project_name: CrossNode
repository: https://github.com/ATtacK030130/CrossNode
review_ref: 36c86bfef41d0877a41158adb164e49c5d6859a1
reviewed_at: 2026-12-10
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: A
autonomy_s3: A(P)
autonomy_s3_star: A
autonomy_s4: ?
autonomy_s5: ?
---
# CrossNode

## Review boundary

- System in focus: CrossNode's shipped formal Swarm project-execution mode.
- Purpose and identity: execute and integrate project work across agent runtimes.
- Relevant environment: project worktree, host, user, model providers, tools, quotas and failures.
- Standard-distribution boundary: first-party coordinator, swarm store/router, host evidence, landing and agent-tool surfaces; no assumed external orchestration.
- Credited operating / distribution surfaces: Swarm MCP dispatch and owner RPC with native runtime adapters.
- Adjacent first-party surfaces excluded from ownership: independent Teams/Squads and standalone conversation modes not independently mapped here; no borrowing their capabilities.
- First-party operating / deployment modes considered: formal Swarm, local or remote provider-backed members, inherited/isolated/target checkouts, user owner controls.
- Recursion level: one formal project Swarm, coordinator and worker members.
- Reviewed revision: 36c86bfef41d0877a41158adb164e49c5d6859a1
- Observation date: 2026-12-10
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The coordinator service authenticates member-turn grants, dispatches provider-backed turns with role-specific protocol instructions and a board envelope, and settles outcomes. Store/router maintain members, workstreams, wake sequences and circuit breakers. Host receipts and checkout identity distinguish reported from observed work; landing manages staging and integration. Owner RPC is separate from member tools. [packages/coordinator/src/swarm-service.ts](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/packages/coordinator/src/swarm-service.ts); [packages/swarm/src/router.ts](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/packages/swarm/src/router.ts); [packages/swarm/src/evidence.ts](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/packages/swarm/src/evidence.ts); [packages/swarm/src/landing.ts](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/packages/swarm/src/landing.ts); [docs/SWARM_COLLABORATION_DESIGN_20261201.md](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/docs/SWARM_COLLABORATION_DESIGN_20261201.md).

## Operational model

A formal round assigns independent tracks to member agents through spawn briefs. Workers execute project tasks, post results or blockers, and wake their spawner. Coordinator can implement shared work, redirect tracks, review and integrate; owner can intervene. Runtime grants constrain operations to permitted workspace and depth.

## S1 — Operations

- State: A
- Function: delegated project work by agent members.
- Disturbance / variety regulated: heterogeneous implementation tasks, tool results and local failures.
- Decisive decision or feedback right: select tool actions and concrete implementation within assigned scope.
- Decision owner: executing model-backed member.
- Supporting / enforcement mechanisms: per-turn session/grant, host tools, worktree scope, provider runtime.
- Closure path: execute actions, post result or blocker, wake spawner, receive further assignment.
- Boundary reachability: formal Swarm dispatch explicitly supplies worker protocol and scoped project tools.
- Why this is / is not agent-owned: model chooses the work actions, not a human approving each local operation.
- Evidence: [packages/coordinator/src/swarm-service.ts](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/packages/coordinator/src/swarm-service.ts); [packages/contracts/src/swarm-tools.ts](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/packages/contracts/src/swarm-tools.ts).
- Basis: structural
- Confidence: high
- Caveats: no live provider call in this review.

## S2 — Coordination

- State: A
- Function: damp inter-member interference while allocating independent tracks.
- Disturbance / variety regulated: conflicting shared edits, repeated peer messages without evidence and paused pair loops.
- Decisive decision or feedback right: choose disjoint scopes/worktrees, redirect or converge after circuit breaker.
- Decision owner: model-backed coordinator.
- Supporting / enforcement mechanisms: router pair cap, text-only streak, paused edges, board wake queue and scoped checkouts.
- Closure path: router appends circuit-breaker post, wakes coordinator; coordinator can redirect through posts, cancel or change work allocation.
- Boundary reachability: coordinator protocol instructs explicit Swarm tools; router emits intervention-directed feedback.
- Distinct S1 units: two or more separately dispatched workers.
- Inter-S1 disturbance: competing file ownership and pair ping-pong.
- Attenuating coordination relation: distinct workstreams/checkouts and pair-specific circuit-breaker escalation.
- Feedback into subsequent S1 behaviour: coordinator redirects member briefs or cancels/reassigns work.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: interference is detected and suppressed with a concrete convergence decision path.
- Why this is / is not agent-owned: thresholds are deterministic but coordinator chooses corrective response.
- Evidence: [packages/coordinator/src/swarm-service.ts](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/packages/coordinator/src/swarm-service.ts); [packages/swarm/src/router.ts](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/packages/swarm/src/router.ts); [docs/SWARM_COLLABORATION_DESIGN_20261201.md](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/docs/SWARM_COLLABORATION_DESIGN_20261201.md).
- Basis: structural
- Confidence: high
- Caveats: intervention can escalate to owner when coordinator cannot converge.

## S3 — Inside-and-now control

- State: A(P)
- Function: whole-current Swarm work and resource control.
- Disturbance / variety regulated: quota failure, blocked workstream, remaining capacity, integration conflict and budget exhaustion.
- Decisive decision or feedback right: change allocation, stop members, choose integration or refill/resume under owner authority.
- Decision owner: coordinator model in base mode; project owner through separate RPC in parent mode.
- Supporting / enforcement mechanisms: status snapshot, overview, capacity, kill/cancel, landing, owner pause/resume/refill.
- Closure path: revised workstream and member state determine next dispatch; owner pause clears wake timers, resume schedules eligible members, refill changes budget.
- Boundary reachability: coordinator-only tools and distinct ownerInvoke operations are implemented in service.
- Whole-system current view: swarm_status returns overview, budget, members, paused edges and slots.
- Current-control decision scope: current round scope and assignments, termination, landing and owner budget/dispatch intervention.
- Why this is / is not agent-owned: model can autonomously choose within current authorized capacity; owner intervention remains a distinct reachable control mode.
- Evidence: [packages/coordinator/src/swarm-service.ts](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/packages/coordinator/src/swarm-service.ts); [packages/swarm/src/landing.ts](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/packages/swarm/src/landing.ts); [docs/SWARM_COLLABORATION_DESIGN_20261201.md](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/docs/SWARM_COLLABORATION_DESIGN_20261201.md).
- Basis: structural
- Confidence: high
- Caveats: user-selected provider authorization and permission ceiling constrain agent decisions.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | coordinator model | status, blocker or conflict | update overview, redirect/cancel or land | [packages/coordinator/src/swarm-service.ts](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/packages/coordinator/src/swarm-service.ts) |
| Parent (`P`) | project owner | budget exhaustion, pause or intervention | owner RPC changes budget/state and dispatch resumes or stops | [packages/coordinator/src/swarm-service.ts](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/packages/coordinator/src/swarm-service.ts) |

## S3* — Complementary audit

- State: A
- Function: direct inspection and independent verification of worker evidence beyond board claims.
- Disturbance / variety regulated: false, stale or incomplete reported results.
- Decisive decision or feedback right: coordinator chooses separate read-only verifier and decides whether evidence warrants acceptance or corrective work.
- Decision owner: coordinator model, with independent verifier model.
- Supporting / enforcement mechanisms: target_checkout, scoped verifier, host-attested receipts, inspect_evidence, tree OID checks and landing gates.
- Closure path: verifier reads actual checkout, posts result to spawner; nonstale passing verification can anchor target tree; coordinator updates workstream, redirects or integrates.
- Boundary reachability: first-party target_checkout verifier and coordinator inspection are available in formal Swarm.
- Claim being audited: worker result and validity of its worktree verification.
- Ordinary reporting path: worker board result/handoff.
- Complementary access path: separately dispatched read-only verifier directly accesses target checkout; coordinator inspects host evidence.
- Independence boundary: separate member and grant, no write access; original member logs explicitly not independent verification.
- Who acts on findings: coordinator decides acceptance, follow-up or landing.
- Why this is / is not agent-owned: selection of independent inspection and corrective response is model-owned; receipt checks alone are not credited.
- Evidence: [packages/coordinator/src/swarm-service.ts](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/packages/coordinator/src/swarm-service.ts); [packages/swarm/src/evidence.ts](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/packages/swarm/src/evidence.ts); [packages/swarm/src/landing.ts](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/packages/swarm/src/landing.ts); [docs/SWARM_COLLABORATION_DESIGN_20261201.md](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/docs/SWARM_COLLABORATION_DESIGN_20261201.md) (section 3.3, 4.1).
- Basis: structural
- Confidence: medium
- Caveats: not every round requires a verifier; no live reproduction.

## S4 — Outside-and-then intelligence

- State: ?
- Function: prospective adaptation not established.
- Disturbance / variety regulated: external provider availability and project change.
- Decisive decision or feedback right: unknown beyond immediate model switching and workstream adjustment.
- Decision owner: unresolved for prospective intelligence.
- Supporting / enforcement mechanisms: model switch, quota cooldown, external-path research instructions.
- Closure path: current-control adjustments visible, but prospective option-to-capability loop not established.
- Why this is / is not agent-owned: external research may occur, but not enough evidence of retained prospective adaptation in the broader memory or adjacent modes.
- Evidence: [packages/coordinator/src/swarm-service.ts](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/packages/coordinator/src/swarm-service.ts); [docs/SWARM_COLLABORATION_DESIGN_20261201.md](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/docs/SWARM_COLLABORATION_DESIGN_20261201.md).
- Basis: structural
- Confidence: low
- Caveats: broader first-party memory and Teams paths not exhaustively assessed.

## S5 — Policy and identity

- State: ?
- Function: identity and ultimate-policy governance unresolved.
- Disturbance / variety regulated: scope, permissions and owner-authorized provider slots.
- Decisive decision or feedback right: project goal and operational constraints can be changed, but ultimate-policy closure is not established.
- Decision owner: owner for operational authorizations; ultimate-policy mode unresolved.
- Supporting / enforcement mechanisms: owner RPC, permission ceiling, role grants and protocol.
- Closure path: permissions and task scope affect operation; no proven identity-level conflict-resolution loop.
- Why this is / is not agent-owned: ordinary operational authorization does not by itself establish S5.
- Evidence: [packages/coordinator/src/swarm-service.ts](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/packages/coordinator/src/swarm-service.ts); [docs/SWARM_COLLABORATION_DESIGN_20261201.md](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/docs/SWARM_COLLABORATION_DESIGN_20261201.md); [packages/contracts/src/swarm-tools.ts](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/packages/contracts/src/swarm-tools.ts).
- Basis: structural
- Confidence: low
- Caveats: wider project policy/configuration paths remain unresolved.

## Recursion

Member depth is bounded; nested spawning alone does not establish a viable recursive organization.

## Variety and escalation

Circuit breakers, scope denial, quota cooldown and owner attention route concrete disruptions to the coordinator or parent; the assessment does not infer extra functions from alerts alone.

## Evidence gaps

Static pinned source assessment of formal Swarm; no model execution, independent secondary assessment or security validation. Broader Teams/Squads, memory and long-horizon policy/adaptation paths were not exhaustively assessed; S4/S5 remain uncertain rather than absent.
