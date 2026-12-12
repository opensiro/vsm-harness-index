---
harness_id: mayank953-multi-agent-harness
project_name: Multi-Agent Harness
repository: https://github.com/mayank953/multi-agent-harness
review_ref: 4f5cc323aa05cac2ce5426d49861d7991f5d2397
reviewed_at: 2026-12-12
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: —
autonomy_s3: —
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---

# Multi-Agent Harness

## Review boundary

- System in focus: The CreateHQ Assistant on the pinned main branch, running through the shipped Streamlit app.
- Purpose and identity: Respond to employee questions and perform bounded enterprise tool actions.
- Relevant environment: Demo employees, organization documents, optional MCP time/web/directory services, configured chat and decision models.
- Standard-distribution boundary: Streamlit application, LangChain/LangGraph agent and shipped persistence, middleware and tool bindings.
- Credited operating / distribution surfaces: Supervisor and specialist agent builders, app streaming and approval resumption, principal context, stored facts and messages.
- Adjacent first-party surfaces excluded from ownership: Earlier branch tutorials, fake providers, test/CI, standalone golden-case benchmark and external provider internals.
- First-party operating / deployment modes considered: Configured model, optional small/large routing, supported MCP connections, SQLite-backed service and per-email approval. Fixture-only mode is not positive agent evidence.
- Recursion level: One installed assistance service. The specialists are context-isolated callable subroutines within a user task.
- Reviewed revision: 4f5cc323aa05cac2ce5426d49861d7991f5d2397
- Observation date: 2026-12-12
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The app opens durable state and instantiates the main agent. The model can use direct tools, delegate to one of three specialized agents, or answer. Specialists receive only a question plus the caller's user context and return their final answer. Normal tool results return into the LangGraph loop. Middleware manages retries, routing and context. The app can pause and resume a thread for a specific email approval. [app.py:24-35](https://github.com/mayank953/multi-agent-harness/blob/4f5cc323aa05cac2ce5426d49861d7991f5d2397/app.py#L24-L35), [app.py:96-120](https://github.com/mayank953/multi-agent-harness/blob/4f5cc323aa05cac2ce5426d49861d7991f5d2397/app.py#L96-L120), [src/harness_demo/agent.py:38-78](https://github.com/mayank953/multi-agent-harness/blob/4f5cc323aa05cac2ce5426d49861d7991f5d2397/src/harness_demo/agent.py#L38-L78), [src/harness_demo/agents.py:31-72](https://github.com/mayank953/multi-agent-harness/blob/4f5cc323aa05cac2ce5426d49861d7991f5d2397/src/harness_demo/agents.py#L31-L72), [src/harness_demo/run.py:40-62](https://github.com/mayank953/multi-agent-harness/blob/4f5cc323aa05cac2ce5426d49861d7991f5d2397/src/harness_demo/run.py#L40-L62), [src/harness_demo/persistence.py:20-53](https://github.com/mayank953/multi-agent-harness/blob/4f5cc323aa05cac2ce5426d49861d7991f5d2397/src/harness_demo/persistence.py#L20-L53).

## Operational model

The main model owns service decisions on each request. The graph provides user-bound operations and isolated support agents for documentation, public web, and colleagues. The invitation to approve an email is specific to that tool effect. Standalone evaluation grades repeated cases outside the live service loop.

## S1 — Operations

