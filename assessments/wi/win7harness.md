---
harness_id: win7harness
project_name: WIN7Harness
repository: https://github.com/MC5lan/WIN7Harness
review_ref: db83942a00204c129a9eaa585cfc1de1a66e8b31
reviewed_at: 2026-11-28
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: A
autonomy_s3: —
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---

# WIN7Harness

## Review boundary

- System in focus: One WIN7Harness coding workspace with its foreground engine and built-in delegated operating units.
- Purpose and identity: Run local software tasks and support iterative edits on Windows, including the shipped Win7 modes.
- Relevant environment: Local workspace, operator, Git/build tools and configured model endpoint.
- Standard-distribution boundary: The standard GUI/headless executable, bundled agent and tools, and workspace-level session state.
- Credited operating / distribution surfaces: Native model/tool loop, packaged task delegation, isolated writable batches, task board, and automatic build/test feedback.
- Adjacent first-party surfaces excluded from ownership: The separate cmd/evolve developer executable, CI/release jobs and exploratory benchmarks are adjacent. Providers and MCP servers are external dependencies.
- First-party operating / deployment modes considered: GUI and headless coding, ordinary built-in task delegation, standard auto-verification and goal mode.
- Recursion level: One coding workspace session with material subagent operations.
- Reviewed revision: db83942a00204c129a9eaa585cfc1de1a66e8b31
- Observation date: 2026-11-28
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The GUI and CLI use a native Go Engine. Its loop attaches tool observations to the originating conversation and conditionally runs build and test checks before closing a turn. Workers have separate model contexts. A writable batch applies changes in separate copies and reconciles outcomes into the originating workspace.

## Operational model

The foreground engine produces software changes and task responses. Delegated engines do bounded coding or investigations. The parent model assigns individual worker scopes and receives merge and error reports while the runtime enforces a workspace merge policy.

## S1 — Operations

