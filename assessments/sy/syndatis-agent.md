---
harness_id: syndatis-agent
project_name: Syndatis Agent
repository: https://github.com/Syndatis/agent
review_ref: 258a32e96b351e3a31b040017a3584ef6841bb8486a0068b2479e32825fd0057
reviewed_at: 2026-12-08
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

# Syndatis Agent

## Review boundary

- System in focus: One self-hosted Syndatis server with its native project/task agents and supported workspace control and self-improvement modes.
- Purpose and identity: Execute and coordinate LLM-driven software/research work in user checkouts, and maintain the locally operated harness.
- Relevant environment: User projects, changing user needs, local files, model providers, external knowledge/tools, OS and operator.
- Standard-distribution boundary: Native server, core agents, workflow and persona registry, native plugins, workspace UI/API, supported self-improvement/reload. External model/CLI internals not credited.
- Credited operating / distribution surfaces: packages/core/src, packages/core/personas, packages/core/workflows, packages/server/src, native clients and documented server interfaces.
- Adjacent first-party surfaces excluded from ownership: Upstream contributors, release/CI, test fixtures, optional external knowledge engine internals and external coding CLIs' own organization.
- First-party operating / deployment modes considered: Native chat and persona delegation; orchestrator project work; parallel read-only delegation; coding/adversarial councils; direct operator/dashboard and coordinator controls; general/targeted self-improvement and operator deployment.
- Recursion level: Local harness organization across a bounded workspace and its task trees, including the native harness's capability maintenance; not the upstream OSS maintainer organization.
- Reviewed revision: 258a32e96b351e3a31b040017a3584ef6841bb8486a0068b2479e32825fd0057
- Observation date: 2026-12-08
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The server's ChatSession invokes a configured model with native tools, streaming results and persistent sessions. SessionManager constructs persona/child and workflow runs, installs coordinator/reflection and rule tools. Orchestrator persona chooses and judges child assignments; the subagent plugin runs parallel children read-only and returns reports. TODO assignment ownership constrains overlapping writes and releases abandoned work. The reviewer persona exposes a read-only adversarial workflow; separate coding-council review states consume actual files and return feedback to editing. Dashboard pause/resume records task tree state. Self-improvement runs native planning, implementation and reporting stages in the server source workspace; deployment is reserved to the user. Global/project standing rules are persisted and injected into later prompts. [README.md](https://github.com/Syndatis/agent/blob/258a32e96b351e3a31b040017a3584ef6841bb8486a0068b2479e32825fd0057/README.md); [packages/server/src/sessions/ChatSession.ts](https://github.com/Syndatis/agent/blob/258a32e96b351e3a31b040017a3584ef6841bb8486a0068b2479e32825fd0057/packages/server/src/sessions/ChatSession.ts); [packages/server/src/sessions/SessionManager.ts](https://github.com/Syndatis/agent/blob/258a32e96b351e3a31b040017a3584ef6841bb8486a0068b2479e32825fd0057/packages/server/src/sessions/SessionManager.ts); [packages/core/personas/orchestrator.json](https://github.com/Syndatis/agent/blob/258a32e96b351e3a31b040017a3584ef6841bb8486a0068b2479e32825fd0057/packages/core/personas/orchestrator.json); [packages/server/src/sessions/SelfImprovementSession.ts](https://github.com/Syndatis/agent/blob/258a32e96b351e3a31b040017a3584ef6841bb8486a0068b2479e32825fd0057/packages/server/src/sessions/SelfImprovementSession.ts).

## Operational model

Operational units are independently model-driven task/child sessions (coding, research, workflows). An orchestrator selects assignments, controls shared commitments and judges outcomes; native restrictions and queue mechanics enforce rather than own choices. A separate direct operator mode uses dashboard/coordination controls. Explicit read-only reviewer paths observe code beyond the producing agent's report. General self-improvement turns observed user/workflow friction into proposed changes to the local harness; the operator owns activation/deployment. Standing rules retain user authority.

## S1 — Operations

