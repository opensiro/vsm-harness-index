---
harness_id: barb
project_name: Barb
repository: https://github.com/tdotlab/barb
review_ref: 1c911d0a549c99135a67a5a584df556442d47548
reviewed_at: 2026-11-28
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

# Barb

## Review boundary

- System in focus: One Barb coding-agent session in a working directory across the supplied Rust and C implementations.
- Purpose and identity: Carry out a user-directed coding task by investigating files, making approved changes, and running local commands.
- Relevant environment: A project checkout, terminal, compatible model endpoint, process environment, and session operator.
- Standard-distribution boundary: Rust POSIX and Windows front ends and C POSIX, Windows and RingTail front ends with their first-party cores.
- Credited operating / distribution surfaces: Model request and tool loop, file and process tools, approval, background task and wake events, and session handling where supported.
- Adjacent first-party surfaces excluded from ownership: Scripted model worlds, mutation tests, repository maintenance instructions and the RingTail operating system itself.
- First-party operating / deployment modes considered: Interactive and one-shot CLI modes, with C and Rust treated as alternative implementations of the same operating relation.
- Recursion level: One active model-driven conversation in one terminal invocation.
- Reviewed revision: 1c911d0a549c99135a67a5a584df556442d47548
- Observation date: 2026-11-28
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Both cores step on platform events and emit actions that the platform executes. The transcript holds model replies and tool observations. A process exit or scheduled timer can resume the model without keeping inference active while waiting. The Rust and C versions share a compatible session format on platforms that support saving.

## Operational model

The operating unit is the session model using the shipped read, edit, write and process tools. Process callbacks and screen updates support that unit. The operator supplies the task and can approve effects, interrupt turns or choose a model.

## S1 — Operations

