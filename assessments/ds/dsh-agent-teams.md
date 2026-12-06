---
harness_id: dsh-agent-teams
project_name: DSH Agent Teams
repository: https://github.com/NanmiCoder/dsh-agent-teams
review_ref: 354129c229e5b0a1690112512e2526a739953d93
reviewed_at: 2026-12-06
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: A
autonomy_s3: A
autonomy_s3_star: A
autonomy_s4: —
autonomy_s5: —
---

# DSH Agent Teams

## Review boundary

- System in focus: One team assembled by the installed AgentTeams plugin in a supported DeepSeek Harness workspace.
- Purpose and identity: Deliver a user-approved multi-agent implementation or research goal.
- Relevant environment: User, workspace contents and tools, supported DSH session services and configured model providers.
- Standard-distribution boundary: Distributed plugin runtime and client UI on the documented compatible host, including the team scheduler, state, task capabilities and optional quality gates.
- Credited operating / distribution surfaces: Captain and worker sessions instantiated through the plugin, team state, scheduler, handoffs, current-byte checks and review follow-up.
- Adjacent first-party surfaces excluded from ownership: Vendored development skills, release harness, compatibility tests, provider internals and unrelated DSH extensions.
- First-party operating / deployment modes considered: Web-approved staging and scheduling, explicit immediate mode, custom and template team plans and enabled quality review.
- Recursion level: One plugin team and its distinct member sessions.
- Reviewed revision: 354129c229e5b0a1690112512e2526a739953d93
- Observation date: 2026-12-06
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The plugin mounts a fixed captain protocol and creates member sessions in DSH. It persists the roster, dependencies, attempt state and messages while scheduling work only under eligible team phases. [src/index.ts](https://github.com/NanmiCoder/dsh-agent-teams/blob/354129c229e5b0a1690112512e2526a739953d93/src/index.ts#L186-L233), [src/members.ts](https://github.com/NanmiCoder/dsh-agent-teams/blob/354129c229e5b0a1690112512e2526a739953d93/src/members.ts#L1090-L1147), [src/scheduler.ts](https://github.com/NanmiCoder/dsh-agent-teams/blob/354129c229e5b0a1690112512e2526a739953d93/src/scheduler.ts#L281-L328), [README.md](https://github.com/NanmiCoder/dsh-agent-teams/blob/354129c229e5b0a1690112512e2526a739953d93/README.md#L139-L153)

## Operational model

Worker models own task work. The captain can alter assignments and resolve team blockers. In quality mode, a separate assigned reviewer judges the current implementation, with revision binding and deterministic follow-up. [src/scheduler.ts](https://github.com/NanmiCoder/dsh-agent-teams/blob/354129c229e5b0a1690112512e2526a739953d93/src/scheduler.ts#L218-L277), [src/tools.ts](https://github.com/NanmiCoder/dsh-agent-teams/blob/354129c229e5b0a1690112512e2526a739953d93/src/tools.ts#L1675-L1740), [src/quality-gates.ts](https://github.com/NanmiCoder/dsh-agent-teams/blob/354129c229e5b0a1690112512e2526a739953d93/src/quality-gates.ts#L965-L1085), [src/tools.ts](https://github.com/NanmiCoder/dsh-agent-teams/blob/354129c229e5b0a1690112512e2526a739953d93/src/tools.ts#L185-L218)

## S1 — Operations

- State: A
- Function: Carry out delegated coding or research tasks.
- Disturbance / variety regulated: Assigned objectives, dependency outputs, workspace and tool feedback.
- Decisive decision or feedback right: Choose how to inspect, edit, verify and report task work.
- Decision owner: Configured model running a plugin-created DSH member session.
- Supporting / enforcement mechanisms: Native host tools, plugin task attempt capability, prompts and scheduler.
- Closure path: The member receives dependency evidence and task tools and can update results after its own actions.
- Boundary reachability: The installed plugin starts the member through DSH and sends the current assignment.
- Why this is / is not agent-owned: Runtime restrictions protect state while the model owns the substance of the assignment.
- Evidence: [src/members.ts](https://github.com/NanmiCoder/dsh-agent-teams/blob/354129c229e5b0a1690112512e2526a739953d93/src/members.ts#L960-L999), [src/members.ts](https://github.com/NanmiCoder/dsh-agent-teams/blob/354129c229e5b0a1690112512e2526a739953d93/src/members.ts#L1090-L1147), [src/scheduler.ts](https://github.com/NanmiCoder/dsh-agent-teams/blob/354129c229e5b0a1690112512e2526a739953d93/src/scheduler.ts#L218-L277), [README.md](https://github.com/NanmiCoder/dsh-agent-teams/blob/354129c229e5b0a1690112512e2526a739953d93/README.md#L139-L152)
- Basis: structural
- Confidence: medium
- Caveats: Actual tool reach depends on host and chosen member policy.

## S2 — Coordination

- State: A
- Function: Attenuate simultaneous or stale ownership of work and overlapping edits between members.
- Disturbance / variety regulated: Competing writers on intersecting scope or an old worker continuing after its assignment changes.
- Decisive decision or feedback right: Serialize conflicting tasks or replace the active worker and decide the handoff recipient.
- Decision owner: Captain model using team-specific planning and reassign tools.
- Supporting / enforcement mechanisms: Overlap check, named dependencies, quiescence wait, attempt revocation and stored handoff.
- Closure path: Old attempt updates are rejected. The newly assigned member receives the current ticket and prior saved progress.
- Boundary reachability: Captain protocol and tools are installed by the plugin and the scheduler delivers new assignments.
- Why this is / is not agent-owned: The captain judges the reassignment and work split. Scheduler safeguards enforce that decision for both workers.
- Evidence: [src/index.ts](https://github.com/NanmiCoder/dsh-agent-teams/blob/354129c229e5b0a1690112512e2526a739953d93/src/index.ts#L186-L199), [src/quality-gates.ts](https://github.com/NanmiCoder/dsh-agent-teams/blob/354129c229e5b0a1690112512e2526a739953d93/src/quality-gates.ts#L467-L499), [src/tools.ts](https://github.com/NanmiCoder/dsh-agent-teams/blob/354129c229e5b0a1690112512e2526a739953d93/src/tools.ts#L1670-L1780), [src/scheduler.ts](https://github.com/NanmiCoder/dsh-agent-teams/blob/354129c229e5b0a1690112512e2526a739953d93/src/scheduler.ts#L218-L277), [README.md](https://github.com/NanmiCoder/dsh-agent-teams/blob/354129c229e5b0a1690112512e2526a739953d93/README.md#L44-L53)
- Basis: structural
- Confidence: medium
- Caveats: The scope gate does not imply host-wide filesystem enforcement.

- Distinct S1 units: Separate member sessions with their own model-backed tasks.
- Inter-S1 disturbance: Overlapping write scopes and unfinished attempts can cause simultaneous or stale work.
- Attenuating coordination relation: Reject overlapping write plans unless ordering resolves the overlap, revoke and quiesce the current attempt before a captain-authorized transfer.
- Feedback into subsequent S1 behaviour: Old worker sees invalid attempt or is stopped. Replacement starts with an updated ticket and explicit prior progress.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The gate identifies conflicting operational scope and removes competing authority to complete the same work.

## S3 — Inside-and-now control

- State: A
- Function: Control current commitments and accountability across the team.
- Disturbance / variety regulated: Blocked tasks, failed checks, abandoned assignments and inconsistent active contracts.
- Decisive decision or feedback right: Review team status and choose contract amendment, task reassignment, cancellation or further work within mandate.
- Decision owner: Captain model in the installed protocol.
- Supporting / enforcement mechanisms: Persisted task graph, membership and status tools, task revision ledger and scheduler.
- Closure path: Captain changes are stored and feed ready-work selection, ownership transitions or revised worker instructions.
- Boundary reachability: A reporting or user turn wakes the captain with native tools mounted and access to current team state.
- Why this is / is not agent-owned: The captain selects interventions. Scheduling and frozen-after-review rules enforce authorized state transitions.
- Evidence: [src/index.ts](https://github.com/NanmiCoder/dsh-agent-teams/blob/354129c229e5b0a1690112512e2526a739953d93/src/index.ts#L186-L199), [src/tools.ts](https://github.com/NanmiCoder/dsh-agent-teams/blob/354129c229e5b0a1690112512e2526a739953d93/src/tools.ts#L1670-L1775), [src/quality-gates.ts](https://github.com/NanmiCoder/dsh-agent-teams/blob/354129c229e5b0a1690112512e2526a739953d93/src/quality-gates.ts#L767-L840), [README.md](https://github.com/NanmiCoder/dsh-agent-teams/blob/354129c229e5b0a1690112512e2526a739953d93/README.md#L139-L152)
- Basis: structural
- Confidence: medium
- Caveats: Human approval starts an ordinary plan and can stop or allow resumption. These permission events are not used as a separate continuing parent-control mode.

- Whole-system current view: Current roster, dependency graph, task and attempt state, and member reports.
- Current-control decision scope: Change live work ownership and resolve incorrect task constraints or pending commitments without rebuilding the whole team.

## S3* — Complementary audit

- State: A
- Function: Check a concrete implementation against its quality contract using a distinct review session.
- Disturbance / variety regulated: Worker-reported completion may not match the current workspace or acceptance requirements.
- Decisive decision or feedback right: Issue pass, needs revision or reject about the bound implementation, with actionable findings.
- Decision owner: Separate reviewer model assigned to a quality review task.
- Supporting / enforcement mechanisms: Assignee independence check, native workspace tools, current-byte audit, binding and follow-up engine.
- Closure path: A failed binding or blocking finding prevents downstream integration. Bounded follow-up creates repair and a new review.
- Boundary reachability: Optional quality mode binds review tasks through the shipped scheduler and registered completion tools.
- Why this is / is not agent-owned: The reviewer model determines the verdict. The runtime guards assignment, artifact identity and permitted transitions.
- Evidence: [src/scheduler.ts](https://github.com/NanmiCoder/dsh-agent-teams/blob/354129c229e5b0a1690112512e2526a739953d93/src/scheduler.ts#L211-L276), [src/quality-gates.ts](https://github.com/NanmiCoder/dsh-agent-teams/blob/354129c229e5b0a1690112512e2526a739953d93/src/quality-gates.ts#L227-L236), [src/tools.ts](https://github.com/NanmiCoder/dsh-agent-teams/blob/354129c229e5b0a1690112512e2526a739953d93/src/tools.ts#L185-L218), [src/quality-gates.ts](https://github.com/NanmiCoder/dsh-agent-teams/blob/354129c229e5b0a1690112512e2526a739953d93/src/quality-gates.ts#L1190-L1241), [src/tools.ts](https://github.com/NanmiCoder/dsh-agent-teams/blob/354129c229e5b0a1690112512e2526a739953d93/src/tools.ts#L2814-L2858), [README.md](https://github.com/NanmiCoder/dsh-agent-teams/blob/354129c229e5b0a1690112512e2526a739953d93/README.md#L44-L53)
- Basis: structural
- Confidence: medium
- Caveats: Separation is between sessions. Scope is checked at completion rather than guaranteed by a host write interceptor.

- Claim being audited: Changed workspace content meets the acceptance criteria of the current bound implementation or repair.
- Ordinary reporting path: Producer submits its own result, changed paths and check evidence.
- Complementary access path: Reviewer can inspect workspace artifacts and verification evidence while a separate workspace read binds the verdict to the reviewed bytes.
- Independence boundary: Review assignment cannot reuse the producer of the reviewed implementation; the reviewer executes a distinct task.
- Who acts on findings: The gate schedules repair/re-review for qualifying findings, and escalates the remaining unresolved cases to the captain.

## S4 — Outside-and-then intelligence

- State: —
- Function: No supplied prospective operating-capability adaptation loop established.
- Disturbance / variety regulated: Future host compatibility, tools and repeated team failures could change future team needs.
- Decisive decision or feedback right: The running plugin adapts the current work graph under the approved goal.
- Decision owner: Captain selects local amendments. Maintainers or users own external upgrades and configuration.
- Supporting / enforcement mechanisms: Profiles, explicit host fallback, archive, repair and maintenance tooling.
- Closure path: Repair and amendment change current work. New profiles or versions enter through operator setup.
- Boundary reachability: The plugin supports configured routes and an approved graph. Release verification is a separate development surface.
- Why this is / is not agent-owned: Bounded repair handles current work. No supplied prospective adoption route is evidenced.
- Evidence: [src/index.ts](https://github.com/NanmiCoder/dsh-agent-teams/blob/354129c229e5b0a1690112512e2526a739953d93/src/index.ts#L186-L199), [src/quality-gates.ts](https://github.com/NanmiCoder/dsh-agent-teams/blob/354129c229e5b0a1690112512e2526a739953d93/src/quality-gates.ts#L965-L1085), [README.md](https://github.com/NanmiCoder/dsh-agent-teams/blob/354129c229e5b0a1690112512e2526a739953d93/README.md#L90-L123), [README.md](https://github.com/NanmiCoder/dsh-agent-teams/blob/354129c229e5b0a1690112512e2526a739953d93/README.md#L214-L225)
- Basis: structural
- Confidence: medium
- Caveats: Runtime route fallback improves continuity within existing policies.

### Absence scope

- Surfaces inspected: Profile configuration, active fallback, repair rounds, workspace outputs and install/upgrade route.
- Plausible first-party paths checked: Checked whether retained results shape an evaluated change in future team capability or mode selection.
- Why no material first-party path remains: The installed paths correct a current goal or use configured alternatives. Version and profile changes resort to outside maintenance or setup.

## S5 — Policy and identity

- State: —
- Function: No supplied enduring team identity or ultimate-policy adjudication loop established.
- Disturbance / variety regulated: A proposed plan or existing team may require approval for its declared work.
- Decisive decision or feedback right: User decides activation or stop under the given project goal. Captain can amend bounded task terms.
- Decision owner: User holds explicit per-team authority. The captain owns current constraints.
- Supporting / enforcement mechanisms: Staged plan UI, approval/halt protocol and allowed tool policies.
- Closure path: Approval allows spawning and task processing; a halt disables ordinary progress until explicit resume.
- Boundary reachability: The plugin mounts native policy gates and the installed host presents the controls.
- Why this is / is not agent-owned: The shipped actions authorize bounded work under an existing mandate.
- Evidence: [src/index.ts](https://github.com/NanmiCoder/dsh-agent-teams/blob/354129c229e5b0a1690112512e2526a739953d93/src/index.ts#L186-L199), [src/index.ts](https://github.com/NanmiCoder/dsh-agent-teams/blob/354129c229e5b0a1690112512e2526a739953d93/src/index.ts#L368-L410), [README.md](https://github.com/NanmiCoder/dsh-agent-teams/blob/354129c229e5b0a1690112512e2526a739953d93/README.md#L250-L276)
- Basis: structural
- Confidence: medium
- Caveats: The initial plan includes roles and goal inputs supplied by the user.

### Absence scope

- Surfaces inspected: Staged plan, configured profiles and tool policies, halt/resume and task amendment.
- Plausible first-party paths checked: Checked whether approval, escalation or amendments adjudicate a dispute over overarching identity/policy and return a durable ruling.
- Why no material first-party path remains: The routes configure a run or resolve permission and task issues. No continuing ultimate-policy process is established.

## Recursion

The team includes the host-backed workers selected via the plugin. External provider or plugin-project governance sits outside the team.

## Variety and escalation

Stale attempt responses, parked work, overlapping scopes, member reports and quality failures reach a relevant worker, captain or user through typed state and messages.

## Evidence gaps

Pinned plugin source and packaged distribution metadata only. No live DSH team or provider was executed. State is serialized within one host process.
