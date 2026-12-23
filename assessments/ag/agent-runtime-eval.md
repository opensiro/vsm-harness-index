---
harness_id: agent-runtime-eval
project_name: Agent Runtime Eval
repository: https://github.com/renshuomeng/agent-runtime-eval
review_ref: 4eaa6b124ab66a2adaf57abc274111b864494ef6
reviewed_at: 2026-12-24
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: excluded-no-agentic-vsm
autonomy_s1: —
autonomy_s2: —
autonomy_s3: —
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---

# Agent Runtime Eval

## Review boundary

- System in focus: Packaged agent-runtime-eval Python library and CLI
- Purpose and identity: Demonstrate graph recovery, guarding, scoped retrieval and paired offline evaluation.
- Relevant environment: Developer, local fixtures, SQLite, optional provider service adapters.
- Standard-distribution boundary: Graph, guardrails, cache/RAG, fixture benchmark and separate provider wrappers.
- Credited operating / distribution surfaces: demo-graph, demo-rag, benchmark and exposed library primitives.
- Adjacent first-party surfaces excluded from ownership: External caller-built model workflow, provider service, repository tests and development/CI.
- First-party operating / deployment modes considered: Synchronous graph callbacks; deterministic file-simulator benchmark; separate opt-in text provider calls.
- Recursion level: One utility library, not a separately composed external agent organization.
- Reviewed revision: 4eaa6b124ab66a2adaf57abc274111b864494ef6
- Observation date: 2026-12-24
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The synchronous graph dispatches caller-supplied node functions, merges deterministic state deltas, chooses caller-defined routes and stores SQLite checkpoints. The benchmark loads fixture proposals with MockProvider, sequentially simulates open/write/close, optionally applies schema repair and lock FSM, and emits paired statistics. Provider wrappers issue one text completion; grep of pinned Python call sites shows no first-party operational loop uses the online adapters.

## Operational model

The packaged benchmark's actions are predefined by examples/tasks.json. The graph demo counts increments; retrieval demo returns documents. No shipped model makes sequential decisions in response to executed tool results. The actual capabilities are useful primitives and an offline simulator; proposed disposition excluded-no-agentic-vsm.

## S1 — Operations

