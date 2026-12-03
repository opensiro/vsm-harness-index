---
harness_id: matthew-jiang-rho
project_name: Matthew Jiang Rho
repository: https://github.com/matthewyjiang/rho
review_ref: 2a1b74fb86b53964081334b12c9abe8eb4d60881
reviewed_at: 2026-12-03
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

# Matthew Jiang Rho

## Review boundary

- System in focus: Rho's distributed coding-session runtime, at the recursion of one goal and its agent-run worker sessions; not the upstream project organization.
- Purpose and identity: Execute repository changes and turn a bounded user goal into completed pull requests.
- Relevant environment: User mandate, repositories, GitHub review/check state, local filesystem and model/tool providers.
- Standard-distribution boundary: Shipped Rust CLI and daemon, built-in agent catalogue and skills, session/subagent tools, permission modes and operator clients. Native Rho agents suffice for credited paths.
- Credited operating / distribution surfaces: Default/worker, lead and reviewer agents, daemon sessions, PR watchers, built-in /init onboarding and TUI job supervision.
- Adjacent first-party surfaces excluded from ownership: Contributor instructions, project CI, release processes and tests as organizational actors; external Claude/Antigravity models are not independent ownership evidence.
- First-party operating / deployment modes considered: Native coding and reviewer delegation; daemon-backed TUI lead with idle-wake turns; attended operator supervision. Headless/ACP modes do not necessarily supply lead's wake/watch path.
- Recursion level: A user-bounded goal across repository work units, not all daemon users or all unrelated jobs.
- Reviewed revision: 2a1b74fb86b53964081334b12c9abe8eb4d60881
- Observation date: 2026-12-03
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Rust CLI and daemon manage saved sessions, tool calls, background agents, permissions and worktrees. Native built-in role definitions are embedded by the agent catalogue ([crates/rho/src/agent/catalog.rs L54-L69](https://github.com/matthewyjiang/rho/blob/2a1b74fb86b53964081334b12c9abe8eb4d60881/crates/rho/src/agent/catalog.rs#L54-L69)). The daemon retains job state, routes completion/question notices and supports PR watches ([docs/daemon.md L49-L67](https://github.com/matthewyjiang/rho/blob/2a1b74fb86b53964081334b12c9abe8eb4d60881/docs/daemon.md#L49-L67); [docs/daemon.md L129-L139](https://github.com/matthewyjiang/rho/blob/2a1b74fb86b53964081334b12c9abe8eb4d60881/docs/daemon.md#L129-L139); [docs/daemon.md L165-L179](https://github.com/matthewyjiang/rho/blob/2a1b74fb86b53964081334b12c9abe8eb4d60881/docs/daemon.md#L165-L179)). Provider selection and optional external runtimes do not themselves establish control ownership. Built-in skills and instructions inform model behaviour.

## Operational model

Independent repository-change workers are S1 units under a lead goal. The lead plans dependencies and scopes, reads state, assigns work and follows up; it does not implement changes. The user retains goal, scope and non-delegated authority. Separate native reviewer delegation supplies complementary inspection, and operator supervision provides a distinct current-control mode. [crates/rho/src/builtin_agents/lead.md L7-L17](https://github.com/matthewyjiang/rho/blob/2a1b74fb86b53964081334b12c9abe8eb4d60881/crates/rho/src/builtin_agents/lead.md#L7-L17); [crates/rho/src/builtin_agents/lead.md L39-L84](https://github.com/matthewyjiang/rho/blob/2a1b74fb86b53964081334b12c9abe8eb4d60881/crates/rho/src/builtin_agents/lead.md#L39-L84); [docs/subagents.md L86-L96](https://github.com/matthewyjiang/rho/blob/2a1b74fb86b53964081334b12c9abe8eb4d60881/docs/subagents.md#L86-L96); [docs/subagents.md L158-L168](https://github.com/matthewyjiang/rho/blob/2a1b74fb86b53964081334b12c9abe8eb4d60881/docs/subagents.md#L158-L168).

## S1 — Operations

- State: A
- Function: Implement repository changes and research with executable tools.
- Disturbance / variety regulated: Task-specific code, tests, provider/tool results and failures.
- Decisive decision or feedback right: Worker selects actions and completes delegated work within its mandate.
- Decision owner: Native model-driven default or worker session.
- Supporting / enforcement mechanisms: Tool registry, permissions, worktrees, saved session state.
- Closure path: Worker acts, inspects results, corrects work and returns its completion to the parent; lead workers deliver reviewable PRs.
- Boundary reachability: Built-in default and worker shipped in agent catalogue; native session/subagent launch supported.
- Why this is / is not agent-owned: Model chooses implementation and response to tool results; runtime executes and constrains.
- Evidence: [crates/rho/src/builtin_agents/default.md L1-L4](https://github.com/matthewyjiang/rho/blob/2a1b74fb86b53964081334b12c9abe8eb4d60881/crates/rho/src/builtin_agents/default.md#L1-L4); [crates/rho/src/builtin_agents/worker.md L1-L14](https://github.com/matthewyjiang/rho/blob/2a1b74fb86b53964081334b12c9abe8eb4d60881/crates/rho/src/builtin_agents/worker.md#L1-L14); [crates/rho/src/builtin_agents/lead.md L65-L84](https://github.com/matthewyjiang/rho/blob/2a1b74fb86b53964081334b12c9abe8eb4d60881/crates/rho/src/builtin_agents/lead.md#L65-L84); [docs/subagents.md L144-L162](https://github.com/matthewyjiang/rho/blob/2a1b74fb86b53964081334b12c9abe8eb4d60881/docs/subagents.md#L144-L162).
- Basis: structural
- Confidence: Medium
- Caveats: Frozen source inspection; no live provider run.

## S2 — Coordination

- State: A
- Function: Attenuate conflicting scopes and dependencies across concurrent PR workers.
- Disturbance / variety regulated: Overlapping changes, dependent PRs, integration conflicts and shared repository ownership.
- Decisive decision or feedback right: Lead decides compatible work scopes and dependency-aware launch order; returns conflict follow-ups to the relevant worker.
- Decision owner: Built-in lead agent within goal mandate.
- Supporting / enforcement mechanisms: One worktree per worker, scoped prompts, daemon completion and PR-change notifications.
- Closure path: Lead scopes work, starts independent PRs concurrently, observes conflict or review feedback, prompts the owning worker, and checks resulting PR state.
- Boundary reachability: Built-in lead in daemon-backed TUI with idle-wake, sessions new/prompt and PR tools.
- Distinct S1 units: Separate worker sessions producing individual PRs in the same or different repositories.
- Inter-S1 disturbance: Concurrent overlapping edits and dependencies between PRs; a merge conflict can require correction of one worker's output.
- Attenuating coordination relation: Explicit ownership of changes in each worker prompt, dependency-aware concurrency and conflict-specific corrective prompts to the existing owner.
- Feedback into subsequent S1 behaviour: Worker receives revised scope or conflict/failing-check follow-up and revises its PR; lead sees completion and PR changes.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The shipped lead instructions explicitly address other workers' ownership, dependencies and integration conflicts, not just message delivery.
- Why this is / is not agent-owned: Lead model decides decomposition and corrective coordination; worktrees are supporting isolation, not the decisive owner.
- Evidence: [crates/rho/src/builtin_agents/lead.md L61-L84](https://github.com/matthewyjiang/rho/blob/2a1b74fb86b53964081334b12c9abe8eb4d60881/crates/rho/src/builtin_agents/lead.md#L61-L84); [crates/rho/src/builtin_agents/lead.md L99-L107](https://github.com/matthewyjiang/rho/blob/2a1b74fb86b53964081334b12c9abe8eb4d60881/crates/rho/src/builtin_agents/lead.md#L99-L107); [docs/daemon.md L129-L139](https://github.com/matthewyjiang/rho/blob/2a1b74fb86b53964081334b12c9abe8eb4d60881/docs/daemon.md#L129-L139); [docs/daemon.md L165-L179](https://github.com/matthewyjiang/rho/blob/2a1b74fb86b53964081334b12c9abe8eb4d60881/docs/daemon.md#L165-L179).
- Basis: structural
- Confidence: Medium
- Caveats: Frozen source inspection; no live provider run.

## S3 — Current control

- State: A(P)
- Function: Regulate progress and allocation of current goal-wide work.
- Disturbance / variety regulated: Blocked workers, failed checks, queued work, incomplete PRs and decisions within current mandate.
- Decisive decision or feedback right: Lead chooses start, answer, prompt, merge (if authorized), or escalation. In operator-controlled mode the user selects actions on the goal's jobs.
- Decision owner: Lead agent for delegated current control; user/operator for attended portfolio intervention.
- Supporting / enforcement mechanisms: Brief and PR list, todo, session list/read/wait, PR watcher, job dashboard, shared concurrency budget.
- Closure path: Lead reads current portfolio, acts on workers, updates brief and receives new state. Operator can send messages, answer or cancel current jobs and observe their states.
- Boundary reachability: Native lead startup with TUI idle-wake and sessions tools; operator job controls in daemon-backed TUI.
- Whole-system current view: Goal-wide brief records PRs and decisions; lead reads workers and PRs on each relevant turn. Operator view includes all daemon jobs, hence the goal's subset.
- Current-control decision scope: Goal's worker allocation, remediation and PR completion within delegated scope; operator interventions across active goal jobs.
- Why this is / is not agent-owned: Lead makes bounded discretionary decisions rather than merely executing a queue. Parent mode has actual operator interventions. Unrelated jobs and fixed concurrency limits are not counted as lead authority.
- Evidence: [crates/rho/src/builtin_agents/lead.md L39-L59](https://github.com/matthewyjiang/rho/blob/2a1b74fb86b53964081334b12c9abe8eb4d60881/crates/rho/src/builtin_agents/lead.md#L39-L59); [crates/rho/src/builtin_agents/lead.md L61-L107](https://github.com/matthewyjiang/rho/blob/2a1b74fb86b53964081334b12c9abe8eb4d60881/crates/rho/src/builtin_agents/lead.md#L61-L107); [docs/daemon.md L27-L35](https://github.com/matthewyjiang/rho/blob/2a1b74fb86b53964081334b12c9abe8eb4d60881/docs/daemon.md#L27-L35); [docs/daemon.md L49-L67](https://github.com/matthewyjiang/rho/blob/2a1b74fb86b53964081334b12c9abe8eb4d60881/docs/daemon.md#L49-L67); [docs/daemon.md L129-L139](https://github.com/matthewyjiang/rho/blob/2a1b74fb86b53964081334b12c9abe8eb4d60881/docs/daemon.md#L129-L139).
- Basis: structural
- Confidence: Medium
- Caveats: Frozen source inspection; no live provider run.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Lead agent | Worker or PR change | Inspect portfolio, decide intervention, prompt/start/merge, update brief and reobserve | [crates/rho/src/builtin_agents/lead.md L99-L107](https://github.com/matthewyjiang/rho/blob/2a1b74fb86b53964081334b12c9abe8eb4d60881/crates/rho/src/builtin_agents/lead.md#L99-L107) |
| Parent (`P`) | Attended user/operator | Current job state or input request | Send message, answer, cancel; job state reflects intervention | [docs/daemon.md L27-L35](https://github.com/matthewyjiang/rho/blob/2a1b74fb86b53964081334b12c9abe8eb4d60881/docs/daemon.md#L27-L35); [docs/daemon.md L49-L67](https://github.com/matthewyjiang/rho/blob/2a1b74fb86b53964081334b12c9abe8eb4d60881/docs/daemon.md#L49-L67) |

## S3* — Audit

- State: A
- Function: Independent complementary inspection of substantive code changes.
- Disturbance / variety regulated: Defects, regressions, missing tests and inaccurate implementation claims.
- Decisive decision or feedback right: Separate reviewer selects evidence and evaluates findings; parent decides remediation.
- Decision owner: Native reviewer subagent, distinct from implementing agent.
- Supporting / enforcement mechanisms: Separate role and context, read tools, optional verification commands, returned result; permissions may restrict shell.
- Closure path: Reviewer examines actual changes and surrounding code, verifies suspected defects, returns findings verbatim to spawning agent, which fixes them.
- Boundary reachability: Reviewer is built in and selectable through native delegation; completion automatically reaches parent at safe boundaries.
- Claim being audited: Correctness, security, performance and maintainability of substantial changes.
- Ordinary reporting path: Worker summarizes changes, failures and completion to parent.
- Complementary access path: Reviewer independently reads files/git diff and can run narrow tests rather than trust worker report.
- Independence boundary: Separate subagent role/context, no implementation authority by instruction; not necessarily a separate provider and no hard read-only guarantee in permissive shell modes.
- Who acts on findings: Parent agent fixes or directs fixes and rechecks.
- Why this is / is not agent-owned: Reviewer exercises model-based judgment and parent receives actionable findings; not a deterministic check.
- Evidence: [crates/rho/src/builtin_agents/reviewer.md L7-L28](https://github.com/matthewyjiang/rho/blob/2a1b74fb86b53964081334b12c9abe8eb4d60881/crates/rho/src/builtin_agents/reviewer.md#L7-L28); [crates/rho/src/builtin_agents/reviewer.md L30-L51](https://github.com/matthewyjiang/rho/blob/2a1b74fb86b53964081334b12c9abe8eb4d60881/crates/rho/src/builtin_agents/reviewer.md#L30-L51); [crates/rho/src/builtin_agents/worker.md L12-L14](https://github.com/matthewyjiang/rho/blob/2a1b74fb86b53964081334b12c9abe8eb4d60881/crates/rho/src/builtin_agents/worker.md#L12-L14); [docs/subagents.md L158-L168](https://github.com/matthewyjiang/rho/blob/2a1b74fb86b53964081334b12c9abe8eb4d60881/docs/subagents.md#L158-L168).
- Basis: structural
- Confidence: Medium
- Caveats: Frozen source inspection; no live provider run.

## S4 — Intelligence

- State: —
- Function: External and prospective adaptation at goal-team recursion.
- Disturbance / variety regulated: Potential future changes in environment and operational capability.
- Decisive decision or feedback right: No established first-party prospective adaptation decision loop at this boundary.
- Decision owner: Not established.
- Supporting / enforcement mechanisms: Web/search tools, skills, PR watches, project instruction onboarding.
- Closure path: PR changes feed current remediation; /init surveys present repository conventions and writes instructions for later sessions, but no evidenced future-option comparison linked to current control.
- Why this is / is not agent-owned: Current goal planning, external event reactions and onboarding are not by themselves a future-oriented S4 loop.
- Evidence: [crates/rho/src/builtin_agents/lead.md L61-L107](https://github.com/matthewyjiang/rho/blob/2a1b74fb86b53964081334b12c9abe8eb4d60881/crates/rho/src/builtin_agents/lead.md#L61-L107); [docs/daemon.md L165-L179](https://github.com/matthewyjiang/rho/blob/2a1b74fb86b53964081334b12c9abe8eb4d60881/docs/daemon.md#L165-L179); [crates/rho/src/builtin_skills/rho-init/SKILL.md L7-L30](https://github.com/matthewyjiang/rho/blob/2a1b74fb86b53964081334b12c9abe8eb4d60881/crates/rho/src/builtin_skills/rho-init/SKILL.md#L7-L30); [crates/rho/src/commands/init_turn.rs L42-L81](https://github.com/matthewyjiang/rho/blob/2a1b74fb86b53964081334b12c9abe8eb4d60881/crates/rho/src/commands/init_turn.rs#L42-L81).
- Basis: structural
- Confidence: Medium
- Caveats: Frozen source inspection; no live provider run.

### Absence scope

- Surfaces inspected: Lead goal plan/PR monitoring, built-in skills including rho-init, instruction reload, daemon watches and tool access.
- Plausible first-party paths checked: External PR events, user-invoked instruction onboarding and general research/workflow capability.
- Why no material first-party path remains: These paths resolve present work or repository conventions; no shipped function-specific prospective option-development and return-to-current-capability loop established. Custom prompts/workflows are not credited merely for programmability.

## S5 — Policy

- State: P
- Function: Set and revise ultimate goal, allowed repositories and delegated decision rights.
- Disturbance / variety regulated: Unresolved mandate changes, scope extensions and irreversible or non-delegated decisions.
- Decisive decision or feedback right: User decides changes to goal or scope and retained policy authority; lead applies and records the result.
- Decision owner: Parent user at goal recursion.
- Supporting / enforcement mechanisms: Durable brief, questionnaire, decision log and scoped worker prompts.
- Closure path: Lead encounters a decision outside brief, asks user, receives answer, records changed goal/scope/authority and uses it to answer or direct workers; rereads user-edited brief on notification.
- Boundary reachability: Built-in lead explicitly initializes and maintains brief and escalates reserved decisions in attended mode.
- Identity / ultimate-policy issue: What done means, which repositories are in bounds, what the lead may decide and whether the goal itself changes.
- Ultimate authority in each claimed mode: Parent user; lead does not own goal-changing decisions.
- Return-to-operation path: Updated brief governs new worker prompts and lead answers/actions, with decision provenance.
- Why this is / is not agent-owned: The policy-level right is reserved to the user rather than inferred from generic approvals; ordinary worker questions and merge approvals alone are not S5 evidence.
- Evidence: [crates/rho/src/builtin_agents/lead.md L21-L59](https://github.com/matthewyjiang/rho/blob/2a1b74fb86b53964081334b12c9abe8eb4d60881/crates/rho/src/builtin_agents/lead.md#L21-L59); [crates/rho/src/builtin_agents/lead.md L69-L74](https://github.com/matthewyjiang/rho/blob/2a1b74fb86b53964081334b12c9abe8eb4d60881/crates/rho/src/builtin_agents/lead.md#L69-L74); [crates/rho/src/builtin_agents/lead.md L86-L107](https://github.com/matthewyjiang/rho/blob/2a1b74fb86b53964081334b12c9abe8eb4d60881/crates/rho/src/builtin_agents/lead.md#L86-L107); [docs/subagents.md L86-L92](https://github.com/matthewyjiang/rho/blob/2a1b74fb86b53964081334b12c9abe8eb4d60881/docs/subagents.md#L86-L92).
- Basis: structural
- Confidence: Medium
- Caveats: Frozen source inspection; no live provider run.

## Distributed OSS parent arrangement

The project maintainer organization is outside the runtime boundary. The runtime goal's parent is the user supplying the brief; upstream repository maintainers and CI supply environment constraints and evidence, not automatically VSM ownership.

## Self-hosted and non-human modes

Local daemon, native Rho model providers, TUI clients and headless tools are shipped. Lead's full automatic watch/notification loop requires a daemon and client accepting idle-wake turns. No autonomous replacement for the goal-setting user is established.

## Recursion

A goal spans separately scoped worker sessions; each worker may implement its own bounded task, but a full recursive VSM inside each worker is not inferred. The assessment stays at goal-team recursion.

## Variety and escalation

Worktree isolation, dependency-aware launch, conflict feedback, current-state review and permissions attenuate variety. Exceptional decisions outside the brief reach the user through the lead and questionnaire; returned choices alter the brief and subsequent work. Approval controls alone do not confer ultimate-policy ownership.

## Evidence gaps

Static inspection of the pinned distribution only. Model behaviour and reviewer independence in practice, lead's handling of complex cross-PR dependencies, permissions and daemon restart recovery are not live tested. Wake delivery depends on client mode and session notifications may be lost on daemon restart. No live evidence of S4 prospective adaptation was identified.
