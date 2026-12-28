---
harness_id: deep-agents-research
project_name: Deep Agents Research
repository: https://github.com/sunnymurali/Deep_agents_Harness
review_ref: c4e240895625b4dd228313babf6585a476b480e7
reviewed_at: 2026-12-28
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.10
profile_version: 0.2.4
assessment_procedure_version: 0.3.10
status: proposed
autonomy_s1: A
autonomy_s2: —
autonomy_s3: —
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---

# Deep Agents Research

## Review boundary

- System in focus: The FastAPI application for answering questions about one uploaded document.
- Purpose and identity: Produce a prose summary or schema-shaped result plus source evidence for a user question.
- Relevant environment: User-uploaded documents, an OpenAI-compatible model, optional OCR service, browser and trace collector.
- Standard-distribution boundary: The supported server, bundled browser UI, ingestion and application-built Deep Agents graph. The provider and optional OCR/telemetry services are dependencies.
- Credited operating / distribution surfaces: Local or hosted FastAPI with the same question route, summary or structured results, local parsing or configured OCR.
- Adjacent first-party surfaces excluded from ownership: Research notebook, tests, external OCR and trace-service internals.
- First-party operating / deployment modes considered: Server with local native ingest and configured OCR, document tools with and without a SQL table, both result modes.
- Recursion level: One deployed document assessment application. A question creates one ephemeral graph execution against a selected document.
- Reviewed revision: c4e240895625b4dd228313babf6585a476b480e7
- Observation date: 2026-12-28
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.10
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.10

## Repository architecture

Upload creates a parsed document entry, while the ask route binds its model and tool set and streams one question's events from a worker thread. [app/main.py](https://github.com/sunnymurali/Deep_agents_Harness/blob/c4e240895625b4dd228313babf6585a476b480e7/app/main.py#L97-L151), [app/main.py](https://github.com/sunnymurali/Deep_agents_Harness/blob/c4e240895625b4dd228313babf6585a476b480e7/app/main.py#L174-L242), [app/store.py](https://github.com/sunnymurali/Deep_agents_Harness/blob/c4e240895625b4dd228313babf6585a476b480e7/app/store.py), [app/agent.py](https://github.com/sunnymurali/Deep_agents_Harness/blob/c4e240895625b4dd228313babf6585a476b480e7/app/agent.py#L61-L202).

## Operational model

The model selects search, document units, table queries when available, and answer submission. Tool observations and bounded evidence rejections return to the same graph. A before-model hook terminates after a recorded result.

## S1 — Operations

