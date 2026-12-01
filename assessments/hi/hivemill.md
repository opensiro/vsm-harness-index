---
harness_id: hivemill
project_name: Hivemill
repository: https://github.com/volekerb/hivemill
review_ref: 9b5f449b212d188fc6235a8d758afe6ffa3ddd92
reviewed_at: 2026-12-01
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: A
autonomy_s3: A(P)
autonomy_s3_star: A
autonomy_s4: —
autonomy_s5: P
---

# Hivemill

## Review boundary

- System in focus: deployed Go Hivemill runner, task and judge sessions, optional persistent planner, and owner interface.
- Purpose and identity: execute owner-authorized software goals as proof-gated repository changes.
- Relevant environment: project repositories, GitHub PRs and CI, Claude Code, hc terminals, spending and machine capacity, owner decisions.
- Standard-distribution boundary: Go binary, built-in role prompts/settings, runner daemon, SQLite, CLI and hooks.
- Credited operating / distribution surfaces: Option B task/judge launch, conflict repair and merge train, planner, owner queue, goal and merge guard.
- Adjacent first-party surfaces excluded from ownership: paused legacy Python factory pipeline including boss/director/research/retro roles, upstream maintainer organization, CI and test fixtures as agents.
- First-party operating / deployment modes considered: standalone runner with configured provider, planner enabled, owner-operated queue and held PR decisions.
- Recursion level: deployed factory across project tasks, not the upstream developer organization.
- Reviewed revision: 9b5f449b212d188fc6235a8d758afe6ffa3ddd92
- Observation date: 2026-12-01
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The current Go runner replaces the paused chain of legacy chat roles. Each task receives a bounded Claude Code session and clone. The session implements, runs proofs and opens a PR; a Stop hook reruns checks. A fresh read-only judge receives a diff, acceptance criteria and independent proof results; MERGE, REJECT and HOLD drive mechanical transitions. The daemon monitors PRs and coordinates rework. An optional persistent planner maintains ready work across active goals and handles failures, while owner-only decisions return through an explicit question queue. See [docs/README.md](https://github.com/volekerb/hivemill/blob/9b5f449b212d188fc6235a8d758afe6ffa3ddd92/docs/README.md), [docs/option-b-runner.md](https://github.com/volekerb/hivemill/blob/9b5f449b212d188fc6235a8d758afe6ffa3ddd92/docs/option-b-runner.md), [docs/hivemill-planner.md](https://github.com/volekerb/hivemill/blob/9b5f449b212d188fc6235a8d758afe6ffa3ddd92/docs/hivemill-planner.md).

## Operational model

Task agents own discretionary implementation and conflict repair. The planner owns bounded task definition, dependency repair and retry decisions. The judge independently decides whether the submitted change meets its contract. The runner implements dispatch, proof execution, risk and merge enforcement, not discretionary organizational judgment. Owner retains policy and residual decisions; merely enabling automation does not transfer those rights.

## S1 — Operations

- State: A
- Function: Produce scoped, verified repository changes.
- Disturbance / variety regulated: Changing repository state, local implementation and proof failures.
- Decisive decision or feedback right: Choose implementation, edit, test and correct work.
- Decision owner: Task-session model.
- Supporting / enforcement mechanisms: Per-task clone, goal prompt, task role, Stop hook and PR state.
- Closure path: Task agent submits PR; returned proof failures and rejection reasons reopen its work.
- Boundary reachability: Native runner starts role-bound Claude Code sessions with task context.
- Why this is / is not agent-owned: Model chooses local implementation rather than merely executing a prewritten plan.
- Evidence: [docs/option-b-runner.md](https://github.com/volekerb/hivemill/blob/9b5f449b212d188fc6235a8d758afe6ffa3ddd92/docs/option-b-runner.md); [roles/hivemill/task.md](https://github.com/volekerb/hivemill/blob/9b5f449b212d188fc6235a8d758afe6ffa3ddd92/roles/hivemill/task.md); [go/internal/hm/goal.go](https://github.com/volekerb/hivemill/blob/9b5f449b212d188fc6235a8d758afe6ffa3ddd92/go/internal/hm/goal.go); [go/internal/hm/run.go](https://github.com/volekerb/hivemill/blob/9b5f449b212d188fc6235a8d758afe6ffa3ddd92/go/internal/hm/run.go).
- Basis: structural.
- Confidence: medium.
- Caveats: Configured Claude Code and repository access required; no live run performed.

## S2 — Coordination

- State: A
- Function: Attenuate incompatible changes by separate task sessions and rework against shared base.
- Disturbance / variety regulated: Independent task PRs conflict or overlap at integration; dead dependencies block subsequent work.
- Decisive decision or feedback right: Task model reconciles conflicting changes; planner may revise dependency relation or split work.
- Decision owner: Task agents and enabled planner, with mechanical exclusion by runner.
- Supporting / enforcement mechanisms: Separate clones, FILES scopes, merge train overlap check, PR conflict detection, resume and dependency controls.
- Closure path: Conflict notification returns to same warm task session to merge base, resolve and re-run affected tests; planner updates dependency or cancels/re-files bounded work, changing ready eligibility.
- Boundary reachability: Runner conflict path is native to Option B; planner uses shipped role and task update CLI.
- Why this is / is not agent-owned: Conflict reconciliation and dependency repair require model judgment; deterministic train serialization alone would not qualify.
- Distinct S1 units: independent Claude Code task sessions with separate clones and separate PRs.
- Inter-S1 disturbance: competing changes to a shared repository base, including overlapping PR files and stale conflicting branches.
- Attenuating coordination relation: serialize overlapping train changes, then return explicit conflicts to the responsible task model for reconciliation; planner repairs blocked dependencies.
- Feedback into subsequent S1 behaviour: same task resumes, merges current base, resolves conflict, reruns tests and pushes; later dispatch follows revised dependencies.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: conflict signal identifies interference from other work on the shared base and directly reopens the responsible writer; overlap exclusion limits simultaneous integration.
- Evidence: [go/internal/hm/prflow.go#L516-L551](https://github.com/volekerb/hivemill/blob/9b5f449b212d188fc6235a8d758afe6ffa3ddd92/go/internal/hm/prflow.go#L516-L551); [go/internal/hm/run.go#L740-L747](https://github.com/volekerb/hivemill/blob/9b5f449b212d188fc6235a8d758afe6ffa3ddd92/go/internal/hm/run.go#L740-L747); [go/internal/hm/merge.go#L330-L350](https://github.com/volekerb/hivemill/blob/9b5f449b212d188fc6235a8d758afe6ffa3ddd92/go/internal/hm/merge.go#L330-L350); [roles/hivemill/planner.md](https://github.com/volekerb/hivemill/blob/9b5f449b212d188fc6235a8d758afe6ffa3ddd92/roles/hivemill/planner.md).
- Basis: structural.
- Confidence: medium.
- Caveats: Not a universal anticipatory file reservation; coordination is reactive at PR integration. Merge train itself is deterministic.

## S3 — Inside-and-now control

- State: A(P)
- Function: Regulate the current portfolio of goals, task commitments and failures.
- Disturbance / variety regulated: Queue starvation, failed runs, dead dependencies, budget holds and owner-held work.
- Decisive decision or feedback right: Planner selects ready tasks, splits, retries, updates dependencies or closes completed goals; owner selects projects and can stop planner or resolve held work.
- Decision owner: Persistent planner model; parent owner in reserved interventions.
- Supporting / enforcement mechanisms: Wake events and levels, status/report, goal/task store, bounded retry, planner hook and owner question queue.
- Closure path: Planner responds to event with task mutations; next daemon pass dispatches eligible work; owner decisions return to planner or held PR reconciliation.
- Boundary reachability: Shipped planner role and planner start/pass expose the closed decision loop; owner CLI is native.
- Why this is / is not agent-owned: Planner makes discretionary changes to work commitments, while daemon implements mechanical limits. Parent interventions retain owner authority.
- Whole-system current view: active goals across projects, todo and blocked tasks, run states, open questions, report and wake reasons.
- Current-control decision scope: task size and specification, readiness, dependency repair, retries and cancellation, owner selection of eligible projects and held decisions.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Planner agent | queue starvation, task failure, dead dependency | task add/update/retry or cancel and subsequent dispatch | [roles/hivemill/planner.md](https://github.com/volekerb/hivemill/blob/9b5f449b212d188fc6235a8d758afe6ffa3ddd92/roles/hivemill/planner.md); [go/internal/hm/planner.go](https://github.com/volekerb/hivemill/blob/9b5f449b212d188fc6235a8d758afe6ffa3ddd92/go/internal/hm/planner.go) |
| Parent (`P`) | Owner | excluded project, held run or intervention | owner config/answer or PR decision returns to runner/planner | [docs/hivemill-planner.md](https://github.com/volekerb/hivemill/blob/9b5f449b212d188fc6235a8d758afe6ffa3ddd92/docs/hivemill-planner.md); [go/internal/hm/merge.go](https://github.com/volekerb/hivemill/blob/9b5f449b212d188fc6235a8d758afe6ffa3ddd92/go/internal/hm/merge.go) |
- Evidence: [roles/hivemill/planner.md](https://github.com/volekerb/hivemill/blob/9b5f449b212d188fc6235a8d758afe6ffa3ddd92/roles/hivemill/planner.md); [go/internal/hm/planner.go#L46-L149](https://github.com/volekerb/hivemill/blob/9b5f449b212d188fc6235a8d758afe6ffa3ddd92/go/internal/hm/planner.go#L46-L149); [docs/hivemill-planner.md](https://github.com/volekerb/hivemill/blob/9b5f449b212d188fc6235a8d758afe6ffa3ddd92/docs/hivemill-planner.md); [go/internal/hm/ask.go](https://github.com/volekerb/hivemill/blob/9b5f449b212d188fc6235a8d758afe6ffa3ddd92/go/internal/hm/ask.go); [go/internal/hm/merge.go#L465-L546](https://github.com/volekerb/hivemill/blob/9b5f449b212d188fc6235a8d758afe6ffa3ddd92/go/internal/hm/merge.go#L465-L546).
- Basis: structural.
- Confidence: medium.
- Caveats: Planner is optional and cannot edit files or active tasks; fixed budget enforcement is not agent judgment.

## S3* — Complementary audit

- State: A
- Function: Independently challenge producer claims and unauthorized changes.
- Disturbance / variety regulated: False completion, inadequate proofs, unasked behaviour changes and misleading criterion mappings.
- Decisive decision or feedback right: Fresh judge decides MERGE, REJECT or HOLD from evidence independent of producer assertion.
- Decision owner: Separate read-only task judge model.
- Supporting / enforcement mechanisms: Stop hook re-runs proofs, packet construction, exact-head verdict recording and merge guard.
- Closure path: Judge rejection reasons return to task session for repair; HOLD reaches owner; exact-head positive verdict is required for merge.
- Boundary reachability: Runner starts a fresh judge in normal Option B lifecycle, not an optional custom review graph.
- Why this is / is not agent-owned: Judge decides adequacy and authorization, while deterministic hooks validate format and enforce consequences.
- Claim being audited: submitted PR meets requested criteria and contains no unauthorized changes.
- Ordinary reporting path: task session produces code, proof claims and PR.
- Complementary access path: independently rerun criterion proofs, current diff, gate results, risk and CI evidence in judge packet; read-only repository inspection.
- Independence boundary: fresh judge session explicitly did not write code and cannot edit or push; independence is role/context separation, not necessarily different provider.
- Who acts on findings: runner resumes task on REJECT, holds for owner on HOLD, checks exact head on MERGE.
- Evidence: [roles/hivemill/task-judge.md](https://github.com/volekerb/hivemill/blob/9b5f449b212d188fc6235a8d758afe6ffa3ddd92/roles/hivemill/task-judge.md); [go/internal/hm/judge.go](https://github.com/volekerb/hivemill/blob/9b5f449b212d188fc6235a8d758afe6ffa3ddd92/go/internal/hm/judge.go); [go/internal/hm/run.go#L837](https://github.com/volekerb/hivemill/blob/9b5f449b212d188fc6235a8d758afe6ffa3ddd92/go/internal/hm/run.go#L837); [docs/option-b-runner.md](https://github.com/volekerb/hivemill/blob/9b5f449b212d188fc6235a8d758afe6ffa3ddd92/docs/option-b-runner.md).
- Basis: structural.
- Confidence: medium.
- Caveats: Structural independence only; audit accuracy not measured in a live trial.

## S4 — Outside-and-then intelligence

- State: —
- Function: No distinct prospective environmental adaptation loop established.
- Disturbance / variety regulated: Future product needs and external changes considered.
- Decisive decision or feedback right: No demonstrated agent-owned or parent-mediated strategic adaptation loop beyond current goal execution.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Planner reads recent commits/PRs and active goals; legacy research and retro artifacts exist.
- Closure path: Not applicable.
- Why this is / is not agent-owned: Planner fills current work and may file tasks missing current goal criteria; this is S3, not strategic environmental inquiry.
- Evidence: [roles/hivemill/planner.md](https://github.com/volekerb/hivemill/blob/9b5f449b212d188fc6235a8d758afe6ffa3ddd92/roles/hivemill/planner.md); [docs/hivemill-planner.md](https://github.com/volekerb/hivemill/blob/9b5f449b212d188fc6235a8d758afe6ffa3ddd92/docs/hivemill-planner.md); [docs/README.md](https://github.com/volekerb/hivemill/blob/9b5f449b212d188fc6235a8d758afe6ffa3ddd92/docs/README.md).
- Basis: structural.
- Confidence: medium.
- Caveats: Legacy research team and retrospective pipeline excluded from current deployed runner.

### Absence scope

- Surfaces inspected: current runner architecture, planner prompt and wakes, current docs index and legacy research/retro classification.
- Plausible first-party paths checked: active goal planning, repository history and PR inspection, failure handling, legacy research team and retrospective loop.
- Why no material first-party path remains: current planner is directed toward existing owner goals; no deployed prospective external sensing and strategic capability proposal-to-adoption loop established. Legacy pipeline is paused, retained for rollback.

## S5 — Policy and identity

- State: P
- Function: Retain ultimate authority over what the factory pursues and changes to its standing authorization boundaries.
- Disturbance / variety regulated: New goals beyond current mandate, proposed changes to guards and merge policy.
- Decisive decision or feedback right: Owner authorizes new goals and decides reserved hard-limit policy changes; planner cannot originate unrelated mandates.
- Decision owner: Legitimate owner.
- Supporting / enforcement mechanisms: Planner goal rules and owner question queue; merge guard detects changes to worker guard, required checks and merge gate; held PR reconciliation.
- Closure path: Owner answer wakes planner to file or change tasks under returned mandate; guarded policy-changing PR stays held for owner decision and reconciliation.
- Boundary reachability: Current runner ships owner ingress, planner authority restriction and hard-limit hold paths.
- Why this is / is not agent-owned: Agent may recommend or implement but does not decide ultimate authority boundaries.
- Identity / ultimate-policy issue: owner mandate for new unrelated goals and changes to guard/merge authority, not ordinary task approvals.
- Ultimate authority in each claimed mode: owner; no internal autonomous policy authority established.
- Return-to-operation path: owner answer is persisted and wakes planner, which acts by filing/fixing/cancelling tasks; owner handles hard-limit PRs, and held state reconciles with resulting PR status.
- Evidence: [roles/hivemill/planner.md](https://github.com/volekerb/hivemill/blob/9b5f449b212d188fc6235a8d758afe6ffa3ddd92/roles/hivemill/planner.md); [go/internal/hm/ask.go#L47-L76](https://github.com/volekerb/hivemill/blob/9b5f449b212d188fc6235a8d758afe6ffa3ddd92/go/internal/hm/ask.go#L47-L76); [go/internal/hm/merguard.go](https://github.com/volekerb/hivemill/blob/9b5f449b212d188fc6235a8d758afe6ffa3ddd92/go/internal/hm/merguard.go); [go/internal/hm/merge.go#L430-L437](https://github.com/volekerb/hivemill/blob/9b5f449b212d188fc6235a8d758afe6ffa3ddd92/go/internal/hm/merge.go#L430-L437); [go/internal/hm/merge.go#L465-L546](https://github.com/volekerb/hivemill/blob/9b5f449b212d188fc6235a8d758afe6ffa3ddd92/go/internal/hm/merge.go#L465-L546).
- Basis: structural.
- Confidence: medium.
- Caveats: No automatic policy self-upgrade inferred from a merged PR; new policy implementation may require operator deployment. Not every HOLD is S5.

## Recursion

The deployed factory contains project goal/task portfolios and task sessions. Task-level tool use does not establish a recursively complete VSM within each session.

## Variety and escalation

Scope and dependency controls, conflict-return path, proof re-runs, judge decisions, planner wakes and owner questions form distinct feedback channels. No universal algedonic claim.

## Evidence gaps

Static pinned source and role-contract inspection only. No live task, conflict, planner wake or judge execution; no independent secondary assessment. Prompt-mediated behavior and operator configuration affect the enacted profile. The paused Python pipeline is not credited.
