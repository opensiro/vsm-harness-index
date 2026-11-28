---
harness_id: jiaoag
project_name: Jiaoag
repository: https://github.com/kennethfan/jiaoag
review_ref: c487f64b47365e3cce883b724c970d5ace39c33b
reviewed_at: 2026-11-28
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: —
autonomy_s3: P
autonomy_s3_star: —
autonomy_s4: P
autonomy_s5: —
---

# Jiaoag

## Review boundary

- System in focus: A Jiaoag deployment sharing a task store, from its coding runtimes to its first-party operator clients.
- Purpose and identity: Produce coding work through durable agent sessions with explicit operator control over running and queued work.
- Relevant environment: Local workspaces, SQLite state, model providers, operator clients and an optional operator-configured signed rule feed.
- Standard-distribution boundary: Go agent and app scheduler, SQLite store, bundled TUI/web clients and rule-feed CLI/loader.
- Credited operating / distribution surfaces: Model/tool loop, session leases, task events, operator cancellation and opt-in signed feed adoption.
- Adjacent first-party surfaces excluded from ownership: Maintainer CI, design plans and external tool providers are adjacent. The external feed publisher is relevant only in the supported configured parent mode.
- First-party operating / deployment modes considered: Standalone TUI runtime and server/client mode, with and without an optional signed feed.
- Recursion level: A single operator-managed Jiaoag deployment and its coding sessions.
- Reviewed revision: c487f64b47365e3cce883b724c970d5ace39c33b
- Observation date: 2026-11-28
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The app starts the native Go agent for each won task lease. Session history and tool transitions are durable, and the runtime schedules operations across sessions with bounded shared capacity. Clients expose session and task state as well as submission, approval and cancellation. An optional separate CLI verb synchronizes signed rules, which the server verifies and loads at startup.

## Operational model

Each active session performs its own model-driven coding job, while the operator can inspect and select current queued or running commitments. The runtime enforces its slot and lease rules. A configured publisher can supply prospective rule changes, while the local operator selects the feed and activates synchronization and reload.

## S1 — Operations

