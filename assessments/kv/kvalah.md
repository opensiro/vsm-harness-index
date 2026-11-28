---
harness_id: kvalah
project_name: kvalah
repository: https://github.com/AranAragan/kvalah
review_ref: e7b022d439a403c48d03b9f5aaa4351207046250
reviewed_at: 2026-11-28
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: —
autonomy_s3: —
autonomy_s3_star: —
autonomy_s4: P
autonomy_s5: —
---

# kvalah

## Review boundary

- System in focus: The kvalah desktop coding application, including root agent, native distributed helper modes and operator-driven inference pooling.
- Purpose and identity: Complete and verify coding work with local or operator-selected inference and optional additional devices.
- Relevant environment: Project workspace, local model server, paired LAN devices, and the desktop operator.
- Standard-distribution boundary: The desktop/server application, its registered tools and workflow, and its device, scheduler and pool controls.
- Credited operating / distribution surfaces: Native and text tool protocols, plan and verification workflow, read-only helper loops, per-file batches, and inference memory pooling.
- Adjacent first-party surfaces excluded from ownership: Development tests, build and release governance, separate offload integrations, and Compute adapter-training outcomes without a shipped return into this coding loop.
- First-party operating / deployment modes considered: Local agent mode, optional paired-device tasks and memory pooling. Considered the optional Compute feature where it arbitrates hardware with the app.
- Recursion level: One desktop coding application and the task workers launched on its behalf.
- Reviewed revision: e7b022d439a403c48d03b9f5aaa4351207046250
- Observation date: 2026-11-28
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The desktop frontend talks to a Node server that keeps task and chat state. Agent mode calls a provider, parses native or text tool calls, executes first-party tools and persists observations. Devices can provide subtask inference or lend memory to a pooled model. The app exports training artifacts from Compute separately from the backend selection used for coding turns.

## Operational model

The root coding agent selects project reads, edits and tests. Read-only helper agents each have a bounded work loop. Batch file helpers generate individual reports or edit proposals, with the root tool handler applying edits serially against source hashes. The operator retains approval and model-pool selection.

## S1 — Operations

