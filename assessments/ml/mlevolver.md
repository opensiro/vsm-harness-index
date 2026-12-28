---
harness_id: mlevolver
project_name: MLEvolver
repository: https://github.com/HKUST-KnowComp/MLEvolver
review_ref: d4012fc73e1ee471a9826dd28f3aa04ea33258c2
reviewed_at: 2026-12-18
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
# MLEvolver

## Review boundary

- System in focus: One shipped MLEvolver benchmark research run and its task-local agent/skill/context loop.
- Purpose and identity: Iteratively produce better executable solutions to machine-learning engineering or kernel optimization tasks.
- Relevant environment: Configured model endpoint, data/benchmark tasks, reference outputs and grading results, GPU/compute and sandbox.
- Standard-distribution boundary: Python CLI, benchmark adapters, model interface, task loop, action and coder prompts, context management, skill policies, evaluator and recorder.
- Credited operating / distribution surfaces: Installed CLI run modes, actual model action/coder/skill calls, candidate execution/evaluation and incumbent feedback, configurable context and skill policies.
- Adjacent first-party surfaces excluded from ownership: Research paper experiments and analysis scripts outside live task loop; external model internals, benchmark datasets/ground truth and system dependencies.
- First-party operating / deployment modes considered: KernelBench and MLE-Bench; seeded or unseeded, baseline/folding/truncation/compaction, skill deletion/merging/promotion ablations and MLEvolver folding/deletion configuration.
- Recursion level: One benchmark-run deployment; each task gets a task-local loop and library; task batches run sequentially.
- Reviewed revision: d4012fc73e1ee471a9826dd28f3aa04ea33258c2
- Observation date: 2026-12-18
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The two benchmark runners construct task adapters and call run_task. Each _Task owns its own recorder, history, library, incumbent and best trackers. Its turn selects a model-driven action, retrieves context and relevant skills, then invokes a coder model for candidate Python. A benchmark-specific evaluator executes and grades the candidate, returning metrics and terminal evidence; the loop updates the incumbent and historical context. Skills may be generated from recent experiments, selected by model, pruned by unused streak, and in alternative configurations merged or promoted into standing rules. The default MLEvolver config uses folding and deletion after twenty skips.

## Operational model

Operator supplies benchmark, resource/iteration budget, configuration and optional seeds. Within each task the model proposes/refines/debugs code using actual evaluation feedback, iterating without per-attempt user choice. The evaluator is an objective task-level measurement function, not an organizational control actor. The same task's lessons influence subsequent attempts; runners instantiate a new task directory and local library for each distinct problem or competition.

## S1 — Operations

