---
harness_id: agentharness-simhadriuttareni
project_name: AgentHarness (simhadriuttareni)
repository: https://github.com/simhadriuttareni/AgentHarness
review_ref: a4ebc0751b61a745e887efafc038ebe4df08b3fa
reviewed_at: 2026-12-17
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
# AgentHarness (simhadriuttareni)

## Review boundary

- System in focus: One first-party Research Brief Agent harness deployment, assessed at its individual run operational boundary within the API service.
- Purpose and identity: Execute a supplied research-brief task with explicit bounded tool decisions, recorded results and optional gated publish.
- Relevant environment: User goals, seeded document corpus, model endpoint, tool errors and confirmations.
- Standard-distribution boundary: Native API/orchestrator, model adapter, storage and UI for runs; native MCP server as a tool-only adjacent surface; external model/client excluded.
- Credited operating / distribution surfaces: Groq provider mode, bounded run loop, typed tool registry, confirmation endpoint, run history, feedback and metrics.
- Adjacent first-party surfaces excluded from ownership: Mock deterministic CI/demo path, eval/development assets, standalone MCP tool server external clients and hosted infrastructure are not another autonomous organizational mode.
- First-party operating / deployment modes considered: Groq explicitly selectable real-provider mode; mock is scripted demo/test fallback; three task patterns are parameters, not distinct organizational owners.
- Recursion level: Run-level task agent, API permits independent requests but no demonstrated coordinated multi-unit organization.
- Reviewed revision: a4ebc0751b61a745e887efafc038ebe4df08b3fa
- Observation date: 2026-12-17
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

FastAPI exposes run/confirmation, persisted trace/history/feedback and metrics. The loop creates a per-run budget and scratchpad, queries its selected provider, validates tool arguments, invokes registered tools and saves the outcome. Groq returns a structured action/final choice; mock is deterministic. Standalone MCP wraps four builtin tools directly and does not inherit the orchestrator's confirmation path.

## Operational model

A request chooses provider, pattern and budgets. Groq selects a tool and arguments or final/refusal; the host checks budget, validates and runs the tool, logs its outcome and advances history. The scratchpad is populated but the native Groq prompt uses only history length, not serialized results, so actual observation reaches host guards rather than model content. Irreversible publish in the orchestrator stops for bound token approval; separate MCP wrapper calls builtin directly. Do not equate these modes' guard properties.

## S1 — Operations

