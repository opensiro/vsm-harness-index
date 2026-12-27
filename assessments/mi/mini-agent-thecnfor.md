---
harness_id: mini-agent-thecnfor
project_name: mini-agent (Thecnfor)
repository: https://github.com/Thecnfor/mini-agent
review_ref: 6c8f9938e2d79170e1870dc11ed23e92bf072385
reviewed_at: 2026-12-27
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: —
autonomy_s3: P
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---

# mini-agent (Thecnfor)

## Review boundary

- System in focus: mini-agent TypeScript library as assembled in its Ink terminal workbench.
- Purpose and identity: Answer user tasks through model-selected tools and manage persistent sessions, memory and model context.
- Relevant environment: Local SQLite storage and terminal, OpenAI-compatible provider, optional external search/weather services.
- Standard-distribution boundary: Packaged CLI, runtime, registry, context engine, SQLite session/trace/memory and profile management.
- Credited operating / distribution surfaces: Interactive agent tool turns, concurrent session tabs and operator runtime/profile return. Library behavior bounded to its supplied constructor and tools.
- Adjacent first-party surfaces excluded from ownership: External tool and provider internals, benchmark driver and its fixtures, caller-composed extra actors or evaluators.
- First-party operating / deployment modes considered: Ink UI with live session steering, runtime switch, inspectors and memory. Programmatic single-run entry where the library supplies it.
- Recursion level: One terminal application running independently addressed sessions on its active runtime bundle.
- Reviewed revision: 6c8f9938e2d79170e1870dc11ed23e92bf072385
- Observation date: 2026-12-27
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The CLI creates an OpenAI-compatible provider and a fixed registry with calculator, search, weather, todo, memory and restricted documentation reads. AgentRuntime acquires a session lock and delegates each turn to the runner. The runner constructs context, streams provider results, executes typed tool calls, saves observations and submits subsequent model requests. Read-oriented calls may be batched. Mutating calls and ambiguous outcomes follow ordering and idempotency rules. SQLite stores messages, traces and user memory. A first-turn memory recall can augment a prompt, later turns can call the memory tool, and compaction retains context. Live UI state shows sessions and resources. Model/profile change aborts active turns and installs a new runtime bundle.

