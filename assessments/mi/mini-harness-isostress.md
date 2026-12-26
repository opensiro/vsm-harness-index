---
harness_id: mini-harness-isostress
project_name: mini-harness (isostress)
repository: https://github.com/isostress/mini-harness
review_ref: 1f8265afe4a8f97fe237f240a63e3040f41fdd87
reviewed_at: 2026-12-26
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: —
autonomy_s3: —
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---

# mini-harness (isostress)

## Review boundary

- System in focus: mini-harness 0.1.0-alpha.1 Rust coding agent and bundled plugin host.
- Purpose and identity: Perform coding tasks from a local CLI with pluggable tools, stored sessions and execution records.
- Relevant environment: Local workspace, chosen model provider, terminal, session files and plugin subprocesses.
- Standard-distribution boundary: CLI, Rust kernel, provider adapters, sessions, bundled plugin manifests/extensions, and context/audit report crate.
- Credited operating / distribution surfaces: Default REPL and --print with model loop, optional plugins and named session resume. Command mode for direct plugin/report commands.
- Adjacent first-party surfaces excluded from ownership: Unshipped third-party plugin implementations, fixture plugin, release machinery, candidate test harness and provider service internals.
- First-party operating / deployment modes considered: REPL, one-shot print, command-only mode, optional permission plugin, model-only library and full RuntimeOptions assembly.
- Recursion level: One coding session with plugin processes serving its tools and context.
- Reviewed revision: 1f8265afe4a8f97fe237f240a63e3040f41fdd87
- Observation date: 2026-12-26
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The CLI resolves the provider and model then starts an Agent with filesystem session and RuntimeOptions. The plugin manager discovers manifests, starts enabled subprocesses and obtains their tool and hook bindings through the protocol. Agent.run renders session messages, dispatches context hooks, sends tool definitions to the provider and calls the selected plugin for each tool. It records the tool result and proceeds to a new model request. The ctx-summary plugin uses an auxiliary model completion and persists a compaction record, keeping the raw older messages in the session. Retry and tool permission hooks implement configured behavior. The optional permission plugin can ask in REPL or block a gated action where no UI is present. The kernel and report crate render audit/session data or export it to JSON.

