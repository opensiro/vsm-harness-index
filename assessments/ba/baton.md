---
harness_id: baton
project_name: Baton
repository: https://github.com/billy-enrizky/baton
review_ref: efc077bfd8d6324f00f652c9ede55d255eaf297a
reviewed_at: 2026-12-05
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: C
autonomy_s3: P
autonomy_s3_star: A
autonomy_s4: —
autonomy_s5: —
---

# Baton

## Review boundary

- System in focus: A Baton project workspace, including a locally managed orchestration run and supported native CLI workers.
- Purpose and identity: Deliver coding work through coordinated provider sessions, commit review and controlled integration.
- Relevant environment: Local terminal, Git checkout, operator, configured external CLI adapters and their model endpoints.
- Standard-distribution boundary: Installed Rust CLI/TUI, orchestration, per-worker worktrees, role and reviewer runner, and owner-facing run control.
- Credited operating / distribution surfaces: Native turn adapters, durable orchestration plan and worker state, worktree isolation and typed integration conflicts, reviewer and operator recovery.
- Adjacent first-party surfaces excluded from ownership: External provider internals, external repository maintainer authority, release CI and source-checkout verification matrix are outside runtime ownership.
- First-party operating / deployment modes considered: Single-harness session, default Orchestrate mode, native reviewer and manual run supervision, including the supported local host surface.
- Recursion level: One project coding undertaking and the subordinate worker threads of one orchestration.
- Reviewed revision: efc077bfd8d6324f00f652c9ede55d255eaf297a
- Observation date: 2026-12-05
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Baton starts adapters for native model-backed CLIs, records structured events and can continue a thread after switching providers. Its orchestration prepares a role-based plan, starts workers in separate checkouts, persists run and review states, and exposes integration and recovery commands. [README.md](https://github.com/billy-enrizky/baton/blob/efc077bfd8d6324f00f652c9ede55d255eaf297a/README.md#L168-L210), [src/runtime.rs](https://github.com/billy-enrizky/baton/blob/efc077bfd8d6324f00f652c9ede55d255eaf297a/src/runtime.rs#L1441-L1498), [src/orchestrate.rs](https://github.com/billy-enrizky/baton/blob/efc077bfd8d6324f00f652c9ede55d255eaf297a/src/orchestrate.rs#L4090-L4154), [src/orchestrate.rs](https://github.com/billy-enrizky/baton/blob/efc077bfd8d6324f00f652c9ede55d255eaf297a/src/orchestrate.rs#L4262-L4340)

## Operational model

Native coding agents select thread-level actions. A planning model chooses a work split where needed. During execution, the installed scheduler governs declared dependencies mechanically. A separate reviewer judges returned commits and the operator decides live intervention, correction or integration. [README.md](https://github.com/billy-enrizky/baton/blob/efc077bfd8d6324f00f652c9ede55d255eaf297a/README.md#L523-L571), [src/orchestrate.rs](https://github.com/billy-enrizky/baton/blob/efc077bfd8d6324f00f652c9ede55d255eaf297a/src/orchestrate.rs#L790-L823), [src/orchestrate.rs](https://github.com/billy-enrizky/baton/blob/efc077bfd8d6324f00f652c9ede55d255eaf297a/src/orchestrate.rs#L1737-L1818), [src/orchestrate.rs](https://github.com/billy-enrizky/baton/blob/efc077bfd8d6324f00f652c9ede55d255eaf297a/src/orchestrate.rs#L2629-L2717)

## S1 — Operations

- State: A
- Function: Perform a requested coding task as a native worker in the assigned repository context.
- Disturbance / variety regulated: Changing source, task goals, tool results and different native adapter capabilities.
- Decisive decision or feedback right: Choose task-level files, actions, checks and completion from observed results.
- Decision owner: The native CLI's coding model in the admitted Baton worker turn.
- Supporting / enforcement mechanisms: Baton adapter lifecycle, worktree, event transcript, configured permission mode and commit capture.
- Closure path: Native process observations drive the worker's subsequent actions. Baton records the result and completed changed worktree commit.
- Boundary reachability: Default orchestration and single-harness paths run actual configured CLIs through the installed turn interface.
- Why this is / is not agent-owned: The adapter supplies continuity and dispatch. The native model selects the actual task work.
- Evidence: [README.md](https://github.com/billy-enrizky/baton/blob/efc077bfd8d6324f00f652c9ede55d255eaf297a/README.md#L168-L198), [README.md](https://github.com/billy-enrizky/baton/blob/efc077bfd8d6324f00f652c9ede55d255eaf297a/README.md#L265-L296), [README.md](https://github.com/billy-enrizky/baton/blob/efc077bfd8d6324f00f652c9ede55d255eaf297a/README.md#L523-L533), [src/orchestrate.rs](https://github.com/billy-enrizky/baton/blob/efc077bfd8d6324f00f652c9ede55d255eaf297a/src/orchestrate.rs#L4090-L4135)
- Basis: structural
- Confidence: high
- Caveats: The native CLI must be installed and authenticated. The assessment does not claim that every adapter has equal write support.

## S2 — Coordination

- State: C
- Function: Attenuate interference between independently executing workers that contribute to one source branch.
- Disturbance / variety regulated: Parallel workers can make mutually conflicting changes even when they start in separate checkouts.
- Decisive decision or feedback right: Compose isolated assignments and invoke integration that stops and identifies conflicting branches or files instead of silently adopting both.
- Decision owner: The plan constructor chooses disjoint assignments, while the operator controls integration. The runtime enforces worktree isolation and returns conflict evidence.
- Supporting / enforcement mechanisms: Dedicated worker branches, optional dependency gate, merge conflict detection and run report.
- Closure path: Integration stops at a conflicting branch and reports the affected files, allowing a scoped worker follow-up before renewed review and integration.
- Boundary reachability: Ordinary orchestration creates worktrees and the installed integrate/follow-up routes consume their recorded branch states.
- Why this is / is not agent-owned: Worktree composition and conflict feedback are first-party. The planner selects the initial split without operating as a live inter-worker reconciliation authority.
- Evidence: [src/orchestrate.rs](https://github.com/billy-enrizky/baton/blob/efc077bfd8d6324f00f652c9ede55d255eaf297a/src/orchestrate.rs#L801-L823), [src/orchestrate.rs](https://github.com/billy-enrizky/baton/blob/efc077bfd8d6324f00f652c9ede55d255eaf297a/src/orchestrate.rs#L1737-L1818), [src/orchestrate.rs](https://github.com/billy-enrizky/baton/blob/efc077bfd8d6324f00f652c9ede55d255eaf297a/src/orchestrate.rs#L3188-L3265), [README.md](https://github.com/billy-enrizky/baton/blob/efc077bfd8d6324f00f652c9ede55d255eaf297a/README.md#L529-L563)
- Basis: structural
- Confidence: medium
- Caveats: This grade is for isolation and conflicting integration feedback. Generic dependency sequencing alone does not establish coordination.

- Distinct S1 units: Separate model-backed writers for different pieces of one repository goal.
- Inter-S1 disturbance: Branches can carry changes that conflict at the common source checkout; task dependencies can make subsequent execution inadmissible.
- Attenuating coordination relation: Isolate worker writes and return a branch/file-specific stop from integration, with declared admission preserved through dependency settlement.
- Feedback into subsequent S1 behaviour: The operator reads the conflict and can feed a scoped corrective turn back to a named worker, after which a new commit is reviewed before integration.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: Known checkout and branch interference changes the next admissible execution or integration action.

## S3 — Inside-and-now control

- State: P
- Function: Regulate the whole current orchestration run when work stalls or current commitments need correction.
- Disturbance / variety regulated: Worker turns can stall, ask questions, fail or require another attempt; a run owner can disappear.
- Decisive decision or feedback right: Choose the current interruption, worker follow-up or whole-run settlement from current worker and run evidence.
- Decision owner: The local project operator acting through the run report and worker controls.
- Supporting / enforcement mechanisms: Durable worker status and commit evidence, run report, cancellation, follow-up, and transactional settlement.
- Closure path: Operator cancellation stops the current run path, a follow-up changes the selected worker's next turn, and settlement closes open tasks and records the selected run verdict.
- Boundary reachability: The ordinary TUI and CLI expose the detailed report and decisions over the active or interrupted run.
- Why this is / is not agent-owned: The planner decides an initial work split and the final model composes a report. The human chooses current intervention after observing the run.
- Evidence: [README.md](https://github.com/billy-enrizky/baton/blob/efc077bfd8d6324f00f652c9ede55d255eaf297a/README.md#L283-L285), [README.md](https://github.com/billy-enrizky/baton/blob/efc077bfd8d6324f00f652c9ede55d255eaf297a/README.md#L523-L563), [README.md](https://github.com/billy-enrizky/baton/blob/efc077bfd8d6324f00f652c9ede55d255eaf297a/README.md#L575-L592), [src/tui/mod.rs](https://github.com/billy-enrizky/baton/blob/efc077bfd8d6324f00f652c9ede55d255eaf297a/src/tui/mod.rs#L14708-L14762), [src/orchestrate.rs](https://github.com/billy-enrizky/baton/blob/efc077bfd8d6324f00f652c9ede55d255eaf297a/src/orchestrate.rs#L1406-L1465)
- Basis: structural
- Confidence: medium
- Caveats: Deterministic cancellation and dependency transitions enforce choices and outcomes. They do not establish agent-owned run control.

- Whole-system current view: The run report includes all planned and current worker states, commit/review states, questions and unresolved activity.
- Current-control decision scope: Interrupt the run, settle it after owner loss, or return work to a selected worker after reviewing the run's current commitments.

## S3* — Complementary audit

- State: A
- Function: Independently verify the reported change against the actual worker commit before normal integration.
- Disturbance / variety regulated: A worker's reported completion can omit defects or claim changes absent from the returned patch.
- Decisive decision or feedback right: Judge the exact diff against the assigned task and issue approve or request changes.
- Decision owner: A separate reviewer model turn under the configured reviewer role.
- Supporting / enforcement mechanisms: Direct Git patch extraction, worker worktree context, adjudication parser, stored verdict and integration gate.
- Closure path: An unapproved commit blocks ordinary integration/shipping. A changed follow-up marks review pending and selected paths call the reviewer again.
- Boundary reachability: When review is enabled, ordinary orchestration runs the installed reviewer for workers with commits and consumes its result.
- Why this is / is not agent-owned: The runtime records and applies the review judgment, while the separately invoked model decides its substance.
- Evidence: [src/orchestrate.rs](https://github.com/billy-enrizky/baton/blob/efc077bfd8d6324f00f652c9ede55d255eaf297a/src/orchestrate.rs#L2590-L2717), [src/orchestrate.rs](https://github.com/billy-enrizky/baton/blob/efc077bfd8d6324f00f652c9ede55d255eaf297a/src/orchestrate.rs#L4290-L4309), [src/orchestrate.rs](https://github.com/billy-enrizky/baton/blob/efc077bfd8d6324f00f652c9ede55d255eaf297a/src/orchestrate.rs#L3165-L3171), [README.md](https://github.com/billy-enrizky/baton/blob/efc077bfd8d6324f00f652c9ede55d255eaf297a/README.md#L535-L563)
- Basis: structural
- Confidence: high
- Caveats: The reviewer can use the same provider as the worker and receives the worker's report as a claim to challenge. The supplied diff is bounded and role separation does not imply a separately enforced read-only filesystem.

- Claim being audited: The worker's commit actually implements the requested change.
- Ordinary reporting path: Worker status and natural-language report.
- Complementary access path: The runner obtains the exact committed patch directly from Git and gives the reviewer its own turn in the worker checkout.
- Independence boundary: A separate role invocation supplies task and actual patch in a fresh execution. Worker text is supplied as evidence to check, not as the verdict.
- Who acts on findings: Integration and shipping read the recorded verdict. The operator can reopen the named worker and a replacement commit is sent back through review.

## S4 — Outside-and-then intelligence

- State: —
- Function: No supplied outside-and-then decision loop that changes Baton's operating repertoire was established.
- Disturbance / variety regulated: Available native CLIs, compatible endpoints and models can change outside the workspace.
- Decisive decision or feedback right: No first-party process takes a prospective capability judgment and returns its evaluated adoption as part of the assessed operating loop.
- Decision owner: No S4 decision owner established.
- Supporting / enforcement mechanisms: Installed-adapter probes, live/cached model catalogs, authentication recipes, thread handoff and source-side verification utilities.
- Closure path: The operator can configure an endpoint and select a profile. Availability and status are presented before use, while source verification results remain separate.
- Boundary reachability: Provider/configuration and model selection are normal runtime paths. The matrix probe is a source-checkout verification tool.
- Why this is / is not agent-owned: Switching a model or account can change how future turns run, but the inspected ordinary route has no function-specific adaptation evaluation and adoption feedback.
- Evidence: [src/models.rs](https://github.com/billy-enrizky/baton/blob/efc077bfd8d6324f00f652c9ede55d255eaf297a/src/models.rs#L50-L77), [README.md](https://github.com/billy-enrizky/baton/blob/efc077bfd8d6324f00f652c9ede55d255eaf297a/README.md#L1008-L1020), [setup.md](https://github.com/billy-enrizky/baton/blob/efc077bfd8d6324f00f652c9ede55d255eaf297a/setup.md#L45-L86), [setup.md](https://github.com/billy-enrizky/baton/blob/efc077bfd8d6324f00f652c9ede55d255eaf297a/setup.md#L210-L221), [src/handoff.rs](https://github.com/billy-enrizky/baton/blob/efc077bfd8d6324f00f652c9ede55d255eaf297a/src/handoff.rs#L107-L155)
- Basis: structural
- Confidence: medium
- Caveats: Endpoint/profile configuration is a real capability change. The claim concerns the absence of an evidenced outside-and-then closure.

### Absence scope

- Surfaces inspected: Provider readiness, external catalog merge, profile switching and role configuration, handoff and source-side verification matrix.
- Plausible first-party paths checked: Provider availability sensing followed by switching, source-side compatibility probes followed by role changes, and model availability changes feeding prospective adoption.
- Why no material first-party path remains: Catalogs offer availability and profiles select operator-supplied settings. The matrix is adjacent development evidence. No installed path evaluates an adaptation option and returns an adopted future operating change from that evidence.

## S5 — Policy and identity

- State: —
- Function: No supplied runtime adjudication of ultimate workspace identity or policy was established.
- Disturbance / variety regulated: An installation may face a disputed enduring purpose or operating mandate.
- Decisive decision or feedback right: No first-party route carries a matter at that level to a deciding authority and returns the resolved policy to the workspace.
- Decision owner: No S5 decision owner established within the assessed workspace.
- Supporting / enforcement mechanisms: Role configuration, human permission modes, project trust and host grant ceilings with audit.
- Closure path: Day-to-day tool and host access is granted, constrained, or revoked and the authority rules govern later requests.
- Boundary reachability: The installed host exposes grant management and verification. Project setup and roles use resolved configuration.
- Why this is / is not agent-owned: Operators actually own access, but the inspected grant and approval routes adjudicate access and current actions rather than an enduring workspace purpose or policy dispute.
- Evidence: [README.md](https://github.com/billy-enrizky/baton/blob/efc077bfd8d6324f00f652c9ede55d255eaf297a/README.md#L565-L573), [README.md](https://github.com/billy-enrizky/baton/blob/efc077bfd8d6324f00f652c9ede55d255eaf297a/README.md#L993-L1006), [README.md](https://github.com/billy-enrizky/baton/blob/efc077bfd8d6324f00f652c9ede55d255eaf297a/README.md#L1026-L1046), [src/grants.rs](https://github.com/billy-enrizky/baton/blob/efc077bfd8d6324f00f652c9ede55d255eaf297a/src/grants.rs#L153-L198), [src/grants.rs](https://github.com/billy-enrizky/baton/blob/efc077bfd8d6324f00f652c9ede55d255eaf297a/src/grants.rs#L284-L355), [setup.md](https://github.com/billy-enrizky/baton/blob/efc077bfd8d6324f00f652c9ede55d255eaf297a/setup.md#L204-L208)
- Basis: structural
- Confidence: medium
- Caveats: An operator may exercise authority outside the tool. Source governance and external repository acceptance are outside the undertaking.

### Absence scope

- Surfaces inspected: Roles, permissions, project trust, host pairing and grant lifecycle, and local approval/runtime controls.
- Plausible first-party paths checked: Host grant renewal/revocation, project trust responses and role updates as possible authority-return paths.
- Why no material first-party path remains: These routes enforce access, scope and configured policy and expose human decisions under those terms. No ultimate-policy case or identity adjudication path is present in the inspected distribution.

## Recursion

The local undertaking contains independent worker sessions and a decision-bearing reviewer. External provider and remote repository governance remain environmental.

## Variety and escalation

Native messages and tool outcomes, worker questions, dependency failures, branch conflicts and reviewer verdicts become distinguishable states. The operator can act on the run report where authority is reserved.

## Evidence gaps

Pinned static source only. No live provider session, custom account/gateway, worktree integration test or external GitHub action from Baton was performed.
