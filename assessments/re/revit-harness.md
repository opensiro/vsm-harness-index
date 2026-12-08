---
harness_id: revit-harness
project_name: Revit Harness
repository: https://github.com/revitbridge/revit-harness
review_ref: 44f7f77a4643be192b300a6b8022e1ec51fa2f25
reviewed_at: 2026-12-08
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
# Revit Harness

## Review boundary

- System in focus: Shipped Python Revit analysis and proposal harness.
- Purpose and identity: Ground design answers and proposed actions in Revit facts; execute authorized writes and report receipts.
- Relevant environment: Revit Bridge add-in, designer, tool packs, model endpoint.
- Standard-distribution boundary: Shipped lean planner, service and CLI/MCP/app-server/Python clients, not the external Revit organization.
- Credited operating / distribution surfaces: Built-in lean planner, query/read tools, optional looker, sessions, confirmation and structured calls.
- Adjacent first-party surfaces excluded from ownership: Benchmark runner and fixtures, fake model and Revit tests, development and release work.
- First-party operating / deployment modes considered: CLI run/chat/call, MCP, app-server, Python embedding, person and unattended structured-call modes.
- Recursion level: Harness service and its operational conversation units, not the design organization.
- Reviewed revision: 44f7f77a4643be192b300a6b8022e1ec51fa2f25.
- Observation date: 2026-12-08.
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The [README](https://github.com/revitbridge/revit-harness/blob/44f7f77a4643be192b300a6b8022e1ec51fa2f25/README.md) describes a transport-free service shared by CLI, MCP and app-server. Engine resolves the planner and validates confirmation; lean implements the bounded model/tool loop with turn-local facts, optional image-description helper, session history and receipts. Exact-value structured calls bypass model deliberation. Model-origin writes require designer confirmation even in unattended mode; benchmarking is adjacent.

## Operational model

The planner selects live read/query actions, interprets feedback and produces an answer or a grounded proposed action. Read/analysis is a substantive operational outcome; write authorization is separately human-owned. The optional looker is a perception helper rather than a separately accountable design cell.

## S1 — Operations

- State: A
- Function: Autonomous Revit reading, analysis and proposal generation.
- Disturbance / variety regulated: Uncertain geometry, element identities, tool outputs and errors.
- Decisive decision or feedback right: Choose reads, interpret facts, choose further tools or conclude with answer/card.
- Decision owner: Lean planner model; designer separately owns write authorization.
- Supporting / enforcement mechanisms: Dispatch, turn budget, card validation, service approval.
- Closure path: Tool responses enter model messages and can cause further actions or final answer/card; confirmed writes return actual receipts.
- Boundary reachability: Shipped lean profile resolves the configured model and invokes planner through service clients.
- Why this is / is not agent-owned: Without the planner the discretionary read/analysis outcome does not occur.
- Evidence: [Planner and dispatch](https://github.com/revitbridge/revit-harness/blob/44f7f77a4643be192b300a6b8022e1ec51fa2f25/src/revit_harness/lean.py#L224-L439); [engine](https://github.com/revitbridge/revit-harness/blob/44f7f77a4643be192b300a6b8022e1ec51fa2f25/src/revit_harness/engine.py#L138-L181); [write boundary](https://github.com/revitbridge/revit-harness/blob/44f7f77a4643be192b300a6b8022e1ec51fa2f25/README.md#L292-L336).
- Basis: explicit / structural
- Confidence: high
- Caveats: A covers read/analysis and proposal production, not autonomous model-origin writes. No live Revit run.

## S2 — Coordination

- State: —
- Function: No distinct autonomous cells with evidenced mutual adjustment.
- Disturbance / variety regulated: Potential concurrent access to Revit.
- Decisive decision or feedback right: No cross-cell discretionary coordination right.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Per-thread active-turn guard, snapshot and selection checks, one-card limit.
- Closure path: No cross-cell coordination return.
- Why this is / is not agent-owned: No positive function-specific owner or constructor is established at the boundary.
- Evidence: [turn guard](https://github.com/revitbridge/revit-harness/blob/44f7f77a4643be192b300a6b8022e1ec51fa2f25/src/revit_harness/service.py#L89-L145); [confirmation](https://github.com/revitbridge/revit-harness/blob/44f7f77a4643be192b300a6b8022e1ec51fa2f25/src/revit_harness/engine.py#L343-L377); [planner/looker](https://github.com/revitbridge/revit-harness/blob/44f7f77a4643be192b300a6b8022e1ec51fa2f25/src/revit_harness/lean.py#L303-L439).
- Basis: structural
- Confidence: moderate
- Caveats: Bounded to the inspected supported distribution.

### Absence scope

- Surfaces inspected: Planner, looker, service thread guards, confirmation.
- Plausible first-party paths checked: Looker as separate S1; concurrent thread guards or stale-selection rejection as cross-cell adjustment.
- Why no material first-party path remains: Looker is subordinate sensing; guards prevent stale/local transaction errors rather than offer a decision path to mutually adjust distinct operational cells.

## S3 — Inside-and-now control

- State: —
- Function: No whole-harness current-control function established.
- Disturbance / variety regulated: Call budget, write risk, current thread state.
- Decisive decision or feedback right: No discretionary whole-harness commitment control right.
- Decision owner: Owner sets limits; designer authorizes individual cards.
- Supporting / enforcement mechanisms: Budget, exclusions, interruption, card confirmation.
- Closure path: Local proposal/receipt loop, not whole-system regulatory return.
- Why this is / is not agent-owned: No positive function-specific owner or constructor is established at the boundary.
- Evidence: [budget](https://github.com/revitbridge/revit-harness/blob/44f7f77a4643be192b300a6b8022e1ec51fa2f25/src/revit_harness/lean.py#L69-L126); [approval](https://github.com/revitbridge/revit-harness/blob/44f7f77a4643be192b300a6b8022e1ec51fa2f25/src/revit_harness/service.py#L407-L475); [auto policy](https://github.com/revitbridge/revit-harness/blob/44f7f77a4643be192b300a6b8022e1ec51fa2f25/src/revit_harness/auto.py).
- Basis: structural
- Confidence: moderate
- Caveats: Bounded to the inspected supported distribution.

### Absence scope

- Surfaces inspected: Turn/profile budget, unattended policy, service status and approval.
- Plausible first-party paths checked: Agent budget revision, shared commitments, designer intervention as whole-system current control.
- Why no material first-party path remains: Fixed limits enforce owner settings; approval/decline applies to individual action, not a whole-harness resource/commitment regulation path.

## S3* — Complementary audit

- State: —
- Function: No independent complementary audit judgment supplied.
- Disturbance / variety regulated: Incorrect design readings or execution claims.
- Decisive decision or feedback right: No independent audit judgment/return right.
- Decision owner: Planner uses ordinary read facts; bridge validates; looker describes images.
- Supporting / enforcement mechanisms: Query/look tools, receipt validation and report.
- Closure path: Receipt is normal execution feedback, not an independent audit channel.
- Why this is / is not agent-owned: No positive function-specific owner or constructor is established at the boundary.
- Evidence: [looker and planner](https://github.com/revitbridge/revit-harness/blob/44f7f77a4643be192b300a6b8022e1ec51fa2f25/src/revit_harness/lean.py#L269-L439); [report](https://github.com/revitbridge/revit-harness/blob/44f7f77a4643be192b300a6b8022e1ec51fa2f25/src/revit_harness/lean.py#L455-L500); [confirmation and receipt](https://github.com/revitbridge/revit-harness/blob/44f7f77a4643be192b300a6b8022e1ec51fa2f25/src/revit_harness/engine.py#L317-L377).
- Basis: structural
- Confidence: moderate
- Caveats: Bounded to the inspected supported distribution.

### Absence scope

- Surfaces inspected: Planner, looker, read tools, receipt validation/report, benchmark boundary.
- Plausible first-party paths checked: Looker challenging completed claims, validation as independent audit, benchmark return to current control.
- Why no material first-party path remains: Looker is ordinary turn perception; validation is routine execution feedback; benchmark is adjacent, not an independent runtime audit judgment loop.

## S4 — Outside-and-then intelligence

- State: —
- Function: No prospective capability adaptation loop established.
- Disturbance / variety regulated: Changing Revit/user environment or model capabilities.
- Decisive decision or feedback right: No first-party adaptation selection right found.
- Decision owner: Model plans current task; owner configures provider/profile.
- Supporting / enforcement mechanisms: Model routing, tool catalog, history, looker.
- Closure path: Current task feedback returns to next turn, not capability adaptation.
- Why this is / is not agent-owned: No established function-specific owner or constructor at the boundary.
- Evidence: [planner resolution](https://github.com/revitbridge/revit-harness/blob/44f7f77a4643be192b300a6b8022e1ec51fa2f25/src/revit_harness/engine.py#L138-L181); [context](https://github.com/revitbridge/revit-harness/blob/44f7f77a4643be192b300a6b8022e1ec51fa2f25/src/revit_harness/lean.py#L303-L439); [profiles](https://github.com/revitbridge/revit-harness/blob/44f7f77a4643be192b300a6b8022e1ec51fa2f25/src/revit_harness/profiles.py); [deployment and bench](https://github.com/revitbridge/revit-harness/blob/44f7f77a4643be192b300a6b8022e1ec51fa2f25/README.md).
- Basis: structural
- Confidence: moderate
- Caveats: Bounded to the inspected supported distribution.

### Absence scope

- Surfaces inspected: Model configuration, tool catalog, context and benchmark documentation.
- Plausible first-party paths checked: Model selection, next-turn receipt, external Revit observations, benchmark and owner configuration for prospective option selection.
- Why no material first-party path remains: Current environment sensing is operational; benchmark comparisons and configuration do not supply a runtime prospective adaptation decision and return.

## S5 — Policy and identity

- State: —
- Function: No identity-level or ultimate-policy decision closure established.
- Disturbance / variety regulated: Potential tension between design task and operational constraints.
- Decisive decision or feedback right: No identity/ultimate-policy question-and-return path.
- Decision owner: Owner configures static policy; designer authorizes particular writes.
- Supporting / enforcement mechanisms: Profile, unattended exclusions, confirmation.
- Closure path: Approval governs one card; configuration initializes operating constraints.
- Why this is / is not agent-owned: No established function-specific owner or constructor at the boundary.
- Evidence: [policy](https://github.com/revitbridge/revit-harness/blob/44f7f77a4643be192b300a6b8022e1ec51fa2f25/src/revit_harness/auto.py); [profiles](https://github.com/revitbridge/revit-harness/blob/44f7f77a4643be192b300a6b8022e1ec51fa2f25/src/revit_harness/profiles.py); [approval modes](https://github.com/revitbridge/revit-harness/blob/44f7f77a4643be192b300a6b8022e1ec51fa2f25/src/revit_harness/service.py#L37-L76); [designer confirmation](https://github.com/revitbridge/revit-harness/blob/44f7f77a4643be192b300a6b8022e1ec51fa2f25/README.md#L292-L336).
- Basis: structural
- Confidence: moderate
- Caveats: Bounded to the inspected supported distribution.

### Absence scope

- Surfaces inspected: Profiles, owner approval modes, exclusions, session operations.
- Plausible first-party paths checked: Approval response, profile selection or configuration for identity-level escalation and authoritative return.
- Why no material first-party path remains: These bound individual operations but do not supply a policy-level decision loop or qualifying parent governance mode.

## Distributed OSS parent arrangement

Maintainers are outside the assessed runtime; no organization-level parent governance is inferred.

## Self-hosted and non-human modes

Person approval, unattended structured calls and embedding were considered. Task authorization does not establish a metasystem parent mode.

## Recursion

Planner and optional looker form one operational cell; thread instances are not demonstrated recursive viable organizations.

## Variety and escalation

Reads, model choices, validation and limits absorb local variety. Grounded forms and approval cards return unresolved task choices to the designer; these are task-level channels.

## Evidence gaps

Source and documentation inspection only. No live model, Revit add-in or independent secondary semantic review. Downstream custom compositions may differ.