Primary architecture sources: [src/cli/config.ts](https://github.com/Thecnfor/mini-agent/blob/6c8f9938e2d79170e1870dc11ed23e92bf072385/src/cli/config.ts) · [src/cli/hooks/useAgentController.ts](https://github.com/Thecnfor/mini-agent/blob/6c8f9938e2d79170e1870dc11ed23e92bf072385/src/cli/hooks/useAgentController.ts) · [src/runtime/agent.ts](https://github.com/Thecnfor/mini-agent/blob/6c8f9938e2d79170e1870dc11ed23e92bf072385/src/runtime/agent.ts) · [src/runtime/turn-runner.ts](https://github.com/Thecnfor/mini-agent/blob/6c8f9938e2d79170e1870dc11ed23e92bf072385/src/runtime/turn-runner.ts) · [src/tools/executor.ts](https://github.com/Thecnfor/mini-agent/blob/6c8f9938e2d79170e1870dc11ed23e92bf072385/src/tools/executor.ts) · [src/context/engine.ts](https://github.com/Thecnfor/mini-agent/blob/6c8f9938e2d79170e1870dc11ed23e92bf072385/src/context/engine.ts) · [src/session/sqlite-store.ts](https://github.com/Thecnfor/mini-agent/blob/6c8f9938e2d79170e1870dc11ed23e92bf072385/src/session/sqlite-store.ts) · [src/trace/sqlite-store.ts](https://github.com/Thecnfor/mini-agent/blob/6c8f9938e2d79170e1870dc11ed23e92bf072385/src/trace/sqlite-store.ts) · [src/cli/components/SessionHub.tsx](https://github.com/Thecnfor/mini-agent/blob/6c8f9938e2d79170e1870dc11ed23e92bf072385/src/cli/components/SessionHub.tsx).

## Operational model

The provider model directs a productive conversation and selects tool actions. Sessions have isolated locks and task histories, while the connected operator can steer and cancel selected sessions or change the shared provider runtime. Deterministic limits and storage rules implement the controls.

## S1 — Operations

- State: A
- Function: Complete conversational research or local productivity tasks using available tools.
- Disturbance / variety regulated: Varying prompts, data freshness, tool errors and conversation context.
- Decisive decision or feedback right: Choose tool name and inputs, retry or change course based on results, decide final message.
- Decision owner: Configured provider model through the first-party AgentRuntime and TurnRunner.
- Supporting / enforcement mechanisms: Registry freeze, structured calls, causal execution, persistent tool outcomes and bounded loop.
- Closure path: CLI bundle registers tools and model; runTurn reads session context, invokes provider, dispatches model-requested tools, stores results and sends them back on later steps.
- Boundary reachability: createAgentBundle and runUserPrompt wire the normal UI to runTurn. Out-of-the-box tools include retrieval and todo/memory operations; generic library extensions are separate.
- Why this is / is not agent-owned: Runtime dispatch and memory storage cannot decide which action will satisfy a prompt. The model determines the action sequence.
- Evidence: [src/cli/config.ts](https://github.com/Thecnfor/mini-agent/blob/6c8f9938e2d79170e1870dc11ed23e92bf072385/src/cli/config.ts) · [src/cli/hooks/useAgentController.ts](https://github.com/Thecnfor/mini-agent/blob/6c8f9938e2d79170e1870dc11ed23e92bf072385/src/cli/hooks/useAgentController.ts) · [src/runtime/agent.ts](https://github.com/Thecnfor/mini-agent/blob/6c8f9938e2d79170e1870dc11ed23e92bf072385/src/runtime/agent.ts) · [src/runtime/turn-runner.ts](https://github.com/Thecnfor/mini-agent/blob/6c8f9938e2d79170e1870dc11ed23e92bf072385/src/runtime/turn-runner.ts) · [src/tools/executor.ts](https://github.com/Thecnfor/mini-agent/blob/6c8f9938e2d79170e1870dc11ed23e92bf072385/src/tools/executor.ts) · [tests/runtime-loop.test.ts](https://github.com/Thecnfor/mini-agent/blob/6c8f9938e2d79170e1870dc11ed23e92bf072385/tests/runtime-loop.test.ts) · [tests/new-tools.test.ts](https://github.com/Thecnfor/mini-agent/blob/6c8f9938e2d79170e1870dc11ed23e92bf072385/tests/new-tools.test.ts)
- Basis: structural
- Confidence: high
- Caveats: Pinned source inspection; live provider execution was not performed.

## S2 — Coordination

- State: —
- Function: Potential regulation of interference across separately active session agents.
- Disturbance / variety regulated: Concurrent sessions, tool result races, shared storage and repeated messages.
- Decisive decision or feedback right: No inter-session behavioral reconciliation owner is offered. Locks and CAS enforce the declared storage model.
- Decision owner: Runtime manages storage and call ordering. Each model owns its isolated task.
- Supporting / enforcement mechanisms: Session-lock keys, queue/defer behavior, storage CAS, idempotency and tool classification.
- Closure path: History updates and call results return to their issuing session. Queue admission keeps one active turn per session slot.
- Boundary reachability: Terminal allows background tabs. Lock keys and response handlers bind to a single session.
- Why this is / is not agent-owned: Preventing concurrent writes to the same conversation and deduplicating calls do not establish an inter-agent coordination decision.
- Evidence: [src/runtime/agent.ts](https://github.com/Thecnfor/mini-agent/blob/6c8f9938e2d79170e1870dc11ed23e92bf072385/src/runtime/agent.ts) · [src/runtime/turn-runner.ts](https://github.com/Thecnfor/mini-agent/blob/6c8f9938e2d79170e1870dc11ed23e92bf072385/src/runtime/turn-runner.ts) · [src/cli/hooks/useAgentController.ts](https://github.com/Thecnfor/mini-agent/blob/6c8f9938e2d79170e1870dc11ed23e92bf072385/src/cli/hooks/useAgentController.ts) · [src/session/lock.ts](https://github.com/Thecnfor/mini-agent/blob/6c8f9938e2d79170e1870dc11ed23e92bf072385/src/session/lock.ts) · [src/session/sqlite-store.ts](https://github.com/Thecnfor/mini-agent/blob/6c8f9938e2d79170e1870dc11ed23e92bf072385/src/session/sqlite-store.ts) · [src/tools/executor.ts](https://github.com/Thecnfor/mini-agent/blob/6c8f9938e2d79170e1870dc11ed23e92bf072385/src/tools/executor.ts)
- Basis: structural
- Confidence: high
- Caveats: Pinned source inspection; live provider execution was not performed.

### Absence scope

- Surfaces inspected: Concurrent UI session views, locks and queue behavior, same-session history CAS and tool batching.
- Plausible first-party paths checked: Checked for shared independent tasks with a specific conflict-discretion-and-return relation.
- Why no material first-party path remains: Queues and locking serialize local work, and the profiles switch is operator current control. No session-to-session coordination decision is wired.

## S3 — Inside-and-now control

- State: P
- Function: Intervene in the current portfolio of running sessions and govern its shared model/provider resources.
- Disturbance / variety regulated: Blocked or cost/context-constrained sessions, different provider capability and in-flight work during a resource change.
- Decisive decision or feedback right: Terminal operator chooses a model/profile across the runtime bundle, stopping existing turns and changing later execution resources.
- Decision owner: The connected operator with authority over this local application. Runtime abort/swap performs the selected transformation.
- Supporting / enforcement mechanisms: SessionHub and live status, per-session controllers, shared abort-all routine, profile persistence and runtime constructor.
- Closure path: See active/background state, choose a profile or model, abort in-flight turns and clear queued UI prompts, create and set a new provider bundle, then continue later prompts using it.
- Boundary reachability: UI model and profile selection handlers call swapBundle. That function invokes abort-all then createAgentBundle, and changes the active bundle reference used for prompts.
- Why this is / is not agent-owned: Storage locks, timeouts and guards enforce constraints. The human chooses a shared allocation/intervention across active sessions based on an operational view.
- Evidence: [src/cli/hooks/useAgentController.ts#L137-L162](https://github.com/Thecnfor/mini-agent/blob/6c8f9938e2d79170e1870dc11ed23e92bf072385/src/cli/hooks/useAgentController.ts#L137-L162) · [src/cli/hooks/useAgentController.ts#L644-L745](https://github.com/Thecnfor/mini-agent/blob/6c8f9938e2d79170e1870dc11ed23e92bf072385/src/cli/hooks/useAgentController.ts#L644-L745) · [src/cli/components/SessionHub.tsx](https://github.com/Thecnfor/mini-agent/blob/6c8f9938e2d79170e1870dc11ed23e92bf072385/src/cli/components/SessionHub.tsx) · [src/cli/App.tsx](https://github.com/Thecnfor/mini-agent/blob/6c8f9938e2d79170e1870dc11ed23e92bf072385/src/cli/App.tsx) · [src/cli/components/StatusHud.tsx](https://github.com/Thecnfor/mini-agent/blob/6c8f9938e2d79170e1870dc11ed23e92bf072385/src/cli/components/StatusHud.tsx) · [src/cli/config.ts](https://github.com/Thecnfor/mini-agent/blob/6c8f9938e2d79170e1870dc11ed23e92bf072385/src/cli/config.ts)
- Basis: structural
- Confidence: high
- Caveats: Scoped to the installed terminal workbench. Model/profile outcome and concurrent cancellation were traced structurally.
- Whole-system current view: SessionHub shows running, needs-input and completed sessions; current UI exposes active work and background run counts with per-session inspection.
- Current-control decision scope: The operator can cancel one session or replace the shared model/profile across the entire terminal application. The swap aborts the active turns and drops queued UI prompts before binding the new runtime.

## S3* — Complementary audit

- State: —
- Function: Potential complementary audit of the model's completed operational claims and corrective return.
- Disturbance / variety regulated: A completion can disagree with actual tools, context or recorded execution failures.
- Decisive decision or feedback right: No distinct judgement actor consumes the trace and returns corrective findings through a dedicated audit path.
- Decision owner: Runtime logger and operator-facing inspector. Current model receives its own tool results.
- Supporting / enforcement mechanisms: Typed event/trace spans, SQLite trace reader, tool status display and live view.
- Closure path: Logged data reach the inspector. Operators may issue new running-task input or cancel, but no audit-specific evidence judgement protocol is bound.
- Boundary reachability: The tool loop records events and InspectorDeck shows them. The workbench offers no separate audit/judge mode in the examined registry.
- Why this is / is not agent-owned: Trace documentation supplies useful observations and user steering changes operation, with no first-party audit ownership or constructor shown.
- Evidence: [src/runtime/turn-runner.ts](https://github.com/Thecnfor/mini-agent/blob/6c8f9938e2d79170e1870dc11ed23e92bf072385/src/runtime/turn-runner.ts) · [src/cli/hooks/useAgentController.ts](https://github.com/Thecnfor/mini-agent/blob/6c8f9938e2d79170e1870dc11ed23e92bf072385/src/cli/hooks/useAgentController.ts) · [src/trace/sqlite-store.ts](https://github.com/Thecnfor/mini-agent/blob/6c8f9938e2d79170e1870dc11ed23e92bf072385/src/trace/sqlite-store.ts) · [src/cli/components/InspectorDeck.tsx](https://github.com/Thecnfor/mini-agent/blob/6c8f9938e2d79170e1870dc11ed23e92bf072385/src/cli/components/InspectorDeck.tsx) · [src/cli/config.ts](https://github.com/Thecnfor/mini-agent/blob/6c8f9938e2d79170e1870dc11ed23e92bf072385/src/cli/config.ts)
- Basis: structural
- Confidence: high
- Caveats: Pinned source inspection; live provider execution was not performed.

### Absence scope

- Surfaces inspected: Trace writer/reader, inspectors, tool-result handling, UI steering and benchmark surfaces.
- Plausible first-party paths checked: Checked direct execution evidence access and whether a role separately evaluates a claim and returns an audit decision.
- Why no material first-party path remains: Runtime feeds ordinary model results and reports to an operator. Inspection and optional manual intervention are not bound to a specific complementary audit loop.

## S4 — Outside-and-then intelligence

- State: —
- Function: Potential outside-and-then selection and adoption of durable new operational capability.
- Disturbance / variety regulated: Changing external data, user preferences and available provider models.
- Decisive decision or feedback right: Model saves/recalls facts, and operator chooses an available runtime profile. No distinct prospective adaptation loop generates and adopts future capability alternatives.
- Decision owner: Current model owns memory tool requests; operator owns configured provider/model selection.
- Supporting / enforcement mechanisms: Memory store, first-turn recall, provider/model probing, compaction, profile controls and context estimation.
- Closure path: Memory facts enrich future requests. Profile updates set an existing resource choice. No supported decision uses external change evidence to adopt a reusable capability option.
- Boundary reachability: The default registry includes memory access and the workbench can inspect or edit retained data. Probe and swap are current operational resource management.
- Why this is / is not agent-owned: Durable information and existing profile choices are support and current control within the observed boundary.
- Evidence: [src/runtime/turn-runner.ts](https://github.com/Thecnfor/mini-agent/blob/6c8f9938e2d79170e1870dc11ed23e92bf072385/src/runtime/turn-runner.ts) · [src/tools/memory.ts](https://github.com/Thecnfor/mini-agent/blob/6c8f9938e2d79170e1870dc11ed23e92bf072385/src/tools/memory.ts) · [src/context/engine.ts](https://github.com/Thecnfor/mini-agent/blob/6c8f9938e2d79170e1870dc11ed23e92bf072385/src/context/engine.ts) · [src/cli/hooks/useAgentController.ts](https://github.com/Thecnfor/mini-agent/blob/6c8f9938e2d79170e1870dc11ed23e92bf072385/src/cli/hooks/useAgentController.ts) · [src/cli/config.ts](https://github.com/Thecnfor/mini-agent/blob/6c8f9938e2d79170e1870dc11ed23e92bf072385/src/cli/config.ts) · [README.md](https://github.com/Thecnfor/mini-agent/blob/6c8f9938e2d79170e1870dc11ed23e92bf072385/README.md)
- Basis: structural
- Confidence: high
- Caveats: Pinned source inspection; live provider execution was not performed.

### Absence scope

- Surfaces inspected: Memory API and storage, context compaction, external search, model catalog and UI switch.
- Plausible first-party paths checked: Checked feedback from external results into durable changes to what the agent can do, beyond memory content and resource choice.
- Why no material first-party path remains: Learned facts are conversation input and the shipped choices select existing modes. No future-capability judgement-and-return is provided.

## S5 — Policy and identity

- State: —
- Function: Potential authoritative resolution of identity-level policy disputes.
- Disturbance / variety regulated: Conflicting purpose, scope or rules for long-run operation.
- Decisive decision or feedback right: No issue reaches a legitimate ultimate-policy owner and returns a changed governing decision.
- Decision owner: Developer provides prompts/config, user steers tasks and chooses current session resources.
- Supporting / enforcement mechanisms: Prompt catalog, scoped tools, settings and operator controls.
- Closure path: Prompts constrain the model. User task input, memory or configuration may change current behavior, without a specific identity-policy return path.
- Boundary reachability: Runtime assembly uses a fixed registry and supplied prompts, without a governance dialogue mode.
- Why this is / is not agent-owned: Changing model, memory and current work does not decide the application's governing identity.
- Evidence: [src/prompts/catalog.ts](https://github.com/Thecnfor/mini-agent/blob/6c8f9938e2d79170e1870dc11ed23e92bf072385/src/prompts/catalog.ts) · [src/cli/config.ts](https://github.com/Thecnfor/mini-agent/blob/6c8f9938e2d79170e1870dc11ed23e92bf072385/src/cli/config.ts) · [src/cli/hooks/useAgentController.ts](https://github.com/Thecnfor/mini-agent/blob/6c8f9938e2d79170e1870dc11ed23e92bf072385/src/cli/hooks/useAgentController.ts) · [src/runtime/agent.ts](https://github.com/Thecnfor/mini-agent/blob/6c8f9938e2d79170e1870dc11ed23e92bf072385/src/runtime/agent.ts) · [src/tools/registry.ts](https://github.com/Thecnfor/mini-agent/blob/6c8f9938e2d79170e1870dc11ed23e92bf072385/src/tools/registry.ts)
- Basis: structural
- Confidence: high
- Caveats: Pinned source inspection; live provider execution was not performed.

### Absence scope

- Surfaces inspected: Prompt source, settings, tools, memory and all-session controls.
- Plausible first-party paths checked: Checked whether a surfaced policy conflict is escalated to a legitimate owner and returned as authority to change policy.
- Why no material first-party path remains: Configured settings and current-task steering are operational, with no supplied ultimate-policy loop.

## Recursion

Concurrent session loops can execute separate tasks, but do not show independently viable nested metasystems. The current CLI boundary includes all sessions using the same installed runtime bundle.

## Variety and escalation

Tool ordering, per-session locking, idempotency and a repeated-error breaker limit interference and ambiguous effects. User steering returns new instructions at turn-safe points. UI makes ongoing/failed operation visible to the operator. No independent routed algedonic control subsystem was evidenced.

## Evidence gaps

Pinned source and shipped test definitions support the assessed wiring. No candidate Vitest, provider/gateway or graphical workbench execution was performed. S3 parent ownership is confined to the terminal application's active sessions, not an external organization.