- State: A
- Function: Generate, execute and improve executable ML/kernel solutions.
- Disturbance / variety regulated: Candidate errors, correctness, speed and benchmark score variation.
- Decisive decision or feedback right: Decide proposed experiment/action and candidate code as a function of prior measured feedback.
- Decision owner: Model acting through first-party action selection and coder turns.
- Supporting / enforcement mechanisms: Task loop, evaluator, sandbox, history, incumbent and budget.
- Closure path: Runner constructs adapter → run_task iterates → selects action/context → model emits code → adapter evaluates → feedback/history enters next turn or best solution retained.
- Why this is / is not agent-owned: Without model calls the fixed loop cannot generate or revise substantive candidate code.
- Evidence: [mlevolver/loop.py#L310-L378](https://github.com/HKUST-KnowComp/MLEvolver/blob/d4012fc73e1ee471a9826dd28f3aa04ea33258c2/mlevolver/loop.py#L310-L378); [mlevolver/loop.py#L379-L420](https://github.com/HKUST-KnowComp/MLEvolver/blob/d4012fc73e1ee471a9826dd28f3aa04ea33258c2/mlevolver/loop.py#L379-L420); [mlevolver/loop.py#L458-L483](https://github.com/HKUST-KnowComp/MLEvolver/blob/d4012fc73e1ee471a9826dd28f3aa04ea33258c2/mlevolver/loop.py#L458-L483); [mlevolver/benchmarks/kernelbench/runner.py#L207-L244](https://github.com/HKUST-KnowComp/MLEvolver/blob/d4012fc73e1ee471a9826dd28f3aa04ea33258c2/mlevolver/benchmarks/kernelbench/runner.py#L207-L244); [mlevolver/benchmarks/mlebench/runner.py#L67-L110](https://github.com/HKUST-KnowComp/MLEvolver/blob/d4012fc73e1ee471a9826dd28f3aa04ea33258c2/mlevolver/benchmarks/mlebench/runner.py#L67-L110); [mlevolver/steps.py#L640-L656](https://github.com/HKUST-KnowComp/MLEvolver/blob/d4012fc73e1ee471a9826dd28f3aa04ea33258c2/mlevolver/steps.py#L640-L656); [mlevolver/benchmarks/mlebench/adapter.py#L329-L355](https://github.com/HKUST-KnowComp/MLEvolver/blob/d4012fc73e1ee471a9826dd28f3aa04ea33258c2/mlevolver/benchmarks/mlebench/adapter.py#L329-L355)
- Basis: structural
- Confidence: high
- Caveats: Scores and live benchmark performance are not independently reproduced.
- Boundary reachability: Both shipped benchmark runners call run_task, which constructs _Task and invokes iterate; actual code evaluation and model feedback are reached in normal run.

## S2 — Coordination

- State: —
- Function: Stabilize interference between distinct operational units.
- Disturbance / variety regulated: Potential competing GPU use or conflicting candidate attempts.
- Decisive decision or feedback right: No shipped S2-specific interference decision/feedback among distinct active S1 units.
- Decision owner: Sequential task runner, deterministic workspace separation.
- Supporting / enforcement mechanisms: Per-task folders, sandbox, serial iteration and task traversal.
- Closure path: One task evaluated at a time; each receives own task directory/adapter and library; no cross-task regulation.
- Why this is / is not agent-owned: Action selector, coder and skill writer are phases in one research operation, not evidence of interfering autonomous S1 units.
- Evidence: [mlevolver/benchmarks/kernelbench/runner.py#L207-L244](https://github.com/HKUST-KnowComp/MLEvolver/blob/d4012fc73e1ee471a9826dd28f3aa04ea33258c2/mlevolver/benchmarks/kernelbench/runner.py#L207-L244); [mlevolver/benchmarks/mlebench/runner.py#L67-L110](https://github.com/HKUST-KnowComp/MLEvolver/blob/d4012fc73e1ee471a9826dd28f3aa04ea33258c2/mlevolver/benchmarks/mlebench/runner.py#L67-L110); [mlevolver/loop.py#L145-L179](https://github.com/HKUST-KnowComp/MLEvolver/blob/d4012fc73e1ee471a9826dd28f3aa04ea33258c2/mlevolver/loop.py#L145-L179); [mlevolver/loop.py#L458-L483](https://github.com/HKUST-KnowComp/MLEvolver/blob/d4012fc73e1ee471a9826dd28f3aa04ea33258c2/mlevolver/loop.py#L458-L483)
- Basis: structural
- Confidence: high
- Caveats: Do not interpret the several role-labeled model calls as independent operational units.

### Absence scope

- Surfaces inspected: Both runners, task construction, per-task sandbox/library, turn pipeline.
- Plausible first-party paths checked: Serial competition/problem traversal, resource and isolation controls, multiple model roles.
- Why no material first-party path remains: No concrete inter-S1 interference relation with feedback to affected operations; serial task progression only.

## S3 — Inside-and-now control

- State: —
- Function: Manage aggregate present commitments and allocate resources.
- Disturbance / variety regulated: Budget, errors, stalled experiments and incumbent quality.
- Decisive decision or feedback right: No discretionary whole-system allocation or commitment decision path.
- Decision owner: Operator configures run budget; fixed evaluator and loop enforce it; action model chooses next experiment.
- Supporting / enforcement mechanisms: Iteration cap, error stop, score trackers and selected context/skills.
- Closure path: Candidate performance updates best result; deterministic cap/error conditions stop task.
- Why this is / is not agent-owned: Current experimental action selection and deterministic score comparison are S1-local, not an aggregate current-control decision.
- Evidence: [mlevolver/loop.py#L310-L378](https://github.com/HKUST-KnowComp/MLEvolver/blob/d4012fc73e1ee471a9826dd28f3aa04ea33258c2/mlevolver/loop.py#L310-L378); [mlevolver/loop.py#L379-L420](https://github.com/HKUST-KnowComp/MLEvolver/blob/d4012fc73e1ee471a9826dd28f3aa04ea33258c2/mlevolver/loop.py#L379-L420); [mlevolver/loop.py#L458-L483](https://github.com/HKUST-KnowComp/MLEvolver/blob/d4012fc73e1ee471a9826dd28f3aa04ea33258c2/mlevolver/loop.py#L458-L483); [mlevolver/benchmarks/kernelbench/runner.py#L207-L244](https://github.com/HKUST-KnowComp/MLEvolver/blob/d4012fc73e1ee471a9826dd28f3aa04ea33258c2/mlevolver/benchmarks/kernelbench/runner.py#L207-L244); [mlevolver/benchmarks/mlebench/runner.py#L67-L110](https://github.com/HKUST-KnowComp/MLEvolver/blob/d4012fc73e1ee471a9826dd28f3aa04ea33258c2/mlevolver/benchmarks/mlebench/runner.py#L67-L110); [configs/mlevolver.yaml#L1-L6](https://github.com/HKUST-KnowComp/MLEvolver/blob/d4012fc73e1ee471a9826dd28f3aa04ea33258c2/configs/mlevolver.yaml#L1-L6)
- Basis: structural
- Confidence: high
- Caveats: Genuine within-task regulation is credited without promoting it into separate S3.

### Absence scope

- Surfaces inspected: Task loop, action model, incumbent, runner-level exception path, configuration.
- Plausible first-party paths checked: Iteration allocation, failure stop, score and candidate selection.
- Why no material first-party path remains: No whole-run discretionary managerial tradeoff among operational commitments and returned allocation path; operator sets budget at launch only.

## S3* — Complementary audit

- State: —
- Function: Independent complementary audit of operational claims.
- Disturbance / variety regulated: Wrong answers, benchmark cheating, invalid submissions and performance mismeasurement.
- Decisive decision or feedback right: Ordinary benchmark measurement/admissibility, not separate complementary audit decision against an operational report.
- Decision owner: Dedicated deterministic benchmark evaluator invoked for every candidate in the production loop.
- Supporting / enforcement mechanisms: Direct execution/validation, ground-truth grading, subprocess evaluation, terminal output and best-score rejection.
- Closure path: Candidate code → evaluation/grade → score/terminal evidence → incumbent and next coder prompt.
- Why this is / is not agent-owned: External ground truth and separate execution reduce self-report bias but are the primary production objective/feedback, not an independently invoked complementary audit returning judgment to organizational control.
- Evidence: [mlevolver/loop.py#L310-L378](https://github.com/HKUST-KnowComp/MLEvolver/blob/d4012fc73e1ee471a9826dd28f3aa04ea33258c2/mlevolver/loop.py#L310-L378); [mlevolver/loop.py#L379-L420](https://github.com/HKUST-KnowComp/MLEvolver/blob/d4012fc73e1ee471a9826dd28f3aa04ea33258c2/mlevolver/loop.py#L379-L420); [mlevolver/loop.py#L458-L483](https://github.com/HKUST-KnowComp/MLEvolver/blob/d4012fc73e1ee471a9826dd28f3aa04ea33258c2/mlevolver/loop.py#L458-L483); [mlevolver/benchmarks/mlebench/adapter.py#L329-L355](https://github.com/HKUST-KnowComp/MLEvolver/blob/d4012fc73e1ee471a9826dd28f3aa04ea33258c2/mlevolver/benchmarks/mlebench/adapter.py#L329-L355); [mlevolver/benchmarks/kernelbench/evaluate.py#L115-L159](https://github.com/HKUST-KnowComp/MLEvolver/blob/d4012fc73e1ee471a9826dd28f3aa04ea33258c2/mlevolver/benchmarks/kernelbench/evaluate.py#L115-L159); [mlevolver/benchmarks/kernelbench/evaluate.py#L339-L377](https://github.com/HKUST-KnowComp/MLEvolver/blob/d4012fc73e1ee471a9826dd28f3aa04ea33258c2/mlevolver/benchmarks/kernelbench/evaluate.py#L339-L377)
- Basis: structural
- Confidence: high
- Caveats: Do not claim evaluator is absent; the concrete checks are substantial task-level quality evidence.

### Absence scope

- Surfaces inspected: KernelBench evaluation subprocess, MLE-Bench validation/grading, incumbent and attempt recorder.
- Plausible first-party paths checked: Raw execution/metric checking, candidate admissibility, seed checks and offline score reports.
- Why no material first-party path remains: No complementary audit route assessing production claims or regulatory reporting separately from the benchmark objective loop; offline scoring is reporting.

## S4 — Outside-and-then intelligence

- State: —
- Function: Prospective external adaptation of organizational capabilities.
- Disturbance / variety regulated: Future attempts, accumulated experiments, obsolete or redundant lessons.
- Decisive decision or feedback right: Select reuse, write and optional promotion of lessons for the same benchmark task, not choose adaptation to prospective external organizational conditions.
- Decision owner: Action/skill-picker/writer model, deletion rule, optional promotion selector and fixed gates.
- Supporting / enforcement mechanisms: Per-task history/library, folding, usage counts, standing rules and optional merging.
- Closure path: Current-task experiment → recorded outcome → requested skill text → local library → later attempt selection; stale entries pruned; optional promotion returns standing rules into prompt.
- Why this is / is not agent-owned: This is a genuine learning loop with reusable guidance within the task, but library is instantiated in the task directory and the choice serves continued solving rather than an externally prospective capability/options decision at deployment level.
- Evidence: [mlevolver/steps.py#L640-L673](https://github.com/HKUST-KnowComp/MLEvolver/blob/d4012fc73e1ee471a9826dd28f3aa04ea33258c2/mlevolver/steps.py#L640-L673); [mlevolver/steps.py#L676-L747](https://github.com/HKUST-KnowComp/MLEvolver/blob/d4012fc73e1ee471a9826dd28f3aa04ea33258c2/mlevolver/steps.py#L676-L747); [mlevolver/skills/writer.py#L262-L286](https://github.com/HKUST-KnowComp/MLEvolver/blob/d4012fc73e1ee471a9826dd28f3aa04ea33258c2/mlevolver/skills/writer.py#L262-L286); [mlevolver/skills/writer.py#L308-L319](https://github.com/HKUST-KnowComp/MLEvolver/blob/d4012fc73e1ee471a9826dd28f3aa04ea33258c2/mlevolver/skills/writer.py#L308-L319); [mlevolver/skills/deletion.py#L9-L34](https://github.com/HKUST-KnowComp/MLEvolver/blob/d4012fc73e1ee471a9826dd28f3aa04ea33258c2/mlevolver/skills/deletion.py#L9-L34); [mlevolver/loop.py#L145-L179](https://github.com/HKUST-KnowComp/MLEvolver/blob/d4012fc73e1ee471a9826dd28f3aa04ea33258c2/mlevolver/loop.py#L145-L179); [mlevolver/loop.py#L395-L420](https://github.com/HKUST-KnowComp/MLEvolver/blob/d4012fc73e1ee471a9826dd28f3aa04ea33258c2/mlevolver/loop.py#L395-L420); [mlevolver/skills/promotion.py#L164-L222](https://github.com/HKUST-KnowComp/MLEvolver/blob/d4012fc73e1ee471a9826dd28f3aa04ea33258c2/mlevolver/skills/promotion.py#L164-L222); [mlevolver/skills/library.py#L97-L125](https://github.com/HKUST-KnowComp/MLEvolver/blob/d4012fc73e1ee471a9826dd28f3aa04ea33258c2/mlevolver/skills/library.py#L97-L125); [mlevolver/benchmarks/kernelbench/runner.py#L207-L244](https://github.com/HKUST-KnowComp/MLEvolver/blob/d4012fc73e1ee471a9826dd28f3aa04ea33258c2/mlevolver/benchmarks/kernelbench/runner.py#L207-L244); [mlevolver/benchmarks/mlebench/runner.py#L67-L110](https://github.com/HKUST-KnowComp/MLEvolver/blob/d4012fc73e1ee471a9826dd28f3aa04ea33258c2/mlevolver/benchmarks/mlebench/runner.py#L67-L110)
- Basis: structural
- Confidence: high
- Caveats: Do not conflate algorithmic self-evolution or a persisted skill file with S4; a distinct cross-task external adaptation mechanism is not shown.

### Absence scope

- Surfaces inspected: Context retrieval, skill writer/library, deletion/merging/promotion modes, task-directory construction and runner.
- Plausible first-party paths checked: Model-generated future-attempt lessons, standing-rule nomination and reuse, operator policy configurations.
- Why no material first-party path remains: All emphasized paths optimize solving the assigned benchmark using its attempted solutions and evaluation results; no supplied prospective external capability-selection loop beyond the task.

## S5 — Policy and identity

- State: —
- Function: Resolve ultimate organizational identity/policy.
- Disturbance / variety regulated: Competing evaluation constraints, integrity, skill admissibility and budget.
- Decisive decision or feedback right: No identity-level policy resolution; fixed task objective/benchmark plus user-selected configuration.
- Decision owner: Operator and benchmark authors; optional model nominates operational technique rules subject to fixed veto.
- Supporting / enforcement mechanisms: Task prompts, promotion gates, standing rules and config.
- Closure path: Optional nomination → evidence/integrity veto and limit → retained rules injected into next coder prompt.
- Why this is / is not agent-owned: Promoted rules govern solution technique within a fixed purpose; they do not let an agent adjudicate the organization’s ultimate purpose or binding policy conflict.
- Evidence: [mlevolver/steps.py#L640-L673](https://github.com/HKUST-KnowComp/MLEvolver/blob/d4012fc73e1ee471a9826dd28f3aa04ea33258c2/mlevolver/steps.py#L640-L673); [mlevolver/skills/promotion.py#L164-L222](https://github.com/HKUST-KnowComp/MLEvolver/blob/d4012fc73e1ee471a9826dd28f3aa04ea33258c2/mlevolver/skills/promotion.py#L164-L222); [mlevolver/steps.py#L733-L747](https://github.com/HKUST-KnowComp/MLEvolver/blob/d4012fc73e1ee471a9826dd28f3aa04ea33258c2/mlevolver/steps.py#L733-L747); [configs/mlevolver.yaml#L1-L6](https://github.com/HKUST-KnowComp/MLEvolver/blob/d4012fc73e1ee471a9826dd28f3aa04ea33258c2/configs/mlevolver.yaml#L1-L6)
- Basis: structural
- Confidence: high
- Caveats: Standing rules are concrete operational constraints, not evidence of S5 ownership.

### Absence scope

- Surfaces inspected: Task identity, benchmark integrity veto, optional promotion and CLI/config.
- Plausible first-party paths checked: Model nomination and accepted standing rules, human configuration and task selection.
- Why no material first-party path remains: No ultimate-purpose dispute, legitimate decisive policy actor and returned governance mechanism over operations.

## Recursion

Benchmark tasks are separate runs of one agentic loop, not demonstrated recursively viable organizations. Model role phases do not imply organizational function ownership.

## Variety and escalation

Folding, model skill retrieval/writing, deletion, benchmark feedback and bounded iteration absorb research variety. Fatal errors and endpoint outage stop or return a recorded error; no independent algedonic channel to parent governance is established.

## Evidence gaps

Exact source revision review. No GPU benchmark runs, model response trials or independent reproduction of reported paper results. Negative states are bounded to the shipped benchmark modes, not future extensions or all possible reuse of the library files.
