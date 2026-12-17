---
harness_id: fishharness
project_name: FishHarness
repository: https://github.com/bianwuqiong/fish-harness
review_ref: 08499656e2ee25af3e840d53baed2f85000463eb
reviewed_at: 2026-12-17
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: —
autonomy_s3: P
autonomy_s3_star: C
autonomy_s4: P
autonomy_s5: —
---
# FishHarness

## Review boundary

- System in focus: One self-hosted FishHarness social-agent service, including its session actors and operator console.
- Purpose and identity: Respond or stay silent in QQ conversations with a single-brain agent, contextual memory and controlled delivery.
- Relevant environment: Incoming human/group messages, external peer bots, OneBot gateway, provider limits and upstream releases.
- Standard-distribution boundary: Native service, GUI, CLI and settings, runtime diagnostics and release watch; external model/provider and OneBot implementation excluded.
- Credited operating / distribution surfaces: Live and shadow deployment, local sandbox, session actor lifecycle, consolidated memory, diagnostics and upgrade watch.
- Adjacent first-party surfaces excluded from ownership: Development CI/release publishing and upstream model development; replay dataset generation is credited only as a diagnostic output, not autonomous development.
- First-party operating / deployment modes considered: Real live outbound, safe-default shadow and local sandbox; operator-triggered diagnostics and supported release upgrade procedure.
- Recursion level: Service level; per-chat operational sessions use individual event histories, same bot identity and shared provider.
- Reviewed revision: 08499656e2ee25af3e840d53baed2f85000463eb
- Observation date: 2026-12-17
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Runtime constructs the shared AgentLoop, SessionManager, delivery worker and idle consolidation daemon. Per-session actors handle wake/debounce and delivery; a provider-keyed scheduler manages contention. Native CLI/GUI interrogate traces and lifecycle telemetry separately from the chat loop, and expose live/shadow control and upstream release watch.

## Operational model

A pre-gate selectively admits inbound messages, then the model consumes a projected session history and frozen tool surface. It chooses calls or terminal reply/silence; host dispatch separates read-only and side-effect calls. Delivery and later inbound events form feedback; idle consolidation writes claims/profile updates for future conversations.

## S1 — Operations

