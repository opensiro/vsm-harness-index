---
harness_id: sarto
project_name: Sarto
repository: https://github.com/Rladmsrl/Sarto
review_ref: 1962d517eca920f77d198db9a9eabf1b7b9d6312
reviewed_at: 2026-11-29
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: —
autonomy_s3: A(P)
autonomy_s3_star: A
autonomy_s4: —
autonomy_s5: P
---

# Sarto

## Review boundary

- System in focus: One Sarto workspace's user-started native session and the Sarto sessions it directly manages through the shipped host.
- Purpose and identity: Deliver user-directed project work and supported inter-session delegation and review.
- Relevant environment: Sarto workbench/daemon, a developer workspace and eligible installed coding agent providers.
- Standard-distribution boundary: Sarto's shipped workbench, host, first-party MCP and guide, session state, worktree and settings services, and packaged adapters.
- Credited operating / distribution surfaces: Supported native sessions with injected Sarto tools, agent-started child sessions and result delivery, owner steering, and protected settings.
- Adjacent first-party surfaces excluded from ownership: External agent internals, the development fake agent, product CI and the adjacent optional game.
- First-party operating / deployment modes considered: Standard local workbench session with supported MCP injection, read-only independent review, and native operator controls.
- Recursion level: One user-started project session and its directly started sessions.
- Reviewed revision: 1962d517eca920f77d198db9a9eabf1b7b9d6312
- Observation date: 2026-11-29
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Sarto hosts native coding agents and exposes first-party sessions, workspace and lifecycle tools through its MCP service. It injects first-party operating instructions. A running agent can start a new Sarto project session, receive its turn-end notification, read its results and send a follow-up. Session state, operator interactions and policy changes are owned by the host rather than the external provider.

## Operational model

The user chooses the goal and eligible provider. The main model can choose the operation to delegate and how to respond to the child result using Sarto's built-in loop. The external worker runs its own coding actions subject to the selected mode. The Sarto host tracks and delivers native session effects.

## S1 — Operations

