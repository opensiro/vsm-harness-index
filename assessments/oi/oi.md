---
harness_id: oi
project_name: oi
repository: https://github.com/egoist/oi
review_ref: 8dd4c80ab72cb823a6ee20a2d3e446b970303ba8
reviewed_at: 2026-11-30
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: A
autonomy_s3: A(P)
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---

# oi

## Review boundary

- System in focus: The oi Zig kernel and first-party CLI/TUI, headless, local HTTP, ACP and library entry points. The coordination and current-control claims are scoped to one root session and its direct child commitments.
- Purpose and identity: Run and supervise model-driven coding work with native tools, event history and optional child agents.
- Relevant environment: Local project, model endpoints, user configuration, read/write permissions, optional Git and plugin/MCP dependencies.
- Standard-distribution boundary: The shipped kernel owns tool dispatch, event store, policy gates and child registry. External tools and user-authored extensions do not supply additional decisive owners.
- Credited operating / distribution surfaces: CLI and client adapters, native turn, tool dispatch, root and child scopes, Git isolation, interactive controls, event replay, policy review, updater.
- Adjacent first-party surfaces excluded from ownership: Tests, simulated providers, release creation and example custom profiles. User plugins, MCP servers and providers are outside ownership where they supply separate code or decisions.
- First-party operating / deployment modes considered: Interactive, one-shot, daemon/client, replay, reviewed tool mode, and foreground/background child agents including worktree isolation.
- Recursion level: One oi root coding session and its direct child commitments for S2/S3. Multiple unrelated server sessions share infrastructure.
- Reviewed revision: 8dd4c80ab72cb823a6ee20a2d3e446b970303ba8
- Observation date: 2026-11-30
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The entry points share the kernel. The native Turn reconstructs model inputs from stored events, calls a selected model, dispatches tools and records feedback. Child scopes can use independent sessions and Git worktrees. The parent can continue during background child work and receive results in context. The terminal exposes current authoritative child statuses. Optional model review checks risky calls against a purpose-built safety prompt. Replay uses recorded observations, while the updater installs a configured verified release. [src/main.zig:222](https://github.com/egoist/oi/blob/8dd4c80ab72cb823a6ee20a2d3e446b970303ba8/src/main.zig#L222) · [src/agent.zig:155](https://github.com/egoist/oi/blob/8dd4c80ab72cb823a6ee20a2d3e446b970303ba8/src/agent.zig#L155) · [src/Turn.zig:344](https://github.com/egoist/oi/blob/8dd4c80ab72cb823a6ee20a2d3e446b970303ba8/src/Turn.zig#L344) · [src/Turn.zig:443](https://github.com/egoist/oi/blob/8dd4c80ab72cb823a6ee20a2d3e446b970303ba8/src/Turn.zig#L443) · [src/subagent.zig:671](https://github.com/egoist/oi/blob/8dd4c80ab72cb823a6ee20a2d3e446b970303ba8/src/subagent.zig#L671) · [src/subagent.zig:905](https://github.com/egoist/oi/blob/8dd4c80ab72cb823a6ee20a2d3e446b970303ba8/src/subagent.zig#L905) · [src/cli/repl.zig:415](https://github.com/egoist/oi/blob/8dd4c80ab72cb823a6ee20a2d3e446b970303ba8/src/cli/repl.zig#L415) · [src/dispatch.zig:273](https://github.com/egoist/oi/blob/8dd4c80ab72cb823a6ee20a2d3e446b970303ba8/src/dispatch.zig#L273) · [src/replay.zig:136](https://github.com/egoist/oi/blob/8dd4c80ab72cb823a6ee20a2d3e446b970303ba8/src/replay.zig#L136) · [src/cli/update.zig:238](https://github.com/egoist/oi/blob/8dd4c80ab72cb823a6ee20a2d3e446b970303ba8/src/cli/update.zig#L238)

## Operational model

The root model translates tasks into code actions and can commission children that select and execute their own actions. It can separate writer workspaces and later revise live commitments. Interactive operators can directly intervene in their own child workloads through the terminal management surface.

## S1 — Operations

- State: A
- Function: Carry out coding work over a project using the shipped model/tool loop.
- Disturbance / variety regulated: Changing code, user goals, tool failures and provider results.
- Decisive decision or feedback right: Choose tool operations and when to finish.
- Decision owner: The model in the oi Turn. Started children use their own model turns.
- Supporting / enforcement mechanisms: Kernel, persistent session events, tool dispatcher, guards and configured model transport.
- Closure path: The Turn builds messages, calls the model, dispatches requested tools, records tool results and supplies their observations in subsequent steps.
- Why this is / is not agent-owned: The kernel would still offer tools without the model, while the substantive choices and completion decision would be absent.
- Evidence: [src/main.zig:222](https://github.com/egoist/oi/blob/8dd4c80ab72cb823a6ee20a2d3e446b970303ba8/src/main.zig#L222) · [src/agent.zig:155](https://github.com/egoist/oi/blob/8dd4c80ab72cb823a6ee20a2d3e446b970303ba8/src/agent.zig#L155) · [src/Turn.zig:344](https://github.com/egoist/oi/blob/8dd4c80ab72cb823a6ee20a2d3e446b970303ba8/src/Turn.zig#L344) · [src/Turn.zig:381](https://github.com/egoist/oi/blob/8dd4c80ab72cb823a6ee20a2d3e446b970303ba8/src/Turn.zig#L381) · [src/Turn.zig:443](https://github.com/egoist/oi/blob/8dd4c80ab72cb823a6ee20a2d3e446b970303ba8/src/Turn.zig#L443) · [src/Turn.zig:506](https://github.com/egoist/oi/blob/8dd4c80ab72cb823a6ee20a2d3e446b970303ba8/src/Turn.zig#L506)
- Basis: Structural, from source pinned to the reviewed revision.
- Confidence: High within the declared source boundary.
- Caveats: Source inspection only. Live provider behavior was outside the observation.
- Boundary reachability: The native CLI and client adapters use the same first-party Turn and tool dispatch. Standard model credentials and project access supply inputs.

## S2 — Coordination

- State: A
- Function: Prevent parallel coding units from interfering through overlapping writes.
- Disturbance / variety regulated: Multiple independently acting children given write work in one checkout can race or overwrite each other's edits.
- Decisive decision or feedback right: Choose the parallel work partition and whether a child must operate in a separate checkout.
- Decision owner: The root model calls the first-party agent tool and selects task boundaries and isolation.
- Supporting / enforcement mechanisms: Model-facing interference warning, separate Git worktree and child write roots, report with commits and diff stat.
- Closure path: The root sets disjoint files or worktree isolation. The kernel establishes the chosen child scope before execution or returns a failure to the parent. The completed worktree summary gives the parent a basis to choose subsequent integration and follow-up.
- Why this is / is not agent-owned: Automatic worktree provisioning enforces the selected topology. With defaults unchanged, the model still owns which child starts, its task scope and whether to isolate it.
- Evidence: [src/subagent.zig:389](https://github.com/egoist/oi/blob/8dd4c80ab72cb823a6ee20a2d3e446b970303ba8/src/subagent.zig#L389) · [src/subagent.zig:623](https://github.com/egoist/oi/blob/8dd4c80ab72cb823a6ee20a2d3e446b970303ba8/src/subagent.zig#L623) · [src/subagent.zig:671](https://github.com/egoist/oi/blob/8dd4c80ab72cb823a6ee20a2d3e446b970303ba8/src/subagent.zig#L671) · [src/subagent.zig:736](https://github.com/egoist/oi/blob/8dd4c80ab72cb823a6ee20a2d3e446b970303ba8/src/subagent.zig#L736) · [src/subagent.zig:490](https://github.com/egoist/oi/blob/8dd4c80ab72cb823a6ee20a2d3e446b970303ba8/src/subagent.zig#L490) · [src/subagent.zig:1011](https://github.com/egoist/oi/blob/8dd4c80ab72cb823a6ee20a2d3e446b970303ba8/src/subagent.zig#L1011)
- Basis: Structural, from source pinned to the reviewed revision.
- Confidence: High within the declared source boundary.
- Caveats: Source inspection only. Live provider behavior was outside the observation.
- Boundary reachability: The shipped default-enabled agent tool exposes the first-party worktree and feedback path when the project is a Git checkout. The mode is scoped to parallel children from one root.
- Distinct S1 units: Separate tool-using child scopes that independently decide how to accomplish their assigned coding work.
- Inter-S1 disturbance: Write-capable concurrent children sharing one checkout can touch the same work and invalidate each other's edits.
- Attenuating coordination relation: The root partitions task paths or selects a dedicated worktree. The kernel enforces the selected directory, returns errors on setup failure and reports resulting changes.
- Feedback into subsequent S1 behaviour: Separation changes where the child operates. Setup failures and completed worktree summaries go back to the supervising agent for its subsequent decisions.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The exposed isolation decision is explicitly tied to the parallel-writer conflict and changes the child's writable project boundary.

## S3 — Inside-and-now control

- State: A(P)
- Function: Regulate the live direct-child commitments of one root session.
- Disturbance / variety regulated: A background child may finish, stall or become irrelevant while other children and the root continue.
- Decisive decision or feedback right: Decide which active child to redirect, continue or cancel as the team's commitments change.
- Decision owner: The root model in autonomous supervision and the legitimate terminal operator in the separate parent-control path.
- Supporting / enforcement mechanisms: Child identifiers and statuses, background reports, steering events, cancellation and completion settlement.
- Closure path: In the agent mode, start receipts and later reports enter root context. The root can update or stop a known commitment. The child receives steering at its next step or cancellation and sends a report. In the operator path, the live roster informs selection of an individual or all-child stop, and the same child cancellation/report path closes it.
- Why this is / is not agent-owned: Registry, quotas and runtime loops do not choose which commitment to change. The respective model or operator supplies that discretion.
- Evidence: [src/subagent.zig:826](https://github.com/egoist/oi/blob/8dd4c80ab72cb823a6ee20a2d3e446b970303ba8/src/subagent.zig#L826) · [src/subagent.zig:837](https://github.com/egoist/oi/blob/8dd4c80ab72cb823a6ee20a2d3e446b970303ba8/src/subagent.zig#L837) · [src/subagent.zig:905](https://github.com/egoist/oi/blob/8dd4c80ab72cb823a6ee20a2d3e446b970303ba8/src/subagent.zig#L905) · [src/subagent.zig:944](https://github.com/egoist/oi/blob/8dd4c80ab72cb823a6ee20a2d3e446b970303ba8/src/subagent.zig#L944) · [src/agent.zig:311](https://github.com/egoist/oi/blob/8dd4c80ab72cb823a6ee20a2d3e446b970303ba8/src/agent.zig#L311) · [src/agent.zig:442](https://github.com/egoist/oi/blob/8dd4c80ab72cb823a6ee20a2d3e446b970303ba8/src/agent.zig#L442) · [src/cli/repl.zig:415](https://github.com/egoist/oi/blob/8dd4c80ab72cb823a6ee20a2d3e446b970303ba8/src/cli/repl.zig#L415) · [src/cli/repl.zig:446](https://github.com/egoist/oi/blob/8dd4c80ab72cb823a6ee20a2d3e446b970303ba8/src/cli/repl.zig#L446)
- Basis: Structural, from source pinned to the reviewed revision.
- Confidence: High within the declared source boundary.
- Caveats: Source inspection only. Live provider behavior was outside the observation.
- Boundary reachability: The first-party agent tool exposes steering and stop on background commitments, and background completions re-enter the running or idle root. Interactive oi supplies a distinct operator roster and stop control. Each mode is scoped to the direct commitments of one root session.
- Whole-system current view: For a root's bounded child cohort the model receives launch acknowledgements, usage-bearing completions and intervention results. Live background identifiers are preserved through compaction. The operator has a direct roster with current queued/running/done state for the same scope.
- Current-control decision scope: The model can revise a live child's task or stop its commitment. The operator can stop an individual commitment or the entire root's child cohort according to current status.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Root model | A child result or a change in current commitments | Update the selected child's instructions at its next step, or stop it and receive its partial report | [src/subagent.zig:837](https://github.com/egoist/oi/blob/8dd4c80ab72cb823a6ee20a2d3e446b970303ba8/src/subagent.zig#L837) · [src/subagent.zig:905](https://github.com/egoist/oi/blob/8dd4c80ab72cb823a6ee20a2d3e446b970303ba8/src/subagent.zig#L905) |
| Parent (`P`) | Interactive session operator | Roster shows outstanding current work needing intervention | Operator selects one or all live children to stop, and kernel cancels the chosen scopes | [src/cli/repl.zig:415](https://github.com/egoist/oi/blob/8dd4c80ab72cb823a6ee20a2d3e446b970303ba8/src/cli/repl.zig#L415) · [src/cli/repl.zig:446](https://github.com/egoist/oi/blob/8dd4c80ab72cb823a6ee20a2d3e446b970303ba8/src/cli/repl.zig#L446) |

## S3* — Complementary audit

- State: —
- Function: Complement current control by independently auditing operational outcomes.
- Disturbance / variety regulated: A reported result might diverge from project reality.
- Decisive decision or feedback right: No qualifying complementary operational-claim audit is supplied.
- Decision owner: No qualifying owner established.
- Supporting / enforcement mechanisms: Auto tool-call reviewer, fresh read-only exploration, session log, rewind and replay.
- Closure path: Auto mode judges the upcoming tool call against permission policy and allows, blocks or escalates it. Generic child reports and replay diagnostics return through ordinary paths.
- Why this is / is not agent-owned: The separate model review uses recorded request context and is a normal pre-action decision for the protected calls. The shipped explorer is a general search unit. The outcome-review profile example requires the user to compose the audit.
- Evidence: [src/reviewer.zig:58](https://github.com/egoist/oi/blob/8dd4c80ab72cb823a6ee20a2d3e446b970303ba8/src/reviewer.zig#L58) · [src/reviewer.zig:242](https://github.com/egoist/oi/blob/8dd4c80ab72cb823a6ee20a2d3e446b970303ba8/src/reviewer.zig#L242) · [src/dispatch.zig:293](https://github.com/egoist/oi/blob/8dd4c80ab72cb823a6ee20a2d3e446b970303ba8/src/dispatch.zig#L293) · [src/subagent.zig:70](https://github.com/egoist/oi/blob/8dd4c80ab72cb823a6ee20a2d3e446b970303ba8/src/subagent.zig#L70) · [docs/subagents.md:33](https://github.com/egoist/oi/blob/8dd4c80ab72cb823a6ee20a2d3e446b970303ba8/docs/subagents.md#L33) · [src/replay.zig:136](https://github.com/egoist/oi/blob/8dd4c80ab72cb823a6ee20a2d3e446b970303ba8/src/replay.zig#L136)
- Basis: Structural, from source pinned to the reviewed revision.
- Confidence: High within the declared source boundary.
- Caveats: Source inspection only. Live provider behavior was outside the observation.

### Absence scope

- Surfaces inspected: Auto reviewer input, disposition, read-only profile, plugin replay and session log.
- Plausible first-party paths checked: Permission-policy checks, direct artifact review by a caller-configured child and replay of prior results.
- Why no material first-party path remains: No packaged alternate outcome observation combines with a specifically supplied independent audit mandate and feedback to operational control.

## S4 — Outside-and-then intelligence

- State: —
- Function: Generate options for prospective changes in operating capability.
- Disturbance / variety regulated: Future changing models, tools, dependencies and work demands.
- Decisive decision or feedback right: No first-party environmental interpretation and adaptation selection.
- Decision owner: No qualifying owner established.
- Supporting / enforcement mechanisms: Latest-release self-update, provider catalogue, extension points and replay comparisons.
- Closure path: The updater checks and installs a verified newer package selected by release ordering. Replay reports divergences between supplied variants.
- Why this is / is not agent-owned: Automatic version freshness implements a predetermined rule. Plugins could add a capability decision, but the native routes do not establish one.
- Evidence: [src/cli/update.zig:102](https://github.com/egoist/oi/blob/8dd4c80ab72cb823a6ee20a2d3e446b970303ba8/src/cli/update.zig#L102) · [src/cli/update.zig:238](https://github.com/egoist/oi/blob/8dd4c80ab72cb823a6ee20a2d3e446b970303ba8/src/cli/update.zig#L238) · [src/replay.zig:158](https://github.com/egoist/oi/blob/8dd4c80ab72cb823a6ee20a2d3e446b970303ba8/src/replay.zig#L158) · [src/replay.zig:217](https://github.com/egoist/oi/blob/8dd4c80ab72cb823a6ee20a2d3e446b970303ba8/src/replay.zig#L217) · [src/agent.zig:436](https://github.com/egoist/oi/blob/8dd4c80ab72cb823a6ee20a2d3e446b970303ba8/src/agent.zig#L436)
- Basis: Structural, from source pinned to the reviewed revision.
- Confidence: High within the declared source boundary.
- Caveats: Source inspection only. Live provider behavior was outside the observation.

### Absence scope

- Surfaces inspected: Binary update, provider settings, plugins, context compaction and replay comparisons.
- Plausible first-party paths checked: Environmental signal via release metadata and proactive maintenance of the installed release.
- Why no material first-party path remains: The available sources do not develop alternate future responses and return a selected prospective change into maintained capability.

## S5 — Policy and identity

- State: —
- Function: Resolve identity and ultimate policy.
- Disturbance / variety regulated: Disagreement over the system's fundamental risk or purpose boundaries.
- Decisive decision or feedback right: No surfaced identity issue and authoritative returned resolution.
- Decision owner: No qualifying owner established.
- Supporting / enforcement mechanisms: Rule files, permission modes, runtime review and operator overrides.
- Closure path: Rule chains constrain calls and individual approvals can change the treatment of similar actions.
- Why this is / is not agent-owned: The review/escalation route governs whether a pending operation is permitted. It does not adjudicate system purpose or identity.
- Evidence: [src/gate.zig:50](https://github.com/egoist/oi/blob/8dd4c80ab72cb823a6ee20a2d3e446b970303ba8/src/gate.zig#L50) · [src/dispatch.zig:293](https://github.com/egoist/oi/blob/8dd4c80ab72cb823a6ee20a2d3e446b970303ba8/src/dispatch.zig#L293) · [src/dispatch.zig:352](https://github.com/egoist/oi/blob/8dd4c80ab72cb823a6ee20a2d3e446b970303ba8/src/dispatch.zig#L352) · [src/Kernel.zig:713](https://github.com/egoist/oi/blob/8dd4c80ab72cb823a6ee20a2d3e446b970303ba8/src/Kernel.zig#L713) · [src/config.zig:83](https://github.com/egoist/oi/blob/8dd4c80ab72cb823a6ee20a2d3e446b970303ba8/src/config.zig#L83)
- Basis: Structural, from source pinned to the reviewed revision.
- Confidence: High within the declared source boundary.
- Caveats: Source inspection only. Live provider behavior was outside the observation.

### Absence scope

- Surfaces inspected: Configuration, caller scopes, prompt review, escalation and stored rules.
- Plausible first-party paths checked: Default risk posture, user overrides and persistent permission grants.
- Why no material first-party path remains: No qualifying identity-level decision path is bound back into operations.

## Recursion

One root and its directly managed cohort anchor S2 and S3. API server scheduling across unrelated root sessions is runtime machinery.

## Variety and escalation

Model feedback, worktree separation and permissions absorb task disturbances. The application surfaces approvals and failures, and returns child steering or cancellation outcomes.

## Evidence gaps

The findings are source-backed. Live provider, reviewed shell, multi-agent Git workspace and daemon interactions were not executed in this assessment.
