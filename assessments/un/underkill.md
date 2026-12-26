---
harness_id: underkill
project_name: Underkill
repository: https://github.com/lanesket/underkill-agent
review_ref: a85cdd8fe2c27997965604c28a58907115ced0bd
reviewed_at: 2026-12-26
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

# Underkill

## Review boundary

- System in focus: Underkill terminal coding agent, its model/tool loop and local session management.
- Purpose and identity: Execute user-directed repository work in a terminal and return an answer with test results when available.
- Relevant environment: Local working tree, Bash process, configured OpenAI-compatible provider and operator.
- Standard-distribution boundary: First-party CLI, Rust loop, provider and notebook-like journal, terminal operator modes.
- Credited operating / distribution surfaces: CLI prompt mode, piped input, interactive REPL, named session re-entry and optional command approval.
- Adjacent first-party surfaces excluded from ownership: SWE-bench trial harness, Harbor evaluator, upstream model service, release fixtures and manual evaluation review.
- First-party operating / deployment modes considered: Interactive and direct-task invocation, ordinary shell and terminal --ask mode, model switch and resumed history.
- Recursion level: One user-run coding session with one productive model role.
- Reviewed revision: a85cdd8fe2c27997965604c28a58907115ced0bd
- Observation date: 2026-12-26
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The CLI parses task/session/approval options, opens one Session, picks a provider Model and calls agent::turn for each task. The loop presents Bash and context compaction, validates one model tool request, executes Bash in the session directory, returns the result to the same conversation and ends on the model's answer or bound. Journal checkpoints hold retained context and interrupted tool state. The terminal offers display, command confirmation and session/model switching. The separate evaluation wrapper invokes the CLI and scores externally; model benchmark data do not flow back into the agent as governing decisions.

