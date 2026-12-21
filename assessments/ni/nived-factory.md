---
harness_id: nived-factory
project_name: Nived Factory
repository: https://github.com/shashanihumanth/nived-factory
review_ref: a303a7aead25d350d8e802e184337d227a53a80b
reviewed_at: 2026-12-21
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: A
autonomy_s3: A
autonomy_s3_star: —
autonomy_s4: ?
autonomy_s5: —
---

# Nived Factory

## Review boundary

- System in focus: Installed Nived Factory preset in a compatible DeepSeek Harness web profile, including shipped skill orchestration.
- Purpose and identity: Deliver software changes from user request or spec through controlled Git worktree, review and integration.
- Relevant environment: User, target repositories, tickets, Git provider, CI, language tools and DSH host.
- Standard-distribution boundary: Factory plugin, installed Standard-derived runtime configuration, shipped skills and first-party pipeline prompt hooks; host runtime supplied as dependency.
- Credited operating / distribution surfaces: src/preset installs Factory-specific plugins, src/pipeline injects delivery and skill rules; supported /implement-spec, ordinary delivery and planning.
- Adjacent first-party surfaces excluded from ownership: Factory project's own build/release CI and plugin development process are not assessed operations.
- First-party operating / deployment modes considered: Ordinary delivery, planning-only stop, spec/ticket build, optional UI design and review; no unsupported headless preset.
- Recursion level: One target project/spec delivery program; ticket workers execute separated outcomes in distinct branches.
- Reviewed revision: a303a7aead25d350d8e802e184337d227a53a80b
- Observation date: 2026-12-21
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The plugin clones and adapts DSH Standard rows, adds scoped skill filesystem, delivery prompt, skill reminder, screenshot and design tools. pipeline hook attaches skill-specific operational rules. The /implement-spec path defines worker worktrees, task readiness, integration branch, separate merger and CI barriers; the main agent owns spec comments and final integration. [src/preset.ts](https://github.com/shashanihumanth/nived-factory/blob/a303a7aead25d350d8e802e184337d227a53a80b/src/preset.ts); [src/pipeline.ts](https://github.com/shashanihumanth/nived-factory/blob/a303a7aead25d350d8e802e184337d227a53a80b/src/pipeline.ts); [pipeline/delivery.md](https://github.com/shashanihumanth/nived-factory/blob/a303a7aead25d350d8e802e184337d227a53a80b/pipeline/delivery.md); [README.md](https://github.com/shashanihumanth/nived-factory/blob/a303a7aead25d350d8e802e184337d227a53a80b/README.md); [pipeline/skills/implement-spec.md](https://github.com/shashanihumanth/nived-factory/blob/a303a7aead25d350d8e802e184337d227a53a80b/pipeline/skills/implement-spec.md); [pipeline/ticket-worker.md](https://github.com/shashanihumanth/nived-factory/blob/a303a7aead25d350d8e802e184337d227a53a80b/pipeline/ticket-worker.md); [skills/implement-spec/SKILL.md](https://github.com/shashanihumanth/nived-factory/blob/a303a7aead25d350d8e802e184337d227a53a80b/skills/implement-spec/SKILL.md)

## Operational model

Model agents execute ordinary worktree-to-merge changes, and in spec mode each worker owns a ticket implementation and branch. Main agent reads actual dependency tracker, selects ready priority tickets, initiates mergers, reassigns blocked tickets and decides terminal stop. Host supplies model, tool, subagent and Git execution. [src/preset.ts](https://github.com/shashanihumanth/nived-factory/blob/a303a7aead25d350d8e802e184337d227a53a80b/src/preset.ts); [src/pipeline.ts](https://github.com/shashanihumanth/nived-factory/blob/a303a7aead25d350d8e802e184337d227a53a80b/src/pipeline.ts); [pipeline/delivery.md](https://github.com/shashanihumanth/nived-factory/blob/a303a7aead25d350d8e802e184337d227a53a80b/pipeline/delivery.md); [README.md](https://github.com/shashanihumanth/nived-factory/blob/a303a7aead25d350d8e802e184337d227a53a80b/README.md); [pipeline/skills/implement-spec.md](https://github.com/shashanihumanth/nived-factory/blob/a303a7aead25d350d8e802e184337d227a53a80b/pipeline/skills/implement-spec.md); [pipeline/ticket-worker.md](https://github.com/shashanihumanth/nived-factory/blob/a303a7aead25d350d8e802e184337d227a53a80b/pipeline/ticket-worker.md); [skills/implement-spec/SKILL.md](https://github.com/shashanihumanth/nived-factory/blob/a303a7aead25d350d8e802e184337d227a53a80b/skills/implement-spec/SKILL.md)

## S1 — Operations

- State: A
- Function: Agent-driven software implementation and delivery within an installed host.
- Disturbance / variety regulated: User goals, source code, task specifics, tests, local errors and Git outcomes.
- Decisive decision or feedback right: Choose implementation, tools, retries and final artifact within supplied delivery contract.
- Decision owner: Main agent and ticket worker subagents.
- Supporting / enforcement mechanisms: Host tools, worktree isolation, skill invocation, checks and GitHub CI.
- Closure path: User request/ticket -> agent edits and checks -> commits and reports -> merge/stop outcome, with errors returned for recovery.
- Boundary reachability: Preset copies running Standard tools, adds first-party delivery prompt and named skills; Factory supported in dsh web.
- Why this is / is not agent-owned: Discretion is agent-owned, host machinery enables decisions. Planning stop is user-selectable distinct mode.
- Evidence: [src/preset.ts](https://github.com/shashanihumanth/nived-factory/blob/a303a7aead25d350d8e802e184337d227a53a80b/src/preset.ts); [src/pipeline.ts](https://github.com/shashanihumanth/nived-factory/blob/a303a7aead25d350d8e802e184337d227a53a80b/src/pipeline.ts); [pipeline/delivery.md](https://github.com/shashanihumanth/nived-factory/blob/a303a7aead25d350d8e802e184337d227a53a80b/pipeline/delivery.md); [README.md](https://github.com/shashanihumanth/nived-factory/blob/a303a7aead25d350d8e802e184337d227a53a80b/README.md); [pipeline/skills/implement-spec.md](https://github.com/shashanihumanth/nived-factory/blob/a303a7aead25d350d8e802e184337d227a53a80b/pipeline/skills/implement-spec.md); [pipeline/ticket-worker.md](https://github.com/shashanihumanth/nived-factory/blob/a303a7aead25d350d8e802e184337d227a53a80b/pipeline/ticket-worker.md); [skills/implement-spec/SKILL.md](https://github.com/shashanihumanth/nived-factory/blob/a303a7aead25d350d8e802e184337d227a53a80b/skills/implement-spec/SKILL.md)
- Basis: structural
- Confidence: high
- Caveats: Prompt contracts not locks; no installed runtime execution repeated.

## S2 — Coordination

- State: A
- Function: Regulate dependency, shared integration and test-environment interference between ticket workers.
- Disturbance / variety regulated: Concurrent writers may conflict on integration; dependent tickets rely on merged blockers and testing can collide on ports.
- Decisive decision or feedback right: Main agent chooses ready ticket frontier and order, dispatches workers into isolated worktrees, delays next merge until previous CI is green; agents choose free ports and merge latest integration before reporting.
- Decision owner: Coordinator agent and ticket workers exercising bounded cross-unit responses.
- Supporting / enforcement mechanisms: Git branches/worktrees, tracker blocked_by relationships, CI results, free ports and ordered merge instructions.
- Closure path: Actual dependency/CI status -> release ready work, block next merge or repair -> changed integration frontier and worker activity.
- Boundary reachability: Shipped /implement-spec rules attached by pipeline hook, worker and merger instructions in installed preset.
- Why this is / is not agent-owned: Specific interaction disturbance and feedback are explicit; not merely spawning workers. Agent interprets readiness and repairs rather than a fixed queue alone.
- Evidence: [pipeline/skills/implement-spec.md](https://github.com/shashanihumanth/nived-factory/blob/a303a7aead25d350d8e802e184337d227a53a80b/pipeline/skills/implement-spec.md); [pipeline/ticket-worker.md](https://github.com/shashanihumanth/nived-factory/blob/a303a7aead25d350d8e802e184337d227a53a80b/pipeline/ticket-worker.md); [skills/implement-spec/SKILL.md](https://github.com/shashanihumanth/nived-factory/blob/a303a7aead25d350d8e802e184337d227a53a80b/skills/implement-spec/SKILL.md); [src/preset.ts](https://github.com/shashanihumanth/nived-factory/blob/a303a7aead25d350d8e802e184337d227a53a80b/src/preset.ts); [src/pipeline.ts](https://github.com/shashanihumanth/nived-factory/blob/a303a7aead25d350d8e802e184337d227a53a80b/src/pipeline.ts); [pipeline/delivery.md](https://github.com/shashanihumanth/nived-factory/blob/a303a7aead25d350d8e802e184337d227a53a80b/pipeline/delivery.md); [README.md](https://github.com/shashanihumanth/nived-factory/blob/a303a7aead25d350d8e802e184337d227a53a80b/README.md)
- Basis: structural
- Confidence: high
- Caveats: Instructions depend on host tool fidelity; no concurrent execution tested.
- Distinct S1 units: Ticket-specific implementer subagents own separate branch/outcome.
- Inter-S1 disturbance: Worktree and integration races, blocker dependencies, simultaneous test port/server contention.
- Attenuating coordination relation: Fresh per-ticket worktrees, ready frontier from tracker, free ports, merge latest integration, serialize integration via passed CI.
- Feedback into subsequent S1 behaviour: Merged blocker opens frontier; failed CI permits only fix merge; blocked worker reassign/independent branches continue.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: It explicitly regulates concrete concurrent overlap and dependency disturbances, with returned readiness and failure feedback.

## S3 — Inside-and-now control

- State: A
- Function: Coordinator regulates work commitments and integration across a whole active spec/ticket portfolio.
- Disturbance / variety regulated: Blocked tickets, priority conflicts, CI failures and unfinished dependencies threaten spec completion.
- Decisive decision or feedback right: Select priority-ready tasks, reassign failed ticket once, allow other independent work, restrict next merge to correction, and stop with draft PR or commit whole spec.
- Decision owner: Main coordinating agent, not CI or merge tool.
- Supporting / enforcement mechanisms: Issue tracker, notes, reports, integration branch, CI, progress comments and bounded retry.
- Closure path: Ticket/CI reports -> agent controls assignments, integration order or stop -> next workers/merges/closure; final merge requires all tickets.
- Boundary reachability: Factory /implement-spec activated by published skill, pipeline replaces host skill steps.
- Why this is / is not agent-owned: Agent owns current commitment intervention and cross-ticket portfolio decision; CI and branch protection enforce constraints.
- Evidence: [pipeline/skills/implement-spec.md](https://github.com/shashanihumanth/nived-factory/blob/a303a7aead25d350d8e802e184337d227a53a80b/pipeline/skills/implement-spec.md); [pipeline/ticket-worker.md](https://github.com/shashanihumanth/nived-factory/blob/a303a7aead25d350d8e802e184337d227a53a80b/pipeline/ticket-worker.md); [skills/implement-spec/SKILL.md](https://github.com/shashanihumanth/nived-factory/blob/a303a7aead25d350d8e802e184337d227a53a80b/skills/implement-spec/SKILL.md); [pipeline/delivery.md](https://github.com/shashanihumanth/nived-factory/blob/a303a7aead25d350d8e802e184337d227a53a80b/pipeline/delivery.md)
- Basis: structural
- Confidence: high
- Caveats: Parent supplies spec, planning approval and exceptional permission, not independently established parent current-control mode.
- Whole-system current view: Spec and all ticket blockers, priorities, completion reports, integration and CI checkpoint status.
- Current-control decision scope: Dispatch or retry workers, require CI correction, suspend blocked integration, conclude/stop entire portfolio.

## S3* — Complementary audit

- State: —
- Function: No independent complementary operational audit separate from ordinary delivery QA established.
- Disturbance / variety regulated: Code defects, spec mismatches, screenshot design drift.
- Decisive decision or feedback right: Fresh Standards/Spec subagents and design reviewer check raw artifacts as ordinary PR approval/repair path.
- Decision owner: Reviewer model roles in task delivery.
- Supporting / enforcement mechanisms: Diffs, screenshots, context separation, review rounds and CI.
- Closure path: Findings -> agent fixes -> re-review -> merge or stop, as normal delivery stage.
- Why this is / is not agent-owned: Fresh-context access is real but checked as routine delivery QA, not sporadic complementary access challenging a separate current-control report.
- Evidence: [pipeline/design-review.md](https://github.com/shashanihumanth/nived-factory/blob/a303a7aead25d350d8e802e184337d227a53a80b/pipeline/design-review.md); [skills/code-review/SKILL.md](https://github.com/shashanihumanth/nived-factory/blob/a303a7aead25d350d8e802e184337d227a53a80b/skills/code-review/SKILL.md); [pipeline/delivery.md](https://github.com/shashanihumanth/nived-factory/blob/a303a7aead25d350d8e802e184337d227a53a80b/pipeline/delivery.md)
- Basis: structural
- Confidence: medium
- Caveats: Optional user review command evaluates branch code/spec, not established beyond routine delivery control.

### Absence scope

- Surfaces inspected: Code-review skill, separate screenshot review, delivery and implement-spec finish rules.
- Plausible first-party paths checked: Two fresh reviewer roles, raw diff, screenshot independent visual check, correction and stop.
- Why no material first-party path remains: They are required/optional task acceptance and correction paths, not a separately scoped audit of operational control outside delivery reporting.

## S4 — Outside-and-then intelligence

- State: ?
- Function: Plausible retrospective and research-supported adaptation, but closure at harness recursion unresolved.
- Disturbance / variety regulated: Future coding environment friction and changing external dependencies or user needs.
- Decisive decision or feedback right: Retro suggests generalized environment improvements; wayfinder and architecture exploration plan target changes, adoption not established for harness capability.
- Decision owner: Model proposes; user confirms plans and chooses next task.
- Supporting / enforcement mechanisms: Retro skill, planning stop, research worktrees and docs-only delivery.
- Closure path: Suggestions can reach user; separate build request needed. Cannot establish an actual first-party prospective harness capability return path from source reviewed.
- Why this is / is not agent-owned: Planning and project evolution are not automatically harness S4. Retro explicitly targets future agent environment, but proposal alone insufficient.
- Evidence: [skills/retro/SKILL.md](https://github.com/shashanihumanth/nived-factory/blob/a303a7aead25d350d8e802e184337d227a53a80b/skills/retro/SKILL.md); [pipeline/stop.md](https://github.com/shashanihumanth/nived-factory/blob/a303a7aead25d350d8e802e184337d227a53a80b/pipeline/stop.md); [pipeline/skills/wayfinder.md](https://github.com/shashanihumanth/nived-factory/blob/a303a7aead25d350d8e802e184337d227a53a80b/pipeline/skills/wayfinder.md); [pipeline/skills/improve-codebase-architecture.md](https://github.com/shashanihumanth/nived-factory/blob/a303a7aead25d350d8e802e184337d227a53a80b/pipeline/skills/improve-codebase-architecture.md)
- Basis: structural
- Confidence: medium
- Caveats: A concrete shipped retrospective path was observed, but its decision-to-adoption linkage at this harness boundary is unresolved.

## S5 — Policy and identity

- State: —
- Function: No ultimate identity/policy closure at installed harness boundary.
- Disturbance / variety regulated: Potential mission or governance conflict.
- Decisive decision or feedback right: No supplied identity-decision intake or returned ultimate-policy revision.
- Decision owner: Developer supplies instructions; user chooses specs and settings.
- Supporting / enforcement mechanisms: Delivery instructions, security boundaries, permission and stop rules.
- Closure path: Operational choices and constraints guide work; no separate policy closure.
- Why this is / is not agent-owned: User overrides and task planning consent do not establish S5.
- Evidence: [pipeline/security.md](https://github.com/shashanihumanth/nived-factory/blob/a303a7aead25d350d8e802e184337d227a53a80b/pipeline/security.md); [pipeline/delivery.md](https://github.com/shashanihumanth/nived-factory/blob/a303a7aead25d350d8e802e184337d227a53a80b/pipeline/delivery.md); [src/pipeline.ts](https://github.com/shashanihumanth/nived-factory/blob/a303a7aead25d350d8e802e184337d227a53a80b/src/pipeline.ts)
- Basis: structural
- Confidence: high
- Caveats: No ultimate authority inferred from GitHub ownership.

### Absence scope

- Surfaces inspected: Factory delivery, security, pipeline prompt and planning stop.
- Plausible first-party paths checked: User override, repository policy read, permission request, planning approval.
- Why no material first-party path remains: They settle task-specific scope or enforcement, not an ultimate identity matter and returned governing policy.

## Recursion

Distinct ticket workers satisfy operational unit criteria in the spec mode but do not show their own complete metasystems.

## Variety and escalation

Ticket frontier, separate worktrees, code/design checks and CI limit integration disturbances; fresh reviewers supplement development QA. Explicit stop/retry prevents premature closure.

## Evidence gaps

Static source of supplied DSH preset and prompt wiring, no DSH 0.3.x deployment executed; instructions are not enforcement, no claim of live agent reliability. Retrospective-to-adoption loop at harness recursion remained unresolved.
