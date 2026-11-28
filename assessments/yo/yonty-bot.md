---
harness_id: yonty-bot
project_name: Yonty Bot
repository: https://github.com/DwDestiny/yonty-bot
review_ref: b9192a20487e5b94ec9c20a2d39d93f9945fd6e6
reviewed_at: 2026-11-28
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

# Yonty Bot

## Review boundary

- System in focus: One self-hosted Yonty Bot instance coordinating project work across chat, project-manager sessions and assigned task agents.
- Purpose and identity: Convert chat requests into scoped project work, observe and verify outcomes, and return evidence and reserved decisions to the instance owner.
- Relevant environment: Feishu/Lark or WeCom, project repositories and worktrees, local Claude Code or a configured supported task backend, and the instance owner.
- Standard-distribution boundary: The bot bridge, task runner, scheduler, supplied role and rules templates, native result delivery, owner controls, and optional retrospective and update modes.
- Credited operating / distribution surfaces: Code-backed task start and resume, project board, task scopes and dependencies, separate review and acceptance modes, owner policy return, and prospective review or update paths.
- Adjacent first-party surfaces excluded from ownership: Claude Code's internal implementation, externally hosted chat and Git services, research cited in docs, and repository development and CI fixtures.
- First-party operating / deployment modes considered: Standard project mode with local task agents, the supplied optional independent acceptance and retrospective modes, operator control, and documented optional cloud execution where relevant.
- Recursion level: Installed bot instance and its project-agent teams; project managers govern current work within their project scopes.
- Reviewed revision: b9192a20487e5b94ec9c20a2d39d93f9945fd6e6
- Observation date: 2026-11-28
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The bridge authenticates input and runs coordinator or project-manager sessions. A registered plan and task brief can create a background task with a first-party worktree and engine adapter. The service receives structured results, applies queue and permission gates, reruns verification on the workspace and returns exceptions or results to the project manager. The same lead can resume after a correction or review.

## Operational model

The coordinator addresses user requests or routes them to a project. Lead sessions and separately assigned workers make task decisions in their scoped worktrees. A project manager reads project status and outcomes, controls live assignments, and sends draft results or reserved decisions upward to the owner.

## S1 — Operations

