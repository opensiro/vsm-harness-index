---
harness_id: divvy
project_name: Divvy
repository: https://github.com/esrrhs/divvy
review_ref: 799d9c168fbf8d26b92ff81e574d212bc43cf953
reviewed_at: 2026-11-29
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

# Divvy

## Review boundary

- System in focus: Divvy's shipped Go proxy, embedded React UI and backend adapters at the frozen revision.
- Purpose and identity: maintain one upper-level conversation across external desktop agents, including quota failover.
- Relevant environment: Windows desktop, externally installed and authenticated agent applications, user workspace.
- Standard-distribution boundary: first-party conversation store, routing, UI automation/CDP adapters and turn observation. External Qoder, WorkBuddy, Trae, DuMate and MiniMax agent reasoning and tools are outside.
- Credited operating / distribution surfaces: desktop binary, web UI, headless local API, backend profiles and shared turn runner.
- Adjacent first-party surfaces excluded from ownership: scripted test backend and tests corroborate transport, not autonomous decision ownership.
- First-party operating / deployment modes considered: explicit backend, auto selection, quota fallback, GUI/CDP, web/headless.
- Recursion level: Divvy proxy itself, not the combined installation of independent agent applications.
- Reviewed revision: 799d9c168fbf8d26b92ff81e574d212bc43cf953.
- Observation date: 2026-11-29.
- Generated Profile version: 0.2.4.
- Generated Methodology version: 0.3.8.
- Current Profile version: 0.2.4.
- Current Methodology version: 0.3.8.

## Repository architecture

