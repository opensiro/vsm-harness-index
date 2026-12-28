---
harness_id: local-agent-harness-jorden-parker
project_name: Local Agent Harness (jorden-parker)
repository: https://github.com/jorden-parker/local-agent-harness
review_ref: 641f483b86f9cdd7728853c125639de492910970
reviewed_at: 2026-12-14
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
# Local Agent Harness (jorden-parker)

## Review boundary

- System in focus: Shipped one-shot local Ollama coding harness.
- Purpose and identity: Complete a coding task against one git target with six tools and optional human confirmation.
- Relevant environment: Local operator, target git repository, Ollama model endpoint, filesystem and shell.
- Standard-distribution boundary: bin/harness.js, package scripts, src CLI, run state, backend, tool set, gate and terminal view.
- Credited operating / distribution surfaces: CLI, runTask, oneTurn, actual tool execution, OllamaBackend, log and confirmation modes.
- Adjacent first-party surfaces excluded from ownership: Developer plans, prototype, tests and TUI research are not runtime organizational actors.
- First-party operating / deployment modes considered: Normal confirmation, per-tool allow for run, --yolo, configured local/allowlisted backend.
- Recursion level: One CLI run; no viable nested agent organization established.
- Reviewed revision: 641f483b86f9cdd7728853c125639de492910970
- Observation date: 2026-12-14
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

