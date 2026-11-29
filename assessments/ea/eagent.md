---
harness_id: eagent
project_name: eagent
repository: https://github.com/ericflo/eagent
review_ref: 4d1f5dc8a10c097f608191b3bb8a1e639d3499c9
reviewed_at: 2026-11-29
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: —
autonomy_s3: A(P)
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---

# eagent

## Review boundary

- System in focus: One session mediating delegated coding work through attached coding-agent relays.
- Purpose and identity: Sustain and report delegated coding work, including without the user's presence.
- Relevant environment: User, terminal coding-agent processes, model endpoint, local state.
- Standard-distribution boundary: Native CLI, model tool loop, relay management, transcript, timers, configuration and UI.
- Credited operating / distribution surfaces: Built-in model mediation and relay lifecycle tools.
- Adjacent first-party surfaces excluded from ownership: Documentation and build/test infrastructure; external coding agents' internal loops are not attributed to eagent.
- First-party operating / deployment modes considered: Interactive and headless session, including explicit autopilot standing order.
- Recursion level: One session and its managed relays, not the user's larger engineering organization.
- Reviewed revision: 4d1f5dc8a10c097f608191b3bb8a1e639d3499c9
- Observation date: 2026-11-29
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The runtime maintains a session event log, terminal relay seats, message delivery and model wake cycles. The native mediator receives current session/relay state and chooses tools; the delegated CLI produces workspace effects. [docs/DESIGN.md](https://github.com/ericflo/eagent/blob/4d1f5dc8a10c097f608191b3bb8a1e639d3499c9/docs/DESIGN.md#L18-L74); [internal/harness/toolcalls.go](https://github.com/ericflo/eagent/blob/4d1f5dc8a10c097f608191b3bb8a1e639d3499c9/internal/harness/toolcalls.go#L295-L332).

## Operational model

The user defines the coding goal. A managed relay carries out coding operations; eagent itself delivers messages, interprets work-state events and autonomously sustains the delegated commitment when autopilot is authorized. External CLI internals are not imported.

## S1 — Operations

- State: A
- Function: Conduct delegated coding sessions and mediate communication.
- Disturbance / variety regulated: Unfinished work, questions, turns and delivery outcomes.
- Decisive decision or feedback right: Choose a response, send, inspect, wait or report.
- Decision owner: Native eagent model acting within the user's task.
- Supporting / enforcement mechanisms: Relay tools, terminal seat, event log, receipt and wake loop.
- Closure path: Tool dispatch sends or inspects; resulting state and delivery events feed a subsequent wake and response.
- Boundary reachability: Built-in tool loop exposed by the standard CLI.
- Why this is / is not agent-owned: The model decides operational mediation; the CLI enforces it.
- Evidence: [docs/DESIGN.md](https://github.com/ericflo/eagent/blob/4d1f5dc8a10c097f608191b3bb8a1e639d3499c9/docs/DESIGN.md#L48-L104); [internal/prompts/EAGENT.md](https://github.com/ericflo/eagent/blob/4d1f5dc8a10c097f608191b3bb8a1e639d3499c9/internal/prompts/EAGENT.md#L26-L40); [internal/harness/toolcalls.go](https://github.com/ericflo/eagent/blob/4d1f5dc8a10c097f608191b3bb8a1e639d3499c9/internal/harness/toolcalls.go#L295-L332); [internal/harness/relay.go](https://github.com/ericflo/eagent/blob/4d1f5dc8a10c097f608191b3bb8a1e639d3499c9/internal/harness/relay.go#L1950-L2017)
- Basis: structural
- Confidence: high
- Caveats: Coding execution depends on an installed compatible agent and provider.

## S2 — Coordination

- State: —
- Function: Attenuate interference between independently working units.
- Disturbance / variety regulated: Potential ambiguity when multiple relays are attached.
- Decisive decision or feedback right: No demonstrated coordination decision over mutually interfering work.
- Decision owner: Not established.
- Supporting / enforcement mechanisms: Receiver selection, per-relay queue and sequential handover.
- Closure path: Messages reach the selected relay; no inter-unit conflict feedback established.
- Boundary reachability: Routing and relay replacement are native.
- Why this is / is not agent-owned: Recipient disambiguation is not evidence of resolving competing operational commitments.
- Evidence: [internal/harness/relay.go](https://github.com/ericflo/eagent/blob/4d1f5dc8a10c097f608191b3bb8a1e639d3499c9/internal/harness/relay.go#L1751-L1809); [internal/harness/relay.go](https://github.com/ericflo/eagent/blob/4d1f5dc8a10c097f608191b3bb8a1e639d3499c9/internal/harness/relay.go#L2090-L2140); [internal/prompts/EAGENT.md](https://github.com/ericflo/eagent/blob/4d1f5dc8a10c097f608191b3bb8a1e639d3499c9/internal/prompts/EAGENT.md#L11-L19)
- Basis: structural
- Confidence: medium
- Caveats: Multiple attached relays can coexist.

### Absence scope

- Surfaces inspected: Multi-relay routing, delivery queues, replacement/handover, model instructions.
- Plausible first-party paths checked: Recipient disambiguation and sequential relay replacement.
- Why no material first-party path remains: These direct messages or substitute a worker, not detect and attenuate interference among concurrently interdependent commitments.

## S3 — Inside-and-now control

- State: A(P)
- Function: Regulate the current delegated coding commitment and its use of relay capacity.
- Disturbance / variety regulated: Stalled or prematurely stopped work, clarification, interruption or replacement.
- Decisive decision or feedback right: Choose continuation, wait, next instruction, or stop based on current state; operator can redirect or stop active relay.
- Decision owner: Base: mediator model under explicit autopilot; parent: session user through native controls.
- Supporting / enforcement mechanisms: Current relay state, transcript, send/start/stop/switch tools, timer and UI status.
- Closure path: Events wake model; selected tool changes relay activity. Operator commands likewise change activity and session state.
- Boundary reachability: Autopilot and interactive mode are native.
- Why this is / is not agent-owned: Model chooses interventions within standing authorization; user separately retains direct control.
- Evidence: [internal/prompts/EAGENT.md](https://github.com/ericflo/eagent/blob/4d1f5dc8a10c097f608191b3bb8a1e639d3499c9/internal/prompts/EAGENT.md#L26-L50); [internal/harness/runtime.go](https://github.com/ericflo/eagent/blob/4d1f5dc8a10c097f608191b3bb8a1e639d3499c9/internal/harness/runtime.go#L957-L978); [internal/harness/relay.go](https://github.com/ericflo/eagent/blob/4d1f5dc8a10c097f608191b3bb8a1e639d3499c9/internal/harness/relay.go#L2200-L2227); [internal/harness/relay.go](https://github.com/ericflo/eagent/blob/4d1f5dc8a10c097f608191b3bb8a1e639d3499c9/internal/harness/relay.go#L3095-L3160); [docs/DESIGN.md](https://github.com/ericflo/eagent/blob/4d1f5dc8a10c097f608191b3bb8a1e639d3499c9/docs/DESIGN.md#L61-L74)
- Basis: structural
- Confidence: medium
- Caveats: Bounded to the current session, not portfolio-wide allocation.
- Whole-system current view: All session relays and their states are available in wake context; operator status exposes active relay state.
- Current-control decision scope: Continue, redirect, replace or stop active delegated work within standing authority.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Native mediator model | Turn ends before goal fulfilled or requires decision | Chooses intervention through relay; further events wake model | [internal/prompts/EAGENT.md](https://github.com/ericflo/eagent/blob/4d1f5dc8a10c097f608191b3bb8a1e639d3499c9/internal/prompts/EAGENT.md#L26-L50) |
| Parent (`P`) | Session user | Status/report or changed instruction | Direct native command changes activity | [internal/harness/runtime.go](https://github.com/ericflo/eagent/blob/4d1f5dc8a10c097f608191b3bb8a1e639d3499c9/internal/harness/runtime.go#L957-L978); [internal/harness/relay.go](https://github.com/ericflo/eagent/blob/4d1f5dc8a10c097f608191b3bb8a1e639d3499c9/internal/harness/relay.go#L3095-L3160) |

## S3* — Complementary audit

- State: —
- Function: Independently challenge ordinary operational reporting.
- Disturbance / variety regulated: Possible incorrect relay reports or stuck terminal state.
- Decisive decision or feedback right: No distinct audit judgment and feedback right established.
- Decision owner: Not established.
- Supporting / enforcement mechanisms: Record search, screen inspection and image viewing.
- Closure path: Observation informs ordinary mediation and recovery.
- Boundary reachability: Inspection tools are built in.
- Why this is / is not agent-owned: Inspections support the same mediator's normal work; independent challenge and audit closure not established.
- Evidence: [internal/prompts/EAGENT.md](https://github.com/ericflo/eagent/blob/4d1f5dc8a10c097f608191b3bb8a1e639d3499c9/internal/prompts/EAGENT.md#L43-L59); [internal/harness/toolcalls.go](https://github.com/ericflo/eagent/blob/4d1f5dc8a10c097f608191b3bb8a1e639d3499c9/internal/harness/toolcalls.go#L184-L241); [internal/harness/relay.go](https://github.com/ericflo/eagent/blob/4d1f5dc8a10c097f608191b3bb8a1e639d3499c9/internal/harness/relay.go#L2033-L2045)
- Basis: structural
- Confidence: medium
- Caveats: Direct screen access is evidence of UI state but routine recovery is not outcome audit.

### Absence scope

- Surfaces inspected: Session read/search, screen/image tools, evidence-reporting instructions and relay feedback.
- Plausible first-party paths checked: Direct screen check versus relay transcript and self-verification of reports.
- Why no material first-party path remains: Inspections serve routine reporting/recovery, without separate audit judgment against operational claims returned to current control.

## S4 — Outside-and-then intelligence

- State: —
- Function: Prospectively adapt session capability to environmental change.
- Disturbance / variety regulated: Model availability, relay compatibility and accumulated context.
- Decisive decision or feedback right: No prospective assessment-and-adaptation path established.
- Decision owner: Not established.
- Supporting / enforcement mechanisms: Configurable models, explicit upgrade, fallback and dossier rollover.
- Closure path: Configured or failure-driven substitutions maintain current execution.
- Boundary reachability: Configuration and upgrade available to operator.
- Why this is / is not agent-owned: Current recovery, context retention and requested upgrades are not prospective external adaptation.
- Evidence: [docs/DESIGN.md](https://github.com/ericflo/eagent/blob/4d1f5dc8a10c097f608191b3bb8a1e639d3499c9/docs/DESIGN.md#L106-L139); [docs/DESIGN.md](https://github.com/ericflo/eagent/blob/4d1f5dc8a10c097f608191b3bb8a1e639d3499c9/docs/DESIGN.md#L149-L168); [internal/prompts/EAGENT.md](https://github.com/ericflo/eagent/blob/4d1f5dc8a10c097f608191b3bb8a1e639d3499c9/internal/prompts/EAGENT.md#L45-L50)
- Basis: structural
- Confidence: medium
- Caveats: No live provider tests.

### Absence scope

- Surfaces inspected: Model configuration, fallback, dossier rollover and relay upgrade.
- Plausible first-party paths checked: Capability selection or switching, provider failure recovery, persisted context.
- Why no material first-party path remains: Paths apply present configuration or respond to current failure; no prospective external distinction is evaluated and returned as adaptation.

## S5 — Policy and identity

- State: —
- Function: Resolve identity or ultimate-policy issues for this session.
- Disturbance / variety regulated: Possible mismatch between work goals and standing authority.
- Decisive decision or feedback right: No runtime identity-level policy-resolution loop established.
- Decision owner: User sets goal and standing authorization; no distinct S5 closure shown.
- Supporting / enforcement mechanisms: Standing order, prompts and configuration.
- Closure path: Instructions constrain current work and intervention.
- Boundary reachability: Ordinary user and autopilot modes are native.
- Why this is / is not agent-owned: Selecting current work and enforcing fixed instructions is not adjudicating ultimate policy.
- Evidence: [internal/prompts/EAGENT.md](https://github.com/ericflo/eagent/blob/4d1f5dc8a10c097f608191b3bb8a1e639d3499c9/internal/prompts/EAGENT.md#L11-L19); [internal/prompts/EAGENT.md](https://github.com/ericflo/eagent/blob/4d1f5dc8a10c097f608191b3bb8a1e639d3499c9/internal/prompts/EAGENT.md#L34-L50); [docs/DESIGN.md](https://github.com/ericflo/eagent/blob/4d1f5dc8a10c097f608191b3bb8a1e639d3499c9/docs/DESIGN.md#L149-L168)
- Basis: structural
- Confidence: medium
- Caveats: Parent organization outside session not assessed.

### Absence scope

- Surfaces inspected: Routing, standing orders, autopilot, configuration and stop controls.
- Plausible first-party paths checked: User authorization, standing-order alteration and runtime escalation.
- Why no material first-party path remains: These provide operational goal/constraint updates, not an identity/policy dispute path with authoritative returned resolution.

## Recursion

Coding relays are operational units at the selected boundary. No internal VSM functions of external CLIs are imported.

## Variety and escalation

The model addresses turn ends, questions and stalls through relay controls; the user can take over. Autopilot is bounded by the standing order.

## Evidence gaps

Static inspection only; no provider-backed session executed. No separately commissioned independent semantic assessment. Negative conclusions are bounded to supplied modes.