Primary architecture sources: [src/main.rs](https://github.com/lanesket/underkill-agent/blob/a85cdd8fe2c27997965604c28a58907115ced0bd/src/main.rs) · [src/agent.rs](https://github.com/lanesket/underkill-agent/blob/a85cdd8fe2c27997965604c28a58907115ced0bd/src/agent.rs) · [src/session.rs](https://github.com/lanesket/underkill-agent/blob/a85cdd8fe2c27997965604c28a58907115ced0bd/src/session.rs) · [src/model.rs](https://github.com/lanesket/underkill-agent/blob/a85cdd8fe2c27997965604c28a58907115ced0bd/src/model.rs) · [src/shell.rs](https://github.com/lanesket/underkill-agent/blob/a85cdd8fe2c27997965604c28a58907115ced0bd/src/shell.rs) · [src/terminal.rs](https://github.com/lanesket/underkill-agent/blob/a85cdd8fe2c27997965604c28a58907115ced0bd/src/terminal.rs) · [docs/loop.md](https://github.com/lanesket/underkill-agent/blob/a85cdd8fe2c27997965604c28a58907115ced0bd/docs/loop.md) · [docs/evaluation.md](https://github.com/lanesket/underkill-agent/blob/a85cdd8fe2c27997965604c28a58907115ced0bd/docs/evaluation.md).

## Operational model

One model chooses how to inspect, edit and test a working tree. Shell execution and saved history let it act and respond to actual output. The operator owns the task and can approve shell requests in the optional mode. Compaction compresses representation of the current task; it does not select a new task, policy or agent.

## S1 — Operations

- State: A
- Function: Transform a repository work request into a terminal outcome, optionally including code edits and checks.
- Disturbance / variety regulated: Unknown files, implementation choices, results and failures after executing commands.
- Decisive decision or feedback right: Select the next command, revise the approach when results fail and choose when to answer.
- Decision owner: The provider model instantiated by the normal CLI for one session.
- Supporting / enforcement mechanisms: Application validates a single call, routes it to the shell or compactor, returns outputs and caps steps/time.
- Closure path: CLI task to Model request, model-selected Bash execution, result appended to Session and supplied to the following model request, then final answer.
- Boundary reachability: main invokes agent::turn with Model::new and the terminal Environment in both direct-task and interactive paths.
- Why this is / is not agent-owned: Without the model the CLI can run commands and save records, but cannot select the productive sequence or synthesize the response.
- Evidence: [src/main.rs](https://github.com/lanesket/underkill-agent/blob/a85cdd8fe2c27997965604c28a58907115ced0bd/src/main.rs) · [src/agent.rs#L51-L127](https://github.com/lanesket/underkill-agent/blob/a85cdd8fe2c27997965604c28a58907115ced0bd/src/agent.rs#L51-L127) · [src/model.rs](https://github.com/lanesket/underkill-agent/blob/a85cdd8fe2c27997965604c28a58907115ced0bd/src/model.rs) · [src/terminal.rs](https://github.com/lanesket/underkill-agent/blob/a85cdd8fe2c27997965604c28a58907115ced0bd/src/terminal.rs) · [docs/loop.md](https://github.com/lanesket/underkill-agent/blob/a85cdd8fe2c27997965604c28a58907115ced0bd/docs/loop.md) · [tests/cli.rs](https://github.com/lanesket/underkill-agent/blob/a85cdd8fe2c27997965604c28a58907115ced0bd/tests/cli.rs)
- Basis: structural
- Confidence: high
- Caveats: Pinned source and shipping boundaries were inspected. Live provider behavior was not exercised.

## S2 — Coordination

- State: —
- Function: Potential coordination between distinct productive units.
- Disturbance / variety regulated: Command overlap or repeated command results within one coding conversation.
- Decisive decision or feedback right: No first-party decision path for reconciling independent productive units.
- Decision owner: One model with serial tool calls.
- Supporting / enforcement mechanisms: Single-call validation, prompt constraints and repeated-result notice.
- Closure path: A result is returned to the same model, not to an inter-unit regulator.
- Boundary reachability: The shipped CLI starts one model conversation and gives it Bash and compact.
- Why this is / is not agent-owned: Parallel work inside a single shell script does not instantiate independently accountable agent units.
- Evidence: [src/agent.rs](https://github.com/lanesket/underkill-agent/blob/a85cdd8fe2c27997965604c28a58907115ced0bd/src/agent.rs) · [src/model.rs](https://github.com/lanesket/underkill-agent/blob/a85cdd8fe2c27997965604c28a58907115ced0bd/src/model.rs) · [src/main.rs](https://github.com/lanesket/underkill-agent/blob/a85cdd8fe2c27997965604c28a58907115ced0bd/src/main.rs) · [docs/loop.md](https://github.com/lanesket/underkill-agent/blob/a85cdd8fe2c27997965604c28a58907115ced0bd/docs/loop.md)
- Basis: structural
- Confidence: high
- Caveats: Pinned source and shipping boundaries were inspected. Live provider behavior was not exercised.

### Absence scope

- Surfaces inspected: CLI modes, model loop, tool validation and shell behavior.
- Plausible first-party paths checked: Checked multicommand shell execution, session switching and repeated-call feedback for distinct units and reconciliation.
- Why no material first-party path remains: Each is a call or conversation under one S1 model; no supported interaction-specific coordination function remains.

## S3 — Inside-and-now control

- State: —
- Function: Potential current control of whole-system commitments and resources.
- Disturbance / variety regulated: Context pressure, stale sessions and shell actions requiring a local decision.
- Decisive decision or feedback right: The operator can approve a command, interrupt, reopen or switch model. No whole-system current-control decision path is supplied.
- Decision owner: Operator for local choices, deterministic runtime for bounds and one model for current coding work.
- Supporting / enforcement mechanisms: Terminal ask mode, status/interrupt, model directory, context limit and turn ceiling.
- Closure path: A command decision or changed model affects a single conversation; CLI exposes no wider active commitment loop.
- Boundary reachability: The terminal handlers accept discrete session/model actions and per-command confirmation.
- Why this is / is not agent-owned: Per-action consent or replacing a provider for one session is bounded operational control without a current governing view and return.
- Evidence: [src/main.rs](https://github.com/lanesket/underkill-agent/blob/a85cdd8fe2c27997965604c28a58907115ced0bd/src/main.rs) · [src/terminal.rs](https://github.com/lanesket/underkill-agent/blob/a85cdd8fe2c27997965604c28a58907115ced0bd/src/terminal.rs) · [src/agent.rs](https://github.com/lanesket/underkill-agent/blob/a85cdd8fe2c27997965604c28a58907115ced0bd/src/agent.rs) · [src/session.rs](https://github.com/lanesket/underkill-agent/blob/a85cdd8fe2c27997965604c28a58907115ced0bd/src/session.rs) · [docs/usage.md](https://github.com/lanesket/underkill-agent/blob/a85cdd8fe2c27997965604c28a58907115ced0bd/docs/usage.md)
- Basis: structural
- Confidence: high
- Caveats: Pinned source and shipping boundaries were inspected. Live provider behavior was not exercised.

### Absence scope

- Surfaces inspected: Interactive CLI commands, resume/interrupt, command consent, status and resource limits.
- Plausible first-party paths checked: Checked whether model switch and continuation are actuated from a whole-current commitment view or whether model can govern additional resources or units.
- Why no material first-party path remains: Controls cover one session choice or tool request. Neither agent nor operator has a supported whole-current intervention loop at the assessed boundary.

## S3* — Complementary audit

- State: —
- Function: Potential complementary direct check of delivered changes with findings returned to control.
- Disturbance / variety regulated: Builder self-reported correctness and discrepancies visible only in tests or artifacts.
- Decisive decision or feedback right: No separate shipped runtime actor receives complementary evidence and returns corrective findings.
- Decision owner: The same model performs its own checks. Separate benchmark tooling measures completed outputs.
- Supporting / enforcement mechanisms: Model prompt requests testing. The session journal records calls and the evaluation harness scores trials.
- Closure path: Shell test feedback reaches the originating agent as ordinary S1. Benchmark measurements return to the experimenter.
- Boundary reachability: Runtime has only Bash and compact; the benchmark wrapper runs a different evaluation path.
- Why this is / is not agent-owned: In-session testing and independent checking by an external benchmark do not supply a first-party complementary judgment-return loop.
- Evidence: [src/agent.rs](https://github.com/lanesket/underkill-agent/blob/a85cdd8fe2c27997965604c28a58907115ced0bd/src/agent.rs) · [src/session.rs](https://github.com/lanesket/underkill-agent/blob/a85cdd8fe2c27997965604c28a58907115ced0bd/src/session.rs) · [docs/evaluation.md](https://github.com/lanesket/underkill-agent/blob/a85cdd8fe2c27997965604c28a58907115ced0bd/docs/evaluation.md) · [benchmarks/adapter.py](https://github.com/lanesket/underkill-agent/blob/a85cdd8fe2c27997965604c28a58907115ced0bd/benchmarks/adapter.py) · [benchmarks/verified.py](https://github.com/lanesket/underkill-agent/blob/a85cdd8fe2c27997965604c28a58907115ced0bd/benchmarks/verified.py)
- Basis: structural
- Confidence: high
- Caveats: Pinned source and shipping boundaries were inspected. Live provider behavior was not exercised.

### Absence scope

- Surfaces inspected: Agent loop, journal, benchmark adapter and evaluation report.
- Plausible first-party paths checked: Checked whether verifier or replay independently obtains artifacts and initiates correction in ordinary operation.
- Why no material first-party path remains: Replay and scoring are experiment/diagnostic paths. No first-party corrective audit handoff to runtime is shown.

## S4 — Outside-and-then intelligence

- State: —
- Function: Potential sensing and adaptation of later organizational capability.
- Disturbance / variety regulated: Future task needs, changing provider capabilities or recurring failure over sessions.
- Decisive decision or feedback right: No supported owner develops and adopts a durable capability option from external/future evidence.
- Decision owner: User provides local guidance and model choice; same model summarizes present task.
- Supporting / enforcement mechanisms: Catalog, prompt file loading, session checkpoints and provider switching.
- Closure path: History and skills can inform new calls; no capability adaptation decision-and-return is implemented.
- Boundary reachability: Runtime exposes no learning/release mechanism beyond retained interaction state and operator inputs.
- Why this is / is not agent-owned: The model controls its task representation but compaction does not alter shipped operational capacity.
- Evidence: [src/catalog.rs](https://github.com/lanesket/underkill-agent/blob/a85cdd8fe2c27997965604c28a58907115ced0bd/src/catalog.rs) · [src/session.rs](https://github.com/lanesket/underkill-agent/blob/a85cdd8fe2c27997965604c28a58907115ced0bd/src/session.rs) · [src/main.rs](https://github.com/lanesket/underkill-agent/blob/a85cdd8fe2c27997965604c28a58907115ced0bd/src/main.rs) · [src/agent.rs](https://github.com/lanesket/underkill-agent/blob/a85cdd8fe2c27997965604c28a58907115ced0bd/src/agent.rs) · [docs/evaluation.md](https://github.com/lanesket/underkill-agent/blob/a85cdd8fe2c27997965604c28a58907115ced0bd/docs/evaluation.md)
- Basis: structural
- Confidence: high
- Caveats: Pinned source and shipping boundaries were inspected. Live provider behavior was not exercised.

### Absence scope

- Surfaces inspected: Model discovery and switch, AGENTS and skills loading, retained context, evaluation and replay.
- Plausible first-party paths checked: Checked whether compaction, provider discovery or trial evidence yields a decided capability change in subsequent operation.
- Why no material first-party path remains: These retrieve configuration, preserve task facts or measure outcomes. No first-party prospective capability choice and adoption follows.

## S5 — Policy and identity

- State: —
- Function: Potential resolution of identity-level policy disputes.
- Disturbance / variety regulated: Conflicting purpose or rules across a user task and its operating context.
- Decisive decision or feedback right: No surfaced ultimate-policy query is resolved and returned by a legitimate authority.
- Decision owner: Runtime loads a prompt and local instructions. Operator grants command-specific consent.
- Supporting / enforcement mechanisms: Built-in prompt, loaded project instructions, command-approval mode.
- Closure path: Rules are input to operating calls. Command consent permits or rejects an individual action.
- Boundary reachability: The interactive shell has no identity or policy deliberation route.
- Why this is / is not agent-owned: Editing local instructions outside the run, or accepting a Bash request, is not a shipped ultimate-policy loop.
- Evidence: [src/main.rs](https://github.com/lanesket/underkill-agent/blob/a85cdd8fe2c27997965604c28a58907115ced0bd/src/main.rs) · [src/agent.rs](https://github.com/lanesket/underkill-agent/blob/a85cdd8fe2c27997965604c28a58907115ced0bd/src/agent.rs) · [src/session.rs](https://github.com/lanesket/underkill-agent/blob/a85cdd8fe2c27997965604c28a58907115ced0bd/src/session.rs) · [src/terminal.rs](https://github.com/lanesket/underkill-agent/blob/a85cdd8fe2c27997965604c28a58907115ced0bd/src/terminal.rs) · [docs/usage.md](https://github.com/lanesket/underkill-agent/blob/a85cdd8fe2c27997965604c28a58907115ced0bd/docs/usage.md)
- Basis: structural
- Confidence: high
- Caveats: Pinned source and shipping boundaries were inspected. Live provider behavior was not exercised.

### Absence scope

- Surfaces inspected: CLI entry, built-in prompt, AGENTS loading, optional approval and session commands.
- Plausible first-party paths checked: Checked whether ordinary command approval or editable guidance becomes an authoritative mission or governance decision fed back into a runtime policy process.
- Why no material first-party path remains: The configuration is supplied up front and command decisions remain local; no policy escalation and authoritative return is supplied.

## Recursion

The session encloses one productive role and its tools. Shell subprocesses or saved sessions do not establish independently viable nested organizations.

## Variety and escalation

The model can change approach when shell output differs from expectations. Validation, timeout, strict tool turns and compaction limit noise. The operator sees interrupted actions and can resume. No separate routed algedonic control channel is established.

## Evidence gaps

Evidence comes from the immutable Rust source, CLI tests as shipped and evaluation documentation. The provider and candidate tests were not run for this assessment. The upstream benchmark summarizes trials under its own boundaries and does not substantiate all provider modes or platform isolation guarantees.
