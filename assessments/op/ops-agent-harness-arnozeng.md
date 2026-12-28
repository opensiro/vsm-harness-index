---
harness_id: ops-agent-harness-arnozeng
project_name: Ops Agent Harness (Arnozeng)
repository: https://github.com/arnozeng98/agent-harness
review_ref: 81cf9baff3bdb17ff6af5569f3b2cf786f15b2df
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

# Ops Agent Harness (Arnozeng)

## Review boundary

- System in focus: The operations-assistant harness served by the Cloudflare Worker and its first-party local equivalent.
- Purpose and identity: Answer a supplied service-operations objective using operational fixture data, a knowledge base, and a gated incident record.
- Relevant environment: An operator, an OpenAI-compatible provider, locally seeded service/knowledge data and D1 incidents.
- Standard-distribution boundary: Worker application, Durable Object run executor, service bindings, tool registry and API/operator UI. Runtime dependencies are considered through the repository's binding points.
- Credited operating / distribution surfaces: Worker API and web/CLI clients, with deployed or local Worker bindings.
- Adjacent first-party surfaces excluded from ownership: Scripted test-only provider, stand-alone mock model process, optional external model vendor and external paging.
- First-party operating / deployment modes considered: Cloudflare-hosted mode with a configured model and local Wrangler mode; scripted mocks considered only as control-path corroboration.
- Recursion level: One deployed assistant harness. A durable run is an operational instance interacting with task-local service data; models and Cloudflare resources are infrastructure or environment at this boundary.
- Reviewed revision: 81cf9baff3bdb17ff6af5569f3b2cf786f15b2df
- Observation date: 2026-12-28
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.10
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.10

## Repository architecture

