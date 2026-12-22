---
harness_id: unified-research-harness
project_name: Unified Research Harness
repository: https://github.com/Bool1020/unified-research-harness
review_ref: 40ae46ac4b3c337312dfecbf53fbf3e830b6b03f
reviewed_at: 2026-12-22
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
# Unified Research Harness

## Review boundary

- System in focus: The distributed research-episode harness, including its native production batch runner and optional guided episode policies.
- Purpose and identity: Answer research queries and produce reproducible tool-call trajectories.
- Relevant environment: User-supplied research queries, model endpoints, search and page services, Python tools and optional benchmarks.
- Standard-distribution boundary: Python runtime, provider/tool adapters, manifest, production/evaluation runners and optional teacher-prefix/funnel policy distribution.
- Credited operating / distribution surfaces: Baseline and guided native ReAct runtime; production and evaluation share the same runtime.
- Adjacent first-party surfaces excluded from ownership: Offline benchmark grading, teacher-artifact preparation, SFT export and developer tests do not by themselves own operational metasystem decisions.
- First-party operating / deployment modes considered: Baseline, prefix continuation, saved context, guided funnel, concurrent production and benchmark sampling.
- Recursion level: Episode as operational unit within a configured batch; no larger research institution or training factory inferred.
- Reviewed revision: 40ae46ac4b3c337312dfecbf53fbf3e830b6b03f
- Observation date: 2026-12-22
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The README explicitly credits InternScience/ResearchHarness at 72e8a447, but this separate repository packages its own executable runtime, provider compatibility, resumable manifests, event records, evaluation and guidance/export surfaces; it is not merely a link or configuration pack for the upstream. The CLI creates a BatchRunner, a provider and tool factory; the runtime obtains model calls, enforces structured tool budgets, executes tools and closes the episode. Optional per-sample guidance policies are selected by an externally supplied experiment config, not by a whole-batch controller. Evidence: [README.md:1–22](https://github.com/Bool1020/unified-research-harness/blob/40ae46ac4b3c337312dfecbf53fbf3e830b6b03f/README.md#L1-L22); [scripts/produce.py:48–68](https://github.com/Bool1020/unified-research-harness/blob/40ae46ac4b3c337312dfecbf53fbf3e830b6b03f/scripts/produce.py#L48-L68); [src/unified_harness/guidance/factory.py:46–59](https://github.com/Bool1020/unified-research-harness/blob/40ae46ac4b3c337312dfecbf53fbf3e830b6b03f/src/unified_harness/guidance/factory.py#L46-L59); [src/unified_harness/runtime/react_runtime.py:502–565](https://github.com/Bool1020/unified-research-harness/blob/40ae46ac4b3c337312dfecbf53fbf3e830b6b03f/src/unified_harness/runtime/react_runtime.py#L502-L565).

## Operational model

A manifest job contains an independent query and rollout; each worker creates its own resources and drives the model through the supported ReAct loop. Within a guided episode the controller generates a transient reminder and guard assesses proposed model turns before executing tools. The manifest returns terminal state and retries failure by a fixed limit; offline scoring and training exports are data outputs, not a demonstrated next-batch adaptation loop.

## S1 — Operations

- State: A
- Function: Research queries through model-directed source discovery, processing and answer synthesis.
- Disturbance / variety regulated: Varying queries, missing evidence, provider and tool failures and context budgets.
- Decisive decision or feedback right: Choose evidence search, tool arguments, successive investigation steps and final answer.
- Decision owner: Episode model; guided mode additionally uses controller/guard model decisions at a turn level.
- Supporting / enforcement mechanisms: Tool registry, native-call parsing, turn/budget guard, provider retry, append-only trajectory, manifest.
- Closure path: Request model, execute its accepted tool calls, append tool result or error, repeat until model final response or terminal budget/failure.
- Boundary reachability: produce CLI constructs BatchRunner which calls run_episode; evaluation uses same runtime; no user-authored loop needed.
- Why this is / is not agent-owned: An external provider is configured, but the shipped native decision-action-observation loop supplies operational autonomy.
- Evidence: [scripts/produce.py:48–68](https://github.com/Bool1020/unified-research-harness/blob/40ae46ac4b3c337312dfecbf53fbf3e830b6b03f/scripts/produce.py#L48-L68); [src/unified_harness/production/batch_runner.py:104–115](https://github.com/Bool1020/unified-research-harness/blob/40ae46ac4b3c337312dfecbf53fbf3e830b6b03f/src/unified_harness/production/batch_runner.py#L104-L115); [src/unified_harness/runtime/react_runtime.py:435–461](https://github.com/Bool1020/unified-research-harness/blob/40ae46ac4b3c337312dfecbf53fbf3e830b6b03f/src/unified_harness/runtime/react_runtime.py#L435-L461); [src/unified_harness/runtime/react_runtime.py:502–565](https://github.com/Bool1020/unified-research-harness/blob/40ae46ac4b3c337312dfecbf53fbf3e830b6b03f/src/unified_harness/runtime/react_runtime.py#L502-L565); [README.md:88–90](https://github.com/Bool1020/unified-research-harness/blob/40ae46ac4b3c337312dfecbf53fbf3e830b6b03f/README.md#L88-L90)
- Basis: structural
- Confidence: high
- Caveats: Source review only, endpoint credential and tool deployment are required; no live provider run.

## S2 — Coordination

- State: —
- Function: No material agentic inter-episode coordination path established.
- Disturbance / variety regulated: Parallel workers could claim the same rollout.
- Decisive decision or feedback right: A specific inter-unit conflict-resolution judgment is not shipped.
- Decision owner: Manifest transaction and configured worker threads, not an agent coordinator.
- Supporting / enforcement mechanisms: Atomic SQLite claims, deterministic sharding, per-thread resources.
- Closure path: Pending job becomes running atomically; completion changes manifest state and bounded retry eligibility.
- Why this is / is not agent-owned: This is deterministic job admission/exclusion; separate episodes do not negotiate or modify one another's behavior.
- Evidence: [src/unified_harness/production/manifest.py:74–111](https://github.com/Bool1020/unified-research-harness/blob/40ae46ac4b3c337312dfecbf53fbf3e830b6b03f/src/unified_harness/production/manifest.py#L74-L111); [src/unified_harness/production/batch_runner.py:104–115](https://github.com/Bool1020/unified-research-harness/blob/40ae46ac4b3c337312dfecbf53fbf3e830b6b03f/src/unified_harness/production/batch_runner.py#L104-L115); [src/unified_harness/production/batch_runner.py:136–160](https://github.com/Bool1020/unified-research-harness/blob/40ae46ac4b3c337312dfecbf53fbf3e830b6b03f/src/unified_harness/production/batch_runner.py#L136-L160); [README.md:246–266](https://github.com/Bool1020/unified-research-harness/blob/40ae46ac4b3c337312dfecbf53fbf3e830b6b03f/README.md#L246-L266)
- Basis: structural
- Confidence: high
- Caveats: Bounded to shipped source at this revision, not arbitrary future composition.

### Absence scope

- Surfaces inspected: Manifest, worker runner, independent rollout input, optional policy factory.
- Plausible first-party paths checked: Duplicate claim prevention, interruption recovery, parallel calls, guided controller.
- Why no material first-party path remains: Atomic queueing prevents duplicate processing but exposes no agent-owned or function-specific composable coordination path across operational units; guided policies concern one episode.

## S3 — Inside-and-now control

- State: —
- Function: No autonomous or returned parent whole-batch current-control mode established.
- Disturbance / variety regulated: Current resource contention, spending and stalled episodes.
- Decisive decision or feedback right: No discretionary cross-episode priority, quota allocation or intervention decision linked to an aggregate current view.
- Decision owner: Operator sets static inputs; runner follows them.
- Supporting / enforcement mechanisms: Worker counts, config hashes, manifest counters, fixed retries and per-episode budgets.
- Closure path: Collect counts and terminal results; retry failed episode within preset limit, not reallocate whole-batch commitments.
- Why this is / is not agent-owned: The guard/controller alters candidate turns of a single episode, not the batch portfolio; starting CLI parameters are not a current parent-control loop.
- Evidence: [scripts/produce.py:15–68](https://github.com/Bool1020/unified-research-harness/blob/40ae46ac4b3c337312dfecbf53fbf3e830b6b03f/scripts/produce.py#L15-L68); [src/unified_harness/production/batch_runner.py:104–160](https://github.com/Bool1020/unified-research-harness/blob/40ae46ac4b3c337312dfecbf53fbf3e830b6b03f/src/unified_harness/production/batch_runner.py#L104-L160); [src/unified_harness/production/manifest.py:104–118](https://github.com/Bool1020/unified-research-harness/blob/40ae46ac4b3c337312dfecbf53fbf3e830b6b03f/src/unified_harness/production/manifest.py#L104-L118); [src/unified_harness/runtime/react_runtime.py:326–333](https://github.com/Bool1020/unified-research-harness/blob/40ae46ac4b3c337312dfecbf53fbf3e830b6b03f/src/unified_harness/runtime/react_runtime.py#L326-L333); [configs/runtime.yaml:8–41](https://github.com/Bool1020/unified-research-harness/blob/40ae46ac4b3c337312dfecbf53fbf3e830b6b03f/configs/runtime.yaml#L8-L41)
- Basis: structural
- Confidence: high
- Caveats: Bounded to shipped source at this revision, not arbitrary future composition.

### Absence scope

- Surfaces inspected: Production CLI, manifest, batch runner, runtime budgets and funnel policy.
- Plausible first-party paths checked: Runtime-owned retries, task-local control, possible operator intervention through counts/config.
- Why no material first-party path remains: No shipped supervisory actor or returned live parent decision consuming a whole-batch view and changing current commitments; generic configuration alone does not close S3.

## S3* — Complementary audit

- State: —
- Function: No complementary organizational audit path established.
- Disturbance / variety regulated: Incorrect answers or biased guided candidates.
- Decisive decision or feedback right: Episode guard and benchmark grader decide quality within ordinary sampled output workflow.
- Decision owner: Configured guard/judge models or exact grader.
- Supporting / enforcement mechanisms: Candidate guard evaluation, reference comparison, artifact validator and separate report output.
- Closure path: Guard selects/rejects candidate before tool execution; benchmark grade writes output and statistics after terminal episode.
- Why this is / is not agent-owned: Pre-tool guard is ordinary episode selection; result grading is external reference QA, not complementary access independently cross-checking operational reporting and returning findings to system control.
- Evidence: [src/unified_harness/guidance/policies.py:271–327](https://github.com/Bool1020/unified-research-harness/blob/40ae46ac4b3c337312dfecbf53fbf3e830b6b03f/src/unified_harness/guidance/policies.py#L271-L327); [src/unified_harness/runtime/react_runtime.py:449–499](https://github.com/Bool1020/unified-research-harness/blob/40ae46ac4b3c337312dfecbf53fbf3e830b6b03f/src/unified_harness/runtime/react_runtime.py#L449-L499); [src/unified_harness/benchmarks/base.py:253–311](https://github.com/Bool1020/unified-research-harness/blob/40ae46ac4b3c337312dfecbf53fbf3e830b6b03f/src/unified_harness/benchmarks/base.py#L253-L311); [src/unified_harness/production/batch_runner.py:74–115](https://github.com/Bool1020/unified-research-harness/blob/40ae46ac4b3c337312dfecbf53fbf3e830b6b03f/src/unified_harness/production/batch_runner.py#L74-L115); [scripts/export_sft.py:14–30](https://github.com/Bool1020/unified-research-harness/blob/40ae46ac4b3c337312dfecbf53fbf3e830b6b03f/scripts/export_sft.py#L14-L30)
- Basis: structural
- Confidence: high
- Caveats: Bounded to shipped source at this revision, not arbitrary future composition.

### Absence scope

- Surfaces inspected: Guided turn guard, asynchronous evaluator, production judgment hook, exporter.
- Plausible first-party paths checked: Separate model checks, reference-backed result evaluation, training eligibility and format validation.
- Why no material first-party path remains: No organizational reporting claim, independent complementary verification and corresponding control correction is wired; terminal judgment is collected, not returned to current batch intervention.

## S4 — Outside-and-then intelligence

- State: —
- Function: No closed prospective adaptation of harness capability established.
- Disturbance / variety regulated: Future performance requirements or provider changes.
- Decisive decision or feedback right: No first-party organizational choice of future capability based on external/future sensing.
- Decision owner: Operator supplies model/policy configuration and optionally consumes exports.
- Supporting / enforcement mechanisms: Teacher prefix artifact, guidance policy, separate evaluation, SFT exports.
- Closure path: Offline export produces JSONL; later episode consumes selected static artifacts/configuration when invoked.
- Why this is / is not agent-owned: Episode search senses task environment, not outside-and-then organizational conditions; no training/adoption decision and return loop is supplied.
- Evidence: [README.md:268–329](https://github.com/Bool1020/unified-research-harness/blob/40ae46ac4b3c337312dfecbf53fbf3e830b6b03f/README.md#L268-L329); [scripts/export_sft.py:14–30](https://github.com/Bool1020/unified-research-harness/blob/40ae46ac4b3c337312dfecbf53fbf3e830b6b03f/scripts/export_sft.py#L14-L30); [src/unified_harness/guidance/factory.py:26–59](https://github.com/Bool1020/unified-research-harness/blob/40ae46ac4b3c337312dfecbf53fbf3e830b6b03f/src/unified_harness/guidance/factory.py#L26-L59); [scripts/evaluate.py:85–99](https://github.com/Bool1020/unified-research-harness/blob/40ae46ac4b3c337312dfecbf53fbf3e830b6b03f/scripts/evaluate.py#L85-L99); [scripts/evaluate.py:116–146](https://github.com/Bool1020/unified-research-harness/blob/40ae46ac4b3c337312dfecbf53fbf3e830b6b03f/scripts/evaluate.py#L116-L146)
- Basis: structural
- Confidence: high
- Caveats: Bounded to shipped source at this revision, not arbitrary future composition.

### Absence scope

- Surfaces inspected: Experiment configurations, teacher artifacts, provider adapters, evaluation and SFT exporter.
- Plausible first-party paths checked: Teacher-prefix reuse, permanent episode-local fallback, benchmark comparison, training export and operator configuration.
- Why no material first-party path remains: Artifact generation/config selection/export have no shipped sensing-to-judgment-to-adopted future capability path; offline datasets do not establish S4.

## S5 — Policy and identity

- State: —
- Function: No differentiated binding identity or ultimate-policy decision process established.
- Disturbance / variety regulated: Change of organization purpose or governing autonomy envelope.
- Decisive decision or feedback right: No system-level policy adoption or exception decision function.
- Decision owner: Operator selects run configuration and static prompts.
- Supporting / enforcement mechanisms: Versioned prompt, config hash, provider/tool budgets, configured experiments.
- Closure path: Selected config constrains episode runtime; no identity or policy governance return loop beyond startup configuration.
- Why this is / is not agent-owned: A class named EpisodePolicy and selected experimental tool rules govern task execution, not ultimate organizational authority balancing current and future viability.
- Evidence: [configs/runtime.yaml:1–41](https://github.com/Bool1020/unified-research-harness/blob/40ae46ac4b3c337312dfecbf53fbf3e830b6b03f/configs/runtime.yaml#L1-L41); [scripts/produce.py:15–68](https://github.com/Bool1020/unified-research-harness/blob/40ae46ac4b3c337312dfecbf53fbf3e830b6b03f/scripts/produce.py#L15-L68); [src/unified_harness/guidance/factory.py:26–59](https://github.com/Bool1020/unified-research-harness/blob/40ae46ac4b3c337312dfecbf53fbf3e830b6b03f/src/unified_harness/guidance/factory.py#L26-L59); [README.md:62–90](https://github.com/Bool1020/unified-research-harness/blob/40ae46ac4b3c337312dfecbf53fbf3e830b6b03f/README.md#L62-L90); [README.md:293–306](https://github.com/Bool1020/unified-research-harness/blob/40ae46ac4b3c337312dfecbf53fbf3e830b6b03f/README.md#L293-L306)
- Basis: structural
- Confidence: high
- Caveats: Bounded to shipped source at this revision, not arbitrary future composition.

### Absence scope

- Surfaces inspected: Runtime and experiment YAML, production CLI, policy factory, guard and evaluation boundary.
- Plausible first-party paths checked: Prompt and budget settings, guard policy changes, externally supplied operator selection.
- Why no material first-party path remains: No supplied authority-bearing policy/identity judgment and return path; operator configuration is not enough for P without a qualifying function.

## Recursion

Worker instances execute separately identified query/rollout episodes. The controller and guard are distinct task-level model roles inside one episode; they are not automatically autonomous S1 units at a higher recursion.

## Variety and escalation

Retries, context compaction, structured function validation and budgets regulate task-local disturbances. The batch manifest requeues failed attempts or records terminal failure; benchmark judgments and training exports do not close a whole-batch intervention or adaptation path.

## Evidence gaps

Static inspection of the exact commit. No live model, credentialed external services, benchmark runs or independent semantic audit performed. The derivative's separate native runtime and added operational mechanisms support distinct repository identity, not a claim about independent authorship. No credit is borrowed from upstream ResearchHarness or hypothetical future training.
