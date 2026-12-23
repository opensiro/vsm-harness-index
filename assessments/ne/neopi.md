---
harness_id: neopi
project_name: NeoPi
repository: https://github.com/kukuvs/NeoPi
review_ref: 30dcc1405a3054b57790719a9cca4f7881ef03a0
reviewed_at: 2026-12-24
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: A
autonomy_s3: A(P)
autonomy_s3_star: A
autonomy_s4: P
autonomy_s5: P
---

# NeoPi

## Review boundary

- System in focus: One installed NeoPi profile and its coordinator, task graph, Swarm and role agents.
- Purpose and identity: Owner-directed multi-specialist work with scoped permissions, verified delivery, and local control of durable role capabilities.
- Relevant environment: Owner, supplied task material, assigned workspace and authorized connectors, models/providers, source guides and changing work needs.
- Standard-distribution boundary: NeoPi launcher/bridge, policy and permission machinery, native graph, shipped modified pi-subagents and standard role packs/Studio. Pi and model services are dependencies; optional Context Mode is not credited independently.
- Credited operating / distribution surfaces: Installed interactive balanced/swarm and specialist modes, standard native Task Graph, V3 high-risk or independent-review contract, local owner dashboard, Studio and Pi Admin, policy commands.
- Adjacent first-party surfaces excluded from ownership: Developer maintenance, CI, source tests, mock or smoke runs; evidence of code reachability only. External Pi generic behavior, optional Context Mode and underlying APIs are not borrowed.
- First-party operating / deployment modes considered: Personal (delegation disabled), balanced (coordinator chooses delegation), swarm/research/engineering/custom, consented specialist execution, interactive owner supervision; V3 with approved source access; local profile adaptation.
- Recursion level: One installed multi-role operational system coordinating objective packets, not the OSS contributor organization or each model call.
- Reviewed revision: 30dcc1405a3054b57790719a9cca4f7881ef03a0
- Observation date: 2026-12-24
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

NeoPi builds an installed Pi profile and ships its own role contracts, bridge, permission checks, coordinator instructions and modified Swarm native task graph. The coordinator creates objectives, assigns roles and packets, sets scheduling width, observes receipts and reviews outcomes; the graph journals revision-bound attempts, settlements, evidence and acceptance, holds invalid work and gates successful finish. Role tools are restricted by installed capability, owner consent and assigned paths. Model responses, rather than a fixed business workflow, supply task decisions and deliverables. Studio and Pi Admin persist role capabilities and approved textual skills; policy composition applies the owner's durable policies and chosen operating mode. V3 is a distinct shipped verification mode. Developer CI and upstream Pi are not assessed as metasystem owners.

## Operational model

Coordinator and consented specialist models operate on owned packets. In team modes workers independently produce bounded results, while the coordinator has explicit graph-level authority over work commitments and decision-making in the current objective. Owner /tasks control is an alternative supervisory right, not mere authorization of a single tool call. V3 adds a complementary read-only reviewer against original evidence before current success is accepted. The owner selects new role knowledge/skills for later work and durable policy for the installation; no autonomous adoption or ultimate policy authority is inferred from agents proposing options.

## S1 — Operations