CLI resolves model and target, checks configuration, opens a local JSONL log, constructs prompt and TUI, and calls runTask with OllamaBackend. Each model turn yields calls or final text; gate and confirmation control each call; actual tool outcomes enter next model messages. State caps iterations and failures, and the backend has a timeout. No replay or eval-driven capability adaptation is shipped at the pin; plans explicitly identify these as TODO. [README.md](https://github.com/jorden-parker/local-agent-harness/blob/641f483b86f9cdd7728853c125639de492910970/README.md); [package.json](https://github.com/jorden-parker/local-agent-harness/blob/641f483b86f9cdd7728853c125639de492910970/package.json); [src/cli.ts](https://github.com/jorden-parker/local-agent-harness/blob/641f483b86f9cdd7728853c125639de492910970/src/cli.ts); [src/run/run-loop.ts](https://github.com/jorden-parker/local-agent-harness/blob/641f483b86f9cdd7728853c125639de492910970/src/run/run-loop.ts); [src/run/run-state.ts](https://github.com/jorden-parker/local-agent-harness/blob/641f483b86f9cdd7728853c125639de492910970/src/run/run-state.ts); [src/backend/ollama-backend.ts](https://github.com/jorden-parker/local-agent-harness/blob/641f483b86f9cdd7728853c125639de492910970/src/backend/ollama-backend.ts); [src/log/run-log.ts](https://github.com/jorden-parker/local-agent-harness/blob/641f483b86f9cdd7728853c125639de492910970/src/log/run-log.ts); [plans/README.md](https://github.com/jorden-parker/local-agent-harness/blob/641f483b86f9cdd7728853c125639de492910970/plans/README.md)

## Operational model

One model-driven actor chooses its coding steps. File and shell tools, TUI and gates are support. Operator decisions authorize selected actions, not autonomous metasystem ownership.

## S1 — Operations

- State: A
- Function: Carry out a coding task in one target repository.
- Disturbance / variety regulated: Unknown repository state, tool failures and operator declines.
- Decisive decision or feedback right: Model selects tool calls or final answer using previous outcomes.
- Decision owner: Ollama-backed coding agent.
- Supporting / enforcement mechanisms: Tool definitions, gate, execution, timeout, failure cap and run log.
- Closure path: oneTurn sends messages and tools to backend; collectReply returns calls; handleToolCall appends actual tool result or decline; next model turn uses it.
- Boundary reachability: CLI constructs OllamaBackend and calls runTask, with tool implementation and view wired by distribution.
- Why this is / is not agent-owned: The model determines the action sequence; human confirmation of selected actions is not replacement of that sequence.
- Evidence: [src/cli.ts](https://github.com/jorden-parker/local-agent-harness/blob/641f483b86f9cdd7728853c125639de492910970/src/cli.ts); [src/run/run-loop.ts](https://github.com/jorden-parker/local-agent-harness/blob/641f483b86f9cdd7728853c125639de492910970/src/run/run-loop.ts); [src/run/run-state.ts](https://github.com/jorden-parker/local-agent-harness/blob/641f483b86f9cdd7728853c125639de492910970/src/run/run-state.ts); [src/backend/ollama-backend.ts](https://github.com/jorden-parker/local-agent-harness/blob/641f483b86f9cdd7728853c125639de492910970/src/backend/ollama-backend.ts); [src/tools/execute-tool.ts](https://github.com/jorden-parker/local-agent-harness/blob/641f483b86f9cdd7728853c125639de492910970/src/tools/execute-tool.ts); [test/run/run-loop.test.ts](https://github.com/jorden-parker/local-agent-harness/blob/641f483b86f9cdd7728853c125639de492910970/test/run/run-loop.test.ts); [test/live/ollama.live.test.ts](https://github.com/jorden-parker/local-agent-harness/blob/641f483b86f9cdd7728853c125639de492910970/test/live/ollama.live.test.ts)
- Basis: structural
- Confidence: high
- Caveats: Source inspection; live Ollama smoke test not executed by reviewer.

## S2 — Coordination

- State: —
- Function: No regulation of interference between distinct S1 units.
- Disturbance / variety regulated: Multiple calls or overlapping separate runs could contend for the repository.
- Decisive decision or feedback right: None established.
- Decision owner: None established.
- Supporting / enforcement mechanisms: One target per process, sequential tool processing and clean-tree launch check.
- Closure path: Calls run sequentially inside a single model conversation; clean-tree check is initial eligibility, not feedback between independent units.
- Why this is / is not agent-owned: No shipped multi-unit coordination actor or closed interference-specific relation.
- Evidence: [src/run/run-loop.ts](https://github.com/jorden-parker/local-agent-harness/blob/641f483b86f9cdd7728853c125639de492910970/src/run/run-loop.ts); [src/run/run-state.ts](https://github.com/jorden-parker/local-agent-harness/blob/641f483b86f9cdd7728853c125639de492910970/src/run/run-state.ts); [src/git/target-directory.ts](https://github.com/jorden-parker/local-agent-harness/blob/641f483b86f9cdd7728853c125639de492910970/src/git/target-directory.ts); [src/cli.ts](https://github.com/jorden-parker/local-agent-harness/blob/641f483b86f9cdd7728853c125639de492910970/src/cli.ts); [README.md](https://github.com/jorden-parker/local-agent-harness/blob/641f483b86f9cdd7728853c125639de492910970/README.md)
- Basis: structural
- Confidence: high
- Caveats: Source inspection; live Ollama smoke test not executed by reviewer.

### Absence scope

- Surfaces inspected: CLI, run loop, target preparation, tool gate.
- Plausible first-party paths checked: Multiple tool calls, cross-run target contention, sequencing.
- Why no material first-party path remains: Only a single task actor and local tools; no first-party inter-S1 regulatory loop.

## S3 — Inside-and-now control

- State: —
- Function: No whole-system discretionary current control established.
- Disturbance / variety regulated: Tool failures, risky writes, run budget and interrupt.
- Decisive decision or feedback right: None beyond local task gating and fixed runtime limits.
- Decision owner: Human chooses individual confirmations; runtime enforces initial limits.
- Supporting / enforcement mechanisms: Confirmation preview, per-run allow list, --yolo, iteration/failure/timeout limits, run view.
- Closure path: Decline becomes a failed tool outcome returned to model; approval enables the requested tool or tool type for this run.
- Why this is / is not agent-owned: The approval is a local action gate and not an evidenced organizational allocation or supervision loop over the whole; no parent S3 closure.
- Evidence: [src/cli.ts](https://github.com/jorden-parker/local-agent-harness/blob/641f483b86f9cdd7728853c125639de492910970/src/cli.ts); [src/cli-args.ts](https://github.com/jorden-parker/local-agent-harness/blob/641f483b86f9cdd7728853c125639de492910970/src/cli-args.ts); [src/run/run-loop.ts](https://github.com/jorden-parker/local-agent-harness/blob/641f483b86f9cdd7728853c125639de492910970/src/run/run-loop.ts); [src/run/run-state.ts](https://github.com/jorden-parker/local-agent-harness/blob/641f483b86f9cdd7728853c125639de492910970/src/run/run-state.ts); [src/gate/confirmer.ts](https://github.com/jorden-parker/local-agent-harness/blob/641f483b86f9cdd7728853c125639de492910970/src/gate/confirmer.ts); [src/gate/preview.ts](https://github.com/jorden-parker/local-agent-harness/blob/641f483b86f9cdd7728853c125639de492910970/src/gate/preview.ts); [README.md](https://github.com/jorden-parker/local-agent-harness/blob/641f483b86f9cdd7728853c125639de492910970/README.md)
- Basis: structural
- Confidence: high
- Caveats: Source inspection; live Ollama smoke test not executed by reviewer.

### Absence scope

- Surfaces inspected: Run options, state transitions, gate, TUI and CLI interruption.
- Plausible first-party paths checked: Budget ownership, permission changes, cancellation, human supervision.
- Why no material first-party path remains: Fixed per-run enforcement and individual tool approvals do not establish whole-system current-control rights.

## S3* — Complementary audit

- State: —
- Function: No sufficiently independent complementary audit established.
- Disturbance / variety regulated: Incorrect edit or final claim, hidden execution error.
- Decisive decision or feedback right: None established.
- Decision owner: Coding agent performs ordinary task verification; human can inspect preview and external diff.
- Supporting / enforcement mechanisms: Tool result and JSONL log, git status, confirmation preview and tests.
- Closure path: Same agent sees tool output and can run tests; log written, no independent judgment path reads it in operating loop.
- Why this is / is not agent-owned: Raw log availability and local diff review are not shipped claim-relative complementary audit with corrective organizational return.
- Evidence: [src/prompt/system-prompt.ts](https://github.com/jorden-parker/local-agent-harness/blob/641f483b86f9cdd7728853c125639de492910970/src/prompt/system-prompt.ts); [src/run/run-loop.ts](https://github.com/jorden-parker/local-agent-harness/blob/641f483b86f9cdd7728853c125639de492910970/src/run/run-loop.ts); [src/log/run-log.ts](https://github.com/jorden-parker/local-agent-harness/blob/641f483b86f9cdd7728853c125639de492910970/src/log/run-log.ts); [src/gate/preview.ts](https://github.com/jorden-parker/local-agent-harness/blob/641f483b86f9cdd7728853c125639de492910970/src/gate/preview.ts); [plans/005-replay-run-log.md](https://github.com/jorden-parker/local-agent-harness/blob/641f483b86f9cdd7728853c125639de492910970/plans/005-replay-run-log.md); [test/run/run-loop.test.ts](https://github.com/jorden-parker/local-agent-harness/blob/641f483b86f9cdd7728853c125639de492910970/test/run/run-loop.test.ts)
- Basis: structural
- Confidence: high
- Caveats: Source inspection; live Ollama smoke test not executed by reviewer.

### Absence scope

- Surfaces inspected: Prompt, tool outputs, confirmation and logging, tests, proposed replay plan.
- Plausible first-party paths checked: Independent log inspection, post-edit test, operator review.
- Why no material first-party path remains: Replay remains a plan; no shipped independent audit function with return into regulation.

## S4 — Outside-and-then intelligence

- State: —
- Function: No external/prospective harness capability adaptation loop.
- Disturbance / variety regulated: Model limitations, context overflow, UX and safety issues.
- Decisive decision or feedback right: None within operating boundary.
- Decision owner: User selects model/config before run; repository developers own plans.
- Supporting / enforcement mechanisms: Config, backend options, static prompt, run logs, development plans.
- Closure path: User choices enter next run as startup settings; no operational sensing/options selection/return process.
- Why this is / is not agent-owned: Planned eval and context reduction are development artifacts, not deployed adaptation; local model selection is configuration.
- Evidence: [src/config/user-config.ts](https://github.com/jorden-parker/local-agent-harness/blob/641f483b86f9cdd7728853c125639de492910970/src/config/user-config.ts); [src/config/model-choice.ts](https://github.com/jorden-parker/local-agent-harness/blob/641f483b86f9cdd7728853c125639de492910970/src/config/model-choice.ts); [src/cli.ts](https://github.com/jorden-parker/local-agent-harness/blob/641f483b86f9cdd7728853c125639de492910970/src/cli.ts); [src/prompt/system-prompt.ts](https://github.com/jorden-parker/local-agent-harness/blob/641f483b86f9cdd7728853c125639de492910970/src/prompt/system-prompt.ts); [plans/README.md](https://github.com/jorden-parker/local-agent-harness/blob/641f483b86f9cdd7728853c125639de492910970/plans/README.md); [plans/006-model-eval-spike.md](https://github.com/jorden-parker/local-agent-harness/blob/641f483b86f9cdd7728853c125639de492910970/plans/006-model-eval-spike.md); [plans/007-context-reduction.md](https://github.com/jorden-parker/local-agent-harness/blob/641f483b86f9cdd7728853c125639de492910970/plans/007-context-reduction.md)
- Basis: structural
- Confidence: high
- Caveats: Source inspection; live Ollama smoke test not executed by reviewer.

### Absence scope

- Surfaces inspected: Model selection, static prompt, log, research and plans.
- Plausible first-party paths checked: Capability evaluation, learning from prior runs, prospective policy changes.
- Why no material first-party path remains: No shipped adaptation actor or specific parent decision feedback path; eval plan is TODO.

## S5 — Policy and identity

- State: —
- Function: No ultimate-policy/identity loop established.
- Disturbance / variety regulated: Target scope, model endpoint, authorization and risk tolerance.
- Decisive decision or feedback right: None at identity level.
- Decision owner: User supplies initial flags and tool decisions; code sets constraints.
- Supporting / enforcement mechanisms: Backend allowlist, path checks, tool denylist, prompt and confirmation.
- Closure path: Flags govern the run; gate decision authorizes or declines local tool; no returned decision on identity-level conflict.
- Why this is / is not agent-owned: Config and action consent do not supply a governance process for ultimate purpose or identity.
- Evidence: [src/config/user-config.ts](https://github.com/jorden-parker/local-agent-harness/blob/641f483b86f9cdd7728853c125639de492910970/src/config/user-config.ts); [src/config/backend-url.ts](https://github.com/jorden-parker/local-agent-harness/blob/641f483b86f9cdd7728853c125639de492910970/src/config/backend-url.ts); [src/prompt/system-prompt.ts](https://github.com/jorden-parker/local-agent-harness/blob/641f483b86f9cdd7728853c125639de492910970/src/prompt/system-prompt.ts); [src/cli-args.ts](https://github.com/jorden-parker/local-agent-harness/blob/641f483b86f9cdd7728853c125639de492910970/src/cli-args.ts); [src/run/run-state.ts](https://github.com/jorden-parker/local-agent-harness/blob/641f483b86f9cdd7728853c125639de492910970/src/run/run-state.ts); [src/tools/confinement.ts](https://github.com/jorden-parker/local-agent-harness/blob/641f483b86f9cdd7728853c125639de492910970/src/tools/confinement.ts)
- Basis: structural
- Confidence: high
- Caveats: Source inspection; live Ollama smoke test not executed by reviewer.

### Absence scope

- Surfaces inspected: Config, prompt, gate and safety controls.
- Plausible first-party paths checked: Policy override, identity-level conflict and legitimate parent return.
- Why no material first-party path remains: No in-boundary identity-level feedback process; settings remain operational.

## Recursion

Single run against one repository. Other independently launched runs are not coordinated by a shipped recursive organization.

## Variety and escalation

Path/endpoint checks, denylist, previews, confirmation, bounded outputs, timeout and failure cap attenuate local operational variety. Declines and errors return to model; exceptional termination is reported to operator. Shell is not OS-sandboxed as README explicitly states.

## Evidence gaps

Pinned source and test inspection only; no live provider, tool execution, or independent secondary audit by reviewer. No verified upstream license; no source code redistribution. Absence conclusions bounded to shipped modes, not future plans.
