---
harness_id: ae
project_name: ae
repository: https://github.com/clemens33/ae
review_ref: 04c646b9f5c95898cd1944812c7929143f96e301
reviewed_at: 2026-12-01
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

# ae

## Review boundary

- System in focus: installed ae fleet of coding-agent sessions, standing leads, spawned workers and optional orchestrator seat.
- Purpose and identity: execute owner-authorized repository work with bounded delegated agents and tracked review.
- Relevant environment: repositories, external coding CLIs and providers, quotas, human goals, terminal sessions.
- Standard-distribution boundary: Rust CLI, generated role prompts, session helpers, tmux transport, watchdog and orchestrator config.
- Credited operating / distribution surfaces: lead-pair and solo lead role cards, worker launch and reply, quota and reseat, review and owner ingress, orchestrator lifecycle.
- Adjacent first-party surfaces excluded from ownership: ae development agents, repository CI, test fixtures and maintainer governance.
- First-party operating / deployment modes considered: configured provider CLIs, local or isolated worktrees, lead pair, orchestrator, interactive owner.
- Recursion level: deployed fleet and its work sessions, not the upstream developer organization.
- Reviewed revision: 04c646b9f5c95898cd1944812c7929143f96e301
- Observation date: 2026-12-01
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Rust launches configured coding CLIs in tmux panes, injects first-party role-specific context, persists requests and delivers tracked replies. The default lead pair assigns independent slices to fresh model workers; peers challenge decisions and review work. A watchdog observes panes and quota; an optional orchestrator surfaces fleet state and relays authenticated owner words. See [src/l3_services/render.rs](https://github.com/clemens33/ae/blob/04c646b9f5c95898cd1944812c7929143f96e301/src/l3_services/render.rs), [src/l4_orchestration/spawn.rs](https://github.com/clemens33/ae/blob/04c646b9f5c95898cd1944812c7929143f96e301/src/l4_orchestration/spawn.rs), [docs/reference/helpers.md](https://github.com/clemens33/ae/blob/04c646b9f5c95898cd1944812c7929143f96e301/docs/reference/helpers.md).

## Operational model

Model workers own local code investigation, edits and verification through the selected coding CLI. Leads own scope, provider choice, review and retirement decisions. The optional orchestrator manages fleet commitments within its charter; owner retains reserved rights. Rust transport, identity checks and lifecycle machinery execute choices rather than supply the model judgment.

## S1 — Operations

- State: A
- Function: Produce scoped repository outcomes.
- Disturbance / variety regulated: Task ambiguity, file state, tool failures.
- Decisive decision or feedback right: Choose and execute repository actions and revise against results.
- Decision owner: Spawned coding agent running a configured supported CLI.
- Supporting / enforcement mechanisms: Native CLI model/tool loop, ae brief, pane, state and reply helpers.
- Closure path: Worker verifies and returns evidence before done; lead receives result.
- Boundary reachability: Spawn installs the role context and brief into a real configured coding CLI without developer-built operational graph.
- Why this is / is not agent-owned: Remove worker model and no local discretionary implementation remains.
- Evidence: [src/l4_orchestration/spawn.rs#L370-L482](https://github.com/clemens33/ae/blob/04c646b9f5c95898cd1944812c7929143f96e301/src/l4_orchestration/spawn.rs#L370-L482); [src/l3_services/render/worker.txt](https://github.com/clemens33/ae/blob/04c646b9f5c95898cd1944812c7929143f96e301/src/l3_services/render/worker.txt); [docs/reference/delegation.md](https://github.com/clemens33/ae/blob/04c646b9f5c95898cd1944812c7929143f96e301/docs/reference/delegation.md).
- Basis: structural.
- Confidence: medium.
- Caveats: External CLI and credentials required; source inspection, not a live execution.

## S2 — Coordination

- State: A
- Function: Regulate parallel writers and peer decision conflict.
- Disturbance / variety regulated: Concurrent edits to the same file and conflicting lead rulings.
- Decisive decision or feedback right: Lead allocates mutually bounded file scopes and peers assign one ruling owner.
- Decision owner: Model leads.
- Supporting / enforcement mechanisms: Generated leadership contract, worktree paths, spawned briefs, tracked send/reply, memo.
- Closure path: Workers receive scope and must ask before taking over a file; peer challenges once, records dissent, owner rules and both commit.
- Boundary reachability: Role rules are rendered into installed lead and worker launch context.
- Why this is / is not agent-owned: Runtime does not choose file partition or adjudicate peer dissent.
- Distinct S1 units: concurrently operating coding workers on independent slices.
- Inter-S1 disturbance: competing file writers and conflicting rulings that would redirect their work.
- Attenuating coordination relation: one writer per file, explicit scoped briefs, separate worktrees where needed, single decision owner.
- Feedback into subsequent S1 behaviour: workers read scopes, request permission before scope change and receive revised briefs/rulings.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: rules directly address overlapping writes and decision oscillation.
- Evidence: [src/l3_services/render.rs#L332-L345](https://github.com/clemens33/ae/blob/04c646b9f5c95898cd1944812c7929143f96e301/src/l3_services/render.rs#L332-L345); [src/l3_services/render/core.txt](https://github.com/clemens33/ae/blob/04c646b9f5c95898cd1944812c7929143f96e301/src/l3_services/render/core.txt); [src/l3_services/render/worker.txt](https://github.com/clemens33/ae/blob/04c646b9f5c95898cd1944812c7929143f96e301/src/l3_services/render/worker.txt); [docs/reference/delegation.md](https://github.com/clemens33/ae/blob/04c646b9f5c95898cd1944812c7929143f96e301/docs/reference/delegation.md).
- Basis: structural.
- Confidence: medium.
- Caveats: Scope and peer doctrine are prompt-mediated, not universal filesystem enforcement.

## S3 — Inside-and-now control

- State: A(P)
- Function: Regulate current work portfolio, resource choices and commitments.
- Disturbance / variety regulated: Quota scarcity, parked work, worker failures and excessive resource use.
- Decisive decision or feedback right: Choose worker profile from headroom, review/retire workers and stop/resume parked sessions; alternate owner decides current fleet intervention.
- Decision owner: Lead/orchestrator models; legitimate owner in operator mode.
- Supporting / enforcement mechanisms: Quota and roster observations, tracked status, spawn/retire, guarded stop/resume and relay.
- Closure path: Agent changes assignments or lifecycle; owner decision relayed as bound words or direct terminal action changes active work.
- Boundary reachability: Injected quota and leadership rules and orchestrator charter use native helpers; owner can steer same deployed sessions.
- Why this is / is not agent-owned: Agent chooses which commitment or profile; runtime applies limits; owner selects alternate interventions.
- Whole-system current view: session roster, requests, worker reports and quota; orchestrator reads fleet list and brief.
- Current-control decision scope: work assignments, current provider/effort choices, worker retirement, parked-session stop/resume.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Lead/orchestrator agent | quota, worker outcome or parked work | spawn/retire or bound lifecycle changes | [src/l3_services/render.rs](https://github.com/clemens33/ae/blob/04c646b9f5c95898cd1944812c7929143f96e301/src/l3_services/render.rs); [contrib/aeorchestrator/CHARTER.md](https://github.com/clemens33/ae/blob/04c646b9f5c95898cd1944812c7929143f96e301/contrib/aeorchestrator/CHARTER.md) |
| Parent (`P`) | Fleet owner | current commitment or resource intervention | exact owner instruction through relay or owner CLI | [contrib/aeorchestrator/CHARTER.md](https://github.com/clemens33/ae/blob/04c646b9f5c95898cd1944812c7929143f96e301/contrib/aeorchestrator/CHARTER.md); [docs/reference/helpers.md](https://github.com/clemens33/ae/blob/04c646b9f5c95898cd1944812c7929143f96e301/docs/reference/helpers.md) |
- Evidence: [src/l3_services/render.rs#L332-L345](https://github.com/clemens33/ae/blob/04c646b9f5c95898cd1944812c7929143f96e301/src/l3_services/render.rs#L332-L345); [src/l4_orchestration/spawn.rs](https://github.com/clemens33/ae/blob/04c646b9f5c95898cd1944812c7929143f96e301/src/l4_orchestration/spawn.rs); [contrib/aeorchestrator/CHARTER.md](https://github.com/clemens33/ae/blob/04c646b9f5c95898cd1944812c7929143f96e301/contrib/aeorchestrator/CHARTER.md); [docs/reference/helpers.md](https://github.com/clemens33/ae/blob/04c646b9f5c95898cd1944812c7929143f96e301/docs/reference/helpers.md); [docs/reference/delegation.md](https://github.com/clemens33/ae/blob/04c646b9f5c95898cd1944812c7929143f96e301/docs/reference/delegation.md).
- Basis: structural.
- Confidence: medium.
- Caveats: Quota inference and role obedience are not mechanically guaranteed.

## S3* — Complementary audit

- State: A
- Function: Challenge significant producer claims against primary artifacts with cross-provider review.
- Disturbance / variety regulated: Blind spots and false completion reports.
- Decisive decision or feedback right: Reviewer independently checks diff/evidence, returns findings or verdict; lead gates and returns fixes.
- Decision owner: Distinct reviewer model and gating lead.
- Supporting / enforcement mechanisms: Fresh worker context, review helper, exact request/reply, provider profile.
- Closure path: Findings returned to lead and fix rounds to producer/reviewer; significant work gate stays open without eligible reviewer unless owner fallback.
- Boundary reachability: First-party rendered leadership/worker rules explicitly instruct cross-provider review and independent checks.
- Why this is / is not agent-owned: Verdict is a reviewer judgment, not deterministic parsing.
- Claim being audited: correctness of significant diff, plan or evidence.
- Ordinary reporting path: worker Outcome/Changed/Verified/Risks.
- Complementary access path: separately spawned different-provider reviewer examines diff and independent checks.
- Independence boundary: fresh context and different served provider required by role contract; lead does not substitute same-provider review for gate.
- Who acts on findings: lead gates and returns fix to worker.
- Evidence: [src/l3_services/render.rs#L332-L345](https://github.com/clemens33/ae/blob/04c646b9f5c95898cd1944812c7929143f96e301/src/l3_services/render.rs#L332-L345); [src/l3_services/render/worker.txt](https://github.com/clemens33/ae/blob/04c646b9f5c95898cd1944812c7929143f96e301/src/l3_services/render/worker.txt); [docs/reference/delegation.md](https://github.com/clemens33/ae/blob/04c646b9f5c95898cd1944812c7929143f96e301/docs/reference/delegation.md); [docs/reference/helpers.md](https://github.com/clemens33/ae/blob/04c646b9f5c95898cd1944812c7929143f96e301/docs/reference/helpers.md).
- Basis: structural.
- Confidence: medium.
- Caveats: Prompt-enforced; no claim that ae mechanically blocks every external git commit.

## S4 — Outside-and-then intelligence

- State: —
- Function: No distinct prospective environmental adaptation loop established.
- Disturbance / variety regulated: External quota changes and future resource forecasts were examined.
- Decisive decision or feedback right: No demonstrated agent-owned strategic capability decision beyond current resource selection.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Quota/pace forecasts, reseat, memos, research briefs and charter updates.
- Closure path: Not applicable.
- Why this is / is not agent-owned: Quota forecasting steers current allocation, and research is delegated for current tasks; neither supplies a distinct strategic adaptation loop.
- Evidence: [src/l3_services/render.rs#L332-L345](https://github.com/clemens33/ae/blob/04c646b9f5c95898cd1944812c7929143f96e301/src/l3_services/render.rs#L332-L345); [src/l4_orchestration/reseat/request.rs](https://github.com/clemens33/ae/blob/04c646b9f5c95898cd1944812c7929143f96e301/src/l4_orchestration/reseat/request.rs); [src/l4_orchestration/watchdog_daemon/charter.rs](https://github.com/clemens33/ae/blob/04c646b9f5c95898cd1944812c7929143f96e301/src/l4_orchestration/watchdog_daemon/charter.rs); [contrib/aeorchestrator/CHARTER.md](https://github.com/clemens33/ae/blob/04c646b9f5c95898cd1944812c7929143f96e301/contrib/aeorchestrator/CHARTER.md).
- Basis: structural.
- Confidence: medium.
- Caveats: Current resource forecasting not counted as S4.

### Absence scope

- Surfaces inspected: leadership prompt, quota guidance, reseat requests, watchdog charter update and fleet orchestrator role.
- Plausible first-party paths checked: prospective quota forecasts, research delegation, durable memo, versioned charter delivery and profile switching.
- Why no material first-party path remains: these regulate current seat capacity, project tasks or install a preselected charter; no shipped environmental investigation-to-strategic-capability decision and return is identified.

## S5 — Policy and identity

- State: P
- Function: Retain owner authority over reserved actions, standing task authority and ultimate operating constraints.
- Disturbance / variety regulated: Ambiguous authority, disputed ownership, security/policy-changing requests.
- Decisive decision or feedback right: Resolve disputed ownership and explicitly authorize reserved policy actions or refuse them.
- Decision owner: Legitimate owner.
- Supporting / enforcement mechanisms: Owner ingress proof, role charter, tracked decision board, relay provenance and exact-act admission.
- Closure path: Reserved decision must come back as exact bound owner words; target acts under returned authority or stops.
- Boundary reachability: Orchestrator/lead context contains reserved authority and escalation path; native relay transports verifiable owner input.
- Why this is / is not agent-owned: Agents may recommend but cannot manufacture owner policy authorization.
- Identity / ultimate-policy issue: who can grant authority over security policy, permission grants and reserved system boundaries, not ordinary work approval.
- Ultimate authority in each claimed mode: owner; no internal autonomous ultimate-policy holder established.
- Return-to-operation path: exact owner words bound to target request return through relay, then target obeys or refuses.
- Evidence: [src/l3_services/render/core.txt](https://github.com/clemens33/ae/blob/04c646b9f5c95898cd1944812c7929143f96e301/src/l3_services/render/core.txt); [src/l3_services/render.rs#L332-L345](https://github.com/clemens33/ae/blob/04c646b9f5c95898cd1944812c7929143f96e301/src/l3_services/render.rs#L332-L345); [contrib/aeorchestrator/CHARTER.md](https://github.com/clemens33/ae/blob/04c646b9f5c95898cd1944812c7929143f96e301/contrib/aeorchestrator/CHARTER.md); [docs/reference/helpers.md](https://github.com/clemens33/ae/blob/04c646b9f5c95898cd1944812c7929143f96e301/docs/reference/helpers.md).
- Basis: structural.
- Confidence: medium.
- Caveats: Reserved operation examples are not all S5; credit limited to standing authority and security policy.

## Recursion

Fleet contains work sessions with lead and worker roles; work sessions may launch further bounded agents. Full viability is not inferred for every pane.

## Variety and escalation

Quota, worker state, tracked replies, review findings and owner decision board supply distinct feedback channels. No universal algedonic claim.

## Evidence gaps

Static pinned source and role-contract inspection only. No live provider runs, peer-conflict trial, review effectiveness or independent secondary assessment. Prompt-mediated contracts may be violated; optional seat configurations vary.
