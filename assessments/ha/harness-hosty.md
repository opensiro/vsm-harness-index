---
harness_id: harness-hosty
project_name: Harness (Hosty)
repository: https://github.com/alex-de-haas/harness
review_ref: 413b84c814dc64b72f264f896e15db0a93c661d1
reviewed_at: 2026-12-15
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: excluded-no-agentic-vsm
autonomy_s1: —
autonomy_s2: —
autonomy_s3: —
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---
# Harness (Hosty)

## Review boundary

- System in focus: The shipped haas.harness chat application, not the Hosty platform plus independently installed providers.
- Purpose and identity: Self-hosted chat, durable queue and native external agent session access.
- Relevant environment: Hosty Core, independently installed Agent v2 providers, authenticated user and external native sessions.
- Standard-distribution boundary: Rust web backend, React client, SQLite queue, provider adapters and output handling; external agent providers own their connections and native sessions.
- Credited operating / distribution surfaces: App manifest, queue engine, provider discovery, chat controls, snapshot and output processing.
- Adjacent first-party surfaces excluded from ownership: CI, browser fixtures, release management and developer tests; external Core SDK and agent providers excluded from ownership.
- First-party operating / deployment modes considered: Installed Docker or development runtime, chat start/resume, provider/profile changes, queue/cancel, in-run questions and output transfer, draft handoff.
- Recursion level: One chat client application, not composed Hosty + agent-provider deployment.
- Reviewed revision: 413b84c814dc64b72f264f896e15db0a93c661d1
- Observation date: 2026-12-15
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

