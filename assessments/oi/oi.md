---
harness_id: oi
project_name: oi
repository: https://github.com/egoist/oi
review_ref: f83520fe499c3ff72426077d8b0fac04fd9e5f72
reviewed_at: 2026-12-08
assessment_changed_at: 2026-12-08
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: A
autonomy_s3: A(P)
autonomy_s3_star: C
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
- Adjacent first-party surfaces excluded from ownership: Tests, simulated providers, release creation and example custom profiles. User plugins, MCP servers and providers are outside autonomous ownership where they supply separate code or decisions; the shipped stop-feedback constructor is credited as C, not a shipped audit actor.
- First-party operating / deployment modes considered: Interactive, one-shot, daemon/client, replay, reviewed tool mode, and foreground/background child agents including worktree isolation.
- Recursion level: One oi root coding session and its direct child commitments for S2/S3. Multiple unrelated server sessions share infrastructure.
- Reviewed revision: f83520fe499c3ff72426077d8b0fac04fd9e5f72
- Observation date: 2026-12-08
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The entry points share the kernel. The native Turn reconstructs model inputs from stored events, calls a selected model, dispatches tools and records feedback. Child scopes can use independent sessions and Git worktrees. The parent can continue during background child work and receive results in context. The terminal exposes current authoritative child statuses. Optional model review checks risky calls against a purpose-built safety prompt. Replay uses recorded observations, while the updater installs a configured verified release. [src/main.zig](https://github.com/egoist/oi/blob/f83520fe499c3ff72426077d8b0fac04fd9e5f72/src/main.zig) · [src/agent.zig](https://github.com/egoist/oi/blob/f83520fe499c3ff72426077d8b0fac04fd9e5f72/src/agent.zig) · [src/Turn.zig](https://github.com/egoist/oi/blob/f83520fe499c3ff72426077d8b0fac04fd9e5f72/src/Turn.zig) · [src/Turn.zig](https://github.com/egoist/oi/blob/f83520fe499c3ff72426077d8b0fac04fd9e5f72/src/Turn.zig) · [src/subagent.zig](https://github.com/egoist/oi/blob/f83520fe499c3ff72426077d8b0fac04fd9e5f72/src/subagent.zig) · [src/subagent.zig](https://github.com/egoist/oi/blob/f83520fe499c3ff72426077d8b0fac04fd9e5f72/src/subagent.zig) · [src/cli/repl.zig](https://github.com/egoist/oi/blob/f83520fe499c3ff72426077d8b0fac04fd9e5f72/src/cli/repl.zig) · [src/dispatch.zig](https://github.com/egoist/oi/blob/f83520fe499c3ff72426077d8b0fac04fd9e5f72/src/dispatch.zig) · [src/replay.zig](https://github.com/egoist/oi/blob/f83520fe499c3ff72426077d8b0fac04fd9e5f72/src/replay.zig) · [src/cli/update.zig](https://github.com/egoist/oi/blob/f83520fe499c3ff72426077d8b0fac04fd9e5f72/src/cli/update.zig)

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
- Evidence: [src/main.zig](https://github.com/egoist/oi/blob/f83520fe499c3ff72426077d8b0fac04fd9e5f72/src/main.zig) · [src/agent.zig](https://github.com/egoist/oi/blob/f83520fe499c3ff72426077d8b0fac04fd9e5f72/src/agent.zig) · [src/Turn.zig](https://github.com/egoist/oi/blob/f83520fe499c3ff72426077d8b0fac04fd9e5f72/src/Turn.zig) · [src/Turn.zig](https://github.com/egoist/oi/blob/f83520fe499c3ff72426077d8b0fac04fd9e5f72/src/Turn.zig) · [src/Turn.zig](https://github.com/egoist/oi/blob/f83520fe499c3ff72426077d8b0fac04fd9e5f72/src/Turn.zig) · [src/Turn.zig](https://github.com/egoist/oi/blob/f83520fe499c3ff72426077d8b0fac04fd9e5f72/src/Turn.zig)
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
- Evidence: [src/subagent.zig](https://github.com/egoist/oi/blob/f83520fe499c3ff72426077d8b0fac04fd9e5f72/src/subagent.zig) · [src/subagent.zig](https://github.com/egoist/oi/blob/f83520fe499c3ff72426077d8b0fac04fd9e5f72/src/subagent.zig) · [src/subagent.zig](https://github.com/egoist/oi/blob/f83520fe499c3ff72426077d8b0fac04fd9e5f72/src/subagent.zig) · [src/subagent.zig](https://github.com/egoist/oi/blob/f83520fe499c3ff72426077d8b0fac04fd9e5f72/src/subagent.zig) · [src/subagent.zig](https://github.com/egoist/oi/blob/f83520fe499c3ff72426077d8b0fac04fd9e5f72/src/subagent.zig) · [src/subagent.zig](https://github.com/egoist/oi/blob/f83520fe499c3ff72426077d8b0fac04fd9e5f72/src/subagent.zig)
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
- Evidence: [src/subagent.zig](https://github.com/egoist/oi/blob/f83520fe499c3ff72426077d8b0fac04fd9e5f72/src/subagent.zig) · [src/subagent.zig](https://github.com/egoist/oi/blob/f83520fe499c3ff72426077d8b0fac04fd9e5f72/src/subagent.zig) · [src/subagent.zig](https://github.com/egoist/oi/blob/f83520fe499c3ff72426077d8b0fac04fd9e5f72/src/subagent.zig) · [src/subagent.zig](https://github.com/egoist/oi/blob/f83520fe499c3ff72426077d8b0fac04fd9e5f72/src/subagent.zig) · [src/agent.zig](https://github.com/egoist/oi/blob/f83520fe499c3ff72426077d8b0fac04fd9e5f72/src/agent.zig) · [src/agent.zig](https://github.com/egoist/oi/blob/f83520fe499c3ff72426077d8b0fac04fd9e5f72/src/agent.zig) · [src/cli/repl.zig](https://github.com/egoist/oi/blob/f83520fe499c3ff72426077d8b0fac04fd9e5f72/src/cli/repl.zig) · [src/cli/repl.zig](https://github.com/egoist/oi/blob/f83520fe499c3ff72426077d8b0fac04fd9e5f72/src/cli/repl.zig)
- Basis: Structural, from source pinned to the reviewed revision.
- Confidence: High within the declared source boundary.
- Caveats: Source inspection only. Live provider behavior was outside the observation.
- Boundary reachability: The first-party agent tool exposes steering and stop on background commitments, and background completions re-enter the running or idle root. Interactive oi supplies a distinct operator roster and stop control. Each mode is scoped to the direct commitments of one root session.
- Whole-system current view: For a root's bounded child cohort the model receives launch acknowledgements, usage-bearing completions and intervention results. Live background identifiers are preserved through compaction. The operator has a direct roster with current queued/running/done state for the same scope.
- Current-control decision scope: The model can revise a live child's task or stop its commitment. The operator can stop an individual commitment or the entire root's child cohort according to current status.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Root model | A child result or a change in current commitments | Update the selected child's instructions at its next step, or stop it and receive its partial report | [src/subagent.zig](https://github.com/egoist/oi/blob/f83520fe499c3ff72426077d8b0fac04fd9e5f72/src/subagent.zig) · [src/subagent.zig](https://github.com/egoist/oi/blob/f83520fe499c3ff72426077d8b0fac04fd9e5f72/src/subagent.zig) |
| Parent (`P`) | Interactive session operator | Roster shows outstanding current work needing intervention | Operator selects one or all live children to stop, and kernel cancels the chosen scopes | [src/cli/repl.zig](https://github.com/egoist/oi/blob/f83520fe499c3ff72426077d8b0fac04fd9e5f72/src/cli/repl.zig) · [src/cli/repl.zig](https://github.com/egoist/oi/blob/f83520fe499c3ff72426077d8b0fac04fd9e5f72/src/cli/repl.zig) |

## S3* — Complementary audit

- State: C
- Function: Challenge a root session's completion claim using independently acquired artifact evidence.
- Disturbance / variety regulated: A root reports completion even when files or command results contradict the claim.
- Decisive decision or feedback right: Independent verdict on the completion claim and return of discrepancies to the root before it ends.
- Decision owner: Developer-composed stop-hook auditor; the native explore model makes the substantive judgment when composed with an explicit audit task.
- Supporting / enforcement mechanisms: The stop hook receives the final claim, session and agent identity; plugin spawn starts a fresh scoped child, with built-in read-only explore, optional JSON output schema and bounded usage. The stop response supports continue rather than ordinary report-only delivery.
- Closure path: At end_turn the native Turn waits for the stop hook; a composed plugin invokes a fresh explore child to inspect workspace artifacts and interpret the claim. A discrepancy returned as continue is appended as stop-hook context and the same root executes its next model step.
- Boundary reachability: Standard plugin API and native stop lifecycle in the running kernel; subagents and plugin must be enabled. This is a concrete completion-specific corrective feedback seam, not just arbitrary hook programmability.
- Why this is / is not agent-owned: Without the custom audit task and verdict-to-continue mapping there is no autonomous completion audit; the generic explore profile and pre-tool permission reviewer alone are insufficient. C credits the shipped composition path, not the external plugin as a built-in actor.
- Evidence: [src/Turn.zig](https://github.com/egoist/oi/blob/f83520fe499c3ff72426077d8b0fac04fd9e5f72/src/Turn.zig#L510-L536) · [src/Turn.zig](https://github.com/egoist/oi/blob/f83520fe499c3ff72426077d8b0fac04fd9e5f72/src/Turn.zig#L621-L654) · [src/hooks.zig](https://github.com/egoist/oi/blob/f83520fe499c3ff72426077d8b0fac04fd9e5f72/src/hooks.zig#L1-L24) · [src/subagent.zig](https://github.com/egoist/oi/blob/f83520fe499c3ff72426077d8b0fac04fd9e5f72/src/subagent.zig#L588-L651) · [src/subagent.zig](https://github.com/egoist/oi/blob/f83520fe499c3ff72426077d8b0fac04fd9e5f72/src/subagent.zig#L671-L755) · [src/subagent.zig](https://github.com/egoist/oi/blob/f83520fe499c3ff72426077d8b0fac04fd9e5f72/src/subagent.zig#L476-L505) · [docs/plugins.md](https://github.com/egoist/oi/blob/f83520fe499c3ff72426077d8b0fac04fd9e5f72/docs/plugins.md#L105-L124) · [docs/subagents.md](https://github.com/egoist/oi/blob/f83520fe499c3ff72426077d8b0fac04fd9e5f72/docs/subagents.md#L1-L66)
- Basis: Structural source trace at the new review ref and comparison with the historical source. Maintainer feedback is corroboration, not grade authority.
- Confidence: Medium-high.
- Caveats: A plugin must handle recursion, invalid or failed reports, cancellation and exhausted budgets; the native schema instruction is not a guarantee of semantic validity. The stop continuation is bounded and is not a mandatory fail-closed audit. Owner reported a mock-provider test in the original Issue; no live or mock reproduction performed in this review.
- Claim being audited: Root completion report.
- Ordinary reporting path: Root final text and recorded tool outcomes.
- Complementary access path: Fresh explore child reads actual workspace artifacts with its own restricted tools.
- Independence boundary: Separate fresh session, read-only scope and explicit independent audit mandate; same model family possible.
- Who acts on findings: Composed hook maps discrepancy to continue; the native Turn appends feedback and invokes the root model again.

## S4 — Outside-and-then intelligence

- State: —
- Function: Generate options for prospective changes in operating capability.
- Disturbance / variety regulated: Future changing models, tools, dependencies and work demands.
- Decisive decision or feedback right: No first-party environmental interpretation and adaptation selection.
- Decision owner: No qualifying owner established.
- Supporting / enforcement mechanisms: Latest-release self-update, provider catalogue, extension points and replay comparisons.
- Closure path: The updater checks and installs a verified newer package selected by release ordering. Replay reports divergences between supplied variants.
- Why this is / is not agent-owned: Automatic version freshness implements a predetermined rule. Plugins could add a capability decision, but the native routes do not establish one.
- Evidence: [src/cli/update.zig](https://github.com/egoist/oi/blob/f83520fe499c3ff72426077d8b0fac04fd9e5f72/src/cli/update.zig) · [src/cli/update.zig](https://github.com/egoist/oi/blob/f83520fe499c3ff72426077d8b0fac04fd9e5f72/src/cli/update.zig) · [src/replay.zig](https://github.com/egoist/oi/blob/f83520fe499c3ff72426077d8b0fac04fd9e5f72/src/replay.zig) · [src/replay.zig](https://github.com/egoist/oi/blob/f83520fe499c3ff72426077d8b0fac04fd9e5f72/src/replay.zig) · [src/agent.zig](https://github.com/egoist/oi/blob/f83520fe499c3ff72426077d8b0fac04fd9e5f72/src/agent.zig)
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
- Evidence: [src/gate.zig](https://github.com/egoist/oi/blob/f83520fe499c3ff72426077d8b0fac04fd9e5f72/src/gate.zig) · [src/dispatch.zig](https://github.com/egoist/oi/blob/f83520fe499c3ff72426077d8b0fac04fd9e5f72/src/dispatch.zig) · [src/dispatch.zig](https://github.com/egoist/oi/blob/f83520fe499c3ff72426077d8b0fac04fd9e5f72/src/dispatch.zig) · [src/Kernel.zig](https://github.com/egoist/oi/blob/f83520fe499c3ff72426077d8b0fac04fd9e5f72/src/Kernel.zig) · [src/config.zig](https://github.com/egoist/oi/blob/f83520fe499c3ff72426077d8b0fac04fd9e5f72/src/config.zig)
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

The findings are source-backed. Live provider, reviewed shell, multi-agent Git workspace and daemon interactions were not executed in this assessment; no independent secondary semantic review is claimed. Historical comparison: [old stop loop](https://github.com/egoist/oi/blob/8dd4c80ab72cb823a6ee20a2d3e446b970303ba8/src/Turn.zig#L448-L477), [old spawn API](https://github.com/egoist/oi/blob/8dd4c80ab72cb823a6ee20a2d3e446b970303ba8/docs/plugins.md), and [old read-only profiles](https://github.com/egoist/oi/blob/8dd4c80ab72cb823a6ee20a2d3e446b970303ba8/docs/subagents.md) already expose the relevant constructor. The S3* correction is principally stronger evidence of same-ref composability, not attributed to post-review development. [Owner feedback](https://github.com/egoist/oi/issues/8#issuecomment-7319315786) reports a mock test; not independently reproduced. The current ref retains these routes. All six ownership functions were checked within the existing root/direct-child boundary; no separate new mode inferred from the web UI.
