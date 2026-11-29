---
harness_id: mission-agent
project_name: mission-agent
repository: https://github.com/Gabriele333/mission-agent
review_ref: c2a0c6c8a6fe1b3d23ee2bc47383a65691c087ff
reviewed_at: 2026-11-30
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: —
autonomy_s3: P
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---

# mission-agent

## Review boundary

- System in focus: Installed personal agent harness, including its mission registry, native system missions, dispatcher and approval surface.
- Purpose and identity: Run persistent user-defined missions with distinct tools, instructions, memory and triggers.
- Relevant environment: User, local files, Claude Agent SDK/provider, configured tools, scheduled events and local management surface.
- Standard-distribution boundary: Shipped Node runtime and system missions; SDK supplies inference/tool loop but first-party harness binds mission-specific execution, safety and state.
- Credited operating / distribution surfaces: Dispatcher, run engine, mission admin, manifest registry, approval queue, settings and chat surfaces.
- Adjacent first-party surfaces excluded from ownership: Fake SDK tests, unimplemented design chapters, external user-written tools, maintenance development and CI.
- First-party operating / deployment modes considered: Local terminal/web, scheduled missions, user-configured tools, Telegram implementation (README says untested against real service).
- Recursion level: One personal agent across its mission portfolio.
- Reviewed revision: c2a0c6c8a6fe1b3d23ee2bc47383a65691c087ff
- Observation date: 2026-11-30
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The dispatcher admits one turn per mission at a time and routes triggers/messages. The engine executes a mission through Claude Agent SDK with manifest-derived instructions, tools, session and limits. Chat mission may hand off the user's message; scope classifier suggests a switch for user confirmation. The native mission admin drafts manifests and changes; the safety gate requires explicit user approval for registry mutations. Mission registry persists validated definitions and reloads them; the harness applies updates to future operation. [src/harness/dispatcher.ts](https://github.com/Gabriele333/mission-agent/blob/c2a0c6c8a6fe1b3d23ee2bc47383a65691c087ff/src/harness/dispatcher.ts); [src/run/engine.ts](https://github.com/Gabriele333/mission-agent/blob/c2a0c6c8a6fe1b3d23ee2bc47383a65691c087ff/src/run/engine.ts); [src/run/options.ts](https://github.com/Gabriele333/mission-agent/blob/c2a0c6c8a6fe1b3d23ee2bc47383a65691c087ff/src/run/options.ts); [src/manifest/system.ts](https://github.com/Gabriele333/mission-agent/blob/c2a0c6c8a6fe1b3d23ee2bc47383a65691c087ff/src/manifest/system.ts); [src/safety/gate.ts](https://github.com/Gabriele333/mission-agent/blob/c2a0c6c8a6fe1b3d23ee2bc47383a65691c087ff/src/safety/gate.ts); [src/tools/mission-registry.ts](https://github.com/Gabriele333/mission-agent/blob/c2a0c6c8a6fe1b3d23ee2bc47383a65691c087ff/src/tools/mission-registry.ts); [src/manifest/registry.ts](https://github.com/Gabriele333/mission-agent/blob/c2a0c6c8a6fe1b3d23ee2bc47383a65691c087ff/src/manifest/registry.ts)

## Operational model

Ordinary missions are model-driven operational units with durable scope and local memory. Native admin is an agent proposing changes to the portfolio, while the owner holds decisive current-control rights. Distinguish routing, configured enforcement, ordinary approval and adaptation proposals from autonomous organizational ownership.

## S1 — Operations