- State: A
- Function: Perform interactive social conversation.
- Disturbance / variety regulated: New messages, context, tool failure, interruptions and social participation decisions.
- Decisive decision or feedback right: Model chooses read-only calls, terminal response/silence or another round.
- Decision owner: Main conversational model in AgentLoop.
- Supporting / enforcement mechanisms: Deterministic pre-gate, provider scheduler, static registry, serialized outbound and terminal validation.
- Closure path: Incoming event -> projected context -> model action -> native tool/terminal result -> delivery and subsequent session history.
- Why this is / is not agent-owned: Model makes substantive interaction and tool choices; host gating limits rather than chooses all content.
- Boundary reachability: Service wires AgentLoop to SessionManager and delivery; shadow and live retain model decision loop; sandbox dry-run is another ingress.
- Evidence: [fish_harness/app.py](https://github.com/bianwuqiong/fish-harness/blob/08499656e2ee25af3e840d53baed2f85000463eb/fish_harness/app.py#L307-L334); [fish_harness/engine/loop.py](https://github.com/bianwuqiong/fish-harness/blob/08499656e2ee25af3e840d53baed2f85000463eb/fish_harness/engine/loop.py#L1004-L1018); [fish_harness/engine/loop.py](https://github.com/bianwuqiong/fish-harness/blob/08499656e2ee25af3e840d53baed2f85000463eb/fish_harness/engine/loop.py#L1074-L1101); [fish_harness/engine/loop.py](https://github.com/bianwuqiong/fish-harness/blob/08499656e2ee25af3e840d53baed2f85000463eb/fish_harness/engine/loop.py#L1172-L1198); [README_EN.md](https://github.com/bianwuqiong/fish-harness/blob/08499656e2ee25af3e840d53baed2f85000463eb/README_EN.md#L69-L73)
- Basis: structural
- Confidence: high
- Caveats: No live OneBot or API key used.

## S2 — Coordination

- State: —
- Function: Regulate interactions between distinct S1 units.
- Disturbance / variety regulated: Provider-account contention across session actors; external peer bots can cause reply oscillations.
- Decisive decision or feedback right: No autonomous inter-session coordination decision or S2-specific actor-composition interface demonstrated.
- Decision owner: Fixed scheduler and gates; external bots not controlled by this harness.
- Supporting / enforcement mechanisms: Provider-cap permits, foreground/background lanes, pre-gate peer-bot isolation, per-session actor.
- Closure path: Provider permit -> model request resumes; peer message -> passive buffer; no inter-actor negotiated correction loop.
- Why this is / is not agent-owned: Real runtime contention controls are deterministic infrastructure, not an exposed autonomous coordination right; other bots are environmental.
- Evidence: [fish_harness/engine/sq_eq.py](https://github.com/bianwuqiong/fish-harness/blob/08499656e2ee25af3e840d53baed2f85000463eb/fish_harness/engine/sq_eq.py#L164-L196); [fish_harness/engine/sq_eq.py](https://github.com/bianwuqiong/fish-harness/blob/08499656e2ee25af3e840d53baed2f85000463eb/fish_harness/engine/sq_eq.py#L1322-L1355); [fish_harness/llm/scheduler.py](https://github.com/bianwuqiong/fish-harness/blob/08499656e2ee25af3e840d53baed2f85000463eb/fish_harness/llm/scheduler.py#L95-L106); [fish_harness/llm/scheduler.py](https://github.com/bianwuqiong/fish-harness/blob/08499656e2ee25af3e840d53baed2f85000463eb/fish_harness/llm/scheduler.py#L137-L181); [fish_harness/tools/subagent.py](https://github.com/bianwuqiong/fish-harness/blob/08499656e2ee25af3e840d53baed2f85000463eb/fish_harness/tools/subagent.py#L59-L125)
- Basis: structural
- Confidence: high
- Caveats: Acknowledges deterministic contention attenuation; does not award C for the queue or global cap alone.

### Absence scope

- Surfaces inspected: Session manager, provider scheduler, pre-gate/peer filters and isolated subagent.
- Plausible first-party paths checked: Rate/slot contention, peer bot oscillation, background utility work and subagent delegation.
- Why no material first-party path remains: Scheduling enforces global fixed limits and lane priorities; peer bots are outside the service; read-only helper is task-local. No first-party per-unit interference decision or specifically exposed autonomous coordination composition was found.

## S3 — Inside-and-now control

- State: P
- Function: Current control of the whole self-hosted social-agent service.
- Disturbance / variety regulated: Unexpected live outbound, account mismatch, resource pressure and degraded service.
- Decisive decision or feedback right: Operator explicitly selects service-wide shadow/live and consequent effective provider concurrency; can trigger consolidation.
- Decision owner: Local service operator/parent.
- Supporting / enforcement mechanisms: Status, metrics, account guard, scheduler and outbound setter.
- Closure path: Whole-runtime view -> operator decision -> confirmed control endpoint -> global outbound and scheduler setting -> subsequent session operation.
- Why this is / is not agent-owned: Operator owns current operational mode and intervention; no model tool has this right.
- Boundary reachability: First-party local GUI/API reads runtime status and provides confirmed control; app setter updates the live gateway and scheduler, not just stored configuration.
- Whole-system current view: Service-wide mode, provider/scheduler state, session counts, OneBot state, sleep health and aggregated turn metrics.
- Current-control decision scope: Operator enables/disables actual service delivery and shifts effective concurrency; setter routes decision into running service.
- Evidence: [fish_harness/gui/server.py](https://github.com/bianwuqiong/fish-harness/blob/08499656e2ee25af3e840d53baed2f85000463eb/fish_harness/gui/server.py#L736-L763); [fish_harness/gui/server.py](https://github.com/bianwuqiong/fish-harness/blob/08499656e2ee25af3e840d53baed2f85000463eb/fish_harness/gui/server.py#L799-L822); [fish_harness/gui/server.py](https://github.com/bianwuqiong/fish-harness/blob/08499656e2ee25af3e840d53baed2f85000463eb/fish_harness/gui/server.py#L1592-L1632); [fish_harness/app.py](https://github.com/bianwuqiong/fish-harness/blob/08499656e2ee25af3e840d53baed2f85000463eb/fish_harness/app.py#L791-L810)
- Basis: structural
- Confidence: high
- Caveats: This is a supported parent-governed operating mode, not autonomous S3.

## S3* — Complementary audit

- State: C
- Function: Complementary inspection of social-agent operational claims.
- Disturbance / variety regulated: Claimed successful turn may have delivery failures, quality anomalies or user correction.
- Decisive decision or feedback right: Diagnostics report supplies cross-source audit judgment and optional model review; a developer must connect findings to accountable control decisions.
- Decision owner: Separate SQL/Python analyzer and optional reviewer; operator receives findings, automatic control closure not installed.
- Supporting / enforcement mechanisms: Raw lifecycle telemetry, delivery receipts, independently originated inbound corrections, trace correlation and redacted diagnostic outputs.
- Closure path: Independent outcome/correction evidence -> diagnostic report and regression cases -> local operator; follow-up control implementation/decision not bound to findings automatically.
- Why this is / is not agent-owned: Specifically exposed complementary diagnostic evidence and judgment path goes beyond ordinary model self-report, but no closed autonomous audit-to-control integration.
- Boundary reachability: Native diagnose command and local GUI report operate on recorded actual service telemetry and support optional separate LLM review.
- Claim being audited: Turn's claimed successful or appropriate response, delivery and runtime health.
- Ordinary reporting path: Turn trace and task-local model/tool outcomes.
- Complementary access path: Lifecycle telemetry partitioned separately; delivery outcomes and independently arriving user corrections, including retrospective scan of inbound batches.
- Independence boundary: Separate diagnostic process analyzes recorded observations not authored by the producing model, and optional separate inference sees anonymized data; not a distinct external sensor for every metric.
- Who acts on findings: Local operator/developer receives report and prioritized recommendations; explicit connection to subsequent control remains to be composed.
- Evidence: [fish_harness/engine/sq_eq.py](https://github.com/bianwuqiong/fish-harness/blob/08499656e2ee25af3e840d53baed2f85000463eb/fish_harness/engine/sq_eq.py#L723-L748); [fish_harness/diagnostics/analyzer.py](https://github.com/bianwuqiong/fish-harness/blob/08499656e2ee25af3e840d53baed2f85000463eb/fish_harness/diagnostics/analyzer.py#L518-L548); [fish_harness/diagnostics/analyzer.py](https://github.com/bianwuqiong/fish-harness/blob/08499656e2ee25af3e840d53baed2f85000463eb/fish_harness/diagnostics/analyzer.py#L574-L598); [fish_harness/diagnostics/analyzer.py](https://github.com/bianwuqiong/fish-harness/blob/08499656e2ee25af3e840d53baed2f85000463eb/fish_harness/diagnostics/analyzer.py#L2475-L2504); [fish_harness/cli.py](https://github.com/bianwuqiong/fish-harness/blob/08499656e2ee25af3e840d53baed2f85000463eb/fish_harness/cli.py#L332-L355); [fish_harness/cli.py](https://github.com/bianwuqiong/fish-harness/blob/08499656e2ee25af3e840d53baed2f85000463eb/fish_harness/cli.py#L374-L397); [fish_harness/gui/server.py](https://github.com/bianwuqiong/fish-harness/blob/08499656e2ee25af3e840d53baed2f85000463eb/fish_harness/gui/server.py#L1740-L1762)
- Basis: structural
- Confidence: high
- Caveats: C is limited to this shipped audit-specific construction path; no guaranteed correction or independently operated reviewer claimed.

## S4 — Outside-and-then intelligence

- State: P
- Function: Prospective capability adaptation for the deployed service.
- Disturbance / variety regulated: New upstream versions and security fixes may alter future viability.
- Decisive decision or feedback right: Operator chooses whether to dismiss or follow supported upgrade path after release watch.
- Decision owner: Self-hosting operator/parent, not chat model.
- Supporting / enforcement mechanisms: Pull-based release comparison, local notices, dismiss action and documented stable/development/Docker upgrade commands.
- Closure path: Release watch -> version-specific notice/upgrade option -> chosen upgrade/defer -> installed/rebuilt capability governs later service.
- Why this is / is not agent-owned: Explicit parent-assisted release adaptation path; sleep-time memory is current-task context support, not independent future strategy.
- Boundary reachability: First-party enabled release watcher, GUI/CLI manual checks and per-version dismissal; documented supported deployment upgrade commands include Docker rebuild/restart.
- External distinction: Latest upstream release versus running version, with release information/security fixes.
- Future / prospective distinction: Whether to stay on current release or adopt changed service capability.
- Adaptation option generated: Versioned update notice and installation options for stable tag, development branch or container deployment.
- Path back into current capability / S3: Operator invokes release-specific supported installation or rebuild; next service uses selected version.
- Evidence: [README_EN.md](https://github.com/bianwuqiong/fish-harness/blob/08499656e2ee25af3e840d53baed2f85000463eb/README_EN.md#L357-L377); [fish_harness/gui/server.py](https://github.com/bianwuqiong/fish-harness/blob/08499656e2ee25af3e840d53baed2f85000463eb/fish_harness/gui/server.py#L770-L792); [fish_harness/app.py](https://github.com/bianwuqiong/fish-harness/blob/08499656e2ee25af3e840d53baed2f85000463eb/fish_harness/app.py#L349-L355); [fish_harness/update_checker.py](https://github.com/bianwuqiong/fish-harness/blob/08499656e2ee25af3e840d53baed2f85000463eb/fish_harness/update_checker.py#L270-L309); [fish_harness/engine/sleep_time.py](https://github.com/bianwuqiong/fish-harness/blob/08499656e2ee25af3e840d53baed2f85000463eb/fish_harness/engine/sleep_time.py#L292-L361)
- Basis: structural
- Confidence: high
- Caveats: Narrow parent mode restricted to version adaptation; no autonomous S4 or demonstrated execution of an upgrade.

## S5 — Policy and identity

- State: —
- Function: Resolve ultimate identity and policy.
- Disturbance / variety regulated: Identity/persona or social boundary change.
- Decisive decision or feedback right: No operational identity-policy escalation and returned authoritative decision loop.
- Decision owner: Static configured bot persona, owner identifier, allowlist and gates.
- Supporting / enforcement mechanisms: Frozen system prompt and owner settings; live/shadow control acts on operations.
- Closure path: Configured identity -> static prompt; no runtime ultimate-policy dispute path and returned governance.
- Why this is / is not agent-owned: Configuration of initial persona or delivery controls is not evidence of an identity-level policy process.
- Evidence: [fish_harness/config.py](https://github.com/bianwuqiong/fish-harness/blob/08499656e2ee25af3e840d53baed2f85000463eb/fish_harness/config.py#L413-L440); [fish_harness/engine/surface.py](https://github.com/bianwuqiong/fish-harness/blob/08499656e2ee25af3e840d53baed2f85000463eb/fish_harness/engine/surface.py#L520-L520); [fish_harness/gui/server.py](https://github.com/bianwuqiong/fish-harness/blob/08499656e2ee25af3e840d53baed2f85000463eb/fish_harness/gui/server.py#L736-L763); [fish_harness/gui/server.py](https://github.com/bianwuqiong/fish-harness/blob/08499656e2ee25af3e840d53baed2f85000463eb/fish_harness/gui/server.py#L1592-L1632)
- Basis: structural
- Confidence: high
- Caveats: Human setting of persona alone is insufficient for P.

### Absence scope

- Surfaces inspected: Configuration/persona, frozen surface, GUI control, subagent and diagnostic paths.
- Plausible first-party paths checked: Owner identity and allowlist changes, live/shadow switch, release decision.
- Why no material first-party path remains: These instantiate initial policy or current control/adaptation; no shipped ultimate-policy decision/return relation found.

## Recursion

One service controls chat-specific S1 loops with shared bot identity; subagent is a bounded read-only delegated task, not a separately viable operation. Peer bots belong to the environment.

## Variety and escalation

Pre-gate, supersession, fixed concurrency/backoff, read-only parallelism, terminal action serialization, and idle consolidation attenuate conversational and resource variety. Operator can change actual outbound mode; diagnosis exposes discrepancies through complementary evidence.

## Evidence gaps

No live chat, delivery, provider, diagnostic or upgrade operation executed. Structural C for S3* does not mean findings are automatically acted upon. S4 P is the narrow documented version-upgrade path, not automatic architectural learning.

