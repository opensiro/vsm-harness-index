---
harness_id: mlx-code
project_name: mlx-code
repository: https://github.com/JosefAlbers/mlx-code
review_ref: 35fe28b71d88cb93a46bbe08f6b2acc9a86014a5
reviewed_at: 2026-11-30
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: —
autonomy_s3: P
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---

# mlx-code

## Review boundary

- System in focus: One installed mlx-code coding workspace and its worktree-backed TUI branch sessions.
- Purpose and identity: Run a local or provider-backed coding agent with Git checkpoints and selectable execution contexts.
- Relevant environment: Python, Git working copies, the TUI or REPL operator, and a supported local or external model API.
- Standard-distribution boundary: Console scripts mlc and mlc-run, built-in tool and Agent objects, stock TUI/REPL and Git state paths.
- Credited operating / distribution surfaces: Model action loop, built-in tool dispatch, persisted worktrees, and operator branch inspection and integration.
- Adjacent first-party surfaces excluded from ownership: Source examples for a document-synthesis experiment and custom reviewer configuration, test suites, external CLIs and provider internals.
- First-party operating / deployment modes considered: Local MLX or external model served through the supplied Agent, and the optional interactive TUI branching mode.
- Recursion level: One workspace managed through the root coding session and its branch tabs.
- Reviewed revision: 35fe28b71d88cb93a46bbe08f6b2acc9a86014a5
- Observation date: 2026-11-30
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The packaged console commands enter a Python coding agent. The loop streams model output, runs model-selected tool calls, feeds results back, and commits worktree changes alongside conversation state. The TUI hosts branch sessions and gives the operator direct visibility into their run state and raw changes. Git machinery implements the operator's branch integration.

