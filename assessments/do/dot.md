---
harness_id: dot
project_name: Dot
repository: https://github.com/BasaltIsBetter/dot
review_ref: 443c6af5619aa59b799803e0f75501d4d8db9617
reviewed_at: 2026-11-30
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: A
autonomy_s3: P
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---

# Dot

## Review boundary

- System in focus: Dot's macOS/Linux desktop application and its supported local tool modes. The coordination and operator control witnesses are at the desktop-window boundary.
- Purpose and identity: Operate local coding sessions collaboratively under the window operator's constraints.
- Relevant environment: Project folders, Anthropic Messages API or installed Claude Code, local tools and optional dot-agents sidecar.
- Standard-distribution boundary: Installed desktop window, model/API exchange, local tool runner, session registry, live permission controls and archive. Inspect optional container entry points without attributing Claude Code's own loop to Dot.
- Credited operating / distribution surfaces: Desktop sessions, local tool calls, neighbour registry and control surfaces. The container sidecar contributes provisioning and transport only.
- Adjacent first-party surfaces excluded from ownership: Tests, release workflow, compaction benchmarks and developer infrastructure. Claude Code and its container processes provide external execution where used.
- First-party operating / deployment modes considered: Native Messages API, Claude Code desktop adapter, optional dot-agents daemonless terminal/MCP mode.
- Recursion level: One Dot desktop window with independently tasked session loops sharing project files.
- Reviewed revision: 443c6af5619aa59b799803e0f75501d4d8db9617
- Observation date: 2026-11-30
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Each desktop session has a separate ClaudeChat, local toolbox and member in one window-wide Neighbourhood. Messages API mode streams model replies, runs Dot's tools and appends results to model history. The Claude Code adapter delegates execution to the installed CLI while supplying Dot context and optional MCP connections. The file trace registry records observed reads and writes across sessions. The window renders live session states and controls aggregate permission mode and individual session lifetime. The sidecar launches described per-project containers. [crates/dot/src/main.rs:80](https://github.com/BasaltIsBetter/dot/blob/443c6af5619aa59b799803e0f75501d4d8db9617/crates/dot/src/main.rs#L80) · [crates/dot-model/src/chat.rs:185](https://github.com/BasaltIsBetter/dot/blob/443c6af5619aa59b799803e0f75501d4d8db9617/crates/dot-model/src/chat.rs#L185) · [crates/dot-model/src/messages/mod.rs:110](https://github.com/BasaltIsBetter/dot/blob/443c6af5619aa59b799803e0f75501d4d8db9617/crates/dot-model/src/messages/mod.rs#L110) · [crates/dot-model/src/messages/tools.rs:87](https://github.com/BasaltIsBetter/dot/blob/443c6af5619aa59b799803e0f75501d4d8db9617/crates/dot-model/src/messages/tools.rs#L87) · [crates/dot-session/src/neighbours/traces.rs:56](https://github.com/BasaltIsBetter/dot/blob/443c6af5619aa59b799803e0f75501d4d8db9617/crates/dot-session/src/neighbours/traces.rs#L56) · [crates/dot-desktop/src/sessions/mod.rs:166](https://github.com/BasaltIsBetter/dot/blob/443c6af5619aa59b799803e0f75501d4d8db9617/crates/dot-desktop/src/sessions/mod.rs#L166) · [crates/dot-container/src/fleet/mod.rs:107](https://github.com/BasaltIsBetter/dot/blob/443c6af5619aa59b799803e0f75501d4d8db9617/crates/dot-container/src/fleet/mod.rs#L107)

## Operational model

User requests start separate session operations. In native API mode the model chooses local file actions and completion. Sessions facing changed shared files receive conflict feedback and can independently revise work or negotiate. The window operator can manage active work and change constraints across all open sessions.

## S1 — Operations

