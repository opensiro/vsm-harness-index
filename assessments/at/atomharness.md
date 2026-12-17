---
harness_id: atomharness
project_name: AtomHarness
repository: https://github.com/BWR-hhh/AtomHarness
review_ref: 711e98b7195a98f26e4435bb19916fa0e6186ea8
reviewed_at: 2026-12-17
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
# AtomHarness

## Review boundary

- System in focus: One full AtomHarness LIBERO-PRO robot episode, not the benchmark campaign.
- Purpose and identity: Complete the supplied manipulation task through grounded goal atoms and recovery.
- Relevant environment: Robot/simulator state, objects, occlusion, changing perception and task instruction.
- Standard-distribution boundary: Released full atomharness configuration; external LLM endpoint and frozen VLA/SAM models are dependencies, not separate governed units.
- Credited operating / distribution surfaces: Episode planner, execution agenda, perception/registry, method recovery, LLM takeover and final verifier.
- Adjacent first-party surfaces excluded from ownership: Evaluation sweep, summary aggregation, simulator/model training and third-party frozen models.
- First-party operating / deployment modes considered: Full configuration credited; no_agent, no_vla and vla_alone are experimental ablations/baselines, not combined operating authorities.
- Recursion level: Episode-level operational harness; each benchmark episode is a separate instance.
- Reviewed revision: 711e98b7195a98f26e4435bb19916fa0e6186ea8
- Observation date: 2026-12-17
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The full runner scans, plans, executes normalized atoms using script/VLA methods and recovers via fresh perception and exceptional planner/takeover calls. The executor owns the agenda and budgets; the models return task decisions or actions within those constraints.

## Operational model

A planner derives the initial goal/order; the executor expands and dispatches steps. A no-method or lost-object exception can transfer the current atom to an LLM tool loop, and verified success/retry returns control. Fresh measurements drive final goal repair and the episode result.

## S1 — Operations

