---
harness_id: entropy
project_name: Entropy
repository: https://github.com/aagedal/entropy
review_ref: cf12e13b4a13963737bb6a0f0817c25d108e0fc0
reviewed_at: 2026-11-30
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: A
autonomy_s3: P
autonomy_s3_star: A
autonomy_s4: —
autonomy_s5: —
---

# Entropy

## Review boundary

- System in focus: Entropy's Rust engine as shipped in the entropy CLI, terminal UI and ACP server, including its first-party child sessions.
- Purpose and identity: Produce workspace changes, answers and verification evidence through a model-directed coding session.
- Relevant environment: Local project and Git workspace, configured local or remote model endpoint, and an operator or ACP host.
- Standard-distribution boundary: Shipped agent engine, mode dispatch, tool providers, child isolation, review command, session controls and persistence.
- Credited operating / distribution surfaces: entropy library plus its bundled clients, runtime-owned workspace and chat state, and supplied command/review protocols.
- Adjacent first-party surfaces excluded from ownership: Context benchmark, CI and external embedding applications. Remote model servers provide inference infrastructure.
- First-party operating / deployment modes considered: Interactive TUI, headless invocation, ACP, and shipped read-only, verification and worktree child modes.
- Recursion level: A coding session and its subordinate operational units. Separate operator deployments are outside this recursion.
- Reviewed revision: cf12e13b4a13963737bb6a0f0817c25d108e0fc0
- Observation date: 2026-11-30
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