Primary architecture sources: [crates/mini-harness/src/main.rs](https://github.com/isostress/mini-harness/blob/1f8265afe4a8f97fe237f240a63e3040f41fdd87/crates/mini-harness/src/main.rs) · [crates/mini-harness/src/agent.rs](https://github.com/isostress/mini-harness/blob/1f8265afe4a8f97fe237f240a63e3040f41fdd87/crates/mini-harness/src/agent.rs) · [crates/mini-harness/src/plugin_host.rs](https://github.com/isostress/mini-harness/blob/1f8265afe4a8f97fe237f240a63e3040f41fdd87/crates/mini-harness/src/plugin_host.rs) · [crates/mini-harness/src/session.rs](https://github.com/isostress/mini-harness/blob/1f8265afe4a8f97fe237f240a63e3040f41fdd87/crates/mini-harness/src/session.rs) · [README.md](https://github.com/isostress/mini-harness/blob/1f8265afe4a8f97fe237f240a63e3040f41fdd87/README.md) · [PLUGINS.md](https://github.com/isostress/mini-harness/blob/1f8265afe4a8f97fe237f240a63e3040f41fdd87/PLUGINS.md) · [docs/audit-and-sessions.md](https://github.com/isostress/mini-harness/blob/1f8265afe4a8f97fe237f240a63e3040f41fdd87/docs/audit-and-sessions.md) · [docs/context-and-retry.md](https://github.com/isostress/mini-harness/blob/1f8265afe4a8f97fe237f240a63e3040f41fdd87/docs/context-and-retry.md).

## Operational model

The provider model directs a user task. The plugin host supplies tools, session lifecycle and bounded hooks. The auxiliary context model summarizes past messages only. The operator supplies requests and may decide approval of specific tool calls. The standalone command surface reads and projects persisted session state.

## S1 — Operations

- State: A
- Function: Complete prompt-driven coding tasks through model-selected reads, edits and commands.
- Disturbance / variety regulated: Different local projects, state, errors and tool outcomes.
- Decisive decision or feedback right: Choose which registered tools to call with which arguments, adjust work after the results and return a final response.
- Decision owner: Model reached through the configured Rust provider adapter.
- Supporting / enforcement mechanisms: Kernel Agent loop, running plugin registry, JSON-RPC handoff, tool and step limits, session persistence.
- Closure path: CLI opens provider and plugin host, Agent.run submits active history and tool definitions, selected calls execute in the corresponding plugin, tool results are persisted and loaded into the next request.
- Boundary reachability: The default REPL and --print open Agent with RuntimeOptions and bundled tools. Tool round-trip tests show actual wiring with mocked provider scenarios.
- Why this is / is not agent-owned: Plugin implementations execute specific requested actions but do not select a coding approach. The model selects and adjusts it.
- Evidence: [crates/mini-harness/src/main.rs#L334-L440](https://github.com/isostress/mini-harness/blob/1f8265afe4a8f97fe237f240a63e3040f41fdd87/crates/mini-harness/src/main.rs#L334-L440) · [crates/mini-harness/src/agent.rs#L1430-L1597](https://github.com/isostress/mini-harness/blob/1f8265afe4a8f97fe237f240a63e3040f41fdd87/crates/mini-harness/src/agent.rs#L1430-L1597) · [crates/mini-harness/src/plugin_host.rs#L592-L646](https://github.com/isostress/mini-harness/blob/1f8265afe4a8f97fe237f240a63e3040f41fdd87/crates/mini-harness/src/plugin_host.rs#L592-L646) · [crates/mini-harness-provider/src/lib.rs](https://github.com/isostress/mini-harness/blob/1f8265afe4a8f97fe237f240a63e3040f41fdd87/crates/mini-harness-provider/src/lib.rs) · [crates/mini-harness/tests/acceptance_core.rs](https://github.com/isostress/mini-harness/blob/1f8265afe4a8f97fe237f240a63e3040f41fdd87/crates/mini-harness/tests/acceptance_core.rs) · [README.md](https://github.com/isostress/mini-harness/blob/1f8265afe4a8f97fe237f240a63e3040f41fdd87/README.md)
- Basis: structural
- Confidence: high
- Caveats: Pinned source and shipping boundaries were inspected. Live provider behavior was not exercised.

## S2 — Coordination

- State: —
- Function: Potential coordination among distinct productive units.
- Disturbance / variety regulated: Several tool providers or auxiliary calls can alter a single conversation transcript.
- Decisive decision or feedback right: No inter-unit interference-specific judgment and returned signaling is supplied.
- Decision owner: One model owns code work. Plugins execute deterministic operations or assistant-context support.
- Supporting / enforcement mechanisms: Plugin discovery and event registration, serial call dispatch, hooks, compaction.
- Closure path: Tools return data to the same Agent and hooks patch defined payloads, with no distinct operational unit relationship.
- Boundary reachability: CLI creates one Agent; the summary completion is a scoped auxiliary request. Host plugins are separate processes, not separate accountable S1 units.
- Why this is / is not agent-owned: Plugin message routing and stable order describe integration, not autonomous inter-unit regulation.
- Evidence: [crates/mini-harness/src/agent.rs](https://github.com/isostress/mini-harness/blob/1f8265afe4a8f97fe237f240a63e3040f41fdd87/crates/mini-harness/src/agent.rs) · [crates/mini-harness/src/plugin_host.rs](https://github.com/isostress/mini-harness/blob/1f8265afe4a8f97fe237f240a63e3040f41fdd87/crates/mini-harness/src/plugin_host.rs) · [PLUGINS.md](https://github.com/isostress/mini-harness/blob/1f8265afe4a8f97fe237f240a63e3040f41fdd87/PLUGINS.md) · [crates/plugins/plugin-ctx-summary/src/lib.rs](https://github.com/isostress/mini-harness/blob/1f8265afe4a8f97fe237f240a63e3040f41fdd87/crates/plugins/plugin-ctx-summary/src/lib.rs)
- Basis: structural
- Confidence: high
- Caveats: Pinned source and shipping boundaries were inspected. Live provider behavior was not exercised.

### Absence scope

- Surfaces inspected: Agent.run, subprocess registry, session hooks and bundled summary behavior.
- Plausible first-party paths checked: Checked whether plugins or completion callbacks hold independent operational outcomes with a conflict-resolution return.
- Why no material first-party path remains: Tools and context hooks serve one session. Host protocol is generic and supplies no unit-specific coordination.

## S3 — Inside-and-now control

- State: —
- Function: Potential whole-current control of active work, resources and commitments.
- Disturbance / variety regulated: Repeated provider errors, context pressure, local failed tools and user consent.
- Decisive decision or feedback right: No supported whole-current discretionary commitment loop. Operator can confirm a tool, inspect or resume a session and invoke compaction.
- Decision owner: User owns specific consent and CLI choices. Retry, budget and context modes follow configured behavior.
- Supporting / enforcement mechanisms: Retry and permission plugins, client cancellation, console status/context reports and resume.
- Closure path: Consent releases or blocks a particular call. A selected session or compaction updates the current conversation only.
- Boundary reachability: Optional permission plugin subscribes to tool call events. Session commands are available by CLI/REPL. None exposes oversight of several active productive commitments.
- Why this is / is not agent-owned: Per-tool confirmation, a status view and bounded history repair regulate local operations without a wider current control decision.
- Evidence: [crates/mini-harness/src/main.rs](https://github.com/isostress/mini-harness/blob/1f8265afe4a8f97fe237f240a63e3040f41fdd87/crates/mini-harness/src/main.rs) · [crates/mini-harness/src/agent.rs](https://github.com/isostress/mini-harness/blob/1f8265afe4a8f97fe237f240a63e3040f41fdd87/crates/mini-harness/src/agent.rs) · [crates/plugins/plugin-permission/src/lib.rs](https://github.com/isostress/mini-harness/blob/1f8265afe4a8f97fe237f240a63e3040f41fdd87/crates/plugins/plugin-permission/src/lib.rs) · [crates/plugins/plugin-retry/src/lib.rs](https://github.com/isostress/mini-harness/blob/1f8265afe4a8f97fe237f240a63e3040f41fdd87/crates/plugins/plugin-retry/src/lib.rs) · [docs/context-and-retry.md](https://github.com/isostress/mini-harness/blob/1f8265afe4a8f97fe237f240a63e3040f41fdd87/docs/context-and-retry.md) · [docs/audit-and-sessions.md](https://github.com/isostress/mini-harness/blob/1f8265afe4a8f97fe237f240a63e3040f41fdd87/docs/audit-and-sessions.md)
- Basis: structural
- Confidence: high
- Caveats: Pinned source and shipping boundaries were inspected. Live provider behavior was not exercised.

### Absence scope

- Surfaces inspected: Interactive and one-shot paths, status and usage, named sessions, confirmation and error/retry plugins.
- Plausible first-party paths checked: Checked whole-session oversight, operator intervention, resource decisions and purpose-specific hooks beyond per-call consent.
- Why no material first-party path remains: The supplied controls manage individual calls, context or startup settings. No mechanism governs a current work portfolio, active allocation or returned higher-recursion intervention.

## S3* — Complementary audit

- State: —
- Function: Potential complementary audit of operational claims with independent findings returned to control.
- Disturbance / variety regulated: A report may diverge from actual shell results or edits.
- Decisive decision or feedback right: The report crate formats recorded evidence. Registered hooks can observe/patch events, without a shipped independent product-audit actor or function-specific contract.
- Decision owner: Kernel and report library record/display. Bundled plugins provide tool and context facilities.
- Supporting / enforcement mechanisms: Append-only runtime event log, session/report export, provider and tool event hooks.
- Closure path: Recorded requests, responses and event information are exposed as queryable data. No audit judgment is delivered as a corrective instruction/admission event.
- Boundary reachability: Context/export command and report library are reachable. Plugins can be composed by a developer through generic hooks, but shipped default plugins do not close this function.
- Why this is / is not agent-owned: Full trace access and generic message patches do not establish claim-relative complementary evidence judgment and operational return.
- Evidence: [docs/audit-and-sessions.md](https://github.com/isostress/mini-harness/blob/1f8265afe4a8f97fe237f240a63e3040f41fdd87/docs/audit-and-sessions.md) · [PLUGINS.md](https://github.com/isostress/mini-harness/blob/1f8265afe4a8f97fe237f240a63e3040f41fdd87/PLUGINS.md) · [crates/mini-harness/src/agent.rs#L1053-L1227](https://github.com/isostress/mini-harness/blob/1f8265afe4a8f97fe237f240a63e3040f41fdd87/crates/mini-harness/src/agent.rs#L1053-L1227) · [crates/mini-harness-report/src/lib.rs](https://github.com/isostress/mini-harness/blob/1f8265afe4a8f97fe237f240a63e3040f41fdd87/crates/mini-harness-report/src/lib.rs) · [crates/mini-harness/tests/acceptance_audit_session.rs](https://github.com/isostress/mini-harness/blob/1f8265afe4a8f97fe237f240a63e3040f41fdd87/crates/mini-harness/tests/acceptance_audit_session.rs)
- Basis: structural
- Confidence: high
- Caveats: Pinned source and shipping boundaries were inspected. Live provider behavior was not exercised.

### Absence scope

- Surfaces inspected: Report/export, request and result logging, event patch hooks, plugin manifests and tests.
- Plausible first-party paths checked: Checked whether a shipped mode reads alternative operational evidence, judges product correctness and sends findings to a legitimate operating owner.
- Why no material first-party path remains: Exports are observational and generic events are extensible. No first-party specific audit actor/constructor and returned corrective decision is bound.

## S4 — Outside-and-then intelligence

- State: —
- Function: Potential sensing and adaptation of future operational capability.
- Disturbance / variety regulated: Changing provider conditions or future user work may call for durable new capabilities.
- Decisive decision or feedback right: A summary model selects retained information and retry code adjusts request timing, but no external signal leads to a chosen/adopted future ability.
- Decision owner: Developer/operator installs or configures plugins. Model chooses summary content only.
- Supporting / enforcement mechanisms: Default summary plugin, reversible compression, retry policy and startup discovery.
- Closure path: Persisted compaction alters later context, and configuration supplies installed abilities. No first-party prospective capability change decision is returned.
- Boundary reachability: Runtime applies documented bundle startup and context hooks. Summary is concretely reachable and scoped to earlier history.
- Why this is / is not agent-owned: Conversation memory and configurable extension points are not an organizational future-capability adaptation path.
- Evidence: [docs/context-and-retry.md](https://github.com/isostress/mini-harness/blob/1f8265afe4a8f97fe237f240a63e3040f41fdd87/docs/context-and-retry.md) · [docs/configuration.md](https://github.com/isostress/mini-harness/blob/1f8265afe4a8f97fe237f240a63e3040f41fdd87/docs/configuration.md) · [PLUGINS.md](https://github.com/isostress/mini-harness/blob/1f8265afe4a8f97fe237f240a63e3040f41fdd87/PLUGINS.md) · [crates/mini-harness/src/plugin_host.rs](https://github.com/isostress/mini-harness/blob/1f8265afe4a8f97fe237f240a63e3040f41fdd87/crates/mini-harness/src/plugin_host.rs) · [crates/plugins/plugin-ctx-summary/src/lib.rs](https://github.com/isostress/mini-harness/blob/1f8265afe4a8f97fe237f240a63e3040f41fdd87/crates/plugins/plugin-ctx-summary/src/lib.rs) · [crates/mini-harness/src/session.rs](https://github.com/isostress/mini-harness/blob/1f8265afe4a8f97fe237f240a63e3040f41fdd87/crates/mini-harness/src/session.rs)
- Basis: structural
- Confidence: high
- Caveats: Pinned source and shipping boundaries were inspected. Live provider behavior was not exercised.

### Absence scope

- Surfaces inspected: Summary/truncation/retry hooks, enable/disable precedence, CLI and plugin discovery.
- Plausible first-party paths checked: Checked whether telemetry or observed future conditions prompt selection and adoption of durable new abilities.
- Why no material first-party path remains: Context changes retain task information. Plugin installation/configuration is an external input, without a supplied future decision loop.

## S5 — Policy and identity

- State: —
- Function: Potential ultimate-policy or identity deliberation.
- Disturbance / variety regulated: Disagreement about overall operating mandate and allowed organizational behavior.
- Decisive decision or feedback right: No first-party identity-level matter is routed to an authority and returned.
- Decision owner: Caller sets startup configuration and may allow a tool. Developer defines plugin protocol and defaults.
- Supporting / enforcement mechanisms: Config-based plugin list, permission tool confirmation and provider settings.
- Closure path: Startup configuration and local allow/deny decisions affect calls, without a governing purpose decision flow.
- Boundary reachability: REPL commands and plugin UI confirm surface are available for operations, with no supported policy issue handling.
- Why this is / is not agent-owned: Authorization at a selected tool or startup mode does not by itself establish identity and policy decision closure.
- Evidence: [README.md](https://github.com/isostress/mini-harness/blob/1f8265afe4a8f97fe237f240a63e3040f41fdd87/README.md) · [docs/configuration.md](https://github.com/isostress/mini-harness/blob/1f8265afe4a8f97fe237f240a63e3040f41fdd87/docs/configuration.md) · [docs/context-and-retry.md](https://github.com/isostress/mini-harness/blob/1f8265afe4a8f97fe237f240a63e3040f41fdd87/docs/context-and-retry.md) · [crates/mini-harness/src/main.rs](https://github.com/isostress/mini-harness/blob/1f8265afe4a8f97fe237f240a63e3040f41fdd87/crates/mini-harness/src/main.rs) · [crates/plugins/plugin-permission/src/lib.rs](https://github.com/isostress/mini-harness/blob/1f8265afe4a8f97fe237f240a63e3040f41fdd87/crates/plugins/plugin-permission/src/lib.rs) · [PLUGINS.md](https://github.com/isostress/mini-harness/blob/1f8265afe4a8f97fe237f240a63e3040f41fdd87/PLUGINS.md)
- Basis: structural
- Confidence: high
- Caveats: Pinned source and shipping boundaries were inspected. Live provider behavior was not exercised.

### Absence scope

- Surfaces inspected: CLI modes and configuration, permission manifest/hook and confirmation behavior, plugin contracts.
- Plausible first-party paths checked: Checked whether the operator's prompt or plugin configuration receives a genuine identity/policy question and returns an authoritative governing decision.
- Why no material first-party path remains: Local choices govern individual tasks and tools and startup settings. No explicit policy feedback mechanism is supplied.

## Recursion

Separate plugin processes satisfy execution and extension contracts for one Agent. Their existence does not establish nested viable organizations.

## Variety and escalation

The run loop handles local results and plugin/provider failures, bounded by steps, retries and available tools. Context functions keep a smaller projected history under limits. Session records and explicit errors inform the operator. They do not form a separate autonomous escalation channel.

## Evidence gaps

Reviewed the immutable pinned source, bundled manifests, documentation and mocked acceptance test definitions. The live provider, candidate tests and plugin installation were not executed. The documented permission option and process boundaries are functional evidence only. No credit was assigned to unshipped plugins.
