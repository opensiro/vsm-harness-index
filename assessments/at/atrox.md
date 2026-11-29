---
harness_id: atrox
project_name: Atrox
repository: https://github.com/se4thvin/Atrox
review_ref: 297f83189f34966fb99252efb9db83d971296f05
reviewed_at: 2026-11-29
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: —
autonomy_s3: P
autonomy_s3_star: C
autonomy_s4: —
autonomy_s5: —
---

# Atrox

## Review boundary

- System in focus: Installed Atrox CLI/TUI and its first-party local session and long-horizon goal runtime.
- Purpose and identity: Local-first goal-directed coding and terminal work against a project workspace.
- Relevant environment: User objectives, project files, sandbox, model providers, tools, plugins and resource limits.
- Standard-distribution boundary: Python package with CLI/TUI, Docker or host backend; external model inference and user-authored verifier content are external contributions.
- Credited operating / distribution surfaces: Session engine, goal CLI and supervisor, isolated verifier host, built-in tools and memory extensions.
- Adjacent first-party surfaces excluded from ownership: Evals, tests, development CI, contributor configuration and examples do not own product runtime functions.
- First-party operating / deployment modes considered: Interactive and headless sessions, read-only exploration, goal start/resume with and without a verifier, Docker and weaker host backend.
- Recursion level: One local Atrox workspace/goal runtime, not the repository maintenance organization.
- Reviewed revision: 297f83189f34966fb99252efb9db83d971296f05
- Observation date: 2026-11-29
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The session engine drives model responses, dispatches model-selected tools and returns tool results. The goal supervisor spans fresh sessions, persists resource consumption and progress, and distinguishes blocked, failed, sleeping, verifying and completed states. A protected approved goal definition and optional script are held outside the agent workspace; Docker verification stops the agent container and uses a separate fresh container. Human goal commands control approval, extension, resume and confirmation. Exploration is a capped read-only helper sharing the parent's sandbox and gate; memory persists notes, handoffs and logs. See [src/atrox/engine/loop.py](https://github.com/se4thvin/Atrox/blob/297f83189f34966fb99252efb9db83d971296f05/src/atrox/engine/loop.py#L1090-L1190), [src/atrox/goals/supervisor.py](https://github.com/se4thvin/Atrox/blob/297f83189f34966fb99252efb9db83d971296f05/src/atrox/goals/supervisor.py#L1-L78), [src/atrox/app/goalctl.py](https://github.com/se4thvin/Atrox/blob/297f83189f34966fb99252efb9db83d971296f05/src/atrox/app/goalctl.py#L310-L370), [src/atrox/engine/explore.py](https://github.com/se4thvin/Atrox/blob/297f83189f34966fb99252efb9db83d971296f05/src/atrox/engine/explore.py#L1-L90), [src/atrox/app/memoryctl.py](https://github.com/se4thvin/Atrox/blob/297f83189f34966fb99252efb9db83d971296f05/src/atrox/app/memoryctl.py#L1-L78).

## Operational model

The operative unit is a goal-directed session (or successor sessions serving a single goal), with the model choosing tool actions in the workspace. The goal supervisor is a deterministic current-goal state controller, not an autonomous resource negotiator. The operator owns goal-level budgets and restart/extension decisions. The verifier is a function-specific independent execution seam, but the substantive acceptance predicate must be supplied by the user. Explore helpers answer bounded research questions for the focal unit, not independently committed business operations.

## S1 — Operations

