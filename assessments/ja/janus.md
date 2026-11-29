---
harness_id: janus
project_name: Janus
repository: https://github.com/janus-sh/Janus
review_ref: d986b349ea73e48a93cf7b905e48a678e2dc674e
reviewed_at: 2026-11-29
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

# Janus

## Review boundary

- System in focus: One Janus terminal coding session launched from the standard npm package.
- Purpose and identity: Resolve a user’s coding task using a local agent and eligible inference providers with a default free-model route.
- Relevant environment: Node.js terminal on a local workspace, user-configured provider credentials and remote inference endpoints.
- Standard-distribution boundary: Janus CLI, bundled provider extension and the pinned Pi coding engine installed as a mandatory dependency.
- Credited operating / distribution surfaces: Launch and settings code, the Pi session and tools supplied by the mandatory package, and Janus provider selection and feedback.
- Adjacent first-party surfaces excluded from ownership: Repository CI, development tests and contributor governance, and separately installed Pi extensions.
- First-party operating / deployment modes considered: Default janus/free route, operator-selected model within the shipped session and noninteractive requests.
- Recursion level: One coding agent session. Upstream inference models are alternate providers for the same acting session.
- Reviewed revision: d986b349ea73e48a93cf7b905e48a678e2dc674e
- Observation date: 2026-11-29
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The npm manifest pins the Pi coding engine to 1.6.1. Janus prepares its own agent directory and settings and imports the engine CLI with its provider extension. The engine handles the turn, tool execution and session state. The extension presents a synthetic model that selects an available inference provider per request using the shipped list, provider catalog, credential availability and refusal feedback.

## Operational model

The coding session owns local task actions and consumes their results. The operator owns the task and credentials. Janus routing and the supplied engine mediate model requests, tool effects and continuation.

## S1 — Operations

