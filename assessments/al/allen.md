---
harness_id: allen
project_name: Allen
repository: https://github.com/National-Compute/allen
review_ref: 31d4671ebf9996b51d8d3a9dee386767b7b6d068
reviewed_at: 2026-12-08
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

# Allen

## Review boundary

- System in focus: Allen's repository-shipped Rust agent SDK and session runtime used by an embedding application.
- Purpose and identity: Execute and persist model-directed tasks under supplied workspace, effect and cost constraints.
- Relevant environment: A workspace, embedding caller, provider API, and configured storage or tool services.
- Standard-distribution boundary: Public Rust crates in this repository and their supported composition through the SDK. External provider and host applications are inputs.
- Credited operating / distribution surfaces: Agent builder and session, runtime, harness tools, policy, stores, model adapter and client-facing protocol as shipped.
- Adjacent first-party surfaces excluded from ownership: Examples, tests, development and publishing processes, plus interface projections that advertise host responsibilities without implementing them.
- First-party operating / deployment modes considered: Layer 4 SDK with coding/read-only tools and in-memory or SQLite store, and documented direct composition of lower layers.
- Recursion level: One embedding-facing operational harness. Its normal operational unit is a scoped model-driven session.
- Reviewed revision: [`31d4671ebf9996b51d8d3a9dee386767b7b6d068`](https://github.com/National-Compute/allen/tree/31d4671ebf9996b51d8d3a9dee386767b7b6d068).
- Observation date: 2026-12-08
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The SDK initializes the provider, registry, policy, journal, and a live session. The session runtime submits model requests, processes returned tool calls and commits execution state. A replaceable store persists session operations and fences concurrent owners. Runtime options configure limits and effect approvals. The protocol crate defines host-side authority and observation messages. See [agent.rs](https://github.com/National-Compute/allen/blob/31d4671ebf9996b51d8d3a9dee386767b7b6d068/crates/allen-agent/src/agent.rs#L1101-L1200), [model_step.rs](https://github.com/National-Compute/allen/blob/31d4671ebf9996b51d8d3a9dee386767b7b6d068/crates/allen-runtime/src/loop_engine/model_step.rs), [durable.rs](https://github.com/National-Compute/allen/blob/31d4671ebf9996b51d8d3a9dee386767b7b6d068/crates/allen-store-sqlite/src/durable.rs), and [native_authority.rs](https://github.com/National-Compute/allen/blob/31d4671ebf9996b51d8d3a9dee386767b7b6d068/crates/allen-protocol/src/native_authority.rs).

## Operational model

The embedding caller supplies the objective, model configuration and bounds. Within an admitted task the model agent explores, interprets results, and returns an answer. The runtime enforces bounds around those decisions. A guarded operation can return to the caller for an effect-specific decision before work resumes. The assessment credits the operational loop visible from the public SDK entry point and does not inherit the embedding application's own decision processes.

## S1 — Operations

- State: A
- Function: Carry out a scoped software-workspace or information task for the caller.
- Disturbance / variety regulated: The task needs context-specific inspection, tool selection, and interpretation of results.
- Decisive decision or feedback right: Choose the next tool or response using observed workspace data, then decide when the task has an answer.
- Decision owner: The configured model agent running inside an Allen session owns in-scope execution choices. The embedding caller chooses the task, scope, and treatment of gated effects.
- Supporting / enforcement mechanisms: The SDK assembles the tool registry, policy gate and state store, and the runtime executes authorized calls and commits session transitions.
- Closure path: The supplied SDK starts a session and submits a task. The model chooses tools, receives their results, and can return a terminal answer inside the same session.
- Boundary reachability: The standard SDK includes the agent wrapper, workspace tools, and session orchestration. The caller supplies a provider and task without having to build the operational loop.
- Why this is / is not agent-owned: Provider choice and workspace scope are caller decisions. Within a permitted read/analysis task the model owns the work steps and their interpretation.
- Basis: Static inspection of the pinned first-party source and documented SDK entry points.
- Evidence: [README.md](https://github.com/National-Compute/allen/blob/31d4671ebf9996b51d8d3a9dee386767b7b6d068/README.md#quickstart), [agent.rs](https://github.com/National-Compute/allen/blob/31d4671ebf9996b51d8d3a9dee386767b7b6d068/crates/allen-agent/src/agent.rs#L1101-L1200), [model_step.rs](https://github.com/National-Compute/allen/blob/31d4671ebf9996b51d8d3a9dee386767b7b6d068/crates/allen-runtime/src/loop_engine/model_step.rs), [tool_step.rs](https://github.com/National-Compute/allen/blob/31d4671ebf9996b51d8d3a9dee386767b7b6d068/crates/allen-runtime/src/loop_engine/tool_step.rs#L493-L765)
- Confidence: High
- Caveats: The source establishes scoped operation. Gated effects may pause for caller feedback, and reliability across providers was not measured.

## S2 — Coordination

- State: —
- Function: Dampen interference among operational units at the assessed recursion.
- Disturbance / variety regulated: Concurrent work could contend over shared state or incompatible effects.
- Decisive decision or feedback right: No shipped inter-unit coordination decision or feedback right observed.
- Decision owner: No in-boundary coordinating actor observed.
- Supporting / enforcement mechanisms: Session leases fence ownership of a single session. Tool execution orders safe and sequential effects within the same model turn.
- Closure path: No demonstrated loop between distinct operational units.
- Why this is / is not agent-owned: Ordering one agent's tools does not alter behaviour across independently operating S1 units.
- Evidence: [durable.rs](https://github.com/National-Compute/allen/blob/31d4671ebf9996b51d8d3a9dee386767b7b6d068/crates/allen-store-sqlite/src/durable.rs), [tool_step.rs](https://github.com/National-Compute/allen/blob/31d4671ebf9996b51d8d3a9dee386767b7b6d068/crates/allen-runtime/src/loop_engine/tool_step.rs#L493-L765), [native_authority.rs](https://github.com/National-Compute/allen/blob/31d4671ebf9996b51d8d3a9dee386767b7b6d068/crates/allen-protocol/src/native_authority.rs)
- Basis: Static inspection of the pinned first-party source and documented SDK entry points.
- Confidence: Medium
- Caveats: An external host might supply a coordination loop across workers.

### Absence scope

- Surfaces inspected: SDK registration, session/store ownership, invocation sequencing and host authority message types.
- Plausible first-party paths checked: Checked safe parallel tool dispatch, per-session leases, and delegate enrollment/revocation messages.
- Why no material first-party path remains: These mechanisms govern execution or describe a host contract. The supplied session runner has no relation that collects inter-unit disturbances and feeds changes back to the units.

## S3 — Inside-and-now control

- State: —
- Function: Steer current work and commitments at the assessed whole-system boundary.
- Disturbance / variety regulated: Current work could require reprioritization or reassignment after status changes.
- Decisive decision or feedback right: No first-party whole-system reallocation or intervention decision loop observed.
- Decision owner: Callers configure budgets and return responses to gated actions. Runtime and store enforce their supplied limits.
- Supporting / enforcement mechanisms: Budget accounting, caps, approvals, cancellation and a host action/grant message vocabulary.
- Closure path: A returned SDK approval resumes a paused effect. No shipped whole-system current-control loop was established.
- Why this is / is not agent-owned: The agent's task choices and the runtime's fixed spend limits lack the broader decision scope. A per-effect approval does not by itself establish parent S3.
- Evidence: [options.rs](https://github.com/National-Compute/allen/blob/31d4671ebf9996b51d8d3a9dee386767b7b6d068/crates/allen-runtime/src/options.rs), [decide.rs](https://github.com/National-Compute/allen/blob/31d4671ebf9996b51d8d3a9dee386767b7b6d068/crates/allen-runtime/src/decide.rs), [agent.rs](https://github.com/National-Compute/allen/blob/31d4671ebf9996b51d8d3a9dee386767b7b6d068/crates/allen-agent/src/agent.rs#L1432-L1485), [policy.rs](https://github.com/National-Compute/allen/blob/31d4671ebf9996b51d8d3a9dee386767b7b6d068/crates/allen-policy/src/policy.rs), [native_authority.rs](https://github.com/National-Compute/allen/blob/31d4671ebf9996b51d8d3a9dee386767b7b6d068/crates/allen-protocol/src/native_authority.rs)
- Basis: Static inspection of the pinned first-party source and documented SDK entry points.
- Confidence: Medium
- Caveats: An embedding application can add a control actor and whole-system view.

### Absence scope

- Surfaces inspected: SDK session startup and approval handling, runtime budget/decision components, policy grants and host messages.
- Plausible first-party paths checked: Checked out-of-band decisions sharing spend, approval resume, budget stops and campaign-shaped grants.
- Why no material first-party path remains: The typed decision API leaves the question and acting consumer to the caller. The shipped approvals return to the paused action, with no whole-system intervention actor or return path.

## S3* — Complementary audit

- State: —
- Function: Independently inspect operational claims and feed findings to current control.
- Disturbance / variety regulated: Ordinary session reports can omit relevant behavior.
- Decisive decision or feedback right: No shipped independent verifier ownership over a specific operational claim observed.
- Decision owner: No in-boundary auditor loop established.
- Supporting / enforcement mechanisms: Read-only policy role, session journal, telemetry, recovery records and host fact types.
- Closure path: No corroboration decision or route converting a finding into current control was found.
- Why this is / is not agent-owned: The same execution machinery records its transitions. The Auditor role constrains a caller-supplied actor but does not supply the verification task or an independent findings loop.
- Evidence: [policy.rs](https://github.com/National-Compute/allen/blob/31d4671ebf9996b51d8d3a9dee386767b7b6d068/crates/allen-policy/src/policy.rs), [resume.rs](https://github.com/National-Compute/allen/blob/31d4671ebf9996b51d8d3a9dee386767b7b6d068/crates/allen-runtime/src/loop_engine/resume.rs), [contracts.rs](https://github.com/National-Compute/allen/blob/31d4671ebf9996b51d8d3a9dee386767b7b6d068/crates/allen-protocol/src/contracts.rs), [README.md](https://github.com/National-Compute/allen/blob/31d4671ebf9996b51d8d3a9dee386767b7b6d068/README.md#quickstart)
- Basis: Static inspection of the pinned first-party source and documented SDK entry points.
- Confidence: Medium
- Caveats: The disposition concerns the shipped SDK; an embedding can run an independent read-only session.

### Absence scope

- Surfaces inspected: Role ceilings, runtime recovery, reviewed fact projections, SDK auditor example and typed decisions.
- Plausible first-party paths checked: Checked read-only actors, persisted observations and event/role interfaces.
- Why no material first-party path remains: Role isolation and records make observations possible. No first-party route binds an ordinary operational claim to an independent inspection and consequential finding.

## S4 — Outside-and-then intelligence

- State: —
- Function: Develop a prospective capability response from outside conditions and return it to present operations.
- Disturbance / variety regulated: Provider or environment changes could make current capabilities inadequate.
- Decisive decision or feedback right: No shipped prospective adaptation owner or return loop observed.
- Decision owner: The caller selects providers, inputs and available capabilities.
- Supporting / enforcement mechanisms: Provider policy, catalog, compaction and generic structured decisions.
- Closure path: No prospective option is converted into a new capability by a supported first-party loop.
- Why this is / is not agent-owned: Reprompting or refreshing context keeps current work moving. The caller would have to compose an actual adaptation process.
- Evidence: [options.rs](https://github.com/National-Compute/allen/blob/31d4671ebf9996b51d8d3a9dee386767b7b6d068/crates/allen-runtime/src/options.rs), [decide.rs](https://github.com/National-Compute/allen/blob/31d4671ebf9996b51d8d3a9dee386767b7b6d068/crates/allen-runtime/src/decide.rs), [settings.rs](https://github.com/National-Compute/allen/blob/31d4671ebf9996b51d8d3a9dee386767b7b6d068/crates/allen-harness/src/settings.rs), [compaction.rs](https://github.com/National-Compute/allen/blob/31d4671ebf9996b51d8d3a9dee386767b7b6d068/crates/allen-runtime/src/loop_engine/compaction.rs)
- Basis: Static inspection of the pinned first-party source and documented SDK entry points.
- Confidence: Medium
- Caveats: Task planning and app-specific uses of the API are outside this organizational claim.

### Absence scope

- Surfaces inspected: Runtime/provider options, profile/configuration sources, decision utility and session recovery/compaction.
- Plausible first-party paths checked: Checked retry/fallback policy, context compaction, model selection and structured model results.
- Why no material first-party path remains: No inspected path takes outside evidence as a prospective capability signal and returns an adopted change to subsequent operation.

## S5 — Policy and identity

- State: —
- Function: Resolve ultimate policy or identity questions at the assessed recursion.
- Disturbance / variety regulated: An exceptional case could require reconsidering the identity or ultimate constraints of the system.
- Decisive decision or feedback right: No shipped in-boundary ultimate-policy decision loop observed.
- Decision owner: The embedding caller supplies a prompt and ceiling. The shipped SDK enforces the supplied policy.
- Supporting / enforcement mechanisms: Static policy gate, role capabilities, monotone ceiling narrowing, caller authorization callbacks and settings.
- Closure path: Existing constraints govern actions. No shipped channel closes an identity or ultimate-policy exception and returns a changed authoritative policy.
- Why this is / is not agent-owned: Constraint enforcement and effect approval do not confer the right to revise the system's ultimate policy.
- Evidence: [policy.rs](https://github.com/National-Compute/allen/blob/31d4671ebf9996b51d8d3a9dee386767b7b6d068/crates/allen-policy/src/policy.rs), [agent.rs](https://github.com/National-Compute/allen/blob/31d4671ebf9996b51d8d3a9dee386767b7b6d068/crates/allen-agent/src/agent.rs#L1101-L1200), [agent.rs](https://github.com/National-Compute/allen/blob/31d4671ebf9996b51d8d3a9dee386767b7b6d068/crates/allen-agent/src/agent.rs#L1432-L1485), [settings.rs](https://github.com/National-Compute/allen/blob/31d4671ebf9996b51d8d3a9dee386767b7b6d068/crates/allen-harness/src/settings.rs)
- Basis: Static inspection of the pinned first-party source and documented SDK entry points.
- Confidence: Medium
- Caveats: The policy ceiling is effective operational input. The disposition concerns how ultimate-policy disputes are handled in the SDK boundary.

### Absence scope

- Surfaces inspected: Agent configuration, policy implementation, approval and authority message protocols.
- Plausible first-party paths checked: Checked caller-set ceilings, Sponsor and Manager capabilities, runtime effect decisions and profile inputs.
- Why no material first-party path remains: These are supplied authority settings, delegated rights or individual judgments. The public runtime does not ship a policy exception process with legitimate ownership and a returned decision.

## Recursion

A session is the unit of operation within this SDK boundary. Policy narrowing and delegate message types let other software describe a deeper recursion, but those interfaces do not establish an operating parent or a second-level coordinator inside the examined distribution.

## Variety and escalation

The model absorbs task variety using tool results and iterative calls. Runtime policy, fixed spend limits and leases constrain what can execute. Caller responses can resolve paused effects; broader organizational decisions remain a matter for the caller's application.

## Evidence gaps

This is a source assessment. No live provider run was performed, and the behaviour of external embedding hosts and their authority implementations was outside the boundary.
