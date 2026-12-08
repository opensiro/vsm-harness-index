---
harness_id: horizon-agents
project_name: Horizon Agents
repository: https://github.com/jiachenma4-max/Horizon-Agents
review_ref: d46dc0ef9bd908f9afa6d317bcf36a29ef1ab188
reviewed_at: 2026-12-08
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: —
autonomy_s3: P
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---

# Horizon Agents

## Review boundary

- System in focus: One managed Horizon Agents Windows deployment with shared llama.cpp runtime and persistent sessions.
- Purpose and identity: Operate a local model that performs workspace tasks and can request optional cloud advice.
- Relevant environment: Working folders, Windows hardware and thermal state, local model, tools and optional provider services.
- Standard-distribution boundary: Shipped browser/desktop-facing server, `harness` runtime, agent and tool modules, session store and configured operator surfaces.
- Credited operating / distribution surfaces: Managed Qwen4-35B-A3B local mode with project/session binding and optional cloud tools.
- Adjacent first-party surfaces excluded from ownership: Upstream model development, unbundled plugin implementations, repository CI/release and user code outside the app.
- First-party operating / deployment modes considered: Local-only, managed local with operator profile switching, optional cloud-advisor use.
- Recursion level: One local deployment; requests share a busy guard and the active inference runtime.
- Reviewed revision: d46dc0ef9bd908f9afa6d317bcf36a29ef1ab188
- Observation date: 2026-12-08
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The HTTP server assembles a local agent, SQLite store, managed model process, thermal monitor, tools and optional provider wrappers. The agent compacts stored context to fit a token budget, asks the local model for actions, records tool observations and continues. The operator UI exposes shared model status and runtime profiles. [README.en.md](https://github.com/jiachenma4-max/Horizon-Agents/blob/d46dc0ef9bd908f9afa6d317bcf36a29ef1ab188/README.en.md), [harness/server.py](https://github.com/jiachenma4-max/Horizon-Agents/blob/d46dc0ef9bd908f9afa6d317bcf36a29ef1ab188/harness/server.py#L36-L165), [harness/agent.py](https://github.com/jiachenma4-max/Horizon-Agents/blob/d46dc0ef9bd908f9afa6d317bcf36a29ef1ab188/harness/agent.py#L295-L327), [harness/agent.py](https://github.com/jiachenma4-max/Horizon-Agents/blob/d46dc0ef9bd908f9afa6d317bcf36a29ef1ab188/harness/agent.py#L475-L559), [harness/runtime.py](https://github.com/jiachenma4-max/Horizon-Agents/blob/d46dc0ef9bd908f9afa6d317bcf36a29ef1ab188/harness/runtime.py), [harness/store.py](https://github.com/jiachenma4-max/Horizon-Agents/blob/d46dc0ef9bd908f9afa6d317bcf36a29ef1ab188/harness/store.py)

## Operational model

The local agent selects workspace actions and responses. The app owns resource enforcement and the operator can adjust shared runtime settings. Advisor calls return evidence to the local actor. They do not establish independent operational commitments.

## S1 — Operations

- State: A
- Function: Carry out user workspace tasks and answer requests.
- Disturbance / variety regulated: Variable project requirements, file and tool observations, and execution errors.
- Decisive decision or feedback right: Select and revise workspace actions or return an answer from current context.
- Decision owner: Configured local Qwen model.
- Supporting / enforcement mechanisms: Managed inference process, project binding, tool dispatcher, session store, executor and approval mechanism.
- Closure path: Tool results are recorded with tool-call IDs and become subsequent model context.
- Boundary reachability: The shipped server constructs `Agent` and the managed local operating mode invokes its turn loop.
- Why this is / is not agent-owned: The runtime can enforce tool policy but the local model decides which actions to request in response to observations.
- Evidence: [harness/server.py](https://github.com/jiachenma4-max/Horizon-Agents/blob/d46dc0ef9bd908f9afa6d317bcf36a29ef1ab188/harness/server.py#L36-L64), [harness/agent.py](https://github.com/jiachenma4-max/Horizon-Agents/blob/d46dc0ef9bd908f9afa6d317bcf36a29ef1ab188/harness/agent.py#L295-L559), [harness/tools.py](https://github.com/jiachenma4-max/Horizon-Agents/blob/d46dc0ef9bd908f9afa6d317bcf36a29ef1ab188/harness/tools.py), [harness/executor.py](https://github.com/jiachenma4-max/Horizon-Agents/blob/d46dc0ef9bd908f9afa6d317bcf36a29ef1ab188/harness/executor.py#L149-L170)
- Basis: structural
- Confidence: high
- Caveats: Some operations require explicit confirmation.

## S2 — Coordination

- State: —
- Function: No distinct inter-S1 coordination at deployment level.
- Disturbance / variety regulated: Potential simultaneous requests and advisor interaction.
- Decisive decision or feedback right: No coordination decision between separately accountable operational units.
- Decision owner: None established.
- Supporting / enforcement mechanisms: A deployment-wide busy guard, one active session and optional advisor tools.
- Closure path: The busy gate rejects overlapping turns; cloud result returns to the calling agent.
- Boundary reachability: Inspected turn admission and bundled advisor calls.
- Why this is / is not agent-owned: Advisor responses are support for current work and the lock regulates one resource.
- Evidence: [harness/agent.py](https://github.com/jiachenma4-max/Horizon-Agents/blob/d46dc0ef9bd908f9afa6d317bcf36a29ef1ab188/harness/agent.py#L295-L327), [harness/tools.py](https://github.com/jiachenma4-max/Horizon-Agents/blob/d46dc0ef9bd908f9afa6d317bcf36a29ef1ab188/harness/tools.py#L469-L491), [harness/server.py](https://github.com/jiachenma4-max/Horizon-Agents/blob/d46dc0ef9bd908f9afa6d317bcf36a29ef1ab188/harness/server.py#L36-L64)
- Basis: structural
- Confidence: medium
- Caveats: The app can retain many sessions.

### Absence scope

- Surfaces inspected: Server, turn exclusion, request injection and optional provider tools.
- Plausible first-party paths checked: Concurrent session arbitration and mutual adjustment between local and cloud actors.
- Why no material first-party path remains: Only one turn is admitted at a time. Advisor calls serve the current local decision without an independent S1 commitment or coordination relation.

## S3 — Inside-and-now control

- State: P
- Function: Regulate the shared local model resource envelope during operation.
- Disturbance / variety regulated: Thermal pressure, memory limits and the tradeoff between context size and inference responsiveness.
- Decisive decision or feedback right: Choose the active context/batch profile of the managed runtime from operational state.
- Decision owner: Local deployment operator.
- Supporting / enforcement mechanisms: Status endpoint, live timings and thermal display, profile validation and controlled runtime restart.
- Closure path: The chosen existing profile updates shared configuration and restarts the managed model so later sessions use the changed resource allocation.
- Boundary reachability: The documented context menu invokes the packaged profile endpoint for the same managed daemon.
- Why this is / is not agent-owned: The operator selects the current allocation. The thermal threshold and restart machinery enforce constraints.
- Evidence: [README.en.md](https://github.com/jiachenma4-max/Horizon-Agents/blob/d46dc0ef9bd908f9afa6d317bcf36a29ef1ab188/README.en.md), [harness/server.py](https://github.com/jiachenma4-max/Horizon-Agents/blob/d46dc0ef9bd908f9afa6d317bcf36a29ef1ab188/harness/server.py#L109-L164), [harness/server.py](https://github.com/jiachenma4-max/Horizon-Agents/blob/d46dc0ef9bd908f9afa6d317bcf36a29ef1ab188/harness/server.py#L467-L480), [harness/runtime.py](https://github.com/jiachenma4-max/Horizon-Agents/blob/d46dc0ef9bd908f9afa6d317bcf36a29ef1ab188/harness/runtime.py), [harness/thermal.py](https://github.com/jiachenma4-max/Horizon-Agents/blob/d46dc0ef9bd908f9afa6d317bcf36a29ef1ab188/harness/thermal.py)
- Basis: structural
- Confidence: high
- Caveats: Scope is managed local model resources at one deployment.
- Whole-system current view: Shared runtime status with active profile, thermal state and inference signals.
- Current-control decision scope: Select a new context envelope and batch size for the shared runtime, retuning the current working configuration across subsequent turns.

## S3* — Complementary audit

- State: —
- Function: No established complementary independent audit of the deployed operations.
- Disturbance / variety regulated: Hidden workspace defects or unreliable tool operation.
- Decisive decision or feedback right: No designated actor obtains complementary evidence and issues audit findings into control.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Execution records, status, tool verification and optional cloud advice.
- Closure path: Records and advice return to the operator or same local agent as regular tools.
- Boundary reachability: Reviewed executor audit and provider/agent call paths.
- Why this is / is not agent-owned: A trace is a report and an advisor can answer questions without an institutional audit path.
- Evidence: [harness/executor.py](https://github.com/jiachenma4-max/Horizon-Agents/blob/d46dc0ef9bd908f9afa6d317bcf36a29ef1ab188/harness/executor.py#L216-L265), [harness/tools.py](https://github.com/jiachenma4-max/Horizon-Agents/blob/d46dc0ef9bd908f9afa6d317bcf36a29ef1ab188/harness/tools.py#L469-L491), [harness/agent.py](https://github.com/jiachenma4-max/Horizon-Agents/blob/d46dc0ef9bd908f9afa6d317bcf36a29ef1ab188/harness/agent.py#L493-L549)
- Basis: structural
- Confidence: medium
- Caveats: Providers may supply a second opinion when invoked as tools.

### Absence scope

- Surfaces inspected: Agent loop, executor audit/logs, cloud tools and local result handling.
- Plausible first-party paths checked: Cloud second opinion as audit, automatic checking of completed changes and independent access to artifacts.
- Why no material first-party path remains: Shipped advisor invocation is discretionary assistance in the local task, without a separate audit mandate and findings feedback path.

## S4 — Outside-and-then intelligence

- State: —
- Function: No shipped prospective adaptation judgment loop for the deployment.
- Disturbance / variety regulated: Changing hardware, model, plugin and workload conditions.
- Decisive decision or feedback right: No packaged prospective decision returning an adopted future capability into operation.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Hardware setup, profiles, plugin discovery, memory compaction and current-task external lookup.
- Closure path: Configuration choices restart existing functionality, while compaction and research serve current work.
- Boundary reachability: Inspected setup, config/runtime profiles, plugin and compaction paths.
- Why this is / is not agent-owned: Context summaries and generated operating profiles act under pre-existing rules.
- Evidence: [README.en.md](https://github.com/jiachenma4-max/Horizon-Agents/blob/d46dc0ef9bd908f9afa6d317bcf36a29ef1ab188/README.en.md), [harness/firstrun.py](https://github.com/jiachenma4-max/Horizon-Agents/blob/d46dc0ef9bd908f9afa6d317bcf36a29ef1ab188/harness/firstrun.py), [harness/runtime.py](https://github.com/jiachenma4-max/Horizon-Agents/blob/d46dc0ef9bd908f9afa6d317bcf36a29ef1ab188/harness/runtime.py), [harness/plugins.py](https://github.com/jiachenma4-max/Horizon-Agents/blob/d46dc0ef9bd908f9afa6d317bcf36a29ef1ab188/harness/plugins.py), [harness/compactor.py](https://github.com/jiachenma4-max/Horizon-Agents/blob/d46dc0ef9bd908f9afa6d317bcf36a29ef1ab188/harness/compactor.py)
- Basis: structural
- Confidence: medium
- Caveats: An operator can install extensions or change external dependencies.

### Absence scope

- Surfaces inspected: Setup, runtime profiles, plugin loading, model discovery and compaction.
- Plausible first-party paths checked: Hardware-driven profile options, advisor and lookup paths, persisted memory or new plugin capability.
- Why no material first-party path remains: Setup selects compatible resources and tracks installation. No ongoing environment-to-future-options-to-adoption decision is supplied.

## S5 — Policy and identity

- State: —
- Function: No established ultimate-policy or identity adjudication loop.
- Disturbance / variety regulated: Changing tasks and requests crossing local workspace or cloud policy.
- Decisive decision or feedback right: No identity-level issue with authoritative deliberation and policy returned.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Project instructions, command rules, provider approvals and operator settings.
- Closure path: Policy inputs bound the current tools. Local assent returns to the tool call.
- Boundary reachability: Inspected policy, folder bindings, approval and settings.
- Why this is / is not agent-owned: Operator approval of operations is scoped to current action.
- Evidence: [harness/agent.py](https://github.com/jiachenma4-max/Horizon-Agents/blob/d46dc0ef9bd908f9afa6d317bcf36a29ef1ab188/harness/agent.py#L142-L178), [harness/executor.py](https://github.com/jiachenma4-max/Horizon-Agents/blob/d46dc0ef9bd908f9afa6d317bcf36a29ef1ab188/harness/executor.py#L149-L170), [harness/folders.py](https://github.com/jiachenma4-max/Horizon-Agents/blob/d46dc0ef9bd908f9afa6d317bcf36a29ef1ab188/harness/folders.py), [harness/server.py](https://github.com/jiachenma4-max/Horizon-Agents/blob/d46dc0ef9bd908f9afa6d317bcf36a29ef1ab188/harness/server.py)
- Basis: structural
- Confidence: medium
- Caveats: A user sets local policies and provider configuration.

### Absence scope

- Surfaces inspected: Commands and cloud approvals, project instructions and settings endpoints.
- Plausible first-party paths checked: Persistent authorization, operator approval and workspace rules as policy-level closure.
- Why no material first-party path remains: These channels apply authored constraints or approve current operations without resolving identity-level dilemmas.

## Recursion

The model and workspace constitute the operational cell. Cloud advisor invocations are tools of that cell. There is no demonstrated autonomous organization inside the cell.

## Variety and escalation

The model adapts its tool use to workspace observations, and the runtime regulates context, heat, limits and approval. Overheat can discard the current step before a retry. The operator can revise the shared resource profile.

## Evidence gaps

No Windows installation, live provider, or model/tool task was run. Source assessment covers the supported local deployment at the pinned commit.

## TLDR

Horizon Agents gives a local Qwen model persistent workspace memory and an iterative tool loop. The operator can change the shared context and batch profile, which restarts the managed inference runtime for later turns.
