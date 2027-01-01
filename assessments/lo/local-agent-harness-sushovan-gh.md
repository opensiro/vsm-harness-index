---
harness_id: local-agent-harness-sushovan-gh
project_name: Local Agent Harness (sushovan-gh)
repository: https://github.com/sushovan-gh/local-agent-harness
review_ref: 8bf37f96b133b5ec151b6630d9689ed80cd4e4b5
reviewed_at: 2027-01-01
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.10
profile_version: 0.2.4
assessment_procedure_version: 0.3.10
status: included
autonomy_s1: A
autonomy_s2: —
autonomy_s3: —
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---

# Local Agent Harness (sushovan-gh)

## Review boundary

- System in focus: Local Agent Harness as a standalone Linux benchmark and live agent runtime for isolated tasks.
- Purpose and identity: Execute model-driven benchmark tasks, record model/tool behavior, and deterministically verify results and replay.
- Relevant environment: Local Ollama or compatible backend, synthetic task suites, temporary tool workspace and result store.
- Standard-distribution boundary: Packaged CLI, configured run loop, ReAct variants, tool runtime, benchmark scheduler, scorer and replay.
- Credited operating / distribution surfaces: Live record/cache via Ollama, deterministic replay, prompted or native tool calling and selection-only/baseline conditions.
- Adjacent first-party surfaces excluded from ownership: Model weights, hardware serving implementation and any external downstream product system.
- First-party operating / deployment modes considered: Live prompted/native ReAct, no-tool/selection baseline, record/replay and optional judge.
- Recursion level: One configured harness episode; benchmark grouping runs separate tasks and configurations.
- Reviewed revision: 8bf37f96b133b5ec151b6630d9689ed80cd4e4b5
- Observation date: 2027-01-01
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.10
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.10

## Repository architecture

