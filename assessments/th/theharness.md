---
harness_id: theharness
project_name: TheHarness
repository: https://github.com/codesbysaravana/theharness
review_ref: e3236f22cc08d7c5ef1249281ffed7dcfb5c6d07
reviewed_at: 2026-12-20
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: C
autonomy_s3: P
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---

# TheHarness

## Review boundary

- System in focus: Deployed TheHarness coding-run service, its active run cells and operator-owned run portfolio in local/self-hosted mode.
- Purpose and identity: Transform requests into model-directed repository work in sandboxed durable runs.
- Relevant environment: Clients/operators, model services, workspaces, compute/sandbox capacity, shared conversation store and remote replicas.
- Standard-distribution boundary: Shipped Java service, React console, Docker/Kubernetes sandbox modes and distributed stores/lease/admission backends.
- Credited operating / distribution surfaces: LLMService, provider and tool registry, RunAdmission, lease and conversation stores, console/API list and cancellation, documented deployment modes.
- Adjacent first-party surfaces excluded from ownership: Load benches, CI, development, deployment experiments and their maintainers (used as corroboration, not runtime agents).
- First-party operating / deployment modes considered: Single-box actual model mode, optional distributed multi-replica Redis/Postgres and Kubernetes mode, local self-hosted console. Stub backend is deterministic test mode.
- Recursion level: Service and its operator-owned run portfolio, each autonomous run a local cell.
- Reviewed revision: e3236f22cc08d7c5ef1249281ffed7dcfb5c6d07
- Observation date: 2026-12-20
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