- State: A
- Function: Deliver scoped coding and check outcomes from chat through model-driven task sessions.
- Disturbance / variety regulated: Task requirements, implementation uncertainty, repository changes, verification failures and interruption.
- Decisive decision or feedback right: Choose plan details, tool actions and corrections within a task, and provide a result.
- Decision owner: The assigned lead or check agent owns task-level choices. A designated project-manager session and the coordinator own routing and delegation decisions.
- Supporting / enforcement mechanisms: Bridge, role templates, task runner, worktree creation, execution adapter, tool guards and verification gate.
- Closure path: Task feedback can restart the same agent with a new prompt, and event relay sends a report to the project manager and originating chat.
- Boundary reachability: The generated instance launches a supplied task role and runner. The Claude Code executable is a deployment dependency for the supported model loop.
- Why this is / is not agent-owned: Once the task and permissions are supplied, the installed service closes the work assignment, execution, feedback and reporting cycle. It does not require a developer to construct it.
- Evidence: [README.en.md](https://github.com/DwDestiny/yonty-bot/blob/b9192a20487e5b94ec9c20a2d39d93f9945fd6e6/README.en.md#L36-L50), [app/tasks.py](https://github.com/DwDestiny/yonty-bot/blob/b9192a20487e5b94ec9c20a2d39d93f9945fd6e6/app/tasks.py#L1944-L1979), [app/tasks.py](https://github.com/DwDestiny/yonty-bot/blob/b9192a20487e5b94ec9c20a2d39d93f9945fd6e6/app/tasks.py#L2057-L2087), [app/tasks.py](https://github.com/DwDestiny/yonty-bot/blob/b9192a20487e5b94ec9c20a2d39d93f9945fd6e6/app/tasks.py#L2106-L2156), [app/bridge.py](https://github.com/DwDestiny/yonty-bot/blob/b9192a20487e5b94ec9c20a2d39d93f9945fd6e6/app/bridge.py#L3194-L3229)
- Basis: structural
- Confidence: high
- Caveats: The review credits first-party task control and feedback around an external agent executable. Acceptance and merge authority are separate.

## S2 — Coordination

- State: A
- Function: Reduce overlap and premature starts across separately assigned agents working in the same project.
- Disturbance / variety regulated: Two agents can claim overlapping write scopes or need an upstream branch before implementation.
- Decisive decision or feedback right: Specify compatible task file scopes and dependencies, and revise those relations when a task starts too early or fails to settle.
- Decision owner: The project-manager agent authors task relationships and decides adjustments. The queue enforces and observes those choices.
- Supporting / enforcement mechanisms: Plan gate, exclusive file-scope overlap checks, dependency acceptance, planning board and typed task controls.
- Closure path: Conflict reasons appear in task state. The project manager can return a waiting worker to the queue with a revised dependency and a restart instruction. Accepted upstream work then releases it.
- Boundary reachability: The shipped project templates specify the coordination actions, and the bridge and scheduler consume them.
- Why this is / is not agent-owned: The actor can reason over real interference and change how work is divided or sequenced through supplied control. Fixed overlap enforcement is support.
- Evidence: [docs/tasks.md](https://github.com/DwDestiny/yonty-bot/blob/b9192a20487e5b94ec9c20a2d39d93f9945fd6e6/docs/tasks.md#L108-L127), [app/team.py](https://github.com/DwDestiny/yonty-bot/blob/b9192a20487e5b94ec9c20a2d39d93f9945fd6e6/app/team.py#L365-L399), [app/team.py](https://github.com/DwDestiny/yonty-bot/blob/b9192a20487e5b94ec9c20a2d39d93f9945fd6e6/app/team.py#L448-L484), [app/bridge.py](https://github.com/DwDestiny/yonty-bot/blob/b9192a20487e5b94ec9c20a2d39d93f9945fd6e6/app/bridge.py#L1998-L2023), [app/bridge.py](https://github.com/DwDestiny/yonty-bot/blob/b9192a20487e5b94ec9c20a2d39d93f9945fd6e6/app/bridge.py#L3068-L3089)
- Basis: structural
- Confidence: medium
- Caveats: Current versions default to one lead per version. Separately scoped workers, earlier plans and concurrent accepted scopes supply the inter-unit witness.
- Distinct S1 units: Project lead and separately assigned workers with distinct task sessions, scope declarations and branches.
- Inter-S1 disturbance: Overlapping file claims and changes made before an upstream branch has been accepted can interfere with ongoing work.
- Attenuating coordination relation: The manager declares file boundaries and dependencies. The service blocks detectable overlap or premature launch and supplies the cause for adjustment.
- Feedback into subsequent S1 behaviour: A dependency revision can place a waiting worker back in the queue with a corrective instruction, and accepted prerequisites release it to continue.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The adjustment acts on detected cross-job scope collisions or upstream work dependencies, with a native path that changes when and how the affected agent acts.

## S3 — Inside-and-now control

- State: A(P)
- Function: Current control over open project commitments and their operating disposition.
- Disturbance / variety regulated: A live task can stall, miss its defined outcome, require a different prerequisite or conflict with the owner's current priorities.
- Decisive decision or feedback right: Assess a board and result or exception, then hold, continue, cancel, rerun, or refuse a task's claimed settlement. The owner can independently stop or resume a project or directly intervene on visible tasks.
- Decision owner: The scoped project-manager agent in the ordinary mode. The authenticated instance owner in the parent intervention mode.
- Supporting / enforcement mechanisms: Board synthesis, role-scoped commands, task state, event relay, worker control and permission enforcement.
- Closure path: The chosen disposition updates scheduler admission or the live task's state. A resumed or redirected worker receives the return through its task inbox.
- Boundary reachability: The PM role is supplied and task events invoke its model turn with a project board. The owner has first-party status and control commands.
- Why this is / is not agent-owned: The PM chooses the disposition using reports and project context. The distinct parent path gives the authorized owner independent control, with the service enforcing each mode's chosen outcome.
- Evidence: [app/bridge.py](https://github.com/DwDestiny/yonty-bot/blob/b9192a20487e5b94ec9c20a2d39d93f9945fd6e6/app/bridge.py#L3194-L3229), [app/bridge.py](https://github.com/DwDestiny/yonty-bot/blob/b9192a20487e5b94ec9c20a2d39d93f9945fd6e6/app/bridge.py#L2945-L2983), [app/bridge.py](https://github.com/DwDestiny/yonty-bot/blob/b9192a20487e5b94ec9c20a2d39d93f9945fd6e6/app/bridge.py#L3014-L3033), [app/team.py](https://github.com/DwDestiny/yonty-bot/blob/b9192a20487e5b94ec9c20a2d39d93f9945fd6e6/app/team.py#L458-L486), [app/bridge.py](https://github.com/DwDestiny/yonty-bot/blob/b9192a20487e5b94ec9c20a2d39d93f9945fd6e6/app/bridge.py#L1183-L1199), [app/bridge.py](https://github.com/DwDestiny/yonty-bot/blob/b9192a20487e5b94ec9c20a2d39d93f9945fd6e6/app/bridge.py#L1391-L1434), [app/bridge.py](https://github.com/DwDestiny/yonty-bot/blob/b9192a20487e5b94ec9c20a2d39d93f9945fd6e6/app/bridge.py#L2840-L2856)
- Basis: structural
- Confidence: medium
- Caveats: The project manager's autonomous authority is project-scoped. Release and other reserved decisions remain with the owner.
- Whole-system current view: A project manager receives a project-scoped multi-task board and incoming outcomes. The owner can read running work, quota, holds and pending interventions across the running instance.
- Current-control decision scope: The project manager decides current dispositions such as hold, reject a claimed completion or rerun. The owner can pause or resume projects and cancel or steer visible work directly.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Project-manager agent | Project board plus completion, failure, question or stall event | A scoped disposition changes a commitment or causes its worker to resume with new instructions. | [PM relay](https://github.com/DwDestiny/yonty-bot/blob/b9192a20487e5b94ec9c20a2d39d93f9945fd6e6/app/bridge.py#L3194-L3229), [task disposition](https://github.com/DwDestiny/yonty-bot/blob/b9192a20487e5b94ec9c20a2d39d93f9945fd6e6/app/bridge.py#L3014-L3033) |
| Parent (`P`) | Authenticated instance owner | Owner inspects current task, hold and quota status | Owner stop, resume, steering or cancellation changes the affected operating work. | [owner status](https://github.com/DwDestiny/yonty-bot/blob/b9192a20487e5b94ec9c20a2d39d93f9945fd6e6/app/bridge.py#L1183-L1199), [owner project control](https://github.com/DwDestiny/yonty-bot/blob/b9192a20487e5b94ec9c20a2d39d93f9945fd6e6/app/bridge.py#L2840-L2856) |

## S3* — Complementary audit

- State: A
- Function: Independent complementary examination of code produced by the lead and its fit with the assigned version.
- Disturbance / variety regulated: A lead's completion statement or passing ordinary check can hide errors, missed requirements or regressions.
- Decisive decision or feedback right: Inspect the actual proposed diff in a fresh read-only reviewer session, judge mandatory findings, and return correction to the standing lead.
- Decision owner: The designated reviewer agent owns the audit judgment. The project manager directs any correction using the findings.
- Supporting / enforcement mechanisms: Separate role and branch review, gated dispatch, project-manager result relay, and task inbox. An optional independent acceptance writer also supplies tests before implementation.
- Closure path: Reviewer findings return to the PM. Mandatory fixes go back to the same lead, and a focused review can confirm their resolution.
- Boundary reachability: The standard version plan provides a distinct review role and forwards its result into the manager's task directives.
- Why this is / is not agent-owned: The reviewer checks evidence from the target branch directly and owns findings. The service rerun of the ordinary verify command is an additional deterministic path.
- Evidence: [app/roles/评审.md](https://github.com/DwDestiny/yonty-bot/blob/b9192a20487e5b94ec9c20a2d39d93f9945fd6e6/app/roles/评审.md#L1-L14), [docs/tasks.md](https://github.com/DwDestiny/yonty-bot/blob/b9192a20487e5b94ec9c20a2d39d93f9945fd6e6/docs/tasks.md#L124-L134), [app/bridge.py](https://github.com/DwDestiny/yonty-bot/blob/b9192a20487e5b94ec9c20a2d39d93f9945fd6e6/app/bridge.py#L3194-L3229), [app/tasks.py](https://github.com/DwDestiny/yonty-bot/blob/b9192a20487e5b94ec9c20a2d39d93f9945fd6e6/app/tasks.py#L1734-L1767), [app/tasks.py](https://github.com/DwDestiny/yonty-bot/blob/b9192a20487e5b94ec9c20a2d39d93f9945fd6e6/app/tasks.py#L2113-L2156)
- Basis: structural
- Confidence: high
- Caveats: Ad hoc jobs and failed or skipped optional acceptance may use simpler check paths. The credited audit is the shipped version review path.
- Claim being audited: The lead's claim that a version implements its brief correctly and can be accepted.
- Ordinary reporting path: Task completion and verification records relayed by the service.
- Complementary access path: Separate review asks the reviewer to inspect the branch against its target and verify substantive findings.
- Independence boundary: A fresh reviewer role has a distinct session and read-only tool limits. The worker that wrote the patch does not produce the review disposition.
- Who acts on findings: The project manager routes mandatory fixes to the original lead before accepting the version.

## S4 — Outside-and-then intelligence

- State: P
- Function: Prospective adaptation of later operational practice and runner capability under the instance owner.
- Disturbance / variety regulated: Work demand, rework patterns, tool environments, provider versions and task difficulty can alter the effectiveness of the current setup.
- Decisive decision or feedback right: Evaluate data-backed retrospective proposals or newly available runner versions and choose the bounded change to adopt for subsequent work.
- Decision owner: The authenticated owner determines adoption. The analysis agent proposes and the service checks or implements the authorized change.
- Supporting / enforcement mechanisms: Optional weekly analysis, owner delivery, private rule edit path, version monitors, compatibility tests and upgrade/rollback machinery.
- Closure path: An owner-approved practice change is written into instance rules used in future sessions. A requested qualifying upgrade changes the running version after its native gates pass.
- Boundary reachability: The installed bot offers owner-only retrospective and update routes, owner-private rules editing, and a first-party upgrade runner.
- Why this is / is not agent-owned: The shipped retrospective suggests and compares operational options but does not change the setup itself. A rule change or qualifying update is returned through the owner-controlled path. Routine auto patch installation supplies maintenance rather than autonomous prospective judgment.
- Evidence: [app/retro.py](https://github.com/DwDestiny/yonty-bot/blob/b9192a20487e5b94ec9c20a2d39d93f9945fd6e6/app/retro.py#L96-L114), [app/bridge.py](https://github.com/DwDestiny/yonty-bot/blob/b9192a20487e5b94ec9c20a2d39d93f9945fd6e6/app/bridge.py#L2785-L2819), [app/rules/base.md](https://github.com/DwDestiny/yonty-bot/blob/b9192a20487e5b94ec9c20a2d39d93f9945fd6e6/app/rules/base.md#L97-L104), [app/tasks.py](https://github.com/DwDestiny/yonty-bot/blob/b9192a20487e5b94ec9c20a2d39d93f9945fd6e6/app/tasks.py#L69-L87), [app/updates.py](https://github.com/DwDestiny/yonty-bot/blob/b9192a20487e5b94ec9c20a2d39d93f9945fd6e6/app/updates.py#L196-L221), [app/updates.py](https://github.com/DwDestiny/yonty-bot/blob/b9192a20487e5b94ec9c20a2d39d93f9945fd6e6/app/updates.py#L237-L258), [app/upgrade.py](https://github.com/DwDestiny/yonty-bot/blob/b9192a20487e5b94ec9c20a2d39d93f9945fd6e6/app/upgrade.py#L97-L152)
- Basis: structural
- Confidence: medium
- Caveats: Retrospectives are optional and source-visible. Human authorization for change is distinct from the report.
- External distinction: Changes in incoming requirements, task environments and available package or agent-runner releases.
- Future / prospective distinction: Which workflow changes reduce rework in the next period, or which changed runner capabilities should support future work.
- Adaptation option generated: The retrospective proposes bounded role, verification or work-practice changes with a next-period check. The updater surfaces external versions for owner adoption.
- Path back into current capability / S3: The owner returns a selected practice change through private rules editing or invokes the supported upgrade path. Later sessions receive the resulting rule or runtime.

## S5 — Policy and identity

- State: P
- Function: Set authoritative boundaries on delegated behavior and decide which classes of decisions require human authority.
- Disturbance / variety regulated: Changes in approval boundaries or project direction can exceed delegated project authority.
- Decisive decision or feedback right: Resolve a reserved question or change the standing rule for when the bot must seek owner permission.
- Decision owner: The instance owner, authenticated against the configured platform identity.
- Supporting / enforcement mechanisms: Role rules, escalation to the coordinator, owner-private permission for the rule file, run-time use of standing rules and service enforcement of hard boundaries.
- Closure path: A binding owner decision is returned in the conversation or persisted in the only permitted rules file, which governs subsequent sessions.
- Boundary reachability: The standard instance supplies owner-authenticated chat, reserved authority and rule-loading and editing paths.
- Why this is / is not agent-owned: Agent sessions can interpret and implement the decision inside authority. The owner controls ultimate policy, and hard runtime limits remain separately enforced.
- Evidence: [app/bridge.py](https://github.com/DwDestiny/yonty-bot/blob/b9192a20487e5b94ec9c20a2d39d93f9945fd6e6/app/bridge.py#L224-L227), [docs/architecture.md](https://github.com/DwDestiny/yonty-bot/blob/b9192a20487e5b94ec9c20a2d39d93f9945fd6e6/docs/architecture.md#L183-L203), [app/rules/base.md](https://github.com/DwDestiny/yonty-bot/blob/b9192a20487e5b94ec9c20a2d39d93f9945fd6e6/app/rules/base.md#L97-L110), [app/hooks/private_guard.py](https://github.com/DwDestiny/yonty-bot/blob/b9192a20487e5b94ec9c20a2d39d93f9945fd6e6/app/hooks/private_guard.py#L25-L39), [app/tasks.py](https://github.com/DwDestiny/yonty-bot/blob/b9192a20487e5b94ec9c20a2d39d93f9945fd6e6/app/tasks.py#L69-L87), [docs/guide.md](https://github.com/DwDestiny/yonty-bot/blob/b9192a20487e5b94ec9c20a2d39d93f9945fd6e6/docs/guide.md#L117-L122)
- Basis: structural
- Confidence: medium
- Caveats: The positive mode is limited to the operating policy of the installed bot. It does not assign ultimate authority to ordinary requesters.
- Identity / ultimate-policy issue: Which classes of decisions the bot may autonomously handle versus which must be referred to the owner, and who sets reserved direction.
- Ultimate authority in each claimed mode: The authenticated instance owner decides. Project-manager and coordinator sessions act within their delegated roles.
- Return-to-operation path: Owner-private decisions can update the standing rules. Session startup loads those rules, and the service continues to enforce its hard boundary.

## Recursion

Coordinator, project manager, lead, reviewer and independent check actors can be distinct Claude sessions. Their project hierarchy and service records define the assessed instance recursion. Provider internals and project governance external to the instance supply inputs and constraints.

## Variety and escalation

The service rejects unauthorized actions, holds conflicting scopes and waits on accepted dependencies. Failed verification triggers rework or a bounded failure. Blocking or reserved policy matters can reach the project manager or authenticated owner and return through their native control surfaces.

## Evidence gaps

Static source and first-party operating docs at the frozen ref. No real Feishu or WeCom session, Claude invocation, GitHub draft, or live upgrade was executed.
