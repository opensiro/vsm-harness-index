---
harness_id: sllh
project_name: SLLH
repository: https://github.com/Gubir34/self-learning-llm-harness
review_ref: 31322546499eeb8ef40e5b385b90b2d92f74cad6
reviewed_at: 2026-12-21
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: —
autonomy_s3: P
autonomy_s3_star: —
autonomy_s4: A(P)
autonomy_s5: —
---

# SLLH

## Review boundary

- System in focus: Local SLLH backend, packaged clients and three model services as one shared learning/acting harness.
- Purpose and identity: User-directed local tasks and sustained knowledge acquisition from external sources.
- Relevant environment: Users, local workspace, web sources, available GPUs and model checkpoints.
- Standard-distribution boundary: First-party Python backend, Rust clients, configuration and optional supported local CPT training path; external model binaries and web providers are dependencies.
- Credited operating / distribution surfaces: Session.run and tool dispatch, backend State and server endpoints, learning pipeline, independent model endpoint configured for learning judgments, memory.
- Adjacent first-party surfaces excluded from ownership: Release CI, packaging tests and scripted model test harness do not own operational decisions.
- First-party operating / deployment modes considered: Backend-managed or externally started llama-server; RAG-only and training-enabled presets, default parent-approved or config-enabled automated CPT.
- Recursion level: One deployment; multiple sessions share backend memory and model servers. Auditor is a regulatory actor, not a separately viable operational business.
- Reviewed revision: 31322546499eeb8ef40e5b385b90b2d92f74cad6
- Observation date: 2026-12-21
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