The Worker constructs a provider, D1-backed stores and a fixed registry. Each run has an alarm-driven executor that reloads persisted state and moves one step at a time. [wrangler.jsonc](https://github.com/arnozeng98/agent-harness/blob/81cf9baff3bdb17ff6af5569f3b2cf786f15b2df/wrangler.jsonc), [src/worker/index.ts](https://github.com/arnozeng98/agent-harness/blob/81cf9baff3bdb17ff6af5569f3b2cf786f15b2df/src/worker/index.ts), [src/worker/services.ts](https://github.com/arnozeng98/agent-harness/blob/81cf9baff3bdb17ff6af5569f3b2cf786f15b2df/src/worker/services.ts), [src/worker/executor.ts](https://github.com/arnozeng98/agent-harness/blob/81cf9baff3bdb17ff6af5569f3b2cf786f15b2df/src/worker/executor.ts).

## Operational model

A submitted objective creates a run and schedules it. The model selects service lookup, knowledge-base search, incident proposal or an answer. Persisted tool results re-enter the provider message history. The incident write requires operator approval; the read-tool path remains operational autonomously.

## S1 — Operations

- State: A
- Function: Investigate an operations objective and return a diagnosis or response.
- Disturbance / variety regulated: Uncertain service state and incomplete run-specific evidence.
- Decisive decision or feedback right: Select the next meaningful service/knowledge action or terminate with an answer.
- Decision owner: The configured model in the Worker agent loop; the human retains the gated incident-write decision.
- Supporting / enforcement mechanisms: The runtime schedules, validates, executes and persists calls; the model sees the results.
- Closure path: API start → provider tool choice → tool message in D1 → next model turn → terminal answer.
- Boundary reachability: Production service construction binds the same harness to the real provider, D1 and registry, and the executor drives it after the request.
- Why this is / is not agent-owned: The model can choose and revise operational actions from observations without approval on the read path.
- Evidence: [src/worker/services.ts](https://github.com/arnozeng98/agent-harness/blob/81cf9baff3bdb17ff6af5569f3b2cf786f15b2df/src/worker/services.ts), [src/worker/app.ts](https://github.com/arnozeng98/agent-harness/blob/81cf9baff3bdb17ff6af5569f3b2cf786f15b2df/src/worker/app.ts#L110-L125), [src/worker/harness/harness.ts](https://github.com/arnozeng98/agent-harness/blob/81cf9baff3bdb17ff6af5569f3b2cf786f15b2df/src/worker/harness/harness.ts#L113-L176), [src/worker/harness/harness.ts](https://github.com/arnozeng98/agent-harness/blob/81cf9baff3bdb17ff6af5569f3b2cf786f15b2df/src/worker/harness/harness.ts#L290-L385), [src/worker/executor.ts](https://github.com/arnozeng98/agent-harness/blob/81cf9baff3bdb17ff6af5569f3b2cf786f15b2df/src/worker/executor.ts), [src/worker/tools/index.ts](https://github.com/arnozeng98/agent-harness/blob/81cf9baff3bdb17ff6af5569f3b2cf786f15b2df/src/worker/tools/index.ts)
- Basis: structural
- Confidence: high
- Caveats: A separate human approval applies to the incident write; a test provider does not establish model autonomy.

## S2 — Coordination

- State: —
- Function: Stabilization between concurrently instantiated operational runs.
- Disturbance / variety regulated: Potential conflicting actions on shared service data and incident state.
- Decisive decision or feedback right: No shipped inter-run adjustment right identified.
- Decision owner: The Durable Object serializes steps within one run; storage deduplicates replay of a call.
- Supporting / enforcement mechanisms: Per-run alarms, D1 store, incident key scoped to run and call.
- Closure path: A retry reuses one incident row; no cross-run coordination feedback reaches subsequent choices.
- Boundary reachability: Checked one executor per run and the shared incident write/read path.
- Why this is / is not agent-owned: The storage guard regulates retries of the same call and the scheduler moves one run, so neither closes inter-S1 adjustment.
- Evidence: [src/worker/executor.ts](https://github.com/arnozeng98/agent-harness/blob/81cf9baff3bdb17ff6af5569f3b2cf786f15b2df/src/worker/executor.ts), [src/worker/tools/create-incident.ts](https://github.com/arnozeng98/agent-harness/blob/81cf9baff3bdb17ff6af5569f3b2cf786f15b2df/src/worker/tools/create-incident.ts), [src/worker/data/d1-ops-data.ts](https://github.com/arnozeng98/agent-harness/blob/81cf9baff3bdb17ff6af5569f3b2cf786f15b2df/src/worker/data/d1-ops-data.ts)
- Basis: structural
- Confidence: high
- Caveats: Does not rule out a separate operator dispatch system.

### Absence scope

- Surfaces inspected: [src/worker/executor.ts](https://github.com/arnozeng98/agent-harness/blob/81cf9baff3bdb17ff6af5569f3b2cf786f15b2df/src/worker/executor.ts), [src/worker/tools/create-incident.ts](https://github.com/arnozeng98/agent-harness/blob/81cf9baff3bdb17ff6af5569f3b2cf786f15b2df/src/worker/tools/create-incident.ts), [src/worker/data/d1-ops-data.ts](https://github.com/arnozeng98/agent-harness/blob/81cf9baff3bdb17ff6af5569f3b2cf786f15b2df/src/worker/data/d1-ops-data.ts)
- Plausible first-party paths checked: Checked one executor per run and the shared incident write/read path.
- Why no material first-party path remains: The storage guard regulates retries of the same call and the scheduler moves one run, so neither closes inter-S1 adjustment.

## S3 — Inside-and-now control

- State: —
- Function: Current control across the deployed assistant's operations.
- Disturbance / variety regulated: Potential resource or priority competition among concurrent runs.
- Decisive decision or feedback right: No integrated current-control decision across runs identified.
- Decision owner: Operators bound, cancel or approve individual runs; environment sets global defaults.
- Supporting / enforcement mechanisms: Run list, per-run budgets, cancellation, resumption and approval endpoints.
- Closure path: Per-run cancel/approval modifies that run; no whole-system resource arbitration with return to multiple runs.
- Boundary reachability: Checked operational list/detail and all run change endpoints, plus executor and configuration bindings.
- Why this is / is not agent-owned: The evidence establishes local human supervision, without an implemented whole-system control or function-specific construction path.
- Evidence: [src/worker/app.ts](https://github.com/arnozeng98/agent-harness/blob/81cf9baff3bdb17ff6af5569f3b2cf786f15b2df/src/worker/app.ts#L110-L186), [src/worker/services.ts](https://github.com/arnozeng98/agent-harness/blob/81cf9baff3bdb17ff6af5569f3b2cf786f15b2df/src/worker/services.ts), [src/worker/executor.ts](https://github.com/arnozeng98/agent-harness/blob/81cf9baff3bdb17ff6af5569f3b2cf786f15b2df/src/worker/executor.ts)
- Basis: structural
- Confidence: high
- Caveats: An operator may follow a broader management procedure outside the shipped loop.

### Absence scope

- Surfaces inspected: [src/worker/app.ts](https://github.com/arnozeng98/agent-harness/blob/81cf9baff3bdb17ff6af5569f3b2cf786f15b2df/src/worker/app.ts#L110-L186), [src/worker/services.ts](https://github.com/arnozeng98/agent-harness/blob/81cf9baff3bdb17ff6af5569f3b2cf786f15b2df/src/worker/services.ts), [src/worker/executor.ts](https://github.com/arnozeng98/agent-harness/blob/81cf9baff3bdb17ff6af5569f3b2cf786f15b2df/src/worker/executor.ts)
- Plausible first-party paths checked: Checked operational list/detail and all run change endpoints, plus executor and configuration bindings.
- Why no material first-party path remains: The evidence establishes local human supervision, without an implemented whole-system control or function-specific construction path.

## S3* — Complementary audit

- State: —
- Function: Complementary audit of operational claims.
- Disturbance / variety regulated: Disagreement between an assistant report and underlying action reality.
- Decisive decision or feedback right: No independent complementary audit judgment routed to control identified.
- Decision owner: Trace readers are operators or clients of the same run store.
- Supporting / enforcement mechanisms: Routine events, messages, approvals and provider request logs.
- Closure path: Exposing the routine trace aids inspection, but no complementary audit path has an actor and feedback to current control.
- Boundary reachability: Checked run detail, message and events endpoints and the harness emission/write path.
- Why this is / is not agent-owned: The listed surfaces read ordinary records. No separately wired sampling, independent decision or audit-driven intervention was found.
- Evidence: [src/worker/app.ts](https://github.com/arnozeng98/agent-harness/blob/81cf9baff3bdb17ff6af5569f3b2cf786f15b2df/src/worker/app.ts#L134-L161), [src/worker/harness/harness.ts](https://github.com/arnozeng98/agent-harness/blob/81cf9baff3bdb17ff6af5569f3b2cf786f15b2df/src/worker/harness/harness.ts#L265-L290), [src/worker/executor.ts](https://github.com/arnozeng98/agent-harness/blob/81cf9baff3bdb17ff6af5569f3b2cf786f15b2df/src/worker/executor.ts)
- Basis: structural
- Confidence: high
- Caveats: Storage-level trace visibility alone is not an audit arrangement.

### Absence scope

- Surfaces inspected: [src/worker/app.ts](https://github.com/arnozeng98/agent-harness/blob/81cf9baff3bdb17ff6af5569f3b2cf786f15b2df/src/worker/app.ts#L134-L161), [src/worker/harness/harness.ts](https://github.com/arnozeng98/agent-harness/blob/81cf9baff3bdb17ff6af5569f3b2cf786f15b2df/src/worker/harness/harness.ts#L265-L290), [src/worker/executor.ts](https://github.com/arnozeng98/agent-harness/blob/81cf9baff3bdb17ff6af5569f3b2cf786f15b2df/src/worker/executor.ts)
- Plausible first-party paths checked: Checked run detail, message and events endpoints and the harness emission/write path.
- Why no material first-party path remains: The listed surfaces read ordinary records. No separately wired sampling, independent decision or audit-driven intervention was found.

## S4 — Outside-and-then intelligence

- State: —
- Function: Prospective adaptation of the deployed capability.
- Disturbance / variety regulated: Changing external service context or provider capabilities.
- Decisive decision or feedback right: No future-oriented option and return-to-current-capability path identified.
- Decision owner: The operator chooses configuration and model at deployment.
- Supporting / enforcement mechanisms: Service/KB tools regulate the current request; provider settings are environment inputs.
- Closure path: Current operational findings enter the same task's answer, not a workflow adapting the harness.
- Boundary reachability: Checked the fixed registry, service wiring, limits and provider selection.
- Why this is / is not agent-owned: The tools diagnose current conditions and the configuration is upstream input. No shipped path converts external prospective evidence into deployment changes.
- Evidence: [src/worker/services.ts](https://github.com/arnozeng98/agent-harness/blob/81cf9baff3bdb17ff6af5569f3b2cf786f15b2df/src/worker/services.ts), [src/worker/tools/index.ts](https://github.com/arnozeng98/agent-harness/blob/81cf9baff3bdb17ff6af5569f3b2cf786f15b2df/src/worker/tools/index.ts), [wrangler.jsonc](https://github.com/arnozeng98/agent-harness/blob/81cf9baff3bdb17ff6af5569f3b2cf786f15b2df/wrangler.jsonc)
- Basis: structural
- Confidence: high
- Caveats: External redeployment is excluded.

### Absence scope

- Surfaces inspected: [src/worker/services.ts](https://github.com/arnozeng98/agent-harness/blob/81cf9baff3bdb17ff6af5569f3b2cf786f15b2df/src/worker/services.ts), [src/worker/tools/index.ts](https://github.com/arnozeng98/agent-harness/blob/81cf9baff3bdb17ff6af5569f3b2cf786f15b2df/src/worker/tools/index.ts), [wrangler.jsonc](https://github.com/arnozeng98/agent-harness/blob/81cf9baff3bdb17ff6af5569f3b2cf786f15b2df/wrangler.jsonc)
- Plausible first-party paths checked: Checked the fixed registry, service wiring, limits and provider selection.
- Why no material first-party path remains: The tools diagnose current conditions and the configuration is upstream input. No shipped path converts external prospective evidence into deployment changes.

## S5 — Policy and identity

- State: —
- Function: Ultimate identity and policy settlement for the operations assistant.
- Disturbance / variety regulated: Potential tension between current incident handling and a change of mandate.
- Decisive decision or feedback right: No identity/policy dispute or return channel identified.
- Decision owner: Deployment owner sets environment/configuration; an operator decides incident approval.
- Supporting / enforcement mechanisms: System prompt, capped configuration, start/cancel controls and a gated write.
- Closure path: Approval resumes the single call; no policy matter returns as a governing change to operations.
- Boundary reachability: Checked policy prompt construction, model/config injection and all approval endpoints.
- Why this is / is not agent-owned: Those surfaces apply predefined operational constraints and do not route a question of ultimate policy to a legitimate owner or back to the deployed system.
- Evidence: [src/worker/harness/prompt.ts](https://github.com/arnozeng98/agent-harness/blob/81cf9baff3bdb17ff6af5569f3b2cf786f15b2df/src/worker/harness/prompt.ts), [src/worker/app.ts](https://github.com/arnozeng98/agent-harness/blob/81cf9baff3bdb17ff6af5569f3b2cf786f15b2df/src/worker/app.ts#L157-L185), [src/worker/services.ts](https://github.com/arnozeng98/agent-harness/blob/81cf9baff3bdb17ff6af5569f3b2cf786f15b2df/src/worker/services.ts)
- Basis: structural
- Confidence: high
- Caveats: This is the shipped runtime boundary, excluding upstream maintainership.

### Absence scope

- Surfaces inspected: [src/worker/harness/prompt.ts](https://github.com/arnozeng98/agent-harness/blob/81cf9baff3bdb17ff6af5569f3b2cf786f15b2df/src/worker/harness/prompt.ts), [src/worker/app.ts](https://github.com/arnozeng98/agent-harness/blob/81cf9baff3bdb17ff6af5569f3b2cf786f15b2df/src/worker/app.ts#L157-L185), [src/worker/services.ts](https://github.com/arnozeng98/agent-harness/blob/81cf9baff3bdb17ff6af5569f3b2cf786f15b2df/src/worker/services.ts)
- Plausible first-party paths checked: Checked policy prompt construction, model/config injection and all approval endpoints.
- Why no material first-party path remains: Those surfaces apply predefined operational constraints and do not route a question of ultimate policy to a legitimate owner or back to the deployed system.

## Recursion

One deployed assistant harness. A durable run is an operational instance interacting with task-local service data; models and Cloudflare resources are infrastructure or environment at this boundary.

## Variety and escalation

Malformed responses, repeated calls, retry and time/step limits attenuate run-local variety. Approval parks a call and reschedules its original run after an operator response. This assessment gives credit only to the local D1 incident record; the registry does not implement external paging.

## Evidence gaps

Structural assessment at the source pin. No live Cloudflare deployment, API credentials, production incident write, or provider call exercised. Native Vitest execution is outside the verified evidence here. No separate independent reviewer claimed.
