---
harness_id: agent-memory-harness
project_name: Agent Memory Harness
repository: https://github.com/Amitkumar4920/Agent-memory-harness
review_ref: 1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0
reviewed_at: 2026-12-25
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: —
autonomy_s3: P
autonomy_s3_star: A
autonomy_s4: P
autonomy_s5: —
---

# Agent Memory Harness

## Review boundary

- System in focus: First-party enterprise question-answering agent service and its memory/LLMOps control surfaces.
- Purpose and identity: Respond to domain requests using SOPs, per-user stored knowledge and bounded domain tools, with feedback for service release management.
- Relevant environment: Users, account data, provider endpoint, PostgreSQL and vector/fallback embeddings, in-process demo domains, service operator.
- Standard-distribution boundary: FastAPI/UI, CLI demo, AgentHarness, memory modules, tool loop, judge/observer/diagnosis/gate/release, configuration.
- Credited operating / distribution surfaces: AppState live provider mode with actual tools and database, optional eval, supported operator release creation/promotion/rollback; offline fixed replies are not independent agent execution.
- Adjacent first-party surfaces excluded from ownership: Source repository maintenance, future CI benchmarks, external provider and external CRM/payment systems not wired.
- First-party operating / deployment modes considered: Web/backend initialized live with key, offline demo, direct library composition, main demonstration runner, operator-controlled releases and memory consolidation.
- Recursion level: One enterprise agent service spanning runs, not enterprise-wide finance/CRM/scheduling organizations.
- Reviewed revision: 1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0
- Observation date: 2026-12-25
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

AppState initializes separate Q&A, summarizer and judge role calls (same provider instance in live mode, fixed stubs offline); it initializes PostgreSQL memory/trace schemas, config, default registry, persistent episodic and semantic layers and in-process ReleaseStore. Agent.run retrieves SOP and semantic/episodic data under active ReleaseConfig, calls model.generate with tool definitions, runs model-selected tools under allowlist and loop guardrails and passes returned tool messages back. The default domain backend stores example calendar/CRM/invoice data in memory, not a live external business system. Output redaction and save_turn precede thresholded memory consolidation: a separate summarizer extracts durable facts which are deduplicated and stored for later context retrieval. Actual tool results, timings, errors and prompt/reply enter RunTrace. API persists trace and by default calls LLMOpsPipeline, whose separate evaluator sees recorded operational outputs, Observer computes health and Diagnoser proposes fixed recommendations. The gate checks quality and health. UI can create new prompt/retrieval configuration, force promote and roll back active releases; later runs resolve that pointer.

Important evidence identity caveat: main.run_demo executes the active release before constructing a candidate and passes that earlier trace plus candidate id to process_trace; gate does not verify candidate id equals trace.release_id. Normal API chat runs active release and stores pass under trace release id; UI force promotion explicitly bypasses gate. Library tests construct candidate-aligned synthetic traces, but do not repair the demo binding or prove live candidate validation. Thus no claim that automatic candidate release is prospectively validated.

Primary architecture sources: [src/api.py](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/src/api.py); [src/main.py](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/src/main.py); [src/harness/agent.py](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/src/harness/agent.py); [src/harness/llm.py](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/src/harness/llm.py); [src/harness/tools.py](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/src/harness/tools.py); [src/harness/context_ram.py](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/src/harness/context_ram.py); [src/memory/consolidator.py](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/src/memory/consolidator.py); [src/llmops/evals.py](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/src/llmops/evals.py); [src/llmops/gate.py](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/src/llmops/gate.py); [src/llmops/diagnose.py](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/src/llmops/diagnose.py); [src/llmops/release.py](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/src/llmops/release.py); [frontend/app.js](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/frontend/app.js); [DOCUMENTATION.md](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/DOCUMENTATION.md).

## Operational model

Model-directed enterprise assistance and memory extraction are productive roles; database, routing and tool mechanisms transport and enforce outputs. Evaluator takes complementary operational observations from recorded tool executions, distinct from answer alone, returning scores to a gate and operator. Parent operator controls active configuration rollback and later capability release decisions; diagnostics support but do not own those decisions.

