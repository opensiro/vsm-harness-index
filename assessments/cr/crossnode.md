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
status: included
autonomy_s1: A
autonomy_s2: A
autonomy_s3: A(P)
autonomy_s3_star: A
autonomy_s4: —
autonomy_s5: —
---
# CrossNode

## Review boundary

- System in focus: CrossNode's shipped formal Swarm project-execution mode.
- Purpose and identity: execute and integrate project work across agent runtimes.
- Relevant environment: project worktree, host, user, model providers, tools, quotas and failures.
- Standard-distribution boundary: first-party coordinator, swarm store/router, host evidence, landing and agent-tool surfaces; no assumed external orchestration.
- Credited operating / distribution surfaces: Swarm MCP dispatch and owner RPC with native runtime adapters.
- Adjacent first-party surfaces excluded from ownership: Teams/Squads and standalone conversation modes are separate work modes. Their feedback, allocation, goal, profile and memory paths were inspected for plausible alternative S4/S5 closure; no capability is borrowed across their recursion boundaries.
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
- Closure path: The authenticated member turn is dispatched with a role-specific protocol, independent session/grant and board envelope. A worker is explicitly instructed to use project tools, post result/blocker and wake its spawner; the settlement records the actual outcome.
- Boundary reachability: formal Swarm dispatch explicitly supplies worker protocol and scoped project tools.
- Why this is / is not agent-owned: model chooses the work actions, not a human approving each local operation.
- Evidence: [packages/coordinator/src/swarm-service.ts](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/packages/coordinator/src/swarm-service.ts); [packages/contracts/src/swarm-tools.ts](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/packages/contracts/src/swarm-tools.ts); [packages/coordinator/src/swarm-service.ts:3690-3725](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/packages/coordinator/src/swarm-service.ts#L3690-L3725); [packages/coordinator/src/swarm-service.ts:3901-3959](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/packages/coordinator/src/swarm-service.ts#L3901-L3959); [packages/coordinator/src/swarm-service.ts:4430-4485](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/packages/coordinator/src/swarm-service.ts#L4430-L4485)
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
- Closure path: Specific pair hop or text-only/oscillation thresholds pause the affected edge and append a circuit-breaker post, scheduling the coordinator. The injected coordinator protocol gives it explicit authority to redirect, partition by checkout, cancel or reassign work. The corrective decision changes subsequent dispatch, not just messaging.
- Boundary reachability: coordinator protocol instructs explicit Swarm tools; router emits intervention-directed feedback.
- Distinct S1 units: two or more separately dispatched workers.
- Inter-S1 disturbance: competing file ownership and pair ping-pong.
- Attenuating coordination relation: distinct workstreams/checkouts and pair-specific circuit-breaker escalation.
- Feedback into subsequent S1 behaviour: coordinator redirects member briefs or cancels/reassigns work.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: interference is detected and suppressed with a concrete convergence decision path.
- Why this is / is not agent-owned: thresholds are deterministic but coordinator chooses corrective response.
- Evidence: [packages/coordinator/src/swarm-service.ts](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/packages/coordinator/src/swarm-service.ts); [packages/swarm/src/router.ts](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/packages/swarm/src/router.ts); [docs/SWARM_COLLABORATION_DESIGN_20261201.md](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/docs/SWARM_COLLABORATION_DESIGN_20261201.md); [packages/coordinator/src/swarm-service.ts:3901-3933](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/packages/coordinator/src/swarm-service.ts#L3901-L3933); [packages/swarm/src/router.ts:347-400](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/packages/swarm/src/router.ts#L347-L400); [packages/swarm/src/router.ts:488-535](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/packages/swarm/src/router.ts#L488-L535); [packages/swarm/src/router.ts:674-706](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/packages/swarm/src/router.ts#L674-L706); [packages/coordinator/src/swarm-service.ts:4440-4450](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/packages/coordinator/src/swarm-service.ts#L4440-L4450)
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
- Closure path: Coordinator sees members, workstreams, slots and budget via swarm_status, and chooses cancel/kill, overview revisions or landing. Separate ownerInvoke calls pause dispatch, resume eligible members or refill the shared epoch budget; these alter subsequent scheduling. The base coordinator and parent current-control decision paths are distinct.
- Boundary reachability: coordinator-only tools and distinct ownerInvoke operations are implemented in service.
- Whole-system current view: swarm_status returns overview, budget, members, paused edges and slots.
- Current-control decision scope: current round scope and assignments, termination, landing and owner budget/dispatch intervention.
- Why this is / is not agent-owned: model can autonomously choose within current authorized capacity; owner intervention remains a distinct reachable control mode.
- Evidence: [packages/coordinator/src/swarm-service.ts](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/packages/coordinator/src/swarm-service.ts); [packages/swarm/src/landing.ts](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/packages/swarm/src/landing.ts); [docs/SWARM_COLLABORATION_DESIGN_20261201.md](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/docs/SWARM_COLLABORATION_DESIGN_20261201.md); [packages/coordinator/src/swarm-service.ts:2112-2165](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/packages/coordinator/src/swarm-service.ts#L2112-L2165); [packages/coordinator/src/swarm-service.ts:2766-2827](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/packages/coordinator/src/swarm-service.ts#L2766-L2827); [packages/coordinator/src/swarm-service.ts:2859-2877](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/packages/coordinator/src/swarm-service.ts#L2859-L2877); [packages/coordinator/src/swarm-service.ts:3193-3273](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/packages/coordinator/src/swarm-service.ts#L3193-L3273); [packages/coordinator/src/swarm-service.ts:3901-3933](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/packages/coordinator/src/swarm-service.ts#L3901-L3933)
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
- Closure path: A separately dispatched read-only member can target the actual producer or staging checkout rather than trust board claims. Host-attested passing, non-stale operations on that target checkout anchor the verified tree OID to the owner/staging record; inspect_evidence exposes separate receipt/output access. Landing freshness compares that anchored OID to the current tree. Coordinator can request re-verification or redirect work after findings.
- Boundary reachability: first-party target_checkout verifier and coordinator inspection are available in formal Swarm.
- Claim being audited: worker result and validity of its worktree verification.
- Ordinary reporting path: worker board result/handoff.
- Complementary access path: separately dispatched read-only verifier directly accesses target checkout; coordinator inspects host evidence.
- Independence boundary: separate member and grant, no write access; original member logs explicitly not independent verification.
- Who acts on findings: coordinator decides acceptance, follow-up or landing.
- Why this is / is not agent-owned: selection of independent inspection and corrective response is model-owned; receipt checks alone are not credited.
- Evidence: [packages/coordinator/src/swarm-service.ts](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/packages/coordinator/src/swarm-service.ts); [packages/swarm/src/evidence.ts](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/packages/swarm/src/evidence.ts); [packages/swarm/src/landing.ts](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/packages/swarm/src/landing.ts); [docs/SWARM_COLLABORATION_DESIGN_20261201.md](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/docs/SWARM_COLLABORATION_DESIGN_20261201.md) (section 3.3, 4.1); [packages/swarm/src/store.ts:1094-1148](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/packages/swarm/src/store.ts#L1094-L1148); [packages/coordinator/src/swarm-service.ts:2185-2267](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/packages/coordinator/src/swarm-service.ts#L2185-L2267); [packages/coordinator/src/swarm-service.ts:2357-2375](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/packages/coordinator/src/swarm-service.ts#L2357-L2375); [packages/swarm/src/landing.ts:275-315](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/packages/swarm/src/landing.ts#L275-L315); [packages/swarm/src/landing.ts:408-417](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/packages/swarm/src/landing.ts#L408-L417); [docs/SWARM_COLLABORATION_DESIGN_20261201.md:220-239](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/docs/SWARM_COLLABORATION_DESIGN_20261201.md#L220-L239)
- Basis: structural
- Confidence: high
- Caveats: Verification is optional and landing has an explicit allow_stale_verification escape; do not claim unconditional independent acceptance or that all target_checkout invocations are read-only. Source-supported read-only verifier mode is credited; tests not executed.

## S4 — Outside-and-then intelligence

- State: —
- Function: no first-party externally and prospectively oriented adaptation option loop at the assessed formal project-Swarm boundary.
- Disturbance / variety regulated: changing provider/model availability, project requirements, prior allocation experience and retained lessons.
- Decisive decision or feedback right: choose current execution model or allocation, retain decisions/experience; no distinct prospective capability-option selection established.
- Decision owner: coordinator model selects current work/model within authority; owner maintains squad preferences and memory. Neither is evidenced deciding future-oriented adaptation options from an external model at this recursion.
- Supporting / enforcement mechanisms: model switch and quota handling, project/profile/global memory, promoted Swarm decisions, separate Squads feedback projections and Team allocation context.
- Closure path: current model switch/dispatch alters the current member; memory promotion persists existing decisions and injects context; Squads allocationContext projects past contribution feedback/preferences into next Team's supervisor prompt and validates owner forbids. These are current allocation and durable advice, not a supplied externally and prospectively oriented capability-adaptation deliberation returning to S3.
- Why this is / is not agent-owned: a real history-to-assignment feedback loop exists in a separate supported mode, so absence is not inferred from missing memory or learning. Its decision is allocation of current responsibilities among available members. No implemented path generates adaptation options against possible external futures and changes Swarm capability; user-authored model/profile changes do not by themselves establish parent S4.
- Evidence: [packages/coordinator/src/swarm-service.ts:1091-1210](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/packages/coordinator/src/swarm-service.ts#L1091-L1210); [packages/coordinator/src/swarm-service.ts:4430-4495](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/packages/coordinator/src/swarm-service.ts#L4430-L4495); [packages/coordinator/src/memory-store.ts:1188-1260](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/packages/coordinator/src/memory-store.ts#L1188-L1260); [packages/coordinator/src/memory-store.ts:1388-1437](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/packages/coordinator/src/memory-store.ts#L1388-L1437); [packages/coordinator/src/squad-service.ts:488-589](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/packages/coordinator/src/squad-service.ts#L488-L589); [packages/coordinator/src/team-service.ts:831-862](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/packages/coordinator/src/team-service.ts#L831-L862); [packages/squads/src/feedback.ts:581-613](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/packages/squads/src/feedback.ts#L581-L613); [docs/SQUAD_COLLABORATION_DESIGN.md:392-432](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/docs/SQUAD_COLLABORATION_DESIGN.md#L392-L432); [tests/squad-feedback.test.ts:185-238](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/tests/squad-feedback.test.ts#L185-L238).
- Basis: structural
- Confidence: high
- Caveats: bounded absence at declared standard formal Swarm recursion; no claim that Teams/Squads or a future research extension cannot support S4. Source tests inspected, not executed.

### Absence scope

- Surfaces inspected: Swarm model switch, quota and member recovery, conversation goals, persistent memory promotion and prompt construction, agent profiles, separate Teams/Squads feedback and allocation pipeline, owner preference/convention routes.
- Plausible first-party paths checked: current provider/model selection and failure recovery; persistent architectural decisions; long-lived contribution experience, configuration matching and user feedback entering later Team allocation; human profile/roster changes.
- Why no material first-party path remains: model availability/fallback adjusts immediate execution; stored lessons/decisions provide context; Squads evaluates prior work and allocates current responsibilities, rather than producing prospective environmental alternatives for adaptation of the assessed Swarm. No supported parent adaptation-option deliberation and returned capability decision is supplied.

## S5 — Policy and identity

- State: —
- Function: no first-party identity-level or ultimate-policy issue resolution path at the assessed formal project-Swarm boundary.
- Disturbance / variety regulated: current task goal/scope, permission ceiling, owner intervention, member authority and durable project working conventions.
- Decisive decision or feedback right: owner can bound task permission, appoint supervisor in Teams and choose current resource intervention; no supplied ultimate-purpose or identity-policy judgment at the assessed recursion.
- Decision owner: user for task authorization and owner controls; coordinator for current goals/workstreams within those constraints.
- Supporting / enforcement mechanisms: per-turn grants and role checks, permission ceiling and authorized slots, owner RPC, owner-appointed Team supervisor, Squad preferences/conventions, stored Swarm decisions.
- Closure path: owner changes current Swarm operation via pause/resume/budget or user input; Team supervisor appointment and responsibility forbids constrain assignments in that other mode; memory records selected existing decisions. These are operational current control and standing working constraints, not evidence of an identity-level issue routed to ultimate authority and returned as governing policy for the Swarm.
- Why this is / is not agent-owned: neither autonomous coordinator nor separately supported human operator path establishes a specific ultimate-policy arbitration loop at this recursion. Human approval and durable preference editing alone are insufficient.
- Evidence: [packages/coordinator/src/swarm-service.ts:1890-1935](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/packages/coordinator/src/swarm-service.ts#L1890-L1935); [packages/coordinator/src/swarm-service.ts:3189-3273](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/packages/coordinator/src/swarm-service.ts#L3189-L3273); [packages/coordinator/src/swarm-service.ts:3901-3933](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/packages/coordinator/src/swarm-service.ts#L3901-L3933); [packages/swarm/src/store.ts:1094-1148](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/packages/swarm/src/store.ts#L1094-L1148); [packages/coordinator/src/squad-service.ts:565-589](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/packages/coordinator/src/squad-service.ts#L565-L589); [packages/coordinator/src/team-service.ts:848-860](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/packages/coordinator/src/team-service.ts#L848-L860); [packages/squads/src/feedback.ts:581-613](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/packages/squads/src/feedback.ts#L581-L613); [packages/coordinator/src/memory-store.ts:1188-1260](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/packages/coordinator/src/memory-store.ts#L1188-L1260); [packages/coordinator/src/agent-profiles.ts:117-149](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/packages/coordinator/src/agent-profiles.ts#L117-L149); [packages/coordinator/src/conversation-goals.ts:41-92](https://github.com/ATtacK030130/CrossNode/blob/36c86bfef41d0877a41158adb164e49c5d6859a1/packages/coordinator/src/conversation-goals.ts#L41-L92).
- Basis: structural
- Confidence: high
- Caveats: parent S3 remains established; maintainer governance and separately constituted long-lived organizations are outside the formal Swarm boundary.

### Absence scope

- Surfaces inspected: Swarm owner and member tools, grant and permission controls, goal/workstream updates, memory promotion, conversation goals, profile configuration, separate Squad owner feedback/conventions and Team supervisor appointment.
- Plausible first-party paths checked: task authorization and attention escalation, task goal editing, supervisor selection, responsibility forbid and working-convention storage, human-promoted Swarm decisions.
- Why no material first-party path remains: these decide current task authority, assignments or persist working context. No source path establishes ultimate identity/policy dispute or prospective/current tension reaching a legitimate ultimate-policy authority and returning a governing decision at the assessed Swarm recursion.

## Recursion

Member depth is bounded; nested spawning alone does not establish a viable recursive organization.

## Variety and escalation

Circuit breakers, scope denial, quota cooldown and owner attention route concrete disruptions to the coordinator or parent; the assessment does not infer extra functions from alerts alone.

## Evidence gaps

Same-ref evidence deepening under Index issue #3956 (batch #3942): S4 and S5 changed from ? to bounded — after reviewing the concrete alternative Squad/Team allocation and memory/owner paths. Other states revalidated through reachable source traces. High confidence refers to the declared formal Swarm structural classification, not empirical security, performance or independent secondary agreement. No live model or upstream tests executed. Separate modes are not independently rated as full organizational systems.
