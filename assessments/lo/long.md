---
harness_id: long
project_name: Long
repository: https://github.com/yululiangcmr222-del/long
review_ref: 9406e4d869358e10c9666ef7d21dbc8dd564bf9b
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

# Long

## Review boundary

- System in focus: Long's bundled localhost web server and desktop client with the first-party TypeScript agent packages.
- Purpose and identity: Carry out coding and information tasks in a user-selected local workspace.
- Relevant environment: Trusted local project, Node/Electron, and a configured OpenAI-compatible provider.
- Standard-distribution boundary: Shipped workspace agent, active-session manager, client controls, filesystem tools and conversation storage.
- Credited operating / distribution surfaces: Web chat and desktop runtime including model settings, run steering and uncertain-outcome recovery.
- Adjacent first-party surfaces excluded from ownership: Build workflows, release engineering, tests and demonstration-only mock behavior.
- First-party operating / deployment modes considered: Local browser or packaged desktop against the same engine, plus the packaged tool profiles.
- Recursion level: One user-governed coding session within the local service.
- Reviewed revision: 9406e4d869358e10c9666ef7d21dbc8dd564bf9b
- Observation date: 2026-11-30
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The host mounts the coding tool registry into an Agent and hands it to AgentRuntime. The run manager maintains live subscriptions and gates completion on persistence. The model sees tool results, operator steering, and a projected chat context that can be compacted while retaining original messages. [examples/chat-server.ts#L279][src-1] · [examples/chat-server.ts#L798][src-2] · [packages/agent-runtime/src/index.ts#L59][src-3] · [packages/agent-core/src/agent.ts#L217][src-4] · [examples/context-compaction.ts#L33][src-5] · [desktop/main.mjs][src-6]

## Operational model

The runtime owns isolation and bookkeeping. The coding agent owns tool choices and result reporting. The session operator can decide whether a precisely identified uncertain run is safe to unblock and can steer or halt current work.

## S1 — Operations

- State: A
- Function: Advance the selected coding task through workspace actions and observations.
- Disturbance / variety regulated: Source state, action failures, and incomplete task information.
- Decisive decision or feedback right: Choose tool calls, next steps and the terminal task response.
- Decision owner: The model agent running through Long's native loop.
- Supporting / enforcement mechanisms: Provider stream assembly, tool schema and executor, and session persistence.
- Closure path: Each tool result enters conversation state and is used in the next model turn.
- Why this is / is not agent-owned: Tool registry and runtime do not select the substantive actions; the model makes that choice.
- Evidence: [packages/agent-core/src/agent.ts#L217][src-4] · [packages/agent-core/src/agent.ts#L398][src-7] · [examples/chat-server.ts#L798][src-2] · [packages/agent-runtime/src/index.ts#L59][src-3]
- Basis: Structural, from the pinned first-party source.
- Confidence: High for the bounded source claim.
- Caveats: Source inspection. Live provider behavior was outside this review.
- Boundary reachability: The shipped web/desktop entry point creates an Agent with standard coding tools and an agent-runtime handle.

## S2 — Coordination

- State: —
- Function: Regulate inter-agent conflict across operational sessions.
- Disturbance / variety regulated: Separate sessions may have overlapping workspaces.
- Decisive decision or feedback right: No qualifying function-specific decision is shipped in the reviewed mode.
- Decision owner: No qualifying decision owner identified at this boundary.
- Supporting / enforcement mechanisms: Per-session run identifiers, write barriers and tool-call serialization rules.
- Closure path: Each run records its own state. The dispatcher returns results to its originating agent.
- Why this is / is not agent-owned: Parallel reads and writes paced inside one agent's turn are internal operations.
- Evidence: [packages/agent-runtime/src/index.ts#L25][src-8] · [packages/agent-runtime/src/index.ts#L59][src-3] · [packages/agent-core/src/agent.ts#L414][src-9] · [examples/chat-server.ts#L798][src-2]
- Basis: Structural, from the pinned first-party source.
- Confidence: High for the bounded source claim.
- Caveats: Source inspection. Live provider behavior was outside this review.

### Absence scope

- Surfaces inspected: Run manager, session admission and read-only parallel dispatch.
- Plausible first-party paths checked: Simultaneous requests for one session and different sessions over the same workspace.
- Why no material first-party path remains: Admission and persistence are keyed to the session. There is no shared-work conflict decision and returned adjustment between different session agents.

## S3 — Inside-and-now control

- State: P
- Function: Control whether a currently blocked coding commitment can resume after an unverified tool outcome.
- Disturbance / variety regulated: A timed-out tool may have changed working state while the service has no confirmed outcome.
- Decisive decision or feedback right: Inspect possible side effects and decide whether to release the blocking current constraint or keep the agent stopped.
- Decision owner: Legitimate local session operator.
- Supporting / enforcement mechanisms: Run identity, uncertainty status, session view, acknowledgement endpoint, and hard admission block.
- Closure path: The returned confirmation bound to session and run removes only the matching uncertain-outcome block. The next admission checks that same block. Steering and cancellation are available for active commitments.
- Why this is / is not agent-owned: The runtime detects and enforces the block. The operator owns the decision to release it after inspecting the workspace.
- Evidence: [packages/agent-runtime/src/index.ts#L29][src-10] · [packages/agent-runtime/src/index.ts#L88][src-11] · [examples/chat-server.ts#L525][src-12] · [examples/chat-server.ts#L630][src-13] · [examples/chat-server.ts#L798][src-2]
- Basis: Structural, from the pinned first-party source.
- Confidence: High for the bounded source claim.
- Caveats: Source inspection. Live provider behavior was outside this review.
- Boundary reachability: The standard local web/desktop server exposes the blocked run, precise confirmation endpoint and start gate.
- Whole-system current view: At the declared single-session recursion the operator sees the current run/blocked commitment, its history and available direct workspace evidence.
- Current-control decision scope: Resume versus continued suspension of the session's ability to take new operational actions after uncertain effects. Saving failures use a different boundary.

## S3* — Complementary audit

- State: —
- Function: Audit a run or completion claim by complementary access.
- Disturbance / variety regulated: Model report may disagree with tool effects.
- Decisive decision or feedback right: No qualifying function-specific decision is shipped in the reviewed mode.
- Decision owner: No qualifying decision owner identified at this boundary.
- Supporting / enforcement mechanisms: Persisted tool events, process logs, activity and the uncertainty block.
- Closure path: Operator inspection can return an operational unblock decision.
- Why this is / is not agent-owned: The acknowledgement supplies supervisory control after an exception. It does not supply a distinct review owner or a general audit-to-correction mode.
- Evidence: [packages/agent-runtime/src/index.ts#L88][src-11] · [examples/chat-server.ts#L525][src-12] · [examples/chat-server.ts#L843][src-14] · [docs/architecture.md][src-15]
- Basis: Structural, from the pinned first-party source.
- Confidence: High for the bounded source claim.
- Caveats: Source inspection. Live provider behavior was outside this review.

### Absence scope

- Surfaces inspected: Run previews, history, command recording, tests and uncertainty workflow.
- Plausible first-party paths checked: Comparing tool output with turn text, checking effects during recovery, and product tests.
- Why no material first-party path remains: The runtime records ordinary execution and supports targeted recovery. No first-party independent assessment of operational claims feeds a formal corrective disposition.

## S4 — Outside-and-then intelligence

- State: —
- Function: Use external change and future impact to select an operating adaptation.
- Disturbance / variety regulated: Provider differences or contextual capacity changes.
- Decisive decision or feedback right: No qualifying function-specific decision is shipped in the reviewed mode.
- Decision owner: No qualifying decision owner identified at this boundary.
- Supporting / enforcement mechanisms: Model discovery, provider configuration and context compaction.
- Closure path: Selected settings and summary context feed the current run.
- Why this is / is not agent-owned: Compaction preserves a current session within the configured envelope. Setup choices configure model calls.
- Evidence: [examples/model-settings.ts#L35][src-16] · [examples/context-compaction.ts#L33][src-5] · [examples/chat-server.ts#L279][src-1] · [docs/architecture.md][src-15]
- Basis: Structural, from the pinned first-party source.
- Confidence: High for the bounded source claim.
- Caveats: Source inspection. Live provider behavior was outside this review.

### Absence scope

- Surfaces inspected: Provider catalog, model setup, projected context and plan docs.
- Plausible first-party paths checked: Provider discovery and selecting a model, and automatic summarization under budget pressure.
- Why no material first-party path remains: The supplied runtime has no decision path linking prospective environmental evaluation to changed capability.

## S5 — Policy and identity

- State: —
- Function: Resolve identity or ultimate-policy conflicts at session level.
- Disturbance / variety regulated: Changes to governing purpose or policy constraints.
- Decisive decision or feedback right: No qualifying function-specific decision is shipped in the reviewed mode.
- Decision owner: No qualifying decision owner identified at this boundary.
- Supporting / enforcement mechanisms: Project instruction loading, tool profiles and local settings.
- Closure path: Configured inputs constrain subsequent tool availability and model context.
- Why this is / is not agent-owned: User instructions and settings are inputs at launch or within the task scope.
- Evidence: [examples/project-instructions.ts][src-17] · [examples/chat-server.ts#L279][src-1] · [README.md][src-18] · [docs/architecture.md][src-15]
- Basis: Structural, from the pinned first-party source.
- Confidence: High for the bounded source claim.
- Caveats: Source inspection. Live provider behavior was outside this review.

### Absence scope

- Surfaces inspected: Instructions loader, tool profiles, server configuration and shipped settings UI.
- Plausible first-party paths checked: Competing project-instruction files, local settings and selection/change of tool restrictions.
- Why no material first-party path remains: The client applies a selection rule for instructions and setup. It supplies no identity-policy adjudication and return loop.

## Distributed OSS parent arrangement

The local user is the session parent for the recovery decision. Repository maintainers and separate local adopters are outside the assessed recursion.

## Self-hosted and non-human modes

Operator control is supplied in the bundled single-user server and desktop client. A model provider is an inference dependency.

## Recursion

Parallel sessions and library packages do not form a shipped hierarchy of accountable child agents.

## Variety and escalation

Uncertain outcomes can inhibit a subsequent run and call for user inspection. Persistence failure remains blocked under its separate rule.

## Evidence gaps

Pinned source only. Live provider operation, the effects of real timeouts, and operator decisions were not observed.

[src-1]: https://github.com/yululiangcmr222-del/long/blob/9406e4d869358e10c9666ef7d21dbc8dd564bf9b/examples/chat-server.ts#L279
[src-2]: https://github.com/yululiangcmr222-del/long/blob/9406e4d869358e10c9666ef7d21dbc8dd564bf9b/examples/chat-server.ts#L798
[src-3]: https://github.com/yululiangcmr222-del/long/blob/9406e4d869358e10c9666ef7d21dbc8dd564bf9b/packages/agent-runtime/src/index.ts#L59
[src-4]: https://github.com/yululiangcmr222-del/long/blob/9406e4d869358e10c9666ef7d21dbc8dd564bf9b/packages/agent-core/src/agent.ts#L217
[src-5]: https://github.com/yululiangcmr222-del/long/blob/9406e4d869358e10c9666ef7d21dbc8dd564bf9b/examples/context-compaction.ts#L33
[src-6]: https://github.com/yululiangcmr222-del/long/blob/9406e4d869358e10c9666ef7d21dbc8dd564bf9b/desktop/main.mjs
[src-7]: https://github.com/yululiangcmr222-del/long/blob/9406e4d869358e10c9666ef7d21dbc8dd564bf9b/packages/agent-core/src/agent.ts#L398
[src-8]: https://github.com/yululiangcmr222-del/long/blob/9406e4d869358e10c9666ef7d21dbc8dd564bf9b/packages/agent-runtime/src/index.ts#L25
[src-9]: https://github.com/yululiangcmr222-del/long/blob/9406e4d869358e10c9666ef7d21dbc8dd564bf9b/packages/agent-core/src/agent.ts#L414
[src-10]: https://github.com/yululiangcmr222-del/long/blob/9406e4d869358e10c9666ef7d21dbc8dd564bf9b/packages/agent-runtime/src/index.ts#L29
[src-11]: https://github.com/yululiangcmr222-del/long/blob/9406e4d869358e10c9666ef7d21dbc8dd564bf9b/packages/agent-runtime/src/index.ts#L88
[src-12]: https://github.com/yululiangcmr222-del/long/blob/9406e4d869358e10c9666ef7d21dbc8dd564bf9b/examples/chat-server.ts#L525
[src-13]: https://github.com/yululiangcmr222-del/long/blob/9406e4d869358e10c9666ef7d21dbc8dd564bf9b/examples/chat-server.ts#L630
[src-14]: https://github.com/yululiangcmr222-del/long/blob/9406e4d869358e10c9666ef7d21dbc8dd564bf9b/examples/chat-server.ts#L843
[src-15]: https://github.com/yululiangcmr222-del/long/blob/9406e4d869358e10c9666ef7d21dbc8dd564bf9b/docs/architecture.md
[src-16]: https://github.com/yululiangcmr222-del/long/blob/9406e4d869358e10c9666ef7d21dbc8dd564bf9b/examples/model-settings.ts#L35
[src-17]: https://github.com/yululiangcmr222-del/long/blob/9406e4d869358e10c9666ef7d21dbc8dd564bf9b/examples/project-instructions.ts
[src-18]: https://github.com/yululiangcmr222-del/long/blob/9406e4d869358e10c9666ef7d21dbc8dd564bf9b/README.md