- State: —
- Function: Complete a real task through agent-owned choices.
- Disturbance / variety regulated: Task input and potentially malformed tool proposals.
- Decisive decision or feedback right: No live model-owned execution loop; run_task consumes fixture list.
- Decision owner: Deterministic simulator and caller-supplied graph actions.
- Supporting / enforcement mechanisms: StateGraph, MockProvider, SchemaGuard, provider adapters.
- Closure path: Task fixture → one fixed MockProvider response → sequential simulated calls → metrics. Tool results never return to an online provider.
- Why this is / is not agent-owned: Removing hypothetical caller-built graph nodes leaves no model-directed action-feedback loop. OpenAI/Gemini provider complete methods are not connected to the packaged operating workflow.
- Evidence: [src/agent_runtime_eval/eval_harness.py](https://github.com/renshuomeng/agent-runtime-eval/blob/4eaa6b124ab66a2adaf57abc274111b864494ef6/src/agent_runtime_eval/eval_harness.py); [src/agent_runtime_eval/graph.py](https://github.com/renshuomeng/agent-runtime-eval/blob/4eaa6b124ab66a2adaf57abc274111b864494ef6/src/agent_runtime_eval/graph.py); [src/agent_runtime_eval/providers.py](https://github.com/renshuomeng/agent-runtime-eval/blob/4eaa6b124ab66a2adaf57abc274111b864494ef6/src/agent_runtime_eval/providers.py); [src/agent_runtime_eval/cli.py](https://github.com/renshuomeng/agent-runtime-eval/blob/4eaa6b124ab66a2adaf57abc274111b864494ef6/src/agent_runtime_eval/cli.py); [tests/test_eval.py](https://github.com/renshuomeng/agent-runtime-eval/blob/4eaa6b124ab66a2adaf57abc274111b864494ef6/tests/test_eval.py)
- Basis: structural
- Confidence: high
- Caveats: Pinned source and tests inspected; no live provider call claimed.

### Absence scope

- Surfaces inspected: All shipped demo/benchmark CLI paths, graph execute/replay, provider call sites and tests.
- Plausible first-party paths checked: Checked live provider adapters, graph node callbacks, tool repair and default fixtures. Actual model adapter usage only in standalone provider tests; benchmark is deterministic and graph composition is caller-owned.
- Why no material first-party path remains: Removing hypothetical caller-built graph nodes leaves no model-directed action-feedback loop. OpenAI/Gemini provider complete methods are not connected to the packaged operating workflow.

## S2 — Coordination

- State: —
- Function: Attenuate inter-S1 interference.
- Disturbance / variety regulated: Resource contention and lock ordering in configured FSM.
- Decisive decision or feedback right: Deterministic transition rejection and lock release.
- Decision owner: StateTransitionGuard and caller-provided rules.
- Supporting / enforcement mechanisms: One marking per actor, RLock, unique owners, lock-free exit search.
- Closure path: Illegal actions are rejected while held locks remain protected; tests exercise busy then free.
- Why this is / is not agent-owned: The concrete lock-conflict mechanism exists, but actors in tests/simulator are not independent model-directed S1 units and no discretionary agent coordination path is supplied.
- Evidence: [src/agent_runtime_eval/guardrails.py](https://github.com/renshuomeng/agent-runtime-eval/blob/4eaa6b124ab66a2adaf57abc274111b864494ef6/src/agent_runtime_eval/guardrails.py); [src/agent_runtime_eval/eval_harness.py](https://github.com/renshuomeng/agent-runtime-eval/blob/4eaa6b124ab66a2adaf57abc274111b864494ef6/src/agent_runtime_eval/eval_harness.py); [tests/test_runtime.py](https://github.com/renshuomeng/agent-runtime-eval/blob/4eaa6b124ab66a2adaf57abc274111b864494ef6/tests/test_runtime.py)
- Basis: structural
- Confidence: high
- Caveats: Pinned source and tests inspected; no live provider call claimed.

### Absence scope

- Surfaces inspected: StateTransitionGuard actor-state locks and contention tests, guarded simulator.
- Plausible first-party paths checked: Checked collision-specific checks for actual operating agents and return of agent coordination choices. No autonomous S1 units or coordination judgment.
- Why no material first-party path remains: The concrete lock-conflict mechanism exists, but actors in tests/simulator are not independent model-directed S1 units and no discretionary agent coordination path is supplied.

## S3 — Current control

- State: —
- Function: Present whole-system current control.
- Disturbance / variety regulated: Step exhaustion, constraints, resource conflicts and evaluation results.
- Decisive decision or feedback right: Fixed configured graph/guard rules and offline report.
- Decision owner: Developer/caller, deterministic executor.
- Supporting / enforcement mechanisms: Runtime.max_steps, checkpoint, StateTransitionGuard and benchmark aggregation.
- Closure path: Step error or checkpoint resume; report metrics to caller.
- Why this is / is not agent-owned: Technical enforcement and report aggregation do not establish discretionary current-control decisions over a viable organization.
- Evidence: [src/agent_runtime_eval/graph.py](https://github.com/renshuomeng/agent-runtime-eval/blob/4eaa6b124ab66a2adaf57abc274111b864494ef6/src/agent_runtime_eval/graph.py); [src/agent_runtime_eval/guardrails.py](https://github.com/renshuomeng/agent-runtime-eval/blob/4eaa6b124ab66a2adaf57abc274111b864494ef6/src/agent_runtime_eval/guardrails.py); [src/agent_runtime_eval/eval_harness.py](https://github.com/renshuomeng/agent-runtime-eval/blob/4eaa6b124ab66a2adaf57abc274111b864494ef6/src/agent_runtime_eval/eval_harness.py)
- Basis: structural
- Confidence: high
- Caveats: Pinned source and tests inspected; no live provider call claimed.

### Absence scope

- Surfaces inspected: Graph invoke/resume, FSM rules, benchmark aggregation.
- Plausible first-party paths checked: Checked human caller configuration, checkpoint recovery and metrics for present supervisory decision and returned control; none supplied.
- Why no material first-party path remains: Technical enforcement and report aggregation do not establish discretionary current-control decisions over a viable organization.

## S3* — Complementary audit

- State: —
- Function: Complementary independent audit.
- Disturbance / variety regulated: Potential incorrect tool sequences or misleading performance reports.
- Decisive decision or feedback right: Compare simulator calls to deterministic expected sequence and bootstrap differences.
- Decision owner: Configured benchmark, not independent auditor.
- Supporting / enforcement mechanisms: run_task, paired_bootstrap, benchmark/export and replay.
- Closure path: Offline JSON/Markdown report; no control intervention.
- Why this is / is not agent-owned: Benchmark evaluates its own synthetic execution, replay re-executes configured callbacks; neither provides a distinct corrective audit of operational reality.
- Evidence: [src/agent_runtime_eval/eval_harness.py](https://github.com/renshuomeng/agent-runtime-eval/blob/4eaa6b124ab66a2adaf57abc274111b864494ef6/src/agent_runtime_eval/eval_harness.py); [src/agent_runtime_eval/graph.py](https://github.com/renshuomeng/agent-runtime-eval/blob/4eaa6b124ab66a2adaf57abc274111b864494ef6/src/agent_runtime_eval/graph.py); [tests/test_eval.py](https://github.com/renshuomeng/agent-runtime-eval/blob/4eaa6b124ab66a2adaf57abc274111b864494ef6/tests/test_eval.py)
- Basis: structural
- Confidence: high
- Caveats: Pinned source and tests inspected; no live provider call claimed.

### Absence scope

- Surfaces inspected: Benchmark paired trace, expected sequence, reports and checkpoint replay.
- Plausible first-party paths checked: Checked baseline vs guard arm and replay for independent access, verdict and return to operations. Synthetic evaluation only.
- Why no material first-party path remains: Benchmark evaluates its own synthetic execution, replay re-executes configured callbacks; neither provides a distinct corrective audit of operational reality.

## S4 — Intelligence

- State: —
- Function: Externally informed prospective capability adaptation.
- Disturbance / variety regulated: Potential new data, retrieval quality, configuration and model changes.
- Decisive decision or feedback right: Comparison and retrieval metrics, no programmatic adaptation choice.
- Decision owner: Caller may use reports externally.
- Supporting / enforcement mechanisms: Benchmark, QueryCache, compact and HybridRetriever.
- Closure path: Offline report or deterministic cache result; no adoption of future capability choices.
- Why this is / is not agent-owned: RAG and cache serve immediate queries; evaluating two preselected variants does not establish a returned prospective adaptation decision.
- Evidence: [src/agent_runtime_eval/eval_harness.py](https://github.com/renshuomeng/agent-runtime-eval/blob/4eaa6b124ab66a2adaf57abc274111b864494ef6/src/agent_runtime_eval/eval_harness.py); [src/agent_runtime_eval/hybrid_rag.py](https://github.com/renshuomeng/agent-runtime-eval/blob/4eaa6b124ab66a2adaf57abc274111b864494ef6/src/agent_runtime_eval/hybrid_rag.py); [src/agent_runtime_eval/cache_memory.py](https://github.com/renshuomeng/agent-runtime-eval/blob/4eaa6b124ab66a2adaf57abc274111b864494ef6/src/agent_runtime_eval/cache_memory.py); [src/agent_runtime_eval/cli.py](https://github.com/renshuomeng/agent-runtime-eval/blob/4eaa6b124ab66a2adaf57abc274111b864494ef6/src/agent_runtime_eval/cli.py)
- Basis: structural
- Confidence: high
- Caveats: Pinned source and tests inspected; no live provider call claimed.

### Absence scope

- Surfaces inspected: Benchmark export, retrieval metrics, cache/compaction and demos.
- Plausible first-party paths checked: Checked benchmark comparison, cache reuse and retrieval as prospective feedback with capability return; no integration selects/adopts options.
- Why no material first-party path remains: RAG and cache serve immediate queries; evaluating two preselected variants does not establish a returned prospective adaptation decision.

## S5 — Policy

- State: —
- Function: Ultimate identity/policy resolution.
- Disturbance / variety regulated: Potential scope and resource policy conflict.
- Decisive decision or feedback right: Fixed caller-defined scope/guard rules, no authoritative policy decision.
- Decision owner: Caller sets initial config.
- Supporting / enforcement mechanisms: Scope filter, schema/FSM gates and configured graph.
- Closure path: Static rules constrain simulated or deterministic operations.
- Why this is / is not agent-owned: Permission-domain filters, static FSM constraints and configuration are not runtime identity-policy deliberation or parent return.
- Evidence: [src/agent_runtime_eval/guardrails.py](https://github.com/renshuomeng/agent-runtime-eval/blob/4eaa6b124ab66a2adaf57abc274111b864494ef6/src/agent_runtime_eval/guardrails.py); [src/agent_runtime_eval/hybrid_rag.py](https://github.com/renshuomeng/agent-runtime-eval/blob/4eaa6b124ab66a2adaf57abc274111b864494ef6/src/agent_runtime_eval/hybrid_rag.py); [src/agent_runtime_eval/cache_memory.py](https://github.com/renshuomeng/agent-runtime-eval/blob/4eaa6b124ab66a2adaf57abc274111b864494ef6/src/agent_runtime_eval/cache_memory.py); [src/agent_runtime_eval/graph.py](https://github.com/renshuomeng/agent-runtime-eval/blob/4eaa6b124ab66a2adaf57abc274111b864494ef6/src/agent_runtime_eval/graph.py)
- Basis: structural
- Confidence: high
- Caveats: Pinned source and tests inspected; no live provider call claimed.

### Absence scope

- Surfaces inspected: Permission scope, cache scoping, graph and guard rules.
- Plausible first-party paths checked: Checked ACL/guard config and parent-controlled options for ultimate policy matter reaching authority and returned decision; no such process.
- Why no material first-party path remains: Permission-domain filters, static FSM constraints and configuration are not runtime identity-policy deliberation or parent return.

## Recursion

Graph steps and fixture actors are not viable recursive divisions.

## Variety and escalation

Step bounds, deterministic guards, cache scoping and simulated errors reduce technical variety. No distinct agent-owned operating decision or escalation loop.

## Evidence gaps

Source and tests inspected, no provider calls made. A consuming application could compose these primitives into an agent, but that is not shipped in the frozen repository.
