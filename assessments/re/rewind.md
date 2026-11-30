---
harness_id: rewind
project_name: Rewind
repository: https://github.com/Venu005/rewind
review_ref: 8b26523619806a821a7d1bbe64317816002ed065
reviewed_at: 2026-11-30
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: —
autonomy_s3: —
autonomy_s3_star: A
autonomy_s4: —
autonomy_s5: —
---

# Rewind

## Review boundary

- System in focus: Rewind's installed Python runtime, its eval/replay commands and distributable composite eval Action.
- Purpose and identity: Run coding tasks with reproducible traces and independently evaluate selected trials.
- Relevant environment: User task, provider, local or Docker workspace, optional MCP, recordings, fixtures and optional CI consumer.
- Standard-distribution boundary: Installed CLI's run, record, replay, snapshot/fork and eval paths, plus the reusable eval Action.
- Credited operating / distribution surfaces: CLI, native loop, guarded tools, record store, replay and fork, evaluator and eval Action.
- Adjacent first-party surfaces excluded from ownership: Maintainer-owned CI scheduling, tests, benchmark fixtures as workloads and repository authority. Providers and Docker are dependencies.
- First-party operating / deployment modes considered: Live coding, replay, continuation from a snapshot, installed evaluator and reusable Action with a configured baseline.
- Recursion level: One operating agent per task. The evaluation layer observes distinct trials of the same harness.
- Reviewed revision: 8b26523619806a821a7d1bbe64317816002ed065
- Observation date: 2026-11-30
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The native loop sends task and tool schemas to a model and returns tool observations. Guarded tools enforce policy and may ask the operator. Recording wraps providers and tools and can save workspace snapshots. Replay injects recorded model and tool events. Fork restores a snapshot and starts live execution from the chosen step. The eval command constructs isolated trials, checks their outputs and can gate regressions against a baseline. [pyproject.toml:32](https://github.com/Venu005/rewind/blob/8b26523619806a821a7d1bbe64317816002ed065/pyproject.toml#L32) · [src/rewind/cli.py:204](https://github.com/Venu005/rewind/blob/8b26523619806a821a7d1bbe64317816002ed065/src/rewind/cli.py#L204) · [src/rewind/loop.py:206](https://github.com/Venu005/rewind/blob/8b26523619806a821a7d1bbe64317816002ed065/src/rewind/loop.py#L206) · [src/rewind/policy/gate.py:97](https://github.com/Venu005/rewind/blob/8b26523619806a821a7d1bbe64317816002ed065/src/rewind/policy/gate.py#L97) · [src/rewind/record/recorder.py:402](https://github.com/Venu005/rewind/blob/8b26523619806a821a7d1bbe64317816002ed065/src/rewind/record/recorder.py#L402) · [src/rewind/replay/replayer.py:40](https://github.com/Venu005/rewind/blob/8b26523619806a821a7d1bbe64317816002ed065/src/rewind/replay/replayer.py#L40) · [src/rewind/replay/fork.py:144](https://github.com/Venu005/rewind/blob/8b26523619806a821a7d1bbe64317816002ed065/src/rewind/replay/fork.py#L144) · [src/rewind/evals/runner.py:139](https://github.com/Venu005/rewind/blob/8b26523619806a821a7d1bbe64317816002ed065/src/rewind/evals/runner.py#L139) · [action/action.yml:62](https://github.com/Venu005/rewind/blob/8b26523619806a821a7d1bbe64317816002ed065/action/action.yml#L62)

## Operational model

A model chooses intermediate actions and final output. Application code enforces operator constraints and records the run. In eval mode a separately invoked model can judge the trial's result against a rubric and direct workspace evidence.

## S1 — Operations

- State: A
- Function: Execute coding tasks in the selected workspace.
- Disturbance / variety regulated: Partial information, changing workspace, tool observations and provider errors.
- Decisive decision or feedback right: Choose tool actions, revisions and final output.
- Decision owner: Rewind's operating model agent.
- Supporting / enforcement mechanisms: Provider adapters, workspace, registry, guarded execution and limits.
- Closure path: Model calls lead to tool execution, tool results re-enter the same context and the next request can revise the work.
- Why this is / is not agent-owned: Removing the model while retaining the registry and policy eliminates the choice of substantive action and completion.
- Evidence: [src/rewind/cli.py:204](https://github.com/Venu005/rewind/blob/8b26523619806a821a7d1bbe64317816002ed065/src/rewind/cli.py#L204) · [src/rewind/loop.py:206](https://github.com/Venu005/rewind/blob/8b26523619806a821a7d1bbe64317816002ed065/src/rewind/loop.py#L206) · [src/rewind/loop.py:254](https://github.com/Venu005/rewind/blob/8b26523619806a821a7d1bbe64317816002ed065/src/rewind/loop.py#L254) · [src/rewind/policy/gate.py:97](https://github.com/Venu005/rewind/blob/8b26523619806a821a7d1bbe64317816002ed065/src/rewind/policy/gate.py#L97)
- Basis: Structural, from source pinned to the reviewed revision.
- Confidence: High within the declared source boundary.
- Caveats: Source inspection only. Live provider behavior was outside the observation.
- Boundary reachability: The installed run command constructs the provider, registry and guard and uses the shipped agent loop.

## S2 — Coordination

- State: —
- Function: Attenuate interference among distinct operations.
- Disturbance / variety regulated: Contention across trials and forks.
- Decisive decision or feedback right: No inter-unit decision path.
- Decision owner: No qualifying owner established.
- Supporting / enforcement mechanisms: Per-trial sandbox and fixed concurrency semaphore.
- Closure path: Forks start from snapshots and eval trials run separately.
- Why this is / is not agent-owned: Isolation and fixed evaluation throughput have no inter-agent adjustment loop.
- Evidence: [src/rewind/evals/runner.py:107](https://github.com/Venu005/rewind/blob/8b26523619806a821a7d1bbe64317816002ed065/src/rewind/evals/runner.py#L107) · [src/rewind/evals/runner.py:132](https://github.com/Venu005/rewind/blob/8b26523619806a821a7d1bbe64317816002ed065/src/rewind/evals/runner.py#L132) · [src/rewind/replay/fork.py:144](https://github.com/Venu005/rewind/blob/8b26523619806a821a7d1bbe64317816002ed065/src/rewind/replay/fork.py#L144)
- Basis: Structural, from source pinned to the reviewed revision.
- Confidence: High within the declared source boundary.
- Caveats: Source inspection only. Live provider behavior was outside the observation.

### Absence scope

- Surfaces inspected: Trial isolation, semaphore and fork flow.
- Plausible first-party paths checked: Parallel trials and continuation from a historic snapshot.
- Why no material first-party path remains: No feedback adjusts a witnessed interaction between trial agents.

## S3 — Inside-and-now control

- State: —
- Function: Regulate current work and resources for the whole.
- Disturbance / variety regulated: In-flight tool risk and budget use.
- Decisive decision or feedback right: No qualifying whole-current regulator.
- Decision owner: No qualifying owner established.
- Supporting / enforcement mechanisms: Tool approvals, run budgets and baseline check.
- Closure path: Approval operates on a tool call. A baseline regression feeds a quality gate.
- Why this is / is not agent-owned: The operating scope of these mechanisms is a call, run or evaluation result.
- Evidence: [src/rewind/policy/gate.py:97](https://github.com/Venu005/rewind/blob/8b26523619806a821a7d1bbe64317816002ed065/src/rewind/policy/gate.py#L97) · [src/rewind/loop.py:131](https://github.com/Venu005/rewind/blob/8b26523619806a821a7d1bbe64317816002ed065/src/rewind/loop.py#L131) · [src/rewind/cli.py:637](https://github.com/Venu005/rewind/blob/8b26523619806a821a7d1bbe64317816002ed065/src/rewind/cli.py#L637)
- Basis: Structural, from source pinned to the reviewed revision.
- Confidence: High within the declared source boundary.
- Caveats: Source inspection only. Live provider behavior was outside the observation.

### Absence scope

- Surfaces inspected: Approval, usage budgets, fork and evaluation gate.
- Plausible first-party paths checked: Tool approvals, cost/time limits and trial regression intervention.
- Why no material first-party path remains: No current owner revises commitments or allocations based on a view of the whole.

## S3* — Complementary audit

- State: A
- Function: Audit selected trial outcome claims with direct workspace evidence and a separate judgment context.
- Disturbance / variety regulated: Final answer or stop reason can diverge from the actual task outcome.
- Decisive decision or feedback right: Render a rubric verdict independently of the trial's conclusion.
- Decision owner: Separately invoked LLMJudge in the eval mode with a rubric check.
- Supporting / enforcement mechanisms: Fixture diff reader, isolated workspace, report, baseline comparator and Action status.
- Closure path: Eval sends task, answer, direct workspace diff and rubric to the judge. Verdict contributes to trial pass/fail. Baseline comparison carries regression into the configured Action's exit status.
- Why this is / is not agent-owned: The operating agent cannot choose the rubric verdict. Holding its answer fixed and removing the judge leaves no passed rubric judgment.
- Evidence: [src/rewind/evals/checks.py:76](https://github.com/Venu005/rewind/blob/8b26523619806a821a7d1bbe64317816002ed065/src/rewind/evals/checks.py#L76) · [src/rewind/evals/checks.py:212](https://github.com/Venu005/rewind/blob/8b26523619806a821a7d1bbe64317816002ed065/src/rewind/evals/checks.py#L212) · [src/rewind/evals/runner.py:91](https://github.com/Venu005/rewind/blob/8b26523619806a821a7d1bbe64317816002ed065/src/rewind/evals/runner.py#L91) · [src/rewind/evals/runner.py:188](https://github.com/Venu005/rewind/blob/8b26523619806a821a7d1bbe64317816002ed065/src/rewind/evals/runner.py#L188) · [src/rewind/cli.py:637](https://github.com/Venu005/rewind/blob/8b26523619806a821a7d1bbe64317816002ed065/src/rewind/cli.py#L637) · [action/action.yml:101](https://github.com/Venu005/rewind/blob/8b26523619806a821a7d1bbe64317816002ed065/action/action.yml#L101)
- Basis: Structural, from source pinned to the reviewed revision.
- Confidence: High within the declared source boundary.
- Caveats: Source inspection only. Live provider behavior was outside the observation.
- Boundary reachability: The installed eval command and reusable Action instantiate the judge for rubric checks. This mode uses a rubric-bearing suite, provider access and a configured baseline, with judge wiring provided by Rewind.
- Claim being audited: The trial outcome meets the evaluator's task rubric and contributes to expected pass rate.
- Ordinary reporting path: The S1 loop returns its final text and stop reason.
- Complementary access path: The evaluator reads the workspace created for the trial and compares it with its original fixture independently of S1's final report.
- Independence boundary: A separate invocation receives a fixed judge prompt and rubric without the trial's conversation or tools. It may use the same model family or provider.
- Who acts on findings: The eval harness aggregates results and the configured Action turns a regression into a failed integration check. Maintainers retain integration authority.

## S4 — Outside-and-then intelligence

- State: —
- Function: Develop prospective operating capability adaptations.
- Disturbance / variety regulated: Changes in providers, model performance or deployment needs.
- Decisive decision or feedback right: No externally informed adaptation decision and return.
- Decision owner: No qualifying owner established.
- Supporting / enforcement mechanisms: Fork overrides, baselines, notes and compaction.
- Closure path: Forks and evaluations report comparison results and the operator selects new settings.
- Why this is / is not agent-owned: Experimental variation does not itself establish a first-party path for capability adaptation.
- Evidence: [src/rewind/replay/fork.py:76](https://github.com/Venu005/rewind/blob/8b26523619806a821a7d1bbe64317816002ed065/src/rewind/replay/fork.py#L76) · [src/rewind/replay/fork.py:144](https://github.com/Venu005/rewind/blob/8b26523619806a821a7d1bbe64317816002ed065/src/rewind/replay/fork.py#L144) · [src/rewind/evals/baseline.py:122](https://github.com/Venu005/rewind/blob/8b26523619806a821a7d1bbe64317816002ed065/src/rewind/evals/baseline.py#L122) · [src/rewind/cli.py:637](https://github.com/Venu005/rewind/blob/8b26523619806a821a7d1bbe64317816002ed065/src/rewind/cli.py#L637)
- Basis: Structural, from source pinned to the reviewed revision.
- Confidence: High within the declared source boundary.
- Caveats: Source inspection only. Live provider behavior was outside the observation.

### Absence scope

- Surfaces inspected: Model variants, note/compaction handling and evaluation baseline.
- Plausible first-party paths checked: Testing alternative model/settings and manually selecting a later run.
- Why no material first-party path remains: There is no supplied loop from a prospective external finding to an accepted change of maintained capability.

## S5 — Policy and identity

- State: —
- Function: Resolve a question of identity or ultimate policy.
- Disturbance / variety regulated: Competing views of permitted operating authority.
- Decisive decision or feedback right: No surfaced identity-level decision and return.
- Decision owner: No qualifying owner established.
- Supporting / enforcement mechanisms: Run configuration, guarded tool calls and evaluation policy defaults.
- Closure path: A loaded policy constrains execution. A tool answer changes disposition for a call or matching approval key.
- Why this is / is not agent-owned: The provided rights concern selecting run input and individual tool execution.
- Evidence: [src/rewind/cli.py:124](https://github.com/Venu005/rewind/blob/8b26523619806a821a7d1bbe64317816002ed065/src/rewind/cli.py#L124) · [src/rewind/policy/gate.py:97](https://github.com/Venu005/rewind/blob/8b26523619806a821a7d1bbe64317816002ed065/src/rewind/policy/gate.py#L97) · [src/rewind/policy/gate.py:122](https://github.com/Venu005/rewind/blob/8b26523619806a821a7d1bbe64317816002ed065/src/rewind/policy/gate.py#L122) · [src/rewind/evals/runner.py:149](https://github.com/Venu005/rewind/blob/8b26523619806a821a7d1bbe64317816002ed065/src/rewind/evals/runner.py#L149)
- Basis: Structural, from source pinned to the reviewed revision.
- Confidence: High within the declared source boundary.
- Caveats: Source inspection only. Live provider behavior was outside the observation.

### Absence scope

- Surfaces inspected: Policy loading and interactive/noninteractive enforcement.
- Plausible first-party paths checked: Static policy, approve once/always, runtime refusal and CI result.
- Why no material first-party path remains: No identity-level issue and returned authority decision path is supplied.

## Recursion

One operating unit per trial or run. The separately invoked evaluation judge is outside the trial's operational decision context.

## Variety and escalation

Provider selection, compaction, policy, workspaces and budgets absorb routine variation. Errors and failed checks surface to operators and integration control.

## Evidence gaps

The tested boundary is source-backed. Provider calls, real Docker jobs, deployment-specific CI controls and independent judge agreement were not observed.
