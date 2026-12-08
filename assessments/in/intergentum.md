---
harness_id: intergentum
project_name: Intergentum
repository: https://github.com/VBDUnit/intergentum
review_ref: 6a7395a45ad574162a1c6fc6b140001717a651b9
reviewed_at: 2026-12-08
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: C
autonomy_s3: P
autonomy_s3_star: C
autonomy_s4: —
autonomy_s5: —
---

# Intergentum

## Review boundary

- System in focus: One shipped Intergentum instance operating a multi-agent room.
- Purpose and identity: Model-backed user work through roles, tools and room-linked agents.
- Relevant environment: User requests, peer agents, artifacts, permitted external tools and model providers.
- Standard-distribution boundary: Microkernel, inference, roles, basic tools, rights, idle/loop guards, budget control, GUI and recorder.
- Credited operating / distribution surfaces: Concierge and specialist roles, room-linked execution, idle guard, operator budget and recorder modes.
- Adjacent first-party surfaces excluded from ownership: Development notes, maintainer organization, tests, fixtures and external provider/MCP internals.
- First-party operating / deployment modes considered: Shipped GUI-operated local/service instance and embedded composition of the same modules; no external extensions credited.
- Recursion level: A room containing cooperating specialist work units; nested rooms may be tool-facing units.
- Reviewed revision: 6a7395a45ad574162a1c6fc6b140001717a651b9
- Observation date: 2026-12-08
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

A microkernel maintains activity trees, feeds, message-driven inference, permissions and snapshots. Role tools instantiate agents with task messages and role rights. The concierge selects specialists and checks their evidence; agents produce research, documents and artifacts. Idle guard monitors waits and dependency cycles. Budget control accounts across room ancestry and can inject warnings or terminate activity. GUI exposes budgets and recorder controls; recorded world frames permit internal-state restoration, not external rollback.

## Operational model

Distinct specialists choose actions for different deliverables, e.g. research and artifact creation. The concierge combines reports. Ordinary task decomposition is not whole-room control; operator resource decisions are separate from deterministic enforcement.

## S1 — Operations