- State: A
- Function: Model-directed execution of code and workspace tasks.
- Disturbance / variety regulated: Open-ended requests, filesystem evidence, and tool failures.
- Decisive decision or feedback right: Choose workspace operations and decide whether further action is needed.
- Decision owner: The foreground operating agent and each instantiated worker for its delegated task.
- Supporting / enforcement mechanisms: Native model stream, tools, bounds and permitted writes, optional build/test feedback.
- Closure path: Tool results enter the originating conversation. A model with no remaining calls finishes when applicable interposed checks do not return corrective feedback.
- Boundary reachability: Shipped headless boot constructs an Engine and submits the prompt. The same loop starts for subagents and supplies outcomes to the parent.
- Why this is / is not agent-owned: The model owns the choice and interpretation of actions. The Go engine executes, constrains and reports tool effects.
- Evidence: [cmd/win7harness/run.go](https://github.com/MC5lan/WIN7Harness/blob/db83942a00204c129a9eaa585cfc1de1a66e8b31/cmd/win7harness/run.go#L230-L256), [cmd/win7harness/run.go](https://github.com/MC5lan/WIN7Harness/blob/db83942a00204c129a9eaa585cfc1de1a66e8b31/cmd/win7harness/run.go#L313-L338), [internal/agent/engine.go](https://github.com/MC5lan/WIN7Harness/blob/db83942a00204c129a9eaa585cfc1de1a66e8b31/internal/agent/engine.go#L474-L503), [internal/agent/engine.go](https://github.com/MC5lan/WIN7Harness/blob/db83942a00204c129a9eaa585cfc1de1a66e8b31/internal/agent/engine.go#L540-L564), [internal/agent/subagent.go](https://github.com/MC5lan/WIN7Harness/blob/db83942a00204c129a9eaa585cfc1de1a66e8b31/internal/agent/subagent.go#L120-L154)
- Basis: Structural inspection of the frozen first-party source.
- Confidence: high
- Caveats: User approval and workspace policy can limit specific effects.

## S2 — Coordination

- State: A
- Function: Coordinate delegated work where writable workers may interfere.
- Disturbance / variety regulated: Multiple S1 workers or the local operator can edit the same files while a batch runs.
- Decisive decision or feedback right: Set the scopes of the batch and choose the corrective action after seeing conflicted or separated results.
- Decision owner: The originating session agent assigns tasks and reacts to the merge report.
- Supporting / enforcement mechanisms: Per-worker workspace copies, baseline snapshot, runtime overlap checks, conflict copies and pre-overwrite snapshots.
- Closure path: The merge report and worker results return in the initiating tool response, with conflicting variants preserved for the parent to inspect in the next turn.
- Boundary reachability: The installed task tool routes unnamed writable batches to the Engine's SpawnBatch. The Engine transports its result back into model context.
- Why this is / is not agent-owned: Child assignment and follow-on reconciliation choices belong to the parent model. Merge ordering, conflict detection and file copying apply deterministic rules.
- Evidence: [internal/tools/subagent.go](https://github.com/MC5lan/WIN7Harness/blob/db83942a00204c129a9eaa585cfc1de1a66e8b31/internal/tools/subagent.go#L170-L210), [internal/agent/engine.go](https://github.com/MC5lan/WIN7Harness/blob/db83942a00204c129a9eaa585cfc1de1a66e8b31/internal/agent/engine.go#L695-L699), [internal/agent/parallel.go](https://github.com/MC5lan/WIN7Harness/blob/db83942a00204c129a9eaa585cfc1de1a66e8b31/internal/agent/parallel.go#L193-L249), [internal/agent/parallel.go](https://github.com/MC5lan/WIN7Harness/blob/db83942a00204c129a9eaa585cfc1de1a66e8b31/internal/agent/parallel.go#L280-L335), [internal/agent/parallel.go](https://github.com/MC5lan/WIN7Harness/blob/db83942a00204c129a9eaa585cfc1de1a66e8b31/internal/agent/parallel.go#L350-L393), [internal/agent/engine.go](https://github.com/MC5lan/WIN7Harness/blob/db83942a00204c129a9eaa585cfc1de1a66e8b31/internal/agent/engine.go#L540-L562)
- Basis: Structural inspection of the frozen first-party source.
- Confidence: medium
- Caveats: The claim is limited to the standard unnamed writable batch path. Named subagents take the separate dispatch path.
- Distinct S1 units: Separate model-backed coding worker engines, managed by the foreground coding agent.
- Inter-S1 disturbance: Independent writable workers can produce incompatible changes to the same workspace path.
- Attenuating coordination relation: Workers write in isolated copies. The merge detects overlapping output and preserves conflicting versions separately.
- Feedback into subsequent S1 behaviour: The materialized changes, separately preserved conflicts and merge findings become the originating agent's subsequent workspace and tool context.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The runtime detects a concrete pairwise write interference and feeds its result back so the model can reconcile the coding work.

## S3 — Inside-and-now control

- State: —
- Function: Whole-workspace current control.
- Disturbance / variety regulated: Resource and accountability decisions across deployed workers.
- Decisive decision or feedback right: No function-specific decision right or return was identified.
- Decision owner: The originating model decomposes the task. The operator can stop the current run.
- Supporting / enforcement mechanisms: Task board, task scope, memory-tier cap, batch join and goal convergence.
- Closure path: The batch waits for its children and returns their aggregate result, while the goal engine performs successive task steps.
- Boundary reachability: Standard task tools and goal mode call the installed engine.
- Why this is / is not agent-owned: Goal progress and the worker count support the current task. The shipped path does not expose discretionary regulation across live commitments.
- Evidence: [internal/agent/goal.go](https://github.com/MC5lan/WIN7Harness/blob/db83942a00204c129a9eaa585cfc1de1a66e8b31/internal/agent/goal.go#L249-L296), [internal/agent/goal_engine.go](https://github.com/MC5lan/WIN7Harness/blob/db83942a00204c129a9eaa585cfc1de1a66e8b31/internal/agent/goal_engine.go#L19-L71), [internal/agent/parallel.go](https://github.com/MC5lan/WIN7Harness/blob/db83942a00204c129a9eaa585cfc1de1a66e8b31/internal/agent/parallel.go#L293-L318), [internal/agent/parallel.go](https://github.com/MC5lan/WIN7Harness/blob/db83942a00204c129a9eaa585cfc1de1a66e8b31/internal/agent/parallel.go#L364-L393)
- Basis: Structural inspection of the frozen first-party source.
- Confidence: medium
- Caveats: The operator can interrupt a foreground task.

### Absence scope

- Surfaces inspected: Board snapshot, goal closure and worker runtime limits.
- Plausible first-party paths checked: A whole-workspace view supporting selective reprioritization, reallocation or termination of current commitments.
- Why no material first-party path remains: The board exposes counts and local goal state. Batch progression is tied to child completion under fixed limits, without a separate selection and current-control return.

## S3* — Complementary audit

- State: —
- Function: Complementary audit.
- Disturbance / variety regulated: The model's coding-completion report can disagree with the working state.
- Decisive decision or feedback right: No function-specific decision right or return was identified.
- Decision owner: The producing agent receives build/test findings. A user can request an ordinary diff review.
- Supporting / enforcement mechanisms: Build/test runner, changed-file targeting, goal check and bundled review instructions.
- Closure path: A failed check enters the same model's next inference round in the ordinary turn.
- Boundary reachability: Auto-verify is called from the shipped Engine, and the shipped diff skill is documented.
- Why this is / is not agent-owned: Auto-verify is the producer's normal quality loop. The shipped diff skill directs the current agent to review, with no distinct audit authority or bound control return.
- Evidence: [internal/agent/engine.go](https://github.com/MC5lan/WIN7Harness/blob/db83942a00204c129a9eaa585cfc1de1a66e8b31/internal/agent/engine.go#L493-L503), [internal/agent/verify.go](https://github.com/MC5lan/WIN7Harness/blob/db83942a00204c129a9eaa585cfc1de1a66e8b31/internal/agent/verify.go#L132-L189), [internal/skills/builtin/review-diff.md](https://github.com/MC5lan/WIN7Harness/blob/db83942a00204c129a9eaa585cfc1de1a66e8b31/internal/skills/builtin/review-diff.md#L12-L23), [internal/agent/goal_engine.go](https://github.com/MC5lan/WIN7Harness/blob/db83942a00204c129a9eaa585cfc1de1a66e8b31/internal/agent/goal_engine.go#L30-L53)
- Basis: Structural inspection of the frozen first-party source.
- Confidence: medium
- Caveats: External reviewers can use the checkout, outside this workspace runtime boundary.

### Absence scope

- Surfaces inspected: Engine completion, automatic verification, goal checks and first-party diff-review instructions.
- Plausible first-party paths checked: Separate review actor with complementary artifact access and a path applying its findings to the originating operational control.
- Why no material first-party path remains: The verification loop is an ordinary completion condition. The skill is a checklist for a requested review without an independent review lifecycle.

## S4 — Outside-and-then intelligence

- State: —
- Function: Prospective adaptation.
- Disturbance / variety regulated: Changing software and model/tool capability.
- Decisive decision or feedback right: No function-specific decision right or return was identified.
- Decision owner: Product release maintainers supply builds and the operator chooses installation.
- Supporting / enforcement mechanisms: Update check, package validation, staged apply and rollback.
- Closure path: The applied package can replace the executable and restart the product.
- Boundary reachability: The update command is shipped. The release recipe builds cmd/win7harness, while the proposal/implementation/gate entry is cmd/evolve.
- Why this is / is not agent-owned: No prospective adaptation decision is traced through the deployed coding engine. The shipped updater stages a supplied build, while the actual proposal/gate machinery belongs to a separate development executable.
- Evidence: [internal/app/cmd_v129.go](https://github.com/MC5lan/WIN7Harness/blob/db83942a00204c129a9eaa585cfc1de1a66e8b31/internal/app/cmd_v129.go#L167-L216), [build/build-release.ps1](https://github.com/MC5lan/WIN7Harness/blob/db83942a00204c129a9eaa585cfc1de1a66e8b31/build/build-release.ps1#L106-L117), [cmd/evolve/main.go](https://github.com/MC5lan/WIN7Harness/blob/db83942a00204c129a9eaa585cfc1de1a66e8b31/cmd/evolve/main.go#L161-L199), [cmd/evolve/main.go](https://github.com/MC5lan/WIN7Harness/blob/db83942a00204c129a9eaa585cfc1de1a66e8b31/cmd/evolve/main.go#L228-L278)
- Basis: Structural inspection of the frozen first-party source.
- Confidence: medium
- Caveats: No grade is assigned to the separate maintainer evolution system.

### Absence scope

- Surfaces inspected: Deployed updater, startup notifications, model choice and separate evolution CLI.
- Plausible first-party paths checked: Runtime evidence of external/future conditions, adaptation alternatives and a binding return into prospective coding capability.
- Why no material first-party path remains: The updater selects whether to apply a supplied package. The repository-development proposal engine does not own decisions of the released workspace harness.

## S5 — Policy and identity

- State: —
- Function: Identity and ultimate policy.
- Disturbance / variety regulated: A conflict over the workspace system's purpose or ultimate rules.
- Decisive decision or feedback right: No function-specific decision right or return was identified.
- Decision owner: Operator selects local instructions and execution settings.
- Supporting / enforcement mechanisms: Permission profiles, plan decisions and approvals before effects.
- Closure path: An approval or modified plan returns to the same executing turn.
- Boundary reachability: The Engine handles configured plan/approval paths as part of execution.
- Why this is / is not agent-owned: The supplied permission and plan choices constrain individual tasks. They do not close a policy or identity settlement at the workspace recursion.
- Evidence: [internal/agent/engine.go](https://github.com/MC5lan/WIN7Harness/blob/db83942a00204c129a9eaa585cfc1de1a66e8b31/internal/agent/engine.go#L504-L531), [internal/agent/engine.go](https://github.com/MC5lan/WIN7Harness/blob/db83942a00204c129a9eaa585cfc1de1a66e8b31/internal/agent/engine.go#L597-L612), [internal/agent/subagent.go](https://github.com/MC5lan/WIN7Harness/blob/db83942a00204c129a9eaa585cfc1de1a66e8b31/internal/agent/subagent.go#L75-L100)
- Basis: Structural inspection of the frozen first-party source.
- Confidence: medium
- Caveats: Repository release policy belongs to the separate development organization.

### Absence scope

- Surfaces inspected: Runtime plan approval, policy inheritance and session controls.
- Plausible first-party paths checked: A decision about identity or ultimate policy, routed to legitimate authority and bound to future operation.
- Why no material first-party path remains: Visible choices concern scope, execution mode and action permissions. They do not establish a settlement loop for ultimate policy.

## Recursion

The session foreground agent and tool-spawned workers establish the current workspace recursion. Package evolution and distribution relate to a different recursion.

## Variety and escalation

The shipped engine returns tool failures, merge collisions and normal test failures to the originating model. The user can interrupt or explicitly authorize designated effects.

## Evidence gaps

The assessment is based on pinned source. No model-backed or Windows runtime trace was executed. The coordination claim covers the actual built-in writable batch path and its conflict feedback.
