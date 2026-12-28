---
harness_id: agent-runtime-sharmis-tp
project_name: Agent Runtime (sharmis-tp)
repository: https://github.com/sharmis-tp/agent-runtime
review_ref: d1ebb252ec9fe2b92b45dd894ebdf90a296d672a
reviewed_at: 2026-12-24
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

# Agent Runtime (sharmis-tp)

## Review boundary

- System in focus: Rust agent-runtime crate (configured Runtime and Agent)
- Purpose and identity: Execute model-directed tasks with crash-recoverable side effects and cost accounting.
- Relevant environment: Configured provider, tool implementations, journal filesystem, caller and model service.
- Standard-distribution boundary: First-party Rust state/runtime, providers, toolbox, journal/replay and eval API.
- Credited operating / distribution surfaces: Runtime::run, optional Claude provider, memory/file journal, runtime tests as witness; offline eval API assessed separately for limits.
- Adjacent first-party surfaces excluded from ownership: CI, benchmarks, examples/tests and developer version selection; external model/tool services.
- First-party operating / deployment modes considered: Ordinary live/provider-agnostic run, crash/resume, deterministic replay and offline evaluation suite.
- Recursion level: One runtime instance with independent per-input runs, no wider caller organization.
- Reviewed revision: d1ebb252ec9fe2b92b45dd894ebdf90a296d672a
- Observation date: 2026-12-24
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

State is folded from a durable sequence of Started, ModelReplied, ToolsStarted, ToolFinished and Finished events. Runtime drives provider requests, records replies before effects, executes model-selected typed tools concurrently, returns results in original call order, and reports final answer/stop. Resume matches agent/input/tools and preserves interrupted side-effect uncertainty. Evaluation separately schedules trials, grades Reports and computes intervals.

## Operational model

Each run is one model-directed operating unit. Multiple runs share a configured semaphore; deterministic state, retry and cost limits support execution. Provider and tool implementations are dependencies, not separate first-party operating units. Evaluation can observe model performance but does not manage ongoing decisions.

## S1 — Operations

