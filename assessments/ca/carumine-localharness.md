---
harness_id: carumine-localharness
project_name: LocalHarness
repository: https://github.com/carumine/localharness
review_ref: dae93ff8433035df58598b1a793aa4be2fdf72e0
reviewed_at: 2026-11-28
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

# LocalHarness

## Review boundary

- System in focus: One carumine LocalHarness workspace session, including supported worker and consultation profiles.
- Purpose and identity: Carry out model-directed workspace tasks with verified tool effects and portable session history.
- Relevant environment: Local workspace, operator, configured inference profiles, VS Code or terminal/web clients and native tool adapters.
- Standard-distribution boundary: TypeScript core, shared host and tools packages, and the supplied terminal, editor and web/desktop surfaces.
- Credited operating / distribution surfaces: First-party model/tool loop, outcome verification, optional profile workers and consultant, and CLI/editor profile replacement.
- Adjacent first-party surfaces excluded from ownership: Build/evaluation scripts and external inference services. The similarly named Python repository ahwurm/localharness is a distinct GitHub identity.
- First-party operating / deployment modes considered: CLI/headless, VS Code and local web-host sessions, with supported optional delegation and profile switching.
- Recursion level: One workspace chat and its bounded on-demand worker sessions.
- Reviewed revision: dae93ff8433035df58598b1a793aa4be2fdf72e0
- Observation date: 2026-11-28
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The host pairs a provider with the first-party turn orchestrator. The model requests actions, policy and tool adapters decide whether and how they run, and verified outcomes enter the provider history. A fresh worker can be called on an allowed profile, while the host can rebind an existing chat to another profile and replay its recorded context.

## Operational model

The primary S1 decides what work and tools are needed. Optional workers own bounded delegated operations through separate loops. The host can refuse unsafe effects or unverified outcomes. The operator owns choices to replace the active operational profile mid-work.

## S1 — Operations

