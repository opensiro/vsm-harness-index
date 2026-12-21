---
harness_id: supersonic-cli
project_name: Supersonic CLI
repository: https://github.com/supersonic-hq/supersonic-cli
review_ref: 7488d8eadbadd33ecf6ad47b466789483d39ec6a
reviewed_at: 2026-12-21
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

# Supersonic CLI

## Review boundary

- System in focus: The distributed CLI, core queue runner, MCP bridge, cockpit and bundled host integrations, in a configured local board workspace.
- Purpose and identity: Run model-backed task workers with lease, verification and handoff discipline and permit operator control of the current role capacity.
- Relevant environment: Remote Supersonic board/MCP, repository, task dependencies, configured clients, local or remote task workers and operator.
- Standard-distribution boundary: First-party CLI and plugins at this exact revision, including shipped prompts and role templates. Remote service and separately installed skills are required integrations, not inspected as owned implementations at this ref.
- Credited operating / distribution surfaces: Opt-in autonomous headless/interactive queue runner, manual launch modes, role wizard, workers view and Herdr/Orca/Rex adapters.
- Adjacent first-party surfaces excluded from ownership: Remote backend, web workspace ownership and separate skills repository; external model client implementation; CLI development, release and mock verification workflows.
- First-party operating / deployment modes considered: Interactive TUI runner with operator controls; headless runner; host-specific launch and manual worker paths. Claims concern the explicit configured supported runtime, not unconfigured invocation.
- Recursion level: One board's local runner and its configured task workers, not the complete cloud organization.
- Reviewed revision: 7488d8eadbadd33ecf6ad47b466789483d39ec6a
- Observation date: 2026-12-21
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Board snapshots/events drive deterministic role-filtered dispatch into a configured model client and per-task worktree. The shipped task prompt tells the model to claim with its own lease, read, work, verify/checkpoint and hand off; the runner reads task state on worker exit and regulates launches, pauses and cleanup. Interactive operator views consolidate board and local workers/roles.

## Operational model

Configured agents exercise task-level discretion and provide verification/handoff. A runner reacts to claims, blockers, capacity and exit outcomes rather than generating its own model decisions. An operator can inspect all board/runner roles, revise worker agents/concurrency and restart, stop workers or resume a paused role. The externally hosted service and skill repository remain unassessed beyond the interface evidenced here.

## S1 — Operations

