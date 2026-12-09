---
harness_id: tongs
project_name: Tongs
repository: https://github.com/midagedev/tongs
review_ref: 3575535d09048184de3d0224437c3c4588f93011
reviewed_at: 2026-12-09
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: —
autonomy_s3: —
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---
# Tongs

## Review boundary

- System in focus: Tongs Rust library and CLI, at the work-session recursion.
- Purpose and identity: Model-directed tasks with durable session history and workspace tools.
- Relevant environment: User tasks, local filesystem/shell, configured OpenAI-compatible endpoint, tool approvals and failures.
- Standard-distribution boundary: Shipped Rust core, engine, toolbox and CLI chat/run.
- Credited operating / distribution surfaces: Session, Harness, engine, toolbox, journal, terminal chat and approver.
- Adjacent first-party surfaces excluded from ownership: Fake provider, golden protocol fixtures, developer rules, design draft and CI.
- First-party operating / deployment modes considered: Configured tool-enabled terminal chat and library host; script-run path; no-tools mode.
- Recursion level: One operational session in the local harness, with library session management considered; not the host desktop product or development organization.
- Reviewed revision: 3575535d09048184de3d0224437c3c4588f93011
- Observation date: 2026-12-09
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The README says design first, but source implements chat and script CLI, a configurable OpenAI-compatible engine, a turn driver and built-in tools. Terminal chat constructs an approver and local shell executor, then opens or resumes a durable session. The tree is authoritative; logs, session viewer and pricing report its state. Jobs and compaction files are design stubs at this ref. See [README.md](https://github.com/midagedev/tongs/blob/3575535d09048184de3d0224437c3c4588f93011/README.md); [crates/tongs-cli/src/chat.rs](https://github.com/midagedev/tongs/blob/3575535d09048184de3d0224437c3c4588f93011/crates/tongs-cli/src/chat.rs); [crates/tongs-core/src/run/turn.rs](https://github.com/midagedev/tongs/blob/3575535d09048184de3d0224437c3c4588f93011/crates/tongs-core/src/run/turn.rs); [crates/tongs-core/src/run/harness.rs](https://github.com/midagedev/tongs/blob/3575535d09048184de3d0224437c3c4588f93011/crates/tongs-core/src/run/harness.rs); [crates/tongs-core/src/jobs.rs](https://github.com/midagedev/tongs/blob/3575535d09048184de3d0224437c3c4588f93011/crates/tongs-core/src/jobs.rs); [crates/tongs-core/src/compaction.rs](https://github.com/midagedev/tongs/blob/3575535d09048184de3d0224437c3c4588f93011/crates/tongs-core/src/compaction.rs).

## Operational model

The user gives a goal; the model selects work and follows returned tool results. The host chooses engine, workspace, limits and effect policy, and may approve or reject individual effects. Calls within an answer are serialized; branches are alternative histories rather than coordinated workers.

## S1 — Operations

- State: A
- Function: Complete model-directed tasks in the user's workspace.
- Disturbance / variety regulated: Task variation, file and shell results, malformed calls, tool rejection and engine responses.
- Decisive decision or feedback right: Choose next response, tool and arguments, and whether to finish or continue after observation.
- Decision owner: Configured model acting in the Session prompt/drive loop.
- Supporting / enforcement mechanisms: OpenAi engine, registry, workfolder and approval gate, repeat/turn limits and durable journal.
- Closure path: CLI creates a session with tools; drive renders the current projection, receives the model's calls, dispatches admitted calls, appends results and requests the next answer until the model ends the turn or a runtime limit intervenes.
- Boundary reachability: chat.rs wires OpenAi, builtin_registry, LocalExecutor and TerminalApprover into HarnessConfig and SessionSpec; Session::prompt invokes the shipped loop.
- Why this is / is not agent-owned: The host constrains effects but does not choose every action; the configured model owns task-level choices.
- Evidence: [crates/tongs-cli/src/chat.rs](https://github.com/midagedev/tongs/blob/3575535d09048184de3d0224437c3c4588f93011/crates/tongs-cli/src/chat.rs); [crates/tongs-core/src/run/session.rs](https://github.com/midagedev/tongs/blob/3575535d09048184de3d0224437c3c4588f93011/crates/tongs-core/src/run/session.rs); [crates/tongs-core/src/run/turn.rs](https://github.com/midagedev/tongs/blob/3575535d09048184de3d0224437c3c4588f93011/crates/tongs-core/src/run/turn.rs); [crates/tongs-core/src/run/calls.rs](https://github.com/midagedev/tongs/blob/3575535d09048184de3d0224437c3c4588f93011/crates/tongs-core/src/run/calls.rs)
- Basis: structural
- Confidence: high
- Caveats: Supported source-backed tool-enabled mode; no live provider call was made. README's design-first claim is stale relative to implemented entry points.

## S2 — Coordination

- State: —
- Function: No inter-S1 coordination function established.
- Disturbance / variety regulated: Potential workspace interference between sessions; no shipped witness of regulated inter-unit conflict.
- Decisive decision or feedback right: No source-backed inter-unit conflict resolution right.
- Decision owner: None identified.
- Supporting / enforcement mechanisms: Serialized calls, journal lock and branch switching.
- Closure path: Serializes one session or changes its active path, not another S1's work.
- Why this is / is not agent-owned: No shipped model-owned inter-S1 adjustment loop.
- Evidence: [crates/tongs-core/src/run/session.rs](https://github.com/midagedev/tongs/blob/3575535d09048184de3d0224437c3c4588f93011/crates/tongs-core/src/run/session.rs); [crates/tongs-core/src/run/calls.rs](https://github.com/midagedev/tongs/blob/3575535d09048184de3d0224437c3c4588f93011/crates/tongs-core/src/run/calls.rs); [crates/tongs-core/src/run/harness.rs](https://github.com/midagedev/tongs/blob/3575535d09048184de3d0224437c3c4588f93011/crates/tongs-core/src/run/harness.rs); [crates/tongs-core/src/jobs.rs](https://github.com/midagedev/tongs/blob/3575535d09048184de3d0224437c3c4588f93011/crates/tongs-core/src/jobs.rs)
- Basis: structural
- Confidence: medium
- Caveats: Host-provided orchestration outside the distribution is not credited.

### Absence scope

- Surfaces inspected: Core session/harness/turn and call machinery, jobs stub and design.
- Plausible first-party paths checked: Multiple session listing/opening, branches, serial calls and prospective jobs.
- Why no material first-party path remains: Session locks protect one journal; no shipped conflict-specific inter-unit negotiation and adjustment loop is tied to distinct S1 outcomes.

## S3 — Inside-and-now control

- State: —
- Function: No whole-system current resource/commitment decision loop established.
- Disturbance / variety regulated: Local turn limits, repeated calls, approval requests and failure.
- Decisive decision or feedback right: No whole-system bargaining or reprioritization owner evidenced.
- Decision owner: Host configures local bounds; terminal operator answers effect requests.
- Supporting / enforcement mechanisms: Limits, cancellation, approval and retry machinery.
- Closure path: Local calls proceed or stop under preselected limits.
- Why this is / is not agent-owned: Neither model nor parent is supplied a whole-system current commitment regulation mode.
- Evidence: [crates/tongs-core/src/run/harness.rs](https://github.com/midagedev/tongs/blob/3575535d09048184de3d0224437c3c4588f93011/crates/tongs-core/src/run/harness.rs); [crates/tongs-core/src/run/turn.rs](https://github.com/midagedev/tongs/blob/3575535d09048184de3d0224437c3c4588f93011/crates/tongs-core/src/run/turn.rs); [crates/tongs-core/src/tools/approval.rs](https://github.com/midagedev/tongs/blob/3575535d09048184de3d0224437c3c4588f93011/crates/tongs-core/src/tools/approval.rs); [crates/tongs-cli/src/chat/runtime.rs](https://github.com/midagedev/tongs/blob/3575535d09048184de3d0224437c3c4588f93011/crates/tongs-cli/src/chat/runtime.rs)
- Basis: structural
- Confidence: medium
- Caveats: Generic host configuration is not S3-specific.

### Absence scope

- Surfaces inspected: HarnessConfig, turn/call loop, terminal runtime, approval and session management.
- Plausible first-party paths checked: Per-session limits, approvals, cancellation and session listing as possible parent/current-control paths.
- Why no material first-party path remains: The controls govern a local run/effect; no aggregate commitments, authoritative resource allocation/revision and return path is supplied.

## S3* — Complementary audit

- State: —
- Function: No complementary audit judgment/return path established.
- Disturbance / variety regulated: Uncertain task outcomes and provider accounting.
- Decisive decision or feedback right: No independent audit decision or function-specific audit construction path established.
- Decision owner: Host views records; runtime parses its own journal.
- Supporting / enforcement mechanisms: Journal replay, event log, usage/cache verdict, fake server and golden fixtures.
- Closure path: Ordinary reporting and test fixtures do not feed a complementary assessment back into operational control.
- Why this is / is not agent-owned: Raw session viewing does not supply an audit judgment or action-on-findings loop.
- Evidence: [crates/tongs-core/src/run/harness.rs](https://github.com/midagedev/tongs/blob/3575535d09048184de3d0224437c3c4588f93011/crates/tongs-core/src/run/harness.rs); [crates/tongs-core/src/journal.rs](https://github.com/midagedev/tongs/blob/3575535d09048184de3d0224437c3c4588f93011/crates/tongs-core/src/journal.rs); [crates/tongs-core/src/outcome/floor.rs](https://github.com/midagedev/tongs/blob/3575535d09048184de3d0224437c3c4588f93011/crates/tongs-core/src/outcome/floor.rs); [crates/tongs-cli/src/eventlog.rs](https://github.com/midagedev/tongs/blob/3575535d09048184de3d0224437c3c4588f93011/crates/tongs-cli/src/eventlog.rs)
- Basis: structural
- Confidence: medium
- Caveats: A host could independently inspect artifacts, but this is not a shipped agent audit mode.

### Absence scope

- Surfaces inspected: Journal, view_session/sessions, usage verdicts, event log, fake provider and fixture surfaces.
- Plausible first-party paths checked: Read-only raw session viewing, cache verification and testing.
- Why no material first-party path remains: Viewer exposes the journal produced by the session; usage verdict is accounting rather than independent outcome judgment; adjacent tests do not return findings to runtime control.

## S4 — Outside-and-then intelligence

- State: —
- Function: No prospective environmental adaptation loop established.
- Disturbance / variety regulated: Provider errors, context length, cache capability and performance variation.
- Decisive decision or feedback right: No supported owner selecting future capability adaptations from external distinctions.
- Decision owner: Host supplies engine facts/configuration; runtime handles present responses.
- Supporting / enforcement mechanisms: EngineFacts, retries, context error, price and record_facts API.
- Closure path: Facts affect later session accounting; no environmental model/options/whole-system decision return.
- Why this is / is not agent-owned: Engine capability facts and recovery do not by themselves establish future adaptation.
- Evidence: [crates/tongs-core/src/facts.rs](https://github.com/midagedev/tongs/blob/3575535d09048184de3d0224437c3c4588f93011/crates/tongs-core/src/facts.rs); [crates/tongs-core/src/run/harness.rs](https://github.com/midagedev/tongs/blob/3575535d09048184de3d0224437c3c4588f93011/crates/tongs-core/src/run/harness.rs); [crates/tongs-core/src/run/retry.rs](https://github.com/midagedev/tongs/blob/3575535d09048184de3d0224437c3c4588f93011/crates/tongs-core/src/run/retry.rs); [crates/tongs-core/src/compaction.rs](https://github.com/midagedev/tongs/blob/3575535d09048184de3d0224437c3c4588f93011/crates/tongs-core/src/compaction.rs)
- Basis: structural
- Confidence: medium
- Caveats: Future host-level policy is not assumed.

### Absence scope

- Surfaces inspected: Engine facts, retry and compaction surfaces, host configuration and design.
- Plausible first-party paths checked: record_facts for newly opened sessions; context compaction; provider retries and server capabilities.
- Why no material first-party path remains: Facts are measurements/configuration used by sessions; no shipped prospective option-generation and decision loop changes current harness capability. Compaction is a stub.

## S5 — Policy and identity

- State: —
- Function: No ultimate-policy decision/return path established.
- Disturbance / variety regulated: Tool effect authorization and local scope limits are lower-level concerns.
- Decisive decision or feedback right: No evidenced identity-level issue escalation, ultimate decision and return.
- Decision owner: Host defines starting configuration; operator can allow or reject tool effects.
- Supporting / enforcement mechanisms: ApprovalPolicy, TerminalApprover, remembered per-session answers and session specification.
- Closure path: Effect decisions constrain later tool calls, but not an identity-level adjudication loop.
- Why this is / is not agent-owned: A tool approval or static policy is not ultimate policy ownership.
- Evidence: [crates/tongs-core/src/tools/approval.rs](https://github.com/midagedev/tongs/blob/3575535d09048184de3d0224437c3c4588f93011/crates/tongs-core/src/tools/approval.rs); [crates/tongs-core/src/run/harness.rs](https://github.com/midagedev/tongs/blob/3575535d09048184de3d0224437c3c4588f93011/crates/tongs-core/src/run/harness.rs); [crates/tongs-cli/src/chat/approver.rs](https://github.com/midagedev/tongs/blob/3575535d09048184de3d0224437c3c4588f93011/crates/tongs-cli/src/chat/approver.rs); [docs/design.md](https://github.com/midagedev/tongs/blob/3575535d09048184de3d0224437c3c4588f93011/docs/design.md)
- Basis: structural
- Confidence: medium
- Caveats: Development project governance is adjacent.

### Absence scope

- Surfaces inspected: Tool policy, host/terminal approval, session specification, developer/design documents.
- Plausible first-party paths checked: Always-allow/reject decisions, host policy configuration, developer governance.
- Why no material first-party path remains: The supplied decision matters are local effects and authored configuration; no distinct identity/policy dispute or S3–S4 closure returns to operation.

## Recursion

One model session is an operational cell; session branches and separate journal instances are not recursive viable systems.

## Variety and escalation

Tool errors, approval rejections, repeated calls and engine failures reach the model or stop the local run; host approvals and cancellation bound effects. No whole-system escalation ownership beyond these local controls is established.

## Evidence gaps

Source and documentation inspection only at the frozen revision. No live model/provider execution, benchmark reproduction, build verification or independent semantic review. Design claims are credited only when the corresponding code is supplied.

