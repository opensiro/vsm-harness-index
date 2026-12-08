---
harness_id: lintel
project_name: Lintel
repository: https://github.com/najdimhmd/lintel
review_ref: 31cea11c184565ffdb609f10b959582a703aeec9
reviewed_at: 2026-12-08
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: —
autonomy_s3: P
autonomy_s3_star: A
autonomy_s4: —
autonomy_s5: —
---

# Lintel

## Review boundary

- System in focus: One local Lintel coding session or milestone-oriented project build.
- Purpose and identity: Produce source changes for a user-defined coding task or project plan with checks and review.
- Relevant environment: A local or container workspace, Git branch, commands/checks, target files and configured model providers.
- Standard-distribution boundary: Shipped Python CLI, agent/tool/provider loop, milestone driver, state and watch UI.
- Credited operating / distribution surfaces: `lintel run`; `lintel project` with the builder, project checks, separate review and optional owner checkpoints; watch as observation.
- Adjacent first-party surfaces excluded from ownership: Offline evaluation, scripted test providers and repository development/release machinery.
- First-party operating / deployment modes considered: Single task; serial project with independent review enabled; project with operator checkpoints.
- Recursion level: One task or one project build; successive milestones are commitments of that build.
- Reviewed revision: 31cea11c184565ffdb609f10b959582a703aeec9
- Observation date: 2026-12-08
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The CLI runs the tool-using agent directly or builds a project serially from a plan. The agent records trajectory and context across turns. Project mode stores milestone records and budget, runs configured checks, calls a fresh reviewer, and writes a commit only when the current gate path permits it. Checkpoints can stop progression for the operator. [README.md](https://github.com/najdimhmd/lintel/blob/31cea11c184565ffdb609f10b959582a703aeec9/README.md), [src/lintel_harness/cli.py](https://github.com/najdimhmd/lintel/blob/31cea11c184565ffdb609f10b959582a703aeec9/src/lintel_harness/cli.py#L220-L322), [src/lintel_harness/agent.py](https://github.com/najdimhmd/lintel/blob/31cea11c184565ffdb609f10b959582a703aeec9/src/lintel_harness/agent.py), [src/lintel_harness/project.py](https://github.com/najdimhmd/lintel/blob/31cea11c184565ffdb609f10b959582a703aeec9/src/lintel_harness/project.py#L1291-L1376)

## Operational model

The builder changes the workspace and consumes shell/file observations. Separate review judges work that already passed the configured done-check. The project driver maintains state and enforces configured limits, checks and ordering. The operator owns any checkpoint decision.

## S1 — Operations

- State: A
- Function: Carry out requested coding changes in the target workspace.
- Disturbance / variety regulated: Task requirements, tool observations and failing checks.
- Decisive decision or feedback right: Select next workspace action, interpret observations and decide how to address requirements or failures.
- Decision owner: Configured builder model.
- Supporting / enforcement mechanisms: Tool definitions, environment, permission checks, planning/context machinery and project bounds.
- Closure path: Tool results are returned to the model; revised work is checked, reviewed and committed in project mode.
- Boundary reachability: `cmd_run` calls the agent and `cmd_project` supplies the project driver that runs the builder.
- Why this is / is not agent-owned: Removing the builder model removes discretionary coding and remediation; command tools and project gates remain.
- Evidence: [src/lintel_harness/cli.py](https://github.com/najdimhmd/lintel/blob/31cea11c184565ffdb609f10b959582a703aeec9/src/lintel_harness/cli.py#L220-L322), [src/lintel_harness/agent.py](https://github.com/najdimhmd/lintel/blob/31cea11c184565ffdb609f10b959582a703aeec9/src/lintel_harness/agent.py), [src/lintel_harness/project.py](https://github.com/najdimhmd/lintel/blob/31cea11c184565ffdb609f10b959582a703aeec9/src/lintel_harness/project.py#L1378-L1525)
- Basis: structural
- Confidence: high
- Caveats: Plan and checks are supplied by the operator in project mode.

## S2 — Coordination

- State: —
- Function: Inter-S1 coordination within one project build was not established.
- Disturbance / variety regulated: Potential conflict among workspace work and subsequent milestone commitments.
- Decisive decision or feedback right: No separate inter-unit coordination decision is established.
- Decision owner: No qualifying owner identified.
- Supporting / enforcement mechanisms: One project lock, serial plan traversal and branch integrity checks.
- Closure path: A milestone precedes the next; audit feedback returns to the builder.
- Boundary reachability: Reviewed the shipped project entry and serial build driver.
- Why this is / is not agent-owned: The fresh reviewer audits output; milestones reuse a serial operational path.
- Evidence: [src/lintel_harness/project.py](https://github.com/najdimhmd/lintel/blob/31cea11c184565ffdb609f10b959582a703aeec9/src/lintel_harness/project.py#L1021-L1048), [src/lintel_harness/project.py](https://github.com/najdimhmd/lintel/blob/31cea11c184565ffdb609f10b959582a703aeec9/src/lintel_harness/project.py#L1291-L1344), [src/lintel_harness/project.py](https://github.com/najdimhmd/lintel/blob/31cea11c184565ffdb609f10b959582a703aeec9/src/lintel_harness/project.py#L1580-L1622)
- Basis: structural
- Confidence: high
- Caveats: Separate projects operated by a user are beyond the declared build boundary.

### Absence scope

- Surfaces inspected: CLI project wiring, project lock, scheduler, milestone/review handoff.
- Plausible first-party paths checked: Parallel builders, simultaneous claimants for the same build and review feedback as inter-S1 coordination.
- Why no material first-party path remains: The driver serializes one builder commitment at a time. Locks protect its state and the separate reviewer performs complementary evaluation.

## S3 — Inside-and-now control

- State: P
- Function: Regulate continued execution or rework across the project's current milestones.
- Disturbance / variety regulated: Mismatch between accepted work and current project commitments.
- Decisive decision or feedback right: Decide whether to release the next committed work or keep the project stopped and restart from a selected milestone.
- Decision owner: Project owner/operator in checkpoint mode.
- Supporting / enforcement mechanisms: Persisted milestone history, Git evidence, watch view, review findings, `_checkpoint`, and `--redo`.
- Closure path: The operator's approval sets `reviewed` and releases the milestone barrier; refusal preserves the stop, and explicit redo resets the selected milestone and its successors.
- Boundary reachability: `lintel project` exposes milestone checkpoint and redo configuration in the shipped CLI.
- Why this is / is not agent-owned: The operator makes the discretionary project decision; ordered scheduling, caps and guards enforce authored rules.
- Evidence: [src/lintel_harness/cli.py](https://github.com/najdimhmd/lintel/blob/31cea11c184565ffdb609f10b959582a703aeec9/src/lintel_harness/cli.py#L494-L531), [src/lintel_harness/project.py](https://github.com/najdimhmd/lintel/blob/31cea11c184565ffdb609f10b959582a703aeec9/src/lintel_harness/project.py#L962-L994), [src/lintel_harness/project.py](https://github.com/najdimhmd/lintel/blob/31cea11c184565ffdb609f10b959582a703aeec9/src/lintel_harness/project.py#L1291-L1376), [src/lintel_harness/watch/data.py](https://github.com/najdimhmd/lintel/blob/31cea11c184565ffdb609f10b959582a703aeec9/src/lintel_harness/watch/data.py)
- Basis: structural
- Confidence: medium
- Caveats: Only project-level continuation/rework in supervised mode is credited.
- Whole-system current view: Project plan and persisted milestone outcomes, recorded cost and audit findings, with watch and commit evidence.
- Current-control decision scope: Hold or continue the build at project checkpoints, or invalidate a milestone and its dependent subsequent work.

## S3* — Complementary audit

- State: A
- Function: Complement the builder's own work and deterministic done-check with a fresh judgment of actual changes.
- Disturbance / variety regulated: Local defects or rule violations that can survive self-report and the configured check.
- Decisive decision or feedback right: Distinguish blocking findings from deferred suggestions by inspecting the work against the milestone.
- Decision owner: Fresh reviewer agent with separately constructed run context.
- Supporting / enforcement mechanisms: Staged tree, diff summary, independently prompted model, parsed findings and bounded review rounds.
- Closure path: Blocking findings are saved and injected into the subsequent builder prompt before the done-check and commit path.
- Boundary reachability: Standard CLI project mode constructs the reviewer unless disabled and calls it after the done-check.
- Why this is / is not agent-owned: The reviewer makes the judgment. The driver preserves the worktree snapshot and routes the judgment.
- Evidence: [src/lintel_harness/cli.py](https://github.com/najdimhmd/lintel/blob/31cea11c184565ffdb609f10b959582a703aeec9/src/lintel_harness/cli.py#L267-L306), [src/lintel_harness/project.py](https://github.com/najdimhmd/lintel/blob/31cea11c184565ffdb609f10b959582a703aeec9/src/lintel_harness/project.py#L666-L687), [src/lintel_harness/project.py](https://github.com/najdimhmd/lintel/blob/31cea11c184565ffdb609f10b959582a703aeec9/src/lintel_harness/project.py#L1496-L1515), [src/lintel_harness/project.py](https://github.com/najdimhmd/lintel/blob/31cea11c184565ffdb609f10b959582a703aeec9/src/lintel_harness/project.py#L1580-L1668)
- Basis: structural
- Confidence: high
- Caveats: Same model may be selected for both roles; independence here is separation of run and reporting, with optional additional review rounds.
- Claim being audited: The current milestone change meets its plan and rules after the ordinary done-check.
- Ordinary reporting path: Builder trajectory and first-party configured milestone done-check.
- Complementary access path: Fresh reviewer on the same workspace inspecting the staged change against its base.
- Independence boundary: Prepared from the project plan and diff context, with a fresh agent instance and separate trajectory; reviewer writes are restored.
- Who acts on findings: Project driver returns blocking findings to the builder before the next check.

## S4 — Outside-and-then intelligence

- State: —
- Function: No established outside-and-then adaptation of the project harness.
- Disturbance / variety regulated: Changes in requirements, providers or future operating conditions.
- Decisive decision or feedback right: No shipped judgment loop selecting changes to the harness's future operational repertoire.
- Decision owner: No qualifying owner identified.
- Supporting / enforcement mechanisms: Task planning, context management, provider configuration, evaluation suite and user-edited build plans.
- Closure path: Planning and review alter the software project or current run; evaluation is not wired to capability adoption.
- Boundary reachability: Checked runtime modes and adjacent evaluation entry.
- Why this is / is not agent-owned: The task planner reasons about building requested software under an existing capability envelope.
- Evidence: [src/lintel_harness/planning.py](https://github.com/najdimhmd/lintel/blob/31cea11c184565ffdb609f10b959582a703aeec9/src/lintel_harness/planning.py), [src/lintel_harness/cli.py](https://github.com/najdimhmd/lintel/blob/31cea11c184565ffdb609f10b959582a703aeec9/src/lintel_harness/cli.py#L385-L431), [src/lintel_harness/project.py](https://github.com/najdimhmd/lintel/blob/31cea11c184565ffdb609f10b959582a703aeec9/src/lintel_harness/project.py#L1291-L1330)
- Basis: structural
- Confidence: medium
- Caveats: A user can externally revise the plan or provider.

### Absence scope

- Surfaces inspected: Planning, milestone reruns, provider/configuration and evaluation entry points.
- Plausible first-party paths checked: Operational learning from reviewer feedback, adapting providers from evaluations, operator changes after new constraints.
- Why no material first-party path remains: Findings repair the present deliverable; evaluation/report commands and manual config lack a packaged prospective adaptation return path.

## S5 — Policy and identity

- State: —
- Function: No established ultimate-policy decision process at one project build.
- Disturbance / variety regulated: Potential conflict between project purpose, operator rules and implementation choices.
- Decisive decision or feedback right: No issue-to-authority decision path about governing identity or ultimate policy.
- Decision owner: No qualifying closure; project owner supplies the original rules.
- Supporting / enforcement mechanisms: Project plan/rules, protected paths, history checks and operator checkpoints.
- Closure path: The configured rules guide execution; checkpoints release or hold current work.
- Boundary reachability: Checked CLI plan, rule input and checkpoint/resume path.
- Why this is / is not agent-owned: Current-work agency and operator assent do not create an ultimate policy decision loop.
- Evidence: [src/lintel_harness/project.py](https://github.com/najdimhmd/lintel/blob/31cea11c184565ffdb609f10b959582a703aeec9/src/lintel_harness/project.py#L181-L248), [src/lintel_harness/project.py](https://github.com/najdimhmd/lintel/blob/31cea11c184565ffdb609f10b959582a703aeec9/src/lintel_harness/project.py#L299-L370), [src/lintel_harness/project.py](https://github.com/najdimhmd/lintel/blob/31cea11c184565ffdb609f10b959582a703aeec9/src/lintel_harness/project.py#L1345-L1376)
- Basis: structural
- Confidence: medium
- Caveats: Maintainer repository governance is outside the standard deployed build.

### Absence scope

- Surfaces inspected: Plan schema, rule loading/injection, history controls and operator checkpoints.
- Plausible first-party paths checked: Builder escalation, rules revision/return and human checkpoint as ultimate authority.
- Why no material first-party path remains: The first-party channel concerns current milestone work; rules are author-provided inputs and no distinct ultimate-policy adjudication cycle is supplied.

## Recursion

The build contains successive milestone builder runs and a complementary reviewer. Separate run instances do not establish independently viable nested organizations.

## Variety and escalation

Tools and context give the builder local variety. Failed checks, budget exhaustion, review findings and a refused checkpoint have distinct recovery paths. Operator-facing stop messages preserve evidence for resumption.

## Evidence gaps

Source-first inspection at the frozen revision. No live provider run or independent second assessment was performed.

## TLDR

Lintel runs a coding agent directly or builds projects milestone by milestone. A fresh reviewer checks staged changes after the done-check and routes blocking findings back to the builder. Optional owner checkpoints can hold or release the rest of the build.
