---
harness_id: gents
project_name: Gents
repository: https://github.com/gents-ai/gents
review_ref: 47070b580b22e79750ebeded0ef8ef05b2e74dd7
reviewed_at: 2026-11-30
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: C
autonomy_s3: P
autonomy_s3_star: —
autonomy_s4: P
autonomy_s5: —
---

# Gents

## Review boundary

- System in focus: One operated Gents node, its configured agents, their attached job/workflow runtime and the shipped local operator interfaces.
- Purpose and identity: Run persistent personal or application agents, with typed tools, durable jobs and operator-selected capability changes.
- Relevant environment: Local replicated store, installed desktop or CLI, model provider, app event documents, and the authenticated node operator.
- Standard-distribution boundary: Desktop and headless distributions, built-in inference/tool runtime, supported first-party core packs and shipped optimization CLI.
- Credited operating / distribution surfaces: Node model/tool turns, shipped Engineer and pack builder, document-trigger dispatch, dynamic workflow host and operator controls, and the supported optimization-to-live-config path.
- Adjacent first-party surfaces excluded from ownership: Repository CI and test fixtures, the separate private review demo application, vendor/device internals, and custom third-party packs as sources of ownership.
- First-party operating / deployment modes considered: Model-backed local node, opt-in core pack modes, authorized interactive workflow controls, and operator-run configuration optimization.
- Recursion level: One owned node with configured operational agents and bounded nested workflows. Pack builder coordination is scoped to a constructed app on the node.
- Reviewed revision: 47070b580b22e79750ebeded0ef8ef05b2e74dd7
- Observation date: 2026-11-30
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The runtime tracks agent requests, sessions and tools as durable documents. Model turns call selected tools and consume their returned results. The node optionally loads its own core packs and admits event-driven tasks and background dynamic workflows. Desktop views expose current job and child state. The CLI can run paired pack-configuration trials and promote retained text into the live configuration.

