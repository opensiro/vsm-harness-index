---
harness_id: q3code
project_name: q3code
repository: https://github.com/notque/q3code
review_ref: ca7c85bc9bccd7516ff016e23ad2401cc9f47abc
reviewed_at: 2026-11-30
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

# q3code

## Review boundary

- System in focus: q3code local TypeScript workbench: backend, provider adapters, durable local state, active CLI/web and desktop UI.
- Purpose and identity: Host, organize and inspect coding-agent sessions in Git workspaces.
- Relevant environment: Operator, managed Git checkouts, local machine and separately installed Claude Code, Codex or ACP worker.
- Standard-distribution boundary: First-party UI, backend, adapter/protocol glue, mock driver, workspace and checkpoint control. External agent executors and optional installed VexJoy toolkit are distinct systems.
- Credited operating / distribution surfaces: Thread runner, local workbench, workspace controls, approval and transport, built-in mock for its documented testing purpose.
- Adjacent first-party surfaces excluded from ownership: Tests, demo workflows, native runtimes behind provider adapters and optional VexJoy-managed installations.
- First-party operating / deployment modes considered: CLI/web and Electron, external adapters, in-process deterministic mock and opt-in toolkit management.
- Recursion level: The q3code workbench and its first-party management of hosted sessions.
- Reviewed revision: ca7c85bc9bccd7516ff016e23ad2401cc9f47abc
- Observation date: 2026-11-30
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The workbench persists threads/events in SQLite. Q3Backend creates a provider session for a thread, sends the operator's goal to the provider through startTurn, normalizes provider events and forwards operator responses. The real adapters launch or talk to separate agent runtimes. The first-party deterministic mock emits a scripted turn, including synthetic observations. Workspace machinery owns worktree creation, checkpoint capture/restore and safeguards. Provider management and toolkit installation are operator-driven. [packages/core/src/runtime/q3-backend.ts:161](https://github.com/notque/q3code/blob/ca7c85bc9bccd7516ff016e23ad2401cc9f47abc/packages/core/src/runtime/q3-backend.ts#L161) · [packages/core/src/runtime/q3-backend.ts:293](https://github.com/notque/q3code/blob/ca7c85bc9bccd7516ff016e23ad2401cc9f47abc/packages/core/src/runtime/q3-backend.ts#L293) · [packages/core/src/runtime/q3-backend.ts:418](https://github.com/notque/q3code/blob/ca7c85bc9bccd7516ff016e23ad2401cc9f47abc/packages/core/src/runtime/q3-backend.ts#L418) · [packages/providers/src/registry.ts:59](https://github.com/notque/q3code/blob/ca7c85bc9bccd7516ff016e23ad2401cc9f47abc/packages/providers/src/registry.ts#L59) · [packages/providers/src/adapters/claude-code.ts:144](https://github.com/notque/q3code/blob/ca7c85bc9bccd7516ff016e23ad2401cc9f47abc/packages/providers/src/adapters/claude-code.ts#L144) · [packages/providers/src/adapters/codex.ts:301](https://github.com/notque/q3code/blob/ca7c85bc9bccd7516ff016e23ad2401cc9f47abc/packages/providers/src/adapters/codex.ts#L301) · [packages/providers/src/adapters/local-acp.ts:574](https://github.com/notque/q3code/blob/ca7c85bc9bccd7516ff016e23ad2401cc9f47abc/packages/providers/src/adapters/local-acp.ts#L574) · [packages/providers/src/adapters/mock.ts:209](https://github.com/notque/q3code/blob/ca7c85bc9bccd7516ff016e23ad2401cc9f47abc/packages/providers/src/adapters/mock.ts#L209) · [packages/core/src/orchestration/thread-runner.ts:493](https://github.com/notque/q3code/blob/ca7c85bc9bccd7516ff016e23ad2401cc9f47abc/packages/core/src/orchestration/thread-runner.ts#L493)

## Operational model

The operator starts a thread and chooses its runtime. First-party code queues, hosts and tracks it. The separate Claude Code, Codex or ACP agent chooses substantive coding actions and handles its own action/result loop. The shipped local mock follows a predetermined sequence for testing. Disposition: excluded-no-agentic-vsm for the declared workbench boundary.