- State: A
- Function: Investigate one document and deliver an answer or schema-shaped result.
- Disturbance / variety regulated: Many possible units, table queries, and inadequately supported answers.
- Decisive decision or feedback right: Choose evidence-gathering actions, revise from tool responses, and submit the result.
- Decision owner: Configured model inside the first-party application-created graph.
- Supporting / enforcement mechanisms: FastAPI dispatch, document-specific tools, evidence/schema verifier, and stop hook.
- Closure path: Question → model tool choice → document or validation result → model reconsideration → result stream.
- Boundary reachability: The server runs the supported graph directly with first-party tools; no developer-supplied loop is required.
- Why this is / is not agent-owned: The model controls search/read/answer choices, with deterministic verification supplying feedback.
- Evidence: [app/main.py](https://github.com/sunnymurali/Deep_agents_Harness/blob/c4e240895625b4dd228313babf6585a476b480e7/app/main.py#L174-L242), [app/agent.py](https://github.com/sunnymurali/Deep_agents_Harness/blob/c4e240895625b4dd228313babf6585a476b480e7/app/agent.py#L61-L166), [app/agent.py](https://github.com/sunnymurali/Deep_agents_Harness/blob/c4e240895625b4dd228313babf6585a476b480e7/app/agent.py#L199-L203), [app/agent.py](https://github.com/sunnymurali/Deep_agents_Harness/blob/c4e240895625b4dd228313babf6585a476b480e7/app/agent.py#L224-L302)
- Basis: structural
- Confidence: high
- Caveats: Structured invalidity or evidence issues can survive the bounded retry limit; the summary fallback is marked unverified.

## S2 — Coordination

- State: —
- Function: Stabilization between operational question runs.
- Disturbance / variety regulated: Potential contention between questions sharing documents or service resources.
- Decisive decision or feedback right: No application-defined inter-unit disturbance/adjustment loop identified.
- Decision owner: Server and graph library own execution mechanics; there is no witnessed application coordination actor.
- Supporting / enforcement mechanisms: Request-specific queues, worker thread, read-only document tools and run-scoped state.
- Closure path: Updates return within one graph and stream to one client.
- Boundary reachability: Checked request dispatch, state, document access and the graph constructor including its dependency-provided generic capabilities.
- Why this is / is not agent-owned: No first-party coordination relation with subsequent behavior between distinct local operations is wired; creating parallel request workers or generic delegation is insufficient.
- Evidence: [app/main.py](https://github.com/sunnymurali/Deep_agents_Harness/blob/c4e240895625b4dd228313babf6585a476b480e7/app/main.py#L174-L242), [app/agent.py](https://github.com/sunnymurali/Deep_agents_Harness/blob/c4e240895625b4dd228313babf6585a476b480e7/app/agent.py#L29-L50), [app/agent.py](https://github.com/sunnymurali/Deep_agents_Harness/blob/c4e240895625b4dd228313babf6585a476b480e7/app/agent.py#L61-L202), [app/store.py](https://github.com/sunnymurali/Deep_agents_Harness/blob/c4e240895625b4dd228313babf6585a476b480e7/app/store.py)
- Basis: structural
- Confidence: high
- Caveats: Dependency internals are not separately graded.

### Absence scope

- Surfaces inspected: [app/main.py](https://github.com/sunnymurali/Deep_agents_Harness/blob/c4e240895625b4dd228313babf6585a476b480e7/app/main.py#L174-L242), [app/agent.py](https://github.com/sunnymurali/Deep_agents_Harness/blob/c4e240895625b4dd228313babf6585a476b480e7/app/agent.py#L29-L50), [app/agent.py](https://github.com/sunnymurali/Deep_agents_Harness/blob/c4e240895625b4dd228313babf6585a476b480e7/app/agent.py#L61-L202), [app/store.py](https://github.com/sunnymurali/Deep_agents_Harness/blob/c4e240895625b4dd228313babf6585a476b480e7/app/store.py)
- Plausible first-party paths checked: Checked request dispatch, state, document access and the graph constructor including its dependency-provided generic capabilities.
- Why no material first-party path remains: No first-party coordination relation with subsequent behavior between distinct local operations is wired; creating parallel request workers or generic delegation is insufficient.

## S3 — Inside-and-now control

- State: —
- Function: Whole-application current control.
- Disturbance / variety regulated: Service load, current question run failures or contention.
- Decisive decision or feedback right: No system-level current reallocation or performance intervention path identified.
- Decision owner: The operator creates requests and sets settings; each graph handles its own limits.
- Supporting / enforcement mechanisms: Step cap, request disconnect, trace/health and document operations.
- Closure path: Disconnect/limit signals terminate the originating run only.
- Boundary reachability: Checked the ask route, per-run cap, health surface and trace export.
- Why this is / is not agent-owned: No shipped actor combines system-wide current evidence with a control decision returning into document operations.
- Evidence: [app/main.py](https://github.com/sunnymurali/Deep_agents_Harness/blob/c4e240895625b4dd228313babf6585a476b480e7/app/main.py#L97-L128), [app/main.py](https://github.com/sunnymurali/Deep_agents_Harness/blob/c4e240895625b4dd228313babf6585a476b480e7/app/main.py#L174-L242), [app/agent.py](https://github.com/sunnymurali/Deep_agents_Harness/blob/c4e240895625b4dd228313babf6585a476b480e7/app/agent.py#L224-L309)
- Basis: structural
- Confidence: high
- Caveats: Deployment-level control is outside the assessed boundary.

### Absence scope

- Surfaces inspected: [app/main.py](https://github.com/sunnymurali/Deep_agents_Harness/blob/c4e240895625b4dd228313babf6585a476b480e7/app/main.py#L97-L128), [app/main.py](https://github.com/sunnymurali/Deep_agents_Harness/blob/c4e240895625b4dd228313babf6585a476b480e7/app/main.py#L174-L242), [app/agent.py](https://github.com/sunnymurali/Deep_agents_Harness/blob/c4e240895625b4dd228313babf6585a476b480e7/app/agent.py#L224-L309)
- Plausible first-party paths checked: Checked the ask route, per-run cap, health surface and trace export.
- Why no material first-party path remains: No shipped actor combines system-wide current evidence with a control decision returning into document operations.

## S3* — Complementary audit

- State: —
- Function: Complementary audit of an operational claim.
- Disturbance / variety regulated: An answer may quote an unread or missing source, or contain a number without supporting evidence.
- Decisive decision or feedback right: No complementary audit acting through current control identified.
- Decision owner: Deterministic evidence code checks answer submissions on the ordinary route.
- Supporting / enforcement mechanisms: Local quote and numeric checks, schema validation and tracing.
- Closure path: Failures feed retry instructions into the same S1 loop; scores report the same result.
- Boundary reachability: Checked answer verification and optional trace callbacks for alternate sampling, independent judgment and control feedback.
- Why this is / is not agent-owned: Validation is routine output quality control and lacks a separate alternative audit path into a controller.
- Evidence: [app/evidence.py](https://github.com/sunnymurali/Deep_agents_Harness/blob/c4e240895625b4dd228313babf6585a476b480e7/app/evidence.py#L29-L73), [app/agent.py](https://github.com/sunnymurali/Deep_agents_Harness/blob/c4e240895625b4dd228313babf6585a476b480e7/app/agent.py#L126-L166), [app/agent.py](https://github.com/sunnymurali/Deep_agents_Harness/blob/c4e240895625b4dd228313babf6585a476b480e7/app/agent.py#L287-L302), [app/tracing.py](https://github.com/sunnymurali/Deep_agents_Harness/blob/c4e240895625b4dd228313babf6585a476b480e7/app/tracing.py)
- Basis: structural
- Confidence: high
- Caveats: Strong literal checks do not establish semantic entailment for every claim.

### Absence scope

- Surfaces inspected: [app/evidence.py](https://github.com/sunnymurali/Deep_agents_Harness/blob/c4e240895625b4dd228313babf6585a476b480e7/app/evidence.py#L29-L73), [app/agent.py](https://github.com/sunnymurali/Deep_agents_Harness/blob/c4e240895625b4dd228313babf6585a476b480e7/app/agent.py#L126-L166), [app/agent.py](https://github.com/sunnymurali/Deep_agents_Harness/blob/c4e240895625b4dd228313babf6585a476b480e7/app/agent.py#L287-L302), [app/tracing.py](https://github.com/sunnymurali/Deep_agents_Harness/blob/c4e240895625b4dd228313babf6585a476b480e7/app/tracing.py)
- Plausible first-party paths checked: Checked answer verification and optional trace callbacks for alternate sampling, independent judgment and control feedback.
- Why no material first-party path remains: Validation is routine output quality control and lacks a separate alternative audit path into a controller.

## S4 — Outside-and-then intelligence

- State: —
- Function: Externally informed prospective capability adaptation.
- Disturbance / variety regulated: Documents, tools or OCR conditions may change.
- Decisive decision or feedback right: No option-generation and operational adoption path identified.
- Decision owner: Operators choose model and OCR configuration; the model handles the current question.
- Supporting / enforcement mechanisms: Engines, ingestion fallback and task-local evidence collection.
- Closure path: New documents create new query data; retries affect the current result.
- Boundary reachability: Checked engine registry/contract, ingest, server startup, graph configuration and Langfuse scoring.
- Why this is / is not agent-owned: These are parsing and current operations surfaces. No shipped loop develops and adopts capability changes from future/external evidence.
- Evidence: [app/config.py](https://github.com/sunnymurali/Deep_agents_Harness/blob/c4e240895625b4dd228313babf6585a476b480e7/app/config.py), [app/engines/base.py](https://github.com/sunnymurali/Deep_agents_Harness/blob/c4e240895625b4dd228313babf6585a476b480e7/app/engines/base.py), [app/engines/__init__.py](https://github.com/sunnymurali/Deep_agents_Harness/blob/c4e240895625b4dd228313babf6585a476b480e7/app/engines/__init__.py), [app/store.py](https://github.com/sunnymurali/Deep_agents_Harness/blob/c4e240895625b4dd228313babf6585a476b480e7/app/store.py#L44-L60), [app/agent.py](https://github.com/sunnymurali/Deep_agents_Harness/blob/c4e240895625b4dd228313babf6585a476b480e7/app/agent.py#L287-L302)
- Basis: structural
- Confidence: high
- Caveats: Adding another OCR engine requires developer registration.

### Absence scope

- Surfaces inspected: [app/config.py](https://github.com/sunnymurali/Deep_agents_Harness/blob/c4e240895625b4dd228313babf6585a476b480e7/app/config.py), [app/engines/base.py](https://github.com/sunnymurali/Deep_agents_Harness/blob/c4e240895625b4dd228313babf6585a476b480e7/app/engines/base.py), [app/engines/__init__.py](https://github.com/sunnymurali/Deep_agents_Harness/blob/c4e240895625b4dd228313babf6585a476b480e7/app/engines/__init__.py), [app/store.py](https://github.com/sunnymurali/Deep_agents_Harness/blob/c4e240895625b4dd228313babf6585a476b480e7/app/store.py#L44-L60), [app/agent.py](https://github.com/sunnymurali/Deep_agents_Harness/blob/c4e240895625b4dd228313babf6585a476b480e7/app/agent.py#L287-L302)
- Plausible first-party paths checked: Checked engine registry/contract, ingest, server startup, graph configuration and Langfuse scoring.
- Why no material first-party path remains: These are parsing and current operations surfaces. No shipped loop develops and adopts capability changes from future/external evidence.

## S5 — Policy and identity

- State: —
- Function: Ultimate identity and policy decision for the document assistant.
- Disturbance / variety regulated: An exceptional objective could require a changed application mandate.
- Decisive decision or feedback right: No identity/policy dispute or parent return path identified.
- Decision owner: Deployers configure the service; callers supply a question or result schema.
- Supporting / enforcement mechanisms: System prompt, explicit answer modes and input validation.
- Closure path: Prompt/schema scope the current question and leave the deployed mandate fixed.
- Boundary reachability: Checked system prompt, configuration, question schema and mode dispatch.
- Why this is / is not agent-owned: Task schema selection and deployer configuration supply inputs, without an operative policy decision channel returning into subsequent operations.
- Evidence: [app/agent.py](https://github.com/sunnymurali/Deep_agents_Harness/blob/c4e240895625b4dd228313babf6585a476b480e7/app/agent.py#L171-L202), [app/config.py](https://github.com/sunnymurali/Deep_agents_Harness/blob/c4e240895625b4dd228313babf6585a476b480e7/app/config.py), [app/main.py](https://github.com/sunnymurali/Deep_agents_Harness/blob/c4e240895625b4dd228313babf6585a476b480e7/app/main.py#L174-L191)
- Basis: structural
- Confidence: high
- Caveats: Maintainer activity and the external provider are adjacent.

### Absence scope

- Surfaces inspected: [app/agent.py](https://github.com/sunnymurali/Deep_agents_Harness/blob/c4e240895625b4dd228313babf6585a476b480e7/app/agent.py#L171-L202), [app/config.py](https://github.com/sunnymurali/Deep_agents_Harness/blob/c4e240895625b4dd228313babf6585a476b480e7/app/config.py), [app/main.py](https://github.com/sunnymurali/Deep_agents_Harness/blob/c4e240895625b4dd228313babf6585a476b480e7/app/main.py#L174-L191)
- Plausible first-party paths checked: Checked system prompt, configuration, question schema and mode dispatch.
- Why no material first-party path remains: Task schema selection and deployer configuration supply inputs, without an operative policy decision channel returning into subsequent operations.

## Recursion

One deployed document assessment application. A question creates one ephemeral graph execution against a selected document.

## Variety and escalation

The graph uses a recursion limit, bounded evidence rejection, structured schema checking and run cancellation tied to the streaming client. OCR fallbacks occur during ingest. Unverified answers can be explicitly delivered after rejected attempts are exhausted.

## Evidence gaps

Four offline assertions at the exact pin covered accepted evidence, unsupported number, unread unit rejection, and optional summary evidence. No live model or OCR run. Public repository had no declared SPDX value in GitHub metadata. No source was redistributed.
