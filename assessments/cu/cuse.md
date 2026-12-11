---
harness_id: cuse
project_name: Cuse
repository: https://github.com/cynkin/harness
review_ref: 96ada83c4c08815283141036351808d831c73dcc
reviewed_at: 2026-12-11
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: A
autonomy_s3: A(P)
autonomy_s3_star: A
autonomy_s4: A(P)
autonomy_s5: P
---
# Cuse

## Review boundary

- System in focus: the shipped Windows Cuse installation and a primary driver session with the background task family it manages.
- Purpose and identity: execute user-delegated work through observable desktop, browser and workspace actions under a locally enforced authority envelope.
- Relevant environment: Windows applications, websites, workspaces, model providers, user and organizational administrator.
- Standard-distribution boundary: first-party CLI and desktop runtime, model/tool adapters, task family, reviewer, learning and policy wiring.
- Credited operating / distribution surfaces: installed CLI and desktop run management, live child board, fresh read-only review, skill learning and managed administrator policy.
- Adjacent first-party surfaces excluded from ownership: benchmark fixtures, developer/test roles, build and release workflows, retired legacy engine and optional remote transport; external provider, applications and OS policy enforcement are environmental.
- First-party operating / deployment modes considered: installed interactive root runs with scoped background children, CLI and desktop, fresh reviewer, automatic and proposal-based skill adoption and managed organizational policy.
- Recursion level: one installed workspace and one live root task family for S1–S3*. S4 and S5 concern the same installation’s capability and standing operating authority.
- Reviewed revision: 96ada83c4c08815283141036351808d831c73dcc
- Observation date: 2026-12-11
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The current driver loop in `cuse/` binds model responses to first-party typed tools and persists session evidence. The `agent/` device layer accesses Windows and browser state. Background children have separate sessions, a shared parent board with outcome return and optional isolated Git workdirs. The desktop packages the same runtime and exposes live actions and persistent policy and skill settings. The external model is an inference dependency. [README.md:3–53](https://github.com/cynkin/harness/blob/96ada83c4c08815283141036351808d831c73dcc/README.md#L3-L53), [cuse/loop.py:125–159](https://github.com/cynkin/harness/blob/96ada83c4c08815283141036351808d831c73dcc/cuse/loop.py#L125-L159), [cuse/loop.py:568–605](https://github.com/cynkin/harness/blob/96ada83c4c08815283141036351808d831c73dcc/cuse/loop.py#L568-L605), [cuse/tools/tasks.py:140–226](https://github.com/cynkin/harness/blob/96ada83c4c08815283141036351808d831c73dcc/cuse/tools/tasks.py#L140-L226), [cuse/app/runs.py:786–805](https://github.com/cynkin/harness/blob/96ada83c4c08815283141036351808d831c73dcc/cuse/app/runs.py#L786-L805)

## Operational model

The user supplies a goal. The driver reads and acts through the tool gate, revises its plan from returned observations and proposes a result for the acceptance path. Background children can own scoped production goals and produce their own outputs. The root reallocates current work when child state or path conflicts require it. The fresh reviewer is a separate observer of the result. Long-lived skill adaptation and organization policy apply across root sessions.

## S1 — Operations

- State: A
- Function: Perform user-delegated browser, Windows application, file and local workspace tasks.
- Disturbance / variety regulated: Uncertain task state, UI and tool responses, intermediate failures and heterogeneous goals.
- Decisive decision or feedback right: Choose the next action, interpret observed effects, retry or change course and present a result.
- Decision owner: The root driver and delegated task drivers where the root creates scoped child sessions.
- Supporting / enforcement mechanisms: First-party tool registry, role-selected model clients, scoped contexts, session records and the permission gate.
- Closure path: The driver observes each tool outcome and selects subsequent calls until finish, refusal or resource termination. Child results return to the root session.
- Boundary reachability: The documented cuse CLI enters the first-party runtime loop, and the same runtime launches delegated drivers.
- Why this is / is not agent-owned: Removing the driver leaves tool and gate mechanics without a discretionary task actor. The model endpoint supplies inference to the first-party loop.
- Evidence: [README.md:3–53](https://github.com/cynkin/harness/blob/96ada83c4c08815283141036351808d831c73dcc/README.md#L3-L53), [cuse/loop.py:568–605](https://github.com/cynkin/harness/blob/96ada83c4c08815283141036351808d831c73dcc/cuse/loop.py#L568-L605), [cuse/tools/agents.py:209–267](https://github.com/cynkin/harness/blob/96ada83c4c08815283141036351808d831c73dcc/cuse/tools/agents.py#L209-L267), [cuse/tools/tasks.py:188–226](https://github.com/cynkin/harness/blob/96ada83c4c08815283141036351808d831c73dcc/cuse/tools/tasks.py#L188-L226)
- Basis: structural
- Confidence: high
- Caveats: Scope and authorization constrain the task actor. External provider behaviour and Windows outcomes were not tested live.

## S2 — Coordination

- State: A
- Function: Regulate competing output paths between background production agents in one task family.
- Disturbance / variety regulated: Concurrent children can propose edits to overlapping files or directories in a common workdir.
- Decisive decision or feedback right: Choose a new division of work, wait for the other agent or rerun the work in an isolated branch after a path-claim conflict.
- Decision owner: The root driver chooses the recovery and subsequent partition. Runtime claim comparison rejects declared overlaps.
- Supporting / enforcement mechanisms: Per-task claims, overlap check, task state and targeted messaging, with optional Git worktree isolation.
- Closure path: A refusal naming the conflicting child and paths goes back to the root model. A revised task starts with the new claim communicated to the child, waits until the conflicting task leaves the live set, or receives an isolated workdir; completion is reported to the root.
- Boundary reachability: The first-party background task and worktree tools use the normal driver and task toolset. The overlap check is performed before the child starts.
- Distinct S1 units: Two separately launched background drivers with independent sessions, tools and production goals.
- Inter-S1 disturbance: Declared file scopes can overlap while an existing child is active and both would otherwise write the shared working directory.
- Attenuating coordination relation: Compare proposed claims against other active tasks, return the actual conflict, and expose reselection, deferral or worktree isolation.
- Feedback into subsequent S1 behaviour: The root can reissue a narrowed task; the scoped claim is injected into the child prompt, or its working directory is changed when isolated.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The gate specifically tests one child’s proposed resources against another live child’s ownership claims and reports the pair before continuing.
- Why this is / is not agent-owned: The collision test enforces a predicate. Choosing which working scope, timing or isolation arrangement to use for the next launch belongs to the model.
- Evidence: [cuse/tools/tasks.py:104–114](https://github.com/cynkin/harness/blob/96ada83c4c08815283141036351808d831c73dcc/cuse/tools/tasks.py#L104-L114), [cuse/tools/tasks.py:129–181](https://github.com/cynkin/harness/blob/96ada83c4c08815283141036351808d831c73dcc/cuse/tools/tasks.py#L129-L181), [cuse/tools/tasks.py:197–226](https://github.com/cynkin/harness/blob/96ada83c4c08815283141036351808d831c73dcc/cuse/tools/tasks.py#L197-L226), [cuse/tools/tasks.py:350–377](https://github.com/cynkin/harness/blob/96ada83c4c08815283141036351808d831c73dcc/cuse/tools/tasks.py#L350-L377), [cuse/tools/agents.py:250–267](https://github.com/cynkin/harness/blob/96ada83c4c08815283141036351808d831c73dcc/cuse/tools/agents.py#L250-L267)
- Basis: structural
- Confidence: high
- Caveats: Claims are declarations communicated to the model. This evidence does not establish a general filesystem write lock for all children.

## S3 — Inside-and-now control

- State: A(P)
- Function: Regulate commitments and shared run resources across the live task family.
- Disturbance / variety regulated: Multiple active children, claimed budgets, tasks that are blocked, and changes of priority during one user goal.
- Decisive decision or feedback right: Inspect the current family, decide budget/dispatch and revise or cancel a child commitment. On the desktop board the user can directly redirect or cancel a live child.
- Decision owner: Root model in the agent-managed task family; desktop operator in the explicit parent intervention mode.
- Supporting / enforcement mechanisms: Task board and live status events, budget arithmetic, task inbox and cancellation signals.
- Closure path: Chosen child allocations become child limits; redirect goes to that child’s next model step; cancel ends the child, changes the live board, and returns terminal state to the root.
- Boundary reachability: Root task tools and the desktop task-board actions are shipped entry points to the same live task-family state.
- Whole-system current view: The in-process board tracks all started children and states at this recursion. The root can inspect task_list and results; the operator sees the session task board and can act on its live entries.
- Current-control decision scope: Assign or withdraw a child commitment, redirect work and allocate a constrained run budget across children.
- Why this is / is not agent-owned: A configured cap does not select which task to retain or redirect. The root model owns that decision via task tools; the UI has a distinct human-owned route.
- Evidence: [cuse/tools/agents.py:270–296](https://github.com/cynkin/harness/blob/96ada83c4c08815283141036351808d831c73dcc/cuse/tools/agents.py#L270-L296), [cuse/tools/tasks.py:140–180](https://github.com/cynkin/harness/blob/96ada83c4c08815283141036351808d831c73dcc/cuse/tools/tasks.py#L140-L180), [cuse/tools/tasks.py:188–214](https://github.com/cynkin/harness/blob/96ada83c4c08815283141036351808d831c73dcc/cuse/tools/tasks.py#L188-L214), [cuse/tools/tasks.py:230–273](https://github.com/cynkin/harness/blob/96ada83c4c08815283141036351808d831c73dcc/cuse/tools/tasks.py#L230-L273), [cuse/app/server.py:658–670](https://github.com/cynkin/harness/blob/96ada83c4c08815283141036351808d831c73dcc/cuse/app/server.py#L658-L670), [cuse/app/runs.py:786–805](https://github.com/cynkin/harness/blob/96ada83c4c08815283141036351808d831c73dcc/cuse/app/runs.py#L786-L805)
- Basis: structural
- Confidence: high
- Caveats: Scope is the root run and its delegate portfolio. No fleet-wide budgeting or control is inferred.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Root driver | Live task, result or resource pressure | Select allocation or cancel/redirect and observe returned state | [cuse/tools/tasks.py:140–180](https://github.com/cynkin/harness/blob/96ada83c4c08815283141036351808d831c73dcc/cuse/tools/tasks.py#L140-L180) and [cuse/tools/tasks.py:230–273](https://github.com/cynkin/harness/blob/96ada83c4c08815283141036351808d831c73dcc/cuse/tools/tasks.py#L230-L273) |
| Parent (`P`) | Desktop operator | Session board shows a task requiring a change of priority or intervention | Message or cancel through the live board; child state and subsequent work change | [cuse/app/runs.py:786–805](https://github.com/cynkin/harness/blob/96ada83c4c08815283141036351808d831c73dcc/cuse/app/runs.py#L786-L805) |

## S3* — Complementary audit

- State: A
- Function: Independently inspect evidence behind a model’s claim that a delegated goal was met.
- Disturbance / variety regulated: Unsupported claims about generated files or observable effects and failed acceptance criteria hidden by the driver’s own report.
- Decisive decision or feedback right: Select independent read operations and make a pass, fail or unknown judgment on acceptance criteria.
- Decision owner: A separately invoked reviewer model in the fresh-review mode. The driver owns corrective execution after adverse findings.
- Supporting / enforcement mechanisms: Acceptance criteria, read-only reviewer registry and scoped context, an independent review log, verdict parsing and deterministic refusal/retry handling.
- Closure path: The reviewer can probe actual artifacts or the surface instead of accepting the report. An adverse verdict returns unmet evidence to the driver and prevents ordinary successful finish until corrected or bounded failure.
- Boundary reachability: finish enters the wired review path for work requiring review. The fresh-review mode creates separate messages and exposes direct read tools.
- Claim being audited: The driver’s finish answer and evidence claim that its operational output meets the stated goal and acceptance criteria.
- Ordinary reporting path: Driver finish answer and evidence, plus its ordinary tool/session record.
- Complementary access path: Fresh reviewer requests read-only observations from the workspace or current surface and returns its own verdict.
- Independence boundary: Separate reviewer invocation, scoped state and direct observations, with the original goal and report available as the object under review. No independence claim for every checker mode.
- Who acts on findings: The first-party finish controller returns the failure to the root driver for correction, or terminates after bounded review failure.
- Why this is / is not agent-owned: The reviewer chooses what to inspect and the judgment returned to current control. A passive log or deterministic verdict parser would not supply that judgment.
- Evidence: [cuse/loop.py:1368–1406](https://github.com/cynkin/harness/blob/96ada83c4c08815283141036351808d831c73dcc/cuse/loop.py#L1368-L1406), [cuse/loop.py:1455–1506](https://github.com/cynkin/harness/blob/96ada83c4c08815283141036351808d831c73dcc/cuse/loop.py#L1455-L1506), [cuse/review.py:293–331](https://github.com/cynkin/harness/blob/96ada83c4c08815283141036351808d831c73dcc/cuse/review.py#L293-L331), [cuse/review.py:482–546](https://github.com/cynkin/harness/blob/96ada83c4c08815283141036351808d831c73dcc/cuse/review.py#L482-L546)
- Basis: structural
- Confidence: high
- Caveats: This claim uses fresh review with reachable direct reads. Forked review inherits the driver’s history and is not the independence witness. Unknown verdicts can produce an explicitly unverified outcome.

## S4 — Outside-and-then intelligence

- State: A(P)
- Function: Adapt the installation’s reusable operating repertoire to patterns in the applications and tasks it encounters.
- Disturbance / variety regulated: A general workflow fails or needs a non-obvious route in an external tool/application, and later runs may face the same kind of work.
- Decisive decision or feedback right: Decide whether an observed workflow warrants creating or replacing a reusable procedural skill, and decide the durable procedure to adopt.
- Decision owner: Driver model during the shipped post-run learner when skill writes are pre-authorized; user after deliberating over a pending proposal in the approval-bound mode.
- Supporting / enforcement mechanisms: Post-run learning brief over prior tool outcomes, skill and provenance checks, policy gates, pending proposals, installable skill store and future skill discovery.
- Closure path: The learner proposes a future-use procedure after an accepted root run. An allowed change writes to the skill store. If an approval would be required, the proposal is held for the user to keep, edit or discard. Installed skills are exposed as operating procedures to later runs.
- Boundary reachability: The ordinary run calls the shipped learner at termination. Local desktop Settings exposes the proposal decision and the same active store feeds later ordinary runs.
- External distinction: Prior tool/environment outcomes show a wrong turn or a viable non-obvious route in a kind of user task. The durable procedure abstracts the route instead of storing untrusted page content.
- Future / prospective distinction: The learner selects a workflow expected to matter in later similar runs and can revise an existing skill only by proposing an improvement.
- Adaptation option generated: A proposed reusable skill with trigger, procedure, pitfalls and verification, or a revision of an existing one.
- Path back into current capability / S3: Active skill descriptions are loaded during subsequent root-run setup and the model can retrieve the full procedure during action selection.
- Why this is / is not agent-owned: The agent generalizes a procedural alternative and chooses whether to retain it. Fixed scans and write gates determine admissibility. In the proposal mode, adoption remains with the user.
- Evidence: [cuse/loop.py:1835–1855](https://github.com/cynkin/harness/blob/96ada83c4c08815283141036351808d831c73dcc/cuse/loop.py#L1835-L1855), [cuse/learn.py:25–60](https://github.com/cynkin/harness/blob/96ada83c4c08815283141036351808d831c73dcc/cuse/learn.py#L25-L60), [cuse/learn.py:101–125](https://github.com/cynkin/harness/blob/96ada83c4c08815283141036351808d831c73dcc/cuse/learn.py#L101-L125), [cuse/learn.py:171–205](https://github.com/cynkin/harness/blob/96ada83c4c08815283141036351808d831c73dcc/cuse/learn.py#L171-L205), [cuse/app/server.py:1614–1637](https://github.com/cynkin/harness/blob/96ada83c4c08815283141036351808d831c73dcc/cuse/app/server.py#L1614-L1637), [cuse/skills.py:273–299](https://github.com/cynkin/harness/blob/96ada83c4c08815283141036351808d831c73dcc/cuse/skills.py#L273-L299), [cuse/skills.py:549–565](https://github.com/cynkin/harness/blob/96ada83c4c08815283141036351808d831c73dcc/cuse/skills.py#L549-L565)
- Basis: structural
- Confidence: medium
- Caveats: The claimed adaptation is limited to prospective procedure changes after successful interactive root runs. Ordinary fact memory, per-task replanning and writes rejected by policy are outside the positive witness.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Driver in the post-run learning pass | Accepted run and policy allows the skill change | Learner’s chosen procedure is written and exposed to later runs | [cuse/learn.py:171–205](https://github.com/cynkin/harness/blob/96ada83c4c08815283141036351808d831c73dcc/cuse/learn.py#L171-L205) |
| Parent (`P`) | User reviewing the pending skill | Policy requires consent for the proposed adaptation | Keep, edit or discard the candidate; keeping installs it for later runs | [cuse/app/server.py:1614–1637](https://github.com/cynkin/harness/blob/96ada83c4c08815283141036351808d831c73dcc/cuse/app/server.py#L1614-L1637) and [cuse/skills.py:273–299](https://github.com/cynkin/harness/blob/96ada83c4c08815283141036351808d831c73dcc/cuse/skills.py#L273-L299) |

## S5 — Policy and identity

- State: P
- Function: Set the enduring authority boundary of a managed Cuse installation, including which models, tool classes and operating modes work on its behalf.
- Disturbance / variety regulated: Conflicts between organization-wide operating commitments and more permissive requests from user, project or session modes.
- Decisive decision or feedback right: Decide and publish binding organization-wide limits and the delegation envelope available to lower authorities.
- Decision owner: Legitimate organizational administrator in the managed Windows installation with the policy file protected by OS access control.
- Supporting / enforcement mechanisms: Organization rule layer, limit locks, policy schema, startup validation, provenance and checks in the runtime gate.
- Closure path: An organization-wide mode or capability choice is recorded by the admin in the first-party policy surface. The gate loads the effective policy, narrows candidate modes/providers/toolsets and adjudicates subsequent conflicts according to that authority.
- Boundary reachability: The shipped gate and desktop settings consume the administrator policy. Organization-level restrictions override session/user permissions for the cases claimed.
- Identity / ultimate-policy issue: Who has standing authority to define the agent population and means of operation in a managed installation, including provider, tool and maximum mode choices.
- Ultimate authority in each claimed mode: The administrator decides the standing envelope; lower scopes operate within it. No first-party agent-owned path overturns this policy.
- Return-to-operation path: Authoritative file change → policy load and lock application → narrowed model/tool/mode selection and runtime decisions in subsequent runs.
- Why this is / is not agent-owned: The operator or agent cannot authoritatively widen the organization’s mandate by choosing a tool call or granting an ordinary approval. Runtime applies the owner’s policy.
- Evidence: [docs/designs/platform.md:40–87](https://github.com/cynkin/harness/blob/96ada83c4c08815283141036351808d831c73dcc/docs/designs/platform.md#L40-L87), [cuse/policy.py:96–101](https://github.com/cynkin/harness/blob/96ada83c4c08815283141036351808d831c73dcc/cuse/policy.py#L96-L101), [cuse/policy.py:174–224](https://github.com/cynkin/harness/blob/96ada83c4c08815283141036351808d831c73dcc/cuse/policy.py#L174-L224), [cuse/policy.py:243–265](https://github.com/cynkin/harness/blob/96ada83c4c08815283141036351808d831c73dcc/cuse/policy.py#L243-L265), [cuse/gate.py:2174–2188](https://github.com/cynkin/harness/blob/96ada83c4c08815283141036351808d831c73dcc/cuse/gate.py#L2174-L2188), [cuse/gate.py:2248–2276](https://github.com/cynkin/harness/blob/96ada83c4c08815283141036351808d831c73dcc/cuse/gate.py#L2248-L2276), [cuse/app/server.py:1693–1715](https://github.com/cynkin/harness/blob/96ada83c4c08815283141036351808d831c73dcc/cuse/app/server.py#L1693-L1715)
- Basis: structural
- Confidence: high
- Caveats: Credit is limited to the supported administrator-governed installation and effective OS authorization. Project contributor governance and one-time approvals do not supply this state.

## Recursion

The root and its separately scoped operational child sessions are identifiable. Children cannot open further task families through the same delegation port. Full recursive VSM closure is not established for a child.

## Variety and escalation

Run budgets, claim checks and cancellation address resource pressure and conflicts. The user can receive action approvals and intervene in live work. Fresh review supplies a complementary evidence path. Organization policy is independently authoritative over lower scopes.

## Evidence gaps

Static assessment of the immutable source tree. No live Windows run, model replay or independent semantic review was executed. The documented evidence establishes supported code paths; empirical effectiveness of conflict recovery, audit and retained-skill adoption remains unmeasured.
