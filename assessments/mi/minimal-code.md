---
harness_id: minimal-code
project_name: Minimal Code
repository: https://github.com/Undertaker-afk/minimal-code
review_ref: 13c89d164d2295b6165bac6c32de87b374ee4f5e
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
autonomy_s4: —
autonomy_s5: —
---

# Minimal Code

## Review boundary

- System in focus: A Minimal Code terminal workspace session launched by the mc-cli binary.
- Purpose and identity: Edit and investigate source with compact model context and workspace-scoped tools.
- Relevant environment: A local checkout, external model endpoint and the session operator.
- Standard-distribution boundary: The Rust CLI/TUI, mc-agent and first-party workspace/diagnostic tool crates.
- Credited operating / distribution surfaces: Agent inference, registered tools, conflict-aware tool scheduling, transcript, environment guard and operator controls.
- Adjacent first-party surfaces excluded from ownership: Development benchmarks, tests and planned GPUI work are adjacent. Model providers supply inference.
- First-party operating / deployment modes considered: Shipped CLI and terminal UI using the registered agent tools.
- Recursion level: One terminal coding session and its workspace.
- Reviewed revision: 13c89d164d2295b6165bac6c32de87b374ee4f5e
- Observation date: 2026-11-28
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The executable builds a tool registry and Agent with a selected provider. The loop streams model output, dispatches parsed calls through a dependency scheduler and captures compact tool results in the transcript. Reads and writes share a versioned workspace store. The terminal operator can steer or interrupt a run and explicitly choose a different model.

## Operational model

There is one substantive S1 coding process in the declared session. It handles reads, versioned edits and process requests under the configured guard, and receives ordinary diagnostics and outputs from the tools it calls.

## S1 — Operations

