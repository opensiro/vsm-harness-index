---
harness_id: harness-2kfi
project_name: Harness (2kfi)
repository: https://github.com/2kfi/harness
review_ref: 14f08a2332b45fe25a64fc872dd2b94d61f975ee
reviewed_at: 2026-12-12
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: —
autonomy_s3: —
autonomy_s3_star: —
autonomy_s4: P
autonomy_s5: —
---
# Harness (2kfi)

## Review boundary

- System in focus: One Harness installation and its Worker, CLI and local state, including the supported local operator's evolution workflow.
- Purpose and identity: Run tool-using tasks on small or larger OpenAI-compatible language models with durable local context, curated knowledge and bounded tool access.
- Relevant environment: User tasks, model provider, local workspace and reference material, optional external MCP services and optional operator-owned Server.
- Standard-distribution boundary: The npm/standalone CLI and Worker. Consider the optional first-party Go Server only where its path reaches Worker operation at this revision.
- Credited operating / distribution surfaces: Worker task API, direct CLI modes, AgentRuntime, built-in tools, context and durable state, documented CLI evolution commands.
- Adjacent first-party surfaces excluded from ownership: Release and contributor tooling, static examples and tests, and the optional Server's administration claims where no production Worker reconciliation path is supplied.
- First-party operating / deployment modes considered: Worker-connected client, direct local task and evolution commands, optional Server deployment with a transport interface.
- Recursion level: One local Harness home, excluding the user's wider organization and external model provider.
- Reviewed revision: 14f08a2332b45fe25a64fc872dd2b94d61f975ee
- Observation date: 2026-12-12
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The installable CLI and headless Worker share local initialization and the task stack. The Worker accepts task runs, binds them to a session, calls the runtime and records events and terminal results. The runtime rebuilds model context from durable state and selected skills, and dispatches model-requested tools through a visible registry. The optional Go Server owns enrollment and desired-state administration, while the shipped Worker run entry has no built-in Server reconciliation loop. [package.json:7-23](https://github.com/2kfi/harness/blob/14f08a2332b45fe25a64fc872dd2b94d61f975ee/package.json#L7-L23) [src/worker/index.ts:6-22](https://github.com/2kfi/harness/blob/14f08a2332b45fe25a64fc872dd2b94d61f975ee/src/worker/index.ts#L6-L22) [src/worker/service.ts:125-164](https://github.com/2kfi/harness/blob/14f08a2332b45fe25a64fc872dd2b94d61f975ee/src/worker/service.ts#L125-L164) [src/agent/runtime.ts:46-74](https://github.com/2kfi/harness/blob/14f08a2332b45fe25a64fc872dd2b94d61f975ee/src/agent/runtime.ts#L46-L74) [docs/ARCHITECTURE.md:70-81](https://github.com/2kfi/harness/blob/14f08a2332b45fe25a64fc872dd2b94d61f975ee/docs/ARCHITECTURE.md#L70-L81)

## Operational model

A task session is the operational cell. The user supplies the assignment and deployment configuration. The model decides task actions through the runtime. In Worker mode the API enforces admission, lifetime and access constraints. A local operator can separately decide whether to adopt a reviewed change to the instructions used for later tasks. [src/agent/runtime.ts:80-145](https://github.com/2kfi/harness/blob/14f08a2332b45fe25a64fc872dd2b94d61f975ee/src/agent/runtime.ts#L80-L145) [src/worker/service.ts:85-108](https://github.com/2kfi/harness/blob/14f08a2332b45fe25a64fc872dd2b94d61f975ee/src/worker/service.ts#L85-L108) [src/cli/main.ts:251-267](https://github.com/2kfi/harness/blob/14f08a2332b45fe25a64fc872dd2b94d61f975ee/src/cli/main.ts#L251-L267)

## S1 — Operations

- State: A
- Function: Complete a submitted knowledge, coding or workspace task through contextual model reasoning and supported tools.
- Disturbance / variety regulated: Task-specific facts, workspace state, tool failures and provider response format.
- Decisive decision or feedback right: Choose the next permitted tool and arguments or return the task answer.
- Decision owner: The task model in the supplied runtime loop.
- Supporting / enforcement mechanisms: Worker and session persistence, local retrieval and skills, bounded tool rounds and runtime tool registry.
- Closure path: The runtime executes the chosen call, inserts the output or failure into the conversation and persists it. The model can then act again or conclude. In Worker mode the result is persisted and the client receives terminal events.
- Why this is / is not agent-owned: The first-party runtime executes the model's task-specific selections without an operator having to choose each action.
- Boundary reachability: The documented Worker executable enters the native run service. Its default factory creates AgentRuntime. The local CLI also exposes the same loop.
- Evidence: [src/worker/index.ts:16-22](https://github.com/2kfi/harness/blob/14f08a2332b45fe25a64fc872dd2b94d61f975ee/src/worker/index.ts#L16-L22) [src/worker/service.ts:73-83](https://github.com/2kfi/harness/blob/14f08a2332b45fe25a64fc872dd2b94d61f975ee/src/worker/service.ts#L73-L83) [src/worker/service.ts:125-164](https://github.com/2kfi/harness/blob/14f08a2332b45fe25a64fc872dd2b94d61f975ee/src/worker/service.ts#L125-L164) [src/cli/main.ts:192-199](https://github.com/2kfi/harness/blob/14f08a2332b45fe25a64fc872dd2b94d61f975ee/src/cli/main.ts#L192-L199) [src/agent/runtime.ts:80-145](https://github.com/2kfi/harness/blob/14f08a2332b45fe25a64fc872dd2b94d61f975ee/src/agent/runtime.ts#L80-L145) [src/agent/tools.ts:17-34](https://github.com/2kfi/harness/blob/14f08a2332b45fe25a64fc872dd2b94d61f975ee/src/agent/tools.ts#L17-L34) [src/agent/tools.ts:49-73](https://github.com/2kfi/harness/blob/14f08a2332b45fe25a64fc872dd2b94d61f975ee/src/agent/tools.ts#L49-L73)
- Basis: structural
- Confidence: high
- Caveats: Model-dependent effectiveness and configured optional tools were not exercised.

## S2 — Coordination

- State: —
- Function: Inter-unit coordination of operational sessions at one Worker.
- Disturbance / variety regulated: Concurrent sessions can consume the same Worker capacity or workspace resources.
- Decisive decision or feedback right: Resolve incompatible commitments or coordinate changes in subsequent work between affected sessions.
- Decision owner: No function-specific owner established.
- Supporting / enforcement mechanisms: Per-credential and total admission ceilings, per-run session binding, shared workspace configuration and optional group/project assignment.
- Closure path: An over-limit request receives a retryable admission error. Admitted runs get separate execution state. The Worker does not reconcile their workspace changes or return a coordination decision across affected sessions.
- Why this is / is not agent-owned: The task model sees its own task history and tool feedback. The fixed admission limits do not establish an inter-session decision relation.
- Evidence: [src/worker/service.ts:85-108](https://github.com/2kfi/harness/blob/14f08a2332b45fe25a64fc872dd2b94d61f975ee/src/worker/service.ts#L85-L108) [src/worker/service.ts:376-436](https://github.com/2kfi/harness/blob/14f08a2332b45fe25a64fc872dd2b94d61f975ee/src/worker/service.ts#L376-L436) [src/agent/runtime.ts:46-62](https://github.com/2kfi/harness/blob/14f08a2332b45fe25a64fc872dd2b94d61f975ee/src/agent/runtime.ts#L46-L62) [docs/ARCHITECTURE.md:70-81](https://github.com/2kfi/harness/blob/14f08a2332b45fe25a64fc872dd2b94d61f975ee/docs/ARCHITECTURE.md#L70-L81)
- Basis: structural
- Confidence: high
- Caveats: A separate orchestrator acting as a Worker client is outside the assessed installation.

### Absence scope

- Surfaces inspected: Worker admission and run dispatch, context and workspace tools, optional Server assignment boundary.
- Plausible first-party paths checked: Cross-run capacity contention, shared artifacts and Server group/project routing.
- Why no material first-party path remains: The fixed quota rejects a submission locally. Workspace reads and writes are ordinary task tools. Server assignment is not a shipped round trip for coordinating Worker task sessions.

## S3 — Inside-and-now control

- State: —
- Function: Current whole-installation supervision of operational commitments and resource use.
- Disturbance / variety regulated: Active task load, timeouts, unresponsive runs and operator changes.
- Decisive decision or feedback right: Inspect current operating commitments across the installation, decide a system-level reprioritization or resource intervention and return it to operations.
- Decision owner: No such closure established. An authorized client can select an individual run to cancel. Deployment owners configure Worker controls.
- Supporting / enforcement mechanisms: Worker admission limits, terminal events, deadline handling, cancellation and scoped admin credentials. The optional Server stores desired and reported state.
- Closure path: Cancellation reaches and stops the given run. The Server transport helper exchanges desired and actual state, leaving application to a separately composed caller.
- Why this is / is not agent-owned: Neither the task model nor the Worker loop selects a whole-installation corrective decision. The shipped operational interfaces provide run-local intervention rather than a cross-commitment control loop.
- Evidence: [src/cli/main.ts:108-145](https://github.com/2kfi/harness/blob/14f08a2332b45fe25a64fc872dd2b94d61f975ee/src/cli/main.ts#L108-L145) [src/cli/main.ts:148-171](https://github.com/2kfi/harness/blob/14f08a2332b45fe25a64fc872dd2b94d61f975ee/src/cli/main.ts#L148-L171) [src/worker/service.ts:85-108](https://github.com/2kfi/harness/blob/14f08a2332b45fe25a64fc872dd2b94d61f975ee/src/worker/service.ts#L85-L108) [src/worker/service.ts:125-183](https://github.com/2kfi/harness/blob/14f08a2332b45fe25a64fc872dd2b94d61f975ee/src/worker/service.ts#L125-L183) [src/worker/service.ts:445-481](https://github.com/2kfi/harness/blob/14f08a2332b45fe25a64fc872dd2b94d61f975ee/src/worker/service.ts#L445-L481) [src/worker/control-plane.ts:150-171](https://github.com/2kfi/harness/blob/14f08a2332b45fe25a64fc872dd2b94d61f975ee/src/worker/control-plane.ts#L150-L171) [docs/ARCHITECTURE.md:70-81](https://github.com/2kfi/harness/blob/14f08a2332b45fe25a64fc872dd2b94d61f975ee/docs/ARCHITECTURE.md#L70-L81)
- Basis: structural
- Confidence: high
- Caveats: Operators can inspect known runs and act on them. No whole-system current-control UI or native Worker reconciliation loop was credited.

### Absence scope

- Surfaces inspected: Worker dispatch and cancellation, local status and credential administration, optional Server worker administration, transport and handoff.
- Plausible first-party paths checked: Whole-Worker commitments, administrator recovery across runs and Server-to-Worker desired-state return.
- Why no material first-party path remains: Status and current run receipts are projections. The local control action targets a specified run. The Server-to-Worker consumer and application loop are outside the shipped Worker entry.

## S3* — Complementary audit

- State: —
- Function: Independently challenge operational reports against underlying work and return a finding into current control.
- Disturbance / variety regulated: An incorrectly reported task result or inaccurate ordinary operational records.
- Decisive decision or feedback right: Judge the actual work through an independent acquisition path and route corrective findings.
- Decision owner: No dedicated operational auditor established.
- Supporting / enforcement mechanisms: Persisted Worker run events, local operator knowledge review and model-comparative instruction probes.
- Closure path: Worker events are ordinary telemetry. Knowledge promotion changes curated references. Probe judgments inform a proposed instructional change for future work.
- Why this is / is not agent-owned: The comparison model receives the outputs of a separate prompt experiment, without independent examination of the actual completed task and a current-control audit response.
- Evidence: [src/worker/service.ts:145-177](https://github.com/2kfi/harness/blob/14f08a2332b45fe25a64fc872dd2b94d61f975ee/src/worker/service.ts#L145-L177) [src/worker/service.ts:445-463](https://github.com/2kfi/harness/blob/14f08a2332b45fe25a64fc872dd2b94d61f975ee/src/worker/service.ts#L445-L463) [src/knowledge/proposals.ts:23-44](https://github.com/2kfi/harness/blob/14f08a2332b45fe25a64fc872dd2b94d61f975ee/src/knowledge/proposals.ts#L23-L44) [src/evolution/engine.ts:39-76](https://github.com/2kfi/harness/blob/14f08a2332b45fe25a64fc872dd2b94d61f975ee/src/evolution/engine.ts#L39-L76) [server/internal/httpapi/server.go:92-117](https://github.com/2kfi/harness/blob/14f08a2332b45fe25a64fc872dd2b94d61f975ee/server/internal/httpapi/server.go#L92-L117)
- Basis: structural
- Confidence: high
- Caveats: Logs are inspectable. No independent operational audit was performed for this assessment.

### Absence scope

- Surfaces inspected: Worker events and transcripts, Server administration audit endpoint, knowledge promotion and evolution-probe routes.
- Plausible first-party paths checked: Administrator reads, audit receipts, model judging and intervention on independently verified findings.
- Why no material first-party path remains: These paths expose routine records or evaluate prospective prompts. No shipped path couples independent operational inspection and a verdict to current corrective control.

## S4 — Outside-and-then intelligence

- State: P
- Function: Adapt future task capability by evaluating reusable instructions against a task from the operating environment.
- Disturbance / variety regulated: Existing instructions underperform on a task or may perform poorly on a prospective task class.
- Decisive decision or feedback right: Decide which reviewed lesson becomes part of active Harness instructions.
- Decision owner: The local Harness operator who selects the probe task, inspects its report and explicitly adopts the candidate. The model proposes, compares and composes.
- Supporting / enforcement mechanisms: Stored task evidence, baseline and variant prompts, model comparison, review-ready report and active-harness state.
- External distinction: A task supplied by the operator represents demand from the installation's working environment. Recent tool observations may inform the hypothesis.
- Future / prospective distinction: The baseline/variant probe compares how candidate instructions could shape subsequent tasks before those instructions become active.
- Adaptation option generated: One reusable instructional lesson for the current model and harness setup.
- Path back into current capability / S3: Adoption writes the lesson into local active state. Later AgentRuntime context builds read it before the provider's next task decisions.
- Closure path: The CLI returns the candidate and evidence to the operator. Explicit adoption writes the reviewed lesson to active-harness.json. Subsequent task context reads and applies the adopted content within the input budget.
- Why this is / is not agent-owned: The agent-supplied steps create a candidate. The operational change depends on an operator invoking adoption for a selected ready-for-review candidate.
- Boundary reachability: Both commands are on the shipped CLI. The same local state is read by the standard task runtime.
- Evidence: [src/cli/main.ts:63-69](https://github.com/2kfi/harness/blob/14f08a2332b45fe25a64fc872dd2b94d61f975ee/src/cli/main.ts#L63-L69) [src/cli/main.ts:251-267](https://github.com/2kfi/harness/blob/14f08a2332b45fe25a64fc872dd2b94d61f975ee/src/cli/main.ts#L251-L267) [src/evolution/engine.ts:15-35](https://github.com/2kfi/harness/blob/14f08a2332b45fe25a64fc872dd2b94d61f975ee/src/evolution/engine.ts#L15-L35) [src/evolution/engine.ts:39-91](https://github.com/2kfi/harness/blob/14f08a2332b45fe25a64fc872dd2b94d61f975ee/src/evolution/engine.ts#L39-L91) [src/context/manager.ts:83-105](https://github.com/2kfi/harness/blob/14f08a2332b45fe25a64fc872dd2b94d61f975ee/src/context/manager.ts#L83-L105) [src/context/manager.ts:170-175](https://github.com/2kfi/harness/blob/14f08a2332b45fe25a64fc872dd2b94d61f975ee/src/context/manager.ts#L170-L175) [src/agent/runtime.ts:46-62](https://github.com/2kfi/harness/blob/14f08a2332b45fe25a64fc872dd2b94d61f975ee/src/agent/runtime.ts#L46-L62)
- Basis: structural
- Confidence: high
- Caveats: The comparative probe uses model judgments on prompt responses. It provides limited evidence about broad expected improvement and the review does not certify performance.

## S5 — Policy and identity

- State: —
- Function: Set and resolve the installation's ultimate operating mandate and identity.
- Disturbance / variety regulated: Potential conflicts between the Harness purpose, task demand and authority constraints.
- Decisive decision or feedback right: Resolve such a conflict at the legitimate parent or internal policy level and return the governing decision into runtime.
- Decision owner: The operator sets local permissions and config at deployment. No first-party process adjudicates identity or ultimate-policy matters at runtime.
- Supporting / enforcement mechanisms: Core prompt, tools allowed by configuration, scoped Worker credentials and optional Server desired policy revision.
- Closure path: Worker constraints enforce deployment choices. Evolution adopts task-process improvements. Neither implements an identity/policy decision loop.
- Why this is / is not agent-owned: The model is subject to operational policy and can propose instructions. It has no decisive authority over the installation's governing purpose.
- Evidence: [src/cli/main.ts:102-131](https://github.com/2kfi/harness/blob/14f08a2332b45fe25a64fc872dd2b94d61f975ee/src/cli/main.ts#L102-L131) [src/agent/runtime.ts:46-62](https://github.com/2kfi/harness/blob/14f08a2332b45fe25a64fc872dd2b94d61f975ee/src/agent/runtime.ts#L46-L62) [src/agent/tools.ts:68-75](https://github.com/2kfi/harness/blob/14f08a2332b45fe25a64fc872dd2b94d61f975ee/src/agent/tools.ts#L68-L75) [src/evolution/engine.ts:15-35](https://github.com/2kfi/harness/blob/14f08a2332b45fe25a64fc872dd2b94d61f975ee/src/evolution/engine.ts#L15-L35) [src/worker/control-plane.ts:56-78](https://github.com/2kfi/harness/blob/14f08a2332b45fe25a64fc872dd2b94d61f975ee/src/worker/control-plane.ts#L56-L78) [docs/ARCHITECTURE.md:70-81](https://github.com/2kfi/harness/blob/14f08a2332b45fe25a64fc872dd2b94d61f975ee/docs/ARCHITECTURE.md#L70-L81)
- Basis: structural
- Confidence: high
- Caveats: This finding concerns a shipped operating mechanism at the declared recursion.

### Absence scope

- Surfaces inspected: Core context, deployed tool/credential controls, instruction adoption and optional Server policy distribution.
- Plausible first-party paths checked: Local operator configuration, adoption as a potential policy change and Server desired policy as potential parent governance.
- Why no material first-party path remains: Configuration supplies fixed constraints. Adoption alters reusable task instructions. The optional policy response has no native Worker application and no mechanism for deciding matters of organizational identity.

## Distributed OSS parent arrangement

The operator as parent is local to the installation and owns the adoption decision. The source project and its OSS maintainers are outside that operating recursion.

## Self-hosted and non-human modes

Local self-hosting exposes task execution and operator-directed adaptation. Optional Server administration is an adjacent deployment path whose desired-state synchronization does not close fleet control at this pin.

## Recursion

The assessed installation contains operational task sessions. The model endpoint and Server are external dependencies or adjacent components at this boundary. No larger project organization is inferred.

## Variety and escalation

The loop uses local references, model tool selection and MCP integration for task variety. Admission, deadlines, cancellation and terminal events constrain runtime disruption. Review-ready instruction candidates reach the local operator through the separate CLI workflow.

## Evidence gaps

This is static review at the reported pin. The shipped transport abstraction and its tests do not establish an operational fleet reconciliation deployment. No live model call, worker fleet experiment or separate independent audit was run.