- State: A
- Function: Deliver code changes, investigations and workflow outputs for user goals.
- Disturbance / variety regulated: Task variation, code/environment observations, errors and tool feedback.
- Decisive decision or feedback right: Choose investigation, actions, edits and completion response from model observations.
- Decision owner: Native chat or operational persona model.
- Supporting / enforcement mechanisms: LLM executor, native tool/plugin registry, persistent chat, permission checks and cancellation.
- Closure path: ChatSession starts a turn, invokes executeStreaming with scoped tools, records results; child persona runs return finalize result to parent.
- Boundary reachability: SessionManager creates native chat and persona runs; subagent plugin invokes native runPersonaSubagent and returns results.
- Why this is / is not agent-owned: The model owns task choices; runtime tool restrictions do not choose the work.
- Evidence: [packages/server/src/sessions/ChatSession.ts 971-1115](https://github.com/Syndatis/agent/blob/258a32e96b351e3a31b040017a3584ef6841bb8486a0068b2479e32825fd0057/packages/server/src/sessions/ChatSession.ts#L971-L1115); [packages/core/src/agents/persona-subagent.ts](https://github.com/Syndatis/agent/blob/258a32e96b351e3a31b040017a3584ef6841bb8486a0068b2479e32825fd0057/packages/core/src/agents/persona-subagent.ts); [packages/core/src/plugins/builtin/subagents/index.ts](https://github.com/Syndatis/agent/blob/258a32e96b351e3a31b040017a3584ef6841bb8486a0068b2479e32825fd0057/packages/core/src/plugins/builtin/subagents/index.ts)
- Basis: explicit
- Confidence: high
- Caveats: A configured native connection is required; no actual model execution observed.

## S2 — Coordination

- State: A
- Function: Regulate interference among independent task workers sharing workspace and TODO scopes.
- Disturbance / variety regulated: Overlapping workspace edits, duplicated commitments and dependencies among concurrent assignments.
- Decisive decision or feedback right: Choose disjoint read-only parallel assignments versus serial writing, delegate scoped TODO work, revise assignments after reports.
- Decision owner: Orchestrator persona model.
- Supporting / enforcement mechanisms: run_subagents read-only restriction, assignment binding/release, shared TODO tree and hardware grants.
- Closure path: Orchestrator plans tree, chooses parallel independent reads or individually scoped runs; assignment binding constrains child work, child result and released status return; orchestrator re-delegates missing work.
- Boundary reachability: Bundled orchestrator has subagents and todo plugins; run_subagents calls native personas with readOnly=true; assignDelegate binds a TODO element.
- Why this is / is not agent-owned: The model chooses separation and assignment; fixed read-only and ownership checks enforce that decision. Hardware queue scheduling alone is not credited as agent ownership.
- Evidence: [packages/core/personas/orchestrator.txt](https://github.com/Syndatis/agent/blob/258a32e96b351e3a31b040017a3584ef6841bb8486a0068b2479e32825fd0057/packages/core/personas/orchestrator.txt); [packages/core/personas/orchestrator.json](https://github.com/Syndatis/agent/blob/258a32e96b351e3a31b040017a3584ef6841bb8486a0068b2479e32825fd0057/packages/core/personas/orchestrator.json); [packages/core/src/plugins/builtin/subagents/index.ts 272-387](https://github.com/Syndatis/agent/blob/258a32e96b351e3a31b040017a3584ef6841bb8486a0068b2479e32825fd0057/packages/core/src/plugins/builtin/subagents/index.ts#L272-L387); [packages/core/src/services/todo/host.ts 178-278](https://github.com/Syndatis/agent/blob/258a32e96b351e3a31b040017a3584ef6841bb8486a0068b2479e32825fd0057/packages/core/src/services/todo/host.ts#L178-L278); [docs/workspace-coordination.md](https://github.com/Syndatis/agent/blob/258a32e96b351e3a31b040017a3584ef6841bb8486a0068b2479e32825fd0057/docs/workspace-coordination.md)
- Basis: explicit
- Confidence: high
- Caveats: This is a supported orchestration mode, not a guarantee against arbitrary external writes.
- Distinct S1 units: Separate native coding/research persona runs and sessions with their own model calls.
- Inter-S1 disturbance: Concurrent writers can conflict in a shared checkout; competing assignments can alter each other's commitments.
- Attenuating coordination relation: Model chooses independent parallel read-only pieces, individually scoped edits and TODO ownership before dispatch.
- Feedback into subsequent S1 behaviour: Returned results and assignment release/status guide revised briefs and serial corrective work.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: Read-only parallelism and assignment binding are specifically tied to shared-workspace and work-ownership interference.

## S3 — Inside-and-now control

- State: A(P)
- Function: Regulate current workspace commitments and task-tree intervention.
- Disturbance / variety regulated: Incomplete or failed assignments, changed priorities, stalled tasks and conflicting current work.
- Decisive decision or feedback right: Judge returned reports, choose next assignments and completion; in direct control mode operator decides task pause/resume, launch, redirect and status changes.
- Decision owner: Orchestrator model in delegated task-tree mode; legitimate workspace operator in direct parent mode.
- Supporting / enforcement mechanisms: TODO tree, child reports, coordinator overview/task/session tools, dashboard pause/resume and status persistence.
- Closure path: Orchestrator plans, delegates, judges evidence, re-delegates or closes TODO. Operator sees workspace overview and task-tree status, authorizes pause/resume/steer or revised work, and native dashboard records interruption and restores context to resumed work.
- Boundary reachability: Shipped orchestrator persona is executable via native session; coordinator tools and TaskDashboard are installed in SessionManager and native UI.
- Why this is / is not agent-owned: Base mode gives model discretion over current task commitment and acceptance. Parent mode reserves workspace intervention decisions to operator; coordinator prompt explicitly restricts pause/resume.
- Evidence: [packages/core/personas/orchestrator.txt](https://github.com/Syndatis/agent/blob/258a32e96b351e3a31b040017a3584ef6841bb8486a0068b2479e32825fd0057/packages/core/personas/orchestrator.txt); [packages/core/personas/orchestrator.json](https://github.com/Syndatis/agent/blob/258a32e96b351e3a31b040017a3584ef6841bb8486a0068b2479e32825fd0057/packages/core/personas/orchestrator.json); [packages/server/src/services/coordinator-tools.ts](https://github.com/Syndatis/agent/blob/258a32e96b351e3a31b040017a3584ef6841bb8486a0068b2479e32825fd0057/packages/server/src/services/coordinator-tools.ts); [packages/server/src/services/TaskDashboard.ts 571-657](https://github.com/Syndatis/agent/blob/258a32e96b351e3a31b040017a3584ef6841bb8486a0068b2479e32825fd0057/packages/server/src/services/TaskDashboard.ts#L571-L657); [packages/server/src/sessions/SessionManager.ts](https://github.com/Syndatis/agent/blob/258a32e96b351e3a31b040017a3584ef6841bb8486a0068b2479e32825fd0057/packages/server/src/sessions/SessionManager.ts)
- Basis: explicit
- Confidence: medium
- Caveats: Autonomous mode is bounded to the delegated effort; no unrestricted daemon-wide authority claimed.
- Whole-system current view: Scoped task tree, worker assignments, status, report, live and paused session hierarchy; workspace dashboard aggregates the wider view.
- Current-control decision scope: Allocation, completion judgment, corrective work, stop/pause/resume and commitment status.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Orchestrator model | Goal or returned child result | Judge, re-delegate or close TODO | [packages/core/personas/orchestrator.txt](https://github.com/Syndatis/agent/blob/258a32e96b351e3a31b040017a3584ef6841bb8486a0068b2479e32825fd0057/packages/core/personas/orchestrator.txt) |
| Parent (`P`) | Workspace operator | Current task overview or stalled work | Decide pause/resume or send revised work; dashboard applies and returns recorded state | [packages/server/src/services/coordinator-tools.ts](https://github.com/Syndatis/agent/blob/258a32e96b351e3a31b040017a3584ef6841bb8486a0068b2479e32825fd0057/packages/server/src/services/coordinator-tools.ts); [packages/server/src/services/TaskDashboard.ts](https://github.com/Syndatis/agent/blob/258a32e96b351e3a31b040017a3584ef6841bb8486a0068b2479e32825fd0057/packages/server/src/services/TaskDashboard.ts) |

## S3* — Complementary audit

- State: A
- Function: Independent complementary code review of implementation claims with actionable findings returned to control.
- Disturbance / variety regulated: Producer omissions, plausible-but-false defects and unsupported completion claims.
- Decisive decision or feedback right: Separate reviewer judges findings from actual code/diffs and independent evidence; parent chooses corrective assignments.
- Decision owner: Reviewer persona and its adversarial lead/prover/skeptic model runs.
- Supporting / enforcement mechanisms: Read-only role/tool binding, fresh workflow histories, separate connections, debate cap and report return.
- Closure path: Orchestrator delegates a review of changed code; reviewer invokes adversarial workflow, inspects code, chooses angles, debates findings and returns surviving issues; orchestrator judges reports and re-delegates missing fixes.
- Boundary reachability: Shipped reviewer persona registers adversarial-review workflow; orchestrator allowedSubagents includes reviewer; native subagent finalization returns report.
- Why this is / is not agent-owned: Review judgment belongs to independently tasked models, not fixed test predicates or producer self-report.
- Evidence: [packages/core/personas/reviewer.json](https://github.com/Syndatis/agent/blob/258a32e96b351e3a31b040017a3584ef6841bb8486a0068b2479e32825fd0057/packages/core/personas/reviewer.json); [packages/core/personas/reviewer.txt](https://github.com/Syndatis/agent/blob/258a32e96b351e3a31b040017a3584ef6841bb8486a0068b2479e32825fd0057/packages/core/personas/reviewer.txt); [packages/core/workflows/adversarial-review.json](https://github.com/Syndatis/agent/blob/258a32e96b351e3a31b040017a3584ef6841bb8486a0068b2479e32825fd0057/packages/core/workflows/adversarial-review.json); [packages/core/personas/orchestrator.json](https://github.com/Syndatis/agent/blob/258a32e96b351e3a31b040017a3584ef6841bb8486a0068b2479e32825fd0057/packages/core/personas/orchestrator.json); [packages/core/personas/orchestrator.txt](https://github.com/Syndatis/agent/blob/258a32e96b351e3a31b040017a3584ef6841bb8486a0068b2479e32825fd0057/packages/core/personas/orchestrator.txt); [packages/core/src/plugins/builtin/subagents/index.ts](https://github.com/Syndatis/agent/blob/258a32e96b351e3a31b040017a3584ef6841bb8486a0068b2479e32825fd0057/packages/core/src/plugins/builtin/subagents/index.ts)
- Basis: explicit
- Confidence: high
- Caveats: Review is opt-in/selected by orchestrator, not guaranteed for every task; same underlying model may fill distinct roles, no empirical reliability claim.
- Claim being audited: A proposed implementation/diff is correct and meets its request.
- Ordinary reporting path: Implementer returns changed files, tests and completion through its assignment.
- Complementary access path: Separate review runs directly read source and modifications and check actual library contracts via web evidence.
- Independence boundary: Reviewer is distinct from producer, read-only role, independent review workflow with cleared histories and optional distinct connections; not ordinary producing turn.
- Who acts on findings: Orchestrator receives reviewer report and chooses additional corrective assignments or acceptance.

## S4 — Outside-and-then intelligence

- State: P
- Function: Adapt the locally operated harness's future capabilities to observed user/environment needs.
- Disturbance / variety regulated: Recurring friction in real user sessions, missing features/workflows/personas and unmet future capability needs.
- Decisive decision or feedback right: Decide whether candidate harness improvements become the deployed capability.
- Decision owner: Legitimate local operator; model stages formulate and implement adaptation candidates.
- Supporting / enforcement mechanisms: General/targeted self-improvement API, native plan/implementation/report stages, persistent stage checkpoint, source workspace and reload/restart checks.
- Closure path: General mode reviews recent sessions/knowledge and prioritizes missing capability; targeted mode accepts user goals. Model stages implement and report actual changes. Operator reviews result and chooses reload/restart; native build/typecheck gate activates changed server capability or leaves old listener running.
- Boundary reachability: Native SelfImprovementSession created by SessionManager; authenticated API and dashboard form are shipped; reload/restart are first-party operator actions.
- Why this is / is not agent-owned: Agents choose proposed changes but are explicitly forbidden to deploy/restart; final adaptation decision returning to live capability is parent-owned. No authorized autonomous activation constructor established.
- Evidence: [docs/server-self-improvement.md](https://github.com/Syndatis/agent/blob/258a32e96b351e3a31b040017a3584ef6841bb8486a0068b2479e32825fd0057/docs/server-self-improvement.md); [packages/server/src/services/self-improvement.ts](https://github.com/Syndatis/agent/blob/258a32e96b351e3a31b040017a3584ef6841bb8486a0068b2479e32825fd0057/packages/server/src/services/self-improvement.ts); [packages/server/src/sessions/SelfImprovementSession.ts](https://github.com/Syndatis/agent/blob/258a32e96b351e3a31b040017a3584ef6841bb8486a0068b2479e32825fd0057/packages/server/src/sessions/SelfImprovementSession.ts); [packages/server/src/sessions/SessionManager.ts 1649-1667](https://github.com/Syndatis/agent/blob/258a32e96b351e3a31b040017a3584ef6841bb8486a0068b2479e32825fd0057/packages/server/src/sessions/SessionManager.ts#L1649-L1667)
- Basis: explicit
- Confidence: medium
- Caveats: P is bounded to locally operated source installation with reload/restart prerequisites. No claim that candidate changes are always deployed or that generic project research is S4.
- External distinction: User/environment demands and observed friction from actual use of the harness, as opposed to current work allocation alone.
- Future / prospective distinction: Prioritized missing features, workflows and personas intended for subsequent harness operation.
- Adaptation option generated: Native planning stage produces bounded implementation plan and later stage report/diff.
- Path back into current capability / S3: Parent deploys accepted changes via native reload/restart checks; resulting runtime handles future work under revised capabilities.

## S5 — Policy and identity

- State: P
- Function: Set and revise binding standing rules across the user's harness/project scope.
- Disturbance / variety regulated: Conflict or change in enduring user constraints and permitted conduct beyond a single task.
- Decisive decision or feedback right: User decides add, modify or remove persistent global/project instructions; agent transcribes only on request.
- Decision owner: Legitimate local user/parent authority.
- Supporting / enforcement mechanisms: global_rule_set/project_rule_set, rule list tools, RulesStore and appendRules, prompt precedence.
- Closure path: User issues binding standing-policy decision in chat; rule tool stores versioned-by-time instruction under global/project scope; subsequent turns append it to system prompt ahead of repository rules.
- Boundary reachability: SessionManager installs rule tools in native chats; ChatSession recomputes rules through appendRules at turn boundary.
- Why this is / is not agent-owned: Rule setters explicitly require user request; model is transport, not ultimate policy authority. No independent autonomous policy owner mode supplied.
- Evidence: [packages/core/src/plugins/builtin/rules/index.ts](https://github.com/Syndatis/agent/blob/258a32e96b351e3a31b040017a3584ef6841bb8486a0068b2479e32825fd0057/packages/core/src/plugins/builtin/rules/index.ts); [packages/core/src/services/rules.ts](https://github.com/Syndatis/agent/blob/258a32e96b351e3a31b040017a3584ef6841bb8486a0068b2479e32825fd0057/packages/core/src/services/rules.ts); [packages/server/src/sessions/SessionManager.ts 389-395](https://github.com/Syndatis/agent/blob/258a32e96b351e3a31b040017a3584ef6841bb8486a0068b2479e32825fd0057/packages/server/src/sessions/SessionManager.ts#L389-L395); [packages/server/src/sessions/ChatSession.ts 1246-1298](https://github.com/Syndatis/agent/blob/258a32e96b351e3a31b040017a3584ef6841bb8486a0068b2479e32825fd0057/packages/server/src/sessions/ChatSession.ts#L1246-L1298)
- Basis: explicit
- Confidence: high
- Caveats: Prompt constraints, not proof of infallible enforcement. Local user authority only; upstream OSS governance excluded.
- Identity / ultimate-policy issue: Which standing global/project obligations govern the harness across future sessions, including changes to enduring conduct constraints.
- Ultimate authority in each claimed mode: User explicitly chooses standing rules; tool instructions prohibit autonomous changes.
- Return-to-operation path: Persisted rule is incorporated in subsequent system prompt, governing subsequent native operational decisions.

## Recursion

Task/child model sessions are operational units within the local harness. Orchestrator may supervise one delegated tree while the operator's dashboard and standing rules cover the workspace. Self-improvement adapts the local harness, not an external upstream organization.

## Variety and escalation

Parallel read-only work and TODO ownership constrain inter-worker disturbance; report-based judgment and parent pause/resume regulate current commitments. Reviewer investigates complementary evidence. Prospective maintenance candidates and standing policies return through parent-owned deployment/rule mechanisms.

## Evidence gaps

Pinned static source inspection only. No live models, independent external review, deployed reload experiment or behavior measurement. Optional provider/knowledge/MCP internals and external maintainers excluded. Self-improvement deployment remains explicitly parent-owned; S3* is supported, not universal.
