---
harness_id: filament
project_name: Filament
repository: https://github.com/invertibleMatrix/filament
review_ref: 380c620ba6cc037c39c2d994dfb55a2a5478649f
reviewed_at: 2026-12-08
assessment_changed_at: 2026-12-08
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
autonomy_s5: —
---

# Filament

## Review boundary

- System in focus: one Filament coding session with its graph, delegated workers and linked-thread and supervisor audit, within the installed application.
- Purpose and identity: accomplish the developer's repository work with model-backed coding agents, shared project memory and managed task outcomes.
- Relevant environment: repository/files, developer, models/providers, tools and external events.
- Standard-distribution boundary: shipped loop, task graph, registry, orchestrator cards, linked threads, workspace modes, memory and owner UI/API; model services and arbitrary custom extensions excluded.
- Credited operating / distribution surfaces: own agent loop; task graph with isolated workers; model planner and developer graph controls; shipped Bug Hunter and configured automatic result delivery.
- Adjacent first-party surfaces excluded from ownership: maintainer/release organization, marketing claims, tests as substitutes for runtime, unrelated sessions and device fleet.
- First-party operating / deployment modes considered: agent-led task graph, developer side-run/stop/retry, read-only Bug Hunter thread and supervisor with result delivery, optional routines/watchers and memory curator.
- Recursion level: one session and its subordinate work organization, not all independent sessions across a fleet.
- Reviewed revision: 380c620ba6cc037c39c2d994dfb55a2a5478649f.
- Observation date: 2026-12-08.
- Generated Profile version: 0.2.4.
- Generated Methodology version: 0.3.8.
- Current Profile version: 0.2.4.
- Current Methodology version: 0.3.8.

## Repository architecture

The own-agent loop executes a model's tool choices and returns tool results. The persistent task graph records dependencies, writes, worker assignments, reviews, merge state and reported outcomes. Workers may execute in isolated patch/worktree or explicitly shared folder; the graph runner dispatches tasks, returns results and runs checked merges. Separate linked threads operate in their own chat; the shipped Bug Hunter can check claims against current code. The former Teams implementation has been retired in favor of orchestrator cards. The owner can intervene from the Plan UI. Memory curates project observations and owner rules, and event-driven routines may deliver guidance. See [docs/architecture/app-agent.md](https://github.com/invertibleMatrix/filament/blob/380c620ba6cc037c39c2d994dfb55a2a5478649f/docs/architecture/app-agent.md), [docs/architecture/core.md](https://github.com/invertibleMatrix/filament/blob/380c620ba6cc037c39c2d994dfb55a2a5478649f/docs/architecture/core.md), [docs/architecture/services.md](https://github.com/invertibleMatrix/filament/blob/380c620ba6cc037c39c2d994dfb55a2a5478649f/docs/architecture/services.md).

## Operational model

The session planner and actual model workers each perform repository operations. The planner allocates dependencies, delegated work, and integration; deterministic graph machinery enforces those choices and reports outcomes. The developer has a separate live graph intervention route. An optional Bug Hunter thread or supervisor watcher provides a complementary checking route outside the ordinary worker report.

## S1 — Operations

