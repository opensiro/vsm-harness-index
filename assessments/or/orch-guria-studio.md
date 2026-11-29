---
harness_id: orch-guria-studio
project_name: Orch (Guria Studio)
repository: https://github.com/Guria-Studio/orch
review_ref: 871aa673532631e8983f2b888334933cd561e0c1
reviewed_at: 2026-11-29
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: A
autonomy_s3: P
autonomy_s3_star: A
autonomy_s4: A
autonomy_s5: —
---

# Orch (Guria Studio)

## Review boundary

- System in focus: the first-party Go task orchestration harness and its native agent task protocol at the frozen revision.
- Purpose and identity: execute a software project through scoped coding-agent tasks, dependencies, worktrees, verification and delivery, with operator and stakeholder visibility.
- Relevant environment: project repositories, task specs, external CLI agent engines, providers, git and forge CI, operator and stakeholder.
- Standard-distribution boundary: native scheduler, adapters, first-party prompts, report-back/MCP protocol, worktree lifecycle, dashboard, optional verification, semantic conflict resolution and knowledge curation modes. CLI engines are supported operational substrates; their unrelated independent modes are not credited.
- Credited operating / distribution surfaces: installed orch binary, project scaffolding, run/dashboard, task skills, optional local verify, auto-merge semantic feedback and knowledge curation.
- Adjacent first-party surfaces excluded from ownership: repository development CI, dogfood evidence and synthetic demo; arbitrary third-party CLI features or external CI alone.
- First-party operating / deployment modes considered: auto and semi dispatch, provider routes, worktree PR/local integration, semantic checks, read-only local reviewer, operator intervention, knowledge curation.
- Recursion level: one orchestrated project with a population of scoped coding task actors. Not the development organization of Orch itself.
- Reviewed revision: 871aa673532631e8983f2b888334933cd561e0c1.
- Observation date: 2026-11-29.
- Generated Profile version: 0.2.4.
- Generated Methodology version: 0.3.8.
- Current Profile version: 0.2.4.
- Current Methodology version: 0.3.8.

## Repository architecture