- State: A
- Function: Model-directed workspace investigation and editing.
- Disturbance / variety regulated: Open-ended task requirements, changing files and tool errors.
- Decisive decision or feedback right: Choose actions against a task and decide whether another round is needed.
- Decision owner: The session agent.
- Supporting / enforcement mechanisms: Provider stream, registry, workspace scope, edit store, tool-call scheduler and approvals.
- Closure path: The agent records returned observations in its transcript and advances the loop until completion, a guard or operator intervention.
- Boundary reachability: The CLI constructs an Agent with first-party tools and invokes run. The same implementation drives the terminal interface.
- Why this is / is not agent-owned: The supplied runtime already closes model choice, tools and feedback. Configuration selects tools and provider limits.
- Evidence: [crates/mc-cli/src/main.rs](https://github.com/Undertaker-afk/minimal-code/blob/13c89d164d2295b6165bac6c32de87b374ee4f5e/crates/mc-cli/src/main.rs#L315-L362), [crates/mc-cli/src/main.rs](https://github.com/Undertaker-afk/minimal-code/blob/13c89d164d2295b6165bac6c32de87b374ee4f5e/crates/mc-cli/src/main.rs#L420-L433), [crates/mc-agent/src/agent.rs](https://github.com/Undertaker-afk/minimal-code/blob/13c89d164d2295b6165bac6c32de87b374ee4f5e/crates/mc-agent/src/agent.rs#L240-L278), [crates/mc-agent/src/agent.rs](https://github.com/Undertaker-afk/minimal-code/blob/13c89d164d2295b6165bac6c32de87b374ee4f5e/crates/mc-agent/src/agent.rs#L390-L453), [crates/mc-tools/src/write.rs](https://github.com/Undertaker-afk/minimal-code/blob/13c89d164d2295b6165bac6c32de87b374ee4f5e/crates/mc-tools/src/write.rs#L75-L105)
- Basis: Structural inspection of the frozen first-party source.
- Confidence: high
- Caveats: Command permission and workspace guards constrain individual effects.

## S2 — Coordination

- State: —
- Function: Inter-agent coordination.
- Disturbance / variety regulated: Conflicting operations on shared paths.
- Decisive decision or feedback right: No function-specific decision right or return was identified.
- Decision owner: One session model owns these calls.
- Supporting / enforcement mechanisms: Read/write dependency graph, exclusive jobs and per-path version tracking.
- Closure path: Sequenced tool outcomes return to the same transcript.
- Boundary reachability: The scheduler is invoked by the standard Agent.
- Why this is / is not agent-owned: The scheduling mechanism regulates one session's tool calls. There is no second operating unit in that arrangement.
- Evidence: [crates/mc-agent/src/scheduler.rs](https://github.com/Undertaker-afk/minimal-code/blob/13c89d164d2295b6165bac6c32de87b374ee4f5e/crates/mc-agent/src/scheduler.rs#L1-L8), [crates/mc-agent/src/scheduler.rs](https://github.com/Undertaker-afk/minimal-code/blob/13c89d164d2295b6165bac6c32de87b374ee4f5e/crates/mc-agent/src/scheduler.rs#L48-L70), [crates/mc-agent/src/agent.rs](https://github.com/Undertaker-afk/minimal-code/blob/13c89d164d2295b6165bac6c32de87b374ee4f5e/crates/mc-agent/src/agent.rs#L711-L740)
- Basis: Structural inspection of the frozen first-party source.
- Confidence: medium
- Caveats: Other processes editing the same checkout are external to this scope.

### Absence scope

- Surfaces inspected: Tool scheduler, agent dispatch and CLI/TUI launch.
- Plausible first-party paths checked: A second operating agent plus conflict-specific mutual adjustment.
- Why no material first-party path remains: One model produces the scheduled calls. Overlapping tool effects are a local sequencing problem.

## S3 — Inside-and-now control

- State: —
- Function: Whole-session current control.
- Disturbance / variety regulated: Task interruptions, provider limits and operating costs.
- Decisive decision or feedback right: No function-specific decision right or return was identified.
- Decision owner: The operator holds local commands. Fixed guards enforce configured budgets.
- Supporting / enforcement mechanisms: Steering queue, token/cost budgets, interrupt and operator-selected model.
- Closure path: Steering notes enter the same task transcript and updated model config enters a later request.
- Boundary reachability: The CLI and terminal UI use the native control path.
- Why this is / is not agent-owned: The inspected intervention is local task steering or interruption and its controls expose no whole-system commitment decision.
- Evidence: [crates/mc-agent/src/agent.rs](https://github.com/Undertaker-afk/minimal-code/blob/13c89d164d2295b6165bac6c32de87b374ee4f5e/crates/mc-agent/src/agent.rs#L257-L278), [crates/mc-agent/src/agent.rs](https://github.com/Undertaker-afk/minimal-code/blob/13c89d164d2295b6165bac6c32de87b374ee4f5e/crates/mc-agent/src/agent.rs#L403-L448), [crates/mc-cli/src/main.rs](https://github.com/Undertaker-afk/minimal-code/blob/13c89d164d2295b6165bac6c32de87b374ee4f5e/crates/mc-cli/src/main.rs#L315-L362), [crates/mc-tui/src/lib.rs](https://github.com/Undertaker-afk/minimal-code/blob/13c89d164d2295b6165bac6c32de87b374ee4f5e/crates/mc-tui/src/lib.rs#L93-L139)
- Basis: Structural inspection of the frozen first-party source.
- Confidence: medium
- Caveats: An operator can steer one ongoing task.

### Absence scope

- Surfaces inspected: Run control, budgets, model switch and terminal event projections.
- Plausible first-party paths checked: Whole-session supervisory decision reallocating current operational commitments across work or resources.
- Why no material first-party path remains: All visible interventions concern the foreground task, run settings or deterministic budget enforcement, with no shipped portfolio decision path.

## S3* — Complementary audit

- State: —
- Function: Complementary audit.
- Disturbance / variety regulated: A workspace change can diverge from the model's completion report.
- Decisive decision or feedback right: No function-specific decision right or return was identified.
- Decision owner: The session agent acts on regular tool observations.
- Supporting / enforcement mechanisms: Path versioning, writes, compact outputs, events and ledger.
- Closure path: Workspace results feed the regular agent transcript.
- Boundary reachability: These paths are part of the shipped tool loop.
- Why this is / is not agent-owned: Versioned edits and diagnostics are ordinary production observations of the same operating agent.
- Evidence: [crates/mc-tools/src/write.rs](https://github.com/Undertaker-afk/minimal-code/blob/13c89d164d2295b6165bac6c32de87b374ee4f5e/crates/mc-tools/src/write.rs#L75-L105), [crates/mc-agent/src/agent.rs](https://github.com/Undertaker-afk/minimal-code/blob/13c89d164d2295b6165bac6c32de87b374ee4f5e/crates/mc-agent/src/agent.rs#L432-L453), [crates/mc-agent/src/agent.rs](https://github.com/Undertaker-afk/minimal-code/blob/13c89d164d2295b6165bac6c32de87b374ee4f5e/crates/mc-agent/src/agent.rs#L894-L917), [README.md](https://github.com/Undertaker-afk/minimal-code/blob/13c89d164d2295b6165bac6c32de87b374ee4f5e/README.md#L109-L118)
- Basis: Structural inspection of the frozen first-party source.
- Confidence: medium
- Caveats: An external reviewer can inspect the same checkout.

### Absence scope

- Surfaces inspected: Write receipt, diagnostics, agent transcript, ledger, and current UI capabilities.
- Plausible first-party paths checked: Fresh raw-source witness or separate judge that can challenge a producer claim and inform correction.
- Why no material first-party path remains: Outputs are generated in the producer's tool pipeline. The diff review UI is described as a milestone.

## S4 — Outside-and-then intelligence

- State: —
- Function: Prospective adaptation.
- Disturbance / variety regulated: Possible future change in provider capability or dependencies.
- Decisive decision or feedback right: No function-specific decision right or return was identified.
- Decision owner: The operator chooses the provider ID.
- Supporting / enforcement mechanisms: Provider registry, model switching and local task planning.
- Closure path: A named model config is applied to the same Agent.
- Boundary reachability: The shipped terminal and shell commands expose this operation.
- Why this is / is not agent-owned: A named provider can be switched. The reviewed session does not infer prospective needs and compare adaptation options.
- Evidence: [crates/mc-cli/src/main.rs](https://github.com/Undertaker-afk/minimal-code/blob/13c89d164d2295b6165bac6c32de87b374ee4f5e/crates/mc-cli/src/main.rs#L343-L362), [crates/mc-cli/src/main.rs](https://github.com/Undertaker-afk/minimal-code/blob/13c89d164d2295b6165bac6c32de87b374ee4f5e/crates/mc-cli/src/main.rs#L396-L417), [crates/mc-agent/src/agent.rs](https://github.com/Undertaker-afk/minimal-code/blob/13c89d164d2295b6165bac6c32de87b374ee4f5e/crates/mc-agent/src/agent.rs#L188-L206)
- Basis: Structural inspection of the frozen first-party source.
- Confidence: medium
- Caveats: No general inference is made about separately composed provider selection.

### Absence scope

- Surfaces inspected: Provider registry, model switch and planning control.
- Plausible first-party paths checked: Environmental diagnosis, prospective alternative selection and feedback into current capability.
- Why no material first-party path remains: The mode takes an explicitly supplied model and preserves one working transcript. Task planning is scoped to the current coding problem.

## S5 — Policy and identity

- State: —
- Function: Identity and ultimate policy.
- Disturbance / variety regulated: Conflicts over governing purpose or authority at the session boundary.
- Decisive decision or feedback right: No function-specific decision right or return was identified.
- Decision owner: The operator supplies startup config. Repository maintainers own product development.
- Supporting / enforcement mechanisms: System prompt, workspace guards, approval and budget fields.
- Closure path: Settings constrain the resulting run.
- Boundary reachability: The CLI constructs the first-party configuration before starting the agent.
- Why this is / is not agent-owned: Configured operational limits and command permissions govern individual actions.
- Evidence: [crates/mc-cli/src/main.rs](https://github.com/Undertaker-afk/minimal-code/blob/13c89d164d2295b6165bac6c32de87b374ee4f5e/crates/mc-cli/src/main.rs#L306-L349), [crates/mc-agent/src/agent.rs](https://github.com/Undertaker-afk/minimal-code/blob/13c89d164d2295b6165bac6c32de87b374ee4f5e/crates/mc-agent/src/agent.rs#L639-L685), [crates/mc-agent/src/agent.rs](https://github.com/Undertaker-afk/minimal-code/blob/13c89d164d2295b6165bac6c32de87b374ee4f5e/crates/mc-agent/src/agent.rs#L257-L278)
- Basis: Structural inspection of the frozen first-party source.
- Confidence: medium
- Caveats: Project governance sits outside the individual runtime session.

### Absence scope

- Surfaces inspected: Startup configuration and guard, permission and budget paths.
- Plausible first-party paths checked: An identity-level dispute escalated to a legitimate authority with a binding return.
- Why no material first-party path remains: The inspected paths apply policy choices already supplied to a coding session. They expose no identity-level policy issue and disposition.

## Recursion

One workspace session. Parallel tool jobs operate within the same S1 and have no separate task identity.

## Variety and escalation

The loop absorbs changing tool results and provider events. The scheduler orders conflicting paths. Session guards stop or pause on budgets and approval, and terminal input can steer or interrupt the operating agent.

## Evidence gaps

Static source inspection establishes packaged behavior at the frozen ref. No model-backed runtime trace was performed.