The runner initializes a fresh tool runtime and recording context per episode, dispatches the selected interaction mode and scores completion against task rules. The CLI binds a real backend for live modes and uses checked recorded inputs in replay. [src/agent_harness/cli.py](https://github.com/sushovan-gh/local-agent-harness/blob/8bf37f96b133b5ec151b6630d9689ed80cd4e4b5/src/agent_harness/cli.py#L98-L183), [src/agent_harness/backends.py](https://github.com/sushovan-gh/local-agent-harness/blob/8bf37f96b133b5ec151b6630d9689ed80cd4e4b5/src/agent_harness/backends.py#L52-L112), [src/agent_harness/agents.py](https://github.com/sushovan-gh/local-agent-harness/blob/8bf37f96b133b5ec151b6630d9689ed80cd4e4b5/src/agent_harness/agents.py#L314-L426), [src/agent_harness/runner.py](https://github.com/sushovan-gh/local-agent-harness/blob/8bf37f96b133b5ec151b6630d9689ed80cd4e4b5/src/agent_harness/runner.py#L62-L149).

## Operational model

Prompted and native ReAct map model requests to tool actions, put their results back into the model context and stop at completion or limits. Scorers inspect terminal output, events and artifact snapshots. Published replay compares results and derived statistics against frozen data.

## S1 — Operations

- State: A
- Function: Solve benchmark tasks requiring tool observations and local effects.
- Disturbance / variety regulated: Varied tasks, intermediate tool results and invalid model output.
- Decisive decision or feedback right: Choose tools/arguments, consume results and select subsequent actions or terminal answers.
- Decision owner: Configured Ollama model operating in live prompted or native ReAct.
- Supporting / enforcement mechanisms: Built-in tools, sandbox workspace, parsers, budgets and recording context.
- Closure path: Episode task → model decides tools → runtime executes → native tool message or prompted observation → next model request.
- Boundary reachability: The packaged CLI enables the real backend in live record/cache and invokes either shipped ReAct runtime from the runner.
- Why this is / is not agent-owned: Model choices govern tool actions and revisions in the two live agent modes. Scripted replay and the no-tool baseline do not provide the autonomous witness.
- Evidence: [src/agent_harness/cli.py](https://github.com/sushovan-gh/local-agent-harness/blob/8bf37f96b133b5ec151b6630d9689ed80cd4e4b5/src/agent_harness/cli.py#L98-L183), [src/agent_harness/runner.py](https://github.com/sushovan-gh/local-agent-harness/blob/8bf37f96b133b5ec151b6630d9689ed80cd4e4b5/src/agent_harness/runner.py#L62-L90), [src/agent_harness/agents.py](https://github.com/sushovan-gh/local-agent-harness/blob/8bf37f96b133b5ec151b6630d9689ed80cd4e4b5/src/agent_harness/agents.py#L314-L426), [src/agent_harness/backends.py](https://github.com/sushovan-gh/local-agent-harness/blob/8bf37f96b133b5ec151b6630d9689ed80cd4e4b5/src/agent_harness/backends.py#L52-L107)
- Basis: structural
- Confidence: high
- Caveats: The claim concerns structurally supported agency in test environments, not benchmark score as a general capability claim.

## S2 — Coordination

- State: —
- Function: Stabilization between distinct operational units.
- Disturbance / variety regulated: Episodes and configurations can share the same model host.
- Decisive decision or feedback right: No inter-episode disturbance-specific decision and feedback relationship in the shipped runner.
- Decision owner: Benchmark runner iterates predetermined tasks and trials.
- Supporting / enforcement mechanisms: Isolated workspaces, checkpointed results and benchmark plan.
- Closure path: An episode finishes and is scored; the planner advances through fixed work.
- Boundary reachability: Checked benchmark planning, episode scheduling and runtime isolation.
- Why this is / is not agent-owned: Grouping independent episodes and sharing a backend does not make one episode adjust to another unit's changing state.
- Evidence: [src/agent_harness/benchmark.py](https://github.com/sushovan-gh/local-agent-harness/blob/8bf37f96b133b5ec151b6630d9689ed80cd4e4b5/src/agent_harness/benchmark.py#L24-L103), [src/agent_harness/runner.py](https://github.com/sushovan-gh/local-agent-harness/blob/8bf37f96b133b5ec151b6630d9689ed80cd4e4b5/src/agent_harness/runner.py#L175-L285), [src/agent_harness/cli.py](https://github.com/sushovan-gh/local-agent-harness/blob/8bf37f96b133b5ec151b6630d9689ed80cd4e4b5/src/agent_harness/cli.py#L185-L220)
- Basis: structural
- Confidence: high
- Caveats: Provider scheduling belongs to the surrounding host.

### Absence scope

- Surfaces inspected: [src/agent_harness/benchmark.py](https://github.com/sushovan-gh/local-agent-harness/blob/8bf37f96b133b5ec151b6630d9689ed80cd4e4b5/src/agent_harness/benchmark.py#L24-L103), [src/agent_harness/runner.py](https://github.com/sushovan-gh/local-agent-harness/blob/8bf37f96b133b5ec151b6630d9689ed80cd4e4b5/src/agent_harness/runner.py#L175-L285), [src/agent_harness/cli.py](https://github.com/sushovan-gh/local-agent-harness/blob/8bf37f96b133b5ec151b6630d9689ed80cd4e4b5/src/agent_harness/cli.py#L185-L220)
- Plausible first-party paths checked: Checked benchmark planning, episode scheduling and runtime isolation.
- Why no material first-party path remains: Grouping independent episodes and sharing a backend does not make one episode adjust to another unit's changing state.

## S3 — Inside-and-now control

- State: —
- Function: Current control across all active operational units.
- Disturbance / variety regulated: Current resource use and quality can vary across cases.
- Decisive decision or feedback right: No discretionary current system-wide resource or accountability decision with returned intervention.
- Decision owner: Operator selects a benchmark plan and run configuration; runtime enforces ceilings.
- Supporting / enforcement mechanisms: Fixed modes, snapshotting, audit statistics and resume conditions.
- Closure path: Checkpoint resume restores a fixed plan. Errors affect the current episode or stop the run by configuration.
- Boundary reachability: Checked CLI config, benchmark plan and score/report dispatch.
- Why this is / is not agent-owned: The runner enforces a preselected work plan and resource limits without adapting cross-case priorities or investments from current outcomes.
- Evidence: [src/agent_harness/runner.py](https://github.com/sushovan-gh/local-agent-harness/blob/8bf37f96b133b5ec151b6630d9689ed80cd4e4b5/src/agent_harness/runner.py#L175-L286), [src/agent_harness/benchmark.py](https://github.com/sushovan-gh/local-agent-harness/blob/8bf37f96b133b5ec151b6630d9689ed80cd4e4b5/src/agent_harness/benchmark.py#L61-L101), [src/agent_harness/cli.py](https://github.com/sushovan-gh/local-agent-harness/blob/8bf37f96b133b5ec151b6630d9689ed80cd4e4b5/src/agent_harness/cli.py#L114-L220)
- Basis: structural
- Confidence: high
- Caveats: Reports provide evidence for external operator decisions.

### Absence scope

- Surfaces inspected: [src/agent_harness/runner.py](https://github.com/sushovan-gh/local-agent-harness/blob/8bf37f96b133b5ec151b6630d9689ed80cd4e4b5/src/agent_harness/runner.py#L175-L286), [src/agent_harness/benchmark.py](https://github.com/sushovan-gh/local-agent-harness/blob/8bf37f96b133b5ec151b6630d9689ed80cd4e4b5/src/agent_harness/benchmark.py#L61-L101), [src/agent_harness/cli.py](https://github.com/sushovan-gh/local-agent-harness/blob/8bf37f96b133b5ec151b6630d9689ed80cd4e4b5/src/agent_harness/cli.py#L114-L220)
- Plausible first-party paths checked: Checked CLI config, benchmark plan and score/report dispatch.
- Why no material first-party path remains: The runner enforces a preselected work plan and resource limits without adapting cross-case priorities or investments from current outcomes.

## S3* — Complementary audit

- State: —
- Function: Complementary audit of an operational claim.
- Disturbance / variety regulated: An agent can claim a task completed without a matching artifact or answer.
- Decisive decision or feedback right: No distinct complementary route that acts on current operational control beyond ordinary benchmark grading.
- Decision owner: Built-in scorers check results and an optional judge rates a final answer against a reference.
- Supporting / enforcement mechanisms: Actual snapshots, tool events, expected artifacts, separate judge request and replay.
- Closure path: Scores determine the recorded benchmark result and feed reports. The answerer does not receive scorer or judge verdicts as a control input.
- Boundary reachability: Checked deterministic scorers, optional model judge, replay and manual failure review for complementary access and feedback rights.
- Why this is / is not agent-owned: These provide substantive independent measurement. They are the normal benchmark output gate, without a shipped auditor-to-current-control feedback path.
- Evidence: [src/agent_harness/runner.py](https://github.com/sushovan-gh/local-agent-harness/blob/8bf37f96b133b5ec151b6630d9689ed80cd4e4b5/src/agent_harness/runner.py#L62-L149), [src/agent_harness/scorers.py](https://github.com/sushovan-gh/local-agent-harness/blob/8bf37f96b133b5ec151b6630d9689ed80cd4e4b5/src/agent_harness/scorers.py#L222-L299), [scripts/replay_recordings.py](https://github.com/sushovan-gh/local-agent-harness/blob/8bf37f96b133b5ec151b6630d9689ed80cd4e4b5/scripts/replay_recordings.py), [docs/DESIGN.md](https://github.com/sushovan-gh/local-agent-harness/blob/8bf37f96b133b5ec151b6630d9689ed80cd4e4b5/docs/DESIGN.md#L179-L190)
- Basis: structural
- Confidence: high
- Caveats: The published run used deterministic grading. Manual failure analysis belongs to the maintainer.

### Absence scope

- Surfaces inspected: [src/agent_harness/runner.py](https://github.com/sushovan-gh/local-agent-harness/blob/8bf37f96b133b5ec151b6630d9689ed80cd4e4b5/src/agent_harness/runner.py#L62-L149), [src/agent_harness/scorers.py](https://github.com/sushovan-gh/local-agent-harness/blob/8bf37f96b133b5ec151b6630d9689ed80cd4e4b5/src/agent_harness/scorers.py#L222-L299), [scripts/replay_recordings.py](https://github.com/sushovan-gh/local-agent-harness/blob/8bf37f96b133b5ec151b6630d9689ed80cd4e4b5/scripts/replay_recordings.py), [docs/DESIGN.md](https://github.com/sushovan-gh/local-agent-harness/blob/8bf37f96b133b5ec151b6630d9689ed80cd4e4b5/docs/DESIGN.md#L179-L190)
- Plausible first-party paths checked: Checked deterministic scorers, optional model judge, replay and manual failure review for complementary access and feedback rights.
- Why no material first-party path remains: These provide substantive independent measurement. They are the normal benchmark output gate, without a shipped auditor-to-current-control feedback path.

## S4 — Outside-and-then intelligence

- State: —
- Function: Prospective outside-and-then intelligence.
- Disturbance / variety regulated: Different models or tool protocols can operate differently.
- Decisive decision or feedback right: No shipped actor decides and adopts a future capability change into current control.
- Decision owner: Maintainer interprets benchmark results and caller chooses settings.
- Supporting / enforcement mechanisms: Configurable agents/model comparison, replay and metrics.
- Closure path: Comparisons are emitted for interpretation. Subsequent runs take explicit user configuration.
- Boundary reachability: Checked matrix planning, report generation and experiment documentation.
- Why this is / is not agent-owned: The evidence can motivate future adaptation, without an operative prospective decision and adoption cycle in the assessed harness.
- Evidence: [src/agent_harness/benchmark.py](https://github.com/sushovan-gh/local-agent-harness/blob/8bf37f96b133b5ec151b6630d9689ed80cd4e4b5/src/agent_harness/benchmark.py#L61-L103), [src/agent_harness/cli.py](https://github.com/sushovan-gh/local-agent-harness/blob/8bf37f96b133b5ec151b6630d9689ed80cd4e4b5/src/agent_harness/cli.py#L185-L220), [README.md](https://github.com/sushovan-gh/local-agent-harness/blob/8bf37f96b133b5ec151b6630d9689ed80cd4e4b5/README.md#L47-L84), [docs/DESIGN.md](https://github.com/sushovan-gh/local-agent-harness/blob/8bf37f96b133b5ec151b6630d9689ed80cd4e4b5/docs/DESIGN.md#L179-L190)
- Basis: structural
- Confidence: high
- Caveats: No automatic protocol or model selection follows from these episodes.

### Absence scope

- Surfaces inspected: [src/agent_harness/benchmark.py](https://github.com/sushovan-gh/local-agent-harness/blob/8bf37f96b133b5ec151b6630d9689ed80cd4e4b5/src/agent_harness/benchmark.py#L61-L103), [src/agent_harness/cli.py](https://github.com/sushovan-gh/local-agent-harness/blob/8bf37f96b133b5ec151b6630d9689ed80cd4e4b5/src/agent_harness/cli.py#L185-L220), [README.md](https://github.com/sushovan-gh/local-agent-harness/blob/8bf37f96b133b5ec151b6630d9689ed80cd4e4b5/README.md#L47-L84), [docs/DESIGN.md](https://github.com/sushovan-gh/local-agent-harness/blob/8bf37f96b133b5ec151b6630d9689ed80cd4e4b5/docs/DESIGN.md#L179-L190)
- Plausible first-party paths checked: Checked matrix planning, report generation and experiment documentation.
- Why no material first-party path remains: The evidence can motivate future adaptation, without an operative prospective decision and adoption cycle in the assessed harness.

## S5 — Policy and identity

- State: —
- Function: Ultimate identity and policy decision of the harness.
- Disturbance / variety regulated: Task objectives or actions may fall outside tool or benchmark constraints.
- Decisive decision or feedback right: No issue referral, ultimate-policy settlement and return channel.
- Decision owner: Caller and suite author predefine limits, task rules and execution mode.
- Supporting / enforcement mechanisms: Typed configuration, task tool lists and bounded dispatch.
- Closure path: Checks apply current rules to individual model responses.
- Boundary reachability: Checked runtime config setters, tool execution gates and runner/CLI operations.
- Why this is / is not agent-owned: The runtime applies predeclared configurations. No actor can decide a new mandate and return it through a governed path.
- Evidence: [src/agent_harness/agents.py](https://github.com/sushovan-gh/local-agent-harness/blob/8bf37f96b133b5ec151b6630d9689ed80cd4e4b5/src/agent_harness/agents.py#L18-L34), [src/agent_harness/agents.py](https://github.com/sushovan-gh/local-agent-harness/blob/8bf37f96b133b5ec151b6630d9689ed80cd4e4b5/src/agent_harness/agents.py#L314-L423), [src/agent_harness/runner.py](https://github.com/sushovan-gh/local-agent-harness/blob/8bf37f96b133b5ec151b6630d9689ed80cd4e4b5/src/agent_harness/runner.py#L175-L247)
- Basis: structural
- Confidence: high
- Caveats: Maintainer policy and future experiments are external.

### Absence scope

- Surfaces inspected: [src/agent_harness/agents.py](https://github.com/sushovan-gh/local-agent-harness/blob/8bf37f96b133b5ec151b6630d9689ed80cd4e4b5/src/agent_harness/agents.py#L18-L34), [src/agent_harness/agents.py](https://github.com/sushovan-gh/local-agent-harness/blob/8bf37f96b133b5ec151b6630d9689ed80cd4e4b5/src/agent_harness/agents.py#L314-L423), [src/agent_harness/runner.py](https://github.com/sushovan-gh/local-agent-harness/blob/8bf37f96b133b5ec151b6630d9689ed80cd4e4b5/src/agent_harness/runner.py#L175-L247)
- Plausible first-party paths checked: Checked runtime config setters, tool execution gates and runner/CLI operations.
- Why no material first-party path remains: The runtime applies predeclared configurations. No actor can decide a new mandate and return it through a governed path.

## Recursion

One configured harness episode; benchmark grouping runs separate tasks and configurations.

## Variety and escalation

Agents have tool, step, context, timeout and repair bounds. The scorer sees references not passed to the production agent. Record/replay checks input alignment and result equality; failed episodes remain recorded. Optional configuration comparison belongs to the evaluator and operator.

## Evidence gaps

Pinned offline script replayed all 150 published benchmark episodes and reproduced the aggregate CSVs byte-for-byte. The 42 failed episodes uniquely match the failure-review CSV. Upstream exact-head [CI run 52886193042](https://github.com/sushovan-gh/local-agent-harness/actions/runs/52886193042) passed. This run did not repeat live Ollama inference or independently attribute the original CPU timings.
