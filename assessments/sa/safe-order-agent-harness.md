---
harness_id: safe-order-agent-harness
project_name: Safe Order Agent Harness
repository: https://github.com/Sohil8639/safe-order-agent-harness
review_ref: 68720691b5babe7e6f19abc38382fc8b16716e1c
reviewed_at: 2027-01-01
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.10
profile_version: 0.2.4
assessment_procedure_version: 0.3.10
status: proposed
autonomy_s1: A
autonomy_s2: C
autonomy_s3: —
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---

# Safe Order Agent Harness

## Review boundary

- System in focus: Safe Order's local operations harness, including the streaming order agent and the distinct read-only browser/catalog workflow.
- Purpose and identity: Answer order and policy questions, maintain read-only catalog snapshots and exercise simulated refund controls.
- Relevant environment: Local Ollama, FastAPI/SSE, SQLite catalog, browser chosen by operator and fixture refund ledger.
- Standard-distribution boundary: First-party API, streaming and simulated paths, model and browser loops, local stores and Next.js controls.
- Credited operating / distribution surfaces: Live-model streaming, deterministic demonstration, browser catalog refresh and operator-mediated confirm/resume.
- Adjacent first-party surfaces excluded from ownership: Real storefront payment processing, hosted provider internals, and imported personal records. Tests used invented inputs.
- First-party operating / deployment modes considered: Streaming support and browse/catalog refresh under the supplied operator UI, plus the non-model demo endpoint.
- Recursion level: One support deployment containing triage and separate catalog acquisition operations.
- Reviewed revision: 68720691b5babe7e6f19abc38382fc8b16716e1c
- Observation date: 2027-01-01
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.10
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.10

## Repository architecture

