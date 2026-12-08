---
harness_id: evocrew
project_name: EvoCrew
repository: https://github.com/Zuckli/evocrew
review_ref: d324c061ff9faf750afa8968e8cc36d4afd3c54e
reviewed_at: 2026-12-08
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: C
autonomy_s3: A(P)
autonomy_s3_star: —
autonomy_s4: A
autonomy_s5: —
---

# EvoCrew

## Review boundary

- System in focus: A persistent EvoCrew team delivering successive projects under the shipped sandbox_v1 harness.
- Purpose and identity: Deliver user projects through model-backed specialists and retain reusable team capability.
- Relevant environment: User requirements, external PM messages, project artifacts, model/tool providers and successive projects.
- Standard-distribution boundary: API, harness control loop, worker execution, Pi role host, PostgreSQL domain stores, user console.
- Credited operating / distribution surfaces: Model-backed Pi worker and leader lanes, ready-set dispatch, approval/plan gate, review, reflection and Team Dream.
- Adjacent first-party surfaces excluded from ownership: Benchmark runners/judges, development CI, fixture planners and maintainers. No external model/PM organization credited.
- First-party operating / deployment modes considered: Configured model-backed sandbox_v1 projects with optional external PM integration; operator project confirmation; demo fixtures not counted as autonomous.
- Recursion level: Persistent team as system, specialist work-item cells as operations, project control as current-control layer.
- Reviewed revision: d324c061ff9faf750afa8968e8cc36d4afd3c54e
- Observation date: 2026-12-08
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Harness processes durable commands, project projections, mailbox wakes, leases, approvals, plan revision, review and dispatch. Workers claim fenced attempts, execute role-scoped Pi sessions inside workspaces and publish deliverables. Model-backed leader plans, handles failure and directs work under plan and user-message gates. After project delivery the team runs bounded reflection/consolidation lanes; team playbooks and personal skills are persisted and loaded in later sessions. README notes incomplete practical skill governance and fork consolidation; benchmark figures are not independently reproduced.

## Operational model

Specialist members own meaningful work-item outputs (e.g. distinct research sections or artifact production). The leader sees the project and revises commitments; the operator authorizes the project's plan scope. Runtime fencing, queues and policies implement decisions without owning agentic discretion.

## S1 — Operations