- State: A
- Function: Perform the supplied robot manipulation task.
- Disturbance / variety regulated: Occlusion, bad grasp, wrong instance, lost object and exhausted method.
- Decisive decision or feedback right: LLM planner revises goal/order; takeover selects next tool and retry/give-up/verified-done.
- Decision owner: Planner and takeover LLM within the operational episode.
- Supporting / enforcement mechanisms: Structured parsing, robot guards, fixed method recovery, budget and verification.
- Closure path: LLM decision -> agenda/tool execution -> observed state -> verify/retry or handback -> result.
- Why this is / is not agent-owned: Agent selects and executes meaningful task actions and adapts to observations, not merely narrating a predetermined script.
- Boundary reachability: Full atomharness configuration has planner/agent endpoint and reachable takeover in executor no_method/lost handling.
- Evidence: [README.md](https://github.com/BWR-hhh/AtomHarness/blob/711e98b7195a98f26e4435bb19916fa0e6186ea8/README.md#L47-L59); [robots/libero/atomharness/executor.py](https://github.com/BWR-hhh/AtomHarness/blob/711e98b7195a98f26e4435bb19916fa0e6186ea8/robots/libero/atomharness/executor.py#L1854-L1872); [robots/libero/atomharness/executor.py](https://github.com/BWR-hhh/AtomHarness/blob/711e98b7195a98f26e4435bb19916fa0e6186ea8/robots/libero/atomharness/executor.py#L1911-L1939); [robots/libero/atomharness/agent.py](https://github.com/BWR-hhh/AtomHarness/blob/711e98b7195a98f26e4435bb19916fa0e6186ea8/robots/libero/atomharness/agent.py#L578-L630); [robots/libero/atomharness/agent.py](https://github.com/BWR-hhh/AtomHarness/blob/711e98b7195a98f26e4435bb19916fa0e6186ea8/robots/libero/atomharness/agent.py#L567-L575)
- Basis: structural
- Confidence: high
- Caveats: Static source only; no robot episode or provider was executed; experimental ablations do not establish additional standard modes.

## S2 — Coordination

- State: —
- Function: Coordinate autonomous S1 units.
- Disturbance / variety regulated: Potential conflicts between action methods and shared robot state.
- Decisive decision or feedback right: No distinct inter-unit coordination right.
- Decision owner: One episode agenda and executor; planner, VLA, scripts and takeover are mechanisms in one operational unit.
- Supporting / enforcement mechanisms: Ordering, preconditions, registry and single robot guard.
- Closure path: Current step -> recovery/handback -> same agenda.
- Why this is / is not agent-owned: Task sequencing and handback are not regulation of relationships between distinct S1 units.
- Evidence: [README.md](https://github.com/BWR-hhh/AtomHarness/blob/711e98b7195a98f26e4435bb19916fa0e6186ea8/README.md#L96-L132); [robots/libero/atomharness/executor.py](https://github.com/BWR-hhh/AtomHarness/blob/711e98b7195a98f26e4435bb19916fa0e6186ea8/robots/libero/atomharness/executor.py#L631-L648); [robots/libero/atomharness/executor.py](https://github.com/BWR-hhh/AtomHarness/blob/711e98b7195a98f26e4435bb19916fa0e6186ea8/robots/libero/atomharness/executor.py#L1911-L1939); [robots/libero/atomharness/agent.py](https://github.com/BWR-hhh/AtomHarness/blob/711e98b7195a98f26e4435bb19916fa0e6186ea8/robots/libero/atomharness/agent.py#L598-L630)
- Basis: structural
- Confidence: high
- Caveats: No multi-robot organizational coordination inferred from parallel benchmark episodes.

### Absence scope

- Surfaces inspected: Full episode runner, agenda, methods, takeover and evaluation configurations.
- Plausible first-party paths checked: Method arbitration, shared robot resources, parallel evaluation episodes.
- Why no material first-party path remains: Sequential mechanisms serve one task/robot; benchmark parallelism is a campaign, not an operating inter-S1 feedback relation.

## S3 — Inside-and-now control

- State: —
- Function: Current whole-system operational control.
- Disturbance / variety regulated: Episode resource exhaustion and blocked goal atoms.
- Decisive decision or feedback right: No cross-unit current-control allocation right.
- Decision owner: Episode executor applies fixed budgets; agent revises current task plan.
- Supporting / enforcement mechanisms: Budget, step guards, agenda repair and shutdown.
- Closure path: Current task status -> fixed budget check/repair -> episode continuation or stop.
- Why this is / is not agent-owned: These mechanisms constrain or perform S1 within one episode, not whole-system allocation among operating units.
- Evidence: [robots/libero/atomharness/executor.py](https://github.com/BWR-hhh/AtomHarness/blob/711e98b7195a98f26e4435bb19916fa0e6186ea8/robots/libero/atomharness/executor.py#L631-L655); [robots/libero/atomharness/executor.py](https://github.com/BWR-hhh/AtomHarness/blob/711e98b7195a98f26e4435bb19916fa0e6186ea8/robots/libero/atomharness/executor.py#L1854-L1872); [robots/libero/atomharness/executor.py](https://github.com/BWR-hhh/AtomHarness/blob/711e98b7195a98f26e4435bb19916fa0e6186ea8/robots/libero/atomharness/executor.py#L2064-L2092); [robots/libero/atomharness/executor.py](https://github.com/BWR-hhh/AtomHarness/blob/711e98b7195a98f26e4435bb19916fa0e6186ea8/robots/libero/atomharness/executor.py#L2214-L2227)
- Basis: structural
- Confidence: high
- Caveats: Fixed episode budgets are substantive enforcement but not evidence of an autonomous S3.

### Absence scope

- Surfaces inspected: Executor lifecycle, planner revision, budget checks and final repair.
- Plausible first-party paths checked: Planner priority/order and resource limits as possible current control.
- Why no material first-party path remains: Goal management and fixed budget limits remain inside the single operational robot task; no separate agent-owned current organizational control path.

## S3* — Complementary audit

- State: —
- Function: Complementary audit of operational reality.
- Disturbance / variety regulated: Earlier atom verdict may be stale or incorrect.
- Decisive decision or feedback right: No distinct complementary audit right returning to organizational current control.
- Decision owner: Same episode executor and same atom verification function.
- Supporting / enforcement mechanisms: Fresh camera look, flag-free final check and repairs.
- Closure path: Final look -> same verifier -> atom status -> same agenda repair.
- Why this is / is not agent-owned: Fresh re-observation is strong task feedback counterevidence, but does not establish a separate audit relation independent of the episode's ordinary verification.
- Evidence: [robots/libero/atomharness/executor.py](https://github.com/BWR-hhh/AtomHarness/blob/711e98b7195a98f26e4435bb19916fa0e6186ea8/robots/libero/atomharness/executor.py#L607-L615); [robots/libero/atomharness/agent.py](https://github.com/BWR-hhh/AtomHarness/blob/711e98b7195a98f26e4435bb19916fa0e6186ea8/robots/libero/atomharness/agent.py#L567-L575); [robots/libero/atomharness/executor.py](https://github.com/BWR-hhh/AtomHarness/blob/711e98b7195a98f26e4435bb19916fa0e6186ea8/robots/libero/atomharness/executor.py#L2064-L2127); [robots/libero/atomharness/executor.py](https://github.com/BWR-hhh/AtomHarness/blob/711e98b7195a98f26e4435bb19916fa0e6186ea8/robots/libero/atomharness/executor.py#L2164-L2190)
- Basis: structural
- Confidence: high
- Caveats: The flag-free fresh sensing is explicitly considered; not dismissed as mere logging.

### Absence scope

- Surfaces inspected: Ordinary agent done verification, final F1/F2 rounds and repair path.
- Plausible first-party paths checked: Fresh camera independent of simulator termination flag; all-live-atom checks.
- Why no material first-party path remains: The same episode verifier, goals, registry and executor own both routine and final checks; repairs return directly to S1, not a separate complementary audit-to-control path.

## S4 — Outside-and-then intelligence

- State: —
- Function: Prospective external intelligence and adaptation.
- Disturbance / variety regulated: Current task environment changes and method failure.
- Decisive decision or feedback right: No prospective capability adaptation decision beyond current episode.
- Decision owner: Planner and takeover revise current goals/observations.
- Supporting / enforcement mechanisms: Fresh perception, registry correction and within-episode memory; frozen dependencies.
- Closure path: Current failure -> local task revision -> resumed episode.
- Why this is / is not agent-owned: External physical observations are task input; revision is current recovery, not adaptation of future organizational capability.
- Evidence: [README.md](https://github.com/BWR-hhh/AtomHarness/blob/711e98b7195a98f26e4435bb19916fa0e6186ea8/README.md#L71-L75); [robots/libero/atomharness/executor.py](https://github.com/BWR-hhh/AtomHarness/blob/711e98b7195a98f26e4435bb19916fa0e6186ea8/robots/libero/atomharness/executor.py#L1828-L1872); [robots/libero/atomharness/executor.py](https://github.com/BWR-hhh/AtomHarness/blob/711e98b7195a98f26e4435bb19916fa0e6186ea8/robots/libero/atomharness/executor.py#L1960-L1964); [robots/libero/atomharness/agent.py](https://github.com/BWR-hhh/AtomHarness/blob/711e98b7195a98f26e4435bb19916fa0e6186ea8/robots/libero/atomharness/agent.py#L625-L630)
- Basis: structural
- Confidence: high
- Caveats: No claim about unpublished training or future work.

### Absence scope

- Surfaces inspected: Planner query and revision, perception recovery, agent memory and benchmark configuration.
- Plausible first-party paths checked: Model checkpoint choice, memory carryover and revision of goal atoms.
- Why no material first-party path remains: Frozen model and episode-only memory; no reachable agent-owned prospective adaptation path identified.

## S5 — Policy and identity

- State: —
- Function: Decide ultimate identity/policy.
- Disturbance / variety regulated: Ambiguity about task interpretation.
- Decisive decision or feedback right: No ultimate policy choice.
- Decision owner: Supplied task/configuration and fixed harness guards; LLM interprets current goal.
- Supporting / enforcement mechanisms: Goal normalization, budget and executor.
- Closure path: Revised goal atoms return to current agenda within fixed task boundary.
- Why this is / is not agent-owned: Revising task interpretation does not change harness purpose or ultimate authority.
- Evidence: [README.md](https://github.com/BWR-hhh/AtomHarness/blob/711e98b7195a98f26e4435bb19916fa0e6186ea8/README.md#L96-L132); [robots/libero/atomharness/executor.py](https://github.com/BWR-hhh/AtomHarness/blob/711e98b7195a98f26e4435bb19916fa0e6186ea8/robots/libero/atomharness/executor.py#L1854-L1872); [robots/libero/atomharness/executor.py](https://github.com/BWR-hhh/AtomHarness/blob/711e98b7195a98f26e4435bb19916fa0e6186ea8/robots/libero/atomharness/executor.py#L1960-L1964); [robots/libero/atomharness/executor.py](https://github.com/BWR-hhh/AtomHarness/blob/711e98b7195a98f26e4435bb19916fa0e6186ea8/robots/libero/atomharness/executor.py#L2214-L2227)
- Basis: structural
- Confidence: high
- Caveats: Source-only review; no operator policy or model endpoint behavior assumed.

### Absence scope

- Surfaces inspected: Full configuration, planner goal revision, executor lifecycle and constraints.
- Plausible first-party paths checked: LLM revise_goal/give_up and fixed configuration alternatives.
- Why no material first-party path remains: No authority to redefine identity or govern policy outside current task; benchmark ablations are experiment choices.

## Recursion

S1 is the episode-level operating unit. Goal atoms and method switches are internal components, not demonstrated recursive viable units.

## Variety and escalation

Perception ambiguity and method errors are reduced by scripted/VLA recovery, fresh measurements, bounded planner queries and takeover; budget exhaustion or a verified terminal outcome stops the episode.

## Evidence gaps

No live manipulation trial, external endpoint response or runtime benchmark replication was performed. The structural assessment covers the pinned public full configuration rather than inference from reported success rates.

