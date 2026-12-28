---
harness_id: necro-agent
project_name: Necro Agent
repository: https://github.com/dneuhaus76/necro-agent
review_ref: 69f39ee523882f9f8ad8ceed772c5b859ed96a99
reviewed_at: 2026-12-20
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: C
autonomy_s3: —
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---

# Necro Agent

## Review boundary

- System in focus: NECRO terminal coding runtime plus its opt-in peer cluster sharing a workspace.
- Purpose and identity: Perform model-directed local coding tasks and delegated peer turns.
- Relevant environment: Operator, model endpoints, worktree/files, sibling containers, optional Telegram.
- Standard-distribution boundary: necro.py, shipped Python stdlib modules, documented remote peer mode. External models and Telegram are transports/services.
- Credited operating / distribution surfaces: TurnMixin, Agent, peer tool/API, file locks and dialog/queue, operator status and model commands.
- Adjacent first-party surfaces excluded from ownership: Repository maintainer and CI/test runner; regression tests corroborate structural claims but do not own runtime decisions.
- First-party operating / deployment modes considered: Local terminal, remote=true peer cluster including container shared directory; optional Telegram remote commands.
- Recursion level: Operating terminal session and cooperating peer cells.
- Reviewed revision: 69f39ee523882f9f8ad8ceed772c5b859ed96a99
- Observation date: 2026-12-20
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

