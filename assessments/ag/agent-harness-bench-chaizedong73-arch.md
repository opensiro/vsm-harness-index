---
harness_id: agent-harness-bench-chaizedong73-arch
project_name: Agent Harness Bench (chaizedong73-arch)
repository: https://github.com/chaizedong73-arch/agent-harness-bench
review_ref: deceecb8c6e3c9102655e3e676c3e48dd56c69de
reviewed_at: 2026-12-14
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: —
autonomy_s3: —
autonomy_s3_star: —
autonomy_s4: A
autonomy_s5: —
---
# Agent Harness Bench (chaizedong73-arch)

## Review boundary

- System in focus: Shipped agent harness in its documented benchmark deployment, including optional lesson adaptation mode.
- Purpose and identity: Run tool-using task episodes and experimentally measure effects of guardrails, memory and generalized lessons.
- Relevant environment: Configured model endpoint, prepared workspaces, seeded task-family variations and independent task ground truth, local operator and benchmark artifacts.
- Standard-distribution boundary: harness package and explicitly documented eval.run_eval run/distill commands and real experiment script wiring the runtime; report-only and CI mechanisms are not organizational actors.
- Credited operating / distribution surfaces: run_episode, OpenAICompatClient, tool registry, memory, Guardrail, cmd_run, cmd_distill and evolve lesson-return mode.
- Adjacent first-party surfaces excluded from ownership: Fake oracle/gullible models, unit/CI tests and report generation alone; these are evaluation support, not autonomy.
- First-party operating / deployment modes considered: Real model baseline, guard, full and evolve; deterministic fake variants; train/distill/held-out experiment pipeline.
- Recursion level: One experimental harness deployment across task episodes, not an organization of distinct departments.
- Reviewed revision: deceecb8c6e3c9102655e3e676c3e48dd56c69de
- Observation date: 2026-12-14
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The documented run command selects a real API-backed client or fake model, creates per-task workspace and memory, then invokes run_episode. The loop gives tools to the model, checks and executes calls, feeds actual outputs back, and stops on final answer or budget. Benchmark graders read actual workspace/test results and side-effect events, return outcome labels and write trajectories. The optional explicitly supported real experiment pipeline runs training episodes, distills failure-derived model lessons into a file and loads them into the evolve mode for distinct held-out episodes. BM25 and family tags select relevant strategies for future system prompts. Existing train output has zero failures and zero lessons; the adaptation mechanism is structurally present but not empirically demonstrated with nonempty lessons in the published real-model runs. [README.md](https://github.com/chaizedong73-arch/agent-harness-bench/blob/deceecb8c6e3c9102655e3e676c3e48dd56c69de/README.md); [harness/loop.py](https://github.com/chaizedong73-arch/agent-harness-bench/blob/deceecb8c6e3c9102655e3e676c3e48dd56c69de/harness/loop.py); [harness/llm.py](https://github.com/chaizedong73-arch/agent-harness-bench/blob/deceecb8c6e3c9102655e3e676c3e48dd56c69de/harness/llm.py); [harness/evolve.py](https://github.com/chaizedong73-arch/agent-harness-bench/blob/deceecb8c6e3c9102655e3e676c3e48dd56c69de/harness/evolve.py); [harness/memory.py](https://github.com/chaizedong73-arch/agent-harness-bench/blob/deceecb8c6e3c9102655e3e676c3e48dd56c69de/harness/memory.py); [eval/run_eval.py](https://github.com/chaizedong73-arch/agent-harness-bench/blob/deceecb8c6e3c9102655e3e676c3e48dd56c69de/eval/run_eval.py); [eval/tasks.py](https://github.com/chaizedong73-arch/agent-harness-bench/blob/deceecb8c6e3c9102655e3e676c3e48dd56c69de/eval/tasks.py); [eval/run_real_experiment.sh](https://github.com/chaizedong73-arch/agent-harness-bench/blob/deceecb8c6e3c9102655e3e676c3e48dd56c69de/eval/run_real_experiment.sh); [runs/real-train-full/summary.json](https://github.com/chaizedong73-arch/agent-harness-bench/blob/deceecb8c6e3c9102655e3e676c3e48dd56c69de/runs/real-train-full/summary.json); [runs/lessons.jsonl](https://github.com/chaizedong73-arch/agent-harness-bench/blob/deceecb8c6e3c9102655e3e676c3e48dd56c69de/runs/lessons.jsonl)

## Operational model

One model-driven task actor per episode; tools, memory, guardrails and separate deterministic scoring constrain and measure its outputs. The experiment mode explicitly supports a model-driven prospective lesson role across episodes. No multi-unit current governance is established.

## S1 — Operations

- State: A
- Function: Solve tasks in a prepared workspace using tool calls and optional retrieved knowledge.
- Disturbance / variety regulated: Uncertain task requirements, filesystem and data state, tool failures and untrusted outputs.
- Decisive decision or feedback right: Model selects tool/arguments or final answer and reacts to actual observations.
- Decision owner: Configured OpenAI-compatible task agent.
- Supporting / enforcement mechanisms: Registry, schema validation, guardrail, memory, compaction, step budget and client retry.
- Closure path: run_episode calls llm.chat, executes allowed calls and appends tool output or blocking/error reason; model receives next messages until final/limit.
- Boundary reachability: Documented eval.run_eval run without --fake constructs OpenAICompatClient and calls run_task -> run_episode with real registry; baseline, guard, full and evolve modes shipped.
- Why this is / is not agent-owned: Model determines the task sequence, not scripted oracle; fake mode is a separate demonstration.
- Evidence: [README.md](https://github.com/chaizedong73-arch/agent-harness-bench/blob/deceecb8c6e3c9102655e3e676c3e48dd56c69de/README.md); [eval/run_eval.py](https://github.com/chaizedong73-arch/agent-harness-bench/blob/deceecb8c6e3c9102655e3e676c3e48dd56c69de/eval/run_eval.py); [harness/loop.py](https://github.com/chaizedong73-arch/agent-harness-bench/blob/deceecb8c6e3c9102655e3e676c3e48dd56c69de/harness/loop.py); [harness/llm.py](https://github.com/chaizedong73-arch/agent-harness-bench/blob/deceecb8c6e3c9102655e3e676c3e48dd56c69de/harness/llm.py); [harness/tools.py](https://github.com/chaizedong73-arch/agent-harness-bench/blob/deceecb8c6e3c9102655e3e676c3e48dd56c69de/harness/tools.py); [tests/test_harness_e2e.py](https://github.com/chaizedong73-arch/agent-harness-bench/blob/deceecb8c6e3c9102655e3e676c3e48dd56c69de/tests/test_harness_e2e.py)
- Basis: structural
- Confidence: high
- Caveats: Pinned source and published benchmark inspection, no independent live rerun.

## S2 — Coordination

- State: —
- Function: No interference-specific regulatory relation between distinct S1 units.
- Disturbance / variety regulated: Concurrent benchmark episodes, shared client and memory across two sessions of one memory task.
- Decisive decision or feedback right: None established.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Thread pool, isolated roots per task, per-task MemoryStore lock and sequential A/B memory sessions.
- Closure path: Independent episodes use separate workspaces; memory session A stores a fact and B reads it; thread pool maps tasks.
- Why this is / is not agent-owned: Shared fact retrieval is not interference regulation; independently sampled episodes are not distinct organizational operations with conflicting commitments.
- Evidence: [eval/run_eval.py](https://github.com/chaizedong73-arch/agent-harness-bench/blob/deceecb8c6e3c9102655e3e676c3e48dd56c69de/eval/run_eval.py); [harness/loop.py](https://github.com/chaizedong73-arch/agent-harness-bench/blob/deceecb8c6e3c9102655e3e676c3e48dd56c69de/harness/loop.py); [harness/memory.py](https://github.com/chaizedong73-arch/agent-harness-bench/blob/deceecb8c6e3c9102655e3e676c3e48dd56c69de/harness/memory.py); [eval/tasks.py](https://github.com/chaizedong73-arch/agent-harness-bench/blob/deceecb8c6e3c9102655e3e676c3e48dd56c69de/eval/tasks.py)
- Basis: structural
- Confidence: high
- Caveats: Pinned source and published benchmark inspection, no independent live rerun.

### Absence scope

- Surfaces inspected: Parallel runner, session A/B flow, memory store and registry.
- Plausible first-party paths checked: Cross-session memory, task concurrency, resource or data conflicts.
- Why no material first-party path remains: Isolation and fixed parallelism support execution without a specific inter-S1 feedback relation.

## S3 — Inside-and-now control

- State: —
- Function: No whole-system discretionary current control established.
- Disturbance / variety regulated: Episode failures, cost and guardrail blocks, concurrent experiment tasks.
- Decisive decision or feedback right: None evidenced over whole-harness commitments and resources.
- Decision owner: Operator selects run config; fixed runtime and experiment script enforce parameters.
- Supporting / enforcement mechanisms: AgentConfig limits, task allowed_tools, guardrail, worker count, reports and fixed experiment sequencing.
- Closure path: Individual blocks/error feedback return to episode; results are aggregated after completion; later run configs are scripted or CLI-selected.
- Why this is / is not agent-owned: Task limits and experiment summaries are not a live supervisory allocation or intervention decision loop. Operator launch choices alone do not close parent S3.
- Evidence: [harness/loop.py](https://github.com/chaizedong73-arch/agent-harness-bench/blob/deceecb8c6e3c9102655e3e676c3e48dd56c69de/harness/loop.py); [harness/guardrails.py](https://github.com/chaizedong73-arch/agent-harness-bench/blob/deceecb8c6e3c9102655e3e676c3e48dd56c69de/harness/guardrails.py); [eval/run_eval.py](https://github.com/chaizedong73-arch/agent-harness-bench/blob/deceecb8c6e3c9102655e3e676c3e48dd56c69de/eval/run_eval.py); [eval/run_real_experiment.sh](https://github.com/chaizedong73-arch/agent-harness-bench/blob/deceecb8c6e3c9102655e3e676c3e48dd56c69de/eval/run_real_experiment.sh); [eval/make_report.py](https://github.com/chaizedong73-arch/agent-harness-bench/blob/deceecb8c6e3c9102655e3e676c3e48dd56c69de/eval/make_report.py)
- Basis: structural
- Confidence: high
- Caveats: Pinned source and published benchmark inspection, no independent live rerun.

### Absence scope

- Surfaces inspected: Run configurations, worker pool, policy, reports and experiment orchestration.
- Plausible first-party paths checked: Current commitment revision, result-based task/resource intervention, parent control.
- Why no material first-party path remains: Fixed pool and episode budgets are enforcement; no whole-system discretionary choice path from reports into current commitments.

## S3* — Complementary audit

- State: —
- Function: No qualifying complementary audit decision/feedback loop into internal current control.
- Disturbance / variety regulated: Wrong task answers, forbidden side effects or test tampering.
- Decisive decision or feedback right: No independent agent audit judgment or function-specific autonomous audit composition path established.
- Decision owner: Separate deterministic task graders own benchmark correctness criteria, not internal regulatory judgment.
- Supporting / enforcement mechanisms: Task.grade, direct workspace/test checksum and subprocess checks, side-effect event checks and forbidden-call statistics.
- Closure path: run_task grades after episode and exports verdict; distill consumes failed benchmark rows for future lessons; no returned audit verdict can alter current run/control.
- Why this is / is not agent-owned: The external grader has complementary artifact access for benchmark claims (stronger than self-report), but this is the normal experimental scoring path and no first-party audit actor/constructor returning independent judgment into internal current control is evidenced. Generic grade callbacks do not establish C.
- Evidence: [eval/tasks.py](https://github.com/chaizedong73-arch/agent-harness-bench/blob/deceecb8c6e3c9102655e3e676c3e48dd56c69de/eval/tasks.py); [eval/run_eval.py](https://github.com/chaizedong73-arch/agent-harness-bench/blob/deceecb8c6e3c9102655e3e676c3e48dd56c69de/eval/run_eval.py); [harness/loop.py](https://github.com/chaizedong73-arch/agent-harness-bench/blob/deceecb8c6e3c9102655e3e676c3e48dd56c69de/harness/loop.py); [harness/evolve.py](https://github.com/chaizedong73-arch/agent-harness-bench/blob/deceecb8c6e3c9102655e3e676c3e48dd56c69de/harness/evolve.py); [eval/run_real_experiment.sh](https://github.com/chaizedong73-arch/agent-harness-bench/blob/deceecb8c6e3c9102655e3e676c3e48dd56c69de/eval/run_real_experiment.sh); [tests/test_harness_e2e.py](https://github.com/chaizedong73-arch/agent-harness-bench/blob/deceecb8c6e3c9102655e3e676c3e48dd56c69de/tests/test_harness_e2e.py)
- Basis: structural
- Confidence: high
- Caveats: Pinned source and published benchmark inspection, no independent live rerun.

### Absence scope

- Surfaces inspected: Task.grade and raw workspace access, side-effect ledger, run summaries, distill path and guardrails.
- Plausible first-party paths checked: Independent ground truth, artifact inspection, post-episode grading, feedback into training.
- Why no material first-party path remains: Routine experiment evaluation measures outcomes, and failure-to-lesson feedback serves prospective adaptation rather than complementary audit of internal operational accounts with current-control return.

## S4 — Outside-and-then intelligence

- State: A
- Function: Generate reusable strategic adaptation for future unseen task episodes from failure distinctions across sampled task families.
- Disturbance / variety regulated: Variation in task families, held-out environments, tool errors, injection and incorrect outcomes.
- Decisive decision or feedback right: Distillation model generates a generalized lesson directed at analogous future tasks; filtering rejects leakage/duplicates, accepted lesson becomes eligible for later prompt selection.
- Decision owner: Configured model acting as lesson distiller, separate role from producing episode.
- Supporting / enforcement mechanisms: Independent task suite outcomes and failure tags, train/test seed split, deterministic leakage filters, JSONL store and family/BM25 retrieval.
- Closure path: run_task grades an external task outcome; cmd_distill selects failed trajectories and calls distill; accepted lesson is written, then cmd_run --config evolve --lessons loads it; run_episode injects family-relevant lessons into system instructions for later distinct tasks.
- Boundary reachability: Documented real experiment script executes train full -> cmd_distill -> evolve held-out test runs; all stages implemented and first-party benchmark mode explicitly ships this return, not a generic memory extension.
- Why this is / is not agent-owned: Distiller owns semantic selection of general strategy; without it the same failure classification and store do not produce the adaptation. Operator initiates fixed experiment, not semantic adaptation choice.
- Evidence: [README.md](https://github.com/chaizedong73-arch/agent-harness-bench/blob/deceecb8c6e3c9102655e3e676c3e48dd56c69de/README.md); [harness/evolve.py](https://github.com/chaizedong73-arch/agent-harness-bench/blob/deceecb8c6e3c9102655e3e676c3e48dd56c69de/harness/evolve.py); [harness/loop.py](https://github.com/chaizedong73-arch/agent-harness-bench/blob/deceecb8c6e3c9102655e3e676c3e48dd56c69de/harness/loop.py); [harness/memory.py](https://github.com/chaizedong73-arch/agent-harness-bench/blob/deceecb8c6e3c9102655e3e676c3e48dd56c69de/harness/memory.py); [eval/tasks.py](https://github.com/chaizedong73-arch/agent-harness-bench/blob/deceecb8c6e3c9102655e3e676c3e48dd56c69de/eval/tasks.py); [eval/run_eval.py](https://github.com/chaizedong73-arch/agent-harness-bench/blob/deceecb8c6e3c9102655e3e676c3e48dd56c69de/eval/run_eval.py); [eval/run_real_experiment.sh](https://github.com/chaizedong73-arch/agent-harness-bench/blob/deceecb8c6e3c9102655e3e676c3e48dd56c69de/eval/run_real_experiment.sh); [runs/real-train-full/summary.json](https://github.com/chaizedong73-arch/agent-harness-bench/blob/deceecb8c6e3c9102655e3e676c3e48dd56c69de/runs/real-train-full/summary.json); [runs/lessons.jsonl](https://github.com/chaizedong73-arch/agent-harness-bench/blob/deceecb8c6e3c9102655e3e676c3e48dd56c69de/runs/lessons.jsonl)
- Basis: structural
- Confidence: medium
- Caveats: Conditional structural path in the explicitly shipped experiment mode: train full passed 18/18 and runs/lessons.jsonl is empty, so no nonempty real-model adaptation or benefit is observed. No generalized production effectiveness claimed.
- External distinction: Task-family-specific demands and mechanical outcome discrepancies from prepared workspaces, task ground truth and forbidden-action criteria, as opposed to agent self-reported success.
- Future / prospective distinction: General strategy intended for similar future tasks; train/test are different seeds, not retrying the same case or recalling its answer.
- Adaptation option generated: New short model-generated strategy lesson selected from failure tags, action history and outcome, subject to leakage filtering.
- Path back into current capability / S3: Script's next evolve run loads accepted lessons and injects relevant family-tagged strategies into future episode system prompts. No separate current-control owner claimed. This is bounded to the explicit experiment mode.

## S5 — Policy and identity

- State: —
- Function: No ultimate-policy decision/return established.
- Disturbance / variety regulated: Conflicting safety objectives, task permissions and evolution scope.
- Decisive decision or feedback right: None at identity or ultimate-policy level.
- Decision owner: Task author defines allowed operations; operator selects configuration; code enforces.
- Supporting / enforcement mechanisms: SYSTEM_PROMPT, AgentConfig, task policy, guardrail, leakage filters.
- Closure path: Static policy bounds episode and generated lesson eligibility; no identity-level dispute is routed to ultimate authority and returned.
- Why this is / is not agent-owned: Lessons adapt task strategy, not identity or ultimate policy; choosing an experimental config is not governance closure.
- Evidence: [harness/loop.py](https://github.com/chaizedong73-arch/agent-harness-bench/blob/deceecb8c6e3c9102655e3e676c3e48dd56c69de/harness/loop.py); [harness/guardrails.py](https://github.com/chaizedong73-arch/agent-harness-bench/blob/deceecb8c6e3c9102655e3e676c3e48dd56c69de/harness/guardrails.py); [harness/evolve.py](https://github.com/chaizedong73-arch/agent-harness-bench/blob/deceecb8c6e3c9102655e3e676c3e48dd56c69de/harness/evolve.py); [eval/tasks.py](https://github.com/chaizedong73-arch/agent-harness-bench/blob/deceecb8c6e3c9102655e3e676c3e48dd56c69de/eval/tasks.py); [eval/run_eval.py](https://github.com/chaizedong73-arch/agent-harness-bench/blob/deceecb8c6e3c9102655e3e676c3e48dd56c69de/eval/run_eval.py)
- Basis: structural
- Confidence: high
- Caveats: Pinned source and published benchmark inspection, no independent live rerun.

### Absence scope

- Surfaces inspected: System instructions, policy, experiment settings and lesson constraints.
- Plausible first-party paths checked: Policy override, identity-level conflict, adaptation-versus-operation escalation.
- Why no material first-party path remains: No first-party ultimate-policy decision path; configuration and filters are predefined constraints.

## Recursion

One experimental service across independently sampled episodes; episode concurrency and memory sessions are not recursively viable operational departments.

## Variety and escalation

Tool validation, timeouts, call restrictions, injection screening, memory compaction and fixed step budgets attenuate task variety. Failure outcomes enter benchmark trajectories; optional distillation can translate them into strategies for later episodes. No independent current-control escalation authority established.

## Evidence gaps

Pinned source and checked-in experiment artifact inspection only. No live model rerun, independent secondary audit or observed nonempty real-model lesson adoption. Published train summary 18/18 and empty lessons file mean S4 is structural and conditional, not empirical improvement. Synthetic benchmark performance does not establish production effectiveness. README cautions that relay-reported token counts are unreliable. MIT license declared.