State instantiates main, auditor and embed clients, shared memory, LearningPipeline and individual Sessions. The model iterates through tools with taint/confirmation, compaction and session persistence; research and learning requests go through source sanitization, decision ceilings, separate auditor, and RAG or optional CPT, with jobs saved and parent-facing status/rollback. [backend/harness/agent.py](https://github.com/Gubir34/self-learning-llm-harness/blob/31322546499eeb8ef40e5b385b90b2d92f74cad6/backend/harness/agent.py); [backend/harness/tools.py](https://github.com/Gubir34/self-learning-llm-harness/blob/31322546499eeb8ef40e5b385b90b2d92f74cad6/backend/harness/tools.py); [backend/harness/learning/auditor.py](https://github.com/Gubir34/self-learning-llm-harness/blob/31322546499eeb8ef40e5b385b90b2d92f74cad6/backend/harness/learning/auditor.py); [backend/harness/learning/pipeline.py](https://github.com/Gubir34/self-learning-llm-harness/blob/31322546499eeb8ef40e5b385b90b2d92f74cad6/backend/harness/learning/pipeline.py); [backend/harness/server.py](https://github.com/Gubir34/self-learning-llm-harness/blob/31322546499eeb8ef40e5b385b90b2d92f74cad6/backend/harness/server.py); [config.toml](https://github.com/Gubir34/self-learning-llm-harness/blob/31322546499eeb8ef40e5b385b90b2d92f74cad6/config.toml); [README.md](https://github.com/Gubir34/self-learning-llm-harness/blob/31322546499eeb8ef40e5b385b90b2d92f74cad6/README.md)

## Operational model

Each session performs model-selected work against user goals, files and web sources. The main agent chooses tools and can propose learning on repeated gaps. The auditor chooses between rejecting, retrievable memory and training within configuration ceilings; separate embedding and server management are supporting machinery. [backend/harness/agent.py](https://github.com/Gubir34/self-learning-llm-harness/blob/31322546499eeb8ef40e5b385b90b2d92f74cad6/backend/harness/agent.py); [backend/harness/tools.py](https://github.com/Gubir34/self-learning-llm-harness/blob/31322546499eeb8ef40e5b385b90b2d92f74cad6/backend/harness/tools.py); [backend/harness/server.py](https://github.com/Gubir34/self-learning-llm-harness/blob/31322546499eeb8ef40e5b385b90b2d92f74cad6/backend/harness/server.py); [config.toml](https://github.com/Gubir34/self-learning-llm-harness/blob/31322546499eeb8ef40e5b385b90b2d92f74cad6/config.toml); [backend/harness/learning/auditor.py](https://github.com/Gubir34/self-learning-llm-harness/blob/31322546499eeb8ef40e5b385b90b2d92f74cad6/backend/harness/learning/auditor.py); [backend/harness/learning/pipeline.py](https://github.com/Gubir34/self-learning-llm-harness/blob/31322546499eeb8ef40e5b385b90b2d92f74cad6/backend/harness/learning/pipeline.py); [backend/harness/security.py](https://github.com/Gubir34/self-learning-llm-harness/blob/31322546499eeb8ef40e5b385b90b2d92f74cad6/backend/harness/security.py); [config.toml](https://github.com/Gubir34/self-learning-llm-harness/blob/31322546499eeb8ef40e5b385b90b2d92f74cad6/config.toml)

## S1 — Operations

- State: A
- Function: Model-directed handling of local/web tasks.
- Disturbance / variety regulated: Goal/context variation, search results, data and tool failures.
- Decisive decision or feedback right: Select tools and arguments, evaluate returned evidence, choose subsequent steps or reply.
- Decision owner: Main model in Session.run.
- Supporting / enforcement mechanisms: Tool schema/dispatch, taint scan, session lock, history/compaction, step caps, confirmation for sensitive calls.
- Closure path: User text -> model -> tool call -> result/denial -> history -> next model choice or done.
- Boundary reachability: Active backend chat endpoint wires Session.run and ToolContext; safe tools operate without approval.
- Why this is / is not agent-owned: The model retains discretion over operation and recovery; deterministic controls constrain it.
- Evidence: [backend/harness/agent.py](https://github.com/Gubir34/self-learning-llm-harness/blob/31322546499eeb8ef40e5b385b90b2d92f74cad6/backend/harness/agent.py); [backend/harness/tools.py](https://github.com/Gubir34/self-learning-llm-harness/blob/31322546499eeb8ef40e5b385b90b2d92f74cad6/backend/harness/tools.py); [backend/harness/server.py](https://github.com/Gubir34/self-learning-llm-harness/blob/31322546499eeb8ef40e5b385b90b2d92f74cad6/backend/harness/server.py); [config.toml](https://github.com/Gubir34/self-learning-llm-harness/blob/31322546499eeb8ef40e5b385b90b2d92f74cad6/config.toml)
- Basis: structural
- Confidence: high
- Caveats: Source inspection only; no model executed.

## S2 — Coordination

- State: —
- Function: No agentic coordination path for cross-session resource interference established.
- Disturbance / variety regulated: Concurrent sessions, shared memory and a common model interrupted by training.
- Decisive decision or feedback right: No agent-owned cross-session negotiation/revision decision; per-session and training serialization are static.
- Decision owner: Runtime lock owners are enforcement, not a discretionary coordination actor.
- Supporting / enforcement mechanisms: Session.lock, train_lock and switch_lock; shared client and memory.
- Closure path: Locks serialize their bounded paths; no unit-to-unit coordinating choice/feedback exposed.
- Why this is / is not agent-owned: Specific shared-resource interference exists but no shipped agentic S2 decision/constructor loop; training lock does not coordinate active chat with a negotiated schedule.
- Evidence: [backend/harness/server.py](https://github.com/Gubir34/self-learning-llm-harness/blob/31322546499eeb8ef40e5b385b90b2d92f74cad6/backend/harness/server.py); [backend/harness/learning/pipeline.py](https://github.com/Gubir34/self-learning-llm-harness/blob/31322546499eeb8ef40e5b385b90b2d92f74cad6/backend/harness/learning/pipeline.py); [backend/harness/agent.py](https://github.com/Gubir34/self-learning-llm-harness/blob/31322546499eeb8ef40e5b385b90b2d92f74cad6/backend/harness/agent.py); [backend/harness/memory.py](https://github.com/Gubir34/self-learning-llm-harness/blob/31322546499eeb8ef40e5b385b90b2d92f74cad6/backend/harness/memory.py); [config.toml](https://github.com/Gubir34/self-learning-llm-harness/blob/31322546499eeb8ef40e5b385b90b2d92f74cad6/config.toml)
- Basis: structural
- Confidence: medium
- Caveats: Multiple sessions exist; no claim that deterministic locks avoid every collision.

### Absence scope

- Surfaces inspected: Session.run, State session endpoints, shared Memory, LearningPipeline.run_cpt and config.
- Plausible first-party paths checked: Concurrent chat, per-session lock, global model switch, training lock and shared memory.
- Why no material first-party path remains: All inspected conflict regulation is fixed machinery or a global operator intervention; no S2-specific autonomous discretionary path is provided.

## S3 — Inside-and-now control

- State: P
- Function: Operator regulation of deployment-wide inference and GPU resource commitments.
- Disturbance / variety regulated: VRAM pressure, missing models, service role mismatch and running learning jobs.
- Decisive decision or feedback right: Choose global model/preset and restart resource allocation in response to system diagnostics; inspect and roll back active learning jobs.
- Decision owner: Deployment operator.
- Supporting / enforcement mechanisms: Server manager, hardware detection, cfg.replan, switch_lock and persisted overrides.
- Closure path: System diagnostics/models/jobs -> operator decision -> select model/preset or rollback -> persisted override/restart governs shared backend and ensuing sessions.
- Boundary reachability: Shipped CLI/TUI/GUI model and job panels invoke server endpoints, not a developer-only path.
- Why this is / is not agent-owned: Operator makes shared resource decisions; automatic GPU planner enforces/calculates constrained allocation and does not own discretionary S3.
- Evidence: [backend/harness/server.py](https://github.com/Gubir34/self-learning-llm-harness/blob/31322546499eeb8ef40e5b385b90b2d92f74cad6/backend/harness/server.py); [backend/harness/servers.py](https://github.com/Gubir34/self-learning-llm-harness/blob/31322546499eeb8ef40e5b385b90b2d92f74cad6/backend/harness/servers.py); [backend/harness/learning/pipeline.py](https://github.com/Gubir34/self-learning-llm-harness/blob/31322546499eeb8ef40e5b385b90b2d92f74cad6/backend/harness/learning/pipeline.py); [README.md](https://github.com/Gubir34/self-learning-llm-harness/blob/31322546499eeb8ef40e5b385b90b2d92f74cad6/README.md)
- Basis: structural
- Confidence: high
- Caveats: No autonomous portfolio regulator identified; this is deployment-wide, not per-tool approval.
- Whole-system current view: System endpoint shows GPU/VRAM, current model roles, external VRAM and warning; jobs view shows shared learning state.
- Current-control decision scope: Operator selects deployment model/preset and restarts servers; rollback modifies global learning state and subsequent inference.

## S3* — Complementary audit

- State: —
- Function: No complementary S3* path distinct from routine learning admission and ordinary evaluation established.
- Disturbance / variety regulated: Learning claims, source contamination and model retention.
- Decisive decision or feedback right: Auditor makes learning admissibility judgment within normal request flow; CPT tests are ordinary candidate admission gate.
- Decision owner: Auditor model is a learning decision actor, not a separate sporadic audit of operations.
- Supporting / enforcement mechanisms: Quarantine scan, separate endpoint, structured JSON decision ceiling, baseline and adapter evaluation.
- Closure path: Reject/RAG/CPT choice returns to learning job; evaluation acceptance/rollback returns to that job.
- Why this is / is not agent-owned: Separate model is not sufficient for S3*: it is always on the normal learning admission path when eligible, not a complementary audit of reported S1 performance.
- Evidence: [backend/harness/learning/auditor.py](https://github.com/Gubir34/self-learning-llm-harness/blob/31322546499eeb8ef40e5b385b90b2d92f74cad6/backend/harness/learning/auditor.py); [backend/harness/learning/pipeline.py](https://github.com/Gubir34/self-learning-llm-harness/blob/31322546499eeb8ef40e5b385b90b2d92f74cad6/backend/harness/learning/pipeline.py); [backend/harness/security.py](https://github.com/Gubir34/self-learning-llm-harness/blob/31322546499eeb8ef40e5b385b90b2d92f74cad6/backend/harness/security.py); [config.toml](https://github.com/Gubir34/self-learning-llm-harness/blob/31322546499eeb8ef40e5b385b90b2d92f74cad6/config.toml)
- Basis: structural
- Confidence: medium
- Caveats: Potential claim-relative audit interpretation was tested; no distinct audit trigger or S3 control disposition beyond learning gate found.

### Absence scope

- Surfaces inspected: LearningPipeline.submit/run_cpt, auditor.audit/policy_ceiling, security scan, job endpoints.
- Plausible first-party paths checked: Direct source samples, independent auditor model, baseline/new-adapter testing, rollback.
- Why no material first-party path remains: All are ordinary learning admission or evaluation, not a separate alternative operational audit channel.

## S4 — Outside-and-then intelligence

- State: A(P)
- Function: Prospective durable adaptation to repeatedly encountered external knowledge gaps.
- Disturbance / variety regulated: Unfamiliar/evolving external knowledge, corpus quality, future recall demand and retention risk.
- Decisive decision or feedback right: Decide whether external research should persist through RAG vs CPT or be rejected, then gate training candidate; parent may decide whether to authorize or roll back prospective weight adaptation.
- Decision owner: Main agent proposes external knowledge gaps; distinct auditor judges persistent adaptation; operator owns optional approval-required CPT decision and can reverse a job.
- Supporting / enforcement mechanisms: Source quarantine, policy ceilings, topic recall stats, training/evaluation/restart machinery; approval gate configurable.
- Closure path: Repeated gap -> request_learning sources -> auditor decision -> persistent memory or queued CPT -> baseline/new-model checks -> accepted adapter or restart previous -> future sessions recall or infer with changed capability.
- Boundary reachability: Tool request_learning and LearningPipeline wired in State; configuration explicitly supports approval-required or automatic training and RAG.
- Why this is / is not agent-owned: Agent model owns discretionary learning selection within bounds; parent-approval mode gives operator separate decisive right over whether CPT proceeds, not merely task tool permission.
- Evidence: [backend/harness/agent.py](https://github.com/Gubir34/self-learning-llm-harness/blob/31322546499eeb8ef40e5b385b90b2d92f74cad6/backend/harness/agent.py); [backend/harness/tools.py](https://github.com/Gubir34/self-learning-llm-harness/blob/31322546499eeb8ef40e5b385b90b2d92f74cad6/backend/harness/tools.py); [backend/harness/learning/auditor.py](https://github.com/Gubir34/self-learning-llm-harness/blob/31322546499eeb8ef40e5b385b90b2d92f74cad6/backend/harness/learning/auditor.py); [backend/harness/learning/pipeline.py](https://github.com/Gubir34/self-learning-llm-harness/blob/31322546499eeb8ef40e5b385b90b2d92f74cad6/backend/harness/learning/pipeline.py); [backend/harness/server.py](https://github.com/Gubir34/self-learning-llm-harness/blob/31322546499eeb8ef40e5b385b90b2d92f74cad6/backend/harness/server.py); [config.toml](https://github.com/Gubir34/self-learning-llm-harness/blob/31322546499eeb8ef40e5b385b90b2d92f74cad6/config.toml); [README.md](https://github.com/Gubir34/self-learning-llm-harness/blob/31322546499eeb8ef40e5b385b90b2d92f74cad6/README.md)
- Basis: structural
- Confidence: high
- Caveats: Training depends on supported hardware/preset and tests; no actual training or retention verification executed here.
- External distinction: Fresh source documents, trust, attack flags and topic relevance from web.
- Future / prospective distinction: Repeated gaps and recall demand indicate future answer capability; auditor distinguishes durable broad knowledge from transient information.
- Adaptation option generated: Reject, RAG memory, or CPT weight adapter; training evaluated against retention and new questions.
- Path back into current capability / S3: RAG persistent retrieval; accepted adapter configured on shared model server, with failure/rollback paths and operator job panel.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Main agent + auditor model | Repeated gap with sources; automated RAG or CPT when approval disabled | Decision persists memory or queues validated adapter; subsequent sessions use changed capability | [backend/harness/agent.py](https://github.com/Gubir34/self-learning-llm-harness/blob/31322546499eeb8ef40e5b385b90b2d92f74cad6/backend/harness/agent.py); [backend/harness/tools.py](https://github.com/Gubir34/self-learning-llm-harness/blob/31322546499eeb8ef40e5b385b90b2d92f74cad6/backend/harness/tools.py); [backend/harness/learning/auditor.py](https://github.com/Gubir34/self-learning-llm-harness/blob/31322546499eeb8ef40e5b385b90b2d92f74cad6/backend/harness/learning/auditor.py); [backend/harness/learning/pipeline.py](https://github.com/Gubir34/self-learning-llm-harness/blob/31322546499eeb8ef40e5b385b90b2d92f74cad6/backend/harness/learning/pipeline.py); [backend/harness/server.py](https://github.com/Gubir34/self-learning-llm-harness/blob/31322546499eeb8ef40e5b385b90b2d92f74cad6/backend/harness/server.py); [config.toml](https://github.com/Gubir34/self-learning-llm-harness/blob/31322546499eeb8ef40e5b385b90b2d92f74cad6/config.toml); [README.md](https://github.com/Gubir34/self-learning-llm-harness/blob/31322546499eeb8ef40e5b385b90b2d92f74cad6/README.md) |
| Parent (`P`) | Deployment operator | Auditor CPT recommendation enters awaiting_approval with job reasons in job panel | Approve queues CPT; evaluation can reject; accepted adapter active; operator rollback removes job/adaptor | [backend/harness/server.py](https://github.com/Gubir34/self-learning-llm-harness/blob/31322546499eeb8ef40e5b385b90b2d92f74cad6/backend/harness/server.py); [backend/harness/servers.py](https://github.com/Gubir34/self-learning-llm-harness/blob/31322546499eeb8ef40e5b385b90b2d92f74cad6/backend/harness/servers.py); [backend/harness/learning/pipeline.py](https://github.com/Gubir34/self-learning-llm-harness/blob/31322546499eeb8ef40e5b385b90b2d92f74cad6/backend/harness/learning/pipeline.py); [README.md](https://github.com/Gubir34/self-learning-llm-harness/blob/31322546499eeb8ef40e5b385b90b2d92f74cad6/README.md); [backend/harness/learning/auditor.py](https://github.com/Gubir34/self-learning-llm-harness/blob/31322546499eeb8ef40e5b385b90b2d92f74cad6/backend/harness/learning/auditor.py); [backend/harness/learning/pipeline.py](https://github.com/Gubir34/self-learning-llm-harness/blob/31322546499eeb8ef40e5b385b90b2d92f74cad6/backend/harness/learning/pipeline.py); [backend/harness/security.py](https://github.com/Gubir34/self-learning-llm-harness/blob/31322546499eeb8ef40e5b385b90b2d92f74cad6/backend/harness/security.py); [config.toml](https://github.com/Gubir34/self-learning-llm-harness/blob/31322546499eeb8ef40e5b385b90b2d92f74cad6/config.toml) |

## S5 — Policy and identity

- State: —
- Function: No ultimate policy/identity closure path established.
- Disturbance / variety regulated: Potential conflict of purpose, risk policy and learning direction.
- Decisive decision or feedback right: No identity-level issue intake, arbitration, and authoritative return.
- Decision owner: Developer/operator sets static rules and presets; ordinary approvals remain operational/adaptive.
- Supporting / enforcement mechanisms: System prompt, taint rules, config ceilings, veto and rollback.
- Closure path: Rules enforce supplied purpose; no system-level policy decision lifecycle.
- Why this is / is not agent-owned: Configuration and learning-route choice do not establish identity-level governance.
- Evidence: [backend/harness/agent.py](https://github.com/Gubir34/self-learning-llm-harness/blob/31322546499eeb8ef40e5b385b90b2d92f74cad6/backend/harness/agent.py); [backend/harness/tools.py](https://github.com/Gubir34/self-learning-llm-harness/blob/31322546499eeb8ef40e5b385b90b2d92f74cad6/backend/harness/tools.py); [backend/harness/learning/auditor.py](https://github.com/Gubir34/self-learning-llm-harness/blob/31322546499eeb8ef40e5b385b90b2d92f74cad6/backend/harness/learning/auditor.py); [backend/harness/learning/pipeline.py](https://github.com/Gubir34/self-learning-llm-harness/blob/31322546499eeb8ef40e5b385b90b2d92f74cad6/backend/harness/learning/pipeline.py); [backend/harness/server.py](https://github.com/Gubir34/self-learning-llm-harness/blob/31322546499eeb8ef40e5b385b90b2d92f74cad6/backend/harness/server.py); [config.toml](https://github.com/Gubir34/self-learning-llm-harness/blob/31322546499eeb8ef40e5b385b90b2d92f74cad6/config.toml); [README.md](https://github.com/Gubir34/self-learning-llm-harness/blob/31322546499eeb8ef40e5b385b90b2d92f74cad6/README.md)
- Basis: structural
- Confidence: high
- Caveats: Static policy edits not credited as S5.

### Absence scope

- Surfaces inspected: Agent system prompt, security, config, server operator model/learning endpoints.
- Plausible first-party paths checked: Tool approval, source trust/limits, training job approve/rollback, model override and restart.
- Why no material first-party path remains: None routes an identity or ultimate-policy issue to a legitimate decision and returns a revised identity policy into operations.

## Recursion

Several independent sessions share one backend; neither auditor nor embedding endpoint is evidenced as a recursively viable unit.

## Variety and escalation

Taint scanning and approval attenuate risky calls; model tool selection and persistent external learning amplify local variety. Runtime limits and failure handling are not autonomous S3; parent current-control is through documented model/job panels.

## Evidence gaps

Static pinned source and supplied configuration reviewed. No real model, training run, deployment or independent semantic review performed. Multi-session race behavior and effectiveness of the evidence safeguards are not established.