A Python terminal UI instantiates Agent and TurnMixin. Streamed model tool calls are dispatched and results appended as tool messages; optional sibling API announces live sessions and can run a complete peer turn with its own tools/context. Peer queue, claim tree, dedup and shared per-file locks prevent concrete collisions; timeouts and caps are enforced locally. Operator commands can inspect the status and switch the model. [necro.py](https://github.com/dneuhaus76/necro-agent/blob/69f39ee523882f9f8ad8ceed772c5b859ed96a99/necro.py); [modules/core/turn.py](https://github.com/dneuhaus76/necro-agent/blob/69f39ee523882f9f8ad8ceed772c5b859ed96a99/modules/core/turn.py); [modules/core/agent.py](https://github.com/dneuhaus76/necro-agent/blob/69f39ee523882f9f8ad8ceed772c5b859ed96a99/modules/core/agent.py); [modules/io/api.py](https://github.com/dneuhaus76/necro-agent/blob/69f39ee523882f9f8ad8ceed772c5b859ed96a99/modules/io/api.py); [modules/io/tools.py](https://github.com/dneuhaus76/necro-agent/blob/69f39ee523882f9f8ad8ceed772c5b859ed96a99/modules/io/tools.py); [_docs/peer-mechanism.md](https://github.com/dneuhaus76/necro-agent/blob/69f39ee523882f9f8ad8ceed772c5b859ed96a99/_docs/peer-mechanism.md)

## Operational model

Each NECRO session is an S1 cell that selects tools from task and observations. A model may choose a peer and send a bounded task, which runs its own loop and returns result. Runtime handles specific race conditions in multi-session shared workspace and dispatch topology; it does not thereby own a whole-cluster managerial judgment.

## S1 — Operations

- State: A
- Function: Model-selected local and delegated coding actions.
- Disturbance / variety regulated: Task variation, workspace state and tool failures.
- Decisive decision or feedback right: Choose tool call, peer request, recovery or final answer.
- Decision owner: Model in native agent turn loop.
- Supporting / enforcement mechanisms: Streaming client, dispatcher, context compaction, time/step limits, process termination.
- Closure path: TurnMixin streams model outputs, runs calls, appends each tool result and reiterates or returns final message; peer results return as tool results.
- Boundary reachability: necro.py instantiates shipped Agent and TurnMixin; documented remote mode registers peer tool.
- Why this is / is not agent-owned: Without model, the native transport and tools cannot select task-dependent operations.
- Evidence: [necro.py](https://github.com/dneuhaus76/necro-agent/blob/69f39ee523882f9f8ad8ceed772c5b859ed96a99/necro.py); [modules/core/turn.py](https://github.com/dneuhaus76/necro-agent/blob/69f39ee523882f9f8ad8ceed772c5b859ed96a99/modules/core/turn.py); [modules/core/agent.py](https://github.com/dneuhaus76/necro-agent/blob/69f39ee523882f9f8ad8ceed772c5b859ed96a99/modules/core/agent.py); [modules/core/tool_dispatch.py](https://github.com/dneuhaus76/necro-agent/blob/69f39ee523882f9f8ad8ceed772c5b859ed96a99/modules/core/tool_dispatch.py); [_docs/architecture.md](https://github.com/dneuhaus76/necro-agent/blob/69f39ee523882f9f8ad8ceed772c5b859ed96a99/_docs/architecture.md)
- Basis: structural
- Confidence: high
- Caveats: Static source witness; no live provider execution.

## S2 — Coordination

- State: C
- Function: Attenuate shared-file lost updates and peer-dispatch/topology interference.
- Disturbance / variety regulated: Concurrent session edit read-modify-write races and direct dispatch to a grandchild already engaged by another peer.
- Decisive decision or feedback right: Exclusive serialization and scoped claim/return, with caller retry/reassignment on explicit conflict.
- Decision owner: First-party deterministic file_lock and peer claim API implement preselected rules; model selects tasks but not ownership of these rules. An autonomous coordination actor would require composition.
- Supporting / enforcement mechanisms: Per-path flock, atomic replacement, peer claim/release, in-flight dedup, busy queues and TTL.
- Closure path: Edits acquire a per-file lock before reading and writing; stale/missing anchors yield tool errors inviting re-read. Child claim removes grandchild from parent's routing list until release, explicit conflicted target returns error; next model tool selection receives it.
- Boundary reachability: Documented peer mode and ordinary write/edit tools use module file locks; claim path can run with multi-hop enabled.
- Why this is / is not agent-owned: Removing model leaves identical lock/claim enforcement — specific S2 substrate but not an agent-owned coordination choice.
- Distinct S1 units: Separate NECRO processes with full model/tool/action loops in a shared workspace.
- Inter-S1 disturbance: Lost update between peer edits and duplicate/overlapping peer chain dispatch.
- Attenuating coordination relation: Process-wide per-file exclusivity and child-claim exclusion.
- Feedback into subsequent S1 behaviour: Returned anchor error/claim exclusion constrains later peer and edit attempts; release restores target.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: Explicit race prevention and claim return paths are supplied, not merely a generic mailbox.
- Evidence: [modules/core/filelock.py](https://github.com/dneuhaus76/necro-agent/blob/69f39ee523882f9f8ad8ceed772c5b859ed96a99/modules/core/filelock.py); [modules/io/tools.py](https://github.com/dneuhaus76/necro-agent/blob/69f39ee523882f9f8ad8ceed772c5b859ed96a99/modules/io/tools.py); [modules/core/agent.py](https://github.com/dneuhaus76/necro-agent/blob/69f39ee523882f9f8ad8ceed772c5b859ed96a99/modules/core/agent.py); [modules/io/api.py](https://github.com/dneuhaus76/necro-agent/blob/69f39ee523882f9f8ad8ceed772c5b859ed96a99/modules/io/api.py); [test/test_peer_claims.py](https://github.com/dneuhaus76/necro-agent/blob/69f39ee523882f9f8ad8ceed772c5b859ed96a99/test/test_peer_claims.py); [test/test_concurrent_edit.py](https://github.com/dneuhaus76/necro-agent/blob/69f39ee523882f9f8ad8ceed772c5b859ed96a99/test/test_concurrent_edit.py)
- Basis: structural
- Confidence: high
- Caveats: Locks cover native file tools, not arbitrary shell writes; claims are best-effort, not a global atomic reservation.

## S3 — Inside-and-now control

- State: —
- Function: No material whole-cluster current-control authority established.
- Disturbance / variety regulated: Peer saturation, budget exhaustion and local stalled operations.
- Decisive decision or feedback right: Choose or revise whole-current resource/commitment policy on behalf of cooperating units.
- Decision owner: Each session owns local task and configured caps; peer target choice is delegation.
- Supporting / enforcement mechanisms: Peer liveness/busy status, per-receiver timeout, chain budget, watchdog and operator session status.
- Closure path: Timeout and queue status affect local return, but no whole-cluster authority can revise allocations or commitments from a current aggregate view.
- Why this is / is not agent-owned: Preselected enforcement and target selection do not establish S3.
- Evidence: [modules/core/agent.py](https://github.com/dneuhaus76/necro-agent/blob/69f39ee523882f9f8ad8ceed772c5b859ed96a99/modules/core/agent.py); [modules/core/turn.py](https://github.com/dneuhaus76/necro-agent/blob/69f39ee523882f9f8ad8ceed772c5b859ed96a99/modules/core/turn.py); [modules/core/supervisor.py](https://github.com/dneuhaus76/necro-agent/blob/69f39ee523882f9f8ad8ceed772c5b859ed96a99/modules/core/supervisor.py); [_docs/peer-mechanism.md](https://github.com/dneuhaus76/necro-agent/blob/69f39ee523882f9f8ad8ceed772c5b859ed96a99/_docs/peer-mechanism.md); [necro.py](https://github.com/dneuhaus76/necro-agent/blob/69f39ee523882f9f8ad8ceed772c5b859ed96a99/necro.py)
- Basis: structural
- Confidence: high
- Caveats: Static source witness; no live provider execution.

### Absence scope

- Surfaces inspected: modules/core/agent.py, modules/core/turn.py, modules/core/supervisor.py, _docs/peer-mechanism.md, necro.py
- Plausible first-party paths checked: Peer tree and busy status, chain budget, watchdog, /status and /stop operator controls.
- Why no material first-party path remains: Each receiver controls its own cap and queue; no function-specific whole-current discretionary regulator or returned parent decision is shipped.

## S3* — Complementary audit

- State: —
- Function: No complementary audit path establishing independent claim challenge and corrective control.
- Disturbance / variety regulated: Peer might report inaccurate implementation or verification.
- Decisive decision or feedback right: Commission independently scoped complementary evidence and act on its findings.
- Decision owner: No shipped audit-specific owner; caller can request a generic peer code review.
- Supporting / enforcement mechanisms: Tool trace, task results, read/grep/look, routine tests.
- Closure path: Peer ordinary result is fed to caller; no distinct audit mandate or required independent corrective feedback is provided.
- Why this is / is not agent-owned: A general-purpose peer can be prompted to audit, but generic delegation is insufficient for C.
- Evidence: [README.md](https://github.com/dneuhaus76/necro-agent/blob/69f39ee523882f9f8ad8ceed772c5b859ed96a99/README.md); [_docs/peer-mechanism.md](https://github.com/dneuhaus76/necro-agent/blob/69f39ee523882f9f8ad8ceed772c5b859ed96a99/_docs/peer-mechanism.md); [modules/core/agent.py](https://github.com/dneuhaus76/necro-agent/blob/69f39ee523882f9f8ad8ceed772c5b859ed96a99/modules/core/agent.py); [modules/core/turn.py](https://github.com/dneuhaus76/necro-agent/blob/69f39ee523882f9f8ad8ceed772c5b859ed96a99/modules/core/turn.py); [modules/core/sessiondb.py](https://github.com/dneuhaus76/necro-agent/blob/69f39ee523882f9f8ad8ceed772c5b859ed96a99/modules/core/sessiondb.py)
- Basis: structural
- Confidence: high
- Caveats: Static source witness; no live provider execution.

### Absence scope

- Surfaces inspected: README.md, _docs/peer-mechanism.md, modules/core/agent.py, modules/core/turn.py, modules/core/sessiondb.py
- Plausible first-party paths checked: Documented dependency audit/code-review examples, peer result protocol, local trace and storage.
- Why no material first-party path remains: Examples are operating tasks in peer loop, not a first-party complementary audit relationship over ordinary current-control reporting.

## S4 — Outside-and-then intelligence

- State: —
- Function: No differentiated externally prospective capability adaptation decision loop.
- Disturbance / variety regulated: Inference server capability changes and model choice.
- Decisive decision or feedback right: Form prospective alternatives based on environment and return accepted adaptation to current capability.
- Decision owner: Operator chooses named model; probe acquires details of selected model.
- Supporting / enforcement mechanisms: Provider/model metadata and thinking detection, /model switch and context re-probe.
- Closure path: New selected model is used for later inference and announced to peers; no prospective option generation or comparison preceding authoritative decision is supplied.
- Why this is / is not agent-owned: Current configuration and sensing chosen model details are not prospective S4.
- Evidence: [necro.py](https://github.com/dneuhaus76/necro-agent/blob/69f39ee523882f9f8ad8ceed772c5b859ed96a99/necro.py); [modules/core/probe.py](https://github.com/dneuhaus76/necro-agent/blob/69f39ee523882f9f8ad8ceed772c5b859ed96a99/modules/core/probe.py); [modules/core/providers.py](https://github.com/dneuhaus76/necro-agent/blob/69f39ee523882f9f8ad8ceed772c5b859ed96a99/modules/core/providers.py); [modules/core/config.py](https://github.com/dneuhaus76/necro-agent/blob/69f39ee523882f9f8ad8ceed772c5b859ed96a99/modules/core/config.py); [_docs/peer-mechanism.md](https://github.com/dneuhaus76/necro-agent/blob/69f39ee523882f9f8ad8ceed772c5b859ed96a99/_docs/peer-mechanism.md)
- Basis: structural
- Confidence: high
- Caveats: Static source witness; no live provider execution.

### Absence scope

- Surfaces inspected: necro.py, modules/core/probe.py, modules/core/providers.py, modules/core/config.py, _docs/peer-mechanism.md
- Plausible first-party paths checked: Background provider probes, /model information and manual switch, capability announcement.
- Why no material first-party path remains: Probes determine characteristics of selected model; no future-option assessment/acceptance loop distinct from operator configuration.

## S5 — Policy and identity

- State: —
- Function: No ultimate identity/policy adjudication route.
- Disturbance / variety regulated: Tension between tasks and permissions or peer constraints.
- Decisive decision or feedback right: Resolve system-purpose/ultimate-policy exception with binding return.
- Decision owner: Operator supplies task/config and controls transport/permissions.
- Supporting / enforcement mechanisms: Startup rules, remote settings, hop caps, peer role prefixes and user commands.
- Closure path: Constraints and tasks steer ordinary operation; no policy matter reaching and returning from ultimate authority is shown.
- Why this is / is not agent-owned: Config ownership and stop decisions alone are not S5.
- Evidence: [necro.py](https://github.com/dneuhaus76/necro-agent/blob/69f39ee523882f9f8ad8ceed772c5b859ed96a99/necro.py); [modules/bootstrap/settings.py](https://github.com/dneuhaus76/necro-agent/blob/69f39ee523882f9f8ad8ceed772c5b859ed96a99/modules/bootstrap/settings.py); [modules/core/config.py](https://github.com/dneuhaus76/necro-agent/blob/69f39ee523882f9f8ad8ceed772c5b859ed96a99/modules/core/config.py); [modules/core/agent.py](https://github.com/dneuhaus76/necro-agent/blob/69f39ee523882f9f8ad8ceed772c5b859ed96a99/modules/core/agent.py); [_docs/peer-mechanism.md](https://github.com/dneuhaus76/necro-agent/blob/69f39ee523882f9f8ad8ceed772c5b859ed96a99/_docs/peer-mechanism.md)
- Basis: structural
- Confidence: high
- Caveats: Static source witness; no live provider execution.

### Absence scope

- Surfaces inspected: necro.py, modules/bootstrap/settings.py, modules/core/config.py, modules/core/agent.py, _docs/peer-mechanism.md
- Plausible first-party paths checked: Static rules, remote enablement, tool list, parent/child prefixes and operator commands.
- Why no material first-party path remains: These are technical controls and operational intent, not shipped identity-level adjudication.

## Distributed OSS parent arrangement

Repository maintainers and upstream provider governance are excluded; multiple operators of peers do not establish whole-project parent authority.

## Self-hosted and non-human modes

Local single agent does not need S2. Optional remote cluster with native file tools and multi-hop claim supports the recorded constructor mode; separate containers are a security boundary only, not a VSM grade.

## Recursion

Peer's separate full operational loop demonstrates distinct S1 units; no complete recursive VSM closure inferred.

## Variety and escalation

Native locks, queue serialization, dedup, claim/release, bounded chain timeout and error results absorb inter-session disturbances; generic tool error is not itself algedonic signalling.

## Evidence gaps

Pinned source and regression test inspection only; no external model, container security or concurrent execution tests run. Direct shell writes may circumvent native file lock; no claims about production security.