- State: A
- Function: Complete a configured user task with model-selected tools and answer.
- Disturbance / variety regulated: Task input, provider responses, tool output and interrupted effects.
- Decisive decision or feedback right: Choose tool action, arguments, recovery response and termination text.
- Decision owner: Configured provider-backed model.
- Supporting / enforcement mechanisms: State.next, Runtime.drive, Toolbox, durable journal and retry/limit logic.
- Closure path: Model reply recorded → model-selected tool calls journaled and executed → ordered results returned in next request; EndTurn produces Report.
- Boundary reachability: Runtime::new(Provider).tools(...).run(...), shipped Claude adapter and recovery/runtime test compositions.
- Why this is / is not agent-owned: Model chooses the discretionary task actions; pure State and runtime carry out and record them.
- Evidence: [src/runtime.rs](https://github.com/sharmis-tp/agent-runtime/blob/d1ebb252ec9fe2b92b45dd894ebdf90a296d672a/src/runtime.rs); [src/state.rs](https://github.com/sharmis-tp/agent-runtime/blob/d1ebb252ec9fe2b92b45dd894ebdf90a296d672a/src/state.rs); [src/claude.rs](https://github.com/sharmis-tp/agent-runtime/blob/d1ebb252ec9fe2b92b45dd894ebdf90a296d672a/src/claude.rs); [src/tool.rs](https://github.com/sharmis-tp/agent-runtime/blob/d1ebb252ec9fe2b92b45dd894ebdf90a296d672a/src/tool.rs); [tests/runtime.rs](https://github.com/sharmis-tp/agent-runtime/blob/d1ebb252ec9fe2b92b45dd894ebdf90a296d672a/tests/runtime.rs); [tests/recovery.rs](https://github.com/sharmis-tp/agent-runtime/blob/d1ebb252ec9fe2b92b45dd894ebdf90a296d672a/tests/recovery.rs)
- Basis: structural
- Confidence: high
- Caveats: Pinned source and tests inspected; no live provider call claimed.

## S2 — Coordination

- State: —
- Function: Attenuate actual interference among independent S1 units.
- Disturbance / variety regulated: Simultaneous model requests compete for provider capacity; parallel calls can complete out of order.
- Decisive decision or feedback right: Only configured cap, fixed permit allocation and output ordering.
- Decision owner: Deterministic semaphore and per-run state, caller specifies limits.
- Supporting / enforcement mechanisms: Runtime clones share Arc<Semaphore>; buffer_unordered with parallel_tools; ordered return_results.
- Closure path: Permit release permits waiting calls; results return to their requesting model. No discretionary conflict feedback between S1 units.
- Why this is / is not agent-owned: Shared-capacity enforcement persists without an agent coordinator. Parallel tools are subordinate actions, and separate runs have no coordination decision relation.
- Evidence: [src/runtime.rs](https://github.com/sharmis-tp/agent-runtime/blob/d1ebb252ec9fe2b92b45dd894ebdf90a296d672a/src/runtime.rs); [src/state.rs](https://github.com/sharmis-tp/agent-runtime/blob/d1ebb252ec9fe2b92b45dd894ebdf90a296d672a/src/state.rs); [tests/runtime.rs](https://github.com/sharmis-tp/agent-runtime/blob/d1ebb252ec9fe2b92b45dd894ebdf90a296d672a/tests/runtime.rs); [docs/architecture.md](https://github.com/sharmis-tp/agent-runtime/blob/d1ebb252ec9fe2b92b45dd894ebdf90a296d672a/docs/architecture.md)
- Basis: structural
- Confidence: high
- Caveats: Pinned source and tests inspected; no live provider call claimed.

### Absence scope

- Surfaces inspected: Runtime clone/shared calls, tool concurrency/order, tests of cross-run cap and multiple tools.
- Plausible first-party paths checked: Checked shared provider capacity, independent runs and parallel tools as bounded conflict witnesses; only deterministic throttling/ordering, not function-specific agent coordination.
- Why no material first-party path remains: Shared-capacity enforcement persists without an agent coordinator. Parallel tools are subordinate actions, and separate runs have no coordination decision relation.

## S3 — Current control

- State: —
- Function: Regulate current aggregate resources, priorities and commitments.
- Disturbance / variety regulated: Cost, token, latency, failures, concurrency and potential interruption.
- Decisive decision or feedback right: Static caller configuration and deterministic ceilings; no aggregate discretionary adjustment.
- Decision owner: Caller initially chooses Limits/Retry and cap; runtime enforces.
- Supporting / enforcement mechanisms: Limits, report and tracing; journal mismatches fail closed; shared semaphore.
- Closure path: Stop report or error; caller may re-run same journal with matching agent. No packaged whole-current corrective control loop.
- Why this is / is not agent-owned: Metering and timeout/retry enforcement do not decide resource tradeoffs for a whole set of S1 units. A resumed run cannot silently change its agent.
- Evidence: [src/runtime.rs](https://github.com/sharmis-tp/agent-runtime/blob/d1ebb252ec9fe2b92b45dd894ebdf90a296d672a/src/runtime.rs); [src/state.rs](https://github.com/sharmis-tp/agent-runtime/blob/d1ebb252ec9fe2b92b45dd894ebdf90a296d672a/src/state.rs); [src/cost.rs](https://github.com/sharmis-tp/agent-runtime/blob/d1ebb252ec9fe2b92b45dd894ebdf90a296d672a/src/cost.rs); [tests/runtime.rs](https://github.com/sharmis-tp/agent-runtime/blob/d1ebb252ec9fe2b92b45dd894ebdf90a296d672a/tests/runtime.rs); [tests/recovery.rs](https://github.com/sharmis-tp/agent-runtime/blob/d1ebb252ec9fe2b92b45dd894ebdf90a296d672a/tests/recovery.rs)
- Basis: structural
- Confidence: high
- Caveats: Pinned source and tests inspected; no live provider call claimed.

### Absence scope

- Surfaces inspected: Limit constructors, run report, restart checks, shared permit and retry paths.
- Plausible first-party paths checked: Checked parent runtime/limit selection, recovery and reporting for aggregate view and returned intervention; they initialize or enforce one run, not ongoing discretionary current management.
- Why no material first-party path remains: Metering and timeout/retry enforcement do not decide resource tradeoffs for a whole set of S1 units. A resumed run cannot silently change its agent.

## S3* — Complementary audit

- State: —
- Function: Complementary independent audit of operations beyond routine reports.
- Disturbance / variety regulated: Possible invalid records, misleading reports or tool outcomes.
- Decisive decision or feedback right: Replay checks event consistency; eval grader judges finished reports for configured test cases.
- Decision owner: Deterministic replay and caller-supplied grader, not an empowered complementary operational auditor.
- Supporting / enforcement mechanisms: Journal, replay, agent-journal CLI, Suite, Grader and evaluation report.
- Closure path: Divergence or eval verdict is returned to caller; no present control action linked to an independently acquired operational claim.
- Why this is / is not agent-owned: Replay reuses recorded responses without actual tool/model I/O. Evaluation reads ordinary Reports and is separate offline evaluation rather than an independent S3* feedback loop.
- Evidence: [src/replay.rs](https://github.com/sharmis-tp/agent-runtime/blob/d1ebb252ec9fe2b92b45dd894ebdf90a296d672a/src/replay.rs); [src/journal.rs](https://github.com/sharmis-tp/agent-runtime/blob/d1ebb252ec9fe2b92b45dd894ebdf90a296d672a/src/journal.rs); [src/eval.rs](https://github.com/sharmis-tp/agent-runtime/blob/d1ebb252ec9fe2b92b45dd894ebdf90a296d672a/src/eval.rs); [docs/evaluation.md](https://github.com/sharmis-tp/agent-runtime/blob/d1ebb252ec9fe2b92b45dd894ebdf90a296d672a/docs/evaluation.md); [tests/recovery.rs](https://github.com/sharmis-tp/agent-runtime/blob/d1ebb252ec9fe2b92b45dd894ebdf90a296d672a/tests/recovery.rs)
- Basis: structural
- Confidence: high
- Caveats: Pinned source and tests inspected; no live provider call claimed.

### Absence scope

- Surfaces inspected: Replay, journal CLI and tamper test; eval grading/report API.
- Plausible first-party paths checked: Checked separate grader, recording integrity and baseline regression for independent operational access and return into current control. No first-party audit closure exists in runtime mode.
- Why no material first-party path remains: Replay reuses recorded responses without actual tool/model I/O. Evaluation reads ordinary Reports and is separate offline evaluation rather than an independent S3* feedback loop.

## S4 — Intelligence

- State: —
- Function: Prospective intelligence and adoption of future capability choices.
- Disturbance / variety regulated: Potential new providers, changed task distributions and model regressions.
- Decisive decision or feedback right: Compare configured suites and report regressions; no shipped option-selection and adoption.
- Decision owner: Caller configures and interprets external tests.
- Supporting / enforcement mechanisms: EvalReport.regressions, Suite and serialized reports; provider interface.
- Closure path: Offline benchmark produces report; no first-party capability update consumes it.
- Why this is / is not agent-owned: Even though prospective version experiments can be implemented by a developer, the shipped suite gives evaluation observations, not an operational S4 adaptation decision returned into capability.
- Evidence: [src/eval.rs](https://github.com/sharmis-tp/agent-runtime/blob/d1ebb252ec9fe2b92b45dd894ebdf90a296d672a/src/eval.rs); [docs/evaluation.md](https://github.com/sharmis-tp/agent-runtime/blob/d1ebb252ec9fe2b92b45dd894ebdf90a296d672a/docs/evaluation.md); [src/runtime.rs](https://github.com/sharmis-tp/agent-runtime/blob/d1ebb252ec9fe2b92b45dd894ebdf90a296d672a/src/runtime.rs); [examples/eval.rs](https://github.com/sharmis-tp/agent-runtime/blob/d1ebb252ec9fe2b92b45dd894ebdf90a296d672a/examples/eval.rs)
- Basis: structural
- Confidence: high
- Caveats: Pinned source and tests inspected; no live provider call claimed.

### Absence scope

- Surfaces inspected: Evaluation suite and confidence interval comparison; runtime provider and limit config.
- Plausible first-party paths checked: Checked if regression reports choose and enact future runtime configurations, including parent return. No such packaged route is shipped.
- Why no material first-party path remains: Even though prospective version experiments can be implemented by a developer, the shipped suite gives evaluation observations, not an operational S4 adaptation decision returned into capability.

## S5 — Policy

- State: —
- Function: Resolve identity and ultimate-policy tensions at runtime boundary.
- Disturbance / variety regulated: Policy/identity question distinct from one task's prompt or limits.
- Decisive decision or feedback right: No ultimate policy deliberation/return loop.
- Decision owner: Caller supplies Agent system and limits before run.
- Supporting / enforcement mechanisms: Agent configuration, journal Started and mismatch checking, interrupt policy.
- Closure path: Configured prompt and tools govern that run; resumption checks equality.
- Why this is / is not agent-owned: Static user-selected settings and repeatability policy do not constitute a legitimate parent or agent identity-level decision process.
- Evidence: [src/runtime.rs](https://github.com/sharmis-tp/agent-runtime/blob/d1ebb252ec9fe2b92b45dd894ebdf90a296d672a/src/runtime.rs); [src/state.rs](https://github.com/sharmis-tp/agent-runtime/blob/d1ebb252ec9fe2b92b45dd894ebdf90a296d672a/src/state.rs); [src/event.rs](https://github.com/sharmis-tp/agent-runtime/blob/d1ebb252ec9fe2b92b45dd894ebdf90a296d672a/src/event.rs); [src/tool.rs](https://github.com/sharmis-tp/agent-runtime/blob/d1ebb252ec9fe2b92b45dd894ebdf90a296d672a/src/tool.rs)
- Basis: structural
- Confidence: high
- Caveats: Pinned source and tests inspected; no live provider call claimed.

### Absence scope

- Surfaces inspected: Agent setup, started event, run recovery identity matching and interruption policy.
- Plausible first-party paths checked: Checked system prompt, per-tool interruption decision, restart and external caller config for ultimate-policy issues and authoritative returned decisions.
- Why no material first-party path remains: Static user-selected settings and repeatability policy do not constitute a legitimate parent or agent identity-level decision process.

## Recursion

Independent runs have separate journals; shared concurrency is a runtime boundary, not a nested viable organization.

## Variety and escalation

Observed results and interrupted-effect warnings return to the model. Timeout, token/cost ceilings and retry bounds attenuate local execution variety; outcome/error returns to caller, not an evidenced organizational escalation channel.

## Evidence gaps

No live Claude/provider execution or tests rerun. Tool and caller specifics are external; source evidence and inspected first-party tests support structural judgments.
