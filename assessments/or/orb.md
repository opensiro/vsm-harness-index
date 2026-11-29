---
harness_id: orb
project_name: Orb
repository: https://github.com/OrdalieTech/orb
review_ref: 446b18253d64b10423d7dd66057eacc622d94fe5
reviewed_at: 2026-11-29
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: —
autonomy_s3: —
autonomy_s3_star: A
autonomy_s4: —
autonomy_s5: —
---

# Orb

## Review boundary

- System in focus: Orb's shipped agent-session runtime and its supported optional plugins and peer/chat modes.
- Purpose and identity: Run model-directed coding and general tool-enabled conversations on local or hosted machines.
- Relevant environment: Model providers, workspace, user, other Orb conversations and configured integrations.
- Standard-distribution boundary: Native CLI/SDK loop, built-in session/runtime, supported bundled plugins, Mitosis and chat gateway.
- Credited operating / distribution surfaces: Native model/tool loop and opt-in bundled fresh read-only reviewer.
- Adjacent first-party surfaces excluded from ownership: Conformance, release CI, future deployment plans, third-party Pi extensions and external CLIs' internal logic.
- First-party operating / deployment modes considered: Native CLI/SDK, optional subagents, peer Mitosis, chat gateway and supported wake host.
- Recursion level: One native operating session with its subordinate agents; peer sessions are separate operational units, not an assumed governed fleet.
- Reviewed revision: 446b18253d64b10423d7dd66057eacc622d94fe5
- Observation date: 2026-11-29
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Orb ships a Go agent loop and session SDK, with a CLI and optional native plugin registry. Mitosis exposes messaging to paired peer conversations. Chat sessions use per-conversation serialization. [engine/loop.go](https://github.com/OrdalieTech/orb/blob/446b18253d64b10423d7dd66057eacc622d94fe5/engine/loop.go#L162-L249); [docs/plugins.md](https://github.com/OrdalieTech/orb/blob/446b18253d64b10423d7dd66057eacc622d94fe5/docs/plugins.md#L43-L105); [docs/chat.md](https://github.com/OrdalieTech/orb/blob/446b18253d64b10423d7dd66057eacc622d94fe5/docs/chat.md#L43-L98).

## Operational model

A native model chooses tools, consumes returned observations and continues or finishes. Optional subagents execute separately constructed child sessions; a fresh reviewer has direct read-only access to the same working directory and returns its own judgment to the parent. Peer messaging and per-session locks do not themselves establish organizational coordination.

## S1 — Operations

- State: A
- Function: Complete model-directed workspace or conversation tasks.
- Disturbance / variety regulated: Task ambiguity, tool outcomes and errors.
- Decisive decision or feedback right: Choose tool actions and next turn or termination.
- Decision owner: Native session model.
- Supporting / enforcement mechanisms: Agent engine, tool dispatch, persistent sessions.
- Closure path: Assistant tool calls execute and results enter context before the next model turn.
- Boundary reachability: Native CLI and SDK construct the agent session.
- Why this is / is not agent-owned: Model owns discretionary operation, Go loop executes and returns evidence.
- Evidence: [agent/sdk.go](https://github.com/OrdalieTech/orb/blob/446b18253d64b10423d7dd66057eacc622d94fe5/agent/sdk.go#L237-L266); [engine/loop.go](https://github.com/OrdalieTech/orb/blob/446b18253d64b10423d7dd66057eacc622d94fe5/engine/loop.go#L162-L249); [agent/sdk.go](https://github.com/OrdalieTech/orb/blob/446b18253d64b10423d7dd66057eacc622d94fe5/agent/sdk.go#L857-L864)
- Basis: structural
- Confidence: high
- Caveats: Provider credentials and tools depend on deployment.

## S2 — Coordination

- State: —
- Function: Attenuate interference among distinct operational units.
- Disturbance / variety regulated: Potential overlapping child work and independently operating peer conversations.
- Decisive decision or feedback right: No specific inter-unit interference-resolution decision established.
- Decision owner: Not established.
- Supporting / enforcement mechanisms: Child concurrency cap, session locks and peer messages.
- Closure path: Child results join and peer messages are queued; locks serialize a single conversation.
- Boundary reachability: Bundled plugins and chat gateway provide these primitives.
- Why this is / is not agent-owned: Parallel dispatch, ordinary peer messages and same-session exclusion do not establish inter-S1 coordination.
- Evidence: [plugins/subagents/subagents.go](https://github.com/OrdalieTech/orb/blob/446b18253d64b10423d7dd66057eacc622d94fe5/plugins/subagents/subagents.go#L340-L392); [plugins/mitosisagents/mitosisagents.go](https://github.com/OrdalieTech/orb/blob/446b18253d64b10423d7dd66057eacc622d94fe5/plugins/mitosisagents/mitosisagents.go#L382-L419); [docs/chat.md](https://github.com/OrdalieTech/orb/blob/446b18253d64b10423d7dd66057eacc622d94fe5/docs/chat.md#L51-L98)
- Basis: structural
- Confidence: medium
- Caveats: Shared CWD is not evidence that concurrent child write conflicts are detected or resolved.

### Absence scope

- Surfaces inspected: Child parallel mode, Mitosis list/read/send, chat keyed locking, activity and todo plugins.
- Plausible first-party paths checked: Overlapping child writes, peer messaging, exclusive conversation acquisition and concurrency limits.
- Why no material first-party path remains: These constrain execution or move messages without a supplied feedback relation specifically resolving interference between distinct S1 units.

## S3 — Inside-and-now control

- State: —
- Function: Regulate whole-system current commitments.
- Disturbance / variety regulated: Child activity, job completion and paired peer status.
- Decisive decision or feedback right: No whole-current resource or commitment disposition path shown.
- Decision owner: Not established.
- Supporting / enforcement mechanisms: Activity widget, child dispatch and result join, user controls, peer list/read/send.
- Closure path: Results return to the requesting session; peer messages are delivered; user controls local sessions.
- Boundary reachability: These are supported optional runtime surfaces.
- Why this is / is not agent-owned: Decomposition, observation and generic communication are not a supplied fleet control mode.
- Evidence: [docs/plugins.md](https://github.com/OrdalieTech/orb/blob/446b18253d64b10423d7dd66057eacc622d94fe5/docs/plugins.md#L94-L155); [plugins/subagents/subagents.go](https://github.com/OrdalieTech/orb/blob/446b18253d64b10423d7dd66057eacc622d94fe5/plugins/subagents/subagents.go#L340-L392); [plugins/mitosisagents/mitosisagents.go](https://github.com/OrdalieTech/orb/blob/446b18253d64b10423d7dd66057eacc622d94fe5/plugins/mitosisagents/mitosisagents.go#L120-L156)
- Basis: structural
- Confidence: medium
- Caveats: Operators may govern an external team, but no such authority relation is imported.

### Absence scope

- Surfaces inspected: Child execution, activity, todo, jobs, chat limits and Mitosis peer state/commands.
- Plausible first-party paths checked: Parent model selects child work; user sees activity and may direct individual sessions; peer messages can redirect work.
- Why no material first-party path remains: Child calls are foreground-only; activity is observational; peer communication has no supplied whole-current commitment/authority protocol.

## S3* — Complementary audit

- State: A
- Function: Challenge a producer's claim about actual workspace artifacts via fresh reviewer.
- Disturbance / variety regulated: Incorrect or incomplete implementation report.
- Decisive decision or feedback right: Select independent read-only evidence and report actionable findings to the producing parent.
- Decision owner: Separately instantiated reviewer model; parent model decides subsequent correction.
- Supporting / enforcement mechanisms: Bundled reviewer archetype, fresh child session, read/grep/find/ls, shared working directory and returned tool result.
- Closure path: A parent invokes the reviewer with the claim; fresh reviewer directly inspects the workspace and returns findings as tool output; the parent's model loop receives that result and can act.
- Boundary reachability: Bundled subagents plugin is explicitly enabled in standard CLI; reviewer role and default fresh mode are supplied, not user-authored.
- Why this is / is not agent-owned: The reviewer's judgment is model-owned and claim-relative independence comes from separate fresh session and direct artifact access, not different vendor.
- Evidence: [docs/plugins.md](https://github.com/OrdalieTech/orb/blob/446b18253d64b10423d7dd66057eacc622d94fe5/docs/plugins.md#L19-L45); [agent/assembly/catalog.go](https://github.com/OrdalieTech/orb/blob/446b18253d64b10423d7dd66057eacc622d94fe5/agent/assembly/catalog.go#L156); [plugins/subagents/subagents.go](https://github.com/OrdalieTech/orb/blob/446b18253d64b10423d7dd66057eacc622d94fe5/plugins/subagents/subagents.go#L48-L58); [plugins/subagents/subagents.go](https://github.com/OrdalieTech/orb/blob/446b18253d64b10423d7dd66057eacc622d94fe5/plugins/subagents/subagents.go#L275-L295); [plugins/subagents/subagents.go](https://github.com/OrdalieTech/orb/blob/446b18253d64b10423d7dd66057eacc622d94fe5/plugins/subagents/subagents.go#L508-L583); [plugins/subagents/subagents.go](https://github.com/OrdalieTech/orb/blob/446b18253d64b10423d7dd66057eacc622d94fe5/plugins/subagents/subagents.go#L603-L615); [engine/loop.go](https://github.com/OrdalieTech/orb/blob/446b18253d64b10423d7dd66057eacc622d94fe5/engine/loop.go#L207-L249)
- Basis: structural
- Confidence: medium
- Caveats: Optional, caller-selected audit; no enforced completion gate or guarantee that a reviewer examines raw evidence on every invocation. Forked context and ordinary QA do not receive credit.
- Claim being audited: A producer's report about a completed workspace change.
- Ordinary reporting path: Parent/worker assistant text and ordinary tool feedback.
- Complementary access path: Fresh reviewer independently uses read/grep/find/ls against the same workspace rather than consuming only the producer's report.
- Independence boundary: Separate child model/session, fresh default, no edit/write tools; the same provider may be used.
- Who acts on findings: Parent model receives the review result in its tool-feedback loop and chooses correction or further inspection.

## S4 — Outside-and-then intelligence

- State: —
- Function: Develop future capability options from external distinctions.
- Disturbance / variety regulated: Model/provider availability, upstream releases and new knowledge.
- Decisive decision or feedback right: No supplied prospective assessment-to-capability decision loop.
- Decision owner: Not established.
- Supporting / enforcement mechanisms: Web search, memory, plugin configuration and operator self-update.
- Closure path: Search results/notes feed tasks; update command installs verified release.
- Boundary reachability: Available in native CLI and optional plugins.
- Why this is / is not agent-owned: General search and persistence do not establish a prospective adaptation path; update is fixed selection.
- Evidence: [docs/plugins.md](https://github.com/OrdalieTech/orb/blob/446b18253d64b10423d7dd66057eacc622d94fe5/docs/plugins.md#L206-L251); [cmd/orb/self_update.go](https://github.com/OrdalieTech/orb/blob/446b18253d64b10423d7dd66057eacc622d94fe5/cmd/orb/self_update.go#L56-L87); [docs/plugins.md](https://github.com/OrdalieTech/orb/blob/446b18253d64b10423d7dd66057eacc622d94fe5/docs/plugins.md#L19-L45)
- Basis: structural
- Confidence: medium
- Caveats: SDK can be extended externally.

### Absence scope

- Surfaces inspected: Web search, memory/memtree, plugin configuration, self-update and model selection.
- Plausible first-party paths checked: Durable knowledge, verified release replacement and operator plugin changes.
- Why no material first-party path remains: These do not furnish external prospective option judgment with returned adaptation authority.

## S5 — Policy and identity

- State: —
- Function: Resolve identity or ultimate-policy issues at the assessed recursion.
- Disturbance / variety regulated: Permission disputes, trusted configuration and owner authorization.
- Decisive decision or feedback right: No identity-level arbitration and returned policy decision path established.
- Decision owner: Operator chooses configuration; runtime enforces.
- Supporting / enforcement mechanisms: Permission modes/rules, tool approvals, trusted settings and chat authorization.
- Closure path: Permission outcomes govern individual tool actions; configured rules persist.
- Boundary reachability: Supported native permissions and operator modes.
- Why this is / is not agent-owned: Task/effect approval and static rules do not constitute ultimate-policy closure.
- Evidence: [docs/plugins.md](https://github.com/OrdalieTech/orb/blob/446b18253d64b10423d7dd66057eacc622d94fe5/docs/plugins.md#L157-L204); [docs/chat.md](https://github.com/OrdalieTech/orb/blob/446b18253d64b10423d7dd66057eacc622d94fe5/docs/chat.md#L57-L67); [docs/plugins.md](https://github.com/OrdalieTech/orb/blob/446b18253d64b10423d7dd66057eacc622d94fe5/docs/plugins.md#L120-L137)
- Basis: structural
- Confidence: medium
- Caveats: External owner organization is outside boundary.

### Absence scope

- Surfaces inspected: Permissions, deferred approvals, settings, chat authorization and peer access.
- Plausible first-party paths checked: Parent rule edits, explicit denial and held action approval.
- Why no material first-party path remains: These constrain or authorize operations, not settle an identity/ultimate-policy issue via a supplied returned decision loop.

## Recursion

Native sessions own operations; optional child review is at a complementary boundary relative to the producing parent. Peer communication does not imply a higher governed system.

## Variety and escalation

Tool results, failures, permissions and user interventions feed the native loop. No runtime claims beyond the pinned structural paths.

## Evidence gaps

Static inspection only; no provider-backed execution. S3* is a conditional native reviewer mode, not a claim of mandatory independent review or effective defect detection.
