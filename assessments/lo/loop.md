---
harness_id: loop
project_name: Loop
repository: https://github.com/JimmyDi/loop
review_ref: a260c6fad45dd6e718a34665ad795ff7e8727e63
reviewed_at: 2026-12-06
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: C
autonomy_s3: P
autonomy_s3_star: —
autonomy_s4: P
autonomy_s5: —
---

# Loop

## Review boundary

- System in focus: One local Loop Web or Desktop host with projects, interactive sessions and its owned scheduler.
- Purpose and identity: Run local repository and project tasks through a provider-agnostic coding loop.
- Relevant environment: Project workspaces, task inputs, model endpoints, available skill sources and the local operator.
- Standard-distribution boundary: Distributed Agent, Coding Agent and Web/desktop packages, shared session runtime, scheduler, and Skills manager.
- Credited operating / distribution surfaces: Native model/tool loop, project session registry, Automation controls, skill preview/install and local traces.
- Adjacent first-party surfaces excluded from ownership: Development workflows, external MCP and model internals, and independent CLI or Web hosts outside the scheduler's visibility.
- First-party operating / deployment modes considered: Interactive and scheduled sessions on the same host, with CLI/SDK exposing the relevant common runtime.
- Recursion level: One local host and scheduler, with a session as the nested task-execution unit.
- Reviewed revision: a260c6fad45dd6e718a34665ad795ff7e8727e63
- Observation date: 2026-12-06
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The low-level model loop executes model-selected tools and returns results through history. Coding Agent manages sessions and persistence. The Web host supplies a project registry to the scheduler and launches scheduled tasks as separate sessions. [README.md](https://github.com/JimmyDi/loop/blob/a260c6fad45dd6e718a34665ad795ff7e8727e63/README.md#L101-L112), [packages/agent/src/agent-loop.ts](https://github.com/JimmyDi/loop/blob/a260c6fad45dd6e718a34665ad795ff7e8727e63/packages/agent/src/agent-loop.ts#L35-L101), [packages/web-ui/src/backend/schedules.ts](https://github.com/JimmyDi/loop/blob/a260c6fad45dd6e718a34665ad795ff7e8727e63/packages/web-ui/src/backend/schedules.ts#L46-L76)

## Operational model

Each interactive or scheduled session owns its model-driven task. The scheduler gates scheduled work using project activity. The operator controls commitments through Automation and can install separate instructions for later use. [packages/coding-agent/src/docs/schedules.md](https://github.com/JimmyDi/loop/blob/a260c6fad45dd6e718a34665ad795ff7e8727e63/packages/coding-agent/src/docs/schedules.md#L1-L7), [packages/coding-agent/src/docs/schedules.md](https://github.com/JimmyDi/loop/blob/a260c6fad45dd6e718a34665ad795ff7e8727e63/packages/coding-agent/src/docs/schedules.md#L37-L55), [packages/coding-agent/src/core/skills/skill-manager.ts](https://github.com/JimmyDi/loop/blob/a260c6fad45dd6e718a34665ad795ff7e8727e63/packages/coding-agent/src/core/skills/skill-manager.ts#L116-L164)

## S1 — Operations

- State: A
- Function: Investigate, edit or verify project work through the session's tool loop.
- Disturbance / variety regulated: Tool results and changing repository evidence during the task.
- Decisive decision or feedback right: Select the next model action, tool invocation or completion.
- Decision owner: The configured model running within the local session.
- Supporting / enforcement mechanisms: Session host, stream adapter, tool registry and permission handlers.
- Closure path: Executed results enter the subsequent model request through session history.
- Boundary reachability: Native CLI, Web and scheduled run modes use the bundled coding loop.
- Why this is / is not agent-owned: The runtime sequences tool calls, but it does not select the substantive repository action.
- Evidence: [README.md](https://github.com/JimmyDi/loop/blob/a260c6fad45dd6e718a34665ad795ff7e8727e63/README.md#L35-L57), [packages/agent/src/agent-loop.ts](https://github.com/JimmyDi/loop/blob/a260c6fad45dd6e718a34665ad795ff7e8727e63/packages/agent/src/agent-loop.ts#L35-L101), [packages/web-ui/src/backend/schedules.ts](https://github.com/JimmyDi/loop/blob/a260c6fad45dd6e718a34665ad795ff7e8727e63/packages/web-ui/src/backend/schedules.ts#L46-L76)
- Basis: structural
- Confidence: medium
- Caveats: The examined path is bounded by the user-selected session permissions.

## S2 — Coordination

- State: C
- Function: Attenuate shared-workspace interference between same-host interactive work and scheduled work.
- Disturbance / variety regulated: A due scheduled run may start against a project whose interactive session is still changing state.
- Decisive decision or feedback right: Defer scheduled dispatch against a busy project and reconsider eligibility before launch.
- Decision owner: The host applies a fixed policy over operator-configured schedules and the live session registry.
- Supporting / enforcement mechanisms: Shared project IDs, host availability predicate, single scheduler execution slot, and scheduler wakeups.
- Closure path: An occupied project becomes ineligible. Subsequent scheduler turns reconsider the held work in light of live session state.
- Boundary reachability: The bundled Web host wires active-session state into the standard scheduler and rechecks it before starting a run.
- Why this is / is not agent-owned: The coordination relation is supplied. Its dispatch decision is a fixed runtime rule.
- Evidence: [packages/coding-agent/src/docs/schedules.md](https://github.com/JimmyDi/loop/blob/a260c6fad45dd6e718a34665ad795ff7e8727e63/packages/coding-agent/src/docs/schedules.md#L37-L49), [packages/web-ui/src/backend/schedules.ts](https://github.com/JimmyDi/loop/blob/a260c6fad45dd6e718a34665ad795ff7e8727e63/packages/web-ui/src/backend/schedules.ts#L46-L66), [packages/coding-agent/src/core/scheduling/service.ts](https://github.com/JimmyDi/loop/blob/a260c6fad45dd6e718a34665ad795ff7e8727e63/packages/coding-agent/src/core/scheduling/service.ts#L260-L303)
- Basis: structural
- Confidence: medium
- Caveats: Coverage is for a scheduled launch relative to already busy sessions on the same host. It does not imply mutual exclusion for independently launched interactive sessions.

- Distinct S1 units: Interactive model session and separately launched scheduled model session.
- Inter-S1 disturbance: A scheduled run otherwise starts in a busy project with concurrent access to its workspace.
- Attenuating coordination relation: Registry observation filters out busy projects and the dispatch path checks availability again.
- Feedback into subsequent S1 behaviour: Due work stays eligible for a later scheduler cycle, and only an available project is opened for execution.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The decision uses another operating session's live workspace occupancy as a dispatch condition.

## S3 — Inside-and-now control

- State: P
- Function: Review and change active schedule commitments on the local host.
- Disturbance / variety regulated: Pending or active jobs and failed runs can conflict with the operator's current priorities.
- Decisive decision or feedback right: Pause, cancel, resume, or explicitly run host-managed schedule commitments.
- Decision owner: The operator of the local Automation surface.
- Supporting / enforcement mechanisms: Task list, queued/running states, run history, scheduler state and abort handlers.
- Closure path: A returned decision updates saved schedule state, cancels queued work or signals the running task, changing subsequent dispatch.
- Boundary reachability: The shipped local Web/desktop Automation surface reads the scheduler and invokes native management operations.
- Why this is / is not agent-owned: The runtime computes recurrence and executes transitions after the operator chooses current commitments.
- Evidence: [packages/coding-agent/src/docs/schedules.md](https://github.com/JimmyDi/loop/blob/a260c6fad45dd6e718a34665ad795ff7e8727e63/packages/coding-agent/src/docs/schedules.md#L1-L7), [packages/coding-agent/src/docs/schedules.md](https://github.com/JimmyDi/loop/blob/a260c6fad45dd6e718a34665ad795ff7e8727e63/packages/coding-agent/src/docs/schedules.md#L33-L51), [packages/coding-agent/src/core/scheduling/service.ts](https://github.com/JimmyDi/loop/blob/a260c6fad45dd6e718a34665ad795ff7e8727e63/packages/coding-agent/src/core/scheduling/service.ts#L155-L195)
- Basis: structural
- Confidence: medium
- Caveats: Plan-mode approval is separately reachable for individual sessions. The host-level witness is the Automation view and its scheduler interventions.

- Whole-system current view: Automation shows schedule state, queued/running state and run history across host-managed schedules.
- Current-control decision scope: The operator can change which scheduled commitments remain queued or permitted to run and can cancel the current scheduled execution.

## S3* — Complementary audit

- State: —
- Function: No supplied independent verification and corrective loop for the work of the host's operating sessions.
- Disturbance / variety regulated: A task answer or ordinary execution result may differ from actual project state.
- Decisive decision or feedback right: No first-party audit actor or configured audit path connecting independent verification to correction was established.
- Decision owner: No distinct audit owner established.
- Supporting / enforcement mechanisms: Trace logs and ordinary session tools expose execution evidence. Plan approval governs permission to proceed.
- Closure path: Trace storage returns no audit finding or corrective decision to running work.
- Boundary reachability: Checked packaged telemetry, plan approval, scheduled chat history and tool workflow.
- Why this is / is not agent-owned: The operating model can elect to test its work. The native trace recorder stores events for user inspection.
- Evidence: [README.md](https://github.com/JimmyDi/loop/blob/a260c6fad45dd6e718a34665ad795ff7e8727e63/README.md#L101-L112), [packages/agent/src/agent-loop.ts](https://github.com/JimmyDi/loop/blob/a260c6fad45dd6e718a34665ad795ff7e8727e63/packages/agent/src/agent-loop.ts#L71-L101), [packages/coding-agent/src/docs/plan-mode.md](https://github.com/JimmyDi/loop/blob/a260c6fad45dd6e718a34665ad795ff7e8727e63/packages/coding-agent/src/docs/plan-mode.md#L27-L47), [packages/coding-agent/src/docs/telemetry.md](https://github.com/JimmyDi/loop/blob/a260c6fad45dd6e718a34665ad795ff7e8727e63/packages/coding-agent/src/docs/telemetry.md#L49-L62), [packages/coding-agent/src/docs/schedules.md](https://github.com/JimmyDi/loop/blob/a260c6fad45dd6e718a34665ad795ff7e8727e63/packages/coding-agent/src/docs/schedules.md#L47-L55)
- Basis: structural
- Confidence: medium
- Caveats: The conclusion covers the supplied distribution. Custom SDK tooling and external integrations can add separate audit behavior.

### Absence scope

- Surfaces inspected: Native trace/event capture, plan and operator controls, scheduler run results, and ordinary model tools.
- Plausible first-party paths checked: Checked trace capture for findings/return, plan review for verification of completed work, and scheduled histories for an independent reviewer path.
- Why no material first-party path remains: Trace logging makes information inspectable. Plan review is a current commitment decision, while normal tool results and run history are the primary execution record.

## S4 — Outside-and-then intelligence

- State: P
- Function: Adopt a new or revised reusable Skill after evaluating a preview from outside the active session.
- Disturbance / variety regulated: Applicable external instructions and repository- or user-level task capabilities change over time.
- Decisive decision or feedback right: Choose a reviewed external or local Skill and select where to install or replace it for subsequent operations.
- Decision owner: The operator selecting an exact preview candidate and target scope.
- Supporting / enforcement mechanisms: Preview jobs, immutable source resolution, staged install, settings persistence and catalog refresh.
- Closure path: The chosen install refreshes the available Skills reflected in later prompts and model loads.
- Boundary reachability: The packaged managed Skill API exposes preview, update and installation, and native sessions consume the resulting catalog.
- Why this is / is not agent-owned: The operator chooses adoption and scope. The manager validates and applies that decision.
- Evidence: [packages/coding-agent/src/docs/skills.md](https://github.com/JimmyDi/loop/blob/a260c6fad45dd6e718a34665ad795ff7e8727e63/packages/coding-agent/src/docs/skills.md#L53-L79), [packages/coding-agent/src/core/skills/skill-manager.ts](https://github.com/JimmyDi/loop/blob/a260c6fad45dd6e718a34665ad795ff7e8727e63/packages/coding-agent/src/core/skills/skill-manager.ts#L116-L164), [packages/web-ui/src/backend/routes/skills.ts](https://github.com/JimmyDi/loop/blob/a260c6fad45dd6e718a34665ad795ff7e8727e63/packages/web-ui/src/backend/routes/skills.ts#L38-L76)
- Basis: structural
- Confidence: medium
- Caveats: Credential/provider configuration and context compaction are outside this witness.

- External distinction: Reusable operational instructions from a local folder, generated candidate or external GitHub source.
- Future / prospective distinction: The candidate adds or changes capability across future task runs.
- Adaptation option generated: Preview presents a concrete version and its content for review or update.
- Path back into current capability / S3: The install and catalog refresh make the operator-selected resource available to later agent requests.

## S5 — Policy and identity

- State: —
- Function: No supplied path for adjudicating ultimate purpose or identity of the local deployment.
- Disturbance / variety regulated: A change or dispute about what this deployment ultimately exists to do.
- Decisive decision or feedback right: No native identity issue, legitimate authority judgment and returned governing decision as a complete path.
- Decision owner: No first-party mode established.
- Supporting / enforcement mechanisms: Project selection, schedule and permission settings, and Skill management govern specific operating choices.
- Closure path: No ultimate-policy decision is returned through those paths.
- Boundary reachability: Checked documented interfaces for the local host, operator controls and skill activation.
- Why this is / is not agent-owned: The operating purpose is assigned by the deployment/operator.
- Evidence: [README.md](https://github.com/JimmyDi/loop/blob/a260c6fad45dd6e718a34665ad795ff7e8727e63/README.md#L35-L57), [packages/coding-agent/src/docs/schedules.md](https://github.com/JimmyDi/loop/blob/a260c6fad45dd6e718a34665ad795ff7e8727e63/packages/coding-agent/src/docs/schedules.md#L1-L7), [packages/coding-agent/src/docs/plan-mode.md](https://github.com/JimmyDi/loop/blob/a260c6fad45dd6e718a34665ad795ff7e8727e63/packages/coding-agent/src/docs/plan-mode.md#L27-L43), [packages/coding-agent/src/docs/skills.md](https://github.com/JimmyDi/loop/blob/a260c6fad45dd6e718a34665ad795ff7e8727e63/packages/coding-agent/src/docs/skills.md#L65-L79)
- Basis: structural
- Confidence: medium
- Caveats: Repository maintainers are outside the system-in-focus.

### Absence scope

- Surfaces inspected: Project/session setup, plan approval, host scheduler, permission presets and managed Skill lifecycle.
- Plausible first-party paths checked: Checked whether any available authority path receives and resolves an ultimate-policy or identity issue across the local deployment.
- Why no material first-party path remains: Operator controls change current commitments and capability. The documented control path does not adjudicate the deployment's identity.

## Recursion

The host bounds the visible workspace and schedule commitments. Sessions are separate task units, each running one agent loop. Independent hosts are outside the interaction witness.

## Variety and escalation

Busy-project sensing and scheduler gating serialize specific scheduled starts. The operator can change current commitments and can select a reusable outside resource for future work.

## Evidence gaps

Source and documented first-party modes were assessed at the frozen revision. Cross-host exclusion and external dependency behavior were outside the declared boundary.