- State: A
- Function: Deliver project work through a packaged managed session and follow-up loop.
- Disturbance / variety regulated: Task requirements, asynchronous child completion and different eligible agents.
- Decisive decision or feedback right: Choose the child action, execution assignment and response to its returned result.
- Decision owner: Main user-started agent acting through Sarto's injected tool surface.
- Supporting / enforcement mechanisms: Native agent adapters, session host, scoped tools, automatic report queue and persisted history.
- Closure path: A tool starts the bounded child with an agent-authored goal. Its completion wakes the parent, which can read results and act on them.
- Boundary reachability: The host injects first-party tools and instructions into supported standard sessions and wires start, result and follow-up functions.
- Why this is / is not agent-owned: The model selects the operation and uses the observation. The installed provider executes model turns and the host supplies the Sarto-specific outcome loop.
- Evidence: [src/agent-host/host.ts](https://github.com/Rladmsrl/Sarto/blob/1962d517eca920f77d198db9a9eabf1b7b9d6312/src/agent-host/host.ts#L766-L791), [src/agent-host/host.ts](https://github.com/Rladmsrl/Sarto/blob/1962d517eca920f77d198db9a9eabf1b7b9d6312/src/agent-host/host.ts#L964-L1009), [src/agent-host/session-tools.ts](https://github.com/Rladmsrl/Sarto/blob/1962d517eca920f77d198db9a9eabf1b7b9d6312/src/agent-host/session-tools.ts#L1111-L1163), [src/agent-host/sessions.ts](https://github.com/Rladmsrl/Sarto/blob/1962d517eca920f77d198db9a9eabf1b7b9d6312/src/agent-host/sessions.ts#L10661-L10697), [src/agent-host/sessions.ts](https://github.com/Rladmsrl/Sarto/blob/1962d517eca920f77d198db9a9eabf1b7b9d6312/src/agent-host/sessions.ts#L10735-L10778).
- Basis: structural
- Confidence: high
- Caveats: External agent model and coding engine internals are outside the claimed first-party ownership path.

## S2 — Coordination

- State: —
- Function: Attenuate interference between autonomous project sessions.
- Disturbance / variety regulated: Parallel agents may conflict over shared files or mismatched deliverables.
- Decisive decision or feedback right: Decide how to resolve a detected cross-session conflict and change both units' work.
- Decision owner: No function-specific owner established.
- Supporting / enforcement mechanisms: User-selected worktrees, per-session queues, caps and directed messages.
- Closure path: Follow-ups reach the selected session. Worktree isolation is set during operator session creation and fork.
- Boundary reachability: These services are present across the standard workbench and supported sessions.
- Why this is / is not agent-owned: The reviewed model-managed start path inherits the project and does not select a worktree or expose a cross-session conflict contract.
- Evidence: [README.md](https://github.com/Rladmsrl/Sarto/blob/1962d517eca920f77d198db9a9eabf1b7b9d6312/README.md#L48-L54), [src/agent-host/session-tools.ts](https://github.com/Rladmsrl/Sarto/blob/1962d517eca920f77d198db9a9eabf1b7b9d6312/src/agent-host/session-tools.ts#L485-L508), [src/agent-host/sessions.ts](https://github.com/Rladmsrl/Sarto/blob/1962d517eca920f77d198db9a9eabf1b7b9d6312/src/agent-host/sessions.ts#L10661-L10696), [src/agent-host/host.ts](https://github.com/Rladmsrl/Sarto/blob/1962d517eca920f77d198db9a9eabf1b7b9d6312/src/agent-host/host.ts#L2790-L2808), [src/agent-host/guide/topics.ts](https://github.com/Rladmsrl/Sarto/blob/1962d517eca920f77d198db9a9eabf1b7b9d6312/src/agent-host/guide/topics.ts#L60-L72).
- Basis: structural
- Confidence: medium
- Caveats: Static source review.

### Absence scope

- Surfaces inspected: Agent start arguments, native setup/fork, session caps, worktrees, reporting and directed follow-up.
- Plausible first-party paths checked: Whether conflicting actions in shared files trigger a reciprocal scope or handoff decision.
- Why no material first-party path remains: The model path starts or redirects assignments. The worktree path isolates operator-selected sessions, without a packaged agent decision loop over shared project conflicts.

## S3 — Inside-and-now control

- State: A(P)
- Function: Control active commitments across the main session and its directly managed children.
- Disturbance / variety regulated: A delegated child may be heading off scope, blocked or waiting while the main commitment has changed.
- Decisive decision or feedback right: Choose to redirect current work or intervene before a future normal tool turn.
- Decision owner: Main agent for sessions it started, and workspace operator through live session control.
- Supporting / enforcement mechanisms: Scoped session inventory and completion notices, status readback, queueing and provider-specific steering.
- Closure path: The main model can send an immediate correction, which steers or interrupts the active child and rearranges its next input. The operator can apply its own steering or stop and resume through the workbench.
- Boundary reachability: The mode uses built-in host session tools and owner controls in the same install.
- Why this is / is not agent-owned: The parent agent decides whether and when to redirect. The operator has a separately available current-control path.
- Evidence: [src/agent-host/session-tools.ts](https://github.com/Rladmsrl/Sarto/blob/1962d517eca920f77d198db9a9eabf1b7b9d6312/src/agent-host/session-tools.ts#L440-L465), [src/agent-host/session-tools.ts](https://github.com/Rladmsrl/Sarto/blob/1962d517eca920f77d198db9a9eabf1b7b9d6312/src/agent-host/session-tools.ts#L1212-L1242), [src/agent-host/sessions.ts](https://github.com/Rladmsrl/Sarto/blob/1962d517eca920f77d198db9a9eabf1b7b9d6312/src/agent-host/sessions.ts#L10703-L10734), [src/agent-host/sessions.ts](https://github.com/Rladmsrl/Sarto/blob/1962d517eca920f77d198db9a9eabf1b7b9d6312/src/agent-host/sessions.ts#L10735-L10778), [src/agent-host/host.ts](https://github.com/Rladmsrl/Sarto/blob/1962d517eca920f77d198db9a9eabf1b7b9d6312/src/agent-host/host.ts#L2790-L2824), [src/agent-host/guide/topics.ts](https://github.com/Rladmsrl/Sarto/blob/1962d517eca920f77d198db9a9eabf1b7b9d6312/src/agent-host/guide/topics.ts#L60-L72).
- Basis: structural
- Confidence: high
- Caveats: The model path is bounded to directly started sessions. Some transports queue an urgent input when direct steering is unavailable.
- Whole-system current view: The root session can see the project and its spawned work via session status, run-end notices, current history and replies. The user can inspect the same host sessions and queues.
- Current-control decision scope: Choose continuing, steering or interrupting live delegated work and its queued commitments.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Agent in the root Sarto session | A managed child needs an urgent course correction | The model specifies redirection and the host steers, interrupts or prioritizes the follow-up. | [src/agent-host/session-tools.ts](https://github.com/Rladmsrl/Sarto/blob/1962d517eca920f77d198db9a9eabf1b7b9d6312/src/agent-host/session-tools.ts#L1212-L1242), [src/agent-host/sessions.ts](https://github.com/Rladmsrl/Sarto/blob/1962d517eca920f77d198db9a9eabf1b7b9d6312/src/agent-host/sessions.ts#L10703-L10734) |
| Parent (`P`) | Local workspace operator | The visible queue or active work requires changing | Owner steering, stop or resume changes the current host session queue and operation. | [src/agent-host/host.ts](https://github.com/Rladmsrl/Sarto/blob/1962d517eca920f77d198db9a9eabf1b7b9d6312/src/agent-host/host.ts#L2790-L2824), [src/agent-host/guide/topics.ts](https://github.com/Rladmsrl/Sarto/blob/1962d517eca920f77d198db9a9eabf1b7b9d6312/src/agent-host/guide/topics.ts#L32-L44) |

## S3* — Complementary audit

- State: A
- Function: Independently inspect a project change after its ordinary coding report.
- Disturbance / variety regulated: An agent's result may omit a defect or mischaracterize the workspace.
- Decisive decision or feedback right: Assess the identified files or commit in a different eligible read-only agent session and return independent findings.
- Decision owner: The separately launched reviewer agent. The root agent consumes its findings.
- Supporting / enforcement mechanisms: First-party review instructions and tool discovery, separate session state, read-only mode selection and result delivery.
- Closure path: The order names the product and checking purpose. The reviewer inspects it and returns findings. The completion notice wakes the starter and its session tools retrieve the result for follow-up.
- Boundary reachability: The bundled guide prescribes a separate read-only session for review; the supported host provides the required session and readback operations.
- Why this is / is not agent-owned: The reviewer owns the substance of the finding. User consent for initiating an additional session may govern spending.
- Evidence: [src/agent-host/guide/topics.ts](https://github.com/Rladmsrl/Sarto/blob/1962d517eca920f77d198db9a9eabf1b7b9d6312/src/agent-host/guide/topics.ts#L32-L56), [src/agent-host/session-tools.ts](https://github.com/Rladmsrl/Sarto/blob/1962d517eca920f77d198db9a9eabf1b7b9d6312/src/agent-host/session-tools.ts#L1111-L1163), [src/agent-host/sessions.ts](https://github.com/Rladmsrl/Sarto/blob/1962d517eca920f77d198db9a9eabf1b7b9d6312/src/agent-host/sessions.ts#L10661-L10696), [src/agent-host/sessions.ts](https://github.com/Rladmsrl/Sarto/blob/1962d517eca920f77d198db9a9eabf1b7b9d6312/src/agent-host/sessions.ts#L10735-L10778), [src/agent-host/guide/guide.ts](https://github.com/Rladmsrl/Sarto/blob/1962d517eca920f77d198db9a9eabf1b7b9d6312/src/agent-host/guide/guide.ts#L143-L149).
- Basis: structural
- Confidence: medium
- Caveats: This finding is scoped to a different eligible agent with access to the reviewed product. The host returns observations and does not enforce final acceptance.
- Claim being audited: An identified workspace change satisfies its intended behavior and has no issues detected within the review scope.
- Ordinary reporting path: The producing agent's normal turn and summary.
- Complementary access path: A distinct read-only session receives file or revision references and inspects the underlying product independently.
- Independence boundary: The review session starts a separate conversation and can use another native agent without the producing conversation.
- Who acts on findings: The calling model reads the separate review result and can change subsequent work.

## S4 — Outside-and-then intelligence

- State: —
- Function: Adapt workspace capability prospectively to outside changes.
- Disturbance / variety regulated: A future workload or external provider change may require a capability change.
- Decisive decision or feedback right: Assess outside developments, choose a future operating adaptation and return it into the host.
- Decision owner: No function-specific owner established.
- Supporting / enforcement mechanisms: Global/project memories, adapter update checks, installed skills and settings.
- Closure path: Memories and installed settings feed later sessions. Update checks find eligible newer software.
- Boundary reachability: These memory and package operations are first-party features.
- Why this is / is not agent-owned: The review found persistent context and version maintenance without a shipped prospective capability appraisal path.
- Evidence: [src/agent-host/memory/tools.ts](https://github.com/Rladmsrl/Sarto/blob/1962d517eca920f77d198db9a9eabf1b7b9d6312/src/agent-host/memory/tools.ts#L111-L165), [src/agent-host/memory/service.ts](https://github.com/Rladmsrl/Sarto/blob/1962d517eca920f77d198db9a9eabf1b7b9d6312/src/agent-host/memory/service.ts#L589-L603), [src/agent-host/agent-updates.ts](https://github.com/Rladmsrl/Sarto/blob/1962d517eca920f77d198db9a9eabf1b7b9d6312/src/agent-host/agent-updates.ts#L225-L246), [src/agent-host/host.ts](https://github.com/Rladmsrl/Sarto/blob/1962d517eca920f77d198db9a9eabf1b7b9d6312/src/agent-host/host.ts#L1770-L1800).
- Basis: structural
- Confidence: medium
- Caveats: Static source review.

### Absence scope

- Surfaces inspected: Memory storage and approval, version updating, and marketplace skill propagation.
- Plausible first-party paths checked: Whether outside evidence is assessed against future operating needs to generate and decide an adaptation option.
- Why no material first-party path remains: Memories record reusable context, package checking compares versions and installed capabilities follow available configuration. A prospective capability appraisal and decision loop was not established.

## S5 — Policy and identity

- State: P
- Function: Decide standing host authority governing what sessions and devices may do.
- Disturbance / variety regulated: A proposed persistent change may alter the installation's authorized operating boundary.
- Decisive decision or feedback right: Approve or reject a change to owner-reserved host policy such as access mode or which host capabilities an agent may receive.
- Decision owner: The authenticated local owner, whose explicit decision is required for policy-sensitive settings.
- Supporting / enforcement mechanisms: First-party settings catalog, visible confirmation card, decision handlers, persistent host state and session adapters.
- Closure path: The agent presents the requested change and current setting to the owner. The host applies an accepted decision and future sessions are governed by the selected access policy.
- Boundary reachability: The supported host supplies the settings tool, returns decisions and updates session settings.
- Why this is / is not agent-owned: Even Full access does not confer the applicable standing policy choice on the agent.
- Evidence: [src/agent-host/guide/topics.ts](https://github.com/Rladmsrl/Sarto/blob/1962d517eca920f77d198db9a9eabf1b7b9d6312/src/agent-host/guide/topics.ts#L215-L235), [src/agent-host/settings/tools.ts](https://github.com/Rladmsrl/Sarto/blob/1962d517eca920f77d198db9a9eabf1b7b9d6312/src/agent-host/settings/tools.ts#L685-L755), [src/agent-host/host.ts](https://github.com/Rladmsrl/Sarto/blob/1962d517eca920f77d198db9a9eabf1b7b9d6312/src/agent-host/host.ts#L580-L607), [src/agent-host/host.ts](https://github.com/Rladmsrl/Sarto/blob/1962d517eca920f77d198db9a9eabf1b7b9d6312/src/agent-host/host.ts#L1437-L1464), [src/agent-host/host.ts](https://github.com/Rladmsrl/Sarto/blob/1962d517eca920f77d198db9a9eabf1b7b9d6312/src/agent-host/host.ts#L1828-L1838).
- Basis: structural
- Confidence: medium
- Caveats: The claim concerns reserved settings that define continuing authority, with per-tool prompts treated as separate current permission decisions.
- Identity / ultimate-policy issue: Who may widen the installation's standing agent or device authority across later sessions.
- Ultimate authority in each claimed mode: The legitimate local owner, including when a running agent requests a policy change.
- Return-to-operation path: Owner confirmation applies the host settings patch; host listeners propagate changed session modes and capabilities to later operation.

## Distributed OSS parent arrangement

The owner is the local workspace/host authority. Maintainers and external native agent providers do not make the claimed local decisions.

## Self-hosted and non-human modes

The standard workbench supplies model-managed child sessions, directed follow-up, supported review modes and visible operator control. Standing authority changes follow the reserved local owner path.

## Recursion

The built-in child-start rule limits formation to one level. Separate child processes and visible threads establish distinct operations at the reviewed boundary.

## Variety and escalation

Mode clamping, concurrency and daily limits bound startup, and work-in-progress messages can be queued or steered. Distinct reports notify the request owner of completion or interruption.

## Evidence gaps

Static source and bundled guide review. No macOS workbench, provider session, browser or live review run was executed.