- State: A
- Function: Execute goal-directed workspace tasks.
- Disturbance / variety regulated: Unknown project state, failed commands and tool results requiring revised action.
- Decisive decision or feedback right: Select next model-directed action, inspect results and decide whether to continue or report.
- Decision owner: The session model agent.
- Supporting / enforcement mechanisms: Tool dispatcher, permission gate, sandbox, context handling and loop guard.
- Closure path: Model call → tool actions → results appended → subsequent model decision, until response/limits.
- Boundary reachability: Standard CLI/TUI and the goal WorkRunner invoke the shipped session engine without developer assembly.
- Why this is / is not agent-owned: The runtime executes selected calls; the model chooses the task-specific sequence and adapts to results.
- Evidence: [src/atrox/engine/loop.py](https://github.com/se4thvin/Atrox/blob/297f83189f34966fb99252efb9db83d971296f05/src/atrox/engine/loop.py#L1090-L1190); [src/atrox/cli/goalcmd.py](https://github.com/se4thvin/Atrox/blob/297f83189f34966fb99252efb9db83d971296f05/src/atrox/cli/goalcmd.py#L1-L80); [src/atrox/goals/supervisor.py](https://github.com/se4thvin/Atrox/blob/297f83189f34966fb99252efb9db83d971296f05/src/atrox/goals/supervisor.py#L1-L78).
- Basis: Pinned implementation inspection.
- Confidence: High.
- Caveats: No live model or sandbox execution performed.


## S2 — Coordination

- State: —
- Function: Regulation of interference among distinct S1 units.
- Disturbance / variety regulated: No qualifying inter-unit conflict established.
- Decisive decision or feedback right: No distinct inter-S1 coordination discretion evidenced.
- Decision owner: Not established.
- Supporting / enforcement mechanisms: Explore concurrency cap, read-only gate and per-goal run lock.
- Closure path: No qualifying function-level returned decision established.
- Why this is / is not agent-owned: The child is a local information helper; serial goal sessions pursue the same commitment. A lock preventing duplicate execution of one goal is not agentic inter-S1 regulation.
- Evidence: [src/atrox/engine/explore.py](https://github.com/se4thvin/Atrox/blob/297f83189f34966fb99252efb9db83d971296f05/src/atrox/engine/explore.py#L1-L90); [src/atrox/goals/supervisor.py](https://github.com/se4thvin/Atrox/blob/297f83189f34966fb99252efb9db83d971296f05/src/atrox/goals/supervisor.py#L1-L78)
- Basis: Pinned implementation inspection.
- Confidence: Moderate.
- Caveats: Bounded to reviewed supplied modes, not a universal impossibility claim.

### Absence scope

- Surfaces inspected: Session, exploration and goal supervisor.
- Plausible first-party paths checked: Explore parallelism and shared sandbox, per-goal locking and sequential work sessions.
- Why no material first-party path remains: These paths restrict helper tools and duplicate goal processes, not regulate competing independently committed S1 operations.

## S3 — Inside-and-now control

- State: P
- Function: Regulate a current goal's accumulated commitments, expenditure and intervention across sessions.
- Disturbance / variety regulated: Exhausted goal-level time/token/session budgets, blocked work, no progress, and need to reopen or terminate the current commitment.
- Decisive decision or feedback right: Choose or revise aggregate goal budget and decide whether to extend, pause, cancel or resume the goal.
- Decision owner: Legitimate workspace operator acting as parent of the running goal.
- Supporting / enforcement mechanisms: GoalSupervisor, goal record, budget limits, control.json, approved definition and state transitions.
- Closure path: Operator sees goal state and resource exhaustion, chooses an extension or intervention; GoalControl updates approved budgets/state or sends an interrupt, and subsequent goal sessions run under the returned decision.
- Boundary reachability: The standard goal CLI exposes start/resume and first-party goal controls; no additional orchestration needed.
- Why this is / is not agent-owned: The supervisor applies predefined resource caps and state transitions. Agent completion/blocking claims do not grant rights to raise the aggregate budget or reopen the goal; the operator makes the decisive resource/commitment choice.
- Whole-system current view: Per-goal record aggregates sessions, tokens, deadline, current state, progress and blocked reason.
- Current-control decision scope: Current goal-level aggregate time/token/session envelope and intervention across successive work sessions, not individual tool approval.
- Evidence: [src/atrox/goals/supervisor.py](https://github.com/se4thvin/Atrox/blob/297f83189f34966fb99252efb9db83d971296f05/src/atrox/goals/supervisor.py#L1-L78); [src/atrox/goals/control.py](https://github.com/se4thvin/Atrox/blob/297f83189f34966fb99252efb9db83d971296f05/src/atrox/goals/control.py#L267-L348); [src/atrox/cli/goalcmd.py](https://github.com/se4thvin/Atrox/blob/297f83189f34966fb99252efb9db83d971296f05/src/atrox/cli/goalcmd.py#L1-L80).
- Basis: Pinned implementation inspection.
- Confidence: High.
- Caveats: Parent mode concerns the long-horizon goal boundary, not a portfolio of independently managed goals. No autonomous S3 decision owner evidenced.

## S3* — Complementary audit

- State: C
- Function: Challenge the producing session's claim that all goal success criteria are met using independent protected verifier execution.
- Disturbance / variety regulated: Premature or false completion and agent interference with the checker.
- Decisive decision or feedback right: Judge whether independently observed workspace evidence meets the goal acceptance criteria.
- Decision owner: Function-specific verifier predicate composed by the user/developer; no shipped autonomous audit actor owns the substantive judgment.
- Supporting / enforcement mechanisms: Approved pristine script, separate Docker verification container, clean environment, goal supervisor and verdict return.
- Closure path: Agent completion claim → supervisor runs approved script outside agent container → success closes goal, failure returns output and reactivates work.
- Boundary reachability: Goal CLI creates/approves a verifier-bearing goal; shipped supervisor calls IsolatedVerifier. Caller must supply the actual criterion-specific script; generic shell tools are not the credited constructor.
- Why this is / is not agent-owned: Isolation and verdict parsing are deterministic; a developer must supply the complementary test/judgment for the actual claim. The first-party path is specifically built to challenge completion and return evidence.
- Claim being audited: Work session's stated goal completion.
- Ordinary reporting path: goal_complete or final completion text.
- Complementary access path: Approved script runs on workspace artifacts in a fresh container after stopping the agent sandbox.
- Independence boundary: Protected verifier definition and separate process/container with no agent local volume; host mode is weaker and not credited for the isolated witness.
- Who acts on findings: Supervisor closes or restarts goal; next work session receives failure output.
- Evidence: [src/atrox/goals/tools.py](https://github.com/se4thvin/Atrox/blob/297f83189f34966fb99252efb9db83d971296f05/src/atrox/goals/tools.py#L1-L20); [src/atrox/goals/supervisor.py](https://github.com/se4thvin/Atrox/blob/297f83189f34966fb99252efb9db83d971296f05/src/atrox/goals/supervisor.py#L640-L728); [src/atrox/app/goalctl.py](https://github.com/se4thvin/Atrox/blob/297f83189f34966fb99252efb9db83d971296f05/src/atrox/app/goalctl.py#L310-L370); [src/atrox/goals/verify.py](https://github.com/se4thvin/Atrox/blob/297f83189f34966fb99252efb9db83d971296f05/src/atrox/goals/verify.py#L1-L100).
- Basis: Pinned implementation inspection.
- Confidence: High for the constructor seam, conditional on substantive script independence.
- Caveats: Does not certify any particular user script, and a routine self-test alone would not satisfy S3*. No S3* parent notation.


## S4 — Outside-and-then intelligence

- State: —
- Function: Prospective environment sensing and options returned to current capability.
- Disturbance / variety regulated: External provider/tool/plugin changes could affect future work.
- Decisive decision or feedback right: No shipped environmental modeling and option-selection closure established.
- Decision owner: Not established.
- Supporting / enforcement mechanisms: Memory notes, provider profiles and plugin install/update controls.
- Closure path: No qualifying function-level returned decision established.
- Why this is / is not agent-owned: Memory hygiene and explicit plugin installation are not a prospective adaptation conversation with current control.
- Evidence: [src/atrox/app/memoryctl.py](https://github.com/se4thvin/Atrox/blob/297f83189f34966fb99252efb9db83d971296f05/src/atrox/app/memoryctl.py#L1-L78); [src/atrox/memory/garden.py](https://github.com/se4thvin/Atrox/blob/297f83189f34966fb99252efb9db83d971296f05/src/atrox/memory/garden.py#L1-L35); [src/atrox/app/pluginsctl.py](https://github.com/se4thvin/Atrox/blob/297f83189f34966fb99252efb9db83d971296f05/src/atrox/app/pluginsctl.py#L1-L24)
- Basis: Pinned implementation inspection.
- Confidence: Moderate.
- Caveats: Bounded to reviewed supplied modes, not a universal impossibility claim.

### Absence scope

- Surfaces inspected: Memory garden, plugin management, goal supervisor, model/provider support and session extensions.
- Plausible first-party paths checked: Persistent notes, plugin changed-digest handling, user-selected updates, goal planning.
- Why no material first-party path remains: The garden applies fixed note-cleanup rules and plugins are explicitly user installed; no first-party environment/future model develops adaptation options and returns them into current goal capability.

## S5 — Policy and identity

- State: —
- Function: Ultimate identity/policy closure at the workspace/goal-runtime boundary.
- Disturbance / variety regulated: Changes to risk/permission or goal definitions.
- Decisive decision or feedback right: No qualifying runtime identity/ultimate-policy adjudication evidenced.
- Decision owner: Not established.
- Supporting / enforcement mechanisms: Static permission and trust policy, goal approval and plugin digest approval.
- Closure path: No qualifying function-level returned decision established.
- Why this is / is not agent-owned: Approving a particular goal definition, tool or plugin is current/local configuration, not a supplied S5 governance conversation.
- Evidence: [src/atrox/engine/policy.py](https://github.com/se4thvin/Atrox/blob/297f83189f34966fb99252efb9db83d971296f05/src/atrox/engine/policy.py); [src/atrox/goals/control.py](https://github.com/se4thvin/Atrox/blob/297f83189f34966fb99252efb9db83d971296f05/src/atrox/goals/control.py#L267-L348); [src/atrox/app/pluginsctl.py](https://github.com/se4thvin/Atrox/blob/297f83189f34966fb99252efb9db83d971296f05/src/atrox/app/pluginsctl.py#L1-L24)
- Basis: Pinned implementation inspection.
- Confidence: Moderate.
- Caveats: Bounded to reviewed supplied modes, not a universal impossibility claim.

### Absence scope

- Surfaces inspected: Policy approval, goal definition and plugin trust surfaces; CLI/TUI.
- Plausible first-party paths checked: User trust and approval settings, goal definition changes, intervention.
- Why no material first-party path remains: The mechanisms enforce or revise local operating settings but do not expose an identity/ultimate-policy issue and returned resolution at the declared recursion.

## Distributed OSS parent arrangement

The operator of a local workspace owns the current-goal parent mode; maintainers and repository governance are outside the installed boundary.

## Self-hosted and non-human modes

Local model and hosted APIs use the same session architecture. Docker verifier is the credited independent execution seam; host verification lacks that isolation. Interactive and headless task operation do not establish an additional S3/S4/S5 mode.

## Recursion

No separate viable organization inferred from read-only exploration or successor sessions.

## Variety and escalation

The session adapts to tool results; goal-level budget exhaustion or a blocked claim returns control to the operator. Isolated verification challenges reported completion and can return work for correction.

## Evidence gaps

Static source at the frozen revision only; no live LLM, Docker, script or deployment test, and no independent secondary semantic review. Script-specific substantive audit quality depends on caller composition. The assessment does not assert that every planned README feature is implemented.