A UI-agnostic Rust engine receives streamed replies, dispatches model tool calls and persists each result. The first-party client wires provider profiles, sandbox and tool capabilities into that engine. Child turns use a separate model context. A worktree child returns an inspectable patch, and the /review command invokes a distinct read-only diff reviewer. [crates/entropy-tui/src/main.rs#L384](https://github.com/aagedal/entropy/blob/cf12e13b4a13963737bb6a0f0817c25d108e0fc0/crates/entropy-tui/src/main.rs#L384) · [crates/entropy-tui/src/main.rs#L451](https://github.com/aagedal/entropy/blob/cf12e13b4a13963737bb6a0f0817c25d108e0fc0/crates/entropy-tui/src/main.rs#L451) · [crates/entropy/src/engine/turn.rs#L48](https://github.com/aagedal/entropy/blob/cf12e13b4a13963737bb6a0f0817c25d108e0fc0/crates/entropy/src/engine/turn.rs#L48) · [crates/entropy/src/engine/turn.rs#L908](https://github.com/aagedal/entropy/blob/cf12e13b4a13963737bb6a0f0817c25d108e0fc0/crates/entropy/src/engine/turn.rs#L908) · [crates/entropy/src/subagent.rs#L528](https://github.com/aagedal/entropy/blob/cf12e13b4a13963737bb6a0f0817c25d108e0fc0/crates/entropy/src/subagent.rs#L528) · [crates/entropy/src/subagent.rs#L1216](https://github.com/aagedal/entropy/blob/cf12e13b4a13963737bb6a0f0817c25d108e0fc0/crates/entropy/src/subagent.rs#L1216) · [crates/entropy-tui/src/input.rs#L878](https://github.com/aagedal/entropy/blob/cf12e13b4a13963737bb6a0f0817c25d108e0fc0/crates/entropy-tui/src/input.rs#L878) · [crates/entropy-tui/src/acp.rs#L854](https://github.com/aagedal/entropy/blob/cf12e13b4a13963737bb6a0f0817c25d108e0fc0/crates/entropy-tui/src/acp.rs#L854)

## Operational model

The main model agent owns the coding task. Delegated investigative, verification and implementation children have their own scoped tool loops. A TUI operator can inspect and selectively stop live child commitments. Git, tool approvals and budget rules constrain execution.

## S1 — Operations

- State: A
- Function: Carry out a workspace coding goal or investigation.
- Disturbance / variety regulated: Changing source files, tool outcomes and ambiguity in requests.
- Decisive decision or feedback right: Choose substantive actions and when to return the task result.
- Decision owner: The model agent in the main Entropy turn.
- Supporting / enforcement mechanisms: Tool dispatch, streamed adapter, chat store and workspace boundary.
- Closure path: Tool output is appended to the durable chat and becomes evidence for subsequent model decisions.
- Why this is / is not agent-owned: The engine can dispatch and persist calls, while the model supplies the choice and follow-through.
- Evidence: [crates/entropy-tui/src/main.rs#L384](https://github.com/aagedal/entropy/blob/cf12e13b4a13963737bb6a0f0817c25d108e0fc0/crates/entropy-tui/src/main.rs#L384) · [crates/entropy/src/engine/turn.rs#L48](https://github.com/aagedal/entropy/blob/cf12e13b4a13963737bb6a0f0817c25d108e0fc0/crates/entropy/src/engine/turn.rs#L48) · [crates/entropy/src/engine/turn.rs#L677](https://github.com/aagedal/entropy/blob/cf12e13b4a13963737bb6a0f0817c25d108e0fc0/crates/entropy/src/engine/turn.rs#L677) · [crates/entropy/src/engine/turn.rs#L908](https://github.com/aagedal/entropy/blob/cf12e13b4a13963737bb6a0f0817c25d108e0fc0/crates/entropy/src/engine/turn.rs#L908)
- Basis: Structural, from the pinned first-party source.
- Confidence: High for the bounded source claim.
- Caveats: Source inspection. Live provider behavior was outside this review.
- Boundary reachability: First-party CLI modes wire the native engine and tool configuration.

## S2 — Coordination

- State: A
- Function: Attenuate interference between the main coding agent and delegated file-changing or investigative agents.
- Disturbance / variety regulated: Child edits can collide with concurrent workspace changes or another proposed patch.
- Decisive decision or feedback right: Choose the child's scoped brief and mode and decide how to use the returned candidate changes in the main workspace.
- Decision owner: The coding agent that makes the subagent call and consumes its result.
- Supporting / enforcement mechanisms: Read-only exploration, temporary Git worktree and serialization for mutating calls.
- Closure path: The isolated child's patch and affected paths return as a tool result before the parent proceeds with edits or chooses whether to apply it.
- Why this is / is not agent-owned: Mode, scope and use of the patch depend on the calling agent. Worktree creation enforces that selection.
- Evidence: [crates/entropy-tui/src/main.rs#L451](https://github.com/aagedal/entropy/blob/cf12e13b4a13963737bb6a0f0817c25d108e0fc0/crates/entropy-tui/src/main.rs#L451) · [crates/entropy/src/subagent.rs#L169](https://github.com/aagedal/entropy/blob/cf12e13b4a13963737bb6a0f0817c25d108e0fc0/crates/entropy/src/subagent.rs#L169) · [crates/entropy/src/subagent.rs#L528](https://github.com/aagedal/entropy/blob/cf12e13b4a13963737bb6a0f0817c25d108e0fc0/crates/entropy/src/subagent.rs#L528) · [crates/entropy/src/subagent.rs#L1190](https://github.com/aagedal/entropy/blob/cf12e13b4a13963737bb6a0f0817c25d108e0fc0/crates/entropy/src/subagent.rs#L1190) · [crates/entropy/src/engine/turn.rs#L775](https://github.com/aagedal/entropy/blob/cf12e13b4a13963737bb6a0f0817c25d108e0fc0/crates/entropy/src/engine/turn.rs#L775) · [crates/entropy/src/engine/turn.rs#L908](https://github.com/aagedal/entropy/blob/cf12e13b4a13963737bb6a0f0817c25d108e0fc0/crates/entropy/src/engine/turn.rs#L908)
- Basis: Structural, from the pinned first-party source.
- Confidence: High for the bounded source claim.
- Caveats: Source inspection. Live provider behavior was outside this review.
- Boundary reachability: The bundled client supplies the subagent handler when the shipped capability is enabled.
- Distinct S1 units: Main coding agent and an independently tasked worktree child model session.
- Inter-S1 disturbance: Both may maintain changes against the same repository and otherwise overwrite or interfere with the same working copy.
- Attenuating coordination relation: The parent chooses the bounded assignment and isolated write surface. Proposed edits flow back as a patch.
- Feedback into subsequent S1 behaviour: The returned patch and file list inform the main agent's subsequent edit or apply decision.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The isolation and patch-return path address concrete interference between two agents capable of modifying the same source tree.

## S3 — Inside-and-now control

- State: P
- Function: Intervene selectively in live child commitments within a supervised coding session.
- Disturbance / variety regulated: Several live child activities can continue consuming resources after their value or scope changes.
- Decisive decision or feedback right: Inspect the session's child work and decide which live commitment to stop.
- Decision owner: The TUI session operator as supervising parent.
- Supporting / enforcement mechanisms: Active subagent list, progress, distinct cancellation handles and budget limits.
- Closure path: The selected child exits through its own cancellation path and its disposition returns to the calling turn. Other work can continue.
- Why this is / is not agent-owned: The observer and cancellation handles supply visibility and enforcement, while the operator selects the affected commitment.
- Evidence: [crates/entropy-tui/src/input.rs#L469](https://github.com/aagedal/entropy/blob/cf12e13b4a13963737bb6a0f0817c25d108e0fc0/crates/entropy-tui/src/input.rs#L469) · [crates/entropy-tui/src/input.rs#L532](https://github.com/aagedal/entropy/blob/cf12e13b4a13963737bb6a0f0817c25d108e0fc0/crates/entropy-tui/src/input.rs#L532) · [crates/entropy-tui/src/input.rs#L567](https://github.com/aagedal/entropy/blob/cf12e13b4a13963737bb6a0f0817c25d108e0fc0/crates/entropy-tui/src/input.rs#L567) · [crates/entropy/src/subagent.rs#L585](https://github.com/aagedal/entropy/blob/cf12e13b4a13963737bb6a0f0817c25d108e0fc0/crates/entropy/src/subagent.rs#L585) · [crates/entropy/src/subagent.rs#L1109](https://github.com/aagedal/entropy/blob/cf12e13b4a13963737bb6a0f0817c25d108e0fc0/crates/entropy/src/subagent.rs#L1109) · [crates/entropy/src/engine/turn.rs#L775](https://github.com/aagedal/entropy/blob/cf12e13b4a13963737bb6a0f0817c25d108e0fc0/crates/entropy/src/engine/turn.rs#L775)
- Basis: Structural, from the pinned first-party source.
- Confidence: High for the bounded source claim.
- Caveats: Source inspection. Live provider behavior was outside this review.
- Boundary reachability: Bundled TUI registers the selected child handle and exposes controls over its own live child set.
- Whole-system current view: The session's active-child overlay and main chat provide the current work view at the assessed session recursion.
- Current-control decision scope: Operator intervention selects among live child commitments and can remove one from the current operating plan.

## S3* — Complementary audit

- State: A
- Function: Complementarily audit a code-change claim using a distinct reviewer context.
- Disturbance / variety regulated: A coding turn may report a change as complete while the underlying diff still contains defects.
- Decisive decision or feedback right: Determine which concrete findings the independently prompted reviewer reports against actual changes.
- Decision owner: The isolated read-only review model session.
- Supporting / enforcement mechanisms: Git diff collection, tracked/untracked file evidence, restricted tools and child persistence.
- Closure path: The ACP review stores findings as a returned assistant message in the main session, where the operator or next coding turn can address the reported defects.
- Why this is / is not agent-owned: The review model independently examines evidence and decides the findings. User invocation supplies the trigger.
- Evidence: [crates/entropy-tui/src/input.rs#L878](https://github.com/aagedal/entropy/blob/cf12e13b4a13963737bb6a0f0817c25d108e0fc0/crates/entropy-tui/src/input.rs#L878) · [crates/entropy/src/subagent.rs#L216](https://github.com/aagedal/entropy/blob/cf12e13b4a13963737bb6a0f0817c25d108e0fc0/crates/entropy/src/subagent.rs#L216) · [crates/entropy/src/subagent.rs#L269](https://github.com/aagedal/entropy/blob/cf12e13b4a13963737bb6a0f0817c25d108e0fc0/crates/entropy/src/subagent.rs#L269) · [crates/entropy-tui/src/acp.rs#L836](https://github.com/aagedal/entropy/blob/cf12e13b4a13963737bb6a0f0817c25d108e0fc0/crates/entropy-tui/src/acp.rs#L836) · [crates/entropy-tui/src/acp.rs#L854](https://github.com/aagedal/entropy/blob/cf12e13b4a13963737bb6a0f0817c25d108e0fc0/crates/entropy-tui/src/acp.rs#L854) · [crates/entropy-tui/src/acp.rs#L886](https://github.com/aagedal/entropy/blob/cf12e13b4a13963737bb6a0f0817c25d108e0fc0/crates/entropy-tui/src/acp.rs#L886)
- Basis: Structural, from the pinned first-party source.
- Confidence: High for the bounded source claim.
- Caveats: Source inspection. Live provider behavior was outside this review.
- Boundary reachability: The built-in ACP and TUI review commands use a separate child runner without requiring custom assembly.
- Claim being audited: Correctness and completeness of the selected working/staged/revision diff.
- Ordinary reporting path: The coding agent's ordinary turn response and tool transcript.
- Complementary access path: Fresh review request with collected Git diff and direct read, grep and glob access to the checkout.
- Independence boundary: A separate read-only reviewer context receives the diff and focus. The model provider may be shared.
- Who acts on findings: Returned findings enter the parent coding session, where the operator or coding agent can request and perform corrections.

## S4 — Outside-and-then intelligence

- State: —
- Function: Select a future operating adaptation against external change.
- Disturbance / variety regulated: Changing model/provider capability and work patterns.
- Decisive decision or feedback right: No qualifying function-specific decision is shipped in the reviewed mode.
- Decision owner: No qualifying decision owner identified at this boundary.
- Supporting / enforcement mechanisms: Model/provider selection, context budgets, compaction and skill loading.
- Closure path: Profile choice or compaction affects available inference context for the current session.
- Why this is / is not agent-owned: The source exposes configuration and live context recovery. It supplies no prospective assessment-to-capability decision loop.
- Evidence: [crates/entropy/src/config.rs#L467](https://github.com/aagedal/entropy/blob/cf12e13b4a13963737bb6a0f0817c25d108e0fc0/crates/entropy/src/config.rs#L467) · [crates/entropy-tui/src/state/commands.rs#L141](https://github.com/aagedal/entropy/blob/cf12e13b4a13963737bb6a0f0817c25d108e0fc0/crates/entropy-tui/src/state/commands.rs#L141) · [crates/entropy/src/engine/turn.rs#L238](https://github.com/aagedal/entropy/blob/cf12e13b4a13963737bb6a0f0817c25d108e0fc0/crates/entropy/src/engine/turn.rs#L238) · [crates/entropy/src/engine/compact.rs](https://github.com/aagedal/entropy/blob/cf12e13b4a13963737bb6a0f0817c25d108e0fc0/crates/entropy/src/engine/compact.rs)
- Basis: Structural, from the pinned first-party source.
- Confidence: High for the bounded source claim.
- Caveats: Source inspection. Live provider behavior was outside this review.

### Absence scope

- Surfaces inspected: Provider wiring, profile/config commands, compaction and child budgets.
- Plausible first-party paths checked: External provider discovery, operator profile switching and model-generated context summaries.
- Why no material first-party path remains: They route present inference or maintain context within a configured operating mode. No shipped actor evaluates future environmental alternatives and returns a capability change.

## S5 — Policy and identity

- State: —
- Function: Adjudicate identity or ultimate policy for the session recursion.
- Disturbance / variety regulated: Conflicting governing constraints or changes to operating mandate.
- Decisive decision or feedback right: No qualifying function-specific decision is shipped in the reviewed mode.
- Decision owner: No qualifying decision owner identified at this boundary.
- Supporting / enforcement mechanisms: Approval rules, sandbox, Plan mode and profile configuration.
- Closure path: Configured controls constrain tools and chosen session options.
- Why this is / is not agent-owned: The rules act at the configured tool and session boundary without a supplied path for deciding identity-level conflicts.
- Evidence: [crates/entropy-tui/src/state/commands.rs#L551](https://github.com/aagedal/entropy/blob/cf12e13b4a13963737bb6a0f0817c25d108e0fc0/crates/entropy-tui/src/state/commands.rs#L551) · [crates/entropy-tui/src/state/commands.rs#L581](https://github.com/aagedal/entropy/blob/cf12e13b4a13963737bb6a0f0817c25d108e0fc0/crates/entropy-tui/src/state/commands.rs#L581) · [crates/entropy-tui/src/main.rs#L506](https://github.com/aagedal/entropy/blob/cf12e13b4a13963737bb6a0f0817c25d108e0fc0/crates/entropy-tui/src/main.rs#L506) · [crates/entropy/src/approval.rs](https://github.com/aagedal/entropy/blob/cf12e13b4a13963737bb6a0f0817c25d108e0fc0/crates/entropy/src/approval.rs) · [crates/entropy/src/sandbox.rs](https://github.com/aagedal/entropy/blob/cf12e13b4a13963737bb6a0f0817c25d108e0fc0/crates/entropy/src/sandbox.rs)
- Basis: Structural, from the pinned first-party source.
- Confidence: High for the bounded source claim.
- Caveats: Source inspection. Live provider behavior was outside this review.

### Absence scope

- Surfaces inspected: Approval, sandbox, configuration and Plan-mode paths.
- Plausible first-party paths checked: Interactive approval-rule changes, per-call approval and switching between writable and restricted modes.
- Why no material first-party path remains: These decide tool or session permissions within predetermined policy. No identity or ultimate-policy question is routed to an arbiter and returned as governing policy.

## Distributed OSS parent arrangement

Supervisory authority concerns one operator's coding session. The repository does not exhibit an organization-level governance loop for independent adopters.

## Self-hosted and non-human modes

The library offers host replacement of runners, observers and providers. This review credits the bundled clients and their shipped operating modes.

## Recursion

The main coding session includes subordinate child turns with scoped work, evidence and a tool-return path. External hosts and model providers are environmental dependencies.

## Variety and escalation

Live progress, approval requests and child cancellation expose operating exceptions. They support the described local authority and enforcement paths.

## Evidence gaps

This is a source-level assessment. Model endpoint behavior, running cancellation latency and acceptance of individual code-review findings were not observed.