- State: A
- Function: Model-directed coding, verification and task completion.
- Disturbance / variety regulated: Changing source, malformed model calls, tool errors and unverified outputs.
- Decisive decision or feedback right: Choose the next tool action and use results to revise the work or request completion.
- Decision owner: The model in the root agent turn, and each read-only helper within its delegated subtask.
- Supporting / enforcement mechanisms: Provider protocol, guarded tool dispatch, history persistence, and revision-based verification.
- Closure path: Tool outcomes return to the same model context. Completion applies the recorded revision and artifact evidence.
- Boundary reachability: The shipped server enters agent mode and already supplies provider, tools and the return loop.
- Why this is / is not agent-owned: Configuration and permissions bound effects. The provider model owns work choices inside the native loop.
- Evidence: [server.mjs](https://github.com/AranAragan/kvalah/blob/e7b022d439a403c48d03b9f5aaa4351207046250/server.mjs#L463-L525), [server.mjs](https://github.com/AranAragan/kvalah/blob/e7b022d439a403c48d03b9f5aaa4351207046250/server.mjs#L556-L599), [server.mjs](https://github.com/AranAragan/kvalah/blob/e7b022d439a403c48d03b9f5aaa4351207046250/server.mjs#L265-L290), [subagent.mjs](https://github.com/AranAragan/kvalah/blob/e7b022d439a403c48d03b9f5aaa4351207046250/subagent.mjs#L20-L44), [workflow.mjs](https://github.com/AranAragan/kvalah/blob/e7b022d439a403c48d03b9f5aaa4351207046250/workflow.mjs#L193-L204)
- Basis: structural
- Confidence: high
- Caveats: Live provider availability and operator approvals are prerequisites for certain tasks.

## S2 — Coordination

- State: —
- Function: Agent-owned coordination of distinct operating units.
- Disturbance / variety regulated: Several helper jobs compete for inference capacity. Multiple proposed edits must settle consistently against the workspace.
- Decisive decision or feedback right: The scheduler chooses a free provider and retries failures. Native batch application orders and rejects stale changes deterministically.
- Decision owner: The desktop runtime owns scheduling and settlement rules. Helpers evaluate their assigned inputs.
- Supporting / enforcement mechanisms: Provider leases, capacity and load estimates, unique input files and sequential hash-checked application.
- Closure path: Retry changes the selected provider and the handler reports per-item failures to the root caller.
- Boundary reachability: The optional distributed task tools use this scheduler in normal operation.
- Why this is / is not agent-owned: Helpers receive independent work or one file each. Scheduling and rejection expose no supplied conflict-specific reciprocal agent adjustment or actor composition contract.
- Evidence: [server.mjs](https://github.com/AranAragan/kvalah/blob/e7b022d439a403c48d03b9f5aaa4351207046250/server.mjs#L358-L397), [server.mjs](https://github.com/AranAragan/kvalah/blob/e7b022d439a403c48d03b9f5aaa4351207046250/server.mjs#L399-L436), [scheduler.mjs](https://github.com/AranAragan/kvalah/blob/e7b022d439a403c48d03b9f5aaa4351207046250/scheduler.mjs#L7-L37), [scheduler.mjs](https://github.com/AranAragan/kvalah/blob/e7b022d439a403c48d03b9f5aaa4351207046250/scheduler.mjs#L44-L90)
- Basis: structural
- Confidence: medium
- Caveats: Read-only helpers can operate concurrently without exchanging commitments.

### Absence scope

- Surfaces inspected: Parallel and batch task tools, per-file hash checks, model slot accumulation and retries.
- Plausible first-party paths checked: Checked role-specific coordination between helpers or a feedback path assigning them revised work in response to inter-agent interference.
- Why no material first-party path remains: Helpers terminate to the root, which receives output or a failure. The scheduler's load feedback acts on provider selection, not on how agents coordinate commitments.

## S3 — Inside-and-now control

- State: —
- Function: Current control across active commitments at the desktop-app boundary.
- Disturbance / variety regulated: Queued inference, blocked work and competition for compute capacity.
- Decisive decision or feedback right: Operator can stop an active turn and approve guarded actions. Compute brokerage applies fixed resource priority.
- Decision owner: Desktop operator for the current run and deterministic broker for slots.
- Supporting / enforcement mechanisms: Single active run restriction, workflow state, device health and GPU lease broker.
- Closure path: Cancel or deny alters the active task, and returning a lease resumes execution eligible under the configured policy.
- Boundary reachability: Task and broker state are visible through shipped server endpoints and controls.
- Why this is / is not agent-owned: The inspected runtime serializes foreground runs and handles child jobs inside one tool request. It does not give an agent or parent a whole-system commitment disposition loop.
- Evidence: [server.mjs](https://github.com/AranAragan/kvalah/blob/e7b022d439a403c48d03b9f5aaa4351207046250/server.mjs#L64-L81), [server.mjs](https://github.com/AranAragan/kvalah/blob/e7b022d439a403c48d03b9f5aaa4351207046250/server.mjs#L463-L490), [server.mjs](https://github.com/AranAragan/kvalah/blob/e7b022d439a403c48d03b9f5aaa4351207046250/server.mjs#L571-L607), [server.mjs](https://github.com/AranAragan/kvalah/blob/e7b022d439a403c48d03b9f5aaa4351207046250/server.mjs#L676-L695), [scheduler.mjs](https://github.com/AranAragan/kvalah/blob/e7b022d439a403c48d03b9f5aaa4351207046250/scheduler.mjs#L44-L90)
- Basis: structural
- Confidence: medium
- Caveats: Device participation and model setup can be changed as operator settings.

### Absence scope

- Surfaces inspected: Run lifecycle, Compute broker, task scheduler, stop and approval flows, and device status controls.
- Plausible first-party paths checked: Checked approvals, backend/worker changes and intervention as potential whole-system decisions over assigned agent work.
- Why no material first-party path remains: The controls alter current-task execution or infrastructure settings. They do not supervise a set of independent work commitments with a returned reallocation or reprioritization decision.

## S3* — Complementary audit

- State: —
- Function: Complementary audit of claims about a completed workspace task.
- Disturbance / variety regulated: A task summary can overstate what the current source and artifacts demonstrate.
- Decisive decision or feedback right: The root requests verification and supplies its test/build command. The runtime validates evidence freshness and required artifacts.
- Decision owner: The producing agent chooses the operational check; deterministic gates enforce its recorded result.
- Supporting / enforcement mechanisms: Workspace and artifact fingerprinting, test command execution, and read-only subtask tools.
- Closure path: Failed or stale evidence causes the completion tool to reject the claim and return to the same root loop.
- Boundary reachability: The standard agent tools expose verification, completion and optional generic helper tasks.
- Why this is / is not agent-owned: This is first-party verification of actual artifacts, with no separate actor mandated to examine and judge completion evidence. The generic read-only helper may review a file but has no audit-specific authority or correction binding.
- Evidence: [server.mjs](https://github.com/AranAragan/kvalah/blob/e7b022d439a403c48d03b9f5aaa4351207046250/server.mjs#L217-L236), [server.mjs](https://github.com/AranAragan/kvalah/blob/e7b022d439a403c48d03b9f5aaa4351207046250/server.mjs#L371-L397), [workflow.mjs](https://github.com/AranAragan/kvalah/blob/e7b022d439a403c48d03b9f5aaa4351207046250/workflow.mjs#L180-L204), [subagent.mjs](https://github.com/AranAragan/kvalah/blob/e7b022d439a403c48d03b9f5aaa4351207046250/subagent.mjs#L20-L43)
- Basis: structural
- Confidence: medium
- Caveats: The positive evidence gate matters operationally even though it belongs to the production workflow.

### Absence scope

- Surfaces inspected: Verification and finish calls, source and artifact hash gating, and independent helper modes.
- Plausible first-party paths checked: Checked if a separate reviewer is required or if helper findings determine corrective work or the completion gate.
- Why no material first-party path remains: The same root requests verification, interprets observations and asks to finish. Optional helper reports have no audit-specific integration with the gate.

## S4 — Outside-and-then intelligence

- State: P
- Function: Prospective expansion of available coding-agent inference through device memory pooling.
- Disturbance / variety regulated: A model required for later work may not fit on the current machine. Paired workers and links differ in capacity and readiness.
- Decisive decision or feedback right: Select a model, local and remote devices and context, examine pool health, then choose whether the agent should use the running option.
- Decision owner: The desktop operator controls participating devices and the inference backend used by later coding turns.
- Supporting / enforcement mechanisms: Device probes, model discovery, capacity and link feedback, pool launch and saved backend selection.
- Closure path: Use for the agent persists the pooled provider for subsequent coding turns; stopping the pool restores the previous provider.
- Boundary reachability: The shipped desktop exposes the device setup and memory pool start, status and adoption endpoints.
- Why this is / is not agent-owned: A parent evaluates whether a changed device/model combination enables later tasks and explicitly adopts it. Runtime probes and process startup support that decision.
- Evidence: [README.md](https://github.com/AranAragan/kvalah/blob/e7b022d439a403c48d03b9f5aaa4351207046250/README.md#L140-L186), [devices.mjs](https://github.com/AranAragan/kvalah/blob/e7b022d439a403c48d03b9f5aaa4351207046250/devices.mjs#L369-L421), [devices.mjs](https://github.com/AranAragan/kvalah/blob/e7b022d439a403c48d03b9f5aaa4351207046250/devices.mjs#L550-L584), [server.mjs](https://github.com/AranAragan/kvalah/blob/e7b022d439a403c48d03b9f5aaa4351207046250/server.mjs#L668-L678), [server.mjs](https://github.com/AranAragan/kvalah/blob/e7b022d439a403c48d03b9f5aaa4351207046250/server.mjs#L463-L470)
- Basis: structural
- Confidence: medium
- Caveats: This is the supported human-led pool path. The training export is a distinct capability without an evidenced automatic adoption path.
- External distinction: Availability, GPU capacity and link quality of paired machines and readiness of an external local model runtime.
- Future / prospective distinction: Whether later agent sessions can use a model that exceeds standalone host memory.
- Adaptation option generated: An alternate working inference topology with selected devices, model and context, tested for readiness by the native pool controls.
- Path back into current capability / S3: The operator adopts the healthy pool and the server persists its endpoint and context for later coding turns. The stop callback restores the prior backend.

## S5 — Policy and identity

- State: —
- Function: Ultimate authority over the identity and policies of the active desktop-agent system.
- Disturbance / variety regulated: Workspace and security constraints can conflict with a requested local effect.
- Decisive decision or feedback right: The operator chooses settings and can grant scoped access and command effects.
- Decision owner: The desktop operator owns settings and approval; the runtime enforces permission rules.
- Supporting / enforcement mechanisms: Settings validation, canonical-path checks, command policy and per-request approvals.
- Closure path: Validated settings are persisted; a returned approval enables or declines the requested action.
- Boundary reachability: First-party settings and approvals reach the running application.
- Why this is / is not agent-owned: The supplied controls apply selected policy or local permission exceptions. There is no explicit identity-level conflict sent for an ultimate binding decision in the operating loop.
- Evidence: [server.mjs](https://github.com/AranAragan/kvalah/blob/e7b022d439a403c48d03b9f5aaa4351207046250/server.mjs#L705-L721), [server.mjs](https://github.com/AranAragan/kvalah/blob/e7b022d439a403c48d03b9f5aaa4351207046250/server.mjs#L314-L335), [permissions.mjs](https://github.com/AranAragan/kvalah/blob/e7b022d439a403c48d03b9f5aaa4351207046250/permissions.mjs#L19-L35), [command-policy.mjs](https://github.com/AranAragan/kvalah/blob/e7b022d439a403c48d03b9f5aaa4351207046250/command-policy.mjs#L41-L61)
- Basis: structural
- Confidence: medium
- Caveats: Release governance and Compute feature administration have their own scope.

### Absence scope

- Surfaces inspected: Operator settings, per-project access, command approval rules and task status.
- Plausible first-party paths checked: Checked whether an identity- or ultimate-policy matter reaches a legitimate actor and returns as a binding operational change.
- Why no material first-party path remains: The shipped decision return is a scoped approval or direct settings application, with no evidenced identity-level adjudication loop.

## Recursion

Helper tasks can close their own read/search loops, but the root chat owns task intent and project mutation. A paired inference process and pooled model layer primarily provide service capacity for the assessed recursion.

## Variety and escalation

Protocol repair, bounded retries, scoped approvals and guarded completion absorb task-level disturbance. Local contention is managed by slot leasing. Pool readiness and failure are visible through native device controls.

## Evidence gaps

Pinned source and operating documentation were inspected. No external model call, paired device, LLM run, Compute training or GPU pool was exercised.