- State: A
- Function: Perform user-directed coding work in the workspace.
- Disturbance / variety regulated: Repository state, task ambiguity, tool results and local command failures.
- Decisive decision or feedback right: Choose calls through the coding tool interface and decide how to act on each result.
- Decision owner: The model operating the bundled Pi session.
- Supporting / enforcement mechanisms: Node CLI, Janus model provider, Pi tools and persisted session history.
- Closure path: The imported engine executes the tool actions, adds the results to the active agent context and continues the turn.
- Boundary reachability: Normal CLI launch automatically installs the Janus extension into the mandatory Pi engine session.
- Why this is / is not agent-owned: The coding actor holds successive task choices within a supplied decision–action–observation loop.
- Evidence: [package.json](https://github.com/janus-sh/Janus/blob/d986b349ea73e48a93cf7b905e48a678e2dc674e/package.json#L6-L26), [lib/main.mjs](https://github.com/janus-sh/Janus/blob/d986b349ea73e48a93cf7b905e48a678e2dc674e/lib/main.mjs#L76-L113), [extension/janus.mjs](https://github.com/janus-sh/Janus/blob/d986b349ea73e48a93cf7b905e48a678e2dc674e/extension/janus.mjs#L302-L348), [Pi AgentSession at bundled v1.6.1](https://github.com/earendil-works/pi/blob/v1.6.1/packages/coding-agent/src/core/agent-session.ts#L1969-L1994), [Pi persistence](https://github.com/earendil-works/pi/blob/v1.6.1/packages/coding-agent/src/core/agent-session.ts#L1221-L1243)
- Basis: structural
- Confidence: medium
- Caveats: The supplied engine implements session closure. A usable inference configuration is required.

## S2 — Coordination

- State: —
- Function: Dampen interference between independently operating S1 units.
- Disturbance / variety regulated: Several providers can accept the same session request.
- Decisive decision or feedback right: The route selects one eligible response for the request.
- Decision owner: The shipped extension executes the ordering and retry rules.
- Supporting / enforcement mechanisms: Model registry, provider rests and stream forwarding.
- Closure path: The selected stream feeds the same coding session.
- Boundary reachability: The default extension registers one synthetic provider route.
- Why this is / is not agent-owned: The route absorbs endpoint availability disturbances within the one active operation.
- Evidence: [lib/main.mjs](https://github.com/janus-sh/Janus/blob/d986b349ea73e48a93cf7b905e48a678e2dc674e/lib/main.mjs#L96-L113), [extension/janus.mjs](https://github.com/janus-sh/Janus/blob/d986b349ea73e48a93cf7b905e48a678e2dc674e/extension/janus.mjs#L302-L412), [lib/route.mjs](https://github.com/janus-sh/Janus/blob/d986b349ea73e48a93cf7b905e48a678e2dc674e/lib/route.mjs#L77-L103)
- Basis: structural
- Confidence: medium
- Caveats: Scope is one supplied session.

### Absence scope

- Surfaces inspected: CLI launch, extension provider registration, stream fallback and routing tests.
- Plausible first-party paths checked: Independent agent operations with overlapping commitments and a mechanism that returns their mutual adjustment to both.
- Why no material first-party path remains: The provider candidates supply alternative streams for the same session. Optional external extensions fall outside the package path.

## S3 — Inside-and-now control

- State: —
- Function: Own current commitments and resources at the declared session boundary.
- Disturbance / variety regulated: Inference refusal and context-window pressure affect continuation.
- Decisive decision or feedback right: Selection and retry rules choose an inference endpoint. The operator may select a session model.
- Decision owner: Routing rules are executed by the extension. The user owns the direct session settings.
- Supporting / enforcement mechanisms: Rest cache, context eligibility checks, CLI setup and model menu.
- Closure path: A request tries the computed candidates or yields a failure to the user.
- Boundary reachability: The provider route and command surfaces ship in npm.
- Why this is / is not agent-owned: The source establishes request support and individual session choices.
- Evidence: [lib/route.mjs](https://github.com/janus-sh/Janus/blob/d986b349ea73e48a93cf7b905e48a678e2dc674e/lib/route.mjs#L29-L46), [lib/route.mjs](https://github.com/janus-sh/Janus/blob/d986b349ea73e48a93cf7b905e48a678e2dc674e/lib/route.mjs#L70-L103), [extension/janus.mjs](https://github.com/janus-sh/Janus/blob/d986b349ea73e48a93cf7b905e48a678e2dc674e/extension/janus.mjs#L239-L255), [extension/janus.mjs](https://github.com/janus-sh/Janus/blob/d986b349ea73e48a93cf7b905e48a678e2dc674e/extension/janus.mjs#L330-L412)
- Basis: structural
- Confidence: medium
- Caveats: The reviewed boundary is the packaged session.

### Absence scope

- Surfaces inspected: Provider plan, context estimates, setup, model selection and refusal feedback.
- Plausible first-party paths checked: A whole-system view producing a discretionary change to current obligations or resource commitments.
- Why no material first-party path remains: The reviewed decisions address a single request or model setting through fixed policy and direct user control.

## S3* — Complementary audit

- State: —
- Function: Independently verify task or operational claims.
- Disturbance / variety regulated: The operator can inspect diagnostics and model availability.
- Decisive decision or feedback right: The shipped doctor and free-model commands report local configuration and availability.
- Decision owner: The diagnostic implementation applies its programmed checks.
- Supporting / enforcement mechanisms: Runtime status, debug output, doctor command and repository tests.
- Closure path: The outputs inform configuration troubleshooting.
- Boundary reachability: Diagnostics are exposed through the standard CLI.
- Why this is / is not agent-owned: The source establishes inspection of the configured service path and development tests.
- Evidence: [lib/main.mjs](https://github.com/janus-sh/Janus/blob/d986b349ea73e48a93cf7b905e48a678e2dc674e/lib/main.mjs#L50-L61), [extension/janus.mjs](https://github.com/janus-sh/Janus/blob/d986b349ea73e48a93cf7b905e48a678e2dc674e/extension/janus.mjs#L44-L50), [extension/janus.mjs](https://github.com/janus-sh/Janus/blob/d986b349ea73e48a93cf7b905e48a678e2dc674e/extension/janus.mjs#L261-L285), [.github/workflows/ci.yml](https://github.com/janus-sh/Janus/blob/d986b349ea73e48a93cf7b905e48a678e2dc674e/.github/workflows/ci.yml#L21-L23)
- Basis: structural
- Confidence: medium
- Caveats: User-selected verification inside S1 remains part of the task loop.

### Absence scope

- Surfaces inspected: Doctor dispatch, debug log, free-model inspection, and package CI.
- Plausible first-party paths checked: A verification route to independent operational outcomes with distinct access and a finding returned into corrective action.
- Why no material first-party path remains: The inspected diagnostics describe configuration and model status. Repository CI tests implementation behavior.

## S4 — Outside-and-then intelligence

- State: —
- Function: Develop future capability options from external conditions.
- Disturbance / variety regulated: The provider catalog and eligible free inventory change externally.
- Decisive decision or feedback right: The catalogue code adds or removes route entries under fixed constraints.
- Decision owner: Janus code applies fixed catalog eligibility and the remote list supplies ranked inputs.
- Supporting / enforcement mechanisms: Catalog cache, list freshness, model/context filtering and request fallback.
- Closure path: The updated list is consumed by later requests.
- Boundary reachability: The extension loads catalog inputs and updates future request candidates.
- Why this is / is not agent-owned: The reachable loop maintains the supplied model routing policy and reacts to current eligibility.
- Evidence: [lib/list.mjs](https://github.com/janus-sh/Janus/blob/d986b349ea73e48a93cf7b905e48a678e2dc674e/lib/list.mjs#L15-L21), [lib/list.mjs](https://github.com/janus-sh/Janus/blob/d986b349ea73e48a93cf7b905e48a678e2dc674e/lib/list.mjs#L44-L72), [lib/catalogue.mjs](https://github.com/janus-sh/Janus/blob/d986b349ea73e48a93cf7b905e48a678e2dc674e/lib/catalogue.mjs#L39-L72), [extension/janus.mjs](https://github.com/janus-sh/Janus/blob/d986b349ea73e48a93cf7b905e48a678e2dc674e/extension/janus.mjs#L107-L147), [extension/janus.mjs](https://github.com/janus-sh/Janus/blob/d986b349ea73e48a93cf7b905e48a678e2dc674e/extension/janus.mjs#L330-L338)
- Basis: structural
- Confidence: medium
- Caveats: Automatic capability-list maintenance was assessed as a plausible S4 path.

### Absence scope

- Surfaces inspected: Runtime catalog healing, list download, route plan and repository CI.
- Plausible first-party paths checked: An external-and-prospective evaluation that develops an adaptation option and returns it into present capability under a defined owner.
- Why no material first-party path remains: The native path applies a fixed compatibility and pricing policy to current inputs. Source-level maintainer changes enter as dependencies and list data.

## S5 — Policy and identity

- State: —
- Function: Adjudicate ultimate identity and policy for the session organization.
- Disturbance / variety regulated: The default free-model identity must coexist with configured provider choices.
- Decisive decision or feedback right: The package fixes defaults and the user can configure keys and select an inference model.
- Decision owner: Package code owns enforcement and users own direct settings.
- Supporting / enforcement mechanisms: Settings, model selection, provider filter and extension registration.
- Closure path: The selected mode governs the subsequent inference request.
- Boundary reachability: Defaults and selection are part of normal startup.
- Why this is / is not agent-owned: Configuration and fixed distribution constraints supply the observed authority paths.
- Evidence: [package.json](https://github.com/janus-sh/Janus/blob/d986b349ea73e48a93cf7b905e48a678e2dc674e/package.json#L2-L17), [lib/main.mjs](https://github.com/janus-sh/Janus/blob/d986b349ea73e48a93cf7b905e48a678e2dc674e/lib/main.mjs#L43-L95), [extension/janus.mjs](https://github.com/janus-sh/Janus/blob/d986b349ea73e48a93cf7b905e48a678e2dc674e/extension/janus.mjs#L239-L255), [extension/janus.mjs](https://github.com/janus-sh/Janus/blob/d986b349ea73e48a93cf7b905e48a678e2dc674e/extension/janus.mjs#L302-L318)
- Basis: structural
- Confidence: medium
- Caveats: The OSS maintainers own external project governance.

### Absence scope

- Surfaces inspected: Package purpose, startup settings, model selection and OSS governance surfaces.
- Plausible first-party paths checked: A returned identity-level decision mediating operational demands against alternative future policies.
- Why no material first-party path remains: The observed controls apply distribution defaults or individual settings in the installed session.

## Recursion

A session can issue multiple inference requests and make multiple tool calls. The reviewed runtime treats them as stages of the one coding operation. Provider fallback preserves the same request and session.

## Variety and escalation

Quota and provider errors change eligibility and retry order. If the provider set is exhausted the extension returns the failure to the user. A midstream failure yields engine-level retry feedback.

## Evidence gaps

Static evidence at the frozen Janus revision and the declared Pi package version. No live provider calls or tool executions. The mutable remote model list and provider inventory are runtime inputs whose contents can change.