LLMService accepts a request after admission, allocates a run ID and workspace, sends a model request with tools and loops over function-call outputs with durable checkpoints. Leases fence competing replica executions; conversation locks serialize shared updates. Global and per-user capacity gates queue or reject excess demand; sandbox acquisition and event bus support distributed runtime. API and console expose runs, telemetry, cancellation and explicit interrupted-run resume. [README.md](https://github.com/codesbysaravana/theharness/blob/e3236f22cc08d7c5ef1249281ffed7dcfb5c6d07/README.md); [src/main/java/com/agent/app/services/LLMService.java](https://github.com/codesbysaravana/theharness/blob/e3236f22cc08d7c5ef1249281ffed7dcfb5c6d07/src/main/java/com/agent/app/services/LLMService.java); [src/main/java/com/agent/app/services/RunAdmission.java](https://github.com/codesbysaravana/theharness/blob/e3236f22cc08d7c5ef1249281ffed7dcfb5c6d07/src/main/java/com/agent/app/services/RunAdmission.java); [src/main/java/com/agent/app/services/RedisAdmissionBackend.java](https://github.com/codesbysaravana/theharness/blob/e3236f22cc08d7c5ef1249281ffed7dcfb5c6d07/src/main/java/com/agent/app/services/RedisAdmissionBackend.java); [src/main/java/com/agent/app/conversations/ConversationService.java](https://github.com/codesbysaravana/theharness/blob/e3236f22cc08d7c5ef1249281ffed7dcfb5c6d07/src/main/java/com/agent/app/conversations/ConversationService.java); [src/main/java/com/agent/app/handlers/OpenaiHandler.java](https://github.com/codesbysaravana/theharness/blob/e3236f22cc08d7c5ef1249281ffed7dcfb5c6d07/src/main/java/com/agent/app/handlers/OpenaiHandler.java); [docs/api.md](https://github.com/codesbysaravana/theharness/blob/e3236f22cc08d7c5ef1249281ffed7dcfb5c6d07/docs/api.md)

## Operational model

The real model backend chooses tool actions for each admitted run, each with task, private workspace and feedback. Multiple runs share service resources and sometimes conversation state. Deterministic admission/locking regulates interference. The local operator can see their current run portfolio and select interventions; no agent managerial actor is wired beyond the operational loops.

## S1 — Operations

- State: A
- Function: Model-directed sandboxed coding and tool observations.
- Disturbance / variety regulated: Variable user requests, files, shell outcomes and failed tools.
- Decisive decision or feedback right: Choose tool call, revise action or return text.
- Decision owner: Model via shipped OpenAiModelProvider in LLMService.
- Supporting / enforcement mechanisms: Tool registry, sandbox executors, checkpoint store, lease and event streams, max steps.
- Closure path: LLMService invokes tool arguments and sends function_call_output with previous_response_id; failed output is marked and returned for later model judgment; completion or limit terminates.
- Boundary reachability: Native POST /chat instantiates configured actual provider and registered tools; stub mode excluded from A witness.
- Why this is / is not agent-owned: Removing model leaves execution and persistence but not task-conditioned decisions.
- Evidence: [src/main/java/com/agent/app/services/LLMService.java](https://github.com/codesbysaravana/theharness/blob/e3236f22cc08d7c5ef1249281ffed7dcfb5c6d07/src/main/java/com/agent/app/services/LLMService.java); [src/main/java/com/agent/app/services/OpenAiModelProvider.java](https://github.com/codesbysaravana/theharness/blob/e3236f22cc08d7c5ef1249281ffed7dcfb5c6d07/src/main/java/com/agent/app/services/OpenAiModelProvider.java); [src/main/java/com/agent/app/services/ModelProviders.java](https://github.com/codesbysaravana/theharness/blob/e3236f22cc08d7c5ef1249281ffed7dcfb5c6d07/src/main/java/com/agent/app/services/ModelProviders.java); [src/main/java/com/agent/app/tools/ToolRegistry.java](https://github.com/codesbysaravana/theharness/blob/e3236f22cc08d7c5ef1249281ffed7dcfb5c6d07/src/main/java/com/agent/app/tools/ToolRegistry.java); [README.md](https://github.com/codesbysaravana/theharness/blob/e3236f22cc08d7c5ef1249281ffed7dcfb5c6d07/README.md)
- Basis: structural
- Confidence: high
- Caveats: Static source witness; no live provider execution.

## S2 — Coordination

- State: C
- Function: Specific coordination of concurrently operating run cells that compete for shared admission capacity and conversation updates.
- Disturbance / variety regulated: First user can hold every slot, starving others; parallel appends in same conversation can lose updates.
- Decisive decision or feedback right: Admission fairness/backpressure and serialized shared-state update with returned wait/refusal.
- Decision owner: Constructor-configured quotas, fair queue and lock machinery, not a model who chooses compromise.
- Supporting / enforcement mechanisms: RunAdmission global and per-user caps, Redis distributed backend, ticket ordering, conversation store locks.
- Closure path: Admission refuses capped callers with Retry-After or waits until capacity releases; pending run behaviour changes. Conversation update holds store-level lock across load/change/save, subsequent turns read updated history.
- Boundary reachability: LLMService submits each run to RunAdmission; documented distributed mode and normal conversation services wire these paths.
- Why this is / is not agent-owned: Same cap/queue/lock decisions occur with model removed; conflict-specific constructor path exists.
- Distinct S1 units: Separate actual model-backed run cells with independent tasks and feedback.
- Inter-S1 disturbance: Shared service capacity monopolization and same-conversation concurrent writes.
- Attenuating coordination relation: Per-user ceiling, ordered queue, returned backpressure and locked conversation updates.
- Feedback into subsequent S1 behaviour: Wait/429 governs start/retry; released slots admit waiting runs, shared conversation messages persist for later runs.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: Explicit anti-starvation and lost-update regulation documented and implemented.
- Evidence: [src/main/java/com/agent/app/services/RunAdmission.java](https://github.com/codesbysaravana/theharness/blob/e3236f22cc08d7c5ef1249281ffed7dcfb5c6d07/src/main/java/com/agent/app/services/RunAdmission.java); [src/main/java/com/agent/app/services/RedisAdmissionBackend.java](https://github.com/codesbysaravana/theharness/blob/e3236f22cc08d7c5ef1249281ffed7dcfb5c6d07/src/main/java/com/agent/app/services/RedisAdmissionBackend.java); [src/main/java/com/agent/app/conversations/ConversationService.java](https://github.com/codesbysaravana/theharness/blob/e3236f22cc08d7c5ef1249281ffed7dcfb5c6d07/src/main/java/com/agent/app/conversations/ConversationService.java); [src/main/java/com/agent/app/conversations/PostgresConversationStore.java](https://github.com/codesbysaravana/theharness/blob/e3236f22cc08d7c5ef1249281ffed7dcfb5c6d07/src/main/java/com/agent/app/conversations/PostgresConversationStore.java); [src/main/java/com/agent/app/handlers/OpenaiHandler.java](https://github.com/codesbysaravana/theharness/blob/e3236f22cc08d7c5ef1249281ffed7dcfb5c6d07/src/main/java/com/agent/app/handlers/OpenaiHandler.java); [docs/configuration.md](https://github.com/codesbysaravana/theharness/blob/e3236f22cc08d7c5ef1249281ffed7dcfb5c6d07/docs/configuration.md)
- Basis: structural
- Confidence: high
- Caveats: No claim of agent-selected global scheduling or conflict-free arbitrary writes.

## S3 — Inside-and-now control

- State: P
- Function: Parent current-control intervention over the operator's run portfolio in self-hosted mode.
- Disturbance / variety regulated: Competing tasks may become obsolete, stuck, or occupy limited capacity.
- Decisive decision or feedback right: Select which owned active commitment to cancel or resume given current run list/status and trace.
- Decision owner: Legitimate operator/caller who owns the run portfolio (in single-user local service, all its task runs).
- Supporting / enforcement mechanisms: Run list and live trace, owner-bound getRun/cancel, cancellation propagation, fenced durable run state and sandbox release.
- Closure path: Operator queries aggregate owned runs and details; chooses a run to cancel; LLMService persists cancel, aborts active worker or publishes remote request; terminal state releases sandbox and slots, freeing resources for other operations.
- Boundary reachability: GET /runs and cancel handler plus React console included in standard service; auth scopes owner requests to their portfolio.
- Why this is / is not agent-owned: Runtime terminates selected commitment but does not choose which to cancel; no agent regulator or dynamic cap chooser.
- Whole-system current view: All caller-owned run records and status, aggregate metrics for service admission; self-hosted single owner scope.
- Current-control decision scope: Current portfolio commitments and capacity by choosing cancellation/resumption.
- Evidence: [src/main/java/com/agent/app/handlers/OpenaiHandler.java](https://github.com/codesbysaravana/theharness/blob/e3236f22cc08d7c5ef1249281ffed7dcfb5c6d07/src/main/java/com/agent/app/handlers/OpenaiHandler.java); [src/main/java/com/agent/app/services/LLMService.java](https://github.com/codesbysaravana/theharness/blob/e3236f22cc08d7c5ef1249281ffed7dcfb5c6d07/src/main/java/com/agent/app/services/LLMService.java); [web/src/pages/RunsPage.tsx](https://github.com/codesbysaravana/theharness/blob/e3236f22cc08d7c5ef1249281ffed7dcfb5c6d07/web/src/pages/RunsPage.tsx); [web/src/pages/RunPage.tsx](https://github.com/codesbysaravana/theharness/blob/e3236f22cc08d7c5ef1249281ffed7dcfb5c6d07/web/src/pages/RunPage.tsx); [docs/api.md](https://github.com/codesbysaravana/theharness/blob/e3236f22cc08d7c5ef1249281ffed7dcfb5c6d07/docs/api.md); [docs/operations.md](https://github.com/codesbysaravana/theharness/blob/e3236f22cc08d7c5ef1249281ffed7dcfb5c6d07/docs/operations.md)
- Basis: structural
- Confidence: medium
- Caveats: P only at legitimate operator's portfolio recursion; no claim that a normal multi-tenant caller controls other users' runs.

## S3* — Complementary audit

- State: —
- Function: No material complementary independent audit judgment/control loop.
- Disturbance / variety regulated: Run output may misstate work or service status.
- Decisive decision or feedback right: Challenge routine report through distinct evidence and return corrective finding.
- Decision owner: No shipped audit-specific actor; operator sees normal traces/metrics.
- Supporting / enforcement mechanisms: Tool trace, reconstructed diffs, health check, routine test and deployment probes.
- Closure path: Timeline and diffs show normal execution; periodic local health check reports liveness from the same API with notifications; no independent claim challenge and returned corrective loop.
- Why this is / is not agent-owned: Trace recorder, health poll and ordinary test surfaces are not complementary organizational audit.
- Evidence: [src/main/java/com/agent/app/services/TraceRecorder.java](https://github.com/codesbysaravana/theharness/blob/e3236f22cc08d7c5ef1249281ffed7dcfb5c6d07/src/main/java/com/agent/app/services/TraceRecorder.java); [docs/operations.md](https://github.com/codesbysaravana/theharness/blob/e3236f22cc08d7c5ef1249281ffed7dcfb5c6d07/docs/operations.md); [deploy/alert/theharness-health-check.sh](https://github.com/codesbysaravana/theharness/blob/e3236f22cc08d7c5ef1249281ffed7dcfb5c6d07/deploy/alert/theharness-health-check.sh); [docs/observability.md](https://github.com/codesbysaravana/theharness/blob/e3236f22cc08d7c5ef1249281ffed7dcfb5c6d07/docs/observability.md); [README.md](https://github.com/codesbysaravana/theharness/blob/e3236f22cc08d7c5ef1249281ffed7dcfb5c6d07/README.md)
- Basis: structural
- Confidence: high
- Caveats: Static source witness; no live provider execution.

### Absence scope

- Surfaces inspected: src/main/java/com/agent/app/services/TraceRecorder.java, docs/operations.md, deploy/alert/theharness-health-check.sh, docs/observability.md, README.md
- Plausible first-party paths checked: Raw events and diff console, local health alert, benchmarks and test harness.
- Why no material first-party path remains: Normal run reporting and liveness monitoring do not provide distinct audit-specific authority or corrective return; developer tests outside runtime.

## S4 — Outside-and-then intelligence

- State: —
- Function: No prospective external adaptation-option decision loop in deployed runtime.
- Disturbance / variety regulated: Changing provider or infrastructure capacity.
- Decisive decision or feedback right: Generate and select future capability options from externally sensed distinctions.
- Decision owner: Operator configures provider and resources; development benches are adjacent.
- Supporting / enforcement mechanisms: Provider selection, metrics, configurable deployment values and load results.
- Closure path: Configured model is used in later calls, but no runtime prospective alternative development/acceptance loop precedes that change.
- Why this is / is not agent-owned: Metrics/reconfiguration and maintainer benchmark studies are not S4 for deployed harness.
- Evidence: [src/main/java/com/agent/app/services/ModelProviders.java](https://github.com/codesbysaravana/theharness/blob/e3236f22cc08d7c5ef1249281ffed7dcfb5c6d07/src/main/java/com/agent/app/services/ModelProviders.java); [docs/configuration.md](https://github.com/codesbysaravana/theharness/blob/e3236f22cc08d7c5ef1249281ffed7dcfb5c6d07/docs/configuration.md); [docs/operations.md](https://github.com/codesbysaravana/theharness/blob/e3236f22cc08d7c5ef1249281ffed7dcfb5c6d07/docs/operations.md); [docs/eks-distributed-2026-12-20.md](https://github.com/codesbysaravana/theharness/blob/e3236f22cc08d7c5ef1249281ffed7dcfb5c6d07/docs/eks-distributed-2026-12-20.md); [deploy/helm/theharness/values.yaml](https://github.com/codesbysaravana/theharness/blob/e3236f22cc08d7c5ef1249281ffed7dcfb5c6d07/deploy/helm/theharness/values.yaml)
- Basis: structural
- Confidence: high
- Caveats: Static source witness; no live provider execution.

### Absence scope

- Surfaces inspected: src/main/java/com/agent/app/services/ModelProviders.java, docs/configuration.md, docs/operations.md, docs/eks-distributed-2026-12-20.md, deploy/helm/theharness/values.yaml
- Plausible first-party paths checked: Model provider configuration, scaling modes, measured load/developer experiments.
- Why no material first-party path remains: No packaged prospective option generation and feedback into runtime capability; experiments are adjacent to operation.

## S5 — Policy and identity

- State: —
- Function: No ultimate-policy adjudication loop.
- Disturbance / variety regulated: Potential purpose or risk-policy conflict between tasks, provider and sandbox constraints.
- Decisive decision or feedback right: Resolve ultimate identity policy with authoritative return.
- Decision owner: Operator and developer configure provider, grants and security; task callers own requests.
- Supporting / enforcement mechanisms: Auth, sandbox hardening, tool instructions, limits and stop/resume permission.
- Closure path: Policies apply as chosen config or task constraints; no identity-level dispute/decision-return loop.
- Why this is / is not agent-owned: Access control, static system prompt and explicit retry permission for risky interrupted tools are not S5.
- Evidence: [src/main/java/com/agent/app/auth/AuthFilter.java](https://github.com/codesbysaravana/theharness/blob/e3236f22cc08d7c5ef1249281ffed7dcfb5c6d07/src/main/java/com/agent/app/auth/AuthFilter.java); [src/main/java/com/agent/app/services/LLMService.java](https://github.com/codesbysaravana/theharness/blob/e3236f22cc08d7c5ef1249281ffed7dcfb5c6d07/src/main/java/com/agent/app/services/LLMService.java); [src/main/java/com/agent/app/tools/SandboxHardening.java](https://github.com/codesbysaravana/theharness/blob/e3236f22cc08d7c5ef1249281ffed7dcfb5c6d07/src/main/java/com/agent/app/tools/SandboxHardening.java); [docs/configuration.md](https://github.com/codesbysaravana/theharness/blob/e3236f22cc08d7c5ef1249281ffed7dcfb5c6d07/docs/configuration.md); [README.md](https://github.com/codesbysaravana/theharness/blob/e3236f22cc08d7c5ef1249281ffed7dcfb5c6d07/README.md)
- Basis: structural
- Confidence: high
- Caveats: Static source witness; no live provider execution.

### Absence scope

- Surfaces inspected: src/main/java/com/agent/app/auth/AuthFilter.java, src/main/java/com/agent/app/services/LLMService.java, src/main/java/com/agent/app/tools/SandboxHardening.java, docs/configuration.md, README.md
- Plausible first-party paths checked: System instruction, auth/permissions, sandbox policies and resume/cancel controls.
- Why no material first-party path remains: These enforce scope and task control rather than legitimate ultimate-policy arbitration.

## Distributed OSS parent arrangement

Maintainer and infrastructure-provider governance outside deployed runtime. P is local operator-owned current commitments, not project-governance credit.

## Self-hosted and non-human modes

Actual model provider and optional distributed service modes are shipped. Stub backend does not supply agent judgment; external model inference is not borrowed as organization. P scoped to operator's own portfolio.

## Recursion

Run cells have local work and environments; replica processes or leases are not additional independently viable systems.

## Variety and escalation

Durable checkpoints, timeout, fencing, admission backpressure, terminal cancellation and bounded resume handle operational disturbances. Error and health alert alone are not an algedonic organizational path.

## Evidence gaps

Pinned static source and regression surfaces; no provider call, EKS or sandbox tests executed as part of this assessment. README reports measurements from its own contexts only; no independent audit or performance claim.