- State: A
- Function: Model-directed investigation and editing in a workspace.
- Disturbance / variety regulated: Open-ended user tasks, changing workspace and tool failures.
- Decisive decision or feedback right: Choose actions and further work based on returned observations.
- Decision owner: The foreground operating agent, with bounded worker decisions in configured delegated runs.
- Supporting / enforcement mechanisms: Turn orchestration, native tool adapters, host-issued verification, policy and budget controls.
- Closure path: The provider receives the verified tool outcome and diagnostics through conversation history, then continues or finishes the task.
- Boundary reachability: The CLI enters runTurn and the worker implementation constructs the same TurnOrchestrator with its permitted tools.
- Why this is / is not agent-owned: The model chooses the actions. Deterministic verification can reject their success without becoming the actor making task choices.
- Evidence: [apps/cli/src/app.ts](https://github.com/carumine/localharness/blob/dae93ff8433035df58598b1a793aa4be2fdf72e0/apps/cli/src/app.ts#L1382-L1402), [packages/core/src/turn/toolCallPipeline.ts](https://github.com/carumine/localharness/blob/dae93ff8433035df58598b1a793aa4be2fdf72e0/packages/core/src/turn/toolCallPipeline.ts#L162-L178), [packages/core/src/turn/toolCallPipeline.ts](https://github.com/carumine/localharness/blob/dae93ff8433035df58598b1a793aa4be2fdf72e0/packages/core/src/turn/toolCallPipeline.ts#L214-L240), [packages/host/src/worker.ts](https://github.com/carumine/localharness/blob/dae93ff8433035df58598b1a793aa4be2fdf72e0/packages/host/src/worker.ts#L216-L260)
- Basis: Structural inspection of the frozen first-party source.
- Confidence: high
- Caveats: Specific tool effects require host admission and a valid postcondition.

## S2 — Coordination

- State: —
- Function: Inter-S1 conflict coordination.
- Disturbance / variety regulated: Overlapping workspace operations between a coding session and called workers.
- Decisive decision or feedback right: No function-specific decision right or return was identified.
- Decision owner: The primary agent sets task and worker mode. Each worker performs its own delegated task.
- Supporting / enforcement mechanisms: Read-only by default, shared-workspace delegation, policy restriction and ordered tool execution.
- Closure path: The awaited report enters the originating conversation as an ordinary tool result.
- Boundary reachability: Configured host tools expose first-party worker creation.
- Why this is / is not agent-owned: Configured worker restrictions contain tool effects. The supplied path uses synchronous delegation without a separate conflict-specific inter-agent decision or coordinated write reconciliation.
- Evidence: [packages/host/src/delegate.ts](https://github.com/carumine/localharness/blob/dae93ff8433035df58598b1a793aa4be2fdf72e0/packages/host/src/delegate.ts#L77-L115), [packages/host/src/delegate.ts](https://github.com/carumine/localharness/blob/dae93ff8433035df58598b1a793aa4be2fdf72e0/packages/host/src/delegate.ts#L151-L187), [packages/host/src/worker.ts](https://github.com/carumine/localharness/blob/dae93ff8433035df58598b1a793aa4be2fdf72e0/packages/host/src/worker.ts#L216-L257), [packages/core/src/turn/toolBatchCoordinator.ts](https://github.com/carumine/localharness/blob/dae93ff8433035df58598b1a793aa4be2fdf72e0/packages/core/src/turn/toolBatchCoordinator.ts#L45-L79)
- Basis: Structural inspection of the frozen first-party source.
- Confidence: medium
- Caveats: Normal sequential delegation and read-only restrictions are present.

### Absence scope

- Surfaces inspected: Worker scope, profile and mode, dispatch order, direct workspaces and report return.
- Plausible first-party paths checked: Parallel writable work with overlap reservation, negotiation, isolation or conflict-specific result handling.
- Why no material first-party path remains: The batch awaits each tool and nested worker in provider order. Files remain under ordinary workspace policy and the returned report has no dedicated inter-worker conflict handling.

## S3 — Inside-and-now control

- State: P
- Function: Reassign the current workspace dialogue to another model-and-permissions profile.
- Disturbance / variety regulated: The active endpoint, context or permissions can limit continuation of observed current work.
- Decisive decision or feedback right: Choose an available profile and move an already-active task history into its resource and policy boundary.
- Decision owner: The local session operator.
- Supporting / enforcement mechanisms: Profile catalog, readiness probe and status, operator command, transcript replay, and policy rebind.
- Closure path: Selecting the new profile rebuilds the orchestrator with the current transcript, resets session-level permission overrides and directs the next turn to the new endpoint.
- Boundary reachability: The CLI routes an explicit profile choice to switchProfile. The same chat is subsequently used by runTurn.
- Why this is / is not agent-owned: A human decides the resource and policy change. Host code validates inputs and applies it, without a model-driven migration choice.
- Evidence: [apps/cli/src/app.ts](https://github.com/carumine/localharness/blob/dae93ff8433035df58598b1a793aa4be2fdf72e0/apps/cli/src/app.ts#L822-L883), [apps/cli/src/app.ts](https://github.com/carumine/localharness/blob/dae93ff8433035df58598b1a793aa4be2fdf72e0/apps/cli/src/app.ts#L1352-L1359), [apps/cli/src/app.ts](https://github.com/carumine/localharness/blob/dae93ff8433035df58598b1a793aa4be2fdf72e0/apps/cli/src/app.ts#L1389-L1402), [ARCHITECTURE.md](https://github.com/carumine/localharness/blob/dae93ff8433035df58598b1a793aa4be2fdf72e0/ARCHITECTURE.md#L21-L36), [FEATURES.md](https://github.com/carumine/localharness/blob/dae93ff8433035df58598b1a793aa4be2fdf72e0/FEATURES.md#L377-L392)
- Basis: Structural inspection of the frozen first-party source.
- Confidence: medium
- Caveats: This is a between-turn workspace control mode. No portfolio-wide worker reassignment or autonomous profile choice was established.
- Whole-system current view: At the stated workspace recursion the operator can inspect the complete chat, current model/client status and session cost/stop output. No deployment-wide scope is assumed.
- Current-control decision scope: Replace the model endpoint and active profile permissions for the same current workload, then continue it through its existing chat and tool history.

## S3* — Complementary audit

- State: —
- Function: Complementary audit of an operating claim.
- Disturbance / variety regulated: A routine model or tool report may miss errors evident in raw files or diffs.
- Decisive decision or feedback right: No function-specific decision right or return was identified.
- Decision owner: The producer requests advice and interprets it. The editor operator decides whether to accept a verified mutation or undo it.
- Supporting / enforcement mechanisms: Verified tool pipeline, fresh read-only advice worker, per-edit diff and independent transcript validation interface.
- Closure path: Tool checks and advice enter ordinary conversation feedback. Editor decisions settle the individual mutation.
- Boundary reachability: Consultation and editing reviews are available in their documented profiles and frontends.
- Why this is / is not agent-owned: Separate consultants can inspect artifacts, but their installed job is discretionary advice on the producer's question. The shipped postcondition and editor reviews are ordinary operation and approval paths.
- Evidence: [packages/host/src/consultProfile.ts](https://github.com/carumine/localharness/blob/dae93ff8433035df58598b1a793aa4be2fdf72e0/packages/host/src/consultProfile.ts#L66-L86), [packages/host/src/consultProfile.ts](https://github.com/carumine/localharness/blob/dae93ff8433035df58598b1a793aa4be2fdf72e0/packages/host/src/consultProfile.ts#L112-L146), [packages/core/src/turn/toolCallPipeline.ts](https://github.com/carumine/localharness/blob/dae93ff8433035df58598b1a793aa4be2fdf72e0/packages/core/src/turn/toolCallPipeline.ts#L162-L178), [ARCHITECTURE.md](https://github.com/carumine/localharness/blob/dae93ff8433035df58598b1a793aa4be2fdf72e0/ARCHITECTURE.md#L179-L204)
- Basis: Structural inspection of the frozen first-party source.
- Confidence: medium
- Caveats: The raw evidence available to a consultant is material. Its packaged path does not exercise a dedicated audit responsibility.

### Absence scope

- Surfaces inspected: Tool verification, opt-in consultant and delegated second opinions, local editor review, and transcript validation.
- Plausible first-party paths checked: Complementary assessment of a specific producing-agent claim with a separately owned audit disposition returned to control.
- Why no material first-party path remains: The consultant is mounted for task advice with a diff, and generic delegation may be prompted to check anything. The installed editor reviews are part of the ordinary change-acceptance path. No separate claim-bound audit decision and corrective-control path was established.

## S4 — Outside-and-then intelligence

- State: —
- Function: Prospective change of operational capability.
- Disturbance / variety regulated: A provider or its future capabilities can change.
- Decisive decision or feedback right: No function-specific decision right or return was identified.
- Decision owner: The operator selects the present profile and the runtime applies preconfigured guards.
- Supporting / enforcement mechanisms: Runtime probes, profile switching, context window handling and optional project memory.
- Closure path: An explicitly selected endpoint continues the same chat. Context handoff supports later turns of the immediate task.
- Boundary reachability: The CLI and editor ship these operational support paths.
- Why this is / is not agent-owned: The reviewed profiles, context management and consultation advise or maintain the current operation. They supply no future-oriented option-building and adoption loop.
- Evidence: [apps/cli/src/app.ts](https://github.com/carumine/localharness/blob/dae93ff8433035df58598b1a793aa4be2fdf72e0/apps/cli/src/app.ts#L822-L883), [FEATURES.md](https://github.com/carumine/localharness/blob/dae93ff8433035df58598b1a793aa4be2fdf72e0/FEATURES.md#L377-L402), [packages/host/src/consultProfile.ts](https://github.com/carumine/localharness/blob/dae93ff8433035df58598b1a793aa4be2fdf72e0/packages/host/src/consultProfile.ts#L66-L86)
- Basis: Structural inspection of the frozen first-party source.
- Confidence: medium
- Caveats: Future performance may inform a human externally. That deliberation has no first-party return beyond the operational profile choice.

### Absence scope

- Surfaces inspected: Readiness diagnostics, reporter output, context handoff, profile/client switch and expert consultation.
- Plausible first-party paths checked: A supported workflow that models external or future changes, tests adaptation options and feeds a selected change into current capability.
- Why no material first-party path remains: Diagnostics describe present provider state and the user supplies the next profile. Advice and recovery concern the immediate task; they do not close prospective capability selection.

## S5 — Policy and identity

- State: —
- Function: Identity and ultimate policy.
- Disturbance / variety regulated: A conflict over governing purpose or ultimate authority would require a binding settlement.
- Decisive decision or feedback right: No function-specific decision right or return was identified.
- Decision owner: The local owner configures the governing profile and requests effects.
- Supporting / enforcement mechanisms: Configuration scope, permission profiles and workspace policy that can tighten those constraints.
- Closure path: Profile selection and policy configuration change subsequent tool admission.
- Boundary reachability: The native orchestrator binds tool policy for each session profile.
- Why this is / is not agent-owned: Profile and workspace layers apply preselected permissions and operational boundaries.
- Evidence: [FEATURES.md](https://github.com/carumine/localharness/blob/dae93ff8433035df58598b1a793aa4be2fdf72e0/FEATURES.md#L122-L142), [apps/cli/src/app.ts](https://github.com/carumine/localharness/blob/dae93ff8433035df58598b1a793aa4be2fdf72e0/apps/cli/src/app.ts#L822-L880), [packages/host/src/worker.ts](https://github.com/carumine/localharness/blob/dae93ff8433035df58598b1a793aa4be2fdf72e0/packages/host/src/worker.ts#L232-L256)
- Basis: Structural inspection of the frozen first-party source.
- Confidence: medium
- Caveats: Repository authorship and local deployment administration sit at separate organizational levels.

### Absence scope

- Surfaces inspected: Profile permission rebinding, layering of workspace constraints and tool verification.
- Plausible first-party paths checked: A dedicated identity or ultimate-policy issue and legitimate resolution path governing ongoing operation.
- Why no material first-party path remains: The shipped layers constrain effects and permit per-session control. They supply no purpose-level arbitration or escalation loop.

## Recursion

One continuing chat across a replacement operational profile. Optional isolated-context workers remain subordinate to the foreground workspace session.

## Variety and escalation

Verified outcomes, operator interruptions and provider readiness indications help absorb task and resource variation. Restrictions and cancellation reach configured worker sessions through the host.

## Evidence gaps

Static assessment at the frozen SHA. No live model, editor session or external consultant was run. GitHub ID 1475380006 distinguishes this upstream from the other canonical LocalHarness project ID 1247964551.
