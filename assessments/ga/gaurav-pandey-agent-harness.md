---
harness_id: gaurav-pandey-agent-harness
project_name: Gaurav Pandey Agent Harness
repository: https://github.com/mailpandeygaurav-arch/agent-harness
review_ref: 87fd1d8e0d1e687dbe1c82294ae09bbd8d19153b
reviewed_at: 2026-12-05
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: C
autonomy_s3: —
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---

# Gaurav Pandey Agent Harness

## Review boundary

- System in focus: One configured local sales-assistant harness service and its independently checkpointed requests.
- Purpose and identity: Answer CRM/mail questions and carry out bounded requested sales actions.
- Relevant environment: Configured model endpoint or fake local fixture, keyed users and approver, local files and bundled in-memory service stand-ins.
- Standard-distribution boundary: Python package, FastAPI service, live-provider and fake modes, bundled CRM/mail tools, and packaged calibration/observability surfaces.
- Credited operating / distribution surfaces: Model-directed request loop, shared tool registry and versioned records, approval return, and packaged evaluator output.
- Adjacent first-party surfaces excluded from ownership: The wider architecture repository, actual connected CRM, email delivery, external provider internals, and CI governance are outside runtime ownership.
- First-party operating / deployment modes considered: Fake demonstration and LiteLLM-backed service, with optional read-only MCP for external clients.
- Recursion level: One service instance. Each live-provider request is a separate operating unit.
- Reviewed revision: 87fd1d8e0d1e687dbe1c82294ae09bbd8d19153b
- Observation date: 2026-12-05
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The API submits to an authenticated gateway and a common runtime. Per-request checkpoints record selected tools, observations and outcome; a shared registry couples the requests to versioned CRM fixtures. A separate sampler is wired as a completion hook. [harness/runtime.py](https://github.com/mailpandeygaurav-arch/agent-harness/blob/87fd1d8e0d1e687dbe1c82294ae09bbd8d19153b/harness/runtime.py#L28-L58), [harness/core/__init__.py](https://github.com/mailpandeygaurav-arch/agent-harness/blob/87fd1d8e0d1e687dbe1c82294ae09bbd8d19153b/harness/core/__init__.py#L43-L80), [harness/tools/systems.py](https://github.com/mailpandeygaurav-arch/agent-harness/blob/87fd1d8e0d1e687dbe1c82294ae09bbd8d19153b/harness/tools/systems.py#L12-L49), [harness/evals/__init__.py](https://github.com/mailpandeygaurav-arch/agent-harness/blob/87fd1d8e0d1e687dbe1c82294ae09bbd8d19153b/harness/evals/__init__.py#L72-L91)

## Operational model

Real-model requests use the same validated loop as the fixture adapter. The model chooses actions, while the verifier and tool token constrain them. An authorized second person can approve or terminate an individual paused request. [README.md](https://github.com/mailpandeygaurav-arch/agent-harness/blob/87fd1d8e0d1e687dbe1c82294ae09bbd8d19153b/README.md#L26-L38), [harness/core/__init__.py](https://github.com/mailpandeygaurav-arch/agent-harness/blob/87fd1d8e0d1e687dbe1c82294ae09bbd8d19153b/harness/core/__init__.py#L82-L104), [harness/core/__init__.py](https://github.com/mailpandeygaurav-arch/agent-harness/blob/87fd1d8e0d1e687dbe1c82294ae09bbd8d19153b/harness/core/__init__.py#L146-L207), [harness/router/__init__.py](https://github.com/mailpandeygaurav-arch/agent-harness/blob/87fd1d8e0d1e687dbe1c82294ae09bbd8d19153b/harness/router/__init__.py#L132-L166)

## S1 — Operations

- State: A
- Function: Resolve a sales assistant request with selected CRM/mail observations and authorized actions.
- Disturbance / variety regulated: Different requests, record states, missing data and tool replies.
- Decisive decision or feedback right: Choose which relevant tool to invoke and what final answer to give from observations.
- Decision owner: The live request's model in the packaged LiteLLM mode.
- Supporting / enforcement mechanisms: Gateway, router, tool specifications, validator, budget, token and checkpoint infrastructure.
- Closure path: Tool results and rejected or stale actions enter the request's observations supplied at the next model step.
- Boundary reachability: Runtime construction selects LiteLLM for a configured real provider and exercises the normal request loop.
- Why this is / is not agent-owned: The deployment selects a model. The selected model makes the task-dependent choices instead of executing a scripted fixed action sequence.
- Evidence: [harness/runtime.py](https://github.com/mailpandeygaurav-arch/agent-harness/blob/87fd1d8e0d1e687dbe1c82294ae09bbd8d19153b/harness/runtime.py#L28-L58), [harness/core/__init__.py](https://github.com/mailpandeygaurav-arch/agent-harness/blob/87fd1d8e0d1e687dbe1c82294ae09bbd8d19153b/harness/core/__init__.py#L146-L207), [harness/router/__init__.py](https://github.com/mailpandeygaurav-arch/agent-harness/blob/87fd1d8e0d1e687dbe1c82294ae09bbd8d19153b/harness/router/__init__.py#L132-L166)
- Basis: structural
- Confidence: high
- Caveats: Bundled CRM and mail are fixtures. The offline fake adapter is not credited with independent model judgment.

## S2 — Coordination

- State: C
- Function: Coordinate eligible request units against stale competing writes to the same shared CRM record.
- Disturbance / variety regulated: Separate requests can read one record version, and one write can make another request's pending intent stale.
- Decisive decision or feedback right: Deploy purpose-specific expected-version feedback to make the stale requester read again before selecting its next admissible write.
- Decision owner: The constructor provisions the shared versioned record and compare-before-write path. The model owns its local response to conflict.
- Supporting / enforcement mechanisms: A shared runtime registry, read-derived expected version, commit comparison and a stale observation.
- Closure path: After a prior write changes the version, a stale attempt returns corrective guidance to the affected agent's subsequent model prompt.
- Boundary reachability: The bundled add-note tool uses versioned fixture records in the shared runtime used by independently submitted requests.
- Why this is / is not agent-owned: The fixture provides a specific interference and correction path. It leaves recovery judgment to the affected requester and supplies no independent coordinating actor.
- Evidence: [harness/runtime.py](https://github.com/mailpandeygaurav-arch/agent-harness/blob/87fd1d8e0d1e687dbe1c82294ae09bbd8d19153b/harness/runtime.py#L43-L58), [harness/tools/systems.py](https://github.com/mailpandeygaurav-arch/agent-harness/blob/87fd1d8e0d1e687dbe1c82294ae09bbd8d19153b/harness/tools/systems.py#L12-L49), [harness/core/executor.py](https://github.com/mailpandeygaurav-arch/agent-harness/blob/87fd1d8e0d1e687dbe1c82294ae09bbd8d19153b/harness/core/executor.py#L25-L50), [harness/core/__init__.py](https://github.com/mailpandeygaurav-arch/agent-harness/blob/87fd1d8e0d1e687dbe1c82294ae09bbd8d19153b/harness/core/__init__.py#L193-L207)
- Basis: structural
- Confidence: medium
- Caveats: The claim is stale-version feedback in the bundled store. The implementation is not evidence of linearizable commits under simultaneous threads or multi-process persistence.

- Distinct S1 units: Independently checkpointed requests, potentially from the same authorized writer, targeting the same tenant record.
- Inter-S1 disturbance: A successful request changes a record version that another request observed earlier.
- Attenuating coordination relation: The shared compare-before-write path rejects a stale expected version and returns a concrete corrective observation.
- Feedback into subsequent S1 behaviour: The second request sees the stale-record error in its subsequent prompt and can reread and make a new decision.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: A previous unit's write changes the explicit precondition for another unit's write; it produces a targeted refusal and correction path.

## S3 — Inside-and-now control

- State: —
- Function: No supplied whole-service discretionary current-control loop was established.
- Disturbance / variety regulated: Team budgets, active requests and paused commitments can compete for present capacity or oversight.
- Decisive decision or feedback right: No first-party owner selects changes across current commitments from a whole-service operating view.
- Decision owner: No S3 owner established at service recursion.
- Supporting / enforcement mechanisms: Team request budgets, per-run limits, individual approval, undo and cost reporting.
- Closure path: Configured limits stop or reject local work. Decisions on a paused action return to that individual run.
- Boundary reachability: The ordinary API exposes single-run get/approve/undo routes and an aggregate cost readout.
- Why this is / is not agent-owned: The approver has real discretion over one proposed action, but is not given whole-service present control from portfolio state.
- Evidence: [harness/api.py](https://github.com/mailpandeygaurav-arch/agent-harness/blob/87fd1d8e0d1e687dbe1c82294ae09bbd8d19153b/harness/api.py#L44-L87), [harness/core/__init__.py](https://github.com/mailpandeygaurav-arch/agent-harness/blob/87fd1d8e0d1e687dbe1c82294ae09bbd8d19153b/harness/core/__init__.py#L82-L120), [harness/core/__init__.py](https://github.com/mailpandeygaurav-arch/agent-harness/blob/87fd1d8e0d1e687dbe1c82294ae09bbd8d19153b/harness/core/__init__.py#L133-L165), [harness/core/__init__.py](https://github.com/mailpandeygaurav-arch/agent-harness/blob/87fd1d8e0d1e687dbe1c82294ae09bbd8d19153b/harness/core/__init__.py#L209-L221)
- Basis: structural
- Confidence: medium
- Caveats: A complete local action approval is evidenced. The service boundary contains multiple independently submitted requests.

### Absence scope

- Surfaces inspected: Gateway and model routing, run budgets and checkpoints, approval and undo, admin costs, request API.
- Plausible first-party paths checked: Whether aggregate costs drive a team-level discretionary supervisor and whether the approval route can select among live commitments.
- Why no material first-party path remains: The cost endpoint reports, budgets enforce fixed ceilings and the approval return is scoped to a single pending request action. No actor is wired to choose current service policy or portfolio intervention from those signals.

## S3* — Complementary audit

- State: —
- Function: No supplied complementary audit of the actual live work was established.
- Disturbance / variety regulated: An answer can cite an observed source while misrepresenting the underlying record or action.
- Decisive decision or feedback right: No independent judgment with direct workspace/record access and a returned corrective control path was found.
- Decision owner: No S3* decision owner established.
- Supporting / enforcement mechanisms: Routine output guard, offline fixture checks, trace records and answer-only online judge.
- Closure path: The output guard requests a citation retry. The online judge can append a flagged answer to candidates.
- Boundary reachability: The sampler is active on completed requests but receives only the ordinary request and answer.
- Why this is / is not agent-owned: A separate call can score the agent report, while the available audit evidence here is the same report rather than independent observation of the work.
- Evidence: [harness/runtime.py](https://github.com/mailpandeygaurav-arch/agent-harness/blob/87fd1d8e0d1e687dbe1c82294ae09bbd8d19153b/harness/runtime.py#L49-L58), [harness/core/__init__.py](https://github.com/mailpandeygaurav-arch/agent-harness/blob/87fd1d8e0d1e687dbe1c82294ae09bbd8d19153b/harness/core/__init__.py#L223-L250), [harness/evals/__init__.py](https://github.com/mailpandeygaurav-arch/agent-harness/blob/87fd1d8e0d1e687dbe1c82294ae09bbd8d19153b/harness/evals/__init__.py#L37-L91), [harness/router/__init__.py](https://github.com/mailpandeygaurav-arch/agent-harness/blob/87fd1d8e0d1e687dbe1c82294ae09bbd8d19153b/harness/router/__init__.py#L219-L223)
- Basis: structural
- Confidence: medium
- Caveats: A format-checking judge is real. The first-party integration does not give it direct access to the claimed source records.

### Absence scope

- Surfaces inspected: Completion hook, sampler inputs and output, pinned judge caller, ordinary final guard and offline evaluation runner.
- Plausible first-party paths checked: Separate judge, offline fixture gate, trace evidence and candidate-driven correction.
- Why no material first-party path remains: Online scoring sees only the request and its answer and appends a record. Offline scoring runs on fixture cases. Neither path combines independent access to actual live work with returned corrective control.

## S4 — Outside-and-then intelligence

- State: —
- Function: No supplied outside-and-then adoption loop established for service capability.
- Disturbance / variety regulated: Provider capabilities and failures on new request types may warrant future changes in the model repertoire.
- Decisive decision or feedback right: No runtime-bound path converts candidates or comparisons into an accepted change to subsequent capability.
- Decision owner: No S4 decision owner established.
- Supporting / enforcement mechanisms: Profile configuration, fixed fallback chain, online sample log, offline release gate and episodic memory.
- Closure path: Configured model choices are read on runtime construction; candidates are recorded for review. No supplied route applies an evaluation decision to future capability.
- Boundary reachability: Evaluation and routing ship with the service but use distinct configuration and output paths.
- Why this is / is not agent-owned: An external operator can edit the profile. The inspected package does not close an adaptation decision from observed evidence into operation.
- Evidence: [harness/evals/__init__.py](https://github.com/mailpandeygaurav-arch/agent-harness/blob/87fd1d8e0d1e687dbe1c82294ae09bbd8d19153b/harness/evals/__init__.py#L37-L91), [harness/router/__init__.py](https://github.com/mailpandeygaurav-arch/agent-harness/blob/87fd1d8e0d1e687dbe1c82294ae09bbd8d19153b/harness/router/__init__.py#L191-L223), [config/models.yaml](https://github.com/mailpandeygaurav-arch/agent-harness/blob/87fd1d8e0d1e687dbe1c82294ae09bbd8d19153b/config/models.yaml#L1-L30), [harness/core/__init__.py](https://github.com/mailpandeygaurav-arch/agent-harness/blob/87fd1d8e0d1e687dbe1c82294ae09bbd8d19153b/harness/core/__init__.py#L252-L260)
- Basis: structural
- Confidence: medium
- Caveats: The record store can inform subsequent answers. This does not by itself change the service repertoire.

### Absence scope

- Surfaces inspected: Routing allowlist and profile configuration, offline fixture evaluator, online candidate file and memory.
- Plausible first-party paths checked: Promotion of evaluated candidates, use of online failures to expand capabilities, and model fallback or recall.
- Why no material first-party path remains: The approved set is a configured list. Evaluators report results and samples; the router follows the configured set. No source path processes those findings into a selected, installed future capability.

## S5 — Policy and identity

- State: —
- Function: No supplied identity or ultimate-policy adjudication established for the running service.
- Disturbance / variety regulated: A dispute over the service's enduring purpose or policy owner may require a higher authority.
- Decisive decision or feedback right: No supported route carries such a dispute to an owner and returns a binding resolution into service operation.
- Decision owner: No S5 owner established.
- Supporting / enforcement mechanisms: Configured role scopes, policy YAML, system prompt and administrative keys.
- Closure path: Rules shape requests and approvals as configured. The approval service can accept or refuse an individual action.
- Boundary reachability: The settings and approval paths are installed, with approver and admin roles separately checked.
- Why this is / is not agent-owned: Configurable identity language and local actor permissions do not establish an ultimate-purpose deliberation and return path.
- Evidence: [harness/core/__init__.py](https://github.com/mailpandeygaurav-arch/agent-harness/blob/87fd1d8e0d1e687dbe1c82294ae09bbd8d19153b/harness/core/__init__.py#L22-L36), [harness/core/__init__.py](https://github.com/mailpandeygaurav-arch/agent-harness/blob/87fd1d8e0d1e687dbe1c82294ae09bbd8d19153b/harness/core/__init__.py#L82-L104), [harness/core/validator.py](https://github.com/mailpandeygaurav-arch/agent-harness/blob/87fd1d8e0d1e687dbe1c82294ae09bbd8d19153b/harness/core/validator.py#L19-L50), [harness/api.py](https://github.com/mailpandeygaurav-arch/agent-harness/blob/87fd1d8e0d1e687dbe1c82294ae09bbd8d19153b/harness/api.py#L55-L87), [config/policy.yaml](https://github.com/mailpandeygaurav-arch/agent-harness/blob/87fd1d8e0d1e687dbe1c82294ae09bbd8d19153b/config/policy.yaml#L1-L23)
- Basis: structural
- Confidence: medium
- Caveats: Maintainer decisions and production institutional authority lie outside this bundled service.

### Absence scope

- Surfaces inspected: Prompt and use policy, role configuration, gateway/validator and approval/admin routes.
- Plausible first-party paths checked: Approver escalation, admin function, and deployment configuration as potential identity-policy channels.
- Why no material first-party path remains: The approver decides one action, the admin reads costs, and deployment configuration is consumed as given. There is no first-party authority decision and return for an ultimate policy case.

## Recursion

The assessed service contains independent request units. The read-only external MCP interface and real downstream systems do not add owned higher-recursion functions.

## Variety and escalation

Record conflicts, invalid proposals and untrusted evidence become runtime constraints and tool observations. Configured budgets can hand an individual request off, and a distinct approver can resume or stop it.

## Evidence gaps

Pinned source inspection only. The repository's reported live smoke checks were not independently replayed. Fixture effects and one-process evidence bound the operational claims.
