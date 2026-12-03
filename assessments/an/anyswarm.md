---
harness_id: anyswarm
project_name: AnySwarm
repository: https://github.com/AnySwarm/anyswarm
review_ref: fc813766544bda53e602a0c38d1f2515f24aa228
reviewed_at: 2026-12-03
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: A
autonomy_s3: A(P)
autonomy_s3_star: C
autonomy_s4: A
autonomy_s5: —
---

# AnySwarm

## Review boundary

- System in focus: One runtime and its team under a shipped selectable harness.
- Purpose and identity: Isolated agents collaboratively perform project or research work.
- Relevant environment: User project, model providers, Git, sandbox, external services and changing task requirements.
- Standard-distribution boundary: SDK and installed CLI including built-in harnesses.
- Credited operating / distribution surfaces: Lead-Worker static/dynamic project, PeerMesh, TaskPool, Substrate and Subagents; explicitly exposed optional service constructors.
- Adjacent first-party surfaces excluded from ownership: Benchmark-specific Orders/FATE oracle, development tests, maintainer governance.
- First-party operating / deployment modes considered: Shipped CLI project harnesses and public SDK TaskPool configured with trusted Judge.
- Recursion level: One run team, not the SDK developer organization.
- Reviewed revision: fc813766544bda53e602a0c38d1f2515f24aa228
- Observation date: 2026-12-03
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Installed CLI routes to shipped project harnesses. Lead-Worker creates isolated model-executing profiles with separate branches, a durable Board and scoped management services; dynamic team is explicitly selectable in ordinary project runs. [scripts/anyswarm-harnesses.ts L3-L26](https://github.com/AnySwarm/anyswarm/blob/fc813766544bda53e602a0c38d1f2515f24aa228/scripts/anyswarm-harnesses.ts#L3-L26); [examples/lead-worker/project.ts L12-L55](https://github.com/AnySwarm/anyswarm/blob/fc813766544bda53e602a0c38d1f2515f24aa228/examples/lead-worker/project.ts#L12-L55); [examples/lead-worker/harness/index.ts L165-L205](https://github.com/AnySwarm/anyswarm/blob/fc813766544bda53e602a0c38d1f2515f24aa228/examples/lead-worker/harness/index.ts#L165-L205).

## Operational model

PeerMesh agents select work and coordinate overlapping claims, merge conflicts and subsequent work against shared main. Lead-Worker agents control direction and distinct task deliveries; dynamic lead can create a scoped checking capability and recruit a new member. Host can observe and intervene; TaskPool exposes optional trusted checker.

## S1 — Operations

- State: A
- Function: Execute isolated project tasks and research work.
- Disturbance / variety regulated: Uncertain implementation state and external tool results.
- Decisive decision or feedback right: Choose tasks, code changes, commands and evidence.
- Decision owner: Runtime peer or worker agent.
- Supporting / enforcement mechanisms: Sandbox, model gateway, profiles, Git and Board.
- Closure path: Agents inspect project, act, verify and publish work; next turn sees updated project and board.
- Boundary reachability: Installed PeerMesh and Lead-Worker project modes.
- Why this is / is not agent-owned: Agent chooses actual work rather than host supplying fixed steps.
- Evidence: [examples/peermesh/harness/index.ts L9-L9](https://github.com/AnySwarm/anyswarm/blob/fc813766544bda53e602a0c38d1f2515f24aa228/examples/peermesh/harness/index.ts#L9-L9); [examples/lead-worker/harness/prompts.ts L20-L25](https://github.com/AnySwarm/anyswarm/blob/fc813766544bda53e602a0c38d1f2515f24aa228/examples/lead-worker/harness/prompts.ts#L20-L25); [examples/lead-worker/harness/index.ts L176-L205](https://github.com/AnySwarm/anyswarm/blob/fc813766544bda53e602a0c38d1f2515f24aa228/examples/lead-worker/harness/index.ts#L176-L205).
- Basis: structural
- Confidence: High
- Caveats: No live sandbox execution.

## S2 — Coordination

- State: A
- Function: Attenuate interference between parallel project workers.
- Disturbance / variety regulated: Overlapping work claims, divergent branches and conflicting integration.
- Decisive decision or feedback right: Select work around peers, negotiate overlapping claims, repair conflicts and update next work against shared main.
- Decision owner: Peer agents; Lead-Worker lead also assigns distinct paths.
- Supporting / enforcement mechanisms: PeerMesh Board, direct messages, per-peer branches and guarded merge; Lead-Worker exclusive task/path claims.
- Closure path: Peers read claims and communicate, repair conflicts and recheck, publish patch summaries and base next work on new main.
- Boundary reachability: Built-in PeerMesh CLI and Lead-Worker project.
- Why this is / is not agent-owned: Agents choose conflict response and next work; Git and board enforce selected constraints.
- Evidence: [examples/peermesh/harness/index.ts L9-L9](https://github.com/AnySwarm/anyswarm/blob/fc813766544bda53e602a0c38d1f2515f24aa228/examples/peermesh/harness/index.ts#L9-L9); [examples/lead-worker/harness/prompts.ts L20-L25](https://github.com/AnySwarm/anyswarm/blob/fc813766544bda53e602a0c38d1f2515f24aa228/examples/lead-worker/harness/prompts.ts#L20-L25); [examples/lead-worker/services/board.ts L111-L146](https://github.com/AnySwarm/anyswarm/blob/fc813766544bda53e602a0c38d1f2515f24aa228/examples/lead-worker/services/board.ts#L111-L146).
- Basis: structural
- Confidence: High
- Caveats: No claim of guaranteed convergence.
- Distinct S1 units: Independently executing peer agents with individual branches.
- Inter-S1 disturbance: Overlapping claims and merge conflicts.
- Attenuating coordination relation: Explicit CLAIM, peer-list/direct messages, conflict repair and patch summaries; alternatively exclusive path/ownership on Board.
- Feedback into subsequent S1 behaviour: Updated main and peer notices inform next task; conflict repair precedes renewed merge.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: Native prompt names overlapping claims and branch conflicts and directs specific actions before continuing.

## S3 — Inside-and-now control

- State: A(P)
- Function: Regulate commitments and interventions of the team during a project.
- Disturbance / variety regulated: Incomplete work, resource mismatch, feedback and blocked integration.
- Decisive decision or feedback right: Lead chooses assignment, direction, scoped grants, membership and final integration; operator can hold, steer or stop selected members with whole-run observation.
- Decision owner: Lead agent in autonomous mode; user at parent recursion in intervention mode.
- Supporting / enforcement mechanisms: Board, runtime event/snapshot, scheduler, access policy, member controls.
- Closure path: Feedback and incomplete events wake lead; revised tasks/permissions reach workers. Operator holds/stops alter scheduler admission and generate board notices.
- Boundary reachability: Shipped dynamic project harness and session observation/member control.
- Why this is / is not agent-owned: Lead discretion is separate from scheduler enforcement; operator interventions are a distinct supported parent path.
- Evidence: [examples/lead-worker/harness/prompts.ts L20-L25](https://github.com/AnySwarm/anyswarm/blob/fc813766544bda53e602a0c38d1f2515f24aa228/examples/lead-worker/harness/prompts.ts#L20-L25); [examples/lead-worker/harness/dynamic-scheduler.ts L37-L85](https://github.com/AnySwarm/anyswarm/blob/fc813766544bda53e602a0c38d1f2515f24aa228/examples/lead-worker/harness/dynamic-scheduler.ts#L37-L85); [examples/lead-worker/harness/dynamic.ts L239-L285](https://github.com/AnySwarm/anyswarm/blob/fc813766544bda53e602a0c38d1f2515f24aa228/examples/lead-worker/harness/dynamic.ts#L239-L285); [examples/lead-worker/harness/index.ts L35-L89](https://github.com/AnySwarm/anyswarm/blob/fc813766544bda53e602a0c38d1f2515f24aa228/examples/lead-worker/harness/index.ts#L35-L89); [examples/lead-worker/project.ts L44-L54](https://github.com/AnySwarm/anyswarm/blob/fc813766544bda53e602a0c38d1f2515f24aa228/examples/lead-worker/project.ts#L44-L54).
- Basis: structural
- Confidence: High
- Caveats: Bounded membership and scoped rights, not unlimited team control.
- Whole-system current view: Board records team, tasks, verified deliveries, feedback; host snapshot includes member controls, events and resources.
- Current-control decision scope: Assignment, integration, scope grants and member admission, or operator steer/hold/stop.

### Mode matrix

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Lead agent | Feedback/incomplete task and current resource needs | New assignments, grant or member admission and scheduler dispatch | [examples/lead-worker/harness/dynamic-scheduler.ts L59-L81](https://github.com/AnySwarm/anyswarm/blob/fc813766544bda53e602a0c38d1f2515f24aa228/examples/lead-worker/harness/dynamic-scheduler.ts#L59-L81); [examples/lead-worker/harness/dynamic.ts L239-L285](https://github.com/AnySwarm/anyswarm/blob/fc813766544bda53e602a0c38d1f2515f24aa228/examples/lead-worker/harness/dynamic.ts#L239-L285) |
| Parent (`P`) | Operator | Observed project/member state requiring intervention | Steer/hold/stop changes runtime and Board, lead notified, dispatcher excludes held member | [examples/lead-worker/harness/index.ts L52-L89](https://github.com/AnySwarm/anyswarm/blob/fc813766544bda53e602a0c38d1f2515f24aa228/examples/lead-worker/harness/index.ts#L52-L89); [examples/lead-worker/harness/dynamic-scheduler.ts L69-L81](https://github.com/AnySwarm/anyswarm/blob/fc813766544bda53e602a0c38d1f2515f24aa228/examples/lead-worker/harness/dynamic-scheduler.ts#L69-L81) |

## S3* — Complementary audit

- State: C
- Function: Independent verification of fixed public Workspace evidence.
- Disturbance / variety regulated: False claims about proof/check outcomes or artifact correctness.
- Decisive decision or feedback right: Request trusted check on pinned public revision and consume independent verdict; developer composes audit authority and closure for selected TaskPool.
- Decision owner: No default autonomous audit owner established for general project; configured agent/checker composition.
- Supporting / enforcement mechanisms: Optional Judge service, bound execution and immutable public revision, separate checker and result retrieval.
- Closure path: Checker reads trusted public snapshot; result reaches agent and subsequent task continuation explicitly consumes checker feedback.
- Boundary reachability: Public TaskPool SDK exposes Judge and operation grants; not default generic CLI.
- Why this is / is not agent-owned: Function-specific independent check path exists, but general project does not ship a mandatory autonomous audit actor; deterministic checker is not itself agent discretion.
- Evidence: [examples/taskpool/harness/harness.ts L15-L60](https://github.com/AnySwarm/anyswarm/blob/fc813766544bda53e602a0c38d1f2515f24aa228/examples/taskpool/harness/harness.ts#L15-L60); [examples/taskpool/services/judge/judge-service.ts L234-L265](https://github.com/AnySwarm/anyswarm/blob/fc813766544bda53e602a0c38d1f2515f24aa228/examples/taskpool/services/judge/judge-service.ts#L234-L265); [examples/taskpool/services/judge/judge-service.ts L370-L402](https://github.com/AnySwarm/anyswarm/blob/fc813766544bda53e602a0c38d1f2515f24aa228/examples/taskpool/services/judge/judge-service.ts#L370-L402); [examples/taskpool/prompts/agent-contract.ts L3-L8](https://github.com/AnySwarm/anyswarm/blob/fc813766544bda53e602a0c38d1f2515f24aa228/examples/taskpool/prompts/agent-contract.ts#L3-L8).
- Basis: structural
- Confidence: Medium
- Caveats: Byte provenance is not semantic audit; benchmark Orders-specific checker role excluded from A. Substrate peer verification before citation does not by itself establish independent organization-level audit authority.
- Claim being audited: Correctness of submitted proof or saved Workspace revision.
- Ordinary reporting path: Worker task finish/material publication.
- Complementary access path: Judge reads fixed trusted public revision independently of worker's claim.
- Independence boundary: Checker service, bound execution and revision; not worker's self-report.
- Who acts on findings: Configured task agents/controller via returned checker feedback; composition required.

## S4 — Outside-and-then intelligence

- State: A
- Function: Generate and introduce new checking capability and worker profile for forthcoming project work.
- Disturbance / variety regulated: Project demands beyond initial team/checking capabilities.
- Decisive decision or feedback right: Lead decides need for additional worker/checking service, writes implementation, registers profile and grants scope.
- Decision owner: Dynamic project lead agent.
- Supporting / enforcement mechanisms: Scoped service deployment from source snapshot, profile registration, member provisioning, access grants and scheduler.
- Closure path: Newly deployed service and registered profile become available to ready worker; subsequent Board tasks use them.
- Boundary reachability: Installed lead-worker project with team=dynamic, not merely benchmark fixture.
- Why this is / is not agent-owned: Agent selects and writes new capability based on project requirements; host enforces finite permitted scope.
- Evidence: [examples/lead-worker/project.ts L12-L54](https://github.com/AnySwarm/anyswarm/blob/fc813766544bda53e602a0c38d1f2515f24aa228/examples/lead-worker/project.ts#L12-L54); [examples/lead-worker/harness/prompts.ts L22-L23](https://github.com/AnySwarm/anyswarm/blob/fc813766544bda53e602a0c38d1f2515f24aa228/examples/lead-worker/harness/prompts.ts#L22-L23); [examples/lead-worker/harness/dynamic.ts L137-L180](https://github.com/AnySwarm/anyswarm/blob/fc813766544bda53e602a0c38d1f2515f24aa228/examples/lead-worker/harness/dynamic.ts#L137-L180); [examples/lead-worker/harness/dynamic.ts L184-L215](https://github.com/AnySwarm/anyswarm/blob/fc813766544bda53e602a0c38d1f2515f24aa228/examples/lead-worker/harness/dynamic.ts#L184-L215); [examples/lead-worker/harness/dynamic.ts L239-L285](https://github.com/AnySwarm/anyswarm/blob/fc813766544bda53e602a0c38d1f2515f24aa228/examples/lead-worker/harness/dynamic.ts#L239-L285); [examples/lead-worker/harness/dynamic-scheduler.ts L62-L81](https://github.com/AnySwarm/anyswarm/blob/fc813766544bda53e602a0c38d1f2515f24aa228/examples/lead-worker/harness/dynamic-scheduler.ts#L62-L81).
- Basis: structural
- Confidence: Medium
- Caveats: Adaptation is within run, one dynamic service/member, not persistent cross-run evolution; ordinary staffing alone would not justify S4.
- External distinction: User project requirements, code and emerging feedback identify missing check capability.
- Future / prospective distinction: Later task work needs an unavailable checker or profile.
- Adaptation option generated: Lead-authored check_project service and new worker profile.
- Path back into current capability / S3: Deployment and registration, scoped grant and ready member feed actual task scheduling.

## S5 — Policy and identity

- State: —
- Function: No distinct ultimate-policy adjudication loop established.
- Disturbance / variety regulated: Potential conflicts in purpose and overarching policy.
- Decisive decision or feedback right: No identity-level decision right evidenced.
- Decision owner: None established for S5.
- Supporting / enforcement mechanisms: Host-supplied project goal, immutable access/ownership boundaries and scoped grants.
- Closure path: Current direction and grants feed task operation, not adjudication of ultimate policy.
- Why this is / is not agent-owned: Dynamic capabilities and current task steering do not authorize a new identity.
- Evidence: [examples/lead-worker/project.ts L44-L55](https://github.com/AnySwarm/anyswarm/blob/fc813766544bda53e602a0c38d1f2515f24aa228/examples/lead-worker/project.ts#L44-L55); [examples/lead-worker/harness/prompts.ts L20-L25](https://github.com/AnySwarm/anyswarm/blob/fc813766544bda53e602a0c38d1f2515f24aa228/examples/lead-worker/harness/prompts.ts#L20-L25); [examples/lead-worker/harness/dynamic.ts L239-L285](https://github.com/AnySwarm/anyswarm/blob/fc813766544bda53e602a0c38d1f2515f24aa228/examples/lead-worker/harness/dynamic.ts#L239-L285).
- Basis: structural
- Confidence: Medium
- Caveats: No claim about externally composed policy actor.

### Absence scope

- Surfaces inspected: Lead-Worker and dynamic management, TaskPool mission acceptance/review, PeerMesh and Substrate prompts and host controls.
- Plausible first-party paths checked: Mission acceptance, project goal, direction changes, access policy, member intervention and service registration.
- Why no material first-party path remains: Acceptance concerns a task result; grants and direction govern project work within immutable host bounds rather than resolving ultimate policy conflicts.

## Recursion

Profiles and peer teams can operate within a shared runtime; no claim that every worker is itself a viable system.

## Variety and escalation

Exclusive claims, conflict-specific peer feedback, Board causal gates, scoped dynamic capability and host controls attenuate distinct varieties. Unknown execution fences and retains evidence instead of reclaiming blindly.

## Evidence gaps

Static frozen-source review only. No live OpenSandbox/Gitea/model execution or verification of actual adaptation effectiveness. S3* is a composed optional Judge path, not a general default audit. No benchmark-only capability credited.