- State: A
- Function: Perform the supplied research-brief run.
- Disturbance / variety regulated: Goal variation, tool selection and execution errors, injection flag and budget exhaustion.
- Decisive decision or feedback right: Model chooses action/tool/arguments or final/refusal.
- Decision owner: Groq model via native provider; host gates selected decisions.
- Supporting / enforcement mechanisms: Budget guard, registry validation, tool handler, injection test, history progression and persisted run.
- Closure path: Goal -> provider decision -> actual tool invocation -> scratch/history and host guards -> provider next decision or termination.
- Why this is / is not agent-owned: Model has real discretionary operational choice despite weak feedback; mock alone would not meet autonomous actor threshold.
- Boundary reachability: Native RunRequest accepts groq; get_provider selects GroqProvider and run_agent invokes decide, parses model tool choice and calls registered handlers.
- Evidence: [src/agentharness/api/routes.py](https://github.com/simhadriuttareni/AgentHarness/blob/a4ebc0751b61a745e887efafc038ebe4df08b3fa/src/agentharness/api/routes.py#L77-L92); [src/agentharness/core/orchestrator.py](https://github.com/simhadriuttareni/AgentHarness/blob/a4ebc0751b61a745e887efafc038ebe4df08b3fa/src/agentharness/core/orchestrator.py#L60-L105); [src/agentharness/providers/groq_provider.py](https://github.com/simhadriuttareni/AgentHarness/blob/a4ebc0751b61a745e887efafc038ebe4df08b3fa/src/agentharness/providers/groq_provider.py#L87-L129); [src/agentharness/core/orchestrator.py](https://github.com/simhadriuttareni/AgentHarness/blob/a4ebc0751b61a745e887efafc038ebe4df08b3fa/src/agentharness/core/orchestrator.py#L152-L180); [src/agentharness/core/orchestrator.py](https://github.com/simhadriuttareni/AgentHarness/blob/a4ebc0751b61a745e887efafc038ebe4df08b3fa/src/agentharness/core/orchestrator.py#L204-L250); [src/agentharness/tools/builtin.py](https://github.com/simhadriuttareni/AgentHarness/blob/a4ebc0751b61a745e887efafc038ebe4df08b3fa/src/agentharness/tools/builtin.py#L106-L113)
- Basis: structural
- Confidence: high
- Caveats: Groq prompt only includes goal/pattern/history length and cache key depends on history length; actual scratch/results not serialized to model. Host inspection/termination and iterative decision/action nevertheless present. No claim of robust grounded research, hard timing guarantees or real model trial. Mock is scripted.

## S2 — Coordination

- State: —
- Function: Coordinate distinct operational S1 units.
- Disturbance / variety regulated: Potential competing API runs or concurrent tool use.
- Decisive decision or feedback right: No inter-unit organizational coordination right.
- Decision owner: Independent run loops and fixed process-wide tool cache.
- Supporting / enforcement mechanisms: Per-run budgets, shared persistence and tool idempotency.
- Closure path: One request -> own loop; tool cache may reuse same args, no coordinated revision between runs.
- Why this is / is not agent-owned: Tool reuse and concurrent requests are not S2-specific coordination.
- Evidence: [src/agentharness/core/orchestrator.py](https://github.com/simhadriuttareni/AgentHarness/blob/a4ebc0751b61a745e887efafc038ebe4df08b3fa/src/agentharness/core/orchestrator.py#L40-L75); [src/agentharness/api/routes.py](https://github.com/simhadriuttareni/AgentHarness/blob/a4ebc0751b61a745e887efafc038ebe4df08b3fa/src/agentharness/api/routes.py#L77-L113); [src/agentharness/tools/sandbox.py](https://github.com/simhadriuttareni/AgentHarness/blob/a4ebc0751b61a745e887efafc038ebe4df08b3fa/src/agentharness/tools/sandbox.py#L26-L35); [src/agentharness/mcp_server/server.py](https://github.com/simhadriuttareni/AgentHarness/blob/a4ebc0751b61a745e887efafc038ebe4df08b3fa/src/agentharness/mcp_server/server.py#L15-L40)
- Basis: structural
- Confidence: high
- Caveats: No multi-agent runtime credited from multiple independent requests.

### Absence scope

- Surfaces inspected: API run paths, orchestrator lifecycle, tool execution/cache and MCP wrapper.
- Plausible first-party paths checked: Shared tool state and idempotency, concurrent requests, pattern selection.
- Why no material first-party path remains: No distinct collaborating S1s or inter-run disturbance/coordination/feedback control path beyond generic shared infrastructure.

## S3 — Inside-and-now control

- State: —
- Function: Current whole-system operational allocation/intervention.
- Disturbance / variety regulated: Budget use, approval of irreversible action and errors.
- Decisive decision or feedback right: No aggregate current-control decision/return relation; per-run budget/confirmation only.
- Decision owner: Requesting user sets task parameters and approval; host enforces fixed caps.
- Supporting / enforcement mechanisms: Metrics/history read endpoints, guard and confirmation token.
- Closure path: Operator launches or approves/rejects one task; next action changes that run, not control across operating units.
- Why this is / is not agent-owned: Task-scoped approval is not whole-system S3; monitoring alone has no governing return path.
- Evidence: [src/agentharness/api/routes.py](https://github.com/simhadriuttareni/AgentHarness/blob/a4ebc0751b61a745e887efafc038ebe4df08b3fa/src/agentharness/api/routes.py#L77-L92); [src/agentharness/api/routes.py](https://github.com/simhadriuttareni/AgentHarness/blob/a4ebc0751b61a745e887efafc038ebe4df08b3fa/src/agentharness/api/routes.py#L116-L142); [src/agentharness/api/routes.py](https://github.com/simhadriuttareni/AgentHarness/blob/a4ebc0751b61a745e887efafc038ebe4df08b3fa/src/agentharness/api/routes.py#L168-L170); [src/agentharness/core/budget.py](https://github.com/simhadriuttareni/AgentHarness/blob/a4ebc0751b61a745e887efafc038ebe4df08b3fa/src/agentharness/core/budget.py#L27-L47); [src/agentharness/core/orchestrator.py](https://github.com/simhadriuttareni/AgentHarness/blob/a4ebc0751b61a745e887efafc038ebe4df08b3fa/src/agentharness/core/orchestrator.py#L253-L306); [src/agentharness/storage/sqlite_store.py](https://github.com/simhadriuttareni/AgentHarness/blob/a4ebc0751b61a745e887efafc038ebe4df08b3fa/src/agentharness/storage/sqlite_store.py#L246-L276)
- Basis: structural
- Confidence: high
- Caveats: Not a claim approval is ineffective; only its organizational scope is local task execution.

### Absence scope

- Surfaces inspected: Run API and UI controls, budget guard, confirm endpoint, list/metrics endpoints.
- Plausible first-party paths checked: Launch parameters, pending irreversible action, summary and operator feedback.
- Why no material first-party path remains: Whole-service metrics are historical; no explicit cross-run current intervention or whole-system resource allocation decision closes.

## S3* — Complementary audit

- State: —
- Function: Complementary audit of operational reality.
- Disturbance / variety regulated: Wrong result or unsafe action could differ from recorded status.
- Decisive decision or feedback right: No audit-specific independent judgment and control return path; feedback is stored generic user rating.
- Decision owner: Task-local verifier/guards and user rating submission.
- Supporting / enforcement mechanisms: Run trace, tool result records, feedback store, evaluation report read endpoint.
- Closure path: Task verifier stops current run; user rating is persisted/displayed and counted, not consumed by an audit-to-control loop.
- Why this is / is not agent-owned: Routine verification, generic feedback and trace viewing do not establish complementary audit construction.
- Evidence: [src/agentharness/core/orchestrator.py](https://github.com/simhadriuttareni/AgentHarness/blob/a4ebc0751b61a745e887efafc038ebe4df08b3fa/src/agentharness/core/orchestrator.py#L124-L150); [src/agentharness/core/orchestrator.py](https://github.com/simhadriuttareni/AgentHarness/blob/a4ebc0751b61a745e887efafc038ebe4df08b3fa/src/agentharness/core/orchestrator.py#L234-L250); [src/agentharness/api/routes.py](https://github.com/simhadriuttareni/AgentHarness/blob/a4ebc0751b61a745e887efafc038ebe4df08b3fa/src/agentharness/api/routes.py#L154-L186); [src/agentharness/storage/sqlite_store.py](https://github.com/simhadriuttareni/AgentHarness/blob/a4ebc0751b61a745e887efafc038ebe4df08b3fa/src/agentharness/storage/sqlite_store.py#L236-L276); [frontend/components/TraceInspector/FeedbackWidget.tsx](https://github.com/simhadriuttareni/AgentHarness/blob/a4ebc0751b61a745e887efafc038ebe4df08b3fa/frontend/components/TraceInspector/FeedbackWidget.tsx#L36-L62)
- Basis: structural
- Confidence: high
- Caveats: Feedback can be useful evidence for a future audit; no audit-qualified closure inferred.

### Absence scope

- Surfaces inspected: Verifier/injection gate, trace inspector, feedback widget/storage, metrics and eval report path; tracked eval runner/gate/results at pin are empty blobs.
- Plausible first-party paths checked: Separate human ratings and optional reasons, historical eval summaries, trace review.
- Why no material first-party path remains: Generic reported rating is a real external signal but no shipped complementary audit judgment/decision path beyond persistence and counts; evaluation execution cannot be credited from empty assets and adjacent CI.

## S4 — Outside-and-then intelligence

- State: —
- Function: Prospective external intelligence and future capability adaptation.
- Disturbance / variety regulated: Potential new external information or repeated failures.
- Decisive decision or feedback right: No prospective capability adaptation decision.
- Decision owner: Current run model and static configuration.
- Supporting / enforcement mechanisms: Seeded retrieval, per-run scratch, historical metrics, feedback store.
- Closure path: Retrieved document informs task (host scratch; limited model context); feedback persists without adaptation consumer.
- Why this is / is not agent-owned: Search is S1 task input, not future capability choice.
- Evidence: [DECISIONS.md](https://github.com/simhadriuttareni/AgentHarness/blob/a4ebc0751b61a745e887efafc038ebe4df08b3fa/DECISIONS.md#L16-L31); [src/agentharness/tools/doc_search.py](https://github.com/simhadriuttareni/AgentHarness/blob/a4ebc0751b61a745e887efafc038ebe4df08b3fa/src/agentharness/tools/doc_search.py#L59-L83); [src/agentharness/core/orchestrator.py](https://github.com/simhadriuttareni/AgentHarness/blob/a4ebc0751b61a745e887efafc038ebe4df08b3fa/src/agentharness/core/orchestrator.py#L60-L75); [src/agentharness/storage/sqlite_store.py](https://github.com/simhadriuttareni/AgentHarness/blob/a4ebc0751b61a745e887efafc038ebe4df08b3fa/src/agentharness/storage/sqlite_store.py#L236-L276); [src/agentharness/api/routes.py](https://github.com/simhadriuttareni/AgentHarness/blob/a4ebc0751b61a745e887efafc038ebe4df08b3fa/src/agentharness/api/routes.py#L173-L186)
- Basis: structural
- Confidence: high
- Caveats: No new capability or published eval evidence inferred from README.

### Absence scope

- Surfaces inspected: Seeded document tool, per-run state, feedback and eval report path; no implementation in tracked eval runner/gate.
- Plausible first-party paths checked: Feedback aggregation, evaluation and model/pattern selection.
- Why no material first-party path remains: No externally/future relevant adaptation option generation and return path; model selection per request and generic persistence are not S4.

## S5 — Policy and identity

- State: —
- Function: Decide ultimate policy and identity.
- Disturbance / variety regulated: Potential requests to publish or to exceed safety constraints.
- Decisive decision or feedback right: No identity/policy dispute resolution or returned ultimate decision loop.
- Decision owner: Fixed tool/risk scheme and request-specific user approval.
- Supporting / enforcement mechanisms: Token-bound irreversible gate, static registry and request schemas.
- Closure path: User approve/reject -> single tool execute/stop; policy itself remains fixed.
- Why this is / is not agent-owned: Local consent right governs action, not harness purpose or ultimate policy.
- Evidence: [src/agentharness/core/orchestrator.py](https://github.com/simhadriuttareni/AgentHarness/blob/a4ebc0751b61a745e887efafc038ebe4df08b3fa/src/agentharness/core/orchestrator.py#L182-L202); [src/agentharness/core/orchestrator.py](https://github.com/simhadriuttareni/AgentHarness/blob/a4ebc0751b61a745e887efafc038ebe4df08b3fa/src/agentharness/core/orchestrator.py#L253-L306); [src/agentharness/api/schemas.py](https://github.com/simhadriuttareni/AgentHarness/blob/a4ebc0751b61a745e887efafc038ebe4df08b3fa/src/agentharness/api/schemas.py#L9-L31); [src/agentharness/tools/builtin.py](https://github.com/simhadriuttareni/AgentHarness/blob/a4ebc0751b61a745e887efafc038ebe4df08b3fa/src/agentharness/tools/builtin.py#L106-L113); [src/agentharness/mcp_server/server.py](https://github.com/simhadriuttareni/AgentHarness/blob/a4ebc0751b61a745e887efafc038ebe4df08b3fa/src/agentharness/mcp_server/server.py#L20-L40)
- Basis: structural
- Confidence: high
- Caveats: MCP publish wrapper calls builtin directly, not the orchestrator gate; no cross-surface safety guarantee inferred.

### Absence scope

- Surfaces inspected: Approval gate, tool registry, API budgets/patterns, MCP tool-only entry point.
- Plausible first-party paths checked: Operational publication approval and configurable budget/pattern; maintainer decision log.
- Why no material first-party path remains: No shipped runtime identity/ultimate policy escalation with legitimate owner and returned governance; separate MCP path is not a new identity-policy mode.

## Recursion

Each API request instantiates one operational run; multiple independent requests and tool wrappers are not demonstrated viable sub-organizations. The model endpoint is an external dependency, not an independently governing harness unit.

## Variety and escalation

Fixed budgets, validation, idempotency, injection checks and confirmation gates shape operational variety. The model chooses tools but is not given scratch contents in its native Groq prompt, a material limitation of the observation loop. User review and metrics expose outcomes without established higher-order feedback closure.

## Evidence gaps

Static analysis only; no live Groq request or hosted demo used. At the frozen revision docs/architecture.md, evals/run_eval.py, scripts/ci_eval_gate.py and evals/results/eval_table.json are empty tracked blobs; no published evaluation or CI-gate performance credited. PgStore probes Postgres but subclasses SQLite; no independent Postgres persistence claim. The actual MCP publish wrapper lacks orchestrator confirmation enforcement, so README guarantees are not universal. Groq ignores scratch content; operational autonomy refers to model-selected actions, not proven research quality.