Divvy explicitly supplies neither a model nor a task/tool loop; external desktop agents perform substantive work ([README.md](https://github.com/esrrhs/divvy/blob/799d9c168fbf8d26b92ff81e574d212bc43cf953/README.md#L3-L22)). The Go server persists requests and context, applies workspace locks and dispatches a driver ([pkg/server/backends.go](https://github.com/esrrhs/divvy/blob/799d9c168fbf8d26b92ff81e574d212bc43cf953/pkg/server/backends.go#L342-L404)). The shared surface runner sends the user's prompt, polls for stable non-busy text and returns the reply ([pkg/backends/surface.go](https://github.com/esrrhs/divvy/blob/799d9c168fbf8d26b92ff81e574d212bc43cf953/pkg/backends/surface.go#L98-L220)). Quota or availability errors select the next configured eligible backend and replay the same request with handoff context ([pkg/server/backends.go](https://github.com/esrrhs/divvy/blob/799d9c168fbf8d26b92ff81e574d212bc43cf953/pkg/server/backends.go#L425-L502)). The server records the reply, outcome and work log ([pkg/server/backends.go](https://github.com/esrrhs/divvy/blob/799d9c168fbf8d26b92ff81e574d212bc43cf953/pkg/server/backends.go#L539-L574)).

## Operational model

Human request → deterministic proxy dispatch → external autonomous agent selects and performs work → proxy observes reply or transport error → stores reply or retries another application. Removing the external agent applications leaves no native autonomous operational actor and no function-specific constructor for such an actor: driver profiles describe transport to independently complete agents, not construction of an agent decision/feedback loop. Recommended canonical disposition: excluded-no-agentic-vsm.

## S1 — Operations

- State: —
- Function: Substantive task execution; no qualifying supplied path.
- Disturbance / variety regulated: Task uncertainty and action selection.
- Decisive decision or feedback right: Choose substantive actions and evaluate their outcomes.
- Decision owner: External desktop agent.
- Supporting / enforcement mechanisms: Prompt formatting, driver interfaces, handoff and observation.
- Closure path: User request → external agent → reply observed by proxy.
- Boundary reachability: no qualifying first-party autonomous path under the declared boundary.
- Why this is / is not agent-owned: No native agent decision/action loop; transport adapter is not an S1 actor constructor.
- Evidence: [pkg/server/backends.go](https://github.com/esrrhs/divvy/blob/799d9c168fbf8d26b92ff81e574d212bc43cf953/pkg/server/backends.go#L342-L404); [pkg/backends/surface.go](https://github.com/esrrhs/divvy/blob/799d9c168fbf8d26b92ff81e574d212bc43cf953/pkg/backends/surface.go#L98-L220); [README.md](https://github.com/esrrhs/divvy/blob/799d9c168fbf8d26b92ff81e574d212bc43cf953/README.md#L3-L22).
- Basis: structural.
- Confidence: high.
- Caveats: a wider composed deployment including external agents requires a separate assessment.

### Absence scope

- Surfaces inspected: GUI/CDP drivers, turn loop, profiles, scripted backend.
- Plausible first-party paths checked: Auto backend and transport extensibility.
- Why no material first-party path remains: External apps supply the entire substantive agent loop.

## S2 — Coordination

- State: —
- Function: Inter-S1 coordination; no qualifying supplied path.
- Disturbance / variety regulated: Workspace collisions and busy applications.
- Decisive decision or feedback right: Choose coordination responses between internal autonomous units.
- Decision owner: None internal; deterministic server locks.
- Supporting / enforcement mechanisms: Workspace lock and busy check.
- Closure path: Reject conflicting request or serialize access.
- Boundary reachability: no qualifying first-party autonomous path under the declared boundary.
- Why this is / is not agent-owned: No internal S1 units or agent-owned coordination relation.
- Evidence: [pkg/server/backends.go](https://github.com/esrrhs/divvy/blob/799d9c168fbf8d26b92ff81e574d212bc43cf953/pkg/server/backends.go#L342-L404); [pkg/backends/surface.go](https://github.com/esrrhs/divvy/blob/799d9c168fbf8d26b92ff81e574d212bc43cf953/pkg/backends/surface.go#L98-L220).
- Basis: structural.
- Confidence: high.
- Caveats: a wider composed deployment including external agents requires a separate assessment.

### Absence scope

- Surfaces inspected: Workspace lock, busy checks, backend selection.
- Plausible first-party paths checked: Locks and serial fallback as coordination.
- Why no material first-party path remains: Enforcement prevents collision without autonomous coordination over internal S1 units.

## S3 — Inside-and-now control

- State: —
- Function: Current operational whole; no qualifying supplied path.
- Disturbance / variety regulated: Unavailable or quota-exhausted external agent.
- Decisive decision or feedback right: Discretionary allocation and intervention across internal S1 operations.
- Decision owner: User configuration and deterministic proxy.
- Supporting / enforcement mechanisms: Ordered fallback, availability checks, run state, cancellation.
- Closure path: Error → configured eligible backend → same turn replay.
- Boundary reachability: no qualifying first-party autonomous path under the declared boundary.
- Why this is / is not agent-owned: Useful failover is rule-based and external agents retain operational discretion.
- Evidence: [pkg/server/backends.go](https://github.com/esrrhs/divvy/blob/799d9c168fbf8d26b92ff81e574d212bc43cf953/pkg/server/backends.go#L425-L502); [pkg/server/backends.go](https://github.com/esrrhs/divvy/blob/799d9c168fbf8d26b92ff81e574d212bc43cf953/pkg/server/backends.go#L539-L574).
- Basis: structural.
- Confidence: high.
- Caveats: a wider composed deployment including external agents requires a separate assessment.

### Absence scope

- Surfaces inspected: Backend selection, run state, lock, fallback, cancellation.
- Plausible first-party paths checked: Fallback as resource control; transcript as current view.
- Why no material first-party path remains: No autonomous current-control actor or constructor over a first-party operational whole.

## S3* — Complementary audit

- State: —
- Function: Independent operational reality check; no qualifying supplied path.
- Disturbance / variety regulated: Potentially incomplete external work.
- Decisive decision or feedback right: Challenge substantive completion claims using complementary evidence.
- Decision owner: None internal.
- Supporting / enforcement mechanisms: UI polling, text stability, work log.
- Closure path: Observe ordinary reply and record transport outcome.
- Boundary reachability: no qualifying first-party autonomous path under the declared boundary.
- Why this is / is not agent-owned: Ordinary reply capture and busy-state checks are not independent substantive audit.
- Evidence: [pkg/backends/surface.go](https://github.com/esrrhs/divvy/blob/799d9c168fbf8d26b92ff81e574d212bc43cf953/pkg/backends/surface.go#L98-L220); [pkg/server/backends.go](https://github.com/esrrhs/divvy/blob/799d9c168fbf8d26b92ff81e574d212bc43cf953/pkg/server/backends.go#L539-L574).
- Basis: structural.
- Confidence: high.
- Caveats: a wider composed deployment including external agents requires a separate assessment.

### Absence scope

- Surfaces inspected: Observation, logs, handoff and completion.
- Plausible first-party paths checked: UI observation as audit; fallback as second opinion.
- Why no material first-party path remains: Fallback retries transport failures, not independent checking of the claimed result.

## S4 — Outside-and-then intelligence

- State: —
- Function: Prospective adaptation; no qualifying supplied path.
- Disturbance / variety regulated: Changes in availability and quota.
- Decisive decision or feedback right: Interpret external future conditions and select adaptation of organization.
- Decision owner: None internal.
- Supporting / enforcement mechanisms: Static backend profile, availability and quota detection.
- Closure path: Current failure → configured alternate executor.
- Boundary reachability: no qualifying first-party autonomous path under the declared boundary.
- Why this is / is not agent-owned: Reactive failover does not develop future organizational options.
- Evidence: [pkg/server/backends.go](https://github.com/esrrhs/divvy/blob/799d9c168fbf8d26b92ff81e574d212bc43cf953/pkg/server/backends.go#L425-L502); [docs/architecture.md](https://github.com/esrrhs/divvy/blob/799d9c168fbf8d26b92ff81e574d212bc43cf953/docs/architecture.md#L19-L51).
- Basis: structural.
- Confidence: high.
- Caveats: a wider composed deployment including external agents requires a separate assessment.

### Absence scope

- Surfaces inspected: Profiles, auto selection, handoff, retry.
- Plausible first-party paths checked: Availability scan and handoff as adaptation.
- Why no material first-party path remains: No prospective external intelligence or adaptation decision path.

## S5 — Policy and identity

- State: —
- Function: Ultimate identity and policy; no qualifying supplied path.
- Disturbance / variety regulated: Configuration and user authority.
- Decisive decision or feedback right: Resolve organizational purpose or policy conflicts.
- Decision owner: Human operator.
- Supporting / enforcement mechanisms: Backend settings, fixed program rules.
- Closure path: User configures or switches backend; runtime enforces.
- Boundary reachability: no qualifying first-party autonomous path under the declared boundary.
- Why this is / is not agent-owned: No internal policy/identity decision actor or specific constructor.
- Evidence: [README.md](https://github.com/esrrhs/divvy/blob/799d9c168fbf8d26b92ff81e574d212bc43cf953/README.md#L3-L22); [docs/architecture.md](https://github.com/esrrhs/divvy/blob/799d9c168fbf8d26b92ff81e574d212bc43cf953/docs/architecture.md#L19-L51).
- Basis: structural.
- Confidence: high.
- Caveats: a wider composed deployment including external agents requires a separate assessment.

### Absence scope

- Surfaces inspected: CLI/UI backend settings, conversation API, server rules.
- Plausible first-party paths checked: Auto mode and persistent conversation as policy.
- Why no material first-party path remains: Configuration and deterministic execution are not autonomous identity governance.

## Recursion

External agents are separate systems, not native operational subunits whose decision ownership is donated to Divvy.

## Variety and escalation

Quota and availability disturbances trigger deterministic failover; workspace contention is rejected. Substantive goal interpretation and completion remain external.

## Evidence gaps

Static source review only; no Windows desktop, provider-backed execution or external agent behavior was exercised. The exclusion concerns the pinned first-party organizational boundary, not the usefulness of the proxy.