- State: A
- Function: Carry out mission-specific work.
- Disturbance / variety regulated: User requests, scheduled events and changing data/tool observations.
- Decisive decision or feedback right: Choose actions and compose results within the assigned mission.
- Decision owner: Mission model agent.
- Supporting / enforcement mechanisms: Dispatcher, SDK query loop, manifest-bound tools, memory, approval gate.
- Closure path: Event/message starts mission; native SDK integration delivers model-selected actions and observations; result/session are returned and persisted.
- Why this is / is not agent-owned: The model decides operational actions; approvals constrain side effects but do not replace the ordinary task loop.
- Evidence: [src/run/engine.ts](https://github.com/Gabriele333/mission-agent/blob/c2a0c6c8a6fe1b3d23ee2bc47383a65691c087ff/src/run/engine.ts); [src/run/options.ts](https://github.com/Gabriele333/mission-agent/blob/c2a0c6c8a6fe1b3d23ee2bc47383a65691c087ff/src/run/options.ts); [src/harness/dispatcher.ts](https://github.com/Gabriele333/mission-agent/blob/c2a0c6c8a6fe1b3d23ee2bc47383a65691c087ff/src/harness/dispatcher.ts); [src/manifest/system.ts](https://github.com/Gabriele333/mission-agent/blob/c2a0c6c8a6fe1b3d23ee2bc47383a65691c087ff/src/manifest/system.ts)
- Basis: Pinned source inspection.
- Confidence: High.
- Caveats: No live SDK/provider calls performed.
- Boundary reachability: The installed harness binds standard system and registered mission manifests to the shipped run engine; no new run loop is required.


## S2 — Coordination

- State: —
- Function: Regulate concrete interference between distinct mission operations.
- Disturbance / variety regulated: Potential overlap of mission scope and chat traffic.
- Decisive decision or feedback right: No autonomous inter-mission conflict-resolution right evidenced.
- Decision owner: Not established.
- Supporting / enforcement mechanisms: One turn per mission, trigger queue, mission-local file boundaries, chat routing and scope switch suggestion.
- Closure path: Dispatcher serializes individual missions; scope classifier proposes a different chat target, with switch decided by user.
- Why this is / is not agent-owned: Routing a message or statically preventing cross-mission file access does not establish an agent-owned inter-S1 adjustment path.
- Evidence: [src/harness/dispatcher.ts](https://github.com/Gabriele333/mission-agent/blob/c2a0c6c8a6fe1b3d23ee2bc47383a65691c087ff/src/harness/dispatcher.ts); [src/triage/classify.ts](https://github.com/Gabriele333/mission-agent/blob/c2a0c6c8a6fe1b3d23ee2bc47383a65691c087ff/src/triage/classify.ts); [src/triage/decide.ts](https://github.com/Gabriele333/mission-agent/blob/c2a0c6c8a6fe1b3d23ee2bc47383a65691c087ff/src/triage/decide.ts); [src/tools/mission-call.ts](https://github.com/Gabriele333/mission-agent/blob/c2a0c6c8a6fe1b3d23ee2bc47383a65691c087ff/src/tools/mission-call.ts); [src/safety/gate.ts](https://github.com/Gabriele333/mission-agent/blob/c2a0c6c8a6fe1b3d23ee2bc47383a65691c087ff/src/safety/gate.ts)
- Basis: Pinned source inspection.
- Confidence: Moderate.
- Caveats: The classifier is a topic router, not an arbiter of resource or task interference.


### Absence scope

- Surfaces inspected: Dispatcher, mission call, scope classifier, scheduler and safety path rules.
- Plausible first-party paths checked: Current mission switch, handover, per-mission queue and isolation.
- Why no material first-party path remains: These regulate ingress and enforce static boundaries; no material function-specific inter-S1 adjustment owner was found.


## S3 — Inside-and-now control

- State: P
- Function: Govern ongoing mission commitments and resource envelopes across the personal agent.
- Disturbance / variety regulated: Cost exposure, active/frozen missions, current tool and trigger commitments, blocked operations.
- Decisive decision or feedback right: Authorize changes to active mission portfolio and mission limits; intervene in runs and resume/pause.
- Decision owner: Personal agent owner. Native admin prepares proposals but cannot enact registry mutations without approval.
- Supporting / enforcement mechanisms: System mission admin, registry change tools, gate and approval queue, dispatcher, settings, manifest reload and SDK run limits.
- Closure path: Admin reads mission list and drafts edits/freeze; owner sees proposed input and authorizes or rejects; accepted registry mutation and notification change subsequent mission dispatch and limits. Owner can also intervene directly through management surfaces.
- Why this is / is not agent-owned: Agent proposes changes; required approval retains decisive authority with the owner. Static cost checks are enforcement, not an autonomous resource allocator.
- Evidence: [src/manifest/system.ts](https://github.com/Gabriele333/mission-agent/blob/c2a0c6c8a6fe1b3d23ee2bc47383a65691c087ff/src/manifest/system.ts); [src/tools/mission-registry.ts](https://github.com/Gabriele333/mission-agent/blob/c2a0c6c8a6fe1b3d23ee2bc47383a65691c087ff/src/tools/mission-registry.ts#L216-L369); [src/safety/gate.ts](https://github.com/Gabriele333/mission-agent/blob/c2a0c6c8a6fe1b3d23ee2bc47383a65691c087ff/src/safety/gate.ts#L188-L220); [src/manifest/registry.ts](https://github.com/Gabriele333/mission-agent/blob/c2a0c6c8a6fe1b3d23ee2bc47383a65691c087ff/src/manifest/registry.ts#L381-L430); [src/harness/harness.ts](https://github.com/Gabriele333/mission-agent/blob/c2a0c6c8a6fe1b3d23ee2bc47383a65691c087ff/src/harness/harness.ts#L524-L561); [src/harness/dispatcher.ts](https://github.com/Gabriele333/mission-agent/blob/c2a0c6c8a6fe1b3d23ee2bc47383a65691c087ff/src/harness/dispatcher.ts#L396-L522); [src/run/options.ts](https://github.com/Gabriele333/mission-agent/blob/c2a0c6c8a6fe1b3d23ee2bc47383a65691c087ff/src/run/options.ts#L247-L260)
- Basis: Pinned source inspection.
- Confidence: High.
- Caveats: Credits the portfolio-level edit/freeze and current resource envelope, not approval of individual external tool calls.
- Boundary reachability: The built-in mission admin is part of the installed distribution; registry actions are always approval-gated and accepted changes are propagated to dispatch.
- Whole-system current view: Mission list/status, read manifest, pending approvals and user-facing cost/mission management view.
- Current-control decision scope: Freeze/activate or change mission commitments, tools, triggers and resource limits; user controls active work.


## S3* — Complementary audit

- State: —
- Function: Independently challenge operational reports against actual outcomes.
- Disturbance / variety regulated: Incorrect task completion or unsafe changes.
- Decisive decision or feedback right: No dedicated complementary audit decision right established.
- Decision owner: Not established.
- Supporting / enforcement mechanisms: Run logbook, change records, approval details and SDK hooks.
- Closure path: Records expose ordinary execution; approval gate precedes side effects; classifier checks message scope.
- Why this is / is not agent-owned: No native audit actor or function-specific complementary evidence path identified; safety checking and logs are not independent audit.
- Evidence: [src/run/engine.ts](https://github.com/Gabriele333/mission-agent/blob/c2a0c6c8a6fe1b3d23ee2bc47383a65691c087ff/src/run/engine.ts); [src/harness/approval-details.ts](https://github.com/Gabriele333/mission-agent/blob/c2a0c6c8a6fe1b3d23ee2bc47383a65691c087ff/src/harness/approval-details.ts); [src/pages/settings-records.ts](https://github.com/Gabriele333/mission-agent/blob/c2a0c6c8a6fe1b3d23ee2bc47383a65691c087ff/src/pages/settings-records.ts); [src/safety/gate.ts](https://github.com/Gabriele333/mission-agent/blob/c2a0c6c8a6fe1b3d23ee2bc47383a65691c087ff/src/safety/gate.ts); [src/triage/classify.ts](https://github.com/Gabriele333/mission-agent/blob/c2a0c6c8a6fe1b3d23ee2bc47383a65691c087ff/src/triage/classify.ts)
- Basis: Pinned source inspection.
- Confidence: Moderate.
- Caveats: External auditors or custom tools could be added, but are not shipped audit ownership.


### Absence scope

- Surfaces inspected: Run engine, change records, approval queue, scope check and README status.
- Plausible first-party paths checked: Independent checks of claimed outcomes, ordinary hooks, tool approvals and records.
- Why no material first-party path remains: No supplied independent artifact-level check returning verdicts into current organizational control.


## S4 — Outside-and-then intelligence

- State: —
- Function: Model external/future environment and develop capability adaptation options.
- Disturbance / variety regulated: Changing needs, provider and tool availability.
- Decisive decision or feedback right: No qualifying shipped prospective adaptation loop established.
- Decision owner: Not established.
- Supporting / enforcement mechanisms: General mission web search, mission library, release check and owner-triggered updates.
- Closure path: Release version comparison and install route update software; user-directed mission creation configures work. README explicitly identifies self-improvement as not built.
- Why this is / is not agent-owned: Operational research and static update notices are not an agent-level prospective model returning adaptation options to current control.
- Evidence: [README.md](https://github.com/Gabriele333/mission-agent/blob/c2a0c6c8a6fe1b3d23ee2bc47383a65691c087ff/README.md); [src/manifest/system.ts](https://github.com/Gabriele333/mission-agent/blob/c2a0c6c8a6fe1b3d23ee2bc47383a65691c087ff/src/manifest/system.ts); [src/update/check.ts](https://github.com/Gabriele333/mission-agent/blob/c2a0c6c8a6fe1b3d23ee2bc47383a65691c087ff/src/update/check.ts); [src/pages/update-routes.ts](https://github.com/Gabriele333/mission-agent/blob/c2a0c6c8a6fe1b3d23ee2bc47383a65691c087ff/src/pages/update-routes.ts); [src/tools/mission-registry.ts](https://github.com/Gabriele333/mission-agent/blob/c2a0c6c8a6fe1b3d23ee2bc47383a65691c087ff/src/tools/mission-registry.ts)
- Basis: Pinned source inspection.
- Confidence: Moderate.
- Caveats: The release checker is deterministic maintenance, not a prospective organizational intelligence actor.


### Absence scope

- Surfaces inspected: Design/README implementation status, general/admin missions, release checker and update routes, mission library.
- Plausible first-party paths checked: Planned self-improvement, web-search mission, library install and release-version notification.
- Why no material first-party path remains: Planned loop is unimplemented; ordinary searches and installation controls lack native prospective option formation and feedback.


## S5 — Policy and identity

- State: —
- Function: Resolve ultimate policy/identity tensions at the personal-agent boundary.
- Disturbance / variety regulated: Mission purposes and user permission choices.
- Decisive decision or feedback right: No ultimate system-level policy decision conversation evidenced.
- Decision owner: Not established.
- Supporting / enforcement mechanisms: System mission instructions, owner approvals, manifest validation and settings.
- Closure path: Mission edits change subordinate work scope; system mission admin cannot revise its own or other system missions.
- Why this is / is not agent-owned: Owner authority over mission configuration/current commitments does not by itself prove a whole-agent S5 conversation.
- Evidence: [src/manifest/system.ts](https://github.com/Gabriele333/mission-agent/blob/c2a0c6c8a6fe1b3d23ee2bc47383a65691c087ff/src/manifest/system.ts); [src/safety/gate.ts](https://github.com/Gabriele333/mission-agent/blob/c2a0c6c8a6fe1b3d23ee2bc47383a65691c087ff/src/safety/gate.ts); [src/manifest/registry.ts](https://github.com/Gabriele333/mission-agent/blob/c2a0c6c8a6fe1b3d23ee2bc47383a65691c087ff/src/manifest/registry.ts); [src/tools/mission-registry.ts](https://github.com/Gabriele333/mission-agent/blob/c2a0c6c8a6fe1b3d23ee2bc47383a65691c087ff/src/tools/mission-registry.ts)
- Basis: Pinned source inspection.
- Confidence: Moderate.
- Caveats: Individual mission identities are a lower recursion; not promoted to whole-harness S5.


### Absence scope

- Surfaces inspected: System mission definitions, immutable system manifest guard, approval and registry edits.
- Plausible first-party paths checked: Mission creation/deletion, static security policies and system-mission change suggestions.
- Why no material first-party path remains: No shipped ultimate-policy issue resolution and returned identity-level decision for the assessed whole personal agent.


## Distributed OSS parent arrangement

The local owner governs current mission commitments. Repository contributors and development governance are outside runtime ownership.

## Self-hosted and non-human modes

Local installation and configured model/provider/tool services use the same approval-gated mission architecture.

## Recursion

Missions have distinct ongoing purposes, sessions and memory; no separate complete viable metasystem inferred for each.

## Variety and escalation

Mission-local operations absorb task variety; blocked side effects and registry changes escalate to the owner. Dispatcher and static cost limits enforce authorized envelopes.

## Evidence gaps

Static inspection of the pinned public revision; no live provider, Telegram or runtime trial, and no independent secondary semantic audit.