- State: A
- Function: Perform tasks in assigned roles such as developer or reviewer.
- Disturbance / variety regulated: Task content, source changes, tests, acceptance criteria, claim outcomes and handoff feedback.
- Decisive decision or feedback right: Choose how to implement, verify or review the claimed task and report its result.
- Decision owner: Launched configured model worker, not the dispatch process.
- Supporting / enforcement mechanisms: Shipped model launch prompt, host adapters, repository worktrees, task MCP bridge and worker role templates.
- Closure path: Claim -> read task -> model-directed implementation or review -> verification/checkpoint -> handoff -> board state and subsequent dispatch; claim conflict returns clean exit.
- Boundary reachability: Concrete prompt passed to supported model-client launch specs and shipped Herdr developer/reviewer templates; operator can enable runner.
- Why this is / is not agent-owned: Model owns implementation/review judgment. Runner transports assignment and checks result state, not the decisive productive solution.
- Evidence: [README.md](https://github.com/supersonic-hq/supersonic-cli/blob/7488d8eadbadd33ecf6ad47b466789483d39ec6a/README.md); [packages/cli/README.md](https://github.com/supersonic-hq/supersonic-cli/blob/7488d8eadbadd33ecf6ad47b466789483d39ec6a/packages/cli/README.md); [packages/core/src/agent-clients.ts](https://github.com/supersonic-hq/supersonic-cli/blob/7488d8eadbadd33ecf6ad47b466789483d39ec6a/packages/core/src/agent-clients.ts); [packages/core/src/runner.ts](https://github.com/supersonic-hq/supersonic-cli/blob/7488d8eadbadd33ecf6ad47b466789483d39ec6a/packages/core/src/runner.ts); [packages/core/src/mcp-bridge.ts](https://github.com/supersonic-hq/supersonic-cli/blob/7488d8eadbadd33ecf6ad47b466789483d39ec6a/packages/core/src/mcp-bridge.ts); [plugins/herdr/templates/supersonic-dev.md](https://github.com/supersonic-hq/supersonic-cli/blob/7488d8eadbadd33ecf6ad47b466789483d39ec6a/plugins/herdr/templates/supersonic-dev.md); [plugins/herdr/templates/supersonic-reviewer.md](https://github.com/supersonic-hq/supersonic-cli/blob/7488d8eadbadd33ecf6ad47b466789483d39ec6a/plugins/herdr/templates/supersonic-reviewer.md)
- Basis: structural
- Confidence: high
- Caveats: Live model, external backend and skill runtime not independently tested; attached skills are a documented prerequisite.

## S2 — Coordination

- State: —
- Function: Attenuate actual interference among simultaneous task and role workers.
- Disturbance / variety regulated: Duplicate task launch and competing claims; cross-role handoff overlap, blockers and worktree conflicts.
- Decisive decision or feedback right: Runner uses fixed filters, per-task slots, cooldown, lease conflict exit and deferred dispatch. No autonomous discretionary coordination owner or dedicated constructor exposing that choice found.
- Decision owner: Deterministic runner and configured bounds; worker follows claim and handoff rules.
- Supporting / enforcement mechanisms: Board lease, worktrees, role max_concurrency, activeSlots, claimable events and exit monitoring.
- Closure path: Duplicate or competing claim is blocked or exits; prior role release triggers deferred next role and new eligible work. Actual technical coordination is present, but not an agent-owned or supplied agent-construction path.
- Why this is / is not agent-owned: The functional interference witness is strong but decisive coordination response is hard-coded. Selecting work on an assigned task and routine handoff do not grant the worker a distinct coordination decision right.
- Evidence: [packages/core/src/runner.ts](https://github.com/supersonic-hq/supersonic-cli/blob/7488d8eadbadd33ecf6ad47b466789483d39ec6a/packages/core/src/runner.ts); [packages/core/src/runner.test.ts](https://github.com/supersonic-hq/supersonic-cli/blob/7488d8eadbadd33ecf6ad47b466789483d39ec6a/packages/core/src/runner.test.ts); [packages/core/src/worktree.ts](https://github.com/supersonic-hq/supersonic-cli/blob/7488d8eadbadd33ecf6ad47b466789483d39ec6a/packages/core/src/worktree.ts); [packages/core/src/agent-clients.ts](https://github.com/supersonic-hq/supersonic-cli/blob/7488d8eadbadd33ecf6ad47b466789483d39ec6a/packages/core/src/agent-clients.ts); [packages/core/src/config.ts](https://github.com/supersonic-hq/supersonic-cli/blob/7488d8eadbadd33ecf6ad47b466789483d39ec6a/packages/core/src/config.ts); [packages/cli/src/runner-wizard.ts](https://github.com/supersonic-hq/supersonic-cli/blob/7488d8eadbadd33ecf6ad47b466789483d39ec6a/packages/cli/src/runner-wizard.ts)
- Basis: structural
- Confidence: high
- Caveats: Negative publication state under the autonomy-specific Methodology; it does not deny deterministic S2-like coordination.

### Absence scope

- Surfaces inspected: Runner dispatch/exit, worktree manager, model prompt and role configuration; collision and deferred-handoff tests.
- Plausible first-party paths checked: Checked agent claims, cross-role handoffs, blockers, custom clients and worktree isolation as potential coordination decision paths.
- Why no material first-party path remains: Execution agents observe fixed task-lock response and handoff their own work; the runner decides conflict response from fixed conditions, with no supplied agent-specific coordination judgment interface. P is not published for S2.

## S3 — Current control

- State: P
- Function: Supervise current operation across all configured roles in the board's local runner.
- Disturbance / variety regulated: Role capacity, worker failure, stalled work, resource allocation, paused roles and board work demand.
- Decisive decision or feedback right: Choose active roles, agents, per-role concurrency and worktree usage; inspect board and worker statuses, intervene in workers, resume roles, and restart runner with updated configuration.
- Decision owner: Operator acting as parent across the local board/runner.
- Supporting / enforcement mechanisms: Role wizard, cockpit current board and workers/role slots/paused state, start/stop, stop worker and resumeRole dispatch machinery.
- Closure path: Current board and aggregate role state -> operator revises role resource assignments or resumes blocked role -> restart/scheduling applies choices and changes later operating capacity/dispatch.
- Boundary reachability: Interactive CLI provides board cockpit, role wizard and live worker controls. Wizard save can restart with new role config; resumeRole drains eligible tasks.
- Why this is / is not agent-owned: The view and cross-role control are real, but discretionary allocation and intervention reside with human operator; deterministic capacity and pause logic alone would not qualify for A.
- Evidence: [packages/cli/README.md](https://github.com/supersonic-hq/supersonic-cli/blob/7488d8eadbadd33ecf6ad47b466789483d39ec6a/packages/cli/README.md); [packages/cli/src/runner-wizard.ts](https://github.com/supersonic-hq/supersonic-cli/blob/7488d8eadbadd33ecf6ad47b466789483d39ec6a/packages/cli/src/runner-wizard.ts); [packages/cli/src/tui-session.ts](https://github.com/supersonic-hq/supersonic-cli/blob/7488d8eadbadd33ecf6ad47b466789483d39ec6a/packages/cli/src/tui-session.ts); [packages/core/src/tui.ts](https://github.com/supersonic-hq/supersonic-cli/blob/7488d8eadbadd33ecf6ad47b466789483d39ec6a/packages/core/src/tui.ts); [packages/core/src/runner.ts](https://github.com/supersonic-hq/supersonic-cli/blob/7488d8eadbadd33ecf6ad47b466789483d39ec6a/packages/core/src/runner.ts); [packages/core/src/runner.test.ts](https://github.com/supersonic-hq/supersonic-cli/blob/7488d8eadbadd33ecf6ad47b466789483d39ec6a/packages/core/src/runner.test.ts)
- Basis: structural
- Confidence: high
- Caveats: P is limited to the supported operator-controlled cockpit; no comparable discretionary agent manager is evidenced in headless mode.
- Whole-system current view: Current scoped board snapshot, merged live local runner/manual workers, role capacity slots and paused roles in cockpit.
- Current-control decision scope: Operator controls role enablement, chosen agent, per-role concurrency and active intervention across the scoped board runner; wizard saves/restarts with new configuration, and role resume immediately drains queue.

## S3* — Audit

- State: —
- Function: Obtain complementary independent access that can challenge ordinary reporting.
- Disturbance / variety regulated: False completion or inadequate verification, blocked/corrupt work.
- Decisive decision or feedback right: No distinct audit owner with complementary access and subsequent management action established.
- Decision owner: None identified for S3*.
- Supporting / enforcement mechanisms: Reviewer role template, PR/CI review and checkpoint, task reread at exit and worker logs.
- Closure path: Reviewer enters normal board workflow, records findings or merge evidence and hands off; runner exit checks and cockpit log are normal operations.
- Why this is / is not agent-owned: Ordinary reviewer acceptance path is not a complementary S3* channel. Direct inspection available to operator is ordinary current supervision without a distinct audit mandate.
- Evidence: [plugins/herdr/templates/supersonic-reviewer.md](https://github.com/supersonic-hq/supersonic-cli/blob/7488d8eadbadd33ecf6ad47b466789483d39ec6a/plugins/herdr/templates/supersonic-reviewer.md); [plugins/herdr/templates/supersonic-dev.md](https://github.com/supersonic-hq/supersonic-cli/blob/7488d8eadbadd33ecf6ad47b466789483d39ec6a/plugins/herdr/templates/supersonic-dev.md); [packages/core/src/runner.ts](https://github.com/supersonic-hq/supersonic-cli/blob/7488d8eadbadd33ecf6ad47b466789483d39ec6a/packages/core/src/runner.ts); [packages/core/src/tui.ts](https://github.com/supersonic-hq/supersonic-cli/blob/7488d8eadbadd33ecf6ad47b466789483d39ec6a/packages/core/src/tui.ts); [packages/cli/src/tui-session.ts](https://github.com/supersonic-hq/supersonic-cli/blob/7488d8eadbadd33ecf6ad47b466789483d39ec6a/packages/cli/src/tui-session.ts); [plugins/herdr/README.md](https://github.com/supersonic-hq/supersonic-cli/blob/7488d8eadbadd33ecf6ad47b466789483d39ec6a/plugins/herdr/README.md)
- Basis: structural
- Confidence: medium
- Caveats: The separate backend and external skills could provide additional paths, but were not included in the assessed source boundary.

### Absence scope

- Surfaces inspected: Developer/reviewer role templates, runner exit reread, workers view and host output access.
- Plausible first-party paths checked: Checked whether reviewer or operator log access independently challenges normal board reporting and supplies distinct audit closure.
- Why no material first-party path remains: Supplied review template performs ordinary PR acceptance within board handoff, and log view is routine current monitoring. No separate independent audit decision and route to control shown.

## S4 — Intelligence

- State: —
- Function: Prospective adaptation of the runner/harness in response to its environment.
- Disturbance / variety regulated: Changes in agent clients, software updates, workload and future capabilities.
- Decisive decision or feedback right: No agent or parent prospective adaptation loop evidenced beyond ordinary updates/configuration.
- Decision owner: None identified.
- Supporting / enforcement mechanisms: Automatic update checker, supported-client detection, role selection and task board.
- Closure path: Version checks and restart/update mechanisms change installed software according to releases or choices; task prioritization and configuration affect current execution.
- Why this is / is not agent-owned: A release check or choice of model client does not establish a future-oriented option-generation and capability adoption path.
- Evidence: [README.md](https://github.com/supersonic-hq/supersonic-cli/blob/7488d8eadbadd33ecf6ad47b466789483d39ec6a/README.md); [packages/core/src/updater.ts](https://github.com/supersonic-hq/supersonic-cli/blob/7488d8eadbadd33ecf6ad47b466789483d39ec6a/packages/core/src/updater.ts); [packages/core/src/agent-clients.ts](https://github.com/supersonic-hq/supersonic-cli/blob/7488d8eadbadd33ecf6ad47b466789483d39ec6a/packages/core/src/agent-clients.ts); [packages/cli/src/runner-wizard.ts](https://github.com/supersonic-hq/supersonic-cli/blob/7488d8eadbadd33ecf6ad47b466789483d39ec6a/packages/cli/src/runner-wizard.ts); [packages/cli/src/tui-session.ts](https://github.com/supersonic-hq/supersonic-cli/blob/7488d8eadbadd33ecf6ad47b466789483d39ec6a/packages/cli/src/tui-session.ts)
- Basis: structural
- Confidence: high
- Caveats: External web workspace and organizational development activities are not credited.

### Absence scope

- Surfaces inspected: Update lifecycle, supported-client detection, role wizard, board and runner.
- Plausible first-party paths checked: Checked if release checking or role-agent selection supplies externally sensed futures, developed adaptation options and feedback to current harness capability.
- Why no material first-party path remains: Mechanisms install released versions or select current role configurations; no shipped prospective adaptation judgment with loop to current control.

## S5 — Policy

- State: —
- Function: Resolve identity or ultimate-policy-level tensions at the runner recursion.
- Disturbance / variety regulated: Governance of its purpose and ultimate identity, not individual task acceptance.
- Decisive decision or feedback right: No identity-level authority and return-to-operation path supplied.
- Decision owner: None identified.
- Supporting / enforcement mechanisms: Board role settings, human-gated task handling, runner control, configuration and role guidance.
- Closure path: These govern task execution and allocation within externally defined workflow; no demonstrated identity-level issue resolution.
- Why this is / is not agent-owned: Human-gated tasks and configuration are not S5 simply because operators have final say on runtime choices.
- Evidence: [README.md](https://github.com/supersonic-hq/supersonic-cli/blob/7488d8eadbadd33ecf6ad47b466789483d39ec6a/README.md); [packages/cli/README.md](https://github.com/supersonic-hq/supersonic-cli/blob/7488d8eadbadd33ecf6ad47b466789483d39ec6a/packages/cli/README.md); [packages/core/src/config.ts](https://github.com/supersonic-hq/supersonic-cli/blob/7488d8eadbadd33ecf6ad47b466789483d39ec6a/packages/core/src/config.ts); [packages/core/src/agent-clients.ts](https://github.com/supersonic-hq/supersonic-cli/blob/7488d8eadbadd33ecf6ad47b466789483d39ec6a/packages/core/src/agent-clients.ts); [packages/core/src/tui.ts](https://github.com/supersonic-hq/supersonic-cli/blob/7488d8eadbadd33ecf6ad47b466789483d39ec6a/packages/core/src/tui.ts); [packages/cli/src/runner-wizard.ts](https://github.com/supersonic-hq/supersonic-cli/blob/7488d8eadbadd33ecf6ad47b466789483d39ec6a/packages/cli/src/runner-wizard.ts); [packages/cli/src/tui-session.ts](https://github.com/supersonic-hq/supersonic-cli/blob/7488d8eadbadd33ecf6ad47b466789483d39ec6a/packages/cli/src/tui-session.ts)
- Basis: structural
- Confidence: high
- Caveats: External web project governance is outside the pinned source boundary.

### Absence scope

- Surfaces inspected: CLI configuration, board status and role wizard, task prompts, human gate links and runner controls.
- Plausible first-party paths checked: Checked whether these resolve a change in harness identity/ultimate policy and enact it in subsequent operation.
- Why no material first-party path remains: Documented human approvals concern task gates, and role resource choices concern current operations; no identity-tension decision route within shipped boundary.

## Recursion

Separate developer/reviewer/task-worker sessions can run concurrently over the scoped board. Individual worker execution and aggregate operator control are distinct levels; the remote service, externally managed projects and product vendor are not assumed as the assessed parent organization.

## Variety and escalation

Model workers absorb task-specific variation. Lease conflicts, blockers, cooldown and worktree isolation attenuate interaction variety under fixed rules. Board and worker state supply current distinctions to operator for role-level corrective resources and intervention. No future adaptation or ultimate-policy closure is inferred from update, configuration or approval surfaces.

## Evidence gaps

No external Supersonic backend, separate agent-skill source, authenticated service session or live model execution was reviewed or run. Runtime tests were inspected as structural evidence, not rerun. Evaluation applies to the shipped local orchestration boundary only.
