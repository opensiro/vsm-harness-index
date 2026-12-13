---
harness_id: harness-colinqd
project_name: Harness (colinqd)
repository: https://github.com/colinqd/Harness
review_ref: 3147123a0055aeacf8522ff388b0011c808fc0f6
reviewed_at: 2026-12-13
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: C
autonomy_s3: C
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---
# Harness (colinqd)

## Review boundary

- System in focus: One local Harness installation including first-party tool-using coding agent and thread/crew runtime.
- Purpose and identity: Local-first terminal software engineering and delegated workspace tasks.
- Relevant environment: Operator, Git workspaces, model providers, tools, MCP and plugin integrations.
- Standard-distribution boundary: TypeScript core and shipped CLI commands; optional first-party runtime composition.
- Credited operating / distribution surfaces: Agent, CLI, crew and thread runtime, permission/gate implementation, automation, memory and extensions.
- Adjacent first-party surfaces excluded from ownership: Upstream development roadmap, CI, mock-provider tests and demo as evidence of wiring only, not additional operational owners.
- First-party operating / deployment modes considered: Interactive and headless tool-using agent; crew task; thread runtime API; CLI thread, gate and automation.
- Recursion level: One local installation and its work cells, not the upstream developer organization.
- Reviewed revision: 3147123a0055aeacf8522ff388b0011c808fc0f6
- Observation date: 2026-12-13
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Agent.runTurn persists messages, compacts context, calls the provider, executes model-selected tools through permission and hook machinery, and returns tool outcomes until completion or a bound. The CLI constructs an Agent with the default registry and optional plugin/MCP tools. CrewRuntime creates a thread, separate session and tool-using Agent with a crew brief, artifact and ask tools, and subagent pool. ThreadRuntime maintains independent workspaces, event-derived status, queue limits and child reports. ChangeGate checks and merges exact approved revisions; automation schedules prompts and avoids overlapping instances. Memory and instructions are injected into subsequent turns. [packages/core/src/agent/agent.ts](https://github.com/colinqd/Harness/blob/3147123a0055aeacf8522ff388b0011c808fc0f6/packages/core/src/agent/agent.ts); [packages/cli/src/runtime.ts](https://github.com/colinqd/Harness/blob/3147123a0055aeacf8522ff388b0011c808fc0f6/packages/cli/src/runtime.ts); [packages/core/src/crew/runtime.ts](https://github.com/colinqd/Harness/blob/3147123a0055aeacf8522ff388b0011c808fc0f6/packages/core/src/crew/runtime.ts); [packages/core/src/thread/runtime.ts](https://github.com/colinqd/Harness/blob/3147123a0055aeacf8522ff388b0011c808fc0f6/packages/core/src/thread/runtime.ts); [packages/core/src/gate/gate.ts](https://github.com/colinqd/Harness/blob/3147123a0055aeacf8522ff388b0011c808fc0f6/packages/core/src/gate/gate.ts); [docs/architecture/automations.md](https://github.com/colinqd/Harness/blob/3147123a0055aeacf8522ff388b0011c808fc0f6/docs/architecture/automations.md); [docs/architecture/web-board.md](https://github.com/colinqd/Harness/blob/3147123a0055aeacf8522ff388b0011c808fc0f6/docs/architecture/web-board.md).

## Operational model

A coding session and separately scoped crew work cell can each deliver workspace outcomes. Subagents within a cell are not automatically separate S1s. The crew CLI invokes the runtime and returns a report; the generic thread CLI's providerRunner instead supplies no tools. The latter is not evidence that every thread can perform coding. The library exposes coordination and current-control paths without proving an installed autonomous metasystem. [packages/cli/src/crew.ts](https://github.com/colinqd/Harness/blob/3147123a0055aeacf8522ff388b0011c808fc0f6/packages/cli/src/crew.ts); [packages/cli/src/thread.ts](https://github.com/colinqd/Harness/blob/3147123a0055aeacf8522ff388b0011c808fc0f6/packages/cli/src/thread.ts); [docs/architecture/crew-protocol.md](https://github.com/colinqd/Harness/blob/3147123a0055aeacf8522ff388b0011c808fc0f6/docs/architecture/crew-protocol.md).

## S1 — Operations

- State: A
- Function: Transform tasks and workspaces into useful coding or investigation outcomes.
- Disturbance / variety regulated: Task uncertainty, tool errors and changing workspace contents.
- Decisive decision or feedback right: Choose next tool, arguments, response to results and when to finish.
- Decision owner: Provider-backed agent.
- Supporting / enforcement mechanisms: Agent.runTurn, tool registry, permission engine, hooks, sandbox, context manager, step limits.
- Closure path: Model call leads to authorized execution, persisted tool result and renewed model completion; final text or workspace result reaches caller.
- Boundary reachability: CLI constructs the agent; CrewRuntime.runCrew constructs the same Agent with tools and a task brief.
- Why this is / is not agent-owned: Removing the model leaves authorization and execution machinery but removes discretionary task choices.
- Evidence: [packages/core/src/agent/agent.ts](https://github.com/colinqd/Harness/blob/3147123a0055aeacf8522ff388b0011c808fc0f6/packages/core/src/agent/agent.ts); [packages/cli/src/runtime.ts](https://github.com/colinqd/Harness/blob/3147123a0055aeacf8522ff388b0011c808fc0f6/packages/cli/src/runtime.ts); [packages/core/src/crew/runtime.ts](https://github.com/colinqd/Harness/blob/3147123a0055aeacf8522ff388b0011c808fc0f6/packages/core/src/crew/runtime.ts); [tests/agent.test.ts](https://github.com/colinqd/Harness/blob/3147123a0055aeacf8522ff388b0011c808fc0f6/tests/agent.test.ts); [tests/cli-crew-demo.test.ts](https://github.com/colinqd/Harness/blob/3147123a0055aeacf8522ff388b0011c808fc0f6/tests/cli-crew-demo.test.ts)
- Basis: structural
- Confidence: high
- Caveats: Source-level enactment, not a live model performance result.


## S2 — Coordination

- State: C
- Function: Prevent destructive concurrent workspace edits and competing ownership claims.
- Disturbance / variety regulated: Concurrent writes to common checkout; competing claims to a crew unit.
- Decisive decision or feedback right: Choose workspace separation or explicitly transfer/claim unit ownership on conflict.
- Decision owner: Constructor/caller using first-party thread and crew APIs; no installed autonomous conflict-resolution actor demonstrated.
- Supporting / enforcement mechanisms: ThreadRuntime.prepareWorkspace creates separate Git branches/worktrees or independent directories; CrewRuntime claims, leases, transfer and rejection.
- Closure path: Cells run in allocated workspace; ownership transitions are recorded, with conflict rejection and reclaim after expiry affecting subsequent ownership operations.
- Boundary reachability: Shipped crew command calls CrewRuntime.spawn which calls ThreadRuntime.createThread; core exports claimOwner, transferOwner and renewOwner.
- Why this is / is not agent-owned: Isolation is automatic and ownership transfer requires a caller. The ordinary agent loop does not select conflict settlements.
- Distinct S1 units: Independently tasked crew agents with separate sessions and workspaces producing reports and artifacts.
- Inter-S1 disturbance: Overlapping changes and competing writer claims identified in orchestration and crew protocols.
- Attenuating coordination relation: Per-thread worktree separation plus explicit single-owner transfer and lease expiry/reclaim.
- Feedback into subsequent S1 behaviour: Subsequent tool actions are scoped to allocated workspace; conflicting ownership requests fail and later claims see changed ownership.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: Mechanism specifically addresses concurrent write interference, not simply passing tasks.
- Evidence: [docs/architecture/orchestration.md](https://github.com/colinqd/Harness/blob/3147123a0055aeacf8522ff388b0011c808fc0f6/docs/architecture/orchestration.md); [docs/architecture/crew-protocol.md](https://github.com/colinqd/Harness/blob/3147123a0055aeacf8522ff388b0011c808fc0f6/docs/architecture/crew-protocol.md); [packages/core/src/thread/runtime.ts](https://github.com/colinqd/Harness/blob/3147123a0055aeacf8522ff388b0011c808fc0f6/packages/core/src/thread/runtime.ts); [packages/core/src/crew/runtime.ts](https://github.com/colinqd/Harness/blob/3147123a0055aeacf8522ff388b0011c808fc0f6/packages/core/src/crew/runtime.ts); [packages/core/src/crew/validate.ts](https://github.com/colinqd/Harness/blob/3147123a0055aeacf8522ff388b0011c808fc0f6/packages/core/src/crew/validate.ts); [tests/thread-workspace.test.ts](https://github.com/colinqd/Harness/blob/3147123a0055aeacf8522ff388b0011c808fc0f6/tests/thread-workspace.test.ts); [tests/crew-lifecycle.test.ts](https://github.com/colinqd/Harness/blob/3147123a0055aeacf8522ff388b0011c808fc0f6/tests/crew-lifecycle.test.ts)
- Basis: structural
- Confidence: medium
- Caveats: Shared-workspace subagents lack independent write locks; lease state is not a universal filesystem permission guard. C credits the concrete constructor, not autonomous settlement.


## S3 — Inside-and-now control

- State: C
- Function: Regulate current commitments and shared execution capacity across operational threads.
- Disturbance / variety regulated: Too many active jobs, failed/stalled tasks, unresolved asks and competing current commitments.
- Decisive decision or feedback right: Choose capacity bound, cancel selected current job, or settle a reported exception.
- Decision owner: Composed controller/caller; first-party APIs expose specific decision and feedback path, but no standard autonomous controller choosing these actions from whole view is demonstrated.
- Supporting / enforcement mechanisms: ThreadRuntime.listThreads/getStatus, setMaxConcurrent, cancel, queue pump and resolveAsk; crew reports and cost aggregation.
- Closure path: Caller can inspect threads, choose concurrency limit or cancel live/queued job within same runtime; queue pumped and status returned. Ask resolution records decisions and wake events.
- Boundary reachability: Exported runtime is used by crew and thread CLI. A caller composing an in-process controller has view and action APIs without implementing new transport.
- Why this is / is not agent-owned: Runtime applies chosen capacity and cancellation, not discretionary whole-system allocation. CLI list/cancel does not demonstrate parent control of active jobs in another process; no P modifier.
- Whole-system current view: ThreadRuntime.listThreads and getStatus expose statuses, queue state and costs within runtime/workspace; crew reports provide conclusion, cost and exceptions.
- Current-control decision scope: Shared concurrency capacity, cancellation of commitments, exception settlement.
- Evidence: [packages/core/src/thread/runtime.ts](https://github.com/colinqd/Harness/blob/3147123a0055aeacf8522ff388b0011c808fc0f6/packages/core/src/thread/runtime.ts); [packages/cli/src/thread.ts](https://github.com/colinqd/Harness/blob/3147123a0055aeacf8522ff388b0011c808fc0f6/packages/cli/src/thread.ts); [packages/core/src/crew/runtime.ts](https://github.com/colinqd/Harness/blob/3147123a0055aeacf8522ff388b0011c808fc0f6/packages/core/src/crew/runtime.ts); [docs/architecture/multi-agent-threads.md](https://github.com/colinqd/Harness/blob/3147123a0055aeacf8522ff388b0011c808fc0f6/docs/architecture/multi-agent-threads.md); [tests/thread.test.ts](https://github.com/colinqd/Harness/blob/3147123a0055aeacf8522ff388b0011c808fc0f6/tests/thread.test.ts)
- Basis: structural
- Confidence: medium
- Caveats: Task permissions and change-gate approval are not sufficient independently for S3; cross-process live cancellation and autonomous selection not established.


## S3* — Complementary audit

- State: —
- Function: No distinct complementary audit judgment path demonstrated.
- Disturbance / variety regulated: Divergence between work report and actual workspace results.
- Decisive decision or feedback right: Not supplied as independent audit judgment.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Raw artifact reader, session logs, read-only board, routine checks and gate approval.
- Closure path: Routine checks block merge; no separate claim-relative audit owner or audit return path supplied.
- Why this is / is not agent-owned: Reading reports or inspecting files with a generic tool is not an independent audit function.
- Evidence: [packages/core/src/artifacts/validate.ts](https://github.com/colinqd/Harness/blob/3147123a0055aeacf8522ff388b0011c808fc0f6/packages/core/src/artifacts/validate.ts); [packages/core/src/gate/gate.ts](https://github.com/colinqd/Harness/blob/3147123a0055aeacf8522ff388b0011c808fc0f6/packages/core/src/gate/gate.ts); [docs/architecture/change-gate.md](https://github.com/colinqd/Harness/blob/3147123a0055aeacf8522ff388b0011c808fc0f6/docs/architecture/change-gate.md); [docs/architecture/observability-and-eval.md](https://github.com/colinqd/Harness/blob/3147123a0055aeacf8522ff388b0011c808fc0f6/docs/architecture/observability-and-eval.md); [docs/architecture/web-board.md](https://github.com/colinqd/Harness/blob/3147123a0055aeacf8522ff388b0011c808fc0f6/docs/architecture/web-board.md)
- Basis: structural
- Confidence: medium
- Caveats: Caller could compose independent reviewers; gate tests are routine acceptance checks.

### Absence scope

- Surfaces inspected: Agent, crew/report/artifact, gate, thread event and observability surfaces.
- Plausible first-party paths checked: Cold-start subagent, raw artifact read, gate checks and log replay.
- Why no material first-party path remains: Cold-start workers produce ordinary reports; artifact access is generic, gate checks are configured routine acceptance, evaluation runner is described as planned. No supplied independent claim-relative audit actor or specific audit decision route identified.


## S4 — Outside-and-then intelligence

- State: —
- Function: No supplied external-and-prospective adaptation loop established.
- Disturbance / variety regulated: Changing providers, tools and future workspace needs.
- Decisive decision or feedback right: No first-party prospective capability adaptation decision found.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Configurable provider, skills, memory, plugins and prompt automations.
- Closure path: Settings and memory affect turns; no demonstrated external/prospective option selection and return loop.
- Why this is / is not agent-owned: Task planning, periodic prompts and memory are not themselves S4.
- Evidence: [docs/architecture/automations.md](https://github.com/colinqd/Harness/blob/3147123a0055aeacf8522ff388b0011c808fc0f6/docs/architecture/automations.md); [docs/architecture/memory.md](https://github.com/colinqd/Harness/blob/3147123a0055aeacf8522ff388b0011c808fc0f6/docs/architecture/memory.md); [docs/architecture/plugins.md](https://github.com/colinqd/Harness/blob/3147123a0055aeacf8522ff388b0011c808fc0f6/docs/architecture/plugins.md); [docs/architecture/skills.md](https://github.com/colinqd/Harness/blob/3147123a0055aeacf8522ff388b0011c808fc0f6/docs/architecture/skills.md); [packages/core/src/agent/agent.ts](https://github.com/colinqd/Harness/blob/3147123a0055aeacf8522ff388b0011c808fc0f6/packages/core/src/agent/agent.ts)
- Basis: structural
- Confidence: medium
- Caveats: Generic scheduled task could implement S4 but is not that function.

### Absence scope

- Surfaces inspected: Agent instruction/memory injection, CLI extensions, provider and automation architecture.
- Plausible first-party paths checked: Periodic prompts, memory updates, skill/plugin selection, provider configuration, upstream roadmap.
- Why no material first-party path remains: These provide configurable capabilities and ordinary execution; roadmap concerns product development outside installation, no function-specific adaptation loop supplied.


## S5 — Policy and identity

- State: —
- Function: No runtime ultimate-policy or identity-level closure demonstrated.
- Disturbance / variety regulated: Conflicts of purpose, acceptable risk and future direction.
- Decisive decision or feedback right: No supplied ultimate-policy adjudication route.
- Decision owner: None established.
- Supporting / enforcement mechanisms: System prompts, layered instructions, safety policy, operator permission approvals and crew asks.
- Closure path: Task decisions and limits affect operation, but no identity-level issue-to-authority-to-operation loop.
- Why this is / is not agent-owned: Configuring and enforcing policy does not establish S5; ordinary crew asks do not identify legitimate ultimate-policy authority.
- Evidence: [packages/core/src/agent/agent.ts](https://github.com/colinqd/Harness/blob/3147123a0055aeacf8522ff388b0011c808fc0f6/packages/core/src/agent/agent.ts); [docs/architecture/permissions.md](https://github.com/colinqd/Harness/blob/3147123a0055aeacf8522ff388b0011c808fc0f6/docs/architecture/permissions.md); [docs/architecture/instructions.md](https://github.com/colinqd/Harness/blob/3147123a0055aeacf8522ff388b0011c808fc0f6/docs/architecture/instructions.md); [packages/core/src/crew/runtime.ts](https://github.com/colinqd/Harness/blob/3147123a0055aeacf8522ff388b0011c808fc0f6/packages/core/src/crew/runtime.ts); [docs/architecture/crew-protocol.md](https://github.com/colinqd/Harness/blob/3147123a0055aeacf8522ff388b0011c808fc0f6/docs/architecture/crew-protocol.md)
- Basis: structural
- Confidence: medium
- Caveats: Operator can impose constraints without supplied policy governance loop.

### Absence scope

- Surfaces inspected: Instructions, permissions, crew asks, gate and CLI operation.
- Plausible first-party paths checked: User approvals, crew escalation and configuration changes.
- Why no material first-party path remains: These address immediate task/access decisions and static configuration; none defines runtime ultimate-policy matter, legitimate authority and returned governance.


## Recursion

Nested work cells and subagents are present; complete local metasystems at lower recursion levels not established.

## Variety and escalation

Tool results and error states feed model decisions; permission and budget bounds attenuate variety. Crew asks and failure reports expose exceptions; no distinct algedonic channel or full viability claim established.

## Evidence gaps

Static inspection of pinned tree and first-party tests, not execution with live providers. No independent secondary semantic audit performed. No verified repository-level license grant; no upstream code redistribution. Ownership paths for S2 and S3 require composition and are not credited as autonomous closures.