- State: A
- Function: Produce project deliverables through model-backed specialist attempts.
- Disturbance / variety regulated: Diverse tasks, external evidence, tool outcomes and execution failures.
- Decisive decision or feedback right: Choose task actions and artifact content within role rights.
- Decision owner: Pi worker model.
- Supporting / enforcement mechanisms: Fenced lease, context manifest, tool gateway, CoW sandbox, delivery receipts.
- Closure path: Tool feedback returns to session; settled evidence drives review/rework.
- Boundary reachability: Shipped worker role host, SDK, and harness dispatch instantiate model attempts.
- Why this is / is not agent-owned: Removing the model leaves deterministic dispatch without substantive task decisions.
- Evidence: [apps/worker/src/sdk.ts](https://github.com/Zuckli/evocrew/blob/d324c061ff9faf750afa8968e8cc36d4afd3c54e/apps/worker/src/sdk.ts), [apps/worker/src/role-host.ts](https://github.com/Zuckli/evocrew/blob/d324c061ff9faf750afa8968e8cc36d4afd3c54e/apps/worker/src/role-host.ts), [apps/worker/src/engine.ts](https://github.com/Zuckli/evocrew/blob/d324c061ff9faf750afa8968e8cc36d4afd3c54e/apps/worker/src/engine.ts), [apps/harness/src/dispatch/ready-set.ts](https://github.com/Zuckli/evocrew/blob/d324c061ff9faf750afa8968e8cc36d4afd3c54e/apps/harness/src/dispatch/ready-set.ts)
- Basis: structural
- Confidence: high
- Caveats: Fixture demo is not an autonomous witness.


## S2 — Coordination

- State: C
- Function: Regulate shared member occupancy and inconsistent dependency revisions between operational work cells.
- Disturbance / variety regulated: Competing assignments and upstream self-check reopening while downstream already runs.
- Decisive decision or feedback right: Resolve contention through binding ownership, exclusion and explicit dependency-reopen handling; discretionary S2 actor not separately established.
- Decision owner: Ready-set/fencing runtime enforces configured relations; leader/user may revise plans.
- Supporting / enforcement mechanisms: Member occupancy, active/open attempt checks, bounded dispatch, revision markers, leases.
- Closure path: Conflicting dispatch is deferred or forked; released bindings and accepted dependencies unblock later dispatch; minor broadcast self-check does not cascade-block live downstream.
- Boundary reachability: Shipped ready-set and steering code is called in recurring harness loop.
- Why this is / is not agent-owned: Conflict-specific paths exist, but deterministic ownership rules and leader scope steering do not establish a separate agent-owned S2 discretion.
- Evidence: [apps/harness/src/dispatch/ready-set.ts](https://github.com/Zuckli/evocrew/blob/d324c061ff9faf750afa8968e8cc36d4afd3c54e/apps/harness/src/dispatch/ready-set.ts), [apps/harness/src/dispatch/lease-reclaim.ts](https://github.com/Zuckli/evocrew/blob/d324c061ff9faf750afa8968e8cc36d4afd3c54e/apps/harness/src/dispatch/lease-reclaim.ts), [apps/harness/src/leader/steering.ts](https://github.com/Zuckli/evocrew/blob/d324c061ff9faf750afa8968e8cc36d4afd3c54e/apps/harness/src/leader/steering.ts), [apps/harness/src/main.ts](https://github.com/Zuckli/evocrew/blob/d324c061ff9faf750afa8968e8cc36d4afd3c54e/apps/harness/src/main.ts)
- Basis: structural
- Confidence: medium
- Caveats: Not every dependency edge or queue is S2; only evidenced contention and revision interference credited.
- Distinct S1 units: Distinct specialist work-item cells with local outcomes and retained member sessions.
- Inter-S1 disturbance: Two workitems compete for the same bound member; reopening a previously accepted upstream self-check could interrupt an in-flight dependent.
- Attenuating coordination relation: Existing binding owner is protected; busy owner waits or allowed fork is selected; self-check reopen does not cascade-block running dependent.
- Feedback into subsequent S1 behaviour: Dispatch re-evaluates released bindings/dependencies; downstream continues during scoped self-check.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: Explicit occupancy/revision conflict conditions and their corrective dispatch responses regulate interference.

## S3 — Inside-and-now control

- State: A(P)
- Function: Regulate project-wide commitments, priorities and delivery recovery.
- Disturbance / variety regulated: Failed work, changing requirements, blocked dependencies and incompatible project commitments.
- Decisive decision or feedback right: Choose/revise the project plan and recovery actions; operator separately decides whether proposed project commitments may execute.
- Decision owner: Model-backed leader for internal plan/recovery discretion; legitimate project operator for confirmation of current plan scope.
- Supporting / enforcement mechanisms: Epoch fences, durable mailbox, plan digest, approval checks, ready dispatch and scoped steering.
- Closure path: Settled leader proposal/recovery decisions update project projection and subsequent dispatch; operator confirmation releases execution gate.
- Boundary reachability: Leader attempt settlement applies plan/recovery/steering, recurring review/dispatch reads projection; sandbox plan gate reopens on changed plan digest.
- Why this is / is not agent-owned: Leader selects substantive commitments and recovery, while host validates. Human plan scope approval is separate project-wide parent control, not an autonomous model action.
- Evidence: [apps/harness/src/leader/activation-attempt.ts](https://github.com/Zuckli/evocrew/blob/d324c061ff9faf750afa8968e8cc36d4afd3c54e/apps/harness/src/leader/activation-attempt.ts), [apps/harness/src/leader/apply-plan.ts](https://github.com/Zuckli/evocrew/blob/d324c061ff9faf750afa8968e8cc36d4afd3c54e/apps/harness/src/leader/apply-plan.ts), [apps/harness/src/leader/failure-recovery.ts](https://github.com/Zuckli/evocrew/blob/d324c061ff9faf750afa8968e8cc36d4afd3c54e/apps/harness/src/leader/failure-recovery.ts), [apps/harness/src/leader/steering.ts](https://github.com/Zuckli/evocrew/blob/d324c061ff9faf750afa8968e8cc36d4afd3c54e/apps/harness/src/leader/steering.ts), [apps/harness/src/plan-gate.ts](https://github.com/Zuckli/evocrew/blob/d324c061ff9faf750afa8968e8cc36d4afd3c54e/apps/harness/src/plan-gate.ts), [apps/harness/src/dispatch/ready-set.ts](https://github.com/Zuckli/evocrew/blob/d324c061ff9faf750afa8968e8cc36d4afd3c54e/apps/harness/src/dispatch/ready-set.ts), [README.md](https://github.com/Zuckli/evocrew/blob/d324c061ff9faf750afa8968e8cc36d4afd3c54e/README.md)
- Basis: structural
- Confidence: high
- Caveats: Initial or materially changed sandbox plan requires confirmation; agent discretion remains bounded to admitted authority.
- Whole-system current view: Project projection, active and settled workitems, mailbox changes, dependencies and worker failure information.
- Current-control decision scope: Revise whole-project work commitments and recovery, steer existing work within guardrails, authorize current plan scope.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Leader model | Project mailbox/failure | Applied plan/recovery changes subsequent dispatch | activation-attempt.ts, apply-plan.ts |
| Parent (`P`) | Project operator | Unconfirmed or changed plan digest | Operator confirmation authorizes current plan execution | plan-gate.ts, README.md |


## S3* — Complementary audit

- State: —
- Function: No distinct complementary audit of current managerial claims established.
- Disturbance / variety regulated: Unreliable routine operational reports.
- Decisive decision or feedback right: No material first-party decisive path established.
- Decision owner: No qualifying owner established.
- Supporting / enforcement mechanisms: Leader review uses evidence receipts, file excerpts and verification receipts in ordinary work acceptance/rework.
- Closure path: No distinct function-specific closure.
- Boundary reachability: Reviewed shipped runtime paths.
- Why this is / is not agent-owned: Inspected mechanisms do not establish this function.
- Evidence: [apps/harness/src/leader/review.ts](https://github.com/Zuckli/evocrew/blob/d324c061ff9faf750afa8968e8cc36d4afd3c54e/apps/harness/src/leader/review.ts), [apps/harness/src/main.ts](https://github.com/Zuckli/evocrew/blob/d324c061ff9faf750afa8968e8cc36d4afd3c54e/apps/harness/src/main.ts), [apps/worker/src/sdk.ts](https://github.com/Zuckli/evocrew/blob/d324c061ff9faf750afa8968e8cc36d4afd3c54e/apps/worker/src/sdk.ts), [README.md](https://github.com/Zuckli/evocrew/blob/d324c061ff9faf750afa8968e8cc36d4afd3c54e/README.md)
- Basis: structural
- Confidence: medium
- Caveats: Bounded conclusion at pinned operating boundary.


### Absence scope

- Surfaces inspected: Worker delivery verification, recurring leader review, artifact excerpts and benchmark surface.
- Plausible first-party paths checked: Independent-looking model reviewer, sampled deliverable content and external benchmark judge.
- Why no material first-party path remains: Leader review is the ordinary current acceptance path, not a separate corrective audit of that path. External benchmark judge is outside the shipped operational boundary.

## S4 — Outside-and-then intelligence

- State: A
- Function: Adapt persistent team capability for future projects using experienced external project requirements and cross-project friction.
- Disturbance / variety regulated: Changing user demands across domains, failed approaches, rework and project-specific skill overfitting.
- Decisive decision or feedback right: Decide which skills/playbook rules to prune or generalize and whether to consolidate/promote fork members for future work.
- Decision owner: Model-backed Team Dream and reflection lanes.
- Supporting / enforcement mechanisms: Delivery-triggered digest, cadence/failure gates, scoped role tools, persistent persona/team stores.
- Closure path: Model tool decisions modify persisted playbook/skills/member roster; subsequent role context loads shared guidance for future projects.
- Boundary reachability: Recurring harness loop schedules Team Dream; role host and SDK expose manage_team_playbook/harmonize/consolidate; persona store persists changes.
- Why this is / is not agent-owned: Removing the model leaves cadence and validation but not the substantive generalization/roster choices.
- Evidence: [apps/harness/src/leader/team-dream.ts](https://github.com/Zuckli/evocrew/blob/d324c061ff9faf750afa8968e8cc36d4afd3c54e/apps/harness/src/leader/team-dream.ts), [apps/harness/src/leader/self-evolution.ts](https://github.com/Zuckli/evocrew/blob/d324c061ff9faf750afa8968e8cc36d4afd3c54e/apps/harness/src/leader/self-evolution.ts), [apps/worker/src/role-host.ts](https://github.com/Zuckli/evocrew/blob/d324c061ff9faf750afa8968e8cc36d4afd3c54e/apps/worker/src/role-host.ts), [apps/worker/src/sdk.ts](https://github.com/Zuckli/evocrew/blob/d324c061ff9faf750afa8968e8cc36d4afd3c54e/apps/worker/src/sdk.ts), [packages/db/src/persona.ts](https://github.com/Zuckli/evocrew/blob/d324c061ff9faf750afa8968e8cc36d4afd3c54e/packages/db/src/persona.ts), [apps/harness/src/main.ts](https://github.com/Zuckli/evocrew/blob/d324c061ff9faf750afa8968e8cc36d4afd3c54e/apps/harness/src/main.ts)
- Basis: structural
- Confidence: medium
- Caveats: Source-backed path, not a claim of improvement magnitude. README reports personal-skill inflation and incompletely exercised fork consolidation.
- External distinction: Successive user projects span differing domains; project replan/rework and failures reveal mismatches with external requirements.
- Future / prospective distinction: Post-delivery lane targets reusable cross-domain collaboration rules and skills rather than the completed artifact.
- Adaptation option generated: Prune project-specific rules, update reusable playbook, harmonize skills and consolidate/promote member forks.
- Path back into current capability / S3: Persistent team/persona writes feed later worker context and available roster, affecting subsequent project planning/dispatch.

## S5 — Policy and identity

- State: —
- Function: No ultimate-policy adjudication established.
- Disturbance / variety regulated: Identity or purpose tensions beyond project and team adaptation.
- Decisive decision or feedback right: No material first-party decisive path established.
- Decision owner: No qualifying owner established.
- Supporting / enforcement mechanisms: User plan consent, fixed policy rules, shared playbook and role rights.
- Closure path: No distinct function-specific closure.
- Boundary reachability: Reviewed shipped runtime paths.
- Why this is / is not agent-owned: Inspected mechanisms do not establish this function.
- Evidence: [apps/harness/src/plan-gate.ts](https://github.com/Zuckli/evocrew/blob/d324c061ff9faf750afa8968e8cc36d4afd3c54e/apps/harness/src/plan-gate.ts), [apps/harness/src/approvals.ts](https://github.com/Zuckli/evocrew/blob/d324c061ff9faf750afa8968e8cc36d4afd3c54e/apps/harness/src/approvals.ts), [apps/worker/src/role-host.ts](https://github.com/Zuckli/evocrew/blob/d324c061ff9faf750afa8968e8cc36d4afd3c54e/apps/worker/src/role-host.ts), [apps/harness/src/leader/team-dream.ts](https://github.com/Zuckli/evocrew/blob/d324c061ff9faf750afa8968e8cc36d4afd3c54e/apps/harness/src/leader/team-dream.ts)
- Basis: structural
- Confidence: medium
- Caveats: Bounded conclusion at pinned operating boundary.


### Absence scope

- Surfaces inspected: Plan/approval control, role tools, team playbook management and project closure.
- Plausible first-party paths checked: User scope decisions, Team Dream playbook change and safety policies.
- Why no material first-party path remains: These govern current project scope or reusable working methods, not a witnessed identity-level arbitration and returned binding policy.

## Recursion

The persistent team spans projects, while each project coordinates specialist cells. No autonomous higher organization is inferred from external PM or provider services.

## Variety and escalation

Role scopes, sandbox/fencing, review, recovery and approval gates constrain operational variety. Team Dream addresses cross-project friction within its bounded tool rights.

## Evidence gaps

Pinned source inspection; no live model, database integration suite or benchmark reproduction. No separate independent semantic agreement. Source-level existence does not establish reliability of the documented evolution mechanisms.