- State: A
- Function: Carry out coding requests in a selected project.
- Disturbance / variety regulated: Task structure, changing workspace and tool outcomes.
- Decisive decision or feedback right: Choose local operations and final response.
- Decision owner: Model agent in Dot's native Messages API mode.
- Supporting / enforcement mechanisms: Streaming client, native dispatch, tool executor, context and approval machinery.
- Closure path: Model tool requests are run locally and the results re-enter model history until the model finishes the turn.
- Why this is / is not agent-owned: Replacing the model while retaining the tools leaves no owner choosing coding actions. The separate Claude Code adapter is a different execution path.
- Evidence: [crates/dot/src/main.rs:83](https://github.com/BasaltIsBetter/dot/blob/443c6af5619aa59b799803e0f75501d4d8db9617/crates/dot/src/main.rs#L83) · [crates/dot-model/src/chat.rs:185](https://github.com/BasaltIsBetter/dot/blob/443c6af5619aa59b799803e0f75501d4d8db9617/crates/dot-model/src/chat.rs#L185) · [crates/dot-model/src/messages/mod.rs:132](https://github.com/BasaltIsBetter/dot/blob/443c6af5619aa59b799803e0f75501d4d8db9617/crates/dot-model/src/messages/mod.rs#L132) · [crates/dot-model/src/messages/tools.rs:115](https://github.com/BasaltIsBetter/dot/blob/443c6af5619aa59b799803e0f75501d4d8db9617/crates/dot-model/src/messages/tools.rs#L115)
- Basis: Structural, from source pinned to the reviewed revision.
- Confidence: High within the declared source boundary.
- Caveats: Source inspection only. Live provider behavior was outside the observation.
- Boundary reachability: The desktop factory binds a LocalToolbox and ClaudeChat to each session. An API credential selects the built-in Messages API loop.

## S2 — Coordination

- State: A
- Function: Dampen stale-write conflicts between coding sessions sharing project files.
- Disturbance / variety regulated: A peer can write a file after the current agent last observed it, making a pending edit stale.
- Decisive decision or feedback right: Decide how to revise or defer edits and what changes or handoff to negotiate with peers.
- Decision owner: Each participating Dot agent makes the local mutual-adjustment decision. The file guard is deterministic.
- Supporting / enforcement mechanisms: One window registry, canonical paths, read/write traces, edit rejection, same-project briefing and purpose-specific session mailbox.
- Closure path: Write detection returns a stale-file tool failure into the model loop. The model can re-read and adjust or send a coordination instruction. The receiving session receives that message in its own next reply context.
- Why this is / is not agent-owned: Removing the models preserves deterministic edit rejection but removes discretionary choice of revised edit, file avoidance, or negotiated handoff.
- Evidence: [crates/dot/src/main.rs:80](https://github.com/BasaltIsBetter/dot/blob/443c6af5619aa59b799803e0f75501d4d8db9617/crates/dot/src/main.rs#L80) · [crates/dot-session/src/neighbours/traces.rs:56](https://github.com/BasaltIsBetter/dot/blob/443c6af5619aa59b799803e0f75501d4d8db9617/crates/dot-session/src/neighbours/traces.rs#L56) · [crates/dot-model/src/neighbours/sightings.rs:23](https://github.com/BasaltIsBetter/dot/blob/443c6af5619aa59b799803e0f75501d4d8db9617/crates/dot-model/src/neighbours/sightings.rs#L23) · [crates/dot-model/src/messages/tools.rs:95](https://github.com/BasaltIsBetter/dot/blob/443c6af5619aa59b799803e0f75501d4d8db9617/crates/dot-model/src/messages/tools.rs#L95) · [crates/dot-model/src/messages/mod.rs:148](https://github.com/BasaltIsBetter/dot/blob/443c6af5619aa59b799803e0f75501d4d8db9617/crates/dot-model/src/messages/mod.rs#L148) · [crates/dot-model/src/neighbours/server.rs:10](https://github.com/BasaltIsBetter/dot/blob/443c6af5619aa59b799803e0f75501d4d8db9617/crates/dot-model/src/neighbours/server.rs#L10) · [crates/dot-model/src/neighbours/mod.rs:37](https://github.com/BasaltIsBetter/dot/blob/443c6af5619aa59b799803e0f75501d4d8db9617/crates/dot-model/src/neighbours/mod.rs#L37)
- Basis: Structural, from source pinned to the reviewed revision.
- Confidence: High within the declared source boundary.
- Caveats: Source inspection only. Live provider behavior was outside the observation.
- Boundary reachability: All sessions created by the standard desktop factory share the registry. The native API loop exposes the messaging tool and calls the clash gate on native edits. This witness is scoped to Dot-observed tools and sessions.
- Distinct S1 units: Independently prompted Dot coding sessions sharing a folder and workspace state.
- Inter-S1 disturbance: A file mutation by another session makes a pending create, replace or insert stale relative to this session's own last read or write.
- Attenuating coordination relation: Detect peer writes, reject stale edits, brief on peer activity, and expose a model-directed coordination message path.
- Feedback into subsequent S1 behaviour: Tool failures enter model history for re-reading/replanning. Peer messages reach the recipient's next reply context.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The runtime combines a checked shared-file contention condition with edit feedback and a tool explicitly scoped to coordinating shared-file work. It does not provide a universal lock for shell or external edits.

## S3 — Inside-and-now control

- State: P
- Function: Regulate current work and tool constraints across the window's operating units.
- Disturbance / variety regulated: Concurrent in-flight sessions can consume capacity or continue under an unsuitable common permission posture.
- Decisive decision or feedback right: Select which existing work to stop and choose the current shared tool authorization mode.
- Decision owner: The desktop operator, who owns the window's session and permission decisions.
- Supporting / enforcement mechanisms: Session rail, activity state and throughput, close/cancellation path and all-session policy propagation.
- Closure path: The operator reads named current session states, can close a selected session and switch permissions for all open sessions. Every session's live Asker consults the returned Policy mode for subsequent calls.
- Why this is / is not agent-owned: Removing the operator preserves displays and the previous rules. The runtime has no actor deciding new window-wide constraints or which in-flight session to terminate.
- Evidence: [crates/dot-desktop/src/sessions/card.rs:49](https://github.com/BasaltIsBetter/dot/blob/443c6af5619aa59b799803e0f75501d4d8db9617/crates/dot-desktop/src/sessions/card.rs#L49) · [crates/dot-desktop/src/sessions/mod.rs:166](https://github.com/BasaltIsBetter/dot/blob/443c6af5619aa59b799803e0f75501d4d8db9617/crates/dot-desktop/src/sessions/mod.rs#L166) · [crates/dot-desktop/src/sessions/mod.rs:189](https://github.com/BasaltIsBetter/dot/blob/443c6af5619aa59b799803e0f75501d4d8db9617/crates/dot-desktop/src/sessions/mod.rs#L189) · [crates/dot-desktop/src/sessions/mod.rs:237](https://github.com/BasaltIsBetter/dot/blob/443c6af5619aa59b799803e0f75501d4d8db9617/crates/dot-desktop/src/sessions/mod.rs#L237) · [crates/dot-desktop/src/app/settings.rs:214](https://github.com/BasaltIsBetter/dot/blob/443c6af5619aa59b799803e0f75501d4d8db9617/crates/dot-desktop/src/app/settings.rs#L214) · [crates/dot-desktop/src/reply/asking.rs:43](https://github.com/BasaltIsBetter/dot/blob/443c6af5619aa59b799803e0f75501d4d8db9617/crates/dot-desktop/src/reply/asking.rs#L43) · [crates/dot-desktop/src/reply/asking.rs:68](https://github.com/BasaltIsBetter/dot/blob/443c6af5619aa59b799803e0f75501d4d8db9617/crates/dot-desktop/src/reply/asking.rs#L68)
- Basis: Structural, from source pinned to the reviewed revision.
- Confidence: High within the declared source boundary.
- Caveats: Source inspection only. Live provider behavior was outside the observation.
- Boundary reachability: The default desktop application builds the current session cards, binds close actions and applies a changed permission setting to all opened sessions.
- Whole-system current view: The session rail constructs cards for all open window sessions with writing, paused, unread, or idle state and per-session response throughput where available.
- Current-control decision scope: The legitimate window operator can end selected current commitments and change the shared tool authorization for the current population of sessions. The returned setting reaches their live permission machinery. This does not include standalone external containers.

## S3* — Complementary audit

- State: —
- Function: Independently audit operational claims and return a finding for control.
- Disturbance / variety regulated: A local edit or response may fail to meet the requested result.
- Decisive decision or feedback right: No shipped complementary audit judgment and return.
- Decision owner: No qualifying owner established.
- Supporting / enforcement mechanisms: File version viewer, transcript/archive, and optional separately described container agent.
- Closure path: A user or model can ask a described agent to look at a project; the answer returns as ordinary task output.
- Why this is / is not agent-owned: A reviewer name or read-only workspace provides an opportunity for independent access without a supplied audit decision/return loop.
- Evidence: [README.md:54](https://github.com/BasaltIsBetter/dot/blob/443c6af5619aa59b799803e0f75501d4d8db9617/README.md#L54) · [crates/dot-container/src/mcp/mod.rs:176](https://github.com/BasaltIsBetter/dot/blob/443c6af5619aa59b799803e0f75501d4d8db9617/crates/dot-container/src/mcp/mod.rs#L176) · [crates/dot-container/src/fleet/mod.rs:146](https://github.com/BasaltIsBetter/dot/blob/443c6af5619aa59b799803e0f75501d4d8db9617/crates/dot-container/src/fleet/mod.rs#L146) · [crates/dot-model/src/chat.rs:239](https://github.com/BasaltIsBetter/dot/blob/443c6af5619aa59b799803e0f75501d4d8db9617/crates/dot-model/src/chat.rs#L239)
- Basis: Structural, from source pinned to the reviewed revision.
- Confidence: High within the declared source boundary.
- Caveats: Source inspection only. Live provider behavior was outside the observation.

### Absence scope

- Surfaces inspected: Transcript recall, optional container access and generic call replies.
- Plausible first-party paths checked: Code review as a delegated task, history viewing and workspace traces.
- Why no material first-party path remains: The first-party distribution does not assign a complementary audit mandate or feed that call's disposition back into current control.

## S4 — Outside-and-then intelligence

- State: —
- Function: Anticipate external change and update sustained capability.
- Disturbance / variety regulated: Future model costs, ecosystem or work changes.
- Decisive decision or feedback right: No prospective adaptation decision loop.
- Decision owner: No qualifying owner established.
- Supporting / enforcement mechanisms: Summary/compaction rules, selectable model and runtime tuning.
- Closure path: Current context is compacted or new settings are applied at user direction.
- Why this is / is not agent-owned: The savings calculation and model switches address active operation without generating and returning a future-oriented capability option.
- Evidence: [crates/dot-model/src/chat.rs:102](https://github.com/BasaltIsBetter/dot/blob/443c6af5619aa59b799803e0f75501d4d8db9617/crates/dot-model/src/chat.rs#L102) · [crates/dot-model/src/claude_code/summary/mod.rs:17](https://github.com/BasaltIsBetter/dot/blob/443c6af5619aa59b799803e0f75501d4d8db9617/crates/dot-model/src/claude_code/summary/mod.rs#L17) · [crates/dot-desktop/src/app/settings.rs:214](https://github.com/BasaltIsBetter/dot/blob/443c6af5619aa59b799803e0f75501d4d8db9617/crates/dot-desktop/src/app/settings.rs#L214)
- Basis: Structural, from source pinned to the reviewed revision.
- Confidence: High within the declared source boundary.
- Caveats: Source inspection only. Live provider behavior was outside the observation.

### Absence scope

- Surfaces inspected: Compaction, tuning and provider selection.
- Plausible first-party paths checked: Cost-aware shortening, switching models and native instructions.
- Why no material first-party path remains: No path senses an external prospective change and returns an adoption decision into maintained capability.

## S5 — Policy and identity

- State: —
- Function: Resolve an identity or ultimate-policy matter.
- Disturbance / variety regulated: Competing risk posture or purpose at the window boundary.
- Decisive decision or feedback right: No supplied identity decision workflow.
- Decision owner: No qualifying owner established.
- Supporting / enforcement mechanisms: Permission modes, project instructions and sidecar descriptions.
- Closure path: Runtime uses operator-set constraints and the separate configuration of optional workers.
- Why this is / is not agent-owned: Window tool authorization is current-control scope. It supplies no binding process for balancing ultimate purpose and adaptation.
- Evidence: [crates/dot-desktop/src/app/settings.rs:214](https://github.com/BasaltIsBetter/dot/blob/443c6af5619aa59b799803e0f75501d4d8db9617/crates/dot-desktop/src/app/settings.rs#L214) · [crates/dot-api/src/tool/permission.rs:75](https://github.com/BasaltIsBetter/dot/blob/443c6af5619aa59b799803e0f75501d4d8db9617/crates/dot-api/src/tool/permission.rs#L75) · [crates/dot-model/src/chat.rs:130](https://github.com/BasaltIsBetter/dot/blob/443c6af5619aa59b799803e0f75501d4d8db9617/crates/dot-model/src/chat.rs#L130) · [crates/dot-container/src/fleet/mod.rs:107](https://github.com/BasaltIsBetter/dot/blob/443c6af5619aa59b799803e0f75501d4d8db9617/crates/dot-container/src/fleet/mod.rs#L107)
- Basis: Structural, from source pinned to the reviewed revision.
- Confidence: High within the declared source boundary.
- Caveats: Source inspection only. Live provider behavior was outside the observation.

### Absence scope

- Surfaces inspected: Permission settings, instructions and container specifications.
- Plausible first-party paths checked: Runtime constraints, operator decision over work, and profile provisioning.
- Why no material first-party path remains: The application offers no surfaced identity/policy issue and authoritative returned resolution.

## Recursion

The window is the assessed coordination and control recursion. API-mode coding sessions are distinct operational units. Optional external Claude Code processes and container workers have their own execution loop, with Dot supplying routing and runtime constraints.

## Variety and escalation

Local models react to tool and workspace changes. The conflict channel handles observed collisions. The operator sees current session activity and can intervene through the window controls.

## Evidence gaps

Pinned source walks establish reachability. The application was not built or run against live model providers or an external Claude Code/container fleet. File-change coverage is limited to the observed paths described above.