- State: A
- Function: Produce answers and artifacts through model-backed specialist work.
- Disturbance / variety regulated: Task variation, tool results and failures.
- Decisive decision or feedback right: Choose actions, tools, specialists and responses.
- Decision owner: Concierge and specialist models.
- Supporting / enforcement mechanisms: Inference, role rights, feed and tool dispatch.
- Closure path: Tool results and messages wake agents and influence subsequent actions.
- Boundary reachability: Shipped inference, agent-creation and default concierge path.
- Why this is / is not agent-owned: Removing model discretion eliminates substantive task choices.
- Evidence: [modules/roles/.roles/concierge.md](https://github.com/VBDUnit/intergentum/blob/6a7395a45ad574162a1c6fc6b140001717a651b9/modules/roles/.roles/concierge.md), [modules/roles/tools/agents.py](https://github.com/VBDUnit/intergentum/blob/6a7395a45ad574162a1c6fc6b140001717a651b9/modules/roles/tools/agents.py), [modules/inference/handlers/feed.py](https://github.com/VBDUnit/intergentum/blob/6a7395a45ad574162a1c6fc6b140001717a651b9/modules/inference/handlers/feed.py), [modules/basic_tools/tools/deliver.py](https://github.com/VBDUnit/intergentum/blob/6a7395a45ad574162a1c6fc6b140001717a651b9/modules/basic_tools/tools/deliver.py)
- Basis: explicit / structural
- Confidence: high
- Caveats: External provider internals not credited.


## S2 — Coordination

- State: C
- Function: Attenuate inter-agent reciprocal waits/deadlocks.
- Disturbance / variety regulated: Circular waits between room specialists.
- Decisive decision or feedback right: Detect specific conflict and communicate intervention; discretionary resolution remains to be composed.
- Decision owner: Idle guard executes configured actions; participants may adjust, but a distinct autonomous coordination decision owner is not established.
- Supporting / enforcement mechanisms: Probe, wait graph, cycle notices, escalation and optional wound-wait stop.
- Closure path: Notices enter feeds, interrupt waits and restart investigation; stop policy can delete eligible non-root agent after revalidation.
- Boundary reachability: Shipped scanner and default/stop policies.
- Why this is / is not agent-owned: Fixed detection/stop is not agent discretion; function-specific intervention path supports composition.
- Evidence: [modules/idle_guard/scanner.py](https://github.com/VBDUnit/intergentum/blob/6a7395a45ad574162a1c6fc6b140001717a651b9/modules/idle_guard/scanner.py), [modules/idle_guard/graph.py](https://github.com/VBDUnit/intergentum/blob/6a7395a45ad574162a1c6fc6b140001717a651b9/modules/idle_guard/graph.py), [modules/idle_guard/probe.py](https://github.com/VBDUnit/intergentum/blob/6a7395a45ad574162a1c6fc6b140001717a651b9/modules/idle_guard/probe.py), [modules/idle_guard/policies/default.yaml](https://github.com/VBDUnit/intergentum/blob/6a7395a45ad574162a1c6fc6b140001717a651b9/modules/idle_guard/policies/default.yaml), [modules/idle_guard/policies/stop.yaml](https://github.com/VBDUnit/intergentum/blob/6a7395a45ad574162a1c6fc6b140001717a651b9/modules/idle_guard/policies/stop.yaml)
- Basis: structural
- Confidence: high
- Caveats: Default policy announces/escalates; stop is opt-in.
- Distinct S1 units: Specialist agents pursuing different meaningful deliverables in a room.
- Inter-S1 disturbance: Reciprocal dependency cycles can block progress.
- Attenuating coordination relation: Probe waits, detect cycles, notify/interrupt or optionally stop a participant.
- Feedback into subsequent S1 behaviour: Notices/cancellation alter waits and subsequent dependency graph.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: Detector reconstructs a concrete interference pattern and targets it.

## S3 — Inside-and-now control

- State: P
- Function: Regulate shared current room resources.
- Disturbance / variety regulated: Competing agent spend and budget exhaustion.
- Decisive decision or feedback right: Revise room resource limits after viewing usage and pressure.
- Decision owner: Legitimate room operator.
- Supporting / enforcement mechanisms: Hierarchical accounting, editable budgets, pressure warnings and optional termination.
- Closure path: Changed room metadata enters descendant budget/pressure logic, influencing later actions.
- Boundary reachability: Shipped GUI budget settings and budget-control module.
- Why this is / is not agent-owned: Without operator only previously configured rules remain.
- Evidence: [modules/budget_control/public/gui.py](https://github.com/VBDUnit/intergentum/blob/6a7395a45ad574162a1c6fc6b140001717a651b9/modules/budget_control/public/gui.py), [modules/budget_control/accounting.py](https://github.com/VBDUnit/intergentum/blob/6a7395a45ad574162a1c6fc6b140001717a651b9/modules/budget_control/accounting.py), [modules/budget_control/pressure.py](https://github.com/VBDUnit/intergentum/blob/6a7395a45ad574162a1c6fc6b140001717a651b9/modules/budget_control/pressure.py), [modules/budget_control/settings.toml](https://github.com/VBDUnit/intergentum/blob/6a7395a45ad574162a1c6fc6b140001717a651b9/modules/budget_control/settings.toml), [modules/budget_control/tools/status.py](https://github.com/VBDUnit/intergentum/blob/6a7395a45ad574162a1c6fc6b140001717a651b9/modules/budget_control/tools/status.py)
- Basis: structural
- Confidence: medium
- Caveats: Zero/default thresholds do not imply active enforcement; configured mode credited. Concierge decomposition alone does not establish A.
- Whole-system current view: Room aggregate budget articles/usage and per-agent pressure, statistics and activity tree.
- Current-control decision scope: Operator revises shared room budget articles and reset rules; descendant accounting/pressure consumes revised declarations.

## S3* — Complementary audit

- State: C
- Function: Inspect recorded operational reality beyond reports.
- Disturbance / variety regulated: Unexpected tool result or misleading agent report.
- Decisive decision or feedback right: Inspect historical raw feed/call state and choose corrective restoration.
- Decision owner: Separate operator; autonomous audit actor/criteria remain uncomposed.
- Supporting / enforcement mechanisms: Recorder frame access, breakpoint, seek and restore.
- Closure path: Selected recorded state can be restored and operation resumed.
- Boundary reachability: Shipped recorder and GUI timeline expose frame and return-here path.
- Why this is / is not agent-owned: Recorder supplies complementary access/correction, not autonomous judgment.
- Evidence: [modules/recorder/public/api.py](https://github.com/VBDUnit/intergentum/blob/6a7395a45ad574162a1c6fc6b140001717a651b9/modules/recorder/public/api.py), [modules/recorder/public/tabs.py](https://github.com/VBDUnit/intergentum/blob/6a7395a45ad574162a1c6fc6b140001717a651b9/modules/recorder/public/tabs.py), [modules/recorder/seek.py](https://github.com/VBDUnit/intergentum/blob/6a7395a45ad574162a1c6fc6b140001717a651b9/modules/recorder/seek.py), [README.md](https://github.com/VBDUnit/intergentum/blob/6a7395a45ad574162a1c6fc6b140001717a651b9/README.md)
- Basis: structural
- Confidence: medium
- Caveats: Recording must exist; external effects do not roll back.
- Claim being audited: Reported result corresponds to observed inputs/tool execution.
- Ordinary reporting path: Specialist reports and evidence sections; current status/usage views.
- Complementary access path: Historical feeds and tool calls/results read from recorded world frames.
- Independence boundary: Kernel-captured state, not the audited agent's restatement; separate judgment required.
- Who acts on findings: Operator chooses restoration/resumption or current intervention.

## S4 — Outside-and-then intelligence

- State: —
- Function: No separate prospective adaptation loop.
- Disturbance / variety regulated: Future model/tool/user environment changes.
- Decisive decision or feedback right: No material shipped decisive path established.
- Decision owner: No qualifying owner established.
- Supporting / enforcement mechanisms: Role reassignment, research tasks, provider settings and budget-reactive selection.
- Closure path: No function-specific closure.
- Boundary reachability: Reviewed room/runtime paths.
- Why this is / is not agent-owned: Inspected capabilities do not establish this decision.
- Evidence: [modules/roles/tools/roles.py](https://github.com/VBDUnit/intergentum/blob/6a7395a45ad574162a1c6fc6b140001717a651b9/modules/roles/tools/roles.py), [modules/roles/.roles/concierge.md](https://github.com/VBDUnit/intergentum/blob/6a7395a45ad574162a1c6fc6b140001717a651b9/modules/roles/.roles/concierge.md), [modules/budget_control/pressure.py](https://github.com/VBDUnit/intergentum/blob/6a7395a45ad574162a1c6fc6b140001717a651b9/modules/budget_control/pressure.py), [README.md](https://github.com/VBDUnit/intergentum/blob/6a7395a45ad574162a1c6fc6b140001717a651b9/README.md)
- Basis: structural
- Confidence: medium
- Caveats: Bounded to the pinned operating distribution.


### Absence scope

- Surfaces inspected: Role/agent tooling, provider configuration, budget provider selection and research guidance.
- Plausible first-party paths checked: Research roles, role reassignment and operator reconfiguration.
- Why no material first-party path remains: Task research and reactive configured choices do not form a future capability option-selection-and-return loop.

## S5 — Policy and identity

- State: —
- Function: No established ultimate-policy arbitration.
- Disturbance / variety regulated: Identity or purpose conflicts beyond task/resource decisions.
- Decisive decision or feedback right: No material shipped decisive path established.
- Decision owner: No qualifying owner established.
- Supporting / enforcement mechanisms: User task input, role/right configuration and room authority.
- Closure path: No function-specific closure.
- Boundary reachability: Reviewed room/runtime paths.
- Why this is / is not agent-owned: Inspected capabilities do not establish this decision.
- Evidence: [modules/roles/.roles/concierge.md](https://github.com/VBDUnit/intergentum/blob/6a7395a45ad574162a1c6fc6b140001717a651b9/modules/roles/.roles/concierge.md), [modules/roles/grants.py](https://github.com/VBDUnit/intergentum/blob/6a7395a45ad574162a1c6fc6b140001717a651b9/modules/roles/grants.py), [modules/roles/tools/roles.py](https://github.com/VBDUnit/intergentum/blob/6a7395a45ad574162a1c6fc6b140001717a651b9/modules/roles/tools/roles.py), [modules/budget_control/public/gui.py](https://github.com/VBDUnit/intergentum/blob/6a7395a45ad574162a1c6fc6b140001717a651b9/modules/budget_control/public/gui.py), [README.md](https://github.com/VBDUnit/intergentum/blob/6a7395a45ad574162a1c6fc6b140001717a651b9/README.md)
- Basis: structural
- Confidence: medium
- Caveats: Bounded to the pinned operating distribution.


### Absence scope

- Surfaces inspected: Concierge instructions, rights grants/revocation, budget/room controls and security boundary.
- Plausible first-party paths checked: User clarification, role/right edits, guard escalation and budget revision.
- Why no material first-party path remains: These close task, current resource and safety decisions, not an identity-level issue and binding policy-return circuit.

## Recursion

Nested agent rooms can be callable tools; the vector concerns the operating room, not the upstream maintainer organization.

## Variety and escalation

Permissioned tools and inference absorb task variety; idle guard escalates dependency disturbances; budget control supplies room pressure; recorder provides internal-state inspection/restoration.

## Evidence gaps

Pinned source inspection. Prior full unittest attempt was terminated before completion; no suite PASS claimed. No live provider benchmark, independent secondary semantic agreement or maturity claim.
