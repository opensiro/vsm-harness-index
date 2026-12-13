---
harness_id: dynamic-agent-harness
project_name: Dynamic Agent Harness
repository: https://github.com/Magor510/dynamic-agent-harness
review_ref: 1dcb3b0117c3aa92f399bbf453dc7d0b52bec66d
reviewed_at: 2026-12-13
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
# Dynamic Agent Harness

## Review boundary

- System in focus: One instance of the first-party Python Agent runtime, with its skill registry, tool executor and context compactor.
- Purpose and identity: Execute coding and tool-using tasks with dynamic skill loading and context compaction.
- Relevant environment: User task, work directory, OpenAI-compatible provider, configured skill files and tool responses.
- Standard-distribution boundary: harness/ runtime and its supplied invocation through benchmark runner; baseline and evaluation machinery are adjacent, not part of the task agent's metasystem.
- Credited operating / distribution surfaces: Agent.run, LLMClient/OpenAIClient, SkillRegistry, ToolExecutor, Compactor and RunMetrics.
- Adjacent first-party surfaces excluded from ownership: Original baseline, mock LLM policies, scenario generators, external result oracle, benchmark report generator, tests and development/experiment reports.
- First-party operating / deployment modes considered: Single synchronous runtime with eager or lazy skill loading and optional compaction, real API or mock provider.
- Recursion level: One task-executing agent instance, not the benchmark/developer organization.
- Reviewed revision: 1dcb3b0117c3aa92f399bbf453dc7d0b52bec66d
- Observation date: 2026-12-13
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Agent.run constructs a stable system prompt and user task, iterates up to max_turns, calls a metered provider and executes each returned tool call serially. Lazy mode exposes search_skills and load_skill; eager mode includes full skill instructions. The compactor deterministically compresses older turns into facts, steps and failures, validates tool-call pairing, and can retry a context overflow. ToolExecutor validates arguments and returns execution/error outcomes; repeated identical failures are suppressed. RunResult returns status, final message, history and metrics. The benchmark runner invokes a fresh single agent per mode and scenario, then independently calls a scenario result checker outside Agent.run. [harness/agent.py](https://github.com/Magor510/dynamic-agent-harness/blob/1dcb3b0117c3aa92f399bbf453dc7d0b52bec66d/harness/agent.py); [harness/llm.py](https://github.com/Magor510/dynamic-agent-harness/blob/1dcb3b0117c3aa92f399bbf453dc7d0b52bec66d/harness/llm.py); [harness/tools.py](https://github.com/Magor510/dynamic-agent-harness/blob/1dcb3b0117c3aa92f399bbf453dc7d0b52bec66d/harness/tools.py); [harness/skills.py](https://github.com/Magor510/dynamic-agent-harness/blob/1dcb3b0117c3aa92f399bbf453dc7d0b52bec66d/harness/skills.py); [harness/compaction.py](https://github.com/Magor510/dynamic-agent-harness/blob/1dcb3b0117c3aa92f399bbf453dc7d0b52bec66d/harness/compaction.py); [harness/metrics.py](https://github.com/Magor510/dynamic-agent-harness/blob/1dcb3b0117c3aa92f399bbf453dc7d0b52bec66d/harness/metrics.py); [bench/runner.py](https://github.com/Magor510/dynamic-agent-harness/blob/1dcb3b0117c3aa92f399bbf453dc7d0b52bec66d/bench/runner.py).

## Operational model

One provider-backed task agent is the S1 unit. It selects shell commands and skills and uses returned results to continue or finish. The benchmark's deterministic scenario policies simulate a provider, not additional operating agents; parallel tool calls in a message are processed serially by the same runtime. Benchmark mode selection and result checking are evaluation concerns rather than organization of the assessed agent.

## S1 — Operations

- State: A
- Function: Transform a user coding/task request and workspace into useful tool-mediated outputs.
- Disturbance / variety regulated: Unknown task steps, missing skills, tool and command failures, changing context.
- Decisive decision or feedback right: Choose tools and arguments, discover and load relevant skill instructions, revise actions after returned errors, decide when no further tool call is needed.
- Decision owner: LLM provider-backed agent in real mode.
- Supporting / enforcement mechanisms: Agent.run, OpenAIClient, SkillRegistry, ToolExecutor, max_turns, timeout, failure guards, deterministic compactor and metrics.
- Closure path: Model response tool calls are executed and appended as tool messages; next model call receives results, may change approach or return final message; RunResult exposes output/status/history.
- Boundary reachability: bench/runner.py run_mode constructs Agent with configured client and registry and calls run; run_bench.py run_real supplies the real API client.
- Why this is / is not agent-owned: Removing the model leaves deterministic execution and guards but eliminates discretionary tool/skill choice and task completion judgment.
- Evidence: [harness/agent.py](https://github.com/Magor510/dynamic-agent-harness/blob/1dcb3b0117c3aa92f399bbf453dc7d0b52bec66d/harness/agent.py); [harness/skills.py](https://github.com/Magor510/dynamic-agent-harness/blob/1dcb3b0117c3aa92f399bbf453dc7d0b52bec66d/harness/skills.py); [harness/tools.py](https://github.com/Magor510/dynamic-agent-harness/blob/1dcb3b0117c3aa92f399bbf453dc7d0b52bec66d/harness/tools.py); [harness/llm.py](https://github.com/Magor510/dynamic-agent-harness/blob/1dcb3b0117c3aa92f399bbf453dc7d0b52bec66d/harness/llm.py); [bench/runner.py](https://github.com/Magor510/dynamic-agent-harness/blob/1dcb3b0117c3aa92f399bbf453dc7d0b52bec66d/bench/runner.py); [run_bench.py](https://github.com/Magor510/dynamic-agent-harness/blob/1dcb3b0117c3aa92f399bbf453dc7d0b52bec66d/run_bench.py); [tests/test_agent.py](https://github.com/Magor510/dynamic-agent-harness/blob/1dcb3b0117c3aa92f399bbf453dc7d0b52bec66d/tests/test_agent.py)
- Basis: structural
- Confidence: high
- Caveats: The repository reports a limited real-provider experiment; this review did not rerun it. Bash is not a full sandbox.

## S2 — Coordination

- State: —
- Function: No inter-S1 coordination function established.
- Disturbance / variety regulated: Potential shared-resource conflicts if independently operating agents were present.
- Decisive decision or feedback right: No function-specific organizational decision path supplied at the reviewed boundary.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Serial tool calls, skill retrieval, single-agent history and benchmark run isolation.
- Closure path: Tool results return to the same S1 loop; benchmark runs are separate experiments.
- Why this is / is not agent-owned: No distinct S1 units or mutual interference regulation; multiple tool calls are not multiple agents.
- Evidence: [harness/agent.py](https://github.com/Magor510/dynamic-agent-harness/blob/1dcb3b0117c3aa92f399bbf453dc7d0b52bec66d/harness/agent.py); [harness/tools.py](https://github.com/Magor510/dynamic-agent-harness/blob/1dcb3b0117c3aa92f399bbf453dc7d0b52bec66d/harness/tools.py); [bench/runner.py](https://github.com/Magor510/dynamic-agent-harness/blob/1dcb3b0117c3aa92f399bbf453dc7d0b52bec66d/bench/runner.py); [tests/test_agent.py](https://github.com/Magor510/dynamic-agent-harness/blob/1dcb3b0117c3aa92f399bbf453dc7d0b52bec66d/tests/test_agent.py); [README.md](https://github.com/Magor510/dynamic-agent-harness/blob/1dcb3b0117c3aa92f399bbf453dc7d0b52bec66d/README.md)
- Basis: structural
- Confidence: high
- Caveats: Bounded to the pinned agent distribution; does not rule out downstream construction.

### Absence scope

- Surfaces inspected: Single agent loop, tool executor, skill registry, scenario runner and tests.
- Plausible first-party paths checked: Multi-tool calls, separate scenario runs, lazy skills and history compaction.
- Why no material first-party path remains: Only one synchronous task agent per run; no shipped peer adjustment, shared-work arbitration or coordination return.

## S3 — Inside-and-now control

- State: —
- Function: No whole-system current-control owner beyond local task regulation.
- Disturbance / variety regulated: Potential overruns, repeated errors and excessive context.
- Decisive decision or feedback right: No function-specific organizational decision path supplied at the reviewed boundary.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Max turns, consecutive failure guards, token threshold, timeout, retry and RunMetrics.
- Closure path: Deterministic guards compact, retry or terminate the task and return status; no discretion over whole-harness commitments.
- Why this is / is not agent-owned: Bounds enforce predefined configuration; model's ordinary local tool choices are S1.
- Evidence: [harness/agent.py](https://github.com/Magor510/dynamic-agent-harness/blob/1dcb3b0117c3aa92f399bbf453dc7d0b52bec66d/harness/agent.py); [harness/compaction.py](https://github.com/Magor510/dynamic-agent-harness/blob/1dcb3b0117c3aa92f399bbf453dc7d0b52bec66d/harness/compaction.py); [harness/metrics.py](https://github.com/Magor510/dynamic-agent-harness/blob/1dcb3b0117c3aa92f399bbf453dc7d0b52bec66d/harness/metrics.py); [harness/tools.py](https://github.com/Magor510/dynamic-agent-harness/blob/1dcb3b0117c3aa92f399bbf453dc7d0b52bec66d/harness/tools.py); [bench/runner.py](https://github.com/Magor510/dynamic-agent-harness/blob/1dcb3b0117c3aa92f399bbf453dc7d0b52bec66d/bench/runner.py)
- Basis: structural
- Confidence: high
- Caveats: Bounded to the pinned agent distribution; does not rule out downstream construction.

### Absence scope

- Surfaces inspected: AgentConfig, agent loop, compactor, executor, metrics, benchmark mode selection.
- Plausible first-party paths checked: Error strikes and max_turns, context pressure, metrics, caller-provided mode/configuration.
- Why no material first-party path remains: There is no whole-system view and discretionary controller over separate operational commitments or resources; fixed mode selection belongs to the evaluator, not an S3 return loop.

## S3* — Complementary audit

- State: —
- Function: No independent audit path within the task harness.
- Disturbance / variety regulated: Potential difference between reported success and actual artifacts.
- Decisive decision or feedback right: No function-specific organizational decision path supplied at the reviewed boundary.
- Decision owner: None established.
- Supporting / enforcement mechanisms: History validity checker, tool-result metrics, independent benchmark result oracle.
- Closure path: History checks prevent malformed model requests; external scenario checker runs after Agent.run and returns metrics to evaluator, not to an operational controller.
- Why this is / is not agent-owned: The benchmark checker has separate ground truth but belongs to evaluation, not the assessed task-agent organization; routine runtime validation is not complementary audit.
- Evidence: [harness/agent.py](https://github.com/Magor510/dynamic-agent-harness/blob/1dcb3b0117c3aa92f399bbf453dc7d0b52bec66d/harness/agent.py); [harness/compaction.py](https://github.com/Magor510/dynamic-agent-harness/blob/1dcb3b0117c3aa92f399bbf453dc7d0b52bec66d/harness/compaction.py); [bench/runner.py](https://github.com/Magor510/dynamic-agent-harness/blob/1dcb3b0117c3aa92f399bbf453dc7d0b52bec66d/bench/runner.py); [bench/spec.py](https://github.com/Magor510/dynamic-agent-harness/blob/1dcb3b0117c3aa92f399bbf453dc7d0b52bec66d/bench/spec.py); [tests/test_independent_scenario.py](https://github.com/Magor510/dynamic-agent-harness/blob/1dcb3b0117c3aa92f399bbf453dc7d0b52bec66d/tests/test_independent_scenario.py); [FINAL_REPORT.md](https://github.com/Magor510/dynamic-agent-harness/blob/1dcb3b0117c3aa92f399bbf453dc7d0b52bec66d/FINAL_REPORT.md)
- Basis: structural
- Confidence: high
- Caveats: Bounded to the pinned agent distribution; does not rule out downstream construction.

### Absence scope

- Surfaces inspected: Runtime validation, metrics, mock and independent scenario policies, benchmark result checker and report.
- Plausible first-party paths checked: Agent history checks, independent scenario oracle and external saved run comparisons.
- Why no material first-party path remains: No first-party independent judgment path returning findings into current task-agent control; evaluation outputs leave the assessed run.

## S4 — Outside-and-then intelligence

- State: —
- Function: No supplied external/prospective adaptation loop at the assessed task runtime.
- Disturbance / variety regulated: Potential future provider, skill and environment changes.
- Decisive decision or feedback right: No function-specific organizational decision path supplied at the reviewed boundary.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Lazy skill registry, configurable modes, compaction, benchmark experiments.
- Closure path: Skills are loaded on demand; context is adjusted for current request; experimental comparison informs external developer work only.
- Why this is / is not agent-owned: Dynamic use of existing skills and internal context compression are current task execution, not prospective capability selection.
- Evidence: [harness/skills.py](https://github.com/Magor510/dynamic-agent-harness/blob/1dcb3b0117c3aa92f399bbf453dc7d0b52bec66d/harness/skills.py); [harness/agent.py](https://github.com/Magor510/dynamic-agent-harness/blob/1dcb3b0117c3aa92f399bbf453dc7d0b52bec66d/harness/agent.py); [harness/compaction.py](https://github.com/Magor510/dynamic-agent-harness/blob/1dcb3b0117c3aa92f399bbf453dc7d0b52bec66d/harness/compaction.py); [bench/runner.py](https://github.com/Magor510/dynamic-agent-harness/blob/1dcb3b0117c3aa92f399bbf453dc7d0b52bec66d/bench/runner.py); [FINAL_REPORT.md](https://github.com/Magor510/dynamic-agent-harness/blob/1dcb3b0117c3aa92f399bbf453dc7d0b52bec66d/FINAL_REPORT.md)
- Basis: structural
- Confidence: high
- Caveats: Bounded to the pinned agent distribution; does not rule out downstream construction.

### Absence scope

- Surfaces inspected: Registry and config, agent loop, mode experiments and report.
- Plausible first-party paths checked: Dynamic skill discovery, history compaction, external experiment selecting mode.
- Why no material first-party path remains: No runtime path sensing future external conditions, generating an adaptation option and returning an authoritative change into present capability. Developer experiments are adjacent.

## S5 — Policy and identity

- State: —
- Function: No ultimate-policy or identity-level decision closure supplied.
- Disturbance / variety regulated: Potential conflict of task goals or governing risk policy.
- Decisive decision or feedback right: No function-specific organizational decision path supplied at the reviewed boundary.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Stable system prompt, AgentConfig, project notes, command guard and user task.
- Closure path: Configured constraints govern the run; no identity-policy issue reaches legitimate authority and returns as a policy decision.
- Why this is / is not agent-owned: Static developer configuration and task input do not establish S5.
- Evidence: [harness/agent.py](https://github.com/Magor510/dynamic-agent-harness/blob/1dcb3b0117c3aa92f399bbf453dc7d0b52bec66d/harness/agent.py); [harness/tools.py](https://github.com/Magor510/dynamic-agent-harness/blob/1dcb3b0117c3aa92f399bbf453dc7d0b52bec66d/harness/tools.py); [harness/skills.py](https://github.com/Magor510/dynamic-agent-harness/blob/1dcb3b0117c3aa92f399bbf453dc7d0b52bec66d/harness/skills.py); [README.md](https://github.com/Magor510/dynamic-agent-harness/blob/1dcb3b0117c3aa92f399bbf453dc7d0b52bec66d/README.md); [AGENTS.md](https://github.com/Magor510/dynamic-agent-harness/blob/1dcb3b0117c3aa92f399bbf453dc7d0b52bec66d/AGENTS.md)
- Basis: structural
- Confidence: high
- Caveats: Bounded to the pinned agent distribution; does not rule out downstream construction.

### Absence scope

- Surfaces inspected: System prompt, task input, config, tool guard, project notes and development instructions.
- Plausible first-party paths checked: Runtime prompts, user request, command restrictions, experiment configuration.
- Why no material first-party path remains: These are fixed or caller-supplied operational constraints, not a supplied ultimate-policy adjudication loop. Upstream development instructions are outside the runtime.

## Recursion

No lower-level viable organizational unit is established. Skill calls and multi-tool calls are ordinary S1 mechanisms.

## Variety and escalation

Tool outcomes, provider errors and context pressure reach the model or deterministic runtime. Guards stop unrecoverable runs and RunResult exposes reasons. No separate algedonic channel or full viability claim is demonstrated.

## Evidence gaps

Static pinned source and test inspection; no independent secondary semantic audit or live provider execution performed for this assessment. The repository's reported real result compares two modes on one scenario/seed, with compaction not triggered; mock experiments establish mechanics rather than model performance. No repository-level license grant was verified; no source redistribution.
