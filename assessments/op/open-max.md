---
harness_id: open-max
project_name: Open Max
repository: https://github.com/Max17190/open-max
review_ref: 8b303a426e88b1d7de57bf7f7c3956f2259baad1
reviewed_at: 2026-12-05
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: —
autonomy_s3: P
autonomy_s3_star: A
autonomy_s4: A
autonomy_s5: —
---

# Open Max

## Review boundary

- System in focus: One Open Max workspace task cell, including the interactive current-control path and optional headless second-look mode.
- Purpose and identity: Complete coding and investigation work by choosing tool actions against a local workspace.
- Relevant environment: Trusted local project and Git state, human operator, configured model endpoint and process tools.
- Standard-distribution boundary: Installed Rust core and CLI/TUI, including batch/headless/stdio entry points, project extension registry and second-look checker.
- Credited operating / distribution surfaces: Built-in model/tool loop, operator steering, first-party checker and project extension loading.
- Adjacent first-party surfaces excluded from ownership: External endpoint internals, Open Max development CI, benchmark evaluation, and standalone example runners as ownership sources.
- First-party operating / deployment modes considered: Interactive TUI, headless print and second look, stdio and isolated child entry points.
- Recursion level: One workspace task cell. The checker has a complementary remit within the cell.
- Reviewed revision: 8b303a426e88b1d7de57bf7f7c3956f2259baad1
- Observation date: 2026-12-05
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The Rust core starts a session-owned turn, dispatches validated tools, records observations and refreshes the project registry after relevant edits. The installed frontend supplies live steering, resumable sessions and an optional headless checker. [crates/core/src/agent.rs](https://github.com/Max17190/open-max/blob/8b303a426e88b1d7de57bf7f7c3956f2259baad1/crates/core/src/agent.rs#L60-L108), [crates/core/src/agent.rs](https://github.com/Max17190/open-max/blob/8b303a426e88b1d7de57bf7f7c3956f2259baad1/crates/core/src/agent.rs#L514-L575), [docs/design.md](https://github.com/Max17190/open-max/blob/8b303a426e88b1d7de57bf7f7c3956f2259baad1/docs/design.md#L7-L33), [crates/tui/src/check.rs](https://github.com/Max17190/open-max/blob/8b303a426e88b1d7de57bf7f7c3956f2259baad1/crates/tui/src/check.rs#L2418-L2473)

## Operational model

The worker model selects actions and responds to workspace observations. An operator can steer the current commitment in the TUI. The headless checker judges evidence from an isolated session context and feeds confirmed defects back to the worker. [docs/usage.md](https://github.com/Max17190/open-max/blob/8b303a426e88b1d7de57bf7f7c3956f2259baad1/docs/usage.md#L5-L32), [crates/core/src/agent.rs](https://github.com/Max17190/open-max/blob/8b303a426e88b1d7de57bf7f7c3956f2259baad1/crates/core/src/agent.rs#L111-L130), [crates/tui/src/check.rs](https://github.com/Max17190/open-max/blob/8b303a426e88b1d7de57bf7f7c3956f2259baad1/crates/tui/src/check.rs#L2546-L2604)

## S1 — Operations

- State: A
- Function: Carry out a coding or investigation assignment inside the selected workspace.
- Disturbance / variety regulated: Task-dependent source, tool results and errors.
- Decisive decision or feedback right: Select the next meaningful action, inspect its outcome and decide whether to continue.
- Decision owner: The session's worker model.
- Supporting / enforcement mechanisms: Trusted root, tool registry, native dispatch, history, model client and stop controls.
- Closure path: Tool responses enter the turn history and affect the next request or final answer.
- Boundary reachability: The normal installed CLI calls the same core turn path used by interactive sessions.
- Why this is / is not agent-owned: Removing model discretion leaves execution and persistence without a task-specific action selector.
- Evidence: [README.md](https://github.com/Max17190/open-max/blob/8b303a426e88b1d7de57bf7f7c3956f2259baad1/README.md#L22-L33), [crates/core/src/agent.rs](https://github.com/Max17190/open-max/blob/8b303a426e88b1d7de57bf7f7c3956f2259baad1/crates/core/src/agent.rs#L67-L78), [crates/core/src/agent.rs](https://github.com/Max17190/open-max/blob/8b303a426e88b1d7de57bf7f7c3956f2259baad1/crates/core/src/agent.rs#L514-L575)
- Basis: structural
- Confidence: high
- Caveats: A configured model endpoint is required for model-driven turns.

## S2 — Coordination

- State: —
- Function: No supplied inter-unit regulation is established in the assessed workspace cell.
- Disturbance / variety regulated: Separately launched children can encounter conflicting work intent or contend over shared project artifacts.
- Decisive decision or feedback right: No first-party selector of a shared inter-unit reconciliation decision was evidenced.
- Decision owner: No S2 decision owner established.
- Supporting / enforcement mechanisms: Session claims, read-tool batching, worktree isolation and read-only children.
- Closure path: Local guards constrain calls or isolate children. No inter-unit decision returns to participating workers.
- Boundary reachability: The installed child entry point supplies separate work, alongside the session and tool controls.
- Why this is / is not agent-owned: No agent is assigned the interference-specific coordinating right.
- Evidence: [docs/design.md](https://github.com/Max17190/open-max/blob/8b303a426e88b1d7de57bf7f7c3956f2259baad1/docs/design.md#L19-L33), [crates/core/src/agent.rs](https://github.com/Max17190/open-max/blob/8b303a426e88b1d7de57bf7f7c3956f2259baad1/crates/core/src/agent.rs#L60-L72), [docs/configuration.md](https://github.com/Max17190/open-max/blob/8b303a426e88b1d7de57bf7f7c3956f2259baad1/docs/configuration.md#L13-L31), [crates/tui/src/subagent.rs](https://github.com/Max17190/open-max/blob/8b303a426e88b1d7de57bf7f7c3956f2259baad1/crates/tui/src/subagent.rs#L39-L91)
- Basis: structural
- Confidence: medium
- Caveats: A downstream workflow could compose inter-unit arbitration from the CLI.

### Absence scope

- Surfaces inspected: Core session claim and tool-dispatch code, child launcher, execution and configuration docs.
- Plausible first-party paths checked: Same-session contention, parallel tool batches, child-in-worktree and isolated child modes.
- Why no material first-party path remains: The claim protects one turn identity, read batching regulates actions of a single worker, and worktrees isolate children. No in-scope cross-unit arbitration and reciprocal feedback route is supplied.

## S3 — Inside-and-now control

- State: P
- Function: Adjust the active workspace commitment after observing live execution and tool state.
- Disturbance / variety regulated: The present task priority or plan may diverge from observed edits, calls or approval needs.
- Decisive decision or feedback right: Decide whether the cell continues under revised instructions or stops its current commitment.
- Decision owner: The operator who owns the current workspace session.
- Supporting / enforcement mechanisms: Streaming transcript, diff and tool cards, steering queue and cancellation handling.
- Closure path: An accepted steering message enters the active history before another request. Cancellation terminates the current turn and the UI returns to the composer.
- Boundary reachability: Both decisions are accessible from the ordinary interactive key handling and consumed by the running core.
- Why this is / is not agent-owned: The session model performs the task. The supervising operator supplies the current intervention decision.
- Evidence: [README.md](https://github.com/Max17190/open-max/blob/8b303a426e88b1d7de57bf7f7c3956f2259baad1/README.md#L22-L33), [docs/usage.md](https://github.com/Max17190/open-max/blob/8b303a426e88b1d7de57bf7f7c3956f2259baad1/docs/usage.md#L5-L32), [crates/core/src/agent.rs](https://github.com/Max17190/open-max/blob/8b303a426e88b1d7de57bf7f7c3956f2259baad1/crates/core/src/agent.rs#L111-L130), [crates/core/src/agent.rs](https://github.com/Max17190/open-max/blob/8b303a426e88b1d7de57bf7f7c3956f2259baad1/crates/core/src/agent.rs#L505-L524)
- Basis: structural
- Confidence: medium
- Caveats: This claim is about the whole current task cell. A tool-level approval by itself gives no additional grade.

- Whole-system current view: Active cell transcript, ongoing tools, changes and current task state.
- Current-control decision scope: Stop or reprioritize the active cell commitment using the feedback surfaced in the TUI.

## S3* — Complementary audit

- State: A
- Function: Independently check the author’s completion against the actual edited workspace.
- Disturbance / variety regulated: A successful author return can leave defects in the patch.
- Decisive decision or feedback right: Select source-backed objections and commands that can witness whether the task holds.
- Decision owner: A separate checker model session, with runtime confirmation of proposed objections.
- Supporting / enforcement mechanisms: Workspace snapshot, stripped or fresh checker history, checker budget and permitted command replay.
- Closure path: Confirmed objections are returned to the author via a corrective turn. The runner rechecks the relevant commands after the hand-back.
- Boundary reachability: Interactive completion hooks are distinct. The installed one-prompt print interface explicitly selects the second-look route.
- Why this is / is not agent-owned: The runtime confirms whether proposed evidence reproduces. The checker chooses which claims to challenge and what evidence to seek.
- Evidence: [crates/tui/src/main.rs](https://github.com/Max17190/open-max/blob/8b303a426e88b1d7de57bf7f7c3956f2259baad1/crates/tui/src/main.rs#L74-L91), [crates/tui/src/check.rs](https://github.com/Max17190/open-max/blob/8b303a426e88b1d7de57bf7f7c3956f2259baad1/crates/tui/src/check.rs#L1775-L1796), [crates/tui/src/check.rs](https://github.com/Max17190/open-max/blob/8b303a426e88b1d7de57bf7f7c3956f2259baad1/crates/tui/src/check.rs#L2418-L2473), [crates/tui/src/check.rs](https://github.com/Max17190/open-max/blob/8b303a426e88b1d7de57bf7f7c3956f2259baad1/crates/tui/src/check.rs#L2546-L2628)
- Basis: structural
- Confidence: high
- Caveats: The checker can share the endpoint with the author. The documented mode can skip qualifying clean runs or stop without an audit if snapshot capture fails.

- Claim being audited: The author's successful turn satisfied the task with the resulting patch.
- Ordinary reporting path: Author's turn status, completion reply and own checks.
- Complementary access path: A separate checker session inspects actual touched files and patch, with independent runtime confirmation of proposed command evidence.
- Independence boundary: A fork retains only the prefix before the first assistant message or starts fresh. The author answer and reasoning are excluded from checker input.
- Who acts on findings: The runner returns confirmed findings to the author and rechecks the repair.

## S4 — Outside-and-then intelligence

- State: A
- Function: Expand the available project tool repertoire when the external workspace exposes a recurring capability gap.
- Disturbance / variety regulated: Future turns may need a workspace-specific operation that the standard tool repertoire cannot express directly.
- Decisive decision or feedback right: Choose a reusable extension for the observed gap and adopt it by creating the project tool manifest and executable implementation.
- Decision owner: The worker agent in a trusted, permitted workspace.
- Supporting / enforcement mechanisms: Project tool manifest, extension fingerprint and registry update, tool validation and execution policy.
- Closure path: An eligible edit causes the core to recapture extensions, refresh its live registry and emit the change receipt. The project file persists for later sessions.
- Boundary reachability: The normal loop explicitly refreshes its tool surface after edits, and the published runtime design documents agent-authored tools.
- Why this is / is not agent-owned: The model judges the repertoire gap and authors the option. The registry mechanically accepts valid inputs under the configured policy.
- Evidence: [README.md](https://github.com/Max17190/open-max/blob/8b303a426e88b1d7de57bf7f7c3956f2259baad1/README.md#L22-L33), [docs/design.md](https://github.com/Max17190/open-max/blob/8b303a426e88b1d7de57bf7f7c3956f2259baad1/docs/design.md#L9-L29), [docs/extending.md](https://github.com/Max17190/open-max/blob/8b303a426e88b1d7de57bf7f7c3956f2259baad1/docs/extending.md#L5-L20), [crates/core/src/agent.rs](https://github.com/Max17190/open-max/blob/8b303a426e88b1d7de57bf7f7c3956f2259baad1/crates/core/src/agent.rs#L545-L575), [crates/core/src/refreeze.rs](https://github.com/Max17190/open-max/blob/8b303a426e88b1d7de57bf7f7c3956f2259baad1/crates/core/src/refreeze.rs#L214-L230)
- Basis: structural
- Confidence: medium
- Caveats: The positive path is durable workspace-specific tool construction. Ordinary task scripting without adoption or an operator model switch alone does not witness this adaptation.

- External distinction: Workspace or external service exposes work that the current registry cannot readily perform.
- Future / prospective distinction: A registered project capability can handle subsequent occurrences in later iterations or sessions.
- Adaptation option generated: A named project tool manifest and implementation become reusable under the same runtime.
- Path back into current capability / S3: The registry reload makes the capability available for permitted dispatch and keeps its project files for subsequent runs.

## S5 — Policy and identity

- State: —
- Function: No supplied ultimate-purpose adjudication is established for the workspace task cell.
- Disturbance / variety regulated: The cell may encounter a disputed enduring purpose or operating identity.
- Decisive decision or feedback right: No first-party path was found that submits such a matter, adjudicates it and returns a binding ultimate-policy decision.
- Decision owner: No S5 decision owner established within the inspected loop.
- Supporting / enforcement mechanisms: Repository instructions, per-root trust and local permission modes hold operating constraints.
- Closure path: Policy mode updates constrain subsequent calls and serve current project execution.
- Boundary reachability: Trusted-root setup and live approvals are active constraints in the installed distribution.
- Why this is / is not agent-owned: A tool refusal or current permission selection can expose a human choice without assigning a process for adjudicating the cell’s enduring mandate.
- Evidence: [docs/configuration.md](https://github.com/Max17190/open-max/blob/8b303a426e88b1d7de57bf7f7c3956f2259baad1/docs/configuration.md#L73-L91), [docs/configuration.md](https://github.com/Max17190/open-max/blob/8b303a426e88b1d7de57bf7f7c3956f2259baad1/docs/configuration.md#L145-L160), [docs/usage.md](https://github.com/Max17190/open-max/blob/8b303a426e88b1d7de57bf7f7c3956f2259baad1/docs/usage.md#L20-L32), [crates/core/src/agent.rs](https://github.com/Max17190/open-max/blob/8b303a426e88b1d7de57bf7f7c3956f2259baad1/crates/core/src/agent.rs#L184-L207)
- Basis: structural
- Confidence: medium
- Caveats: The workspace operator owns its real trust choices. Repository maintainer governance is outside the task cell.

### Absence scope

- Surfaces inspected: Project trust and permission setup, TUI commands, runtime mode refresh and first-party scope documentation.
- Plausible first-party paths checked: Operator trust decisions, permission changes and project instructions as possible routes for an identity dispute.
- Why no material first-party path remains: These controls establish and enforce the terms of local project execution. The inspected flow has no first-party identity-level issue-to-authority decision return.

## Recursion

The foreground model loop closes a task. Optional subprocesses and the checker have narrower responsibilities. Repository maintainer governance and provider-internal organization remain external to the workspace cell.

## Variety and escalation

Model tool observations, project files and operator steering carry operational variety. Checker findings can trigger a repair turn. A denied or failed call remains visible through the ordinary control and tool channels.

## Evidence gaps

Static inspection of the pinned distribution only. No live model, checker or provider runs were performed. Mode-dependent paths require their configured trust, endpoint and permissions.