- State: A
- Function: execute coding work through model-selected tools and iterative observation.
- Disturbance / variety regulated: uncertain repository state, task and tool failures.
- Decisive decision or feedback right: choose actions and adapt subsequent action to results.
- Decision owner: own coding model and delegated model workers.
- Supporting / enforcement mechanisms: agent loop, tool gating, provider execution and tool result handling.
- Closure path: model calls produce tool actions; results enter subsequent model rounds and final task output.
- Boundary reachability: native installed agent loop, not a hypothetical external composition.
- Why this is / is not agent-owned: code executes and gates tools but the model selects discretionary coding actions.
- Evidence: [src/app/agent/loop.js](https://github.com/invertibleMatrix/filament/blob/380c620ba6cc037c39c2d994dfb55a2a5478649f/src/app/agent/loop.js), [src/app/agent/loop.js](https://github.com/invertibleMatrix/filament/blob/380c620ba6cc037c39c2d994dfb55a2a5478649f/src/app/agent/loop.js), [src/app/agent/loop.js](https://github.com/invertibleMatrix/filament/blob/380c620ba6cc037c39c2d994dfb55a2a5478649f/src/app/agent/loop.js), [src/app/agent/graph-runner.js](https://github.com/invertibleMatrix/filament/blob/380c620ba6cc037c39c2d994dfb55a2a5478649f/src/app/agent/graph-runner.js)
- Basis: explicit/structural
- Confidence: high
- Caveats: model/provider credentials and permissions needed; no live call performed.

## S2 — Coordination

- State: A
- Function: attenuate conflicting writes and conflicting task dependencies among independently executing workers.
- Disturbance / variety regulated: concurrently open tasks with overlapping forecast paths or actual overlapping changes.
- Decisive decision or feedback right: planner chooses task needs, writes, worker mode and subsequent conflict response/landing.
- Decision owner: model planner; deterministic runtime computes overlaps and enforces workspace/merge handling.
- Supporting / enforcement mechanisms: graph meetings, workspace modes, task dispatch, serialized checked merges and bounded rework.
- Closure path: overlapping paths are reported to planner, workers execute isolated or sequenced, overlapping changes return for rework or resolution, outcomes wake planner and alter next graph decisions.
- Boundary reachability: first-party tasks tool, graph runner, shipped workspace implementation.
- Why this is / is not agent-owned: planner can change needs and tasks in response to graph information; mechanical isolation alone would not establish A.
- Evidence: [src/core/task-graph.js](https://github.com/invertibleMatrix/filament/blob/380c620ba6cc037c39c2d994dfb55a2a5478649f/src/core/task-graph.js), [src/app/agent/tools.js](https://github.com/invertibleMatrix/filament/blob/380c620ba6cc037c39c2d994dfb55a2a5478649f/src/app/agent/tools.js), [src/app/agent/workspace-kind.js](https://github.com/invertibleMatrix/filament/blob/380c620ba6cc037c39c2d994dfb55a2a5478649f/src/app/agent/workspace-kind.js), [src/app/agent/graph-runner.js](https://github.com/invertibleMatrix/filament/blob/380c620ba6cc037c39c2d994dfb55a2a5478649f/src/app/agent/graph-runner.js), [src/app/agent/graph-runner.js](https://github.com/invertibleMatrix/filament/blob/380c620ba6cc037c39c2d994dfb55a2a5478649f/src/app/agent/graph-runner.js)
- Basis: explicit/structural
- Confidence: high
- Caveats: declared paths are forecasts, not strict locks; shared folder mode can interfere; no universal collision prevention claim.

- Distinct S1 units: separate running model coding workers and planner's own coding work.
- Inter-S1 disturbance: simultaneous independent tasks can write the same files or produce overlapping changes.
- Attenuating coordination relation: dependency choices, overlap feedback and separate workspace with serialized integration/rework.
- Feedback into subsequent S1 behaviour: workers receive rework after conflict and planner receives graph/merge outcome to adjust tasks.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: concrete shared-write interference is identified, returned and handled.

## S3 — Inside-and-now control

- State: A(P)
- Function: regulate current commitments and worker allocations across the session graph.
- Disturbance / variety regulated: failed/stopped work, limited slots, dependencies and integration failures.
- Decisive decision or feedback right: change/drop/start tasks, allocate worker roles and approve/redirect integration; owner may independently stop/restart and assign side runs.
- Decision owner: model planner or authorized developer in parent mode.
- Supporting / enforcement mechanisms: persisted graph, graph view, job dispatcher, slot constraints, merge/check and wake events.
- Closure path: planner reads graph, changes commitments through tasks/apply, dispatch/merge executes, outcomes are persisted and returned; developer side-run or send-back changes graph and informs planner.
- Boundary reachability: shipped session tools and developer Plan/API controls use the same graph runner.
- Why this is / is not agent-owned: planner decides current work allocation rather than just follows a fixed queue; parent may exercise real allocation/intervention rights.
- Evidence: [src/app/agent/tools.js](https://github.com/invertibleMatrix/filament/blob/380c620ba6cc037c39c2d994dfb55a2a5478649f/src/app/agent/tools.js), [src/app/agent/graph-runner.js](https://github.com/invertibleMatrix/filament/blob/380c620ba6cc037c39c2d994dfb55a2a5478649f/src/app/agent/graph-runner.js), [src/app/agent/graph-runner.js](https://github.com/invertibleMatrix/filament/blob/380c620ba6cc037c39c2d994dfb55a2a5478649f/src/app/agent/graph-runner.js), [src/app/agent/graph-runner.js](https://github.com/invertibleMatrix/filament/blob/380c620ba6cc037c39c2d994dfb55a2a5478649f/src/app/agent/graph-runner.js), [src/app/agent/graph-runner.js](https://github.com/invertibleMatrix/filament/blob/380c620ba6cc037c39c2d994dfb55a2a5478649f/src/app/agent/graph-runner.js), [src/app/agent/graph-runner.js](https://github.com/invertibleMatrix/filament/blob/380c620ba6cc037c39c2d994dfb55a2a5478649f/src/app/agent/graph-runner.js), [src/http/admin/sessions.js](https://github.com/invertibleMatrix/filament/blob/380c620ba6cc037c39c2d994dfb55a2a5478649f/src/http/admin/sessions.js)
- Basis: explicit/structural
- Confidence: high
- Caveats: scope is session graph, not all daemon projects; owner gates can restrict model authority.

- Whole-system current view: persisted session graph, running/waiting/review/merge states, dependencies and outcome feedback.
- Current-control decision scope: choose current work allocation, modify or drop commitments, start/retry delegated work, decide whether to integrate changes.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Session model planner | Graph state and worker outcomes | tasks/apply choices change graph and dispatch; feedback returns | current graph-runner.js and task-graph.js |
| Parent (`P`) | Authorized developer | Failed/stopped tasks or desired side allocation | send-back/side-run alters graph and sends notice to planner | current graph-runner.js sendBack and admin/sessions.js sideRun |

## S3* — Complementary audit

- State: A
- Function: Independently challenge coding claims against source changes and return findings outside ordinary worker reporting.
- Disturbance / variety regulated: Claimed completion may disagree with actual code or user requirements.
- Decisive decision or feedback right: Separate read-only checking model chooses evidence and judges claims; enabled supervisor can independently send corrective guidance.
- Decision owner: Native Bug Hunter orchestrator or supervisor checking model.
- Supporting / enforcement mechanisms: Shipped read-only card, linked thread with notify, turn-triggered supervisor recipe, independent archived change packet and persisted guidance.
- Closure path: Model commissions a Bug Hunter thread with notify; its independent verdict returns as a letter to the initiating session. Separately, an owner-enabled supervisor opens a new read-only chat on turn events, examines reply and actual patch, and sends guidance back into the running or resting chat.
- Boundary reachability: Native thread and space tools, card preset and owner Switch on; no custom auditor implementation required.
- Why this is / is not agent-owned: Model selects evidence and verdict; native return machinery does not determine findings. Ordinary graph review alone is not credited.
- Evidence: [src/services/agent-cards.js](https://github.com/invertibleMatrix/filament/blob/380c620ba6cc037c39c2d994dfb55a2a5478649f/src/services/agent-cards.js); [src/app/agent/thread-tool.js](https://github.com/invertibleMatrix/filament/blob/380c620ba6cc037c39c2d994dfb55a2a5478649f/src/app/agent/thread-tool.js); [src/app/threads.js](https://github.com/invertibleMatrix/filament/blob/380c620ba6cc037c39c2d994dfb55a2a5478649f/src/app/threads.js); [src/app/agent/space.js](https://github.com/invertibleMatrix/filament/blob/380c620ba6cc037c39c2d994dfb55a2a5478649f/src/app/agent/space.js); [src/app/watchers/packet.js](https://github.com/invertibleMatrix/filament/blob/380c620ba6cc037c39c2d994dfb55a2a5478649f/src/app/watchers/packet.js); [src/app/watchers/guidance.js](https://github.com/invertibleMatrix/filament/blob/380c620ba6cc037c39c2d994dfb55a2a5478649f/src/app/watchers/guidance.js); [src/app/routines.js](https://github.com/invertibleMatrix/filament/blob/380c620ba6cc037c39c2d994dfb55a2a5478649f/src/app/routines.js)
- Basis: explicit/structural
- Confidence: high
- Caveats: Thread notify must be selected or supervisor enabled; privacy boundaries, rate caps and failed delivery may limit feedback. No live independence test.
- Claim being audited: Prior code claims or changes relative to the user's request and repository evidence.
- Ordinary reporting path: Worker/task report and session reply.
- Complementary access path: Separate Bug Hunter verifies against actual code; supervisor reads archived reply and independently gathered patch, then checks evidence.
- Independence boundary: Read-only linked thread or new supervisor chat with its own checking mandate; same provider possible.
- Who acts on findings: Initiating session receives letter or guidance and can change subsequent work.

## S4 — Outside-and-then intelligence

- State: —
- Function: No established prospective external-environment capability adaptation at the assessed session-work-organization boundary.
- Disturbance / variety regulated: Future external shifts in tools, providers and operating conditions distinct from present task disturbance.
- Decisive decision or feedback right: No shipped function-specific prospective option selection and return into current capability established.
- Decision owner: None established; human can configure routines and settings but no first-party parent adaptation loop established.
- Supporting / enforcement mechanisms: External event routines, watcher guidance, graph replan, memory rule proposals, model handoff and deterministic fallback.
- Closure path: A watcher receives a file, connection, webhook, script or other event; when enabled it can wake a chat, guide a chat or notify the person. Graph replanning changes current work; curator proposes rules from corrections for owner approval. Neither supplies prospective outside-and-then capability selection. Model switching and compaction handle present route/context conditions.
- Why this is / is not agent-owned: An event trigger and a general-purpose prompted agent can be used to build a future adaptation workflow, but the reviewed shipped paths do not specify the S4 decision and return. Internal rule learning, present-task replan and deterministic fallback do not supply it.
- Evidence: [src/app/routines.js](https://github.com/invertibleMatrix/filament/blob/380c620ba6cc037c39c2d994dfb55a2a5478649f/src/app/routines.js); [src/app/agent/space.js](https://github.com/invertibleMatrix/filament/blob/380c620ba6cc037c39c2d994dfb55a2a5478649f/src/app/agent/space.js); [src/app/watchers/packet.js](https://github.com/invertibleMatrix/filament/blob/380c620ba6cc037c39c2d994dfb55a2a5478649f/src/app/watchers/packet.js); [src/app/watchers/guidance.js](https://github.com/invertibleMatrix/filament/blob/380c620ba6cc037c39c2d994dfb55a2a5478649f/src/app/watchers/guidance.js); [src/services/memory/curator.js](https://github.com/invertibleMatrix/filament/blob/380c620ba6cc037c39c2d994dfb55a2a5478649f/src/services/memory/curator.js); [src/core/card-picks.js](https://github.com/invertibleMatrix/filament/blob/380c620ba6cc037c39c2d994dfb55a2a5478649f/src/core/card-picks.js); [src/app/sessions/service.js](https://github.com/invertibleMatrix/filament/blob/380c620ba6cc037c39c2d994dfb55a2a5478649f/src/app/sessions/service.js); [src/skills/filament-spaces/SKILL.md](https://github.com/invertibleMatrix/filament/blob/380c620ba6cc037c39c2d994dfb55a2a5478649f/src/skills/filament-spaces/SKILL.md)
- Basis: structural; historical, publication and current ref comparison
- Confidence: medium
- Caveats: Bounded to shipped operating modes of the assessed session; arbitrary custom watcher scripts and future extensions are not ruled out. Maintainer describes event-driven graph replanning, not a distinct prospective adaptation loop.

### Absence scope

- Surfaces inspected: native routine event types and activation, wake/chat/guide permissions, packet and returned guidance, graph planning, curator rule adoption and current provider/context handoff.
- Plausible first-party paths checked: External file/connection/webhook/script stimulus into a chat or independent watcher; graph update following a wake; owner-approved learned rule; model switch and automatic fallback.
- Why no material first-party path remains: Event-driven work correction is inside-and-now; rules derive from past session corrections; switch/fallback is present routing. No examined path provides a shipped prospective adaptation mandate with options chosen for future capability and applied to current control; generic custom prompts alone do not establish C or P.

## S5 — Policy and identity

- State: —
- Function: no demonstrated identity-level or ultimate-policy arbitration at the assessed session boundary.
- Disturbance / variety regulated: potential disputes over purpose or ultimate policy rather than local instructions.
- Decisive decision or feedback right: no first-party ultimate-policy issue resolution established.
- Decision owner: developer sets task goals, permissions and project rules; not shown as S5 arbitration.
- Supporting / enforcement mechanisms: memory rule proposals, owner confirmation, tool permission rules and task goal.
- Closure path: user can accept learned project rules that affect later work; no demonstrated route escalating ultimate-policy conflict to identity authority and returning that resolution.
- Why this is / is not agent-owned: ordinary project instruction learning, tool permission decisions and task goals are not ultimate policy.
- Evidence: [src/services/memory/curator.js](https://github.com/invertibleMatrix/filament/blob/380c620ba6cc037c39c2d994dfb55a2a5478649f/src/services/memory/curator.js), [src/services/memory/curator.js](https://github.com/invertibleMatrix/filament/blob/380c620ba6cc037c39c2d994dfb55a2a5478649f/src/services/memory/curator.js), [src/http/admin/memory.js](https://github.com/invertibleMatrix/filament/blob/380c620ba6cc037c39c2d994dfb55a2a5478649f/src/http/admin/memory.js), [src/app/agent/rules.js](https://github.com/invertibleMatrix/filament/blob/380c620ba6cc037c39c2d994dfb55a2a5478649f/src/app/agent/rules.js), [src/app/agent/tools.js](https://github.com/invertibleMatrix/filament/blob/380c620ba6cc037c39c2d994dfb55a2a5478649f/src/app/agent/tools.js)
- Basis: structural
- Confidence: medium
- Caveats: external maintainer or business identity governance outside boundary.

### Absence scope

- Surfaces inspected: session task tools, owner control, memory curator's rule adoption, permission rules and memory admin endpoints.
- Plausible first-party paths checked: goal editing, persistent project rules, correction/adoption, permission confirmation and owner intervention.
- Why no material first-party path remains: examined paths govern local commitments, permissions or learned instructions, not resolution of ultimate identity/policy conflict.

## Recursion

A session's workers are operational units with delegated tasks and distinct contexts/workspaces. No full viability vector inferred for every child or across daemon fleet.

## Variety and escalation

Graph dependency and overlap feedback, checked merge, rework, permission gates and owner intervention attenuate operational disturbances. No separate algedonic channel inferred.

## Evidence gaps

Static source review at frozen revision. No live model/provider execution or independent semantic audit. Historical S4 uncertainty is resolved as bounded absence after tracing the native watcher, guidance, graph and memory paths. The same watcher wake path exists at the historical review and Roadmap publication refs; subsequent orchestrator migration preserves A for complementary audit via shipped Bug Hunter and supervisor. The native deterministic handoff additions do not establish S4. No inference of daemon-wide authority from session-level closure.

[Historical assessed source](https://github.com/invertibleMatrix/filament/tree/90cf0c20f3fd2d55a73994963427f2fd2532b970) · [Roadmap publication source](https://github.com/invertibleMatrix/filament/tree/295100e9a0db7553475ea433532c8858dd9fa5e2) · [Maintainer feedback](https://github.com/invertibleMatrix/filament/issues/8#issuecomment-7332496078).