- State: A
- Function: Answer an employee question and carry out bounded permitted actions.
- Disturbance / variety regulated: User intent, principal and access, tool observations, capability availability, and provider or tool failure.
- Decisive decision or feedback right: Select a tool, delegate an investigation, use messages and tool results, or end with an answer.
- Decision owner: The configured supervisor model, with the invoked specialist model owning its local research choices.
- Supporting / enforcement mechanisms: LangChain agent graph, context-bound tools, guardrail middleware, persistent sessions and explicit send-email interrupt.
- Closure path: The app streams the wired agent. Each specialist or tool returns a result to the same parent turn. The model can continue with new actions before returning output.
- Boundary reachability: The Streamlit startup directly calls build_agent with real configured models and installed tool bindings. No custom orchestration is needed for the demonstrated local decision path.
- Why this is / is not agent-owned: The model supplies task-contingent choices; framework and developer configuration implement the constraints and feedback channel.
- Evidence: [app.py:24-35](https://github.com/mayank953/multi-agent-harness/blob/4f5cc323aa05cac2ce5426d49861d7991f5d2397/app.py#L24-L35), [app.py:96-120](https://github.com/mayank953/multi-agent-harness/blob/4f5cc323aa05cac2ce5426d49861d7991f5d2397/app.py#L96-L120), [src/harness_demo/agent.py:38-61](https://github.com/mayank953/multi-agent-harness/blob/4f5cc323aa05cac2ce5426d49861d7991f5d2397/src/harness_demo/agent.py#L38-L61), [src/harness_demo/agents.py:40-72](https://github.com/mayank953/multi-agent-harness/blob/4f5cc323aa05cac2ce5426d49861d7991f5d2397/src/harness_demo/agents.py#L40-L72), [src/harness_demo/run.py:40-56](https://github.com/mayank953/multi-agent-harness/blob/4f5cc323aa05cac2ce5426d49861d7991f5d2397/src/harness_demo/run.py#L40-L56)
- Basis: structural
- Confidence: high
- Caveats: Model and external MCP availability depend on deployment. Email sends require the separate first-party consent path.

## S2 — Coordination

- State: —
- Function: Coordination was checked at this recursion.
- Disturbance / variety regulated: Possible conflict or repeated retrieval between documentation, web and colleague specialists.
- Decisive decision or feedback right: No function-specific decision channel was found.
- Decision owner: No first-party owner of this function was established.
- Supporting / enforcement mechanisms: Team tool wrappers, shared principal context, independent thread state and supervisor prompt.
- Closure path: Each isolated invocation returns an answer to its caller without shared commitments, a feedback channel between specialists, or coordination over interference between separate continuing operational units.
- Why this is / is not agent-owned: The linked stages and controls do not establish this organizational right.
- Evidence: [src/harness_demo/agents.py:40-72](https://github.com/mayank953/multi-agent-harness/blob/4f5cc323aa05cac2ce5426d49861d7991f5d2397/src/harness_demo/agents.py#L40-L72), [src/harness_demo/agent.py:38-56](https://github.com/mayank953/multi-agent-harness/blob/4f5cc323aa05cac2ce5426d49861d7991f5d2397/src/harness_demo/agent.py#L38-L56), [src/harness_demo/persistence.py:20-53](https://github.com/mayank953/multi-agent-harness/blob/4f5cc323aa05cac2ce5426d49861d7991f5d2397/src/harness_demo/persistence.py#L20-L53)
- Basis: structural
- Confidence: high
- Caveats: The finding is limited to the reviewed distribution and recursion.

### Absence scope

- Surfaces inspected: Team tool wrappers, shared principal context, independent thread state and supervisor prompt.
- Plausible first-party paths checked: Possible conflict or repeated retrieval between documentation, web and colleague specialists.
- Why no material first-party path remains: Each isolated invocation returns an answer to its caller without shared commitments, a feedback channel between specialists, or coordination over interference between separate continuing operational units.

## S3 — Inside-and-now control

- State: —
- Function: Inside-and-now control was checked at this recursion.
- Disturbance / variety regulated: Models might govern workload across ongoing sessions or an operator might revise commitments from a whole-service view.
- Decisive decision or feedback right: No function-specific decision channel was found.
- Decision owner: No first-party owner of this function was established.
- Supporting / enforcement mechanisms: Supervisor planner, router, agent profiles, limit/retry middleware and email approval.
- Closure path: Planner and router govern one request. The UI resumption applies one authorized tool decision. No whole-service actor receives current commitments or allocates shared capacity back to the running operations.
- Why this is / is not agent-owned: The linked stages and controls do not establish this organizational right.
- Evidence: [src/harness_demo/agent.py:38-78](https://github.com/mayank953/multi-agent-harness/blob/4f5cc323aa05cac2ce5426d49861d7991f5d2397/src/harness_demo/agent.py#L38-L78), [src/harness_demo/middleware.py:101-140](https://github.com/mayank953/multi-agent-harness/blob/4f5cc323aa05cac2ce5426d49861d7991f5d2397/src/harness_demo/middleware.py#L101-L140), [app.py:96-120](https://github.com/mayank953/multi-agent-harness/blob/4f5cc323aa05cac2ce5426d49861d7991f5d2397/app.py#L96-L120)
- Basis: structural
- Confidence: high
- Caveats: The finding is limited to the reviewed distribution and recursion.

### Absence scope

- Surfaces inspected: Supervisor planner, router, agent profiles, limit/retry middleware and email approval.
- Plausible first-party paths checked: Models might govern workload across ongoing sessions or an operator might revise commitments from a whole-service view.
- Why no material first-party path remains: Planner and router govern one request. The UI resumption applies one authorized tool decision. No whole-service actor receives current commitments or allocates shared capacity back to the running operations.

## S3* — Complementary audit

- State: —
- Function: Complementary audit was checked at this recursion.
- Disturbance / variety regulated: Potential complementary replay or anomaly review that returns failures to a service controller for correction.
- Decisive decision or feedback right: No function-specific decision channel was found.
- Decision owner: No first-party owner of this function was established.
- Supporting / enforcement mechanisms: Tool screening, trace emission and standalone golden-case judge runner.
- Closure path: The shipped evaluator is a separate developer invocation. It scores fixture trials and optionally writes Langfuse scores, but supplies no feedback consumer or authorization path that revises live service operation. Inline guards stay on the production route.
- Why this is / is not agent-owned: The linked stages and controls do not establish this organizational right.
- Evidence: [src/harness_demo/evals.py:52-118](https://github.com/mayank953/multi-agent-harness/blob/4f5cc323aa05cac2ce5426d49861d7991f5d2397/src/harness_demo/evals.py#L52-L118), [src/harness_demo/agent.py:38-61](https://github.com/mayank953/multi-agent-harness/blob/4f5cc323aa05cac2ce5426d49861d7991f5d2397/src/harness_demo/agent.py#L38-L61), [src/harness_demo/observability.py:47-79](https://github.com/mayank953/multi-agent-harness/blob/4f5cc323aa05cac2ce5426d49861d7991f5d2397/src/harness_demo/observability.py#L47-L79)
- Basis: structural
- Confidence: high
- Caveats: The finding is limited to the reviewed distribution and recursion.

### Absence scope

- Surfaces inspected: Tool screening, trace emission and standalone golden-case judge runner.
- Plausible first-party paths checked: Potential complementary replay or anomaly review that returns failures to a service controller for correction.
- Why no material first-party path remains: The shipped evaluator is a separate developer invocation. It scores fixture trials and optionally writes Langfuse scores, but supplies no feedback consumer or authorization path that revises live service operation. Inline guards stay on the production route.

## S4 — Outside-and-then intelligence

- State: —
- Function: Outside-and-then intelligence was checked at this recursion.
- Disturbance / variety regulated: External observations or eval weaknesses entering a future capability selection and deployment loop.
- Decisive decision or feedback right: No function-specific decision channel was found.
- Decision owner: No first-party owner of this function was established.
- Supporting / enforcement mechanisms: Web specialist, memory fact selection, configurable model routing and evaluation output.
- Closure path: Web information and persistent per-user facts return as content for concrete requests. Configured routing selects among existing providers, and benchmark scores stop at reporting. No shipped loop chooses and adopts prospective service capability changes.
- Why this is / is not agent-owned: The linked stages and controls do not establish this organizational right.
- Evidence: [src/harness_demo/agents.py:45-72](https://github.com/mayank953/multi-agent-harness/blob/4f5cc323aa05cac2ce5426d49861d7991f5d2397/src/harness_demo/agents.py#L45-L72), [src/harness_demo/memory.py:49-115](https://github.com/mayank953/multi-agent-harness/blob/4f5cc323aa05cac2ce5426d49861d7991f5d2397/src/harness_demo/memory.py#L49-L115), [src/harness_demo/agent.py:64-78](https://github.com/mayank953/multi-agent-harness/blob/4f5cc323aa05cac2ce5426d49861d7991f5d2397/src/harness_demo/agent.py#L64-L78), [src/harness_demo/evals.py:103-118](https://github.com/mayank953/multi-agent-harness/blob/4f5cc323aa05cac2ce5426d49861d7991f5d2397/src/harness_demo/evals.py#L103-L118)
- Basis: structural
- Confidence: high
- Caveats: The finding is limited to the reviewed distribution and recursion.

### Absence scope

- Surfaces inspected: Web specialist, memory fact selection, configurable model routing and evaluation output.
- Plausible first-party paths checked: External observations or eval weaknesses entering a future capability selection and deployment loop.
- Why no material first-party path remains: Web information and persistent per-user facts return as content for concrete requests. Configured routing selects among existing providers, and benchmark scores stop at reporting. No shipped loop chooses and adopts prospective service capability changes.

## S5 — Policy and identity

- State: —
- Function: Policy and identity was checked at this recursion.
- Disturbance / variety regulated: A durable organizational-policy issue reaching an ultimate authority and returning as changed constraints for later sessions.
- Decisive decision or feedback right: No function-specific decision channel was found.
- Decision owner: No first-party owner of this function was established.
- Supporting / enforcement mechanisms: User context and agent prompt resolution, inline guardrails, human interrupt and benchmark settings.
- Closure path: The tracked human decision approves or disposes of a specific email. Configured prompts, identity and guardrails supply bounds with no separate policy-decision and adoption path in the shipped assistant.
- Why this is / is not agent-owned: The linked stages and controls do not establish this organizational right.
- Evidence: [src/harness_demo/agent.py:38-78](https://github.com/mayank953/multi-agent-harness/blob/4f5cc323aa05cac2ce5426d49861d7991f5d2397/src/harness_demo/agent.py#L38-L78), [src/harness_demo/middleware.py:40-58](https://github.com/mayank953/multi-agent-harness/blob/4f5cc323aa05cac2ce5426d49861d7991f5d2397/src/harness_demo/middleware.py#L40-L58), [src/harness_demo/middleware.py:82-118](https://github.com/mayank953/multi-agent-harness/blob/4f5cc323aa05cac2ce5426d49861d7991f5d2397/src/harness_demo/middleware.py#L82-L118), [app.py:96-120](https://github.com/mayank953/multi-agent-harness/blob/4f5cc323aa05cac2ce5426d49861d7991f5d2397/app.py#L96-L120)
- Basis: structural
- Confidence: high
- Caveats: The finding is limited to the reviewed distribution and recursion.

### Absence scope

- Surfaces inspected: User context and agent prompt resolution, inline guardrails, human interrupt and benchmark settings.
- Plausible first-party paths checked: A durable organizational-policy issue reaching an ultimate authority and returning as changed constraints for later sessions.
- Why no material first-party path remains: The tracked human decision approves or disposes of a specific email. Configured prompts, identity and guardrails supply bounds with no separate policy-decision and adoption path in the shipped assistant.

## Recursion

Per-agent context boundaries distinguish implementation roles within one service. The inspected deployment does not evidence recursive viable organizational cells.

## Variety and escalation

Specialized retrieval, model routing, retries, tool screening and email interruption attenuate request variety. Interrupt/resume recovers one tool decision for the same thread.

## Evidence gaps

Findings are source-backed at the frozen main revision. No live model, email send or hosted MCP request was issued.
