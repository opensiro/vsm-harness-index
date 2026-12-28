---
harness_id: cpervisor
project_name: cpervisor
repository: https://github.com/hoyt-dynamic-laboratories/cpervisor
review_ref: e17ba4d552dc18ebabb6a5d9bccf5dd44139bb80
reviewed_at: 2026-11-30
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: —
autonomy_s3: —
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---

# cpervisor

## Review boundary

- System in focus: The local cpervisor Rust binary, covering headless and terminal UI modes.
- Purpose and identity: Run a user-directed model/tool exchange with local inference.
- Relevant environment: A configured llama.cpp endpoint, terminal and local working directory, optional web providers.
- Standard-distribution boundary: Startup, mode dispatch, runner, engine, first-party tools, in-process exchange history and telemetry.
- Credited operating / distribution surfaces: CLI, terminal UI, llama.cpp adapter, runner, tool registry, and history file.
- Adjacent first-party surfaces excluded from ownership: Build and development workflows, project plans and changelog. The model server and web providers are dependencies.
- First-party operating / deployment modes considered: Headless prompt and interactive terminal UI using the same runner and engine.
- Recursion level: Single coding or information-work session at the application boundary.
- Reviewed revision: e17ba4d552dc18ebabb6a5d9bccf5dd44139bb80
- Observation date: 2026-11-30
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Startup loads one profile, instructions and optional web tools. The runner owns worker lifecycle and starts the same exchange in either UI mode. The engine sends instructions, prior exchange history and the current prompt to a llama.cpp endpoint, dispatches selected tool calls and feeds results into subsequent requests. The history is initialized per invocation and reused across interactive turns. There is optional raw logging and a separate structured display/telemetry path. [src/main.rs:315](https://github.com/hoyt-dynamic-laboratories/cpervisor/blob/e17ba4d552dc18ebabb6a5d9bccf5dd44139bb80/src/main.rs#L315) · [src/main.rs:391](https://github.com/hoyt-dynamic-laboratories/cpervisor/blob/e17ba4d552dc18ebabb6a5d9bccf5dd44139bb80/src/main.rs#L391) · [src/ui.rs](https://github.com/hoyt-dynamic-laboratories/cpervisor/blob/e17ba4d552dc18ebabb6a5d9bccf5dd44139bb80/src/ui.rs) · [src/runner.rs:683](https://github.com/hoyt-dynamic-laboratories/cpervisor/blob/e17ba4d552dc18ebabb6a5d9bccf5dd44139bb80/src/runner.rs#L683) · [src/runner.rs:754](https://github.com/hoyt-dynamic-laboratories/cpervisor/blob/e17ba4d552dc18ebabb6a5d9bccf5dd44139bb80/src/runner.rs#L754) · [src/engine.rs:112](https://github.com/hoyt-dynamic-laboratories/cpervisor/blob/e17ba4d552dc18ebabb6a5d9bccf5dd44139bb80/src/engine.rs#L112) · [src/ehrso.rs:94](https://github.com/hoyt-dynamic-laboratories/cpervisor/blob/e17ba4d552dc18ebabb6a5d9bccf5dd44139bb80/src/ehrso.rs#L94) · [src/tool_definitions.rs:36](https://github.com/hoyt-dynamic-laboratories/cpervisor/blob/e17ba4d552dc18ebabb6a5d9bccf5dd44139bb80/src/tool_definitions.rs#L36)

## Operational model

The operator sets the task and selects the runtime profile. The supplied model agent makes the task-level action and completion decisions through cpervisor's own dispatch and feedback loop. Logs, context telemetry, optional tools and cancellation support that operational unit.

## S1 — Operations

- State: A
- Function: Carry out a user-defined task through a local model-driven tool exchange.
- Disturbance / variety regulated: Task ambiguity and changing filesystem, process or web observations.
- Decisive decision or feedback right: Choose substantive tool calls and the next action or final response.
- Decision owner: The model agent running within cpervisor.
- Supporting / enforcement mechanisms: Native loop, provider adapter, registry, runtime and one active-turn worker.
- Closure path: The engine turns model requests into local tool calls, appends the results as tool messages and asks the model what to do next.
- Why this is / is not agent-owned: Replacing the model decision with identical runtime machinery would leave no actor choosing the calls or closure.
- Evidence: [src/engine.rs:131](https://github.com/hoyt-dynamic-laboratories/cpervisor/blob/e17ba4d552dc18ebabb6a5d9bccf5dd44139bb80/src/engine.rs#L131) · [src/engine.rs:154](https://github.com/hoyt-dynamic-laboratories/cpervisor/blob/e17ba4d552dc18ebabb6a5d9bccf5dd44139bb80/src/engine.rs#L154) · [src/engine.rs:188](https://github.com/hoyt-dynamic-laboratories/cpervisor/blob/e17ba4d552dc18ebabb6a5d9bccf5dd44139bb80/src/engine.rs#L188) · [src/runner.rs:754](https://github.com/hoyt-dynamic-laboratories/cpervisor/blob/e17ba4d552dc18ebabb6a5d9bccf5dd44139bb80/src/runner.rs#L754) · [src/main.rs:422](https://github.com/hoyt-dynamic-laboratories/cpervisor/blob/e17ba4d552dc18ebabb6a5d9bccf5dd44139bb80/src/main.rs#L422)
- Basis: Structural, from source pinned to the reviewed revision.
- Confidence: High within the declared source boundary.
- Caveats: Source inspection only. Live provider behavior was outside the observation.
- Boundary reachability: The headless command and terminal UI use the shipped runner and native tool loop without a custom executor.

## S2 — Coordination

- State: —
- Function: Regulate interference between distinct operational units.
- Disturbance / variety regulated: Possible concurrent writes to shared workspace or history.
- Decisive decision or feedback right: No inter-unit coordination decision is evidenced.
- Decision owner: No qualifying owner established.
- Supporting / enforcement mechanisms: Runner busy guard, serial tool dispatch and exclusive history-file lock.
- Closure path: The running process may reject a competing invocation or turn. Tool outcomes return to the same exchange.
- Why this is / is not agent-owned: The guard protects one session, and the file lock is a storage access condition across separate invocations.
- Evidence: [src/runner.rs:683](https://github.com/hoyt-dynamic-laboratories/cpervisor/blob/e17ba4d552dc18ebabb6a5d9bccf5dd44139bb80/src/runner.rs#L683) · [src/ehrso.rs:70](https://github.com/hoyt-dynamic-laboratories/cpervisor/blob/e17ba4d552dc18ebabb6a5d9bccf5dd44139bb80/src/ehrso.rs#L70) · [src/engine.rs:166](https://github.com/hoyt-dynamic-laboratories/cpervisor/blob/e17ba4d552dc18ebabb6a5d9bccf5dd44139bb80/src/engine.rs#L166)
- Basis: Structural, from source pinned to the reviewed revision.
- Confidence: High within the declared source boundary.
- Caveats: Source inspection only. Live provider behavior was outside the observation.

### Absence scope

- Surfaces inspected: Worker creation, engine dispatch and history locking.
- Plausible first-party paths checked: Overlapping user turns and separate processes sharing the history file.
- Why no material first-party path remains: No first-party composition of distinct S1 units connects those conditions to a feedback relation between the units.

## S3 — Inside-and-now control

- State: —
- Function: Regulate current commitments and resources at the session boundary.
- Disturbance / variety regulated: In-flight work, context consumption and operator interruption.
- Decisive decision or feedback right: No qualifying whole-system resource or commitment decision.
- Decision owner: No qualifying owner established.
- Supporting / enforcement mechanisms: Telemetry, one-active-turn constraint and cancellation token.
- Closure path: Operator cancellation stops the active exchange. Progress continues through ordinary submissions.
- Why this is / is not agent-owned: The stop control interrupts a turn, while startup profile selection and displayed context measurements supply no closed current-control decision scope.
- Evidence: [src/main.rs:364](https://github.com/hoyt-dynamic-laboratories/cpervisor/blob/e17ba4d552dc18ebabb6a5d9bccf5dd44139bb80/src/main.rs#L364) · [src/main.rs:437](https://github.com/hoyt-dynamic-laboratories/cpervisor/blob/e17ba4d552dc18ebabb6a5d9bccf5dd44139bb80/src/main.rs#L437) · [src/runner.rs:666](https://github.com/hoyt-dynamic-laboratories/cpervisor/blob/e17ba4d552dc18ebabb6a5d9bccf5dd44139bb80/src/runner.rs#L666) · [src/runner.rs:408](https://github.com/hoyt-dynamic-laboratories/cpervisor/blob/e17ba4d552dc18ebabb6a5d9bccf5dd44139bb80/src/runner.rs#L408) · [src/ui.rs](https://github.com/hoyt-dynamic-laboratories/cpervisor/blob/e17ba4d552dc18ebabb6a5d9bccf5dd44139bb80/src/ui.rs)
- Basis: Structural, from source pinned to the reviewed revision.
- Confidence: High within the declared source boundary.
- Caveats: Source inspection only. Live provider behavior was outside the observation.

### Absence scope

- Surfaces inspected: CLI/UI controls, runner telemetry, cancellation and profile setup.
- Plausible first-party paths checked: Current token/context view, one worker at a time, cancellation path and profile binding.
- Why no material first-party path remains: The operator can stop the current turn. No broader current-control scope takes those signals into returned choices across commitments or resources.

## S3* — Complementary audit

- State: —
- Function: Verify a material operational claim through complementary access with corrective closure.
- Disturbance / variety regulated: A task outcome could diverge from its reported result.
- Decisive decision or feedback right: No audit judgment or corrective handoff is supplied.
- Decision owner: No qualifying owner established.
- Supporting / enforcement mechanisms: Raw provider capture, structured runner logs, historical tool results.
- Closure path: The same runtime exposes evidence and sends ordinary tool output to the same model. No separate audit disposition feeds back.
- Why this is / is not agent-owned: Telemetry and collection expose events without a distinct audit actor or route from findings to correction.
- Evidence: [src/main.rs:334](https://github.com/hoyt-dynamic-laboratories/cpervisor/blob/e17ba4d552dc18ebabb6a5d9bccf5dd44139bb80/src/main.rs#L334) · [src/runner.rs:537](https://github.com/hoyt-dynamic-laboratories/cpervisor/blob/e17ba4d552dc18ebabb6a5d9bccf5dd44139bb80/src/runner.rs#L537) · [src/engine.rs:186](https://github.com/hoyt-dynamic-laboratories/cpervisor/blob/e17ba4d552dc18ebabb6a5d9bccf5dd44139bb80/src/engine.rs#L186) · [src/ehrso.rs:112](https://github.com/hoyt-dynamic-laboratories/cpervisor/blob/e17ba4d552dc18ebabb6a5d9bccf5dd44139bb80/src/ehrso.rs#L112)
- Basis: Structural, from source pinned to the reviewed revision.
- Confidence: High within the declared source boundary.
- Caveats: Source inspection only. Live provider behavior was outside the observation.

### Absence scope

- Surfaces inspected: Log sinks, raw logging, runner events and engine records.
- Plausible first-party paths checked: Cross-checking displayed activity against raw input and outputs, and re-reading tool results.
- Why no material first-party path remains: The runtime supplies no independent claim examination and returned corrective decision.

## S4 — Outside-and-then intelligence

- State: —
- Function: Convert external change and prospective risk into changed operating capability.
- Disturbance / variety regulated: Future changes in models, tools or operating conditions.
- Decisive decision or feedback right: No forward-looking capability change decision is supplied.
- Decision owner: No qualifying owner established.
- Supporting / enforcement mechanisms: Web search/fetch, profile configuration and carried exchange history.
- Closure path: External information and stored context feed current task inference.
- Why this is / is not agent-owned: The use of web observations and history stays within ordinary task activity.
- Evidence: [src/tool_definitions.rs:36](https://github.com/hoyt-dynamic-laboratories/cpervisor/blob/e17ba4d552dc18ebabb6a5d9bccf5dd44139bb80/src/tool_definitions.rs#L36) · [src/engine.rs:122](https://github.com/hoyt-dynamic-laboratories/cpervisor/blob/e17ba4d552dc18ebabb6a5d9bccf5dd44139bb80/src/engine.rs#L122) · [src/runner.rs:696](https://github.com/hoyt-dynamic-laboratories/cpervisor/blob/e17ba4d552dc18ebabb6a5d9bccf5dd44139bb80/src/runner.rs#L696) · [src/config.rs:72](https://github.com/hoyt-dynamic-laboratories/cpervisor/blob/e17ba4d552dc18ebabb6a5d9bccf5dd44139bb80/src/config.rs#L72)
- Basis: Structural, from source pinned to the reviewed revision.
- Confidence: High within the declared source boundary.
- Caveats: Source inspection only. Live provider behavior was outside the observation.

### Absence scope

- Surfaces inspected: Web tools, history handoff and startup provider profiles.
- Plausible first-party paths checked: External research, using earlier turns and applying operator-selected provider configuration.
- Why no material first-party path remains: No first-party path uses them to select and return a prospective capability change.

## S5 — Policy and identity

- State: —
- Function: Resolve a question of ultimate policy or application identity.
- Disturbance / variety regulated: Conflicting operating constraints or a change in governing purpose.
- Decisive decision or feedback right: No qualifying identity-level decision and return.
- Decision owner: No qualifying owner established.
- Supporting / enforcement mechanisms: Static instructions, selected profile and web enablement.
- Closure path: Configuration is interpreted at startup and constrains available behavior.
- Why this is / is not agent-owned: Configuration and prompt selection expose operational inputs without a surfaced ultimate-policy issue and returned resolution.
- Evidence: [src/config.rs:72](https://github.com/hoyt-dynamic-laboratories/cpervisor/blob/e17ba4d552dc18ebabb6a5d9bccf5dd44139bb80/src/config.rs#L72) · [src/main.rs:315](https://github.com/hoyt-dynamic-laboratories/cpervisor/blob/e17ba4d552dc18ebabb6a5d9bccf5dd44139bb80/src/main.rs#L315) · [src/main.rs:391](https://github.com/hoyt-dynamic-laboratories/cpervisor/blob/e17ba4d552dc18ebabb6a5d9bccf5dd44139bb80/src/main.rs#L391) · [src/engine.rs:122](https://github.com/hoyt-dynamic-laboratories/cpervisor/blob/e17ba4d552dc18ebabb6a5d9bccf5dd44139bb80/src/engine.rs#L122)
- Basis: Structural, from source pinned to the reviewed revision.
- Confidence: High within the declared source boundary.
- Caveats: Source inspection only. Live provider behavior was outside the observation.

### Absence scope

- Surfaces inspected: Startup profile resolution, instructions and tool enablement.
- Plausible first-party paths checked: Human configuration authority, interruption and overriding an individual goal.
- Why no material first-party path remains: There is no shipped policy decision workflow that binds a resolution into subsequent operation.

## Recursion

One application session. The worker thread, inference server and tools support its operating loop. Standalone processes have separate operating boundaries.

## Variety and escalation

The model handles ordinary task and tool variation. The runtime handles protocol failures and interruption. Fatal and cancellation events surface to the operator through existing output paths.

## Evidence gaps

Pinned source and startup/runtime wiring were inspected. No live llama.cpp session, end-to-end tool execution, or binary build was observed.
