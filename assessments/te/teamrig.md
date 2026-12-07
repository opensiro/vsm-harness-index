---
harness_id: teamrig
project_name: teamrig
repository: https://github.com/teamrig/teamrig
review_ref: b727f3b5bab06262b9f8553a2ff4c4de4b8ccb7e
reviewed_at: 2026-12-07
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: A
autonomy_s3: A(P)
autonomy_s3_star: A
autonomy_s4: A(P)
autonomy_s5: P
---

# teamrig

## Review boundary

- System in focus: One teamrig team with its registered lead, area sessions, shared task register and supported Claude Code plugin deployment.
- Purpose and identity: Sustain delivery of owner-selected software work through coordinated, accountable team sessions.
- Relevant environment: Project repositories, external demand and deadlines, provider usage limits, human owner and host.
- Standard-distribution boundary: teamrig CLI, first-party plugin skills, hooks, register, delivery and hiring procedures; Claude Code supplies the model loop.
- Credited operating / distribution surfaces: Installed team sessions, daily meeting, weekly plan, exact-artifact audit, hiring and rule-conflict procedures.
- Adjacent first-party surfaces excluded from ownership: Repository CI and maintainers' development activity; host/provider internals; other optional hosts not needed for the credited mode.
- First-party operating / deployment modes considered: Claude Code team installation with lead and reviewer roles; configured owner/lead hiring and burst policies.
- Recursion level: One team and its area sessions; parent team hierarchy considered only where explicit.
- Reviewed revision: b727f3b5bab06262b9f8553a2ff4c4de4b8ccb7e
- Observation date: 2026-12-07
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The CLI provides team/task registration, worktree and delivery commands; the plugin installs role-specific instructions for sessions and the lead. Sessions have stable identities, tasks and status; the lead can allocate work, plan and route owner decisions. [README.md](https://github.com/teamrig/teamrig/blob/b727f3b5bab06262b9f8553a2ff4c4de4b8ccb7e/README.md#L20-L68), [plugins/teamrig/skills/teamrig-guide/SKILL.md](https://github.com/teamrig/teamrig/blob/b727f3b5bab06262b9f8553a2ff4c4de4b8ccb7e/plugins/teamrig/skills/teamrig-guide/SKILL.md#L29-L86), [docs/guides/grow-the-team.md](https://github.com/teamrig/teamrig/blob/b727f3b5bab06262b9f8553a2ff4c4de4b8ccb7e/docs/guides/grow-the-team.md#L39-L48)

## Operational model

Independent area sessions own task execution and evidence, communicate breaking interfaces and use their own worktrees. The lead regulates the team's plan; separate security reviewer roles inspect artifacts; the owner retains defined commitments and policy decisions. [plugins/teamrig/skills/teamrig-guide/workflows.md](https://github.com/teamrig/teamrig/blob/b727f3b5bab06262b9f8553a2ff4c4de4b8ccb7e/plugins/teamrig/skills/teamrig-guide/workflows.md#L35-L89), [docs/guides/plan-the-week.md](https://github.com/teamrig/teamrig/blob/b727f3b5bab06262b9f8553a2ff4c4de4b8ccb7e/docs/guides/plan-the-week.md#L17-L70), [plugins/teamrig/skills/teamrig-guide/tasks.md](https://github.com/teamrig/teamrig/blob/b727f3b5bab06262b9f8553a2ff4c4de4b8ccb7e/plugins/teamrig/skills/teamrig-guide/tasks.md#L86-L105)

## S1 — Operations

- State: A
- Function: Execute owned software tasks and produce delivery proof.
- Disturbance / variety regulated: Changing source, task requirements, failures and validation outcomes.
- Decisive decision or feedback right: Select implementation, tests, recovery and delivery steps.
- Decision owner: Registered area model sessions.
- Supporting / enforcement mechanisms: First-party role instructions, task register, worktree and ship procedures.
- Closure path: Session follows task through implementation, validation, delivery and proof; results update its task.
- Boundary reachability: Plugin-backed team sessions are the documented normal deployment.
- Why this is / is not agent-owned: The model chooses substantive implementation and recovery, rather than a fixed script selecting it.
- Evidence: [plugins/teamrig/skills/teamrig-guide/SKILL.md](https://github.com/teamrig/teamrig/blob/b727f3b5bab06262b9f8553a2ff4c4de4b8ccb7e/plugins/teamrig/skills/teamrig-guide/SKILL.md#L29-L86), [plugins/teamrig/skills/teamrig-guide/workflows.md](https://github.com/teamrig/teamrig/blob/b727f3b5bab06262b9f8553a2ff4c4de4b8ccb7e/plugins/teamrig/skills/teamrig-guide/workflows.md#L73-L89), [docs/guides/grow-the-team.md](https://github.com/teamrig/teamrig/blob/b727f3b5bab06262b9f8553a2ff4c4de4b8ccb7e/docs/guides/grow-the-team.md#L39-L48)
- Caveats: Requires external Claude Code and provider.
- Basis: structural
- Confidence: medium

## S2 — Coordination

- State: A
- Function: Resolve interference between concurrently operating area sessions before breaking shared contracts or merging changes.
- Disturbance / variety regulated: A change to another area's API/table/file can break its work; concurrent edits can collide.
- Decisive decision or feedback right: Notify affected caller, negotiate compatibility/consent, and resolve or withhold the breaking change.
- Decision owner: Affected model sessions and their lead for conflicts.
- Supporting / enforcement mechanisms: Task waits, worktrees, caller-consent rule, retesting and host delivery lock.
- Closure path: Caller answer/leader resolution governs whether the change proceeds; conflicting edits are revised and retested before delivery.
- Boundary reachability: First-party workflow explicitly binds registered team sessions to the cross-area change process.
- Why this is / is not agent-owned: Agents choose the coordination resolution; locks and fixed refusal checks only support it.
- Evidence: [plugins/teamrig/skills/teamrig-guide/workflows.md](https://github.com/teamrig/teamrig/blob/b727f3b5bab06262b9f8553a2ff4c4de4b8ccb7e/plugins/teamrig/skills/teamrig-guide/workflows.md#L35-L62), [plugins/teamrig/skills/teamrig-guide/workflows.md](https://github.com/teamrig/teamrig/blob/b727f3b5bab06262b9f8553a2ff4c4de4b8ccb7e/plugins/teamrig/skills/teamrig-guide/workflows.md#L73-L89), [docs/guides/ship-from-many-sessions.md](https://github.com/teamrig/teamrig/blob/b727f3b5bab06262b9f8553a2ff4c4de4b8ccb7e/docs/guides/ship-from-many-sessions.md#L21-L78), [docs/guides/improve-itself.md](https://github.com/teamrig/teamrig/blob/b727f3b5bab06262b9f8553a2ff4c4de4b8ccb7e/docs/guides/improve-itself.md#L118-L133)
- Caveats: Not a claim that arbitrary external sessions obey the procedure.
- Basis: structural
- Confidence: medium

- Distinct S1 units: Registered area sessions with owned work.
- Inter-S1 disturbance: Breaking an interface consumed by another area and concurrent shared edits.
- Attenuating coordination relation: Cross-area notice, explicit caller consent or lead resolution, isolated worktrees and conflict retesting.
- Feedback into subsequent S1 behaviour: Consent or refusal determines whether the author changes or ships the interface; affected tests constrain the revision.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The workflow explicitly prevents an area's unilateral change from disrupting another area's operating contract.

## S3 — Inside-and-now control

- State: A(P)
- Function: Regulate the whole team's current commitments and shared usage allocation.
- Disturbance / variety regulated: Budget pressure, overdue tasks, goal drift and urgent owner requests.
- Decisive decision or feedback right: Reprioritize, size and reallocate planned work; authorize a team-wide rush or burst under the selected policy.
- Decision owner: Lead model for ordinary plan and lead-policy decisions; human owner for owner-policy bursts.
- Supporting / enforcement mechanisms: Whole-tree plan, budget and check reports, daily meeting decision cards, task and burst commands.
- Closure path: Lead adjusts task rank, weekly fit and allocations; approved burst changes current work eligibility and pacing.
- Boundary reachability: Shipped lead and daily-meeting skills and documented burst modes provide both decision paths.
- Why this is / is not agent-owned: The lead makes substantive current allocation decisions; the owner can separately decide current budget exceptions.
- Evidence: [docs/guides/plan-the-week.md](https://github.com/teamrig/teamrig/blob/b727f3b5bab06262b9f8553a2ff4c4de4b8ccb7e/docs/guides/plan-the-week.md#L17-L70), [docs/guides/plan-the-week.md](https://github.com/teamrig/teamrig/blob/b727f3b5bab06262b9f8553a2ff4c4de4b8ccb7e/docs/guides/plan-the-week.md#L146-L168), [plugins/teamrig/skills/daily-meeting/SKILL.md](https://github.com/teamrig/teamrig/blob/b727f3b5bab06262b9f8553a2ff4c4de4b8ccb7e/plugins/teamrig/skills/daily-meeting/SKILL.md#L23-L60), [plugins/teamrig/skills/daily-meeting/SKILL.md](https://github.com/teamrig/teamrig/blob/b727f3b5bab06262b9f8553a2ff4c4de4b8ccb7e/plugins/teamrig/skills/daily-meeting/SKILL.md#L130-L145)
- Caveats: Configured limits remain fixed enforcement, not agent discretion.
- Basis: structural
- Confidence: medium

- Whole-system current view: Plan --tree, shared account usage, task bands, goal slices, check findings and daily meeting cards.
- Current-control decision scope: Team lead changes weekly allocation, priority and commitments; owner-mode authorizes exceptional shared spending and focus.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Lead session | Weekly reset, plan drift or competing current tasks | Lead changes allocation, plan and task priority; subsequent starts follow it. | [docs/guides/plan-the-week.md](https://github.com/teamrig/teamrig/blob/b727f3b5bab06262b9f8553a2ff4c4de4b8ccb7e/docs/guides/plan-the-week.md#L17-L70) |
| Parent (`P`) | Human owner | Owner-policy deadline/surplus burst or rush | Approval returned to lead and recorded in start command; pacing and eligible work change. | [docs/guides/plan-the-week.md](https://github.com/teamrig/teamrig/blob/b727f3b5bab06262b9f8553a2ff4c4de4b8ccb7e/docs/guides/plan-the-week.md#L146-L168) |

## S3* — Complementary audit

- State: A
- Function: Independently inspect high-risk execution artifacts rather than relying on task author's report.
- Disturbance / variety regulated: Author can misstate contents or submit an unsafe hand step; reviewed bytes can subsequently change.
- Decisive decision or feedback right: Separate reviewer judges exact artifact or dry-run and records verdict or approval.
- Decision owner: Registered security reviewer session distinct from task owner/requester.
- Supporting / enforcement mechanisms: Artifact hash pin, reviewer identity, changed-file refusal and request/dry-run binding.
- Closure path: Owner card or privileged run is held until valid independent evidence; changed artifacts require renewed review and correction.
- Boundary reachability: First-party review role and CLI commands support exact-artifact inspection in the installed team.
- Why this is / is not agent-owned: Reviewer model evaluates substantive safety, not just a deterministic hash comparison.
- Evidence: [plugins/teamrig/skills/teamrig-guide/tasks.md](https://github.com/teamrig/teamrig/blob/b727f3b5bab06262b9f8553a2ff4c4de4b8ccb7e/plugins/teamrig/skills/teamrig-guide/tasks.md#L86-L105), [docs/guides/keep-it-safe.md](https://github.com/teamrig/teamrig/blob/b727f3b5bab06262b9f8553a2ff4c4de4b8ccb7e/docs/guides/keep-it-safe.md#L297-L329), [src/exec/review.ts](https://github.com/teamrig/teamrig/blob/b727f3b5bab06262b9f8553a2ff4c4de4b8ccb7e/src/exec/review.ts#L129-L194)
- Caveats: Narrow risk-triggered audit; role separation is organizational, not a hardened separate OS principal.
- Basis: structural
- Confidence: medium

- Claim being audited: Task author's proposed hand step or privileged execution is safe and matches the stated operation.
- Ordinary reporting path: Task owner's card or execution request.
- Complementary access path: Independent reviewer reads actual file or dry-run evidence and binds verdict to exact bytes/request.
- Independence boundary: Reviewer cannot be task owner; self-request approval requires owner.
- Who acts on findings: Execution/card gate rejects absent or stale review; author revises and seeks fresh verdict, owner/lead receives review.

## S4 — Outside-and-then intelligence

- State: A(P)
- Function: Adapt future team capacity by forecasting dated demand and externally constrained provider capacity, choosing a new roster where needed.
- Disturbance / variety regulated: Forthcoming delivery deadlines exceed area pace, while external provider account budget and host capacity constrain options.
- Decisive decision or feedback right: Decide whether and how to add, retain or retire a worker for future capacity; choose job/model/effort.
- Decision owner: Lead under lead/automatic hiring policy; owner under owner policy.
- Supporting / enforcement mechanisms: Scale-out forecast, spare check, hiring preview and configured approval policy, review day and retire procedure.
- Closure path: Approved hire writes roster, assigns work and opens new session; later review can renew or retire capability.
- Boundary reachability: First-party hire skill and CLI implement both configured modes in the supported team.
- Why this is / is not agent-owned: The model chooses future staffing scope and retention; separate owner policy reserves the hire decision.
- Evidence: [docs/guides/plan-the-week.md](https://github.com/teamrig/teamrig/blob/b727f3b5bab06262b9f8553a2ff4c4de4b8ccb7e/docs/guides/plan-the-week.md#L17-L41), [docs/guides/plan-the-week.md](https://github.com/teamrig/teamrig/blob/b727f3b5bab06262b9f8553a2ff4c4de4b8ccb7e/docs/guides/plan-the-week.md#L146-L168), [docs/guides/grow-the-team.md](https://github.com/teamrig/teamrig/blob/b727f3b5bab06262b9f8553a2ff4c4de4b8ccb7e/docs/guides/grow-the-team.md#L80-L109), [plugins/teamrig/skills/hire/SKILL.md](https://github.com/teamrig/teamrig/blob/b727f3b5bab06262b9f8553a2ff4c4de4b8ccb7e/plugins/teamrig/skills/hire/SKILL.md#L15-L56), [src/hiring/scale-out.ts](https://github.com/teamrig/teamrig/blob/b727f3b5bab06262b9f8553a2ff4c4de4b8ccb7e/src/hiring/scale-out.ts#L194-L229), [src/cli/commands/hire.ts](https://github.com/teamrig/teamrig/blob/b727f3b5bab06262b9f8553a2ff4c4de4b8ccb7e/src/cli/commands/hire.ts#L191-L259)
- Caveats: Credit restricted to forecast-driven capability changes, not routine task reassignment or broad autonomous strategy.
- Basis: structural
- Confidence: medium

- External distinction: Dated owner/customer work commitments and provider account usage constraints, with available host capacity.
- Future / prospective distinction: Forecast completion at measured area pace before future due dates and estimate week's spare capacity.
- Adaptation option generated: Add a new worker with selected job/model/effort, reuse existing capacity instead, or retain/retire at review.
- Path back into current capability / S3: Hire --yes writes roster; lead assigns work and opens session; review or retirement changes later team capacity.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Lead model | SCALE-OUT and lead/automatic policy | Chooses and commits hire, gives work, opens session, revisits at review. | [plugins/teamrig/skills/hire/SKILL.md](https://github.com/teamrig/teamrig/blob/b727f3b5bab06262b9f8553a2ff4c4de4b8ccb7e/plugins/teamrig/skills/hire/SKILL.md#L15-L56) |
| Parent (`P`) | Human owner | Forecasted shortfall with owner hiring policy | Owner approves specific preview; lead records approver and commits roster change. | [plugins/teamrig/skills/hire/SKILL.md](https://github.com/teamrig/teamrig/blob/b727f3b5bab06262b9f8553a2ff4c4de4b8ccb7e/plugins/teamrig/skills/hire/SKILL.md#L28-L40) |

## S5 — Policy and identity

- State: P
- Function: Resolve conflicts between local instructions and governing team rules, including reserved exceptions and loosening.
- Disturbance / variety regulated: Local policy may contradict core team rules and alter governing constraints.
- Decisive decision or feedback right: Choose which rule prevails, whether to remove/rewrite it or retain an exception; authorize loosening reserved rules.
- Decision owner: Human owner.
- Supporting / enforcement mechanisms: Rule scan, lead semantic judgment, ruleConflicts config, rule pack and refresh.
- Closure path: Lead records owner-selected exception, rescans and sessions receive governing rule on start/refresh.
- Boundary reachability: First-party rule-conflict workflow is part of team setup and later owner requests.
- Why this is / is not agent-owned: Lead identifies and proposes changes but cannot decide reserved policy precedence or loosening independently.
- Evidence: [docs/guides/improve-itself.md](https://github.com/teamrig/teamrig/blob/b727f3b5bab06262b9f8553a2ff4c4de4b8ccb7e/docs/guides/improve-itself.md#L135-L179), [docs/guides/improve-itself.md](https://github.com/teamrig/teamrig/blob/b727f3b5bab06262b9f8553a2ff4c4de4b8ccb7e/docs/guides/improve-itself.md#L190-L220), [src/config/owner-gated.ts](https://github.com/teamrig/teamrig/blob/b727f3b5bab06262b9f8553a2ff4c4de4b8ccb7e/src/config/owner-gated.ts#L1-L43)
- Caveats: Policy authority applies to this team, not the upstream project.
- Basis: structural
- Confidence: medium

- Identity / ultimate-policy issue: Which core team constraints govern when local instructions conflict, including permission and safety rule precedence.
- Ultimate authority in each claimed mode: Human owner decides policy exception or rewrite; lead's ordinary maintenance is subordinate.
- Return-to-operation path: Recorded ruleConflicts and revised rules enter session context on next start/refresh.

## Recursion

Registered team hierarchy and area sessions provide nested operating structure; no independent viability proof for every area claimed.

## Variety and escalation

Cross-area contract consent, task waits, delivery locks, weekly plan and escalation to owner regulate distinct disturbances; guard enforcement is not itself agent ownership.

## Evidence gaps

Static pinned source only. No live team or provider execution, independent semantic audit, or measured effectiveness claimed. Mode-specific claims require configured roles and policy; reviewer independence is organizational rather than OS isolation.