- State: A
- Function: Model-owned coding work in the submitted session.
- Disturbance / variety regulated: Changing workspace state, tool responses and model/provider errors.
- Decisive decision or feedback right: Choose an action from the available tools or close the task with a response.
- Decision owner: The operating model in each Jiaoag session.
- Supporting / enforcement mechanisms: Native Go loop, persisted session state, tool adapter, approval checks and deadlines.
- Closure path: The loop appends tool results to the session history and requests the next model turn, or writes terminal completion.
- Boundary reachability: The scheduler claims and runs the packaged task, which starts the first-party model loop.
- Why this is / is not agent-owned: The model owns action and completion choices within the bounded session. The app enforces configured limits and records the outcome.
- Evidence: [internal/app/runtime.go](https://github.com/kennethfan/jiaoag/blob/c487f64b47365e3cce883b724c970d5ace39c33b/internal/app/runtime.go#L373-L414), [internal/agent/agent.go](https://github.com/kennethfan/jiaoag/blob/c487f64b47365e3cce883b724c970d5ace39c33b/internal/agent/agent.go#L190-L230), [internal/agent/agent.go](https://github.com/kennethfan/jiaoag/blob/c487f64b47365e3cce883b724c970d5ace39c33b/internal/agent/agent.go#L251-L303), [internal/rpc/service.go](https://github.com/kennethfan/jiaoag/blob/c487f64b47365e3cce883b724c970d5ace39c33b/internal/rpc/service.go#L177-L200)
- Basis: Structural inspection of the frozen first-party source.
- Confidence: high
- Caveats: Authorization and runtime limits may reject effects or end the turn.

## S2 — Coordination

- State: —
- Function: Published inter-S1 coordination mode.
- Disturbance / variety regulated: Multiple sessions contend for shared slots and competing runtimes can race for the same task.
- Decisive decision or feedback right: No function-specific decision right or return was identified.
- Decision owner: The store and runtime apply fixed admission and scheduling rules.
- Supporting / enforcement mechanisms: Atomic claim, per-session serialization and shared concurrency limit.
- Closure path: A refused slot/claim returns the task to its session queue for a later pass.
- Boundary reachability: The shared-store claim path is called at task startup.
- Why this is / is not agent-owned: The shipped lease and capacity paths are fixed scheduler enforcement. There is no demonstrated autonomous owner or first-party constructor for a discretionary inter-session coordination decision.
- Evidence: [internal/store/lease.go](https://github.com/kennethfan/jiaoag/blob/c487f64b47365e3cce883b724c970d5ace39c33b/internal/store/lease.go#L95-L128), [internal/app/runtime.go](https://github.com/kennethfan/jiaoag/blob/c487f64b47365e3cce883b724c970d5ace39c33b/internal/app/runtime.go#L365-L414), [internal/rpc/service.go](https://github.com/kennethfan/jiaoag/blob/c487f64b47365e3cce883b724c970d5ace39c33b/internal/rpc/service.go#L177-L200)
- Basis: Structural inspection of the frozen first-party source.
- Confidence: medium
- Caveats: Deterministic attenuation of slot contention is present. The ownership publication scale is limited to a qualifying A/C path for S2.

### Absence scope

- Surfaces inspected: Global and per-session task arbitration, session admission and runtime lease renewal.
- Plausible first-party paths checked: An agent-owned or purpose-built composable inter-session agreement or conflict-resolution path beyond fixed dispatch.
- Why no material first-party path remains: Same-session serialization prevents running two turns on one transcript. Across sessions the threshold is static, and the lease does not create any discretionary inter-session owner or shared-file reconciliation.

## S3 — Inside-and-now control

- State: P
- Function: Operator control of current commitments across the deployment.
- Disturbance / variety regulated: Stale work and constrained runner slots can delay other queued sessions.
- Decisive decision or feedback right: Inspect the collection of sessions and their tasks, select a commitment to cancel, and submit replacement work with selected run resources.
- Decision owner: The local operator with write authority.
- Supporting / enforcement mechanisms: Session listing, per-session replay and queue state, write-gated RPC cancellation and task slot release.
- Closure path: Queued cancellations remove pending work. A running cancellation records terminal state and releases shared capacity, after which the scheduler can start a waiting task.
- Boundary reachability: Clients and server expose the same session/task commands and the app routes cancellation into the running task and queue.
- Why this is / is not agent-owned: An autonomous runtime does not choose which work to stop. The active write-capable operator decides, with the server enforcing the selected change.
- Evidence: [internal/rpc/service.go](https://github.com/kennethfan/jiaoag/blob/c487f64b47365e3cce883b724c970d5ace39c33b/internal/rpc/service.go#L162-L221), [internal/tui/queue_panel.go](https://github.com/kennethfan/jiaoag/blob/c487f64b47365e3cce883b724c970d5ace39c33b/internal/tui/queue_panel.go#L22-L30), [internal/tui/queue_panel.go](https://github.com/kennethfan/jiaoag/blob/c487f64b47365e3cce883b724c970d5ace39c33b/internal/tui/queue_panel.go#L91-L102), [internal/app/runtime.go](https://github.com/kennethfan/jiaoag/blob/c487f64b47365e3cce883b724c970d5ace39c33b/internal/app/runtime.go#L373-L414), [internal/app/runtime.go](https://github.com/kennethfan/jiaoag/blob/c487f64b47365e3cce883b724c970d5ace39c33b/internal/app/runtime.go#L748-L796)
- Basis: Structural inspection of the frozen first-party source.
- Confidence: medium
- Caveats: Scope is one operator-managed deployment. The evidence does not establish model-owned cross-session prioritization.
- Whole-system current view: A write-capable operator can enumerate the deployment's sessions and inspect their task histories and current queue status through session events and the client task panel.
- Current-control decision scope: Cancel a selected pending or live commitment at the deployment level. The operator can submit replacement work and pick a configured model or provider.

## S3* — Complementary audit

- State: —
- Function: Complementary evaluation of an operational result.
- Disturbance / variety regulated: Normal task, tool or approval records may omit materially different evidence about the work.
- Decisive decision or feedback right: No function-specific decision right or return was identified.
- Decision owner: Operator owns tool approval. The producer's runtime records execution and policy events.
- Supporting / enforcement mechanisms: Read-only audit queries, task history and per-action approval.
- Closure path: The same runtime logs tool and approval events. Audit consumers read them without an installed corrective decision return.
- Boundary reachability: The inspected store and approval RPC are part of the deployment.
- Why this is / is not agent-owned: Audit export exposes regular production records and approval receipts. It has no reached, distinct judgment and corrective feedback mode.
- Evidence: [internal/store/audit.go](https://github.com/kennethfan/jiaoag/blob/c487f64b47365e3cce883b724c970d5ace39c33b/internal/store/audit.go#L11-L26), [internal/store/audit.go](https://github.com/kennethfan/jiaoag/blob/c487f64b47365e3cce883b724c970d5ace39c33b/internal/store/audit.go#L63-L81), [internal/agent/toolrun.go](https://github.com/kennethfan/jiaoag/blob/c487f64b47365e3cce883b724c970d5ace39c33b/internal/agent/toolrun.go#L65-L108), [internal/rpc/service.go](https://github.com/kennethfan/jiaoag/blob/c487f64b47365e3cce883b724c970d5ace39c33b/internal/rpc/service.go#L224-L242)
- Basis: Structural inspection of the frozen first-party source.
- Confidence: medium
- Caveats: Operators can externally inspect artifacts, which is beyond the installed audit readout.

### Absence scope

- Surfaces inspected: Read-only audit export, tool event production and approval decisions.
- Plausible first-party paths checked: Independent selection of a producer claim, complementary workspace evidence and findings that change subsequent regulation.
- Why no material first-party path remains: The query surface projects the same store events. Per-action approval addresses an intended effect rather than a complementary challenge to an operational outcome.

## S4 — Outside-and-then intelligence

- State: P
- Function: Adapt future operating constraints to changing external threat information.
- Disturbance / variety regulated: Newly discovered risks in the external tools and packages on which later agent runs rely.
- Decisive decision or feedback right: Publish a restrictive rule update for the external risk, decide which publisher is trusted, and activate the selected signed update.
- Decision owner: The configured publisher decides the threat-specific rule. The local operator owns activating that publisher and loading the resulting constraints.
- Supporting / enforcement mechanisms: Signed revision, freshness and rollback checks, atomic installation and verification on reload.
- Closure path: The operator synchronizes the signed feed and reloads the runtime. A newly applicable rule changes later choices that would previously have passed into a supervised approval path.
- Boundary reachability: The supplied policy subcommand calls Sync, and the shipped permission ruleset loader verifies and incorporates the feed on startup.
- Why this is / is not agent-owned: The shipped feed technology carries a publisher and operator decision. It supplies no autonomous external threat analysis or rule-authoring actor.
- Evidence: [docs/policy-feed.md](https://github.com/kennethfan/jiaoag/blob/c487f64b47365e3cce883b724c970d5ace39c33b/docs/policy-feed.md#L1-L23), [docs/policy-feed.md](https://github.com/kennethfan/jiaoag/blob/c487f64b47365e3cce883b724c970d5ace39c33b/docs/policy-feed.md#L25-L44), [docs/policy-feed.md](https://github.com/kennethfan/jiaoag/blob/c487f64b47365e3cce883b724c970d5ace39c33b/docs/policy-feed.md#L90-L108), [internal/cli/policy/main.go](https://github.com/kennethfan/jiaoag/blob/c487f64b47365e3cce883b724c970d5ace39c33b/internal/cli/policy/main.go#L110-L138), [internal/perm/ruleset.go](https://github.com/kennethfan/jiaoag/blob/c487f64b47365e3cce883b724c970d5ace39c33b/internal/perm/ruleset.go#L239-L277)
- Basis: Structural inspection of the frozen first-party source.
- Confidence: medium
- Caveats: Optional, operator-configured and restart-mediated. Scope is the signed risk-feed path, not general agent self-improvement.
- External distinction: Publisher descriptions represent changing facts about the runtime's outside tools and dependencies.
- Future / prospective distinction: A verified risk finding is reflected in how future agent actions on those dependencies are supervised before it causes a local incident.
- Adaptation option generated: A publisher can propose/version a narrowly targeted additional approval requirement. The operator can adopt that feed and version for the deployment.
- Path back into current capability / S3: Successful sync installs the verified rules. Startup reload adds the feed to the operational permission resolver and exposes its version in subsequent decisions.

## S5 — Policy and identity

- State: —
- Function: Identity and ultimate policy.
- Disturbance / variety regulated: A conflict over which purpose or constitutional rule the deployment should follow.
- Decisive decision or feedback right: No function-specific decision right or return was identified.
- Decision owner: The local owner configures permissions and project trust.
- Supporting / enforcement mechanisms: Local rule file, feed restrictions, write authority and operator-approved project memory.
- Closure path: A supplied rule or memory update affects future operation at the project or tool level.
- Boundary reachability: The first-party loader and runtime support these paths.
- Why this is / is not agent-owned: Signed-feed rules refine tool approval and local memory carries project context. These surfaces don't settle a purpose-level issue between present operations and adaptation.
- Evidence: [docs/policy-feed.md](https://github.com/kennethfan/jiaoag/blob/c487f64b47365e3cce883b724c970d5ace39c33b/docs/policy-feed.md#L90-L108), [docs/memory.md](https://github.com/kennethfan/jiaoag/blob/c487f64b47365e3cce883b724c970d5ace39c33b/docs/memory.md#L15-L30), [internal/rpc/service.go](https://github.com/kennethfan/jiaoag/blob/c487f64b47365e3cce883b724c970d5ace39c33b/internal/rpc/service.go#L224-L242)
- Basis: Structural inspection of the frozen first-party source.
- Confidence: medium
- Caveats: The external publisher cannot broaden the host's policy authority.

### Absence scope

- Surfaces inspected: Operational ruleset layering, local write roles and memory approval.
- Plausible first-party paths checked: Reachable resolution of an identity or ultimate-policy issue by legitimate authority with first-party return.
- Why no material first-party path remains: Owner configuration supplies operating decisions and the feed can only tighten. No distinct identity/purpose decision interface or settlement loop is present.

## Recursion

Individual coding sessions are operating units in the single-user deployment. The configured publisher is outside that recursion and participates through the explicitly supported parent adaptation mode.

## Variety and escalation

Workload pressure changes lease and slot availability. The operator can cancel a chosen commitment. An activated external risk-feed change can redirect future tool effects into explicit approval.

## Evidence gaps

Reviewed the frozen first-party source and documentation. No running model, operator session or signed publisher feed was executed. The S4 result covers the supported configured mode.