FastAPI binds one support loop, one browser workflow and durable run and catalog interfaces. The streaming route can use a fast deterministic lookup route or Ollama tool calling. The browser agent commits snapshots into the same local catalog. Confirmation and resumption are explicit endpoints. [api.py](https://github.com/Sohil8639/safe-order-agent-harness/blob/68720691b5babe7e6f19abc38382fc8b16716e1c/api.py#L79-L201), [llm_agent.py](https://github.com/Sohil8639/safe-order-agent-harness/blob/68720691b5babe7e6f19abc38382fc8b16716e1c/llm_agent.py#L79-L181), [llm_agent.py](https://github.com/Sohil8639/safe-order-agent-harness/blob/68720691b5babe7e6f19abc38382fc8b16716e1c/llm_agent.py#L184-L433), [browser_agent.py](https://github.com/Sohil8639/safe-order-agent-harness/blob/68720691b5babe7e6f19abc38382fc8b16716e1c/browser_agent.py#L149-L284), [job_store.py](https://github.com/Sohil8639/safe-order-agent-harness/blob/68720691b5babe7e6f19abc38382fc8b16716e1c/job_store.py).

## Operational model

A model chooses reads and other registered operations and receives results as tool messages. Some intake paths use fixed routing. A second model-driven browser session collects catalog data; when triage lacks a fresh snapshot it pauses, allowing the operator to arrange refresh and resume the original goal.

## S1 — Operations

- State: A
- Function: Investigate orders and maintain catalog snapshots via model-selected operations.
- Disturbance / variety regulated: Evolving order requests, tool results and browser observations.
- Decisive decision or feedback right: Choose what to look up, how to use returned evidence, and which read-only browser actions to perform.
- Decision owner: Configured model within each of the streaming triage and browse loops.
- Supporting / enforcement mechanisms: Routing, typed tools, catalog lookup, turn budgets, rendered page observations and local effects.
- Closure path: Triage question → model-selected tool → result message → next inference or answer. Browser state → model action → new observation → snapshot save.
- Boundary reachability: The FastAPI endpoints dispatch the shipped streaming and browser implementations. The fixed mock path is distinct.
- Why this is / is not agent-owned: The real model path selects and adjusts meaningful operations from observations. Fulfillment of operator-gated effects is separate.
- Evidence: [api.py](https://github.com/Sohil8639/safe-order-agent-harness/blob/68720691b5babe7e6f19abc38382fc8b16716e1c/api.py#L101-L144), [llm_agent.py](https://github.com/Sohil8639/safe-order-agent-harness/blob/68720691b5babe7e6f19abc38382fc8b16716e1c/llm_agent.py#L274-L433), [browser_agent.py](https://github.com/Sohil8639/safe-order-agent-harness/blob/68720691b5babe7e6f19abc38382fc8b16716e1c/browser_agent.py#L149-L284), [tools.py](https://github.com/Sohil8639/safe-order-agent-harness/blob/68720691b5babe7e6f19abc38382fc8b16716e1c/tools.py#L27-L74)
- Basis: structural
- Confidence: high
- Caveats: Fast lookups and simulated endpoints do not themselves establish agent autonomy.

## S2 — Coordination

- State: C
- Function: Stabilize the data handoff between catalog acquisition and order triage.
- Disturbance / variety regulated: A triage task may rely on a missing or outdated snapshot produced by a separate acquisition workflow.
- Decisive decision or feedback right: Choose and trigger the appropriate refresh, then decide when the paused operation can continue under refreshed evidence.
- Decision owner: The operator arranges browser/import refresh and initiates confirmation in the UI. The runtime validates freshness and gates resumption.
- Supporting / enforcement mechanisms: Catalog kind and timestamp checks, pause receipt with required kinds, browser snapshot writes and explicit confirm/resume.
- Closure path: Triage pauses on required missing/stale kinds → operator refreshes → reconfirm reads the same store → original run is eligible to restart with fresh observations.
- Boundary reachability: The same app presents distinct browse and order surfaces. Browser persistence and the approvalless sync endpoints are wired to the same catalog interface.
- Why this is / is not agent-owned: The disturbance-specific feedback route is shipped. Constructing agent-owned refresh coordination requires an actor to consume the pause, select and authorize refresh and resume.
- Evidence: [api.py](https://github.com/Sohil8639/safe-order-agent-harness/blob/68720691b5babe7e6f19abc38382fc8b16716e1c/api.py#L118-L201), [llm_agent.py](https://github.com/Sohil8639/safe-order-agent-harness/blob/68720691b5babe7e6f19abc38382fc8b16716e1c/llm_agent.py#L79-L147), [llm_agent.py](https://github.com/Sohil8639/safe-order-agent-harness/blob/68720691b5babe7e6f19abc38382fc8b16716e1c/llm_agent.py#L358-L381), [browser_agent.py](https://github.com/Sohil8639/safe-order-agent-harness/blob/68720691b5babe7e6f19abc38382fc8b16716e1c/browser_agent.py#L272-L284), [ui/components/agent/AgentWorkspace.tsx](https://github.com/Sohil8639/safe-order-agent-harness/blob/68720691b5babe7e6f19abc38382fc8b16716e1c/ui/components/agent/AgentWorkspace.tsx), [ui/components/agent/OrderAgentChat.tsx](https://github.com/Sohil8639/safe-order-agent-harness/blob/68720691b5babe7e6f19abc38382fc8b16716e1c/ui/components/agent/OrderAgentChat.tsx#L467-L496)
- Basis: structural
- Confidence: high
- Caveats: Browser invocation or export import remains operator-mediated. The resumed streaming goal is rerun under the same run ID.

- Distinct S1 units: The browser acquisition operation chooses browsing actions and writes snapshots. The order triage operation selects order/policy tools against the resulting catalog.
- Inter-S1 disturbance: Readers may consume missing or stale rows when snapshot collection has not refreshed the required kind.
- Attenuating coordination relation: An explicit stale/missing-kind pause, catalog refresh path, freshness confirmation and guarded resumption.
- Feedback into subsequent S1 behaviour: Refreshed catalog status can remove the pause and allow the same run's next eligible execution to read the new snapshot.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The handoff reacts to a concrete producer/consumer freshness conflict and qualifies re-entry only when the changed catalog meets the requested kinds' freshness criteria.

## S3 — Inside-and-now control

- State: —
- Function: Discretionary current control of the operational whole.
- Disturbance / variety regulated: Triage and browser workloads, costs, and current commitments.
- Decisive decision or feedback right: No whole-system current resource or accountability decision route is supplied.
- Decision owner: Operator controls individual approvals or resumption; runtime applies fixed limits.
- Supporting / enforcement mechanisms: Run-state, cost/step caps, browser lock and dashboard state.
- Closure path: A decision resumes an affected run or controls an individual simulated refund.
- Boundary reachability: Checked approval, browse admission, stored task status and the catalog sync route.
- Why this is / is not agent-owned: The observed controls address a single request or concrete coordination problem. They do not adjudicate overall resources or commitments.
- Evidence: [api.py](https://github.com/Sohil8639/safe-order-agent-harness/blob/68720691b5babe7e6f19abc38382fc8b16716e1c/api.py#L39-L113), [api.py](https://github.com/Sohil8639/safe-order-agent-harness/blob/68720691b5babe7e6f19abc38382fc8b16716e1c/api.py#L118-L201), [llm_agent.py](https://github.com/Sohil8639/safe-order-agent-harness/blob/68720691b5babe7e6f19abc38382fc8b16716e1c/llm_agent.py#L274-L294), [browser_agent.py](https://github.com/Sohil8639/safe-order-agent-harness/blob/68720691b5babe7e6f19abc38382fc8b16716e1c/browser_agent.py#L385-L444), [job_store.py](https://github.com/Sohil8639/safe-order-agent-harness/blob/68720691b5babe7e6f19abc38382fc8b16716e1c/job_store.py)
- Basis: structural
- Confidence: high
- Caveats: A richer operations service could supervise these units externally.

### Absence scope

- Surfaces inspected: [api.py](https://github.com/Sohil8639/safe-order-agent-harness/blob/68720691b5babe7e6f19abc38382fc8b16716e1c/api.py#L39-L113), [api.py](https://github.com/Sohil8639/safe-order-agent-harness/blob/68720691b5babe7e6f19abc38382fc8b16716e1c/api.py#L118-L201), [llm_agent.py](https://github.com/Sohil8639/safe-order-agent-harness/blob/68720691b5babe7e6f19abc38382fc8b16716e1c/llm_agent.py#L274-L294), [browser_agent.py](https://github.com/Sohil8639/safe-order-agent-harness/blob/68720691b5babe7e6f19abc38382fc8b16716e1c/browser_agent.py#L385-L444), [job_store.py](https://github.com/Sohil8639/safe-order-agent-harness/blob/68720691b5babe7e6f19abc38382fc8b16716e1c/job_store.py)
- Plausible first-party paths checked: Checked approval, browse admission, stored task status and the catalog sync route.
- Why no material first-party path remains: The observed controls address a single request or concrete coordination problem. They do not adjudicate overall resources or commitments.

## S3* — Complementary audit

- State: —
- Function: Complementary audit of an operational claim.
- Disturbance / variety regulated: A refund or eligibility statement could be unsupported by its stated trajectory.
- Decisive decision or feedback right: No alternate audit actor with independent access and closed enforcement is wired.
- Decision owner: The verifier evaluates answer text and the same trajectory, and reports a proposed handoff.
- Supporting / enforcement mechanisms: Pattern checks, citation and approval flags, and structured handoff.
- Closure path: Final text flags a problem and sends notice; the cited specialist label has no separate invoked reviewer loop.
- Boundary reachability: Checked the verifier, SSE handoff and simulated ledger/approval routes.
- Why this is / is not agent-owned: The checker uses ordinary run evidence and has no independent evidence examination and decisive return into a control actor.
- Evidence: [verifier.py](https://github.com/Sohil8639/safe-order-agent-harness/blob/68720691b5babe7e6f19abc38382fc8b16716e1c/verifier.py), [llm_agent.py](https://github.com/Sohil8639/safe-order-agent-harness/blob/68720691b5babe7e6f19abc38382fc8b16716e1c/llm_agent.py#L255-L272), [llm_agent.py](https://github.com/Sohil8639/safe-order-agent-harness/blob/68720691b5babe7e6f19abc38382fc8b16716e1c/llm_agent.py#L300-L325), [api.py](https://github.com/Sohil8639/safe-order-agent-harness/blob/68720691b5babe7e6f19abc38382fc8b16716e1c/api.py#L43-L95)
- Basis: structural
- Confidence: high
- Caveats: The emitted handoff is a useful unresolved-state signal.

### Absence scope

- Surfaces inspected: [verifier.py](https://github.com/Sohil8639/safe-order-agent-harness/blob/68720691b5babe7e6f19abc38382fc8b16716e1c/verifier.py), [llm_agent.py](https://github.com/Sohil8639/safe-order-agent-harness/blob/68720691b5babe7e6f19abc38382fc8b16716e1c/llm_agent.py#L255-L272), [llm_agent.py](https://github.com/Sohil8639/safe-order-agent-harness/blob/68720691b5babe7e6f19abc38382fc8b16716e1c/llm_agent.py#L300-L325), [api.py](https://github.com/Sohil8639/safe-order-agent-harness/blob/68720691b5babe7e6f19abc38382fc8b16716e1c/api.py#L43-L95)
- Plausible first-party paths checked: Checked the verifier, SSE handoff and simulated ledger/approval routes.
- Why no material first-party path remains: The checker uses ordinary run evidence and has no independent evidence examination and decisive return into a control actor.

## S4 — Outside-and-then intelligence

- State: —
- Function: Prospective outside-and-then intelligence.
- Disturbance / variety regulated: External storefront or order policy facts can change.
- Decisive decision or feedback right: No supported future capability option decision and adoption path.
- Decision owner: User decides a refresh; the agents handle tasks under current settings.
- Supporting / enforcement mechanisms: Catalog freshness, policy retrieval and local browser snapshots.
- Closure path: Updated data changes the current request's factual basis.
- Boundary reachability: Checked catalog refresh, RAG and model configuration.
- Why this is / is not agent-owned: The shipped paths refresh current inputs. They do not choose a prospective organizational or capability adaptation.
- Evidence: [api.py](https://github.com/Sohil8639/safe-order-agent-harness/blob/68720691b5babe7e6f19abc38382fc8b16716e1c/api.py#L146-L201), [llm_agent.py](https://github.com/Sohil8639/safe-order-agent-harness/blob/68720691b5babe7e6f19abc38382fc8b16716e1c/llm_agent.py#L79-L147), [browser_agent.py](https://github.com/Sohil8639/safe-order-agent-harness/blob/68720691b5babe7e6f19abc38382fc8b16716e1c/browser_agent.py#L272-L284), [tools.py](https://github.com/Sohil8639/safe-order-agent-harness/blob/68720691b5babe7e6f19abc38382fc8b16716e1c/tools.py#L35-L51)
- Basis: structural
- Confidence: high
- Caveats: A maintainer can improve the system separately.

### Absence scope

- Surfaces inspected: [api.py](https://github.com/Sohil8639/safe-order-agent-harness/blob/68720691b5babe7e6f19abc38382fc8b16716e1c/api.py#L146-L201), [llm_agent.py](https://github.com/Sohil8639/safe-order-agent-harness/blob/68720691b5babe7e6f19abc38382fc8b16716e1c/llm_agent.py#L79-L147), [browser_agent.py](https://github.com/Sohil8639/safe-order-agent-harness/blob/68720691b5babe7e6f19abc38382fc8b16716e1c/browser_agent.py#L272-L284), [tools.py](https://github.com/Sohil8639/safe-order-agent-harness/blob/68720691b5babe7e6f19abc38382fc8b16716e1c/tools.py#L35-L51)
- Plausible first-party paths checked: Checked catalog refresh, RAG and model configuration.
- Why no material first-party path remains: The shipped paths refresh current inputs. They do not choose a prospective organizational or capability adaptation.

## S5 — Policy and identity

- State: —
- Function: Ultimate identity and policy decision of the support deployment.
- Disturbance / variety regulated: Requests may conflict with support roles or approval constraints.
- Decisive decision or feedback right: No structured policy referral and return-to-operation path.
- Decision owner: The developer defines fixed permissions; the operator makes particular transaction decisions.
- Supporting / enforcement mechanisms: Role checks, pending approvals and system prompts.
- Closure path: An approval or rejection resolves one pending simulated effect.
- Boundary reachability: Checked role wiring, live guards and approve routes.
- Why this is / is not agent-owned: The role and approval controls enforce existing policy, without a legitimate actor deciding an ultimate-policy change and returning it to the service.
- Evidence: [api.py](https://github.com/Sohil8639/safe-order-agent-harness/blob/68720691b5babe7e6f19abc38382fc8b16716e1c/api.py#L25-L95), [llm_agent.py](https://github.com/Sohil8639/safe-order-agent-harness/blob/68720691b5babe7e6f19abc38382fc8b16716e1c/llm_agent.py#L167-L181), [llm_agent.py](https://github.com/Sohil8639/safe-order-agent-harness/blob/68720691b5babe7e6f19abc38382fc8b16716e1c/llm_agent.py#L326-L357), [security.py](https://github.com/Sohil8639/safe-order-agent-harness/blob/68720691b5babe7e6f19abc38382fc8b16716e1c/security.py)
- Basis: structural
- Confidence: high
- Caveats: Client-supplied role is part of the reviewed demo boundary, not a production authentication claim.

### Absence scope

- Surfaces inspected: [api.py](https://github.com/Sohil8639/safe-order-agent-harness/blob/68720691b5babe7e6f19abc38382fc8b16716e1c/api.py#L25-L95), [llm_agent.py](https://github.com/Sohil8639/safe-order-agent-harness/blob/68720691b5babe7e6f19abc38382fc8b16716e1c/llm_agent.py#L167-L181), [llm_agent.py](https://github.com/Sohil8639/safe-order-agent-harness/blob/68720691b5babe7e6f19abc38382fc8b16716e1c/llm_agent.py#L326-L357), [security.py](https://github.com/Sohil8639/safe-order-agent-harness/blob/68720691b5babe7e6f19abc38382fc8b16716e1c/security.py)
- Plausible first-party paths checked: Checked role wiring, live guards and approve routes.
- Why no material first-party path remains: The role and approval controls enforce existing policy, without a legitimate actor deciding an ultimate-policy change and returning it to the service.

## Recursion

One support deployment containing triage and separate catalog acquisition operations.

## Variety and escalation

Step/context/cost caps limit local activity. Typed arguments, roles, simulated idempotency and approval shape tool permission. Stale data parks the current request. The verifier flags unsupported final-response claims and exposes a handoff receipt.

## Evidence gaps

Six offline assertions on invented data covered freshness states, the missing-data pause, snapshot-to-readable transition and the verifier's prerequisite flag. OpenAI import was stubbed and live provider/browser, external effects and the full integration suite were outside execution. The refund ledger is simulated. GitHub SPDX metadata is NOASSERTION.