- State: A
- Function: Model-directed investigation and modification of a working tree.
- Disturbance / variety regulated: Changing files, command results, tool failures, and incomplete user tasks.
- Decisive decision or feedback right: Select the next work action, reason over its result, or finish the turn.
- Decision owner: The session model.
- Supporting / enforcement mechanisms: Portable event adapters, tool execution, approval prompts, and request limits.
- Closure path: Tool results are appended to the transcript and a further model request incorporates them. Background exit and timer events also return to that conversation.
- Boundary reachability: Both executables instantiate their native core and connect tool and platform events to it.
- Why this is / is not agent-owned: The standard CLI supplies the full decision, action and observation cycle. Approval gates individual effects while the model still selects work and responds to outcomes.
- Evidence: [rust/barb/src/posix/mod.rs](https://github.com/tdotlab/barb/blob/1c911d0a549c99135a67a5a584df556442d47548/rust/barb/src/posix/mod.rs#L800-L826), [rust/core/src/agent.rs](https://github.com/tdotlab/barb/blob/1c911d0a549c99135a67a5a584df556442d47548/rust/core/src/agent.rs#L970-L1054), [c/src/posix/main.c](https://github.com/tdotlab/barb/blob/1c911d0a549c99135a67a5a584df556442d47548/c/src/posix/main.c#L872-L892), [c/src/core/agent.c](https://github.com/tdotlab/barb/blob/1c911d0a549c99135a67a5a584df556442d47548/c/src/core/agent.c#L686-L766)
- Basis: structural
- Confidence: high
- Caveats: This is bounded to the task and the configured approval mode.

## S2 — Coordination

- State: —
- Function: Coordination between distinct operating agents.
- Disturbance / variety regulated: Potential interference from concurrent terminal activity.
- Decisive decision or feedback right: No separate inter-agent adjustment right is supplied.
- Decision owner: The same session model receives its own process events.
- Supporting / enforcement mechanisms: Tool sequencing, correlated events and queued process notifications.
- Closure path: A child process completion returns to the initiating conversation.
- Boundary reachability: The Rust and C runtimes both support background wakeup.
- Why this is / is not agent-owned: A background build, shell job or alternate CLI implementation adds no independently owned S1 work unit to the session.
- Evidence: [rust/ARCHITECTURE.md](https://github.com/tdotlab/barb/blob/1c911d0a549c99135a67a5a584df556442d47548/rust/ARCHITECTURE.md#L29-L45), [rust/ARCHITECTURE.md](https://github.com/tdotlab/barb/blob/1c911d0a549c99135a67a5a584df556442d47548/rust/ARCHITECTURE.md#L202-L210), [c/ARCHITECTURE.md](https://github.com/tdotlab/barb/blob/1c911d0a549c99135a67a5a584df556442d47548/c/ARCHITECTURE.md#L147-L155)
- Basis: structural
- Confidence: medium
- Caveats: Multiple separate Barb invocations are outside the one-session boundary.

### Absence scope

- Surfaces inspected: Event adapters, tool dispatch, background process bookkeeping and model wakeup in both cores.
- Plausible first-party paths checked: Looked for a second model operating unit, shared commitments and reciprocal conflict feedback.
- Why no material first-party path remains: Processes and timers return effects to one transcript. Neither implementation supplies an inter-session coordination relation.

## S3 — Inside-and-now control

- State: —
- Function: Current control of operating commitments at the reviewed recursion.
- Disturbance / variety regulated: A task can be interrupted or paused while a background operation is pending.
- Decisive decision or feedback right: The operator can cancel individual activity and the core applies a request limit.
- Decision owner: The operator and deterministic core own those local interventions.
- Supporting / enforcement mechanisms: Interrupt paths, pending process state, request limits, and terminal controls.
- Closure path: An interrupt or completion event changes the same task transcript or next turn.
- Boundary reachability: The terminal control is wired into the model and tool loop.
- Why this is / is not agent-owned: Current-task intervention and fixed limits do not close a separate allocation or commitment decision from a whole-system view.
- Evidence: [rust/ARCHITECTURE.md](https://github.com/tdotlab/barb/blob/1c911d0a549c99135a67a5a584df556442d47548/rust/ARCHITECTURE.md#L134-L138), [rust/ARCHITECTURE.md](https://github.com/tdotlab/barb/blob/1c911d0a549c99135a67a5a584df556442d47548/rust/ARCHITECTURE.md#L202-L210), [c/ARCHITECTURE.md](https://github.com/tdotlab/barb/blob/1c911d0a549c99135a67a5a584df556442d47548/c/ARCHITECTURE.md#L123-L136), [rust/core/src/agent.rs](https://github.com/tdotlab/barb/blob/1c911d0a549c99135a67a5a584df556442d47548/rust/core/src/agent.rs#L1248-L1320)
- Basis: structural
- Confidence: medium
- Caveats: Background execution can be visible to the operator within one run.

### Absence scope

- Surfaces inspected: Terminal commands, cancellation, background jobs, and turn budgets in both implementations.
- Plausible first-party paths checked: Checked supervising active commitments across work, reassigning resources, and returned parent control.
- Why no material first-party path remains: The live view and interventions stay inside the task or alter request settings. No supervisory commitment path is shipped.

## S3* — Complementary audit

- State: —
- Function: Independent examination of the actual workspace or task outcome.
- Disturbance / variety regulated: A reported change may differ from the workspace effect.
- Decisive decision or feedback right: The ordinary operator or model can read files and test the work. There is no distinct audit judgment and correction path.
- Decision owner: The acting model owns ordinary tool observations.
- Supporting / enforcement mechanisms: Tool output, task logs, session replay and development test fixtures.
- Closure path: Tool and process evidence feed the operational transcript.
- Boundary reachability: The shipped CLI supports routine observation and playback.
- Why this is / is not agent-owned: Reading raw workspace evidence from the same operative conversation does not establish a complementary independent audit actor.
- Evidence: [rust/core/src/agent.rs](https://github.com/tdotlab/barb/blob/1c911d0a549c99135a67a5a584df556442d47548/rust/core/src/agent.rs#L997-L1046), [docs/SESSIONS.md](https://github.com/tdotlab/barb/blob/1c911d0a549c99135a67a5a584df556442d47548/docs/SESSIONS.md#L38-L68), [rust/ARCHITECTURE.md](https://github.com/tdotlab/barb/blob/1c911d0a549c99135a67a5a584df556442d47548/rust/ARCHITECTURE.md#L67-L84), [c/ARCHITECTURE.md](https://github.com/tdotlab/barb/blob/1c911d0a549c99135a67a5a584df556442d47548/c/ARCHITECTURE.md#L56-L73)
- Basis: structural
- Confidence: medium
- Caveats: Development tests validate the harness implementation rather than supervise the active task.

### Absence scope

- Surfaces inspected: Workspace tools, task logs, saved conversation replay and source test fixtures.
- Plausible first-party paths checked: Checked whether background or resumed work gives a separate actor direct evidence and a corrective return.
- Why no material first-party path remains: The background and replay routes preserve one task transcript. The source test fixtures sit outside the shipped operating authority.

## S4 — Outside-and-then intelligence

- State: —
- Function: Prospective adaptation of future operating capabilities.
- Disturbance / variety regulated: Conversation length, endpoint limits and changing task context.
- Decisive decision or feedback right: The operator can select a model; the runtime applies conversation-compaction triggers.
- Decision owner: The operator owns model selection and the runtime owns the trigger.
- Supporting / enforcement mechanisms: Model and effort settings, configured threshold, and summarization request.
- Closure path: A chosen model or compacted conversation is used in the next request.
- Boundary reachability: Both cores have a native compaction path.
- Why this is / is not agent-owned: Compaction preserves context for current execution. Provider choice applies a direct setting without a distinct prospective assessment and adaptation loop.
- Evidence: [rust/ARCHITECTURE.md](https://github.com/tdotlab/barb/blob/1c911d0a549c99135a67a5a584df556442d47548/rust/ARCHITECTURE.md#L157-L200), [c/ARCHITECTURE.md](https://github.com/tdotlab/barb/blob/1c911d0a549c99135a67a5a584df556442d47548/c/ARCHITECTURE.md#L138-L155), [docs/SESSIONS.md](https://github.com/tdotlab/barb/blob/1c911d0a549c99135a67a5a584df556442d47548/docs/SESSIONS.md#L70-L77)
- Basis: structural
- Confidence: medium
- Caveats: An inference endpoint can supply different models.

### Absence scope

- Surfaces inspected: Model and effort settings, compaction, overflow recovery, and session restart.
- Plausible first-party paths checked: Checked for external capability scanning, option generation and application through autonomous or parent adaptation.
- Why no material first-party path remains: The reviewed paths select settings and maintain working context. No supported feedback loop turns prospective environmental distinctions into a changed repertoire.

## S5 — Policy and identity

- State: —
- Function: Legitimate ultimate policy and identity governance at the reviewed boundary.
- Disturbance / variety regulated: Project guidance and requested tool effects may differ.
- Decisive decision or feedback right: The operator supplies settings and can approve tool effects.
- Decision owner: Operator and project instruction author provide local constraints.
- Supporting / enforcement mechanisms: Project instruction loading, approval prompt, and startup configuration.
- Closure path: Guidance enters the model prompt; individual action approval returns to the same tool call.
- Boundary reachability: Instruction loading and operator controls are part of the shipped cores.
- Why this is / is not agent-owned: Applying instructions and approving an individual effect do not provide a route for a policy-level matter to reach and return from ultimate authority.
- Evidence: [rust/ARCHITECTURE.md](https://github.com/tdotlab/barb/blob/1c911d0a549c99135a67a5a584df556442d47548/rust/ARCHITECTURE.md#L125-L138), [c/ARCHITECTURE.md](https://github.com/tdotlab/barb/blob/1c911d0a549c99135a67a5a584df556442d47548/c/ARCHITECTURE.md#L114-L127), [rust/core/src/agent.rs](https://github.com/tdotlab/barb/blob/1c911d0a549c99135a67a5a584df556442d47548/rust/core/src/agent.rs#L970-L992), [README.md](https://github.com/tdotlab/barb/blob/1c911d0a549c99135a67a5a584df556442d47548/README.md#L1-L19)
- Basis: structural
- Confidence: medium
- Caveats: Repository maintainers govern implementation outside the active CLI instance.

### Absence scope

- Surfaces inspected: Project instructions, CLI configuration, prompt assembly and operator approvals.
- Plausible first-party paths checked: Checked for in-session policy change, escalation to a parent, and operational application of an authoritative identity decision.
- Why no material first-party path remains: Project text is loaded as guidance and approval is action-local. No explicit identity-policy feedback path was found.

## Recursion

Rust and C are alternate implementations. A background OS process is a tool effect of one recursion, and its completion re-enters that recursion by an event.

## Variety and escalation

Errors return in tool results. Need for human permission is surfaced before guarded effects, and cancellation and turn bounds constrain the subsequent request loop.

## Evidence gaps

Static source assessment. No model endpoint, terminal platform or RingTail image was run.