README explicitly identifies a self-hosted chat client and states that agent providers run independently and own their connections. The first-party Rust engine claims a durable user job, resolves a provider, forms a start/resume command and obtains snapshots through the Agent v2 interface. Queue admission uses transactional per-user caps and external busy signals. Output retrieval and draft finalization manage transport and chat continuity. No native model/tool/observation recurrence is supplied in this application; removing the external providers removes the open-ended task actor. [README.md](https://github.com/alex-de-haas/harness/blob/413b84c814dc64b72f264f896e15db0a93c661d1/README.md#L3-L22); [apps/harness/src/engine.rs](https://github.com/alex-de-haas/harness/blob/413b84c814dc64b72f264f896e15db0a93c661d1/apps/harness/src/engine.rs#L59-L88); [apps/harness/src/engine.rs](https://github.com/alex-de-haas/harness/blob/413b84c814dc64b72f264f896e15db0a93c661d1/apps/harness/src/engine.rs#L134-L238); [apps/harness/manifest.json](https://github.com/alex-de-haas/harness/blob/413b84c814dc64b72f264f896e15db0a93c661d1/apps/harness/manifest.json).

## Operational model

User submits a message and selects an installed provider. Client queues, dispatches and observes the external native run, relays user decisions and stores outputs. Semantic action selection belongs to the provider, so first-party autonomous S1 does not close. The appropriate canonical disposition is excluded-no-agentic-vsm for this repository boundary, not a judgment about the composed platform or external agents.

## S1 — Operations

- State: —
- Function: Chat client delegates open-ended task execution to independently installed Agent v2 providers.
- Disturbance / variety regulated: User requests, provider/session availability and durable delivery.
- Decisive decision or feedback right: Choose semantic actions and next actions from tool results.
- Decision owner: External agent provider; user supplies request and selection.
- Supporting / enforcement mechanisms: Queue, provider binding, start/resume calls and snapshot storage.
- Closure path: User message → client command → external provider's agent run → client stores snapshot and displays results.
- Why this is / is not agent-owned: Client never owns the model/tool recurrence; removing providers leaves a queue and chat client, not autonomous task execution.
- Evidence: [README.md](https://github.com/alex-de-haas/harness/blob/413b84c814dc64b72f264f896e15db0a93c661d1/README.md#L3-L16); [apps/harness/src/engine.rs](https://github.com/alex-de-haas/harness/blob/413b84c814dc64b72f264f896e15db0a93c661d1/apps/harness/src/engine.rs#L134-L165); [apps/harness/src/engine.rs](https://github.com/alex-de-haas/harness/blob/413b84c814dc64b72f264f896e15db0a93c661d1/apps/harness/src/engine.rs#L168-L238); [apps/harness/manifest.json](https://github.com/alex-de-haas/harness/blob/413b84c814dc64b72f264f896e15db0a93c661d1/apps/harness/manifest.json)
- Basis: structural
- Confidence: high
- Caveats: External provider autonomy is not inherited by the first-party client.

### Absence scope

- Surfaces inspected: Provider discovery, manifest, native-session admission and snapshot polling.
- Plausible first-party paths checked: Native session start/resume, queued prompts and output processing.
- Why no material first-party path remains: The task actor is independently installed; the first-party code makes transport and state transitions only.

## S2 — Coordination

- State: —
- Function: Run admission and serialized chat queues; no first-party inter-S1 agent coordination.
- Disturbance / variety regulated: Concurrent provider/session use and queued messages.
- Decisive decision or feedback right: No qualifying decision over conflicting first-party S1 commitments.
- Decision owner: Deterministic queue and external provider availability.
- Supporting / enforcement mechanisms: SQLite claims, per-user caps, busy retry and one active job per chat.
- Closure path: Queue retries when capacity is available; provider executes the task.
- Why this is / is not agent-owned: The mechanisms constrain external runs rather than coordinate locally owned autonomous S1 units.
- Evidence: [apps/harness/src/engine.rs](https://github.com/alex-de-haas/harness/blob/413b84c814dc64b72f264f896e15db0a93c661d1/apps/harness/src/engine.rs#L8-L55); [apps/harness/src/engine.rs](https://github.com/alex-de-haas/harness/blob/413b84c814dc64b72f264f896e15db0a93c661d1/apps/harness/src/engine.rs#L59-L88); [apps/harness/src/engine.rs](https://github.com/alex-de-haas/harness/blob/413b84c814dc64b72f264f896e15db0a93c661d1/apps/harness/src/engine.rs#L216-L238)
- Basis: structural
- Confidence: high
- Caveats: External provider autonomy is not inherited by the first-party client.

### Absence scope

- Surfaces inspected: Queue engine, transaction, provider admission and retry.
- Plausible first-party paths checked: Per-chat sequencing, per-user concurrency caps and capacity errors.
- Why no material first-party path remains: Deterministic admission does not supply cross-S1 interference regulation and no first-party S1 is established.

## S3 — Inside-and-now control

- State: —
- Function: Operator run management, not a supplied agent-owned current-control function.
- Disturbance / variety regulated: Running external sessions, provider selection, interruption and user limits.
- Decisive decision or feedback right: User selects provider and may stop runs; no qualifying system-level commitment decision.
- Decision owner: User and deterministic scheduler.
- Supporting / enforcement mechanisms: Profiles, cancellation, provider capacity and queue limits.
- Closure path: Cancellation reaches external provider; snapshots report status.
- Why this is / is not agent-owned: Local run controls over external tasks do not establish agentic S3 or qualifying parent S3 at this boundary.
- Evidence: [README.md](https://github.com/alex-de-haas/harness/blob/413b84c814dc64b72f264f896e15db0a93c661d1/README.md#L9-L16); [apps/harness/src/engine.rs](https://github.com/alex-de-haas/harness/blob/413b84c814dc64b72f264f896e15db0a93c661d1/apps/harness/src/engine.rs#L59-L88); [apps/harness/src/engine.rs](https://github.com/alex-de-haas/harness/blob/413b84c814dc64b72f264f896e15db0a93c661d1/apps/harness/src/engine.rs#L147-L165)
- Basis: structural
- Confidence: high
- Caveats: External provider autonomy is not inherited by the first-party client.

### Absence scope

- Surfaces inspected: Run queue, user selection, profile and cancellation paths.
- Plausible first-party paths checked: Stop/resume, model selection, per-user run cap and approval relay.
- Why no material first-party path remains: These regulate external task hosting and transport; no supplied whole-system agentic control actor.

## S3* — Complementary audit

- State: —
- Function: Snapshot viewing and file-integrity validation, not independent outcome audit.
- Disturbance / variety regulated: Run visibility and corrupted output transfers.
- Decisive decision or feedback right: No independent task-claim verification decision returned to control.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Run snapshots, tool summaries, file checks and UI.
- Closure path: Transport checks establish output integrity and snapshots expose external run state.
- Why this is / is not agent-owned: Displaying provider reports or hashing files is not independent task audit.
- Evidence: [README.md](https://github.com/alex-de-haas/harness/blob/413b84c814dc64b72f264f896e15db0a93c661d1/README.md#L13-L22); [apps/harness/src/engine.rs](https://github.com/alex-de-haas/harness/blob/413b84c814dc64b72f264f896e15db0a93c661d1/apps/harness/src/engine.rs#L134-L165); [apps/harness/src/engine.rs](https://github.com/alex-de-haas/harness/blob/413b84c814dc64b72f264f896e15db0a93c661d1/apps/harness/src/engine.rs#L235-L238)
- Basis: structural
- Confidence: high
- Caveats: External provider autonomy is not inherited by the first-party client.

### Absence scope

- Surfaces inspected: Snapshot polling, output integrity and chat history.
- Plausible first-party paths checked: Tool-summary review, file hash checking and user approval.
- Why no material first-party path remains: These verify transport or present external claims, without a complementary audit/control return.

## S4 — Outside-and-then intelligence

- State: —
- Function: No supplied prospective capability adaptation function.
- Disturbance / variety regulated: Changing external provider availability and releases.
- Decisive decision or feedback right: No future organizational adaptation decision.
- Decision owner: Operator selects providers and applies updates.
- Supporting / enforcement mechanisms: Provider discovery, profiles and preview release workflow.
- Closure path: Selection changes next native session; operator update installs code.
- Why this is / is not agent-owned: Selection and updates are operational configuration and external maintenance.
- Evidence: [README.md](https://github.com/alex-de-haas/harness/blob/413b84c814dc64b72f264f896e15db0a93c661d1/README.md#L9-L16); [README.md](https://github.com/alex-de-haas/harness/blob/413b84c814dc64b72f264f896e15db0a93c661d1/README.md#L32-L52); [apps/harness/src/engine.rs](https://github.com/alex-de-haas/harness/blob/413b84c814dc64b72f264f896e15db0a93c661d1/apps/harness/src/engine.rs#L110-L132)
- Basis: structural
- Confidence: high
- Caveats: External provider autonomy is not inherited by the first-party client.

### Absence scope

- Surfaces inspected: Provider discovery, profiles, release/update workflow and context transfer.
- Plausible first-party paths checked: Switching providers, detecting availability and applying preview updates.
- Why no material first-party path remains: No model-owned environmental assessment and prospective organizational adaptation loop.

## S5 — Policy and identity

- State: —
- Function: No supplied ultimate-policy governance loop.
- Disturbance / variety regulated: Application identity, user authorization and permissions.
- Decisive decision or feedback right: No qualifying identity-level decision-return.
- Decision owner: Host and administrator provide identity/permissions.
- Supporting / enforcement mechanisms: Manifest, Core authentication and application identity validation.
- Closure path: Host configuration constrains client operation.
- Why this is / is not agent-owned: Authentication and fixed application identity are not an agentic S5 loop.
- Evidence: [apps/harness/manifest.json](https://github.com/alex-de-haas/harness/blob/413b84c814dc64b72f264f896e15db0a93c661d1/apps/harness/manifest.json); [README.md](https://github.com/alex-de-haas/harness/blob/413b84c814dc64b72f264f896e15db0a93c661d1/README.md#L3-L16); [README.md](https://github.com/alex-de-haas/harness/blob/413b84c814dc64b72f264f896e15db0a93c661d1/README.md#L63-L65)
- Basis: structural
- Confidence: high
- Caveats: External provider autonomy is not inherited by the first-party client.

### Absence scope

- Surfaces inspected: Manifest, authentication, installed app validation and user settings.
- Plausible first-party paths checked: Host identity, permission grants and profile selection.
- Why no material first-party path remains: Fixed configuration and external administrative authority do not establish a first-party policy loop.

## Recursion

The declared system is the client. A wider Hosty installation can contain autonomous providers, but that is a different boundary and is not credited here.

## Variety and escalation

Durable retries, capacity gates, status snapshots, cancellation and user approvals manage hosting disturbances. No separate agent-owned organizational escalation loop is established.

## Evidence gaps

Pinned source review only; no live provider deployment or independent audit. Exclusion is boundary-specific, not a claim that external agent providers cannot be agentic. No upstream code redistributed.