## S1 — Operations

- State: A
- Function: Respond to enterprise operations requests and perform bounded domain actions; extract durable account/user facts for later conversations.
- Disturbance / variety regulated: Different user requests, retrieved SOPs and memories, tool results and errors; episodic histories vary.
- Decisive decision or feedback right: Q&A model chooses action sequence, arguments and response; consolidation summarizer chooses durable facts from transcripts.
- Decision owner: Live provider-backed Q&A and summarizer roles, separately invoked by first-party harness; not the router or store.
- Supporting / enforcement mechanisms: ContextRAM selects and budgets procedural/semantic/episodic context, ToolRegistry enforces allowlist, LoopGuardrails, in-memory demo domain, SQL persistence.
- Closure path: API chat → active release/context → live LLM.generate with schemas → tool registry executes selected calls → actual result appended → reply → save turn; thresholded summarizer extracts facts → semantic upsert → later ContextRAM retrieval.
- Boundary reachability: AppState.initialize binds actual provider if key exists, otherwise explicitly demo stubs. API invokes run and trace save; main runner same. InMemoryDomainBackend implements real in-process state changes, not actual external CRM/billing.
- Why this is / is not agent-owned: Without model discretion, the live mode cannot choose domain operations or durable semantic content. Mock replies are separate evidence and not autonomy.
- Evidence: [src/api.py](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/src/api.py); [src/main.py](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/src/main.py); [src/config.py](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/src/config.py); [src/harness/agent.py](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/src/harness/agent.py); [src/harness/llm.py](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/src/harness/llm.py); [src/harness/tools.py](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/src/harness/tools.py); [src/harness/context_ram.py](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/src/harness/context_ram.py); [src/memory/consolidator.py](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/src/memory/consolidator.py); [src/memory/semantic.py](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/src/memory/semantic.py); [tests/test_harness_loop.py](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/tests/test_harness_loop.py)
- Basis: structural
- Confidence: high
- Caveats: Frozen source only; no live provider call, database execution, test execution on candidate or independent audit claim.

## S2 — Coordination

- State: —
- Function: Potential attenuation of interference between Q&A and summarizer or multiple service operations.
- Disturbance / variety regulated: Potential conflicting memories and simultaneous distinct requests, but no evidenced autonomous inter-unit arbitration.
- Decisive decision or feedback right: The summarizer chooses durable facts; dedup and context limits are deterministic single-service data processing. No inter-S1 coordination judgment path.
- Decision owner: Q&A and summarizer each own their output only; context/router/storage own deterministic transport.
- Supporting / enforcement mechanisms: Session threshold, episodic consolidation marker, semantic dedup, keyword SOPs, context budgets.
- Closure path: Sequential save/consolidate/retrieve; no specific conflict between independently operating S1 decisions is adjudicated and returned.
- Boundary reachability: Agent.run invokes consolidation after reply, and ContextRAM pulls memory for later runs. Tool calls use one Q&A conversation.
- Why this is / is not agent-owned: A shared fact store, memory translation and task sequencing do not alone demonstrate regulation of interacting S1 units or a coordination-specific decision constructor.
- Evidence: [src/harness/agent.py](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/src/harness/agent.py); [src/harness/context_ram.py](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/src/harness/context_ram.py); [src/harness/tools.py](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/src/harness/tools.py); [src/memory/consolidator.py](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/src/memory/consolidator.py); [src/memory/semantic.py](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/src/memory/semantic.py); [src/api.py](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/src/api.py)
- Basis: structural
- Confidence: high
- Caveats: Frozen source only; no live provider call, database execution, test execution on candidate or independent audit claim.

### Absence scope