- State: A
- Function: Produce task-specific deliverables through coordinator and specialist model operations.
- Disturbance / variety regulated: Heterogeneous owner requests, source material, role skills, permitted actions and task discrepancies.
- Decisive decision or feedback right: Models choose analysis, response and permitted tool actions, and produce or revise a result within assigned packet criteria.
- Decision owner: Coordinator and separately dispatched specialist agents.
- Supporting / enforcement mechanisms: Pi profile, Swarm native scheduling and receipts, model consent and role capability gates.
- Closure path: Owner request → model-led packet/role execution → model result and evidence → evaluation/revision or final response.
- Boundary reachability: DOC architecture and teams describe shipped coordinator and roles; bridge activates native tools and role instructions; team_execute creates graph packets and dispatches consented specialists.
- Why this is / is not agent-owned: Removing the models leaves packet execution machinery but not the substantive task decisions or results.
- Evidence: [DOC/en/architecture.md](https://github.com/kukuvs/NeoPi/blob/30dcc1405a3054b57790719a9cca4f7881ef03a0/DOC/en/architecture.md); [DOC/en/teams.md](https://github.com/kukuvs/NeoPi/blob/30dcc1405a3054b57790719a9cca4f7881ef03a0/DOC/en/teams.md); [engine/bridge.ts](https://github.com/kukuvs/NeoPi/blob/30dcc1405a3054b57790719a9cca4f7881ef03a0/engine/bridge.ts); [engine/team-tools.mjs](https://github.com/kukuvs/NeoPi/blob/30dcc1405a3054b57790719a9cca4f7881ef03a0/engine/team-tools.mjs); [engine/swarm/src/task-graph/extension.ts](https://github.com/kukuvs/NeoPi/blob/30dcc1405a3054b57790719a9cca4f7881ef03a0/engine/swarm/src/task-graph/extension.ts); [tests/team-tools.test.mjs](https://github.com/kukuvs/NeoPi/blob/30dcc1405a3054b57790719a9cca4f7881ef03a0/tests/team-tools.test.mjs)
- Basis: structural
- Confidence: high
- Caveats: Only authorized operating modes credited. Source and tests inspected; no live provider call claimed.

## S2 — Coordination

- State: A
- Function: Attenuate conflicts between concurrently operating specialist packets.
- Disturbance / variety regulated: Independent tasks may declare overlapping write ownership or duplicate work units, compete for capacity and interfere with each other's results.
- Decisive decision or feedback right: Coordinator interprets planning reports and chooses which work to serialize, reassign or change; it can add a dependency and withdraw/re-enqueue a packet with explicit ownership.
- Decision owner: Coordinator model acting on S2-specific planning diagnostics.
- Supporting / enforcement mechanisms: planning.ts detects OWNERSHIP_OVERLAP and duplicate units; scheduler.ts prevents overlapping declared writes in a wave; schema and graph journal enforce revision-bound update/attempt/queue decisions.
- Closure path: Ownership annotations → overlap warning with explicit resolve/serialize recommendation → coordinator adjusts dependency/assignment and dispatch plan → scheduler obeys graph and prevents incompatible wave launches → subsequent receipts/status returned.
- Boundary reachability: Model-only task_graph exposes assess, update with addDependencies, attempt/withdraw and enqueue; planning assessment is actually returned for attempts and enqueue in native extension, and the same scheduler consumes eligible queue items.
- Why this is / is not agent-owned: The scheduler enforces announced conflict constraints even if model is removed, but cannot select revised ownership or choose which packet must precede another. That discretion belongs to the coordinator.
- Evidence: [engine/swarm/src/task-graph/planning.ts](https://github.com/kukuvs/NeoPi/blob/30dcc1405a3054b57790719a9cca4f7881ef03a0/engine/swarm/src/task-graph/planning.ts); [engine/swarm/src/task-graph/scheduler.ts](https://github.com/kukuvs/NeoPi/blob/30dcc1405a3054b57790719a9cca4f7881ef03a0/engine/swarm/src/task-graph/scheduler.ts); [engine/swarm/src/task-graph/schema.ts](https://github.com/kukuvs/NeoPi/blob/30dcc1405a3054b57790719a9cca4f7881ef03a0/engine/swarm/src/task-graph/schema.ts); [engine/swarm/src/task-graph/extension.ts](https://github.com/kukuvs/NeoPi/blob/30dcc1405a3054b57790719a9cca4f7881ef03a0/engine/swarm/src/task-graph/extension.ts); [engine/team-tools.mjs](https://github.com/kukuvs/NeoPi/blob/30dcc1405a3054b57790719a9cca4f7881ef03a0/engine/team-tools.mjs)
- Basis: structural
- Confidence: high
- Caveats: Declared ownership is a hint, not a universal lease; credit restricted to supported annotated work. No live concurrent model run claimed.

- Distinct S1 units: Independently assigned specialist model packets with separate roles/attempts and output obligations within one objective.
- Inter-S1 disturbance: Overlapping declared path ownership with at least one writer, and duplicate ownership of a work unit across independent packets.
- Attenuating coordination relation: Planning warnings specifically report overlaps and recommend resolve/serialize; agent-owned dependency/assignment changes plus runtime exclusion of mutually conflicting launches.
- Feedback into subsequent S1 behaviour: Revised dependencies and attempts change readiness and actual later launches; status/receipts enable renewed coordination.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: First-party logic identifies the actual write-interference relation and reports a targeted attenuation action; model can return that action to the same scheduling graph.

## S3 — Current control

- State: A(P)
- Function: Regulate current aggregate operational commitments, resources and intervention across the installed team objective.
- Disturbance / variety regulated: Failed, blocked, unfinished or stale work, resource ceilings and changes to whole-objective obligations.
- Decisive decision or feedback right: Coordinator decides assignments, required work, evidence-based budget changes, dispatch width, review/acceptance and partial/blocked/verified completion. In a separate owner-control event the local operator can select, pause, resume, cancel, reparent or overlay objective work using the dashboard.
- Decision owner: Base: coordinator model. Parent mode: local interactive profile owner.
- Supporting / enforcement mechanisms: Revision-fenced native journal, status/list/get and dashboard, queue and budget enforcement, native settlement and completion gates; owner command confirmation.
- Closure path: Whole-objective state → discretionary update, budget or dispatch/acceptance decision → journal transition → scheduler and completion gate use revised commitments → updated current view. Parent dashboard → reasoned owner command → durable owner event → gate and graph regulate subsequent work.
- Boundary reachability: Bridge exposes model-only task_graph and team tools; native extension supplies status/whole objective gate and task mutations. /tasks is shipped explicit interactive control, checks idle and current revision and confirms before committing.
- Why this is / is not agent-owned: Model controls commitments and resource decisions rather than runtime choosing them. Parent controls are direct owner decisions on whole objective and its accountable task graph, not commands interpreted at model discretion.
- Evidence: [engine/bridge.ts](https://github.com/kukuvs/NeoPi/blob/30dcc1405a3054b57790719a9cca4f7881ef03a0/engine/bridge.ts); [engine/team-tools.mjs](https://github.com/kukuvs/NeoPi/blob/30dcc1405a3054b57790719a9cca4f7881ef03a0/engine/team-tools.mjs); [engine/swarm/src/task-graph/schema.ts](https://github.com/kukuvs/NeoPi/blob/30dcc1405a3054b57790719a9cca4f7881ef03a0/engine/swarm/src/task-graph/schema.ts); [engine/swarm/src/task-graph/extension.ts](https://github.com/kukuvs/NeoPi/blob/30dcc1405a3054b57790719a9cca4f7881ef03a0/engine/swarm/src/task-graph/extension.ts); [engine/swarm/src/task-graph/owner-command.ts](https://github.com/kukuvs/NeoPi/blob/30dcc1405a3054b57790719a9cca4f7881ef03a0/engine/swarm/src/task-graph/owner-command.ts); [engine/swarm/src/task-graph/dashboard.ts](https://github.com/kukuvs/NeoPi/blob/30dcc1405a3054b57790719a9cca4f7881ef03a0/engine/swarm/src/task-graph/dashboard.ts); [engine/swarm/src/task-graph/scheduler.ts](https://github.com/kukuvs/NeoPi/blob/30dcc1405a3054b57790719a9cca4f7881ef03a0/engine/swarm/src/task-graph/scheduler.ts)
- Basis: structural
- Confidence: high
- Caveats: Owner commands are idle-context/revision checked and do not directly stop existing processes; claim is subsequent graph control, not universal kill authority.

- Whole-system current view: Objective-wide mandatory status, active processes, current revision, gate summary, queue capacity, settlement/evidence and task dashboard.
- Current-control decision scope: Required commitments/attempts, resource allocation via budget_adjust with rationale and evidence, width and scheduling, escalation/finish; parent can directly revise accountability via reparent/overlay and pause/resume/cancel objective.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Coordinator model | Current objective view indicates a resource, commitment or completion discrepancy | Agent adjusts graph/attempt/budget/width or finish; journal, scheduler and gate enforce and return new view | task-graph/schema.ts, extension.ts, team-tools.mjs |
| Parent (`P`) | Local owner | Owner sees whole objective dashboard and chooses reasoned intervention/commitment change | Confirmed owner event updates native graph; subsequent gate and work readiness respect pause/resume/reparent/cancel/overlay | task-graph/owner-command.ts, extension.ts, dashboard.ts |

## S3* — Complementary audit

- State: A
- Function: Independently verify the ordinary operational claim that required current outputs meet the original-source criteria before success.
- Disturbance / variety regulated: Accepted worker results can agree with their own summaries while being incomplete, stale or inconsistent with the original input.
- Decisive decision or feedback right: A distinct read-only reviewer in V3 makes its own judgment of latest output against original sources and declared criteria; coordinator must respond to its evidence before SUCCESS.
- Decision owner: Separate reviewer model owns audit judgment; coordinator acts on findings; runtime attests independence, settlement and recency.
- Supporting / enforcement mechanisms: verification contract V3; role capability and source access constraints; reviewer checks exact receipts, distinct role, settled authors, timing, revisions and later writes; bridge blocks unattested SUCCESS.
- Closure path: Ordinary author settlement/acceptance → separately dispatched reviewer using original sources after all authors settle → reviewer evidence and acceptance or discrepancies → coordinator addresses gaps or cannot attain verified success; rewrite invalidates review.
- Boundary reachability: V3 is automatically selected for independent-review/high-risk requests or explicit level; coordinator is instructed to launch distinct read-only review and allowed native task graph; read-only reader and consented source access are shipped. No custom auditor implementation is needed when source access is authorized.
- Why this is / is not agent-owned: This is a supplementary check of an already settled current-operation claim, not merely the normal author/critic revision loop. V3 supplies independent-source instructions, temporal separation and role-disjoint receipt enforcement. Review semantic judgment remains model-owned.
- Evidence: [engine/runtime/verification.mjs](https://github.com/kukuvs/NeoPi/blob/30dcc1405a3054b57790719a9cca4f7881ef03a0/engine/runtime/verification.mjs); [engine/runtime/reviewer.mjs](https://github.com/kukuvs/NeoPi/blob/30dcc1405a3054b57790719a9cca4f7881ef03a0/engine/runtime/reviewer.mjs); [engine/bridge.ts](https://github.com/kukuvs/NeoPi/blob/30dcc1405a3054b57790719a9cca4f7881ef03a0/engine/bridge.ts); [engine/team-tools.mjs](https://github.com/kukuvs/NeoPi/blob/30dcc1405a3054b57790719a9cca4f7881ef03a0/engine/team-tools.mjs); [engine/packs/essentials.json](https://github.com/kukuvs/NeoPi/blob/30dcc1405a3054b57790719a9cca4f7881ef03a0/engine/packs/essentials.json); [POLICIES.en.md](https://github.com/kukuvs/NeoPi/blob/30dcc1405a3054b57790719a9cca4f7881ef03a0/POLICIES.en.md); [tests/verification.test.mjs](https://github.com/kukuvs/NeoPi/blob/30dcc1405a3054b57790719a9cca4f7881ef03a0/tests/verification.test.mjs)
- Basis: structural
- Confidence: high
- Caveats: Only supported V3 with actual approved original-source access; no claim all V1/V2 QA is S3*. Runtime attests role/receipt/timing, not truth of a review or separate provider/model identity.

- Claim being audited: Required output is complete and consistent with original source and acceptance criteria after author settlement.
- Ordinary reporting path: Native worker result and settlement receipt, coordinator review/acceptance in task graph.
- Complementary access path: V3 dispatch requests separate read-only reviewer, original sources and latest output; authorized role receives/accesses original source independently of author narrative.
- Independence boundary: Distinct role from contributors, reviewer starts after final settlements, exact current artifact/revision and receipt checks; no privileges added.
- Who acts on findings: Coordinator must resolve discrepancies or return partial/blocked; bridge denies SUCCESS if independent review not attested.

## S4 — Outside-and-then intelligence

- State: P
- Function: Adapt durable specialist methods for future tasks using source-qualified role knowledge and prospective examples.
- Disturbance / variety regulated: New external guides, changed work requirements or source-derived methods supplied by owner, and uncertainty about whether a proposed skill will suit later work.
- Decisive decision or feedback right: Owner selects source material and judges proposed role technique and supplied fresh examples, confirms adoption/rejects or rolls back. Agent can formulate candidate skill but cannot authorize durable adoption.
- Decision owner: Local interactive profile owner; coordinator can propose alternatives.
- Supporting / enforcement mechanisms: Studio source-linked notes, propose_skill/check_skill/approve_skill revisions, checked examples, local approval, admin plan verification and rollback, role instruction loader.
- Closure path: Source distinction captured as role knowledge → prospective method drafted from source → evaluate 2–6 fresh examples → owner evaluates source/text/examples and approves → approved skill inserted into enabled role instructions on restart and changes later role behavior; rollback available.
- Boundary reachability: Installed coordinator bridge registers Studio; local owner CLI/interactive confirmation and Pi Admin are documented. Studio body emits only approved skills and instructions, loader runs for user roles.
- Why this is / is not agent-owned: This is deliberately bounded parent-led adaptation of subsequent role methods, not ordinary memory injection or a generic issue list. Owner supplies external/future distinction and has decisive approval. There is no autonomous environmental scanning/adoption mode demonstrated.
- Evidence: [engine/runtime/studio.mjs](https://github.com/kukuvs/NeoPi/blob/30dcc1405a3054b57790719a9cca4f7881ef03a0/engine/runtime/studio.mjs); [engine/extensions/neopi-admin.ts](https://github.com/kukuvs/NeoPi/blob/30dcc1405a3054b57790719a9cca4f7881ef03a0/engine/extensions/neopi-admin.ts); [engine/bridge.ts](https://github.com/kukuvs/NeoPi/blob/30dcc1405a3054b57790719a9cca4f7881ef03a0/engine/bridge.ts); [ADMIN.en.md](https://github.com/kukuvs/NeoPi/blob/30dcc1405a3054b57790719a9cca4f7881ef03a0/ADMIN.en.md); [tests/studio-skills.test.mjs](https://github.com/kukuvs/NeoPi/blob/30dcc1405a3054b57790719a9cca4f7881ef03a0/tests/studio-skills.test.mjs); [tests/studio.test.mjs](https://github.com/kukuvs/NeoPi/blob/30dcc1405a3054b57790719a9cca4f7881ef03a0/tests/studio.test.mjs)
- Basis: structural
- Confidence: high
- Caveats: Narrow parent-led source/skill adaptation mode; example checker compares supplied values rather than running a model itself, no code/tool privilege or market sensing inferred.

- External distinction: Owner supplies source-qualified guide or changed work knowledge, stored with source identity; no autonomous sensing is claimed.
- Future / prospective distinction: A new reusable specialist technique is checked on fresh examples for use in subsequent runs, distinct from accepting current task output.
- Adaptation option generated: Source-linked textual skill with input / expected / actual examples, or role change in a validated admin plan.
- Path back into current capability / S3: Owner-confirmed revision, enabled role and approved skill enter the next-run role instructions available for coordinator assignment; plan has receipt and rollback.

## S5 — Policy and identity

- State: P
- Function: Determine enduring installation-wide delegation posture and owner-defined operating policy within mandatory core constraints.
- Disturbance / variety regulated: Tension between owner-directed personal action and delegated team work, persistent cross-task normative constraints, conflicts among policy scopes and privacy/consent boundaries.
- Decisive decision or feedback right: Owner selects durable mode (personal versus team-enabled modes) and authoritative permanent global policy; can confirm/reject or version-revise proposed rule. This is not per-call authorization.
- Decision owner: Local profile owner at parent recursion; no autonomous authority to adopt ultimate rules.
- Supporting / enforcement mechanisms: neopi_policy local confirmation, owner mode command, rule versioning and conflict resolution, compose and bridge enforcement; core capability/outbound policies remain non-bypassable.
- Closure path: Enduring policy proposal or purpose-level delegation mode choice → local owner decision → persist profile mode/rule → compose applies mode and global rules to subsequent prompts; canDelegate/bridge block disallowed delegation and permission changes require renewed consent.
- Boundary reachability: Installed pi mode and pi policy commands and interactive bridge apply these decisions to coordinator and roles. Policy is stored across requests; personal mode disallows delegation even when a model wants it.
- Why this is / is not agent-owned: Owner holds legitimate binding authority over local installation posture and durable cross-task policy, rather than model or generic permission prompt. Core immutable safety bounds are not claimed to be editable by local owner.
- Evidence: [POLICIES.en.md](https://github.com/kukuvs/NeoPi/blob/30dcc1405a3054b57790719a9cca4f7881ef03a0/POLICIES.en.md); [engine/extensions/neopi-policy.ts](https://github.com/kukuvs/NeoPi/blob/30dcc1405a3054b57790719a9cca4f7881ef03a0/engine/extensions/neopi-policy.ts); [engine/core/prompt.mjs](https://github.com/kukuvs/NeoPi/blob/30dcc1405a3054b57790719a9cca4f7881ef03a0/engine/core/prompt.mjs); [engine/bridge.ts](https://github.com/kukuvs/NeoPi/blob/30dcc1405a3054b57790719a9cca4f7881ef03a0/engine/bridge.ts); [tests/policy25.test.mjs](https://github.com/kukuvs/NeoPi/blob/30dcc1405a3054b57790719a9cca4f7881ef03a0/tests/policy25.test.mjs)
- Basis: structural
- Confidence: high
- Caveats: Local installation policy, not OSS project governance; ordinary preferences, individual task approvals and tool permission toggles alone are not credited.

- Identity / ultimate-policy issue: Whether this installation operates as a personal non-delegating assistant or a delegated team, and which binding persistent global operating policies govern its future work within core limits.
- Ultimate authority in each claimed mode: Local owner selects posture and confirms or rejects standing rules; coordinator merely proposes when requested.
- Return-to-operation path: Saved mode/rules load on subsequent requests; compose applies priority/version and scope, and bridge denies delegation when owner mode disallows it. Consent checks remain binding.

## Recursion

Objective graph contains separately accountable model-owned specialist tasks, but nested task packets/roles do not by themselves establish recursive viable systems. The parent in S3, S4 and S5 is the installed profile's local owner, not upstream repository contributors.

## Variety and escalation

Role and source consent, path/capability bounds, conflict detection, task graph dependency and scheduling control, budget adjustments, exact receipt checks, V3 audit and explicit owner rollback/policy constrain operational variety. Routine recoverable failures can be addressed inside coordinator authority; missing authority or material risk returns to owner. Parent mode changes and adaptation decisions govern subsequent runs; standard default modes do not bypass owner consent.

## Evidence gaps

Pinned source, documentation and shipped tests were inspected; no live model/provider run, role-specific live source audit, or independent semantic reassessment was performed. S2 is bounded to declared ownership/graph coordination, S3 to objective-level current regulation, S3* to authorized-source V3 mode, S4 to explicit parent-led prospective textual skill adaptation, and S5 to enduring local installation posture. No automatic external intelligence, universal independent source verification, or autonomous ultimate policy is claimed.