[mlx_code/repl.py](https://github.com/JosefAlbers/mlx-code/blob/35fe28b71d88cb93a46bbe08f6b2acc9a86014a5/mlx_code/repl.py#L113-L165) · [setup.py](https://github.com/JosefAlbers/mlx-code/blob/35fe28b71d88cb93a46bbe08f6b2acc9a86014a5/setup.py#L36-L44) · [README.md](https://github.com/JosefAlbers/mlx-code/blob/35fe28b71d88cb93a46bbe08f6b2acc9a86014a5/README.md#L60-L95) · [mlx_code/repl.py](https://github.com/JosefAlbers/mlx-code/blob/35fe28b71d88cb93a46bbe08f6b2acc9a86014a5/mlx_code/repl.py#L437-L466) · [mlx_code/repl.py](https://github.com/JosefAlbers/mlx-code/blob/35fe28b71d88cb93a46bbe08f6b2acc9a86014a5/mlx_code/repl.py#L573-L601)

## Operational model

Each model agent produces a coding or investigation outcome within a Git worktree. The interactive operator can branch the project from a checkpoint, run sibling sessions, inspect work, interrupt running branches, or decide what becomes part of the parent workspace.

## S1 — Operations

- State: A
- Function: Produce code changes or a workspace investigation with the installed agent.
- Disturbance / variety regulated: Uncertain workspace state, tool output, repeated results and model termination.
- Decisive decision or feedback right: Select tools and next action from the observations until the task settles.
- Decision owner: Model agent inside the packaged Agent runtime.
- Supporting / enforcement mechanisms: API adapter, registered tools, worktree, repetition warning, Git ledger and events.
- Closure path: Tool results are fed to the model. Finished work is returned and file changes are committed to the session worktree.
- Boundary reachability: The console entry points expose a stock loop that builds its own tool registry and runs installed agent turns.
- Why this is / is not agent-owned: The model chooses actions. Tool execution, iteration and checkpoint writes support its choices.
- Evidence: [mlx_code/repl.py](https://github.com/JosefAlbers/mlx-code/blob/35fe28b71d88cb93a46bbe08f6b2acc9a86014a5/mlx_code/repl.py#L113-L165) · [setup.py](https://github.com/JosefAlbers/mlx-code/blob/35fe28b71d88cb93a46bbe08f6b2acc9a86014a5/setup.py#L36-L44) · [README.md](https://github.com/JosefAlbers/mlx-code/blob/35fe28b71d88cb93a46bbe08f6b2acc9a86014a5/README.md#L60-L95)
- Basis: structural
- Confidence: high
- Caveats: Provider and local MLX performance were not tested.

## S2 — Coordination

- State: —
- Function: No closed first-party inter-worker coordination decision was established.
- Disturbance / variety regulated: Parallel branch changes can overlap when joined to the same parent.
- Decisive decision or feedback right: The reviewed paths supply worktree separation and merge rollback, with no shipped agent-owned resolution loop for the rejected combination.
- Decision owner: No evidenced owner for this function within the assessed shipped mode.
- Supporting / enforcement mechanisms: Worktree isolation, tab merge, deterministic conflict rollback and optional model-addressable subagent tool.
- Closure path: Branch containment prevents direct shared edits, and the operator-facing merge reports failure. The model-addressable child tool discards the merge result and returns the child text, leaving no supplied inter-worker ownership adjustment or conflict-resolution loop.
- Boundary reachability: The cited runtime and configuration surfaces are shipped.
- Why this is / is not agent-owned: The scope checks trace the material alternatives at the declared recursion.
- Evidence: [mlx_code/repl.py](https://github.com/JosefAlbers/mlx-code/blob/35fe28b71d88cb93a46bbe08f6b2acc9a86014a5/mlx_code/repl.py#L491-L556) · [mlx_code/repl.py](https://github.com/JosefAlbers/mlx-code/blob/35fe28b71d88cb93a46bbe08f6b2acc9a86014a5/mlx_code/repl.py#L573-L601) · [mlx_code/tools.py](https://github.com/JosefAlbers/mlx-code/blob/35fe28b71d88cb93a46bbe08f6b2acc9a86014a5/mlx_code/tools.py#L383-L425) · [mlx_code/gits.py](https://github.com/JosefAlbers/mlx-code/blob/35fe28b71d88cb93a46bbe08f6b2acc9a86014a5/mlx_code/gits.py#L364-L379)
- Basis: structural
- Confidence: moderate
- Caveats: The finding is bounded to the reviewed source and declared distribution.

### Absence scope

- Surfaces inspected: Sibling branch and child worktree creation, manual merge, failed Git merge handling and child return payload.
- Plausible first-party paths checked: Live worktree collision prevention and return of a merge conflict to an actor responsible for corrective coordination.
- Why no material first-party path remains: Branch containment prevents direct shared edits, and the operator-facing merge reports failure. The model-addressable child tool discards the merge result and returns the child text, leaving no supplied inter-worker ownership adjustment or conflict-resolution loop.

## S3 — Inside-and-now control

- State: P
- Function: Regulate current branch commitments for one shared coding workspace.
- Disturbance / variety regulated: A live or completed branch can diverge from the intended workspace change or compete with another result.
- Decisive decision or feedback right: After viewing active branches and their actual changes, stop or retain branch work and integrate selected completed changes into the parent session.
- Decision owner: The workspace operator in the packaged TUI.
- Supporting / enforcement mechanisms: Tab run indicators, raw diff, abort signal, Git merge and updated parent worktree pointer.
- Closure path: Abort interrupts a live tab. A successful explicit merge updates the parent workspace and returns focus to it for subsequent turns.
- Boundary reachability: The installed TUI exposes running tabs, diff and interrupt/merge through the first-party UI and command dispatcher.
- Why this is / is not agent-owned: The operator chooses the branch commitment. Git applies the integration and reports success or conflict.
- Evidence: [mlx_code/tui.py](https://github.com/JosefAlbers/mlx-code/blob/35fe28b71d88cb93a46bbe08f6b2acc9a86014a5/mlx_code/tui.py#L323-L351) · [mlx_code/repl.py](https://github.com/JosefAlbers/mlx-code/blob/35fe28b71d88cb93a46bbe08f6b2acc9a86014a5/mlx_code/repl.py#L361-L373) · [mlx_code/repl.py](https://github.com/JosefAlbers/mlx-code/blob/35fe28b71d88cb93a46bbe08f6b2acc9a86014a5/mlx_code/repl.py#L437-L466) · [mlx_code/repl.py](https://github.com/JosefAlbers/mlx-code/blob/35fe28b71d88cb93a46bbe08f6b2acc9a86014a5/mlx_code/repl.py#L573-L601)
- Basis: structural
- Confidence: moderate
- Caveats: Credit applies to the interactive project recursion. Ordinary automatic checkpoints and inference batching are support mechanisms.
- Whole-system current view: The TUI renders the running state across tabs. The operator can inspect each branch's history and actual diff against the workspace boundary.
- Current-control decision scope: Retain, interrupt or integrate current worktree commitments, with results reflected in the parent worktree used by subsequent operations.

## S3* — Complementary audit

- State: —
- Function: No complementary coding-workspace audit loop is shipped in the standard coding entry points.
- Disturbance / variety regulated: A model's reported completion may differ from its raw Git change.
- Decisive decision or feedback right: A separate audit owner with a supported return into project control was not established in the stock coding flow.
- Decision owner: No evidenced owner for this function within the assessed shipped mode.
- Supporting / enforcement mechanisms: Git diff/log inspection, hot-swappable tool sets, example critic and optional synthesis demonstration.
- Closure path: Manual diff inspection is part of choosing current workspace changes. The sample critic is manually supplied and has no built-in coding disposition loop. The MCB example wires a distinct document-synthesis task with its own state and tool set outside the credited workspace mode.
- Boundary reachability: The cited runtime and configuration surfaces are shipped.
- Why this is / is not agent-owned: The scope checks trace the material alternatives at the declared recursion.
- Evidence: [README.md](https://github.com/JosefAlbers/mlx-code/blob/35fe28b71d88cb93a46bbe08f6b2acc9a86014a5/README.md#L154-L202) · [examples/critic.yaml](https://github.com/JosefAlbers/mlx-code/blob/35fe28b71d88cb93a46bbe08f6b2acc9a86014a5/examples/critic.yaml#L1-L9) · [examples/mcb_run.py](https://github.com/JosefAlbers/mlx-code/blob/35fe28b71d88cb93a46bbe08f6b2acc9a86014a5/examples/mcb_run.py#L1-L10) · [mlx_code/mcb_tool.py](https://github.com/JosefAlbers/mlx-code/blob/35fe28b71d88cb93a46bbe08f6b2acc9a86014a5/mlx_code/mcb_tool.py#L59-L59) · [setup.py](https://github.com/JosefAlbers/mlx-code/blob/35fe28b71d88cb93a46bbe08f6b2acc9a86014a5/setup.py#L36-L44)
- Basis: structural
- Confidence: moderate
- Caveats: The finding is bounded to the reviewed source and declared distribution.

### Absence scope

- Surfaces inspected: Default coding entry points, Git views, reviewer configuration recipe and the separate MCB document-thread example.
- Plausible first-party paths checked: Independent examination of coding claims using direct Git evidence and an adoption or correction channel in the installed coding flow.
- Why no material first-party path remains: Manual diff inspection is part of choosing current workspace changes. The sample critic is manually supplied and has no built-in coding disposition loop. The MCB example wires a distinct document-synthesis task with its own state and tool set outside the credited workspace mode.

## S4 — Outside-and-then intelligence

- State: —
- Function: No externally informed prospective capability-adaptation loop closed in the coding workspace.
- Disturbance / variety regulated: Changing external model capability or tooling could require a future capability change.
- Decisive decision or feedback right: No first-party route evaluates those prospective conditions, generates a capability decision and returns it into operations.
- Decision owner: No evidenced owner for this function within the assessed shipped mode.
- Supporting / enforcement mechanisms: Branch alternatives, model swaps, optional skills and local inference controls.
- Closure path: Branches explore alternative solutions to the current task and operator configuration selects the mode directly. No supplied sensing-to-adoption loop was found.
- Boundary reachability: The cited runtime and configuration surfaces are shipped.
- Why this is / is not agent-owned: The scope checks trace the material alternatives at the declared recursion.
- Evidence: [README.md](https://github.com/JosefAlbers/mlx-code/blob/35fe28b71d88cb93a46bbe08f6b2acc9a86014a5/README.md#L60-L65) · [README.md](https://github.com/JosefAlbers/mlx-code/blob/35fe28b71d88cb93a46bbe08f6b2acc9a86014a5/README.md#L154-L202) · [mlx_code/repl.py](https://github.com/JosefAlbers/mlx-code/blob/35fe28b71d88cb93a46bbe08f6b2acc9a86014a5/mlx_code/repl.py#L491-L556) · [mlx_code/repl.py](https://github.com/JosefAlbers/mlx-code/blob/35fe28b71d88cb93a46bbe08f6b2acc9a86014a5/mlx_code/repl.py#L573-L601)
- Basis: structural
- Confidence: moderate
- Caveats: The finding is bounded to the reviewed source and declared distribution.

### Absence scope

- Surfaces inspected: Git checkpoint and branch UI, runtime configuration replacement and agent tooling.
- Plausible first-party paths checked: Prospective options about the harness's capabilities developed from external distinctions and adopted into current control.
- Why no material first-party path remains: Branches explore alternative solutions to the current task and operator configuration selects the mode directly. No supplied sensing-to-adoption loop was found.

## S5 — Policy and identity

- State: —
- Function: No separate system identity or ultimate-policy decision loop was found.
- Disturbance / variety regulated: A dispute about the installation's constitutive purpose or authority can exceed a task definition.
- Decisive decision or feedback right: No first-party ultimate authority issue, ruling and operational application path was established.
- Decision owner: No evidenced owner for this function within the assessed shipped mode.
- Supporting / enforcement mechanisms: Operator config, system messages, API/tool selection and ordinary TUI controls.
- Closure path: Config options instantiate a session or replace its role and tools. The reviewed flow does not process identity-level disputes and returned rulings.
- Boundary reachability: The cited runtime and configuration surfaces are shipped.
- Why this is / is not agent-owned: The scope checks trace the material alternatives at the declared recursion.
- Evidence: [mlx_code/repl.py](https://github.com/JosefAlbers/mlx-code/blob/35fe28b71d88cb93a46bbe08f6b2acc9a86014a5/mlx_code/repl.py#L42-L67) · [mlx_code/repl.py](https://github.com/JosefAlbers/mlx-code/blob/35fe28b71d88cb93a46bbe08f6b2acc9a86014a5/mlx_code/repl.py#L319-L351) · [README.md](https://github.com/JosefAlbers/mlx-code/blob/35fe28b71d88cb93a46bbe08f6b2acc9a86014a5/README.md#L154-L202) · [README.md](https://github.com/JosefAlbers/mlx-code/blob/35fe28b71d88cb93a46bbe08f6b2acc9a86014a5/README.md#L264-L275)
- Basis: structural
- Confidence: moderate
- Caveats: The finding is bounded to the reviewed source and declared distribution.

### Absence scope

- Surfaces inspected: Agent initialization, prompt and tool configuration, command dispatcher and operating documentation.
- Plausible first-party paths checked: Runtime purpose or ultimate constraints reaching legitimate parent authority and binding subsequent behavior after adjudication.
- Why no material first-party path remains: Config options instantiate a session or replace its role and tools. The reviewed flow does not process identity-level disputes and returned rulings.

## Recursion

One worktree-backed agent is an operational unit. Tab branches give the project-level operator multiple units to compare and control. Inference requests and checkpoints remain support machinery.

## Variety and escalation

The model absorbs uncertainty inside a task. Separate worktrees limit immediate write interference. UI termination and selected integration let the operator handle current workspace commitments.

## Evidence gaps

The assessment is source-based. No MLX/model or TUI run was performed. The optional model-issued Agent tool imports a bare gits module in the packaged source and does not pass back the merge outcome. Positive mappings do not depend on that path.