- Surfaces inspected: Q&A loop, summarizer handoff, semantic upsert/dedup, context assembly, SOP/tool routing and API.
- Plausible first-party paths checked: Checked whether consolidation resolves an observed interaction conflict rather than extracting reusable facts, and whether domains operate as independently governed agents.
- Why no material first-party path remains: Thresholds, dedup and retrieval are shared information flow; all domain tools act under one runtime and no specific inter-unit conflict-arbitration return exists.

## S3 — Current control

- State: P
- Function: Intervene in the current running service's operating commitment by restoring a previously active prompt/model/tool/context configuration.
- Disturbance / variety regulated: Current release underperformance, error/latency health, poor groundedness and tool decisions across runs.
- Decisive decision or feedback right: Operator can decide to roll back the globally active release after inspecting current service health, release information, traces and evaluations.
- Decision owner: Parent service operator through supported API/frontend, not the evaluator which supplies evidence or the deterministic ReleaseStore.
- Supporting / enforcement mechanisms: Observer.summary aggregates current run health; UI status lists active release, health, traces and release history. Rollback sets previous release active. Subsequent Agent.run resolves active pointer.
- Closure path: Current run measurements and traces → dashboard and release history → operator chooses rollback → ReleaseStore.rollback restores prior active configuration → next request uses restored release.
- Boundary reachability: API /api/status, /api/traces, /api/releases and /api/releases/rollback are bound by initialized AppState; frontend btnRollback invokes rollback; API test checks pointer restored.
- Why this is / is not agent-owned: Current configuration intervention across the service is attributable to operator. Gate scores do not autonomously choose rollback or current resource commitments.
- Evidence: [src/api.py](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/src/api.py); [src/harness/agent.py](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/src/harness/agent.py); [src/harness/context_ram.py](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/src/harness/context_ram.py); [src/llmops/gate.py](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/src/llmops/gate.py); [src/llmops/release.py](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/src/llmops/release.py); [frontend/app.js](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/frontend/app.js); [src/llmops/observe.py](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/src/llmops/observe.py); [src/llmops/tracing.py](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/src/llmops/tracing.py); [tests/test_api.py](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/tests/test_api.py)
- Basis: structural
- Confidence: medium
- Caveats: P is limited to shipped operator-controlled active service configuration and rollback; API demo contains no robust authorization layer and state is in-process.
- Whole-system current view: Status exposes active configuration, current service run health summary, traces, memory counts; release list exposes active/previous data.
- Current-control decision scope: Restore the previously active release controlling all future requests in this app instance after observing current operation; no autonomous allocation, priority or rollback right.

## S3* — Complementary audit

