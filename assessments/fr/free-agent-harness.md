---
harness_id: free-agent-harness
project_name: Free Agent Harness
repository: https://github.com/manhduonghn/free-agent-harness
review_ref: 506a93c2c89ccacfcf4ec45f65c273995ebc7b21
reviewed_at: 2026-12-09
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: —
autonomy_s3: —
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---
# Free Agent Harness

## Review boundary

- System in focus: Shipped Python and Rust agent hosts and their interactive/server execution paths.
- Purpose and identity: Run coding and general tool-using sessions against accessible model providers.
- Relevant environment: User workspace, model-provider APIs, local shell and human operator.
- Standard-distribution boundary: Python harness, Rust host, built-in tools, configuration and shipped web UI.
- Credited operating / distribution surfaces: CLI run/chat and HTTP sessions; source-level tool feedback loop.
- Adjacent first-party surfaces excluded from ownership: Development roadmap, CI, packaging and future subagent plans.
- First-party operating / deployment modes considered: Python CLI and serve; Rust run and serve, build and read-only plan modes.
- Recursion level: One operational agent session; server provides multiple independent sessions, not a demonstrated collective agent organization.
- Reviewed revision: 506a93c2c89ccacfcf4ec45f65c273995ebc7b21
- Observation date: 2026-12-09
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Python agent.run_turn and Rust agent.run/run_session call a model with a system prompt and tool schemas, execute its selected tools, return results and continue. Router fallback and provider health implement deterministic quota/cooldown mechanisms. Server sessions hold separate queues and histories; HTTP controls select model, agent mode, interrupt or return permission/form answers. [harness/agent.py](https://github.com/manhduonghn/free-agent-harness/blob/506a93c2c89ccacfcf4ec45f65c273995ebc7b21/harness/agent.py), [harness/serve.py](https://github.com/manhduonghn/free-agent-harness/blob/506a93c2c89ccacfcf4ec45f65c273995ebc7b21/harness/serve.py), [rust/crates/harness-host/src/agent.rs](https://github.com/manhduonghn/free-agent-harness/blob/506a93c2c89ccacfcf4ec45f65c273995ebc7b21/rust/crates/harness-host/src/agent.rs), [rust/crates/harness-host/src/serve.rs](https://github.com/manhduonghn/free-agent-harness/blob/506a93c2c89ccacfcf4ec45f65c273995ebc7b21/rust/crates/harness-host/src/serve.rs).

## Operational model

A model chooses tool actions within one user task and receives actual execution results. Runtime constraints and operator permission settings bound the actor; multiple independent sessions do not themselves establish an organizational hierarchy.

## S1 — Operations

- State: A
- Function: Execute the requested workspace task and respond.
- Disturbance / variety regulated: Tool failures, workspace state and task-specific information.
- Decisive decision or feedback right: Model selects tool, arguments and subsequent response or repair.
- Decision owner: Runtime model acting on session context.
- Supporting / enforcement mechanisms: ToolRuntime, path guards, approval modes, router, step limits and session events.
- Closure path: Agent executes selected calls, appends results, reconstructs messages and continues or returns.
- Boundary reachability: Shipped Python run_turn and Rust run/run_session, including build mode.
- Why this is / is not agent-owned: Model chooses the work actions; runtime executes and constrains them.
- Evidence: [harness/agent.py](https://github.com/manhduonghn/free-agent-harness/blob/506a93c2c89ccacfcf4ec45f65c273995ebc7b21/harness/agent.py); [harness/tools.py](https://github.com/manhduonghn/free-agent-harness/blob/506a93c2c89ccacfcf4ec45f65c273995ebc7b21/harness/tools.py); [rust/crates/harness-host/src/agent.rs](https://github.com/manhduonghn/free-agent-harness/blob/506a93c2c89ccacfcf4ec45f65c273995ebc7b21/rust/crates/harness-host/src/agent.rs).
- Basis: structural
- Confidence: high
- Caveats: Source inspection; no live provider call.

## S2 — Coordination

- State: —
- Function: Inter-operational-unit conflict regulation is not established.
- Disturbance / variety regulated: Individual session ordering and provider availability are handled locally.
- Decisive decision or feedback right: No established inter-S1 coordination right.
- Decision owner: None evidenced.
- Supporting / enforcement mechanisms: Per-session queue, locks, provider quota and deterministic fallback.
- Closure path: Queue feeds its own worker, not a cross-unit resolution loop.
- Why this is / is not agent-owned: Independent sessions and model fallback do not constitute coordinating a collective task.
- Evidence: [harness/serve.py](https://github.com/manhduonghn/free-agent-harness/blob/506a93c2c89ccacfcf4ec45f65c273995ebc7b21/harness/serve.py); [harness/health.py](https://github.com/manhduonghn/free-agent-harness/blob/506a93c2c89ccacfcf4ec45f65c273995ebc7b21/harness/health.py); [rust/crates/harness-host/src/serve.rs](https://github.com/manhduonghn/free-agent-harness/blob/506a93c2c89ccacfcf4ec45f65c273995ebc7b21/rust/crates/harness-host/src/serve.rs); [docs/07-lo-trinh-va-api.md](https://github.com/manhduonghn/free-agent-harness/blob/506a93c2c89ccacfcf4ec45f65c273995ebc7b21/docs/07-lo-trinh-va-api.md).
- Basis: structural
- Confidence: high
- Caveats: Multiple sessions can be run by an operator; no cross-unit orchestration demonstrated.

### Absence scope

- Surfaces inspected: Session workers, queue/create paths, health reserve, Rust server/router and roadmap.
- Plausible first-party paths checked: Session concurrency, provider quotas and planned multi-agent task tool.
- Why no material first-party path remains: Queues serialize within each session; health admission is deterministic provider protection and is instantiated per agent/router, not organizational mutual adjustment; multi-agent task is expressly future work.

## S3 — Inside-and-now control

- State: —
- Function: Whole-system operational resource or commitment regulation is not established.
- Disturbance / variety regulated: Session cancellation, step/request limits and provider failures.
- Decisive decision or feedback right: No whole-system current-control right established.
- Decision owner: Runtime and operator set local execution constraints.
- Supporting / enforcement mechanisms: Health routing, approval, active IDs, interrupt and model selection.
- Closure path: Local execution proceeds, waits or stops; no system-wide commitment adjudication.
- Why this is / is not agent-owned: Static limits and local tool approvals do not establish S3 ownership.
- Evidence: [harness/agent.py](https://github.com/manhduonghn/free-agent-harness/blob/506a93c2c89ccacfcf4ec45f65c273995ebc7b21/harness/agent.py); [harness/serve.py](https://github.com/manhduonghn/free-agent-harness/blob/506a93c2c89ccacfcf4ec45f65c273995ebc7b21/harness/serve.py); [harness/config.py](https://github.com/manhduonghn/free-agent-harness/blob/506a93c2c89ccacfcf4ec45f65c273995ebc7b21/harness/config.py); [rust/crates/harness-host/src/router.rs](https://github.com/manhduonghn/free-agent-harness/blob/506a93c2c89ccacfcf4ec45f65c273995ebc7b21/rust/crates/harness-host/src/router.rs).
- Basis: structural
- Confidence: high
- Caveats: Operator can manage independent sessions, not evidenced as a returned decision over a shared operational whole.

### Absence scope

- Surfaces inspected: Python/Rust agent, serve, configuration, health and router.
- Plausible first-party paths checked: Provider quota, route selection, session list, interrupt, permission/form and model/mode change.
- Why no material first-party path remains: These constrain or select individual execution and provider calls; no collective resource bargaining or commitment control path.

## S3* — Complementary audit

- State: —
- Function: Independent corrective sampling of operational outcomes is not established.
- Disturbance / variety regulated: Ordinary tool failures and transcript visibility.
- Decisive decision or feedback right: No independent auditor judgment.
- Decision owner: None evidenced beyond the acting model and operator viewing logs.
- Supporting / enforcement mechanisms: Session events, replay, tool results and tests.
- Closure path: Tool feedback goes to the same acting model.
- Why this is / is not agent-owned: Self-checks and replay are not an independent direct audit with returned corrective decision.
- Evidence: [harness/session.py](https://github.com/manhduonghn/free-agent-harness/blob/506a93c2c89ccacfcf4ec45f65c273995ebc7b21/harness/session.py); [harness/agent.py](https://github.com/manhduonghn/free-agent-harness/blob/506a93c2c89ccacfcf4ec45f65c273995ebc7b21/harness/agent.py); [rust/crates/harness-host/src/session.rs](https://github.com/manhduonghn/free-agent-harness/blob/506a93c2c89ccacfcf4ec45f65c273995ebc7b21/rust/crates/harness-host/src/session.rs); [docs/07-lo-trinh-va-api.md](https://github.com/manhduonghn/free-agent-harness/blob/506a93c2c89ccacfcf4ec45f65c273995ebc7b21/docs/07-lo-trinh-va-api.md).
- Basis: structural
- Confidence: high
- Caveats: Logs may enable externally designed auditing.

### Absence scope

- Surfaces inspected: Session/replay, agent execution, HTTP event and message routes, tool feedback and roadmap.
- Plausible first-party paths checked: Replay/audit event API, tests and tool-result feedback.
- Why no material first-party path remains: No separate verifier actor or first-party corrective audit contract is supplied; roadmap audit refers to event access.

## S4 — Outside-and-then intelligence

- State: —
- Function: No evidenced prospective adaptation of harness capability.
- Disturbance / variety regulated: Missing local tools and provider availability during current task execution.
- Decisive decision or feedback right: No prospective adaptation decision path.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Brain environment report, model catalog, health statistics and fallback.
- Closure path: Current-session advice and provider routing; no prospective capability update.
- Why this is / is not agent-owned: Sensing current environment and retrying an alternative model do not establish S4.
- Evidence: [harness/brain.py](https://github.com/manhduonghn/free-agent-harness/blob/506a93c2c89ccacfcf4ec45f65c273995ebc7b21/harness/brain.py); [harness/router.py](https://github.com/manhduonghn/free-agent-harness/blob/506a93c2c89ccacfcf4ec45f65c273995ebc7b21/harness/router.py); [rust/crates/harness-host/src/brain.rs](https://github.com/manhduonghn/free-agent-harness/blob/506a93c2c89ccacfcf4ec45f65c273995ebc7b21/rust/crates/harness-host/src/brain.rs); [docs/07-lo-trinh-va-api.md](https://github.com/manhduonghn/free-agent-harness/blob/506a93c2c89ccacfcf4ec45f65c273995ebc7b21/docs/07-lo-trinh-va-api.md).
- Basis: structural
- Confidence: high
- Caveats: Maintainer roadmap is adjacent development, not an operating adaptation loop.

### Absence scope

- Surfaces inspected: Brain, router, model catalog/config, server model selection and development roadmap.
- Plausible first-party paths checked: Tool discovery/install advice, provider fallback, model selection and future work.
- Why no material first-party path remains: Current task adaptation and routing do not generate and return prospective capability decisions to S3.

## S5 — Policy and identity

- State: —
- Function: No established identity or ultimate-policy issue resolution.
- Disturbance / variety regulated: Tool permissions, workspace instructions and model settings.
- Decisive decision or feedback right: No identity-policy feedback right.
- Decision owner: Operator supplies configuration; no demonstrated S5 closure.
- Supporting / enforcement mechanisms: ApprovalGate, plan/build modes and workspace instruction loading.
- Closure path: Permission replies govern tool execution, not identity or ultimate-policy adjudication.
- Why this is / is not agent-owned: Configuration and user approval are constraints, not evidence of an organizational policy loop.
- Evidence: [harness/tools.py](https://github.com/manhduonghn/free-agent-harness/blob/506a93c2c89ccacfcf4ec45f65c273995ebc7b21/harness/tools.py); [harness/config.py](https://github.com/manhduonghn/free-agent-harness/blob/506a93c2c89ccacfcf4ec45f65c273995ebc7b21/harness/config.py); [harness/brain.py](https://github.com/manhduonghn/free-agent-harness/blob/506a93c2c89ccacfcf4ec45f65c273995ebc7b21/harness/brain.py); [harness/serve.py](https://github.com/manhduonghn/free-agent-harness/blob/506a93c2c89ccacfcf4ec45f65c273995ebc7b21/harness/serve.py).
- Basis: structural
- Confidence: high
- Caveats: No claim about externally composed governance.

### Absence scope

- Surfaces inspected: Approval, config, workspace instructions, server form and permission replies.
- Plausible first-party paths checked: Plan mode, full-auto mode, operator permission and model/mode changes.
- Why no material first-party path remains: None establishes a raised identity/ultimate-policy issue, decisive adjudication and return into operational policy.

## Recursion

Multiple sessions are hosted independently. The roadmap marks multi-agent task/subagent orchestration as future work; no recursive organizational unit established at the reviewed boundary.

## Variety and escalation

Tool results return local variety to the model. Provider errors, quotas, cancellation and authorization gates bound the operational loop. User questions and permission replies can resolve local uncertainty.

## Evidence gaps

Static repository inspection only. No live model execution, independent replication or claim about externally composed extensions. Python and Rust modes were assessed from their shipped source; future roadmap items were not credited.