The project ships a task DAG, scheduler, agent CLI adapters, SQLite-backed runtime state, provider budget and concurrency gates, scoped worktrees, task prompts, status protocol, and publish/CI lifecycle. [README.md](https://github.com/Guria-Studio/orch/blob/871aa673532631e8983f2b888334933cd561e0c1/README.md#L9-L55); [docs/architecture/FACTS.md](https://github.com/Guria-Studio/orch/blob/871aa673532631e8983f2b888334933cd561e0c1/docs/architecture/FACTS.md#L47-L86). The task prompt specifies the actual work, allowed files, spec, dependency context, corrective feedback and done/block channels; this is more than a generic passthrough to independently operated CLI agents. [internal/prompt/prompt.go](https://github.com/Guria-Studio/orch/blob/871aa673532631e8983f2b888334933cd561e0c1/internal/prompt/prompt.go#L777-L813); [internal/prompt/prompt.go](https://github.com/Guria-Studio/orch/blob/871aa673532631e8983f2b888334933cd561e0c1/internal/prompt/prompt.go#L219-L245). The scheduler spawns supervised agent processes and records outcomes; optional local verification and semantic feedback are connected to the same dispatch lifecycle. [internal/engine/scheduler.go](https://github.com/Guria-Studio/orch/blob/871aa673532631e8983f2b888334933cd561e0c1/internal/engine/scheduler.go#L545-L718); [internal/engine/reaper.go](https://github.com/Guria-Studio/orch/blob/871aa673532631e8983f2b888334933cd561e0c1/internal/engine/reaper.go#L42-L103); [internal/engine/reaper.go](https://github.com/Guria-Studio/orch/blob/871aa673532631e8983f2b888334933cd561e0c1/internal/engine/reaper.go#L184-L226); [internal/engine/semantic.go](https://github.com/Guria-Studio/orch/blob/871aa673532631e8983f2b888334933cd561e0c1/internal/engine/semantic.go#L152-L218).

## Operational model

Operator supplies an objective or scoped task graph. Native Orch dispatch instantiates task-scoped coding units with spec, files and dependency state. Each coding actor chooses substantive actions and reports done or blocked through the native task protocol. The scheduler records the result, applies delivery constraints, releases dependencies or retries, and supplies returned evidence to the next attempt. This integrated role/authority/feedback contract is credited, not the unrelated independent capabilities of external CLIs.

## S1 — Operations

- State: A
- Function: Task-level coding operations with native agent role and outcome reporting.
- Disturbance / variety regulated: Uncertain implementation, tests, and task feasibility.
- Decisive decision or feedback right: Choose concrete implementation, tool actions and completion/block judgment within task scope.
- Decision owner: The dispatched coding agent acting in the first-party Orch task role.
- Supporting / enforcement mechanisms: Scoped prompt, provider adapter, worktree, report-back tools/scripts, reaper and verification.
- Closure path: Ready task → scoped agent dispatch → code and tests → done/block report or changed-files exit → scheduler records and integrates or retries → dependent work.
- Boundary reachability: Ordinary installed orch run with supported CLI provider; no developer-authored agent role or loop needed.
- Why this is / is not agent-owned: Remove the dispatched agent and its discretionary implementation and completion decisions disappear; deterministic scheduler cannot perform the task. Native contract controls scope and feedback rather than merely forwarding arbitrary user chat.
- Evidence: [internal/prompt/prompt.go](https://github.com/Guria-Studio/orch/blob/871aa673532631e8983f2b888334933cd561e0c1/internal/prompt/prompt.go#L777-L813); [internal/engine/scheduler.go](https://github.com/Guria-Studio/orch/blob/871aa673532631e8983f2b888334933cd561e0c1/internal/engine/scheduler.go#L545-L718); [internal/engine/spawn.go](https://github.com/Guria-Studio/orch/blob/871aa673532631e8983f2b888334933cd561e0c1/internal/engine/spawn.go#L103-L180); [internal/engine/reaper.go](https://github.com/Guria-Studio/orch/blob/871aa673532631e8983f2b888334933cd561e0c1/internal/engine/reaper.go#L42-L103); [internal/engine/reaper.go](https://github.com/Guria-Studio/orch/blob/871aa673532631e8983f2b888334933cd561e0c1/internal/engine/reaper.go#L184-L226).
- Basis: structural.
- Confidence: high.
- Caveats: Requires installed/authenticated supported CLI; no independent external CLI feature is donated. Delivery/merge authority is separate.

## S2 — Coordination

- State: A
- Function: Attenuate concrete semantic collisions between parallel task units.
- Disturbance / variety regulated: Separate agents can introduce the same logical identity under different files; git can merge the changes without detecting it.
- Decisive decision or feedback right: Choose a collision-resolving revision of the task's work in response to the competing unit's now-integrated change.
- Decision owner: The redispatched task agent in the specific collision-repair role; configured runtime detects and gates.
- Supporting / enforcement mechanisms: Semantic checks, base/branch comparisons, worktree recreation and merge, feedback file, requeue and bounded retries.
- Closure path: Parallel task changes collide → semantic check before merge → stop conflicting integration → recreate retained work and merge current base → agent receives collision feedback and chooses repair → new attempt is checked before integration.
- Boundary reachability: Supported semantic block checks with auto-merge and conflict retries; no custom coordinating agent required.
- Why this is / is not agent-owned: The detector and merge gate enforce configured rules, but do not choose a substantive resolution. The agent receives the specific other-unit conflict and decides the changed behavior.
- Evidence: [internal/engine/semantic.go](https://github.com/Guria-Studio/orch/blob/871aa673532631e8983f2b888334933cd561e0c1/internal/engine/semantic.go#L152-L218); [internal/engine/radar.go](https://github.com/Guria-Studio/orch/blob/871aa673532631e8983f2b888334933cd561e0c1/internal/engine/radar.go#L29-L99); [internal/prompt/prompt.go](https://github.com/Guria-Studio/orch/blob/871aa673532631e8983f2b888334933cd561e0c1/internal/prompt/prompt.go#L219-L245); [internal/prompt/prompt.go](https://github.com/Guria-Studio/orch/blob/871aa673532631e8983f2b888334933cd561e0c1/internal/prompt/prompt.go#L777-L813).
- Basis: structural.
- Confidence: high.
- Caveats: Credit is limited to semantic collision repair; simple DAG ordering, locks, warnings and scheduler arbitration are not autonomous S2. Manual merge warns rather than blocks.

- Distinct S1 units: Independently dispatched task coding actors with separate worktrees and task commitments.
- Inter-S1 disturbance: Two task branches introduce colliding logical identities, including different files with the same migration identifier.
- Attenuating coordination relation: Semantic collision gate plus merged competing base and targeted collision-repair dispatch.
- Feedback into subsequent S1 behaviour: Collision evidence is written to feedback and task is requeued; agent must change its solution against competing work before integration.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The relation detects a concrete interaction-induced incompatibility and supplies a corrective agent judgment path that alters subsequent operational work.

## S3 — Inside-and-now control

- State: P
- Function: Project-wide current supervision of task commitments and provider resources.
- Disturbance / variety regulated: Blocked tasks, competing commitments, provider availability and consumption, intervention needs.
- Decisive decision or feedback right: Determine which provider is disabled/enabled and which work is held, retried or returned with operator instructions across the current project.
- Decision owner: Local project operator as legitimate parent.
- Supporting / enforcement mechanisms: Hydrated project dashboard, runtime task/graph state, provider switches, task steering and scheduler checks.
- Closure path: Whole-project view → operator selects resource/commitment intervention → persisted provider state or stop/note/retry → scheduler defers or redispatches work with returned instructions.
- Boundary reachability: First-party local operator dashboard and CLI steering; subsequent run/dispatch consumes returned state.
- Why this is / is not agent-owned: Scheduler, limits and retry policy enforce configured choices; no evidence of an autonomous actor choosing whole-current resource priorities. The parent owns this function and the decision affects operation.
- Evidence: [internal/dashboard/view.go](https://github.com/Guria-Studio/orch/blob/871aa673532631e8983f2b888334933cd561e0c1/internal/dashboard/view.go#L66-L155); [internal/project/steer.go](https://github.com/Guria-Studio/orch/blob/871aa673532631e8983f2b888334933cd561e0c1/internal/project/steer.go#L52-L80); [internal/dashboard/steerroutes.go](https://github.com/Guria-Studio/orch/blob/871aa673532631e8983f2b888334933cd561e0c1/internal/dashboard/steerroutes.go#L44-L116); [internal/engine/scheduler.go](https://github.com/Guria-Studio/orch/blob/871aa673532631e8983f2b888334933cd561e0c1/internal/engine/scheduler.go#L961-L1035); [internal/prompt/prompt.go](https://github.com/Guria-Studio/orch/blob/871aa673532631e8983f2b888334933cd561e0c1/internal/prompt/prompt.go#L219-L245).
- Basis: structural.
- Confidence: high.
- Caveats: Individual task approvals alone are not the basis; credit is whole-project resource and commitment intervention. Stakeholder read-only profile is excluded.

- Whole-system current view: Hydrated project task graph, statuses and runtime operations available to operator dashboard.
- Current-control decision scope: Project-wide provider eligibility and task commitments, hold/retry/steering. The operator owns the decision; the scheduler enforces it and subsequent dispatch is changed.

## S3* — Complementary audit

- State: A
- Function: Independent local review of a claimed successful coding task.
- Disturbance / variety regulated: Ordinary writer completion may conceal defects or unmet acceptance criteria.
- Decisive decision or feedback right: Assess actual diff against task/spec/checklist and return blocking findings independently of the writer.
- Decision owner: Separate read-only reviewer agent on a provider other than the writer.
- Supporting / enforcement mechanisms: Committed worktree diff, task brief, checklist, alternate-provider selection, read-only flags, parsed findings and verification reattempt.
- Closure path: Writer exits/reports done → verify checks actual work and obtains another-provider review → blocking judgment prevents publication → returned findings guide next writer attempt or task blocks.
- Boundary reachability: Optional shipped verify.enabled plus review and supported alternate provider; wired into task supervisor.
- Why this is / is not agent-owned: Reviewer receives complementary artifact evidence rather than the writer's ordinary report, has independent decision context and no write grant; its verdict governs corrective feedback.
- Evidence: [internal/verify/verify.go](https://github.com/Guria-Studio/orch/blob/871aa673532631e8983f2b888334933cd561e0c1/internal/verify/verify.go#L418-L486); [internal/ci/run.go](https://github.com/Guria-Studio/orch/blob/871aa673532631e8983f2b888334933cd561e0c1/internal/ci/run.go#L98-L155); [internal/verify/verify.go](https://github.com/Guria-Studio/orch/blob/871aa673532631e8983f2b888334933cd561e0c1/internal/verify/verify.go#L72-L118); [internal/engine/verifygate.go](https://github.com/Guria-Studio/orch/blob/871aa673532631e8983f2b888334933cd561e0c1/internal/engine/verifygate.go#L57-L86); [internal/engine/reaper.go](https://github.com/Guria-Studio/orch/blob/871aa673532631e8983f2b888334933cd561e0c1/internal/engine/reaper.go#L42-L103); [internal/engine/reaper.go](https://github.com/Guria-Studio/orch/blob/871aa673532631e8983f2b888334933cd561e0c1/internal/engine/reaper.go#L184-L226).
- Basis: structural.
- Confidence: high.
- Caveats: If another provider is unavailable or review cannot complete, the gate records review unavailable and may permit work; this is not evidence that every run is audited.

- Claim being audited: Writer's completed task satisfies its spec and is fit to publish.
- Ordinary reporting path: Writer's done/block report, exit and log.
- Complementary access path: Committed worktree diff against base, task spec, checklist and applicable rules.
- Independence boundary: Separate one-shot read-only reviewer using a provider other than the writer; no self-review fallback.
- Who acts on findings: Verifier/reaper blocks publication and returns findings to the next coding attempt; agent decides substantive repair.

## S4 — Outside-and-then intelligence

- State: A
- Function: Optional durable adaptation of project-level reusable knowledge to changing code environment and future tasks.
- Disturbance / variety regulated: Project base changes can invalidate or contradict lessons supplied to future coding actors.
- Decisive decision or feedback right: Decide which lessons to retain, merge, rewrite or remove based on current code and commit history.
- Decision owner: Dispatched knowledge curator agent in the shipped curation role.
- Supporting / enforcement mechanisms: Commit-history and lesson sensing, auto-curation threshold, task prompt, forced worktree, scope validation, project integration, future prompt selection.
- Closure path: Accumulated lessons and changed project code → curation task generated after run or invoked → curator inspects code and chooses changes → validated knowledge branch integrated via normal local/forge path → future task prompts draw updated knowledge.
- Boundary reachability: Optional shipped knowledge.enabled and curate_every, supported local integration path; manual initiation also available.
- Why this is / is not agent-owned: The curator chooses durable future-reusable guidance against changed project code, not just a local retry or generic memory append. The scope gate and dispatch threshold do not choose the adaptation.
- Evidence: [internal/cli/knowledgecurate.go](https://github.com/Guria-Studio/orch/blob/871aa673532631e8983f2b888334933cd561e0c1/internal/cli/knowledgecurate.go#L69-L159); [internal/cli/knowledgecurate.go](https://github.com/Guria-Studio/orch/blob/871aa673532631e8983f2b888334933cd561e0c1/internal/cli/knowledgecurate.go#L217-L258); [internal/cli/knowledgecurate.go](https://github.com/Guria-Studio/orch/blob/871aa673532631e8983f2b888334933cd561e0c1/internal/cli/knowledgecurate.go#L309-L336); [internal/cli/run.go](https://github.com/Guria-Studio/orch/blob/871aa673532631e8983f2b888334933cd561e0c1/internal/cli/run.go#L44-L65); [internal/engine/knowledge.go](https://github.com/Guria-Studio/orch/blob/871aa673532631e8983f2b888334933cd561e0c1/internal/engine/knowledge.go#L14-L33); [internal/prompt/prompt.go](https://github.com/Guria-Studio/orch/blob/871aa673532631e8983f2b888334933cd561e0c1/internal/prompt/prompt.go#L219-L245).
- Basis: structural.
- Confidence: medium.
- Caveats: Narrow adaptation of reusable project knowledge only; no general self-redesign, unconditional merge, external market sensing or proof of improved outcomes. Forge integration may require parent acceptance, which is not independently credited as a distinct S4 mode.

- External distinction: Project base code and its commits constitute the changing operating environment of the harness; curation checks changes against existing knowledge.
- Future / prospective distinction: Guidance that will be injected into later tasks must remain true under the changed code environment.
- Adaptation option generated: Agent chooses consolidation, rewrite or removal of outdated/contradictory lessons after inspecting relevant code.
- Path back into current capability / S3: Scope-validated branch is integrated, then knowledge.ForTaskWithRules feeds later dispatch prompts from the updated base.

## S5 — Policy and identity

- State: —
- Function: No material first-party ultimate identity/policy resolution loop established.
- Disturbance / variety regulated: Potential conflict between project goals, operator rules and agent decisions.
- Decisive decision or feedback right: Resolve organizational identity or ultimate-policy issue authoritatively.
- Decision owner: No function-specific closure established; operator owns ordinary project decisions and rules.
- Supporting / enforcement mechanisms: Planning skill gates, operator-authored rules, fixed dispatch constraints, scope validation.
- Closure path: No evidenced identity/policy issue → authoritative decision → returned governance loop distinct from task planning/configuration.
- Boundary reachability: Planning and rule surfaces are shipped but do not establish that function.
- Why this is / is not agent-owned: Human task scope/design acceptance and editing scoped rules do not by themselves establish ultimate identity governance. Curator cannot change operator rules.
- Evidence: [internal/skills/orch-plan/SKILL.md](https://github.com/Guria-Studio/orch/blob/871aa673532631e8983f2b888334933cd561e0c1/internal/skills/orch-plan/SKILL.md#L48-L79); [internal/cli/knowledgecurate.go](https://github.com/Guria-Studio/orch/blob/871aa673532631e8983f2b888334933cd561e0c1/internal/cli/knowledgecurate.go#L69-L159); [internal/cli/knowledgecurate.go](https://github.com/Guria-Studio/orch/blob/871aa673532631e8983f2b888334933cd561e0c1/internal/cli/knowledgecurate.go#L217-L258); [internal/prompt/prompt.go](https://github.com/Guria-Studio/orch/blob/871aa673532631e8983f2b888334933cd561e0c1/internal/prompt/prompt.go#L777-L813).
- Basis: structural.
- Confidence: high.
- Caveats: A wider organization could implement an identity authority; no such supplied path credited.

### Absence scope

- Surfaces inspected: Planning stages, operator rules, task/dispatch configuration, curator scope and operator interventions.
- Plausible first-party paths checked: Planning gate as S5, project rules as ultimate-policy authority, curator as identity authority.
- Why no material first-party path remains: Inspected paths concern project/task planning or bounded operational constraints; no specific escalation/resolution of identity or ultimate-policy conflicts closes at this recursion.

## Recursion

Task actors are S1 units of one project. The project operator is parent of that assessed operational whole; stakeholder view and upstream CLI implementations are outside its decisive ownership unless explicitly invoked through the native contract.

## Variety and escalation

DAG dependencies, quota and slot enforcement, conflict retry, operator hold/retry, alternate-provider verification and knowledge curation address distinct disturbances. Hard gates do not transfer discretionary authority to deterministic code.

## Evidence gaps

Static source review only. No provider-backed run, reviewer invocation, conflict reproduction, curation or live integration was exercised. Optional modes require their documented configuration and available providers; S4 is bounded to durable project-knowledge adaptation.