- State: A
- Function: Independently judge whether operational replies are grounded in actual executed tool outcomes and satisfy policy, return judged evidence and findings to service controls.
- Disturbance / variety regulated: A plausible but wrong Q&A response, failed tools, unsupported claims or violated SOPs not visible from the answer alone.
- Decisive decision or feedback right: Separate judge generates rubric scores and rationale from user prompt, recorded tool results and reply; evaluation contributes directly to gate and displayed diagnosis.
- Decision owner: LLMJudgeEvaluator with its own impartial judge prompt, bound to live provider in AppState or main; same provider object can be shared but judge gets fresh message list.
- Supporting / enforcement mechanisms: Agent.run captures actual ToolExecutionResult output, status/arguments, guardrail events and errors at execution; RunTrace passed to separate pipeline. Observer and deterministic Diagnoser interpret telemetry; EvalGate uses judge score and health.
- Closure path: ToolRegistry outcome records → RunTrace with original prompt/reply → fresh judge structured scores → gate/diagnosis → API returns findings and records pass by trace release id, operator can inspect and rollback/change active release. Separate process_trace optional promotion consumes gate but not reliable candidate identity.
- Boundary reachability: /api/chat default run_eval=true invokes pipeline with this trace; frontend exposes LLMOps result and traces; operator controls active release. Same logic in main, though demo incorrectly evaluates old release for candidate promotion.
- Why this is / is not agent-owned: Without judge model, criterion scores/rationale are absent despite recorded telemetry; the judge observes actual executed tool outputs rather than only S1 answer. The current-run audit judgment is distinct from candidate-release correctness.
- Evidence: [src/api.py](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/src/api.py); [src/main.py](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/src/main.py); [src/harness/agent.py](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/src/harness/agent.py); [src/harness/tools.py](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/src/harness/tools.py); [src/llmops/evals.py](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/src/llmops/evals.py); [src/llmops/gate.py](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/src/llmops/gate.py); [src/llmops/observe.py](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/src/llmops/observe.py); [src/llmops/diagnose.py](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/src/llmops/diagnose.py); [src/llmops/release.py](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/src/llmops/release.py); [frontend/app.js](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/frontend/app.js); [tests/test_llmops.py](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/tests/test_llmops.py)
- Basis: structural
- Confidence: medium
- Caveats: Conditional on live provider and run_eval; judge only sees captured operational artifact and no independent database query. No claim that candidate-release validation is sound.
- Claim being audited: Completed enterprise reply is grounded, tool-correct, relevant and compliant with procedure.
- Ordinary reporting path: Q&A reply/content and normal completed run result.
- Complementary access path: Actual executor-produced tool output/arguments/status, guardrail outcomes and error events associated with prompt/reply in trace; independent criterion judgment, not merely voting on reply.
- Independence boundary: Fresh judge message list and rubric separate from Q&A history; same provider and trace producer, not an external reviewer, direct backend re-read, or independent Index assessment.
- Who acts on findings: Gate consumes judge scores and health; API records release-specific pass and displays diagnosed findings to operator with release rollback/change capability. Candidate promotion is not claimed to have valid candidate evidence in demo.

## S4 — Intelligence

- State: P
- Function: Use observed user requests and operational shortcomings to develop and adopt an improved service configuration for later tasks.
- Disturbance / variety regulated: Future recurring user demands, evolving SOP/prompt fit, retrieval quality and model/tool resource tradeoffs.
- Decisive decision or feedback right: Operator chooses and specifies candidate prompt/retrieval options in response to observed traces, judge findings and fixed improvement suggestions, then decides promotion or withholding.
- Decision owner: Service operator in UI/API mode. Judge scores present run; Diagnoser emits deterministic candidate directions; neither authors and chooses prospective release adaptation.
- Supporting / enforcement mechanisms: Recorded user prompts and actual results, eval/health diagnosis recommendations for revised prompt/tools/RAG, versioned candidate constructor, release promotion and rollback. Frontend supports force promotion, an explicit operator decision rather than validated automated promotion.
- Closure path: User-facing runs provide prospective demand/quality evidence → Diagnose suggests configuration changes (retrieval depth/prompt/skills) → operator creates candidate overriding relevant fields → chooses force promote or withholds → active release loaded by later runs.
- Boundary reachability: DOCUMENTATION improvement loop describes versioned changes, chat/evals/traces and UI candidate/promote/rollback. API creates candidate from operator parameters; UI's Promote(force) invokes actual active pointer change; API test verifies. Main's automatic gate sees prior-release trace, not candidate, so it is not credited as valid autonomous adaptation.
- Why this is / is not agent-owned: The human authors and chooses prospective capability change; automatic extraction of semantic facts is S1 knowledge support, not S4 by itself. A fixed diagnosis recommendation and scoring old run cannot establish autonomous candidate adaptation. P limited to explicit operator improvement loop.
- Evidence: [src/api.py](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/src/api.py); [src/harness/agent.py](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/src/harness/agent.py); [src/harness/context_ram.py](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/src/harness/context_ram.py); [src/llmops/gate.py](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/src/llmops/gate.py); [src/llmops/release.py](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/src/llmops/release.py); [frontend/app.js](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/frontend/app.js); [src/llmops/diagnose.py](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/src/llmops/diagnose.py); [src/llmops/evals.py](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/src/llmops/evals.py); [src/llmops/observe.py](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/src/llmops/observe.py); [src/main.py](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/src/main.py); [DOCUMENTATION.md](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/DOCUMENTATION.md); [tests/test_api.py](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/tests/test_api.py)
- Basis: structural
- Confidence: medium
- Caveats: Explicit parent-controlled UI configuration improvement only, no automatic trustworthy future option selection or validated promotion; persistence in app is in-memory.
- External distinction: User-request evidence and tool outputs reveal demand and grounding problems outside the configuration itself.
- Future / prospective distinction: Recurring analogous requests need better retrieval/guidance in subsequent interactions rather than only correction of the completed reply.
- Adaptation option generated: Operator changes versioned system prompt and retrieval settings using diagnostic improvement hints or declines; activation changes future reusable capability.
- Path back into current capability / S3: Candidate config → explicit parent promote (force mode) → ReleaseStore active pointer → Agent.run resolves next call and applies changed prompt/RAG. Candidate evaluation identity is not assumed from the old active trace.

