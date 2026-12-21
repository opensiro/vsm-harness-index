---
harness_id: inkfall
project_name: Inkfall
repository: https://github.com/inkfall-app/inkfall
review_ref: 718fd6581e3dfee1f3c2da3461417a58dbba26c9
reviewed_at: 2026-12-21
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: —
autonomy_s3: P
autonomy_s3_star: —
autonomy_s4: A
autonomy_s5: —
---

# Inkfall

## Review boundary

- System in focus: Inkfall personal desktop deployment (HTTP backend, desktop/web UI and configured model endpoints).
- Purpose and identity: User-directed local/remote assistance, tool-mediated work, persistent reusable task knowledge.
- Relevant environment: Operator, files, shell, local hardware, remote providers, MCP and web content.
- Standard-distribution boundary: Installed backend and UI, normal chat and supported supervisor panel; inference providers are dependencies.
- Credited operating / distribution surfaces: Tool loop, local and remote route selection, supervisor and private materials, memory/skill tools, operator control panel.
- Adjacent first-party surfaces excluded from ownership: Scripted test models, release builds, developer projects and third-party provider internals excluded.
- First-party operating / deployment modes considered: Direct local or remote model, confirmation and hands-off modes, optional supervisor run and local fixed task.
- Recursion level: One personal harness deployment; supervisor chooses one local worker per run.
- Reviewed revision: 718fd6581e3dfee1f3c2da3461417a58dbba26c9
- Observation date: 2026-12-21
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Chat route selects model, tools and context, streams completion, validates model calls, runs batches, inserts outcomes and continues under budget. Optional supervisor leases a single local model, consults cloud model to assign 1–3 steps, checks output locally and uses cloud accept/revise/stop. Local skills/memories persist under constrained model tools. [server/tools/loop.mjs](https://github.com/inkfall-app/inkfall/blob/718fd6581e3dfee1f3c2da3461417a58dbba26c9/server/tools/loop.mjs); [server/tools/registry.mjs](https://github.com/inkfall-app/inkfall/blob/718fd6581e3dfee1f3c2da3461417a58dbba26c9/server/tools/registry.mjs); [server/index.mjs](https://github.com/inkfall-app/inkfall/blob/718fd6581e3dfee1f3c2da3461417a58dbba26c9/server/index.mjs); [server/supervisor.mjs](https://github.com/inkfall-app/inkfall/blob/718fd6581e3dfee1f3c2da3461417a58dbba26c9/server/supervisor.mjs); [server/supervisor-team.mjs](https://github.com/inkfall-app/inkfall/blob/718fd6581e3dfee1f3c2da3461417a58dbba26c9/server/supervisor-team.mjs); [server/supervisor-policy.mjs](https://github.com/inkfall-app/inkfall/blob/718fd6581e3dfee1f3c2da3461417a58dbba26c9/server/supervisor-policy.mjs); [server/tools/skills.mjs](https://github.com/inkfall-app/inkfall/blob/718fd6581e3dfee1f3c2da3461417a58dbba26c9/server/tools/skills.mjs); [server/tools/memory.mjs](https://github.com/inkfall-app/inkfall/blob/718fd6581e3dfee1f3c2da3461417a58dbba26c9/server/tools/memory.mjs); [server/index.mjs](https://github.com/inkfall-app/inkfall/blob/718fd6581e3dfee1f3c2da3461417a58dbba26c9/server/index.mjs)

## Operational model

Ordinary model-driven tool loop performs user task, including reads and eligible hands-off operations. Supervisor mode has bounded text/material execution, not filesystem/network shell; task steps and review compose one task rather than autonomous departments. [server/tools/loop.mjs](https://github.com/inkfall-app/inkfall/blob/718fd6581e3dfee1f3c2da3461417a58dbba26c9/server/tools/loop.mjs); [server/tools/registry.mjs](https://github.com/inkfall-app/inkfall/blob/718fd6581e3dfee1f3c2da3461417a58dbba26c9/server/tools/registry.mjs); [server/index.mjs](https://github.com/inkfall-app/inkfall/blob/718fd6581e3dfee1f3c2da3461417a58dbba26c9/server/index.mjs); [server/supervisor.mjs](https://github.com/inkfall-app/inkfall/blob/718fd6581e3dfee1f3c2da3461417a58dbba26c9/server/supervisor.mjs); [server/supervisor-team.mjs](https://github.com/inkfall-app/inkfall/blob/718fd6581e3dfee1f3c2da3461417a58dbba26c9/server/supervisor-team.mjs); [server/supervisor-policy.mjs](https://github.com/inkfall-app/inkfall/blob/718fd6581e3dfee1f3c2da3461417a58dbba26c9/server/supervisor-policy.mjs)

## S1 — Operations

- State: A
- Function: Model-directed user assistance with tool actions.
- Disturbance / variety regulated: File state, user requests, provider variation and execution failures.
- Decisive decision or feedback right: Choose tools/arguments and subsequent action from returned receipts.
- Decision owner: Model selected by operator; cloud/local supervisory task mode separately supported.
- Supporting / enforcement mechanisms: Registry, guard, approval, context budget, loop and operation receipts.
- Closure path: Tool choice -> execute or denial -> tool results -> next model call/output.
- Boundary reachability: runToolLoop invoked in server/index, registry wired; hands-off documented and read-only actions need no approval.
- Why this is / is not agent-owned: Discretion belongs to model and not registry or caller.
- Evidence: [server/tools/loop.mjs](https://github.com/inkfall-app/inkfall/blob/718fd6581e3dfee1f3c2da3461417a58dbba26c9/server/tools/loop.mjs); [server/tools/registry.mjs](https://github.com/inkfall-app/inkfall/blob/718fd6581e3dfee1f3c2da3461417a58dbba26c9/server/tools/registry.mjs); [server/index.mjs](https://github.com/inkfall-app/inkfall/blob/718fd6581e3dfee1f3c2da3461417a58dbba26c9/server/index.mjs); [README.en.md](https://github.com/inkfall-app/inkfall/blob/718fd6581e3dfee1f3c2da3461417a58dbba26c9/README.en.md)
- Basis: structural
- Confidence: high
- Caveats: No live model or Windows execution performed.

## S2 — Coordination

- State: —
- Function: No agentic inter-S1 coordination path demonstrated.
- Disturbance / variety regulated: Potential contention for local engine or workspace.
- Decisive decision or feedback right: No decision/feedback right for independent operational units; one leased supervisor worker.
- Decision owner: Runtime prevents another run's model ownership, cloud breaks task into steps.
- Supporting / enforcement mechanisms: workerLease, identity snapshot, active guard; sequential local execution.
- Closure path: Lease and guards serialize supported task roles; no inter-unit adjustment by agents.
- Why this is / is not agent-owned: One selected worker and review role is not multiple autonomous S1 units or a specific inter-S1 coordination relation.
- Evidence: [server/supervisor.mjs](https://github.com/inkfall-app/inkfall/blob/718fd6581e3dfee1f3c2da3461417a58dbba26c9/server/supervisor.mjs); [server/supervisor-team.mjs](https://github.com/inkfall-app/inkfall/blob/718fd6581e3dfee1f3c2da3461417a58dbba26c9/server/supervisor-team.mjs); [server/supervisor-policy.mjs](https://github.com/inkfall-app/inkfall/blob/718fd6581e3dfee1f3c2da3461417a58dbba26c9/server/supervisor-policy.mjs)
- Basis: structural
- Confidence: high
- Caveats: Other concurrent chat sessions were considered; static ownership fences do not supply a function-specific agent coordination right.

### Absence scope

- Surfaces inspected: Supervisor run/localStep, workerLease and ordinary tool loop.
- Plausible first-party paths checked: Supervisor worker selection, lease conflict, tool batching, fixed-task steps.
- Why no material first-party path remains: No autonomous coordinating response across independent S1 units; one worker per supervisor run and runtime fencing.

## S3 — Inside-and-now control

- State: P
- Function: Operator regulates shared deployment inference capability and routes.
- Disturbance / variety regulated: Local model availability, VRAM and route/provider changes affect all chat operations.
- Decisive decision or feedback right: Choose local engine launch parameters or remote route/provider and change effective route after status.
- Decision owner: Local deployment operator.
- Supporting / enforcement mechanisms: Status endpoints, model inventory, persistence of route, model manager and grant revocation.
- Closure path: Status -> operator start/switch/stop -> runtime configuration and route -> subsequent model calls; grants invalidated on change.
- Boundary reachability: Shipped status, model and route endpoints and UI; not development tooling.
- Why this is / is not agent-owned: Operator selects global resource/route constraints; cloud chooses one task worker, not a deployment-wide independent resource governor.
- Evidence: [server/index.mjs](https://github.com/inkfall-app/inkfall/blob/718fd6581e3dfee1f3c2da3461417a58dbba26c9/server/index.mjs); [server/README.md](https://github.com/inkfall-app/inkfall/blob/718fd6581e3dfee1f3c2da3461417a58dbba26c9/server/README.md); [server/supervisor-team.mjs](https://github.com/inkfall-app/inkfall/blob/718fd6581e3dfee1f3c2da3461417a58dbba26c9/server/supervisor-team.mjs); [README.en.md](https://github.com/inkfall-app/inkfall/blob/718fd6581e3dfee1f3c2da3461417a58dbba26c9/README.en.md)
- Basis: structural
- Confidence: high
- Caveats: Supervisor's within-task worker selection/review alone does not establish autonomous S3.
- Whole-system current view: Backend status, local model and VRAM, provider route, available models and current engine state.
- Current-control decision scope: Select shared inference route, engine launch parameters and provider, with subsequent execution governed by them.

## S3* — Complementary audit

- State: —
- Function: No alternative sporadic operational audit path separated from task acceptance.
- Disturbance / variety regulated: Incorrect text/material answers, unsupported claims and tool changes.
- Decisive decision or feedback right: Routine verifier recomputes task result; supervisor accepts or revises within same execution pipeline.
- Decision owner: Local model (fresh prompt) and cloud supervisor for normal QA.
- Supporting / enforcement mechanisms: verifyOutput hidden deterministic checks, local verification prompt, scope-limited review and operation receipts.
- Closure path: Normal acceptance/revision redoes task; no separate operational audit disposition.
- Why this is / is not agent-owned: Verifier has fresh context/raw materials, but directly wired as required ordinary task check, not complementary access beyond routine reporting.
- Evidence: [server/supervisor.mjs](https://github.com/inkfall-app/inkfall/blob/718fd6581e3dfee1f3c2da3461417a58dbba26c9/server/supervisor.mjs); [server/supervisor-team.mjs](https://github.com/inkfall-app/inkfall/blob/718fd6581e3dfee1f3c2da3461417a58dbba26c9/server/supervisor-team.mjs); [server/supervisor-policy.mjs](https://github.com/inkfall-app/inkfall/blob/718fd6581e3dfee1f3c2da3461417a58dbba26c9/server/supervisor-policy.mjs); [server/tools/loop.mjs](https://github.com/inkfall-app/inkfall/blob/718fd6581e3dfee1f3c2da3461417a58dbba26c9/server/tools/loop.mjs)
- Basis: structural
- Confidence: medium
- Caveats: Cross-context verifier is meaningful QA, not by itself S3*. No claim of independent effectiveness.

### Absence scope

- Surfaces inspected: Supervisor verifyOutput/run, verifierPrompt, cloud review and ordinary tool loop receipts.
- Plausible first-party paths checked: Fresh verifier on raw materials, deterministic expected answer checks, cloud review and ordinary guard checks.
- Why no material first-party path remains: All belong to ordinary task delivery/acceptance rather than separately triggered audit returning findings to deployment control.

## S4 — Outside-and-then intelligence

- State: A
- Function: Agent updates reusable skills for future task classes based on local-environment experience.
- Disturbance / variety regulated: New environment facts, tool limitations and recurring user task classes.
- Decisive decision or feedback right: Model chooses when to create or revise a reusable skill with generalized procedure; stable environment facts may be remembered.
- Decision owner: Model in ordinary tool loop; user-owned/locked skills constrained.
- Supporting / enforcement mechanisms: skill_view/skill_manage, source-read restriction, version/undo and skill registry; memory deduplication.
- Closure path: Observed environment and experience -> model selects generalized procedure -> durable skill library change -> future model sees skill list and loads procedure.
- Boundary reachability: Registry includes skill tools; model-authored skill changes persist; docs specify future availability.
- Why this is / is not agent-owned: Not just saving transcript or planning current task: model selects durable future capability change for general class under explicit boundary.
- Evidence: [server/tools/skills.mjs](https://github.com/inkfall-app/inkfall/blob/718fd6581e3dfee1f3c2da3461417a58dbba26c9/server/tools/skills.mjs); [server/tools/memory.mjs](https://github.com/inkfall-app/inkfall/blob/718fd6581e3dfee1f3c2da3461417a58dbba26c9/server/tools/memory.mjs); [server/index.mjs](https://github.com/inkfall-app/inkfall/blob/718fd6581e3dfee1f3c2da3461417a58dbba26c9/server/index.mjs); [README.en.md](https://github.com/inkfall-app/inkfall/blob/718fd6581e3dfee1f3c2da3461417a58dbba26c9/README.en.md); [server/skills.mjs](https://github.com/inkfall-app/inkfall/blob/718fd6581e3dfee1f3c2da3461417a58dbba26c9/server/skills.mjs)
- Basis: structural
- Confidence: medium
- Caveats: External web/MCP turns cannot write skills; adaptation evidenced for local environment. Human undo/approval of single memory write is not distinct complete parent S4.
- External distinction: Local hardware, tool behavior, stable user requirements and input environment differentiated by the agent.
- Future / prospective distinction: Skill must represent reusable class, not current one-off task; instructions require generalizing failures.
- Adaptation option generated: Create or revise procedure, scripts/references or relevant stable environment memory.
- Path back into current capability / S3: Persist skill version; future model sees names/descriptions and reads matching skill, changing its action repertoire.

## S5 — Policy and identity

- State: —
- Function: No ultimate policy decision/return path established.
- Disturbance / variety regulated: Potential changes to system purpose and ultimate safety boundary.
- Decisive decision or feedback right: No supplied identity arbitration; configuration and user consent govern operational scope.
- Decision owner: User/developer sets static policies.
- Supporting / enforcement mechanisms: Supervisor read-only policy, registry limits, route configuration and user-owned locked skills.
- Closure path: Policies constrain calls; ordinary task proposals/approvals do not decide deployment identity.
- Why this is / is not agent-owned: No evidenced legitimate ultimate-policy issue closure.
- Evidence: [server/tools/local-task.mjs](https://github.com/inkfall-app/inkfall/blob/718fd6581e3dfee1f3c2da3461417a58dbba26c9/server/tools/local-task.mjs); [server/supervisor-policy.mjs](https://github.com/inkfall-app/inkfall/blob/718fd6581e3dfee1f3c2da3461417a58dbba26c9/server/supervisor-policy.mjs); [server/tools/registry.mjs](https://github.com/inkfall-app/inkfall/blob/718fd6581e3dfee1f3c2da3461417a58dbba26c9/server/tools/registry.mjs); [README.en.md](https://github.com/inkfall-app/inkfall/blob/718fd6581e3dfee1f3c2da3461417a58dbba26c9/README.en.md)
- Basis: structural
- Confidence: high
- Caveats: Task adoption may change local work instructions, not S5.

### Absence scope

- Surfaces inspected: Supervisor policy, localTask/proposeTask, tool registry and UI guidance.
- Plausible first-party paths checked: Read-only policy, task proposal adoption, authorization and route/mode switches.
- Why no material first-party path remains: No identity-level matter -> ultimate owner -> returned policy decision lifecycle.

## Recursion

Model roles do not demonstrate recursive viability; supervisor deliberately bounds one worker.

## Variety and escalation

Tool filtering, budget, approvals, privacy fences and verifier limit operational variety; skill-management adapts reusable local task capability. Source-only review.

## Evidence gaps

No live provider, OS sandbox or independent review exercised. Skill adaptation effect on future task success and model supervisor judgment effectiveness not measured.
