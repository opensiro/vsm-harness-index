---
harness_id: noegenesis-harness
project_name: Noegenesis Harness
repository: https://github.com/noegenesis-lab/harness
review_ref: 8297e742a3a7757b14e27300d93a944acfeb3122
reviewed_at: 2026-12-08
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: —
autonomy_s3: A
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---

# Noegenesis Harness

## Review boundary

- System in focus: Persistent wakeup and delegation extensions installed in supported agent hosts.
- Purpose and identity: Supply selective attention to external events and maintain multi-turn delegated work.
- Relevant environment: Pi, DeepSeek Harness or Antigravity host, local tools and event sources, and child runtimes.
- Standard-distribution boundary: Shared TypeScript core and host packages as wired by the repository. Host model/CLI implementations are external dependencies.
- Credited operating / distribution surfaces: Wakeup and delegation services, persistent repositories, adapter tool registration and host dispatch.
- Adjacent first-party surfaces excluded from ownership: Test drivers, example integrations and the development/release process.
- First-party operating / deployment modes considered: Pi extension, DSH plugin and Antigravity sidecar/MCP packaging, with host-specific capabilities observed in source.
- Recursion level: One installed host extension and its current delegated commitments.
- Reviewed revision: [8297e742a3a7757b14e27300d93a944acfeb3122](https://github.com/noegenesis-lab/harness/tree/8297e742a3a7757b14e27300d93a944acfeb3122)
- Observation date: 2026-12-08
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The core keeps wakeup rules, event evaluation and delegation state. Host adapters register the management tools, receive session hooks and return work into the active host's operational context.

## Operational model

A host agent chooses when to create rules and delegate. Rules turn event input into a staged or active response. A child turn settles durably and can wake the host for further decisions.

## S1 — Operations

- State: A
- Function: Operate persistent event monitoring and respond with scoped host turns or delegated work.
- Disturbance / variety regulated: Incoming events and tool/child outcomes differ in urgency and meaning.
- Decisive decision or feedback right: Choose relevant sources, executable decision rules and operational follow-up.
- Decision owner: The host model agent using the installed extension tools.
- Supporting / enforcement mechanisms: Persistent rules, script runners, per-host dispatch and delegation records.
- Closure path: The model creates a rule or starts delegated work, the extension persists and returns results, and the model responds in a subsequent host turn.
- Boundary reachability: The Pi, DSH and Antigravity integrations register operational tools with host agents. The SDK core alone is not the assessed installed mode.
- Why this is / is not agent-owned: The model supplies rules and objectives. Scripts deliver consequences under those rules. The external host supplies the model runtime, while the plugin supplies its operating tools and feedback.
- Evidence: [packages/pi/src/pi-extension.ts](https://github.com/noegenesis-lab/harness/blob/8297e742a3a7757b14e27300d93a944acfeb3122/packages/pi/src/pi-extension.ts), [packages/dsh/src/cordis-plugin.ts](https://github.com/noegenesis-lab/harness/blob/8297e742a3a7757b14e27300d93a944acfeb3122/packages/dsh/src/cordis-plugin.ts), [packages/agy/src/mcp-server.ts](https://github.com/noegenesis-lab/harness/blob/8297e742a3a7757b14e27300d93a944acfeb3122/packages/agy/src/mcp-server.ts), [packages/core/src/tools/tool-specs.ts](https://github.com/noegenesis-lab/harness/blob/8297e742a3a7757b14e27300d93a944acfeb3122/packages/core/src/tools/tool-specs.ts), [packages/core/src/services/wakeup-service.ts](https://github.com/noegenesis-lab/harness/blob/8297e742a3a7757b14e27300d93a944acfeb3122/packages/core/src/services/wakeup-service.ts), [packages/core/src/services/delegation-service.ts](https://github.com/noegenesis-lab/harness/blob/8297e742a3a7757b14e27300d93a944acfeb3122/packages/core/src/services/delegation-service.ts)
- Confidence: High
- Caveats: Capability depends on the selected host and compatible backing drivers.
- Basis: Static inspection of pinned first-party source and supported runtime wiring.

## S2 — Coordination

- State: —
- Function: Coordinate distinct S1 lanes against each other's interference.
- Disturbance / variety regulated: Delegated work can overlap or compete for shared artifacts.
- Decisive decision or feedback right: No first-party function-specific return decision established.
- Decision owner: No in-boundary owner established.
- Supporting / enforcement mechanisms: Per-delegation locking, drivers, groups and settlement notifications.
- Closure path: No qualifying closure in the shipped plugin surfaces.
- Why this is / is not agent-owned: Grouping conveys completion. No peer collision feedback that reconciles a conflicting claim or changes peer behaviour is wired.
- Evidence: [packages/core/src/services/delegation-service.ts](https://github.com/noegenesis-lab/harness/blob/8297e742a3a7757b14e27300d93a944acfeb3122/packages/core/src/services/delegation-service.ts), [packages/core/src/domain/builtin-triggers.ts](https://github.com/noegenesis-lab/harness/blob/8297e742a3a7757b14e27300d93a944acfeb3122/packages/core/src/domain/builtin-triggers.ts), [packages/core/src/tools/delegation-tool-specs.ts](https://github.com/noegenesis-lab/harness/blob/8297e742a3a7757b14e27300d93a944acfeb3122/packages/core/src/tools/delegation-tool-specs.ts)
- Confidence: Medium
- Caveats: The finding is limited to these shipped integrations.
- Basis: Static inspection of pinned first-party source and supported runtime wiring.

### Absence scope

- Surfaces inspected: Delegation launch, driver behavior, persisted statuses, group events and parent tools.
- Plausible first-party paths checked: Checked queued turns, group settlement, locking and steering routes.
- Why no material first-party path remains: The plugin serializes each record and notifies a parent. No supplied cross-unit resource/patch arbitration rule or feedback loop exists beyond parent management.

## S3 — Inside-and-now control

- State: A
- Function: Intervene in outstanding commitments across the current host delegation portfolio.
- Disturbance / variety regulated: Child turns fail, remain active, or return incomplete work that warrants a new commitment.
- Decisive decision or feedback right: Inspect the active group and choose to abort, cancel, close or send follow-up work.
- Decision owner: The host model agent with the installed delegation tools.
- Supporting / enforcement mechanisms: Persistent record collection, failure and settlement events, group filtering and model-callable intervention methods.
- Closure path: Settlement wakes the host or becomes readable output. The host can inspect current commitments, decide to redirect or cancel them, and the service applies the decision to current execution.
- Boundary reachability: Delegation management is explicitly registered and has live service handlers in the assessed host extensions.
- Why this is / is not agent-owned: The host selects the intervention and its target. The adapter executes that decision.
- Evidence: [packages/pi/src/pi-extension.ts](https://github.com/noegenesis-lab/harness/blob/8297e742a3a7757b14e27300d93a944acfeb3122/packages/pi/src/pi-extension.ts), [packages/core/src/services/delegation-service.ts](https://github.com/noegenesis-lab/harness/blob/8297e742a3a7757b14e27300d93a944acfeb3122/packages/core/src/services/delegation-service.ts#L693-L766), [packages/core/src/tools/delegation-tool-specs.ts](https://github.com/noegenesis-lab/harness/blob/8297e742a3a7757b14e27300d93a944acfeb3122/packages/core/src/tools/delegation-tool-specs.ts#L220-L307), [packages/core/src/domain/builtin-triggers.ts](https://github.com/noegenesis-lab/harness/blob/8297e742a3a7757b14e27300d93a944acfeb3122/packages/core/src/domain/builtin-triggers.ts)
- Confidence: Medium
- Caveats: The claim covers the installed delegation portfolio. Host-wide process administration and human control beyond the tool path are outside scope.
- Basis: Static inspection of pinned first-party source and supported runtime wiring.
- Whole-system current view: The host agent can list persisted delegations, filter by group or state and read outcomes, including failures.
- Current-control decision scope: Change outstanding work by aborting an active turn, cancelling/closing a delegation, or issuing a further turn.

## S3* — Complementary audit

- State: —
- Function: Independently verify a claim about delivered work.
- Disturbance / variety regulated: A successful child report may omit a material defect.
- Decisive decision or feedback right: No first-party function-specific return decision established.
- Decision owner: No in-boundary owner established.
- Supporting / enforcement mechanisms: Session and turn records, full delegated output and generic child launches.
- Closure path: No qualifying closure in the shipped plugin surfaces.
- Why this is / is not agent-owned: A second child could be instructed to audit, but the ordinary output path has no audit-specific independent evidence access or findings return.
- Evidence: [packages/core/src/services/delegation-service.ts](https://github.com/noegenesis-lab/harness/blob/8297e742a3a7757b14e27300d93a944acfeb3122/packages/core/src/services/delegation-service.ts), [packages/core/src/tools/delegation-tool-specs.ts](https://github.com/noegenesis-lab/harness/blob/8297e742a3a7757b14e27300d93a944acfeb3122/packages/core/src/tools/delegation-tool-specs.ts), [packages/core/src/services/wakeup-service.ts](https://github.com/noegenesis-lab/harness/blob/8297e742a3a7757b14e27300d93a944acfeb3122/packages/core/src/services/wakeup-service.ts)
- Confidence: Medium
- Caveats: The finding is limited to these shipped integrations.
- Basis: Static inspection of pinned first-party source and supported runtime wiring.

### Absence scope

- Surfaces inspected: Child tools, result persistence, full output readback, builtin notifications and driver start.
- Plausible first-party paths checked: Checked whether an independent reviewer route is installed or whether readback crosses an evidence boundary.
- Why no material first-party path remains: The preserved output is the ordinary result of the same delegated action. A separate verifier and effect on acceptance require caller composition.

## S4 — Outside-and-then intelligence

- State: —
- Function: Use outside evidence to assess a future change in organizational capability.
- Disturbance / variety regulated: Signals might justify new capabilities or structural changes.
- Decisive decision or feedback right: No first-party function-specific return decision established.
- Decision owner: No in-boundary owner established.
- Supporting / enforcement mechanisms: Agent-authored wakeup scripts, persisted rules, tool-driven updates and dynamic delays.
- Closure path: No qualifying closure in the shipped plugin surfaces.
- Why this is / is not agent-owned: The shipped tools can change future trigger behavior, but no prospective comparison, forecast or capability decision process is tied to those changes.
- Evidence: [packages/core/src/services/wakeup-service.ts](https://github.com/noegenesis-lab/harness/blob/8297e742a3a7757b14e27300d93a944acfeb3122/packages/core/src/services/wakeup-service.ts), [packages/core/src/tools/tool-specs.ts](https://github.com/noegenesis-lab/harness/blob/8297e742a3a7757b14e27300d93a944acfeb3122/packages/core/src/tools/tool-specs.ts), [packages/core/src/domain/builtin-triggers.ts](https://github.com/noegenesis-lab/harness/blob/8297e742a3a7757b14e27300d93a944acfeb3122/packages/core/src/domain/builtin-triggers.ts)
- Confidence: Medium
- Caveats: The finding is limited to these shipped integrations.
- Basis: Static inspection of pinned first-party source and supported runtime wiring.

### Absence scope

- Surfaces inspected: Wakeup evaluators, tool APIs, event sources, dynamic scheduling and rule persistence.
- Plausible first-party paths checked: Checked whether external feeds or child results enter a shipped prospective adaptation mode.
- Why no material first-party path remains: Turning signals into prompts or changing a timeout/rule is operational configuration. A function-specific prospective judgment and return remain supplied by a caller.

## S5 — Policy and identity

- State: —
- Function: Resolve identity or ultimate-policy choices.
- Disturbance / variety regulated: New situations can call the scope of host authority into question.
- Decisive decision or feedback right: No first-party function-specific return decision established.
- Decision owner: No in-boundary owner established.
- Supporting / enforcement mechanisms: Host permissions, rule management and optional guardrail limits.
- Closure path: No qualifying closure in the shipped plugin surfaces.
- Why this is / is not agent-owned: Editing an attention rule or a delegation does not resolve an ultimate-policy question at this recursion.
- Evidence: [packages/pi/src/pi-extension.ts](https://github.com/noegenesis-lab/harness/blob/8297e742a3a7757b14e27300d93a944acfeb3122/packages/pi/src/pi-extension.ts), [packages/dsh/src/cordis-plugin.ts](https://github.com/noegenesis-lab/harness/blob/8297e742a3a7757b14e27300d93a944acfeb3122/packages/dsh/src/cordis-plugin.ts), [packages/core/src/tools/tool-specs.ts](https://github.com/noegenesis-lab/harness/blob/8297e742a3a7757b14e27300d93a944acfeb3122/packages/core/src/tools/tool-specs.ts), [packages/core/src/tools/delegation-tool-specs.ts](https://github.com/noegenesis-lab/harness/blob/8297e742a3a7757b14e27300d93a944acfeb3122/packages/core/src/tools/delegation-tool-specs.ts)
- Confidence: Medium
- Caveats: The finding is limited to these shipped integrations.
- Basis: Static inspection of pinned first-party source and supported runtime wiring.

### Absence scope

- Surfaces inspected: Plugin setup, tool rights, persisted rule configuration and driver selection.
- Plausible first-party paths checked: Checked script management, delegation scope and operator configuration.
- Why no material first-party path remains: The installed extension executes bounded host decisions and contains no authoritative identity-policy exception flow.

## Recursion

The host extension can run work inside child sessions through shipped drivers, but their general organizational capabilities stay with their runtime.

## Variety and escalation

Rule filters and safeguards attenuate event volume. Child failures and settlements return to the host, which may intervene in outstanding work.

## Evidence gaps

This is a source assessment. No live host agents, child processes or model providers were run.