## S5 — Policy

- State: —
- Function: Potential authoritative resolution of identity-level or ultimate-policy questions.
- Disturbance / variety regulated: Possible conflict over overarching service purpose or permissible organizational behavior.
- Decisive decision or feedback right: No specific policy issue resolution pathway. User-edited system prompt can change local behavior; judge scores adherence to existing criteria.
- Decision owner: Initial operator/caller configures policy and release, but no demonstrated identity-level matter/authority/return process.
- Supporting / enforcement mechanisms: ReleaseConfig system prompt, SOPs, guardrails, evaluator policy-adherence criterion and manual candidate edit.
- Closure path: Operative policy from active config constrains current run; low policy score suggests strengthening prompt; parent can change release but no explicit ultimate-policy adjudication.
- Boundary reachability: API candidate and promote/rollback edit current/future service settings; no distinct policy-conflict question routed to legitimate S5 authority.
- Why this is / is not agent-owned: Editable system prompts and policy adherence checks are not by themselves a returned authoritative identity decision.
- Evidence: [src/api.py](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/src/api.py); [src/harness/context_ram.py](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/src/harness/context_ram.py); [src/harness/agent.py](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/src/harness/agent.py); [src/harness/guardrails.py](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/src/harness/guardrails.py); [src/llmops/evals.py](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/src/llmops/evals.py); [src/llmops/diagnose.py](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/src/llmops/diagnose.py); [src/llmops/release.py](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/src/llmops/release.py); [DOCUMENTATION.md](https://github.com/Amitkumar4920/Agent-memory-harness/blob/1dc6ead4af4c122505b992d5b3a7dc58999373d4e5585506093f7349fc83ece0/DOCUMENTATION.md)
- Basis: structural
- Confidence: high
- Caveats: Frozen source only; no live provider call, database execution, test execution on candidate or independent audit claim.

### Absence scope

- Surfaces inspected: Release/UI prompt, SOP context, guardrails, judge policy score, diagnosis, promotion/rollback.
- Plausible first-party paths checked: Checked whether detected policy-adherence failure becomes an explicit ultimate-policy question, a legitimate authority's answer and returned governing rule.
- Why no material first-party path remains: The supplied loop deals with adherence and configurable service improvements, not an articulated normative identity conflict and resolution.

## Recursion

The distinct prompts and memory tiers do not establish independently viable nested services; the declared service is one recursion with multiple roles.

## Variety and escalation

Context budget, SOP retrieval and tool/iteration limits reduce noise. Errors/guardrail outcomes and tool responses return to Q&A where possible; evaluations and aggregate health inform operator release controls. No autonomous algedonic escalation beyond error reporting/gate is claimed.

## Evidence gaps

Static source and shipped test definitions only, no live provider/database execution or independent review of assessment. Operator path is explicitly local demo UI with no production authorization assurance; release store is in-process in API. Candidate deployment evidence mismatch in main and forced promotion in UI make automatic release correctness unsupported. Trace-derived judge cannot independently verify every external state change, and default business tools are in-memory demo operations.