[README.md](https://github.com/gents-ai/gents/blob/47070b580b22e79750ebeded0ef8ef05b2e74dd7/README.md#L3-L11) · [crates/gents/src/runtime/agent/daemon/inference.rs](https://github.com/gents-ai/gents/blob/47070b580b22e79750ebeded0ef8ef05b2e74dd7/crates/gents/src/runtime/agent/daemon/inference.rs#L395-L426) · [crates/gents-loop/src/loop_stream.rs](https://github.com/gents-ai/gents/blob/47070b580b22e79750ebeded0ef8ef05b2e74dd7/crates/gents-loop/src/loop_stream.rs#L1645-L1680) · [crates/gents-loop/src/loop_stream.rs](https://github.com/gents-ai/gents/blob/47070b580b22e79750ebeded0ef8ef05b2e74dd7/crates/gents-loop/src/loop_stream.rs#L1720-L1750) · [crates/gents-cli/src/commands/init/default_packs.rs](https://github.com/gents-ai/gents/blob/47070b580b22e79750ebeded0ef8ef05b2e74dd7/crates/gents-cli/src/commands/init/default_packs.rs#L137-L150) · [apps/gents-desktop/src/ui/screens/agent/WorkflowRuns.tsx](https://github.com/gents-ai/gents/blob/47070b580b22e79750ebeded0ef8ef05b2e74dd7/apps/gents-desktop/src/ui/screens/agent/WorkflowRuns.tsx#L27-L89) · [apps/gents-desktop/src/ui/screens/WorkflowRun.tsx](https://github.com/gents-ai/gents/blob/47070b580b22e79750ebeded0ef8ef05b2e74dd7/apps/gents-desktop/src/ui/screens/WorkflowRun.tsx#L99-L120) · [crates/gents-cli/src/cli/args/optimization.rs](https://github.com/gents-ai/gents/blob/47070b580b22e79750ebeded0ef8ef05b2e74dd7/crates/gents-cli/src/cli/args/optimization.rs#L13-L57)

## Operational model

A configured agent is an operational unit serving requests or tasks from its environment. A workflow can start separate child runs and receive their results. Installed first-party packs add app-construction roles. The operator can inspect and regulate live commitments and can adopt selected prospective configuration changes.

## S1 — Operations

- State: A
- Function: Serve user or event tasks with a first-party model/action/observation loop.
- Disturbance / variety regulated: Uncertain work state, tool outcomes, operator steering and completion obligations.
- Decisive decision or feedback right: Choose tools and next model actions in response to actual outcomes from the running task.
- Decision owner: The configured model in the node's Agent loop.
- Supporting / enforcement mechanisms: Node request claim, provider binding, scoped tool dispatcher, replicated state, interrupts and limits.
- Closure path: The loop threads tool outputs back into the next model request and persists the resulting outputs and request state.
- Boundary reachability: The shipped node daemon wires configured inference, tools and hooks into the first-party loop. Desktop and headless operation reach the same node.
- Why this is / is not agent-owned: The model supplies task decisions and final content. The daemon's persistence, authorization and retry machinery supports execution.
- Evidence: [README.md](https://github.com/gents-ai/gents/blob/47070b580b22e79750ebeded0ef8ef05b2e74dd7/README.md#L3-L11) · [crates/gents/src/runtime/agent/daemon/inference.rs](https://github.com/gents-ai/gents/blob/47070b580b22e79750ebeded0ef8ef05b2e74dd7/crates/gents/src/runtime/agent/daemon/inference.rs#L395-L426) · [crates/gents-loop/src/loop_stream.rs](https://github.com/gents-ai/gents/blob/47070b580b22e79750ebeded0ef8ef05b2e74dd7/crates/gents-loop/src/loop_stream.rs#L1645-L1680) · [crates/gents-loop/src/loop_stream.rs](https://github.com/gents-ai/gents/blob/47070b580b22e79750ebeded0ef8ef05b2e74dd7/crates/gents-loop/src/loop_stream.rs#L1720-L1750)
- Basis: structural
- Confidence: high
- Caveats: This is the model-backed mode. A deterministic callback plugin is a distinct optional operating path.

## S2 — Coordination

- State: C
- Function: Construct a shared turn-taking relation between application agents reacting to the same event.
- Disturbance / variety regulated: In a turn-based application, all player agents may react to one event and compete for the same next move or spend shared inference capacity on duplicate evaluation.
- Decisive decision or feedback right: Define one authoritative next-actor field and bind each agent's trigger to its matching value, with the next turn emitted as a document transition.
- Decision owner: The app constructor using the shipped Pack Builder workflow. The runtime enforces the composed relation.
- Supporting / enforcement mechanisms: Built-in Pack Builder automation skill, trigger filters, request materialization and event delivery state.
- Closure path: Each turn record changes which configured agent can receive the next operational request. The constructor verifies the expected fire count from the source event.
- Boundary reachability: Pack Builder is a first-party core pack. The named automation skill specifies a one-consumer relation, and the shipped node probes filters before dispatch.
- Why this is / is not agent-owned: The default node provides the function-specific recipe and enforcement. The app's agents, event data and next-actor rules must be composed before runtime selection exists.
- Evidence: [core-packs/pack_builder/README.md](https://github.com/gents-ai/gents/blob/47070b580b22e79750ebeded0ef8ef05b2e74dd7/core-packs/pack_builder/README.md#L1-L11) · [core-packs/pack_builder/skills/automate/SKILL.md](https://github.com/gents-ai/gents/blob/47070b580b22e79750ebeded0ef8ef05b2e74dd7/core-packs/pack_builder/skills/automate/SKILL.md#L3-L27) · [crates/gents-automation/src/triggers/engine/event_source.rs](https://github.com/gents-ai/gents/blob/47070b580b22e79750ebeded0ef8ef05b2e74dd7/crates/gents-automation/src/triggers/engine/event_source.rs#L1754-L1792) · [crates/gents-automation/src/triggers/engine/event_source.rs](https://github.com/gents-ai/gents/blob/47070b580b22e79750ebeded0ef8ef05b2e74dd7/crates/gents-automation/src/triggers/engine/event_source.rs#L1852-L1908) · [crates/gents-cli/src/commands/init/default_packs.rs](https://github.com/gents-ai/gents/blob/47070b580b22e79750ebeded0ef8ef05b2e74dd7/crates/gents-cli/src/commands/init/default_packs.rs#L137-L150)
- Basis: explicit and structural
- Confidence: moderate
- Caveats: The credited path is the app constructor mode. Generic workflow messages and scheduler limits are separate infrastructure.
- Distinct S1 units: Separate player agents in a constructed turn-taking app, each responsible for its own move.
- Inter-S1 disturbance: A shared move event can wake both players, causing duplicate reactions or conflicting moves for the same turn.
- Attenuating coordination relation: The first-party recipe makes the document choose the next eligible player and binds one specific filter to each player.
- Feedback into subsequent S1 behaviour: The state-bearing event matches only the selected player's trigger and supplies data to the agent's next task. The next event applies the next selection.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The recipe specifies exclusive event consumption to avoid rival reactions and requires observation of actual fire counts. A general queue or free-form worker script is not the credited basis.

## S3 — Inside-and-now control

- State: P
- Function: Regulate current background commitments at the operated node and job recursion.
- Disturbance / variety regulated: Running jobs can consume workers under a commitment that is obsolete, stalled or needs operator intervention.
- Decisive decision or feedback right: Inspect the current work and decide which job to pause or stop, terminating the affected child activity and changing its operative commitment.
- Decision owner: The authenticated node operator using the shipped workflow view or corresponding control route.
- Supporting / enforcement mechanisms: Current job list, phases and budget view, child status, authenticated bridge and durable job/controller settlement.
- Closure path: The operator's scoped action is sent to the owning runtime. Its control path interrupts the selected job's own live children and records the new settlement.
- Boundary reachability: The installed desktop provides the job projection and controls; the bridge sends the node-scoped action to the runtime that owns the job.
- Why this is / is not agent-owned: The operator chooses current interventions from the work view. Cancellation, task leases and job limits carry out or bound the decision.
- Evidence: [apps/gents-desktop/src/ui/screens/agent/WorkflowRuns.tsx](https://github.com/gents-ai/gents/blob/47070b580b22e79750ebeded0ef8ef05b2e74dd7/apps/gents-desktop/src/ui/screens/agent/WorkflowRuns.tsx#L27-L89) · [apps/gents-desktop/src/ui/screens/WorkflowRun.tsx](https://github.com/gents-ai/gents/blob/47070b580b22e79750ebeded0ef8ef05b2e74dd7/apps/gents-desktop/src/ui/screens/WorkflowRun.tsx#L99-L120) · [apps/gents-desktop/src/ui/screens/WorkflowRun.tsx](https://github.com/gents-ai/gents/blob/47070b580b22e79750ebeded0ef8ef05b2e74dd7/apps/gents-desktop/src/ui/screens/WorkflowRun.tsx#L145-L179) · [apps/gents-desktop/src/ui/screens/WorkflowRun.tsx](https://github.com/gents-ai/gents/blob/47070b580b22e79750ebeded0ef8ef05b2e74dd7/apps/gents-desktop/src/ui/screens/WorkflowRun.tsx#L210-L245) · [crates/gents-desktop-bridge/src/job_control.rs](https://github.com/gents-ai/gents/blob/47070b580b22e79750ebeded0ef8ef05b2e74dd7/crates/gents-desktop-bridge/src/job_control.rs#L9-L25) · [crates/gents-toolcalls/src/background/job/control.rs](https://github.com/gents-ai/gents/blob/47070b580b22e79750ebeded0ef8ef05b2e74dd7/crates/gents-toolcalls/src/background/job/control.rs#L1-L53)
- Basis: structural
- Confidence: high
- Caveats: Generic dynamic scripts can route and message child sessions. Their decisive current-control policy must be supplied for the specific workload.
- Whole-system current view: The workflow panel shows active jobs with states, phases and budgets. The selected job view shows its child agents, phases, usage and exception signals.
- Current-control decision scope: Choose which active commitment can continue, pause or be withdrawn at whole-job scope, with child requests affected and the settled state returned to the node.

## S3* — Complementary audit

- State: —
- Function: No packaged complementary corrective audit of actual node work was established at the operational boundary.
- Disturbance / variety regulated: A completed operational request can report success despite discrepant delivered effects.
- Decisive decision or feedback right: The inspected modes do not wire a separate claimant-independent artifact judgment and returned corrective disposition for live node operations.
- Decision owner: No evidenced owner for this function within the assessed shipped mode.
- Supporting / enforcement mechanisms: Action-specific access review, inspectable persisted job records, optional evals and a separate review demo.
- Closure path: The access reviewer authorizes a proposed action under supplied policy. Workflow result retrieval returns child output. The demonstration and controlled evals do not supply an installed live-operations corrective audit mode.
- Boundary reachability: The cited runtime and configuration surfaces are shipped.
- Why this is / is not agent-owned: The scope checks trace the material alternatives at the declared recursion.
- Evidence: [crates/gents/src/client_operations/manage/task.rs](https://github.com/gents-ai/gents/blob/47070b580b22e79750ebeded0ef8ef05b2e74dd7/crates/gents/src/client_operations/manage/task.rs#L40-L76) · [crates/gents/src/runtime/agent/daemon/title/review.rs](https://github.com/gents-ai/gents/blob/47070b580b22e79750ebeded0ef8ef05b2e74dd7/crates/gents/src/runtime/agent/daemon/title/review.rs#L208-L248) · [crates/gents-loop/src/tool_policy/access_review.rs](https://github.com/gents-ai/gents/blob/47070b580b22e79750ebeded0ef8ef05b2e74dd7/crates/gents-loop/src/tool_policy/access_review.rs#L95-L115) · [apps/review-demo/package.json](https://github.com/gents-ai/gents/blob/47070b580b22e79750ebeded0ef8ef05b2e74dd7/apps/review-demo/package.json#L1-L10) · [core-packs/dynamic_workflows/plugins/workflow/TOOL.md](https://github.com/gents-ai/gents/blob/47070b580b22e79750ebeded0ef8ef05b2e74dd7/core-packs/dynamic_workflows/plugins/workflow/TOOL.md#L10-L33)
- Basis: structural
- Confidence: moderate
- Caveats: The finding is bounded to the reviewed source and declared distribution.

### Absence scope

- Surfaces inspected: Desktop reviewer setup, active access review input and policy route, workflow output inspection and the private source demo; optimization is assessed separately as a prospective capability path.
- Plausible first-party paths checked: A claimant-independent review of actual artifacts or execution after an operational claim that can feed a corrective control action.
- Why no material first-party path remains: The access reviewer authorizes a proposed action under supplied policy. Workflow result retrieval returns child output. The demonstration and controlled evals do not supply an installed live-operations corrective audit mode.

## S4 — Outside-and-then intelligence

- State: P
- Function: Adopt a prospective change to live agent or task configuration after comparing a baseline with candidates.
- Disturbance / variety regulated: Differences across target task cases and operator-defined requirements can make the current prompt or task template a poor fit for future requests.
- Decisive decision or feedback right: Decide whether to promote the exact retained candidate after measured comparison and confirmatory cases, or retain the current configuration.
- Decision owner: The authenticated operator authorized to promote on the configured node.
- Supporting / enforcement mechanisms: Pack snapshot, external evaluation definition, proposer interface, paired trials and held-out confirmatory replay, digest and drift gates and transactional apply.
- Closure path: The selected digest is validated and the candidate text is committed into the live Context or Task target. The runtime reads the governed configuration for subsequent operations.
- Boundary reachability: The shipped CLI exposes optimization run, show and explicit digest promotion into the live node store.
- Why this is / is not agent-owned: A proposer can suggest revisions and evaluation can rule out inadmissible alternatives. The operator's deliberate promotion is required for live adoption.
- Evidence: [crates/gents-cli/src/cli/args/optimization.rs](https://github.com/gents-ai/gents/blob/47070b580b22e79750ebeded0ef8ef05b2e74dd7/crates/gents-cli/src/cli/args/optimization.rs#L13-L57) · [crates/gents-eval/src/optimization/driver.rs](https://github.com/gents-ai/gents/blob/47070b580b22e79750ebeded0ef8ef05b2e74dd7/crates/gents-eval/src/optimization/driver.rs#L1142-L1167) · [crates/gents-eval/src/optimization/driver.rs](https://github.com/gents-ai/gents/blob/47070b580b22e79750ebeded0ef8ef05b2e74dd7/crates/gents-eval/src/optimization/driver.rs#L1316-L1350) · [crates/gents-cli/src/commands/optimization/mod.rs](https://github.com/gents-ai/gents/blob/47070b580b22e79750ebeded0ef8ef05b2e74dd7/crates/gents-cli/src/commands/optimization/mod.rs#L434-L465) · [crates/gents-eval/src/optimization/promote.rs](https://github.com/gents-ai/gents/blob/47070b580b22e79750ebeded0ef8ef05b2e74dd7/crates/gents-eval/src/optimization/promote.rs#L193-L220) · [crates/gents-eval/src/optimization/promote.rs](https://github.com/gents-ai/gents/blob/47070b580b22e79750ebeded0ef8ef05b2e74dd7/crates/gents-eval/src/optimization/promote.rs#L242-L275)
- Basis: structural
- Confidence: high
- Caveats: Scope is the compound configuration-optimization mode. Simple schedules and saved workflow reuse alone do not establish the grade.
- External distinction: An evaluation definition supplies the task case and seed environment against which a subject pack is measured, independently of the active prompt's own claims.
- Future / prospective distinction: Expected behavior and expense of future request execution under changed prompt or task-template text, tested against baseline and held-out variation.
- Adaptation option generated: A bounded candidate prompt or task-template checkpoint that survives structural and confirmatory gates.
- Path back into current capability / S3: The authenticated operator promotes the exact retained digest. The applied desired-state transaction verifies live target identity and writes the configuration that governs subsequent requests.

## S5 — Policy and identity

- State: —
- Function: No distinct constitutive-purpose or ultimate-authority resolution loop was established at the operated node boundary.
- Disturbance / variety regulated: A conflict over the node's purpose or final decision authority could exceed a document grant or action permission.
- Decisive decision or feedback right: The supplied security and configuration controls apply a defined authority model without a shipped process that settles an identity-level dispute and binds a returned decision.
- Decision owner: No evidenced owner for this function within the assessed shipped mode.
- Supporting / enforcement mechanisms: Node identity, document ownership, per-record grants, pack consent and operator tool settings.
- Closure path: The first-party paths configure or enforce delegated access, workload and capability terms within the existing owner/identity framework. They do not stage and adjudicate a distinct identity-level matter.
- Boundary reachability: The cited runtime and configuration surfaces are shipped.
- Why this is / is not agent-owned: The scope checks trace the material alternatives at the declared recursion.
- Evidence: [core-packs/pack_builder/skills/control_access/SKILL.md](https://github.com/gents-ai/gents/blob/47070b580b22e79750ebeded0ef8ef05b2e74dd7/core-packs/pack_builder/skills/control_access/SKILL.md#L1-L16) · [core-packs/dynamic_workflows/README.md](https://github.com/gents-ai/gents/blob/47070b580b22e79750ebeded0ef8ef05b2e74dd7/core-packs/dynamic_workflows/README.md#L16-L47) · [crates/gents-cli/src/commands/init/default_packs.rs](https://github.com/gents-ai/gents/blob/47070b580b22e79750ebeded0ef8ef05b2e74dd7/crates/gents-cli/src/commands/init/default_packs.rs#L137-L150) · [crates/gents-loop/src/tool_policy/access_review.rs](https://github.com/gents-ai/gents/blob/47070b580b22e79750ebeded0ef8ef05b2e74dd7/crates/gents-loop/src/tool_policy/access_review.rs#L95-L115)
- Basis: structural
- Confidence: moderate
- Caveats: The finding is bounded to the reviewed source and declared distribution.

### Absence scope

- Surfaces inspected: Default authority wiring, pack enablement and tool policy, operator document permissions, scope and access review.
- Plausible first-party paths checked: A purpose or ultimate-policy matter reaching legitimate authority and returning as a binding constitutive rule, beyond normal capability or access control.
- Why no material first-party path remains: The first-party paths configure or enforce delegated access, workload and capability terms within the existing owner/identity framework. They do not stage and adjudicate a distinct identity-level matter.

## Recursion

The assessed node includes configured operational agents and nested jobs. Constructed applications may run their own S1 agents and event coordination. The operator's intervention is credited at the node's current job-management boundary.

## Variety and escalation

The model absorbs uncertainty in individual tasks. Trigger filters and runtime ceilings bound event and execution load. Current exceptions reach the operator through job status, exposed questions and settlement state.

## Evidence gaps

Pinned source inspection only. No installed desktop, model-backed workflow, optimization experiment or secondary semantic review was executed. The separate review demonstration does not contribute an autonomy state to this scope.