## S1 — Operations

- State: —
- Function: Carry out model-selected coding actions and respond to tool results.
- Disturbance / variety regulated: A task requires discretionary exploration, actions and a completion judgment.
- Decisive decision or feedback right: No first-party model-and-tool decision loop or function-specific construction of that loop is supplied.
- Decision owner: No qualifying owner established.
- Supporting / enforcement mechanisms: Local adapters, RPC/stdio, event translation, mock and worktree orchestration.
- Closure path: Turn input and approvals go to an already complete external harness, whose tool events return to q3code for management and display.
- Why this is / is not agent-owned: The adapters' interface configures and calls an external agent. With external agents removed, the built-in mock emits predetermined outputs.
- Evidence: [packages/core/src/runtime/q3-backend.ts:418](https://github.com/notque/q3code/blob/ca7c85bc9bccd7516ff016e23ad2401cc9f47abc/packages/core/src/runtime/q3-backend.ts#L418) · [packages/providers/src/registry.ts:189](https://github.com/notque/q3code/blob/ca7c85bc9bccd7516ff016e23ad2401cc9f47abc/packages/providers/src/registry.ts#L189) · [packages/providers/src/adapters/codex.ts:347](https://github.com/notque/q3code/blob/ca7c85bc9bccd7516ff016e23ad2401cc9f47abc/packages/providers/src/adapters/codex.ts#L347) · [packages/providers/src/adapters/local-acp.ts:607](https://github.com/notque/q3code/blob/ca7c85bc9bccd7516ff016e23ad2401cc9f47abc/packages/providers/src/adapters/local-acp.ts#L607) · [packages/providers/src/adapters/mock.ts:209](https://github.com/notque/q3code/blob/ca7c85bc9bccd7516ff016e23ad2401cc9f47abc/packages/providers/src/adapters/mock.ts#L209)
- Basis: Structural, from source pinned to the reviewed revision.
- Confidence: High within the declared source boundary.
- Caveats: Source inspection only. Live provider behavior was outside the observation.

### Absence scope

- Surfaces inspected: First-party adapter factories, turn dispatch, external protocols and the integrated mock.
- Plausible first-party paths checked: CLI providers, alternate local ACP, and in-process mock as a possible local owner.
- Why no material first-party path remains: All live task discretion is executed by separately supplied agent programs. The mock is a scripted development driver.

## S2 — Coordination

- State: —
- Function: Dampen interference between credited autonomous work units.
- Disturbance / variety regulated: Concurrent external workbench threads can share an active checkout.
- Decisive decision or feedback right: No in-boundary agent-owned or agent-composable coordination decision is established.
- Decision owner: No qualifying owner established.
- Supporting / enforcement mechanisms: Per-thread Git worktrees, serialization and a guard for full rollback with active checkout users.
- Closure path: The workbench refuses an overlapping rollback and returns the condition to the caller. Operator-selected threads can run in separate worktrees.
- Why this is / is not agent-owned: The shared-workspace guard protects an operator action and hosted runtime state. The actual agent loops are outside the assessed boundary.
- Evidence: [packages/core/src/runtime/q3-backend.ts:239](https://github.com/notque/q3code/blob/ca7c85bc9bccd7516ff016e23ad2401cc9f47abc/packages/core/src/runtime/q3-backend.ts#L239) · [packages/core/src/orchestration/thread-runner.ts:456](https://github.com/notque/q3code/blob/ca7c85bc9bccd7516ff016e23ad2401cc9f47abc/packages/core/src/orchestration/thread-runner.ts#L456) · [packages/core/src/orchestration/thread-runner.ts:496](https://github.com/notque/q3code/blob/ca7c85bc9bccd7516ff016e23ad2401cc9f47abc/packages/core/src/orchestration/thread-runner.ts#L496)
- Basis: Structural, from source pinned to the reviewed revision.
- Confidence: High within the declared source boundary.
- Caveats: Source inspection only. Live provider behavior was outside the observation.

### Absence scope

- Surfaces inspected: Thread creation, live checkout conflict detection, worktree selection and rollback verification.
- Plausible first-party paths checked: Overlapping rollback and first-party isolation of externally driven thread work.
- Why no material first-party path remains: The concrete workbench guard does not supply autonomous mutual adjustment among credited operational units.

## S3 — Inside-and-now control

- State: —
- Function: Regulate current commitments in an agent organization.
- Disturbance / variety regulated: Active or queued hosted runs may need intervention.
- Decisive decision or feedback right: No claimed agent-workbench current-control ownership at an accepted autonomous-harness boundary.
- Decision owner: No qualifying owner established.
- Supporting / enforcement mechanisms: Run status, UI and API management, waiting approvals, cancellation and startup reconciliation.
- Closure path: Workstation users can select and cancel hosted runs. The code delivers cancellation or reconciles failure based on fixed state rules.
- Why this is / is not agent-owned: The controls are real at the operator/workbench boundary. No native agent decision over the population is established and the external agents own substantive operations.
- Evidence: [packages/core/src/runtime/q3-backend.ts:440](https://github.com/notque/q3code/blob/ca7c85bc9bccd7516ff016e23ad2401cc9f47abc/packages/core/src/runtime/q3-backend.ts#L440) · [packages/core/src/orchestration/thread-runner.ts:433](https://github.com/notque/q3code/blob/ca7c85bc9bccd7516ff016e23ad2401cc9f47abc/packages/core/src/orchestration/thread-runner.ts#L433) · [packages/core/src/orchestration/crash-recovery.ts:30](https://github.com/notque/q3code/blob/ca7c85bc9bccd7516ff016e23ad2401cc9f47abc/packages/core/src/orchestration/crash-recovery.ts#L30)
- Basis: Structural, from source pinned to the reviewed revision.
- Confidence: High within the declared source boundary.
- Caveats: Source inspection only. Live provider behavior was outside the observation.

### Absence scope

- Surfaces inspected: Run lists, cancellation, recovery, provider status and interactive operator controls.
- Plausible first-party paths checked: Current oversight of hosted processes and waiting approvals.
- Why no material first-party path remains: The workbench exposes human current controls without establishing the assessed autonomous-harness operational recursion.

## S3* — Complementary audit

- State: —
- Function: Independently audit operational claims and return a disposition to control.
- Disturbance / variety regulated: Claims can diverge from files or approved commands.
- Decisive decision or feedback right: No supplied autonomous complementary judge and corrective return.
- Decision owner: No qualifying owner established.
- Supporting / enforcement mechanisms: Git diff inspection, user inline comments, hooks digest checks and event history.
- Closure path: Users can inspect changes and resolve comments. Digest validation enforces a prior approval for a specific command or script.
- Why this is / is not agent-owned: The inline review and integrity checks support humans and enforcement but do not instantiate an independent audit actor for operational claims.
- Evidence: [packages/core/src/runtime/q3-backend.ts:615](https://github.com/notque/q3code/blob/ca7c85bc9bccd7516ff016e23ad2401cc9f47abc/packages/core/src/runtime/q3-backend.ts#L615) · [packages/core/src/git/approval-gate.ts:113](https://github.com/notque/q3code/blob/ca7c85bc9bccd7516ff016e23ad2401cc9f47abc/packages/core/src/git/approval-gate.ts#L113) · [packages/core/src/git/approval-gate.ts:230](https://github.com/notque/q3code/blob/ca7c85bc9bccd7516ff016e23ad2401cc9f47abc/packages/core/src/git/approval-gate.ts#L230)
- Basis: Structural, from source pinned to the reviewed revision.
- Confidence: High within the declared source boundary.
- Caveats: Source inspection only. Live provider behavior was outside the observation.

### Absence scope

- Surfaces inspected: Diff and review routes, stored events, worktree checkpoints and approval gate.
- Plausible first-party paths checked: Direct human review and comparing command/script hashes against prior approvals.
- Why no material first-party path remains: There is no separate first-party agent judgment path returning a corrective audit verdict.

## S4 — Outside-and-then intelligence

- State: —
- Function: Generate and adopt future operating-capability changes in response to the environment.
- Disturbance / variety regulated: Changing workloads, provider readiness and tool availability.
- Decisive decision or feedback right: No first-party prospective adaptation decision is supplied.
- Decision owner: No qualifying owner established.
- Supporting / enforcement mechanisms: Provider registry, handoff artifacts, toolkit status, preview, confirmed install and doctor.
- Closure path: Operator selects a runtime or approves an exact installation plan. Status and verification report current local state.
- Why this is / is not agent-owned: Cross-provider context transfer and deterministic installation management do not supply an outside-and-then capability judgment.
- Evidence: [packages/providers/src/handoff.ts:184](https://github.com/notque/q3code/blob/ca7c85bc9bccd7516ff016e23ad2401cc9f47abc/packages/providers/src/handoff.ts#L184) · [packages/core/src/toolkit/vexjoy-toolkit.ts:203](https://github.com/notque/q3code/blob/ca7c85bc9bccd7516ff016e23ad2401cc9f47abc/packages/core/src/toolkit/vexjoy-toolkit.ts#L203) · [packages/core/src/toolkit/vexjoy-toolkit.ts:235](https://github.com/notque/q3code/blob/ca7c85bc9bccd7516ff016e23ad2401cc9f47abc/packages/core/src/toolkit/vexjoy-toolkit.ts#L235) · [packages/core/src/toolkit/vexjoy-toolkit.ts:293](https://github.com/notque/q3code/blob/ca7c85bc9bccd7516ff016e23ad2401cc9f47abc/packages/core/src/toolkit/vexjoy-toolkit.ts#L293)
- Basis: Structural, from source pinned to the reviewed revision.
- Confidence: High within the declared source boundary.
- Caveats: Source inspection only. Live provider behavior was outside the observation.

### Absence scope

- Surfaces inspected: Provider availability, session handoff formatting and optional toolkit management.
- Plausible first-party paths checked: Provider changes, detected installs and operator-elected toolkit upgrades.
- Why no material first-party path remains: These paths answer current configuration needs. They do not select and return a prospective adaptation to sustained capability.

## S5 — Policy and identity

- State: —
- Function: Resolve a legitimate identity or ultimate-policy matter.
- Disturbance / variety regulated: Conflicting rules about the workbench's intended authority.
- Decisive decision or feedback right: No surfaced identity-level decision and return.
- Decision owner: No qualifying owner established.
- Supporting / enforcement mechanisms: Provider envelopes, local mode controls and digest-bound approval.
- Closure path: Runtime config and approvals select whether particular operations can take place.
- Why this is / is not agent-owned: Ordinary permissions and command approvals implement security constraints without a system-purpose decision workflow.
- Evidence: [packages/core/src/runtime/q3-backend.ts:522](https://github.com/notque/q3code/blob/ca7c85bc9bccd7516ff016e23ad2401cc9f47abc/packages/core/src/runtime/q3-backend.ts#L522) · [packages/core/src/git/approval-gate.ts:206](https://github.com/notque/q3code/blob/ca7c85bc9bccd7516ff016e23ad2401cc9f47abc/packages/core/src/git/approval-gate.ts#L206) · [packages/providers/src/registry.ts:112](https://github.com/notque/q3code/blob/ca7c85bc9bccd7516ff016e23ad2401cc9f47abc/packages/providers/src/registry.ts#L112)
- Basis: Structural, from source pinned to the reviewed revision.
- Confidence: High within the declared source boundary.
- Caveats: Source inspection only. Live provider behavior was outside the observation.

### Absence scope

- Surfaces inspected: Provider mode translation, operator approvals and setup/hook enforcement.
- Plausible first-party paths checked: Permission changes, local isolation and explicit approval of scripts.
- Why no material first-party path remains: No first-party route brings a disputed ultimate-policy decision to a legitimate authority and enacts the response.

## Recursion

A local host/workbench is the system in focus. The inner model/tool loops stay with their separate runtimes. The workbench's operator coordination and management features are recorded as architectural observations.

## Variety and escalation

Queues, cancellation, workspace separation and crash reconciliation handle session-management disturbances. The workbench surfaces approvals and failures to the user.

## Evidence gaps

The conclusion rests on pinned implementation and distribution wiring. No live launch of external CLIs or unshipped/local custom adapters was used.
