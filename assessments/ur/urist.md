---
harness_id: urist
project_name: Urist
repository: https://github.com/nordicnode/urist
review_ref: 0cbf8b63db7829ac117fe8f1061ec0c370c90623
reviewed_at: 2026-12-07
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: —
autonomy_s3: P
autonomy_s3_star: C
autonomy_s4: —
autonomy_s5: —
---

# Urist

## Review boundary

- System in focus: One Urist daemon installation managing one Dwarf Fortress instance and its diary output.
- Purpose and identity: Sustain and develop a simulated fortress through autonomous play and report its history.
- Relevant environment: Game state, events, accessible game knowledge, model providers and operator.
- Standard-distribution boundary: Python daemon, DFHack observation/action adapter, planner, model decider, journal, diary, HTTP/MCP control.
- Credited operating / distribution surfaces: Native model mode, rule fallback, external-decider inbox, diary, live state and control endpoints.
- Adjacent first-party surfaces excluded from ownership: Development and evaluation scripts, separate scratch fort, CI, external HAL scheduler and model internals; Dwarf Fortress simulated inhabitants are environment entities.
- First-party operating / deployment modes considered: LLM, rule-only fallback, external decision inbox, operator daemon control.
- Recursion level: One managed fortress runtime.
- Reviewed revision: 0cbf8b63db7829ac117fe8f1061ec0c370c90623
- Observation date: 2026-12-07
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The daemon owns the RPC connection, assembles live snapshots and invokes a model decider or deterministic fallback. Planner validates and executes selected actions, persists outcomes and supplies fresh snapshots. Diary generation is a reporting output. Authenticated control can pause/resume the planner. [src/dfagent_harness/daemon.py](https://github.com/nordicnode/urist/blob/0cbf8b63db7829ac117fe8f1061ec0c370c90623/src/dfagent_harness/daemon.py#L2834-L2851), [src/dfagent_harness/daemon.py](https://github.com/nordicnode/urist/blob/0cbf8b63db7829ac117fe8f1061ec0c370c90623/src/dfagent_harness/daemon.py#L4326-L4334), [src/dfagent_harness/daemon.py](https://github.com/nordicnode/urist/blob/0cbf8b63db7829ac117fe8f1061ec0c370c90623/src/dfagent_harness/daemon.py#L4605-L4635), [docs/DAEMON.md](https://github.com/nordicnode/urist/blob/0cbf8b63db7829ac117fe8f1061ec0c370c90623/docs/DAEMON.md), [docs/HAL_DIARY_WORKER.md](https://github.com/nordicnode/urist/blob/0cbf8b63db7829ac117fe8f1061ec0c370c90623/docs/HAL_DIARY_WORKER.md)

## Operational model

The model chooses game actions from a bounded catalog against current world observations. The rule engine takes over when the model path fails. The diary writer creates a separate narrative from the observed history, not a second game controller. [src/dfagent_harness/decision_llm.py](https://github.com/nordicnode/urist/blob/0cbf8b63db7829ac117fe8f1061ec0c370c90623/src/dfagent_harness/decision_llm.py#L1677-L1736), [docs/HAL_DECIDER_WORKER.md](https://github.com/nordicnode/urist/blob/0cbf8b63db7829ac117fe8f1061ec0c370c90623/docs/HAL_DECIDER_WORKER.md), [docs/HAL_DIARY_WORKER.md](https://github.com/nordicnode/urist/blob/0cbf8b63db7829ac117fe8f1061ec0c370c90623/docs/HAL_DIARY_WORKER.md)
## S1 — Operations

- State: A
- Function: Play the fortress by selecting next game actions.
- Disturbance / variety regulated: Changing resources, jobs, threats and action outcomes.
- Decisive decision or feedback right: Choose actions or an idle tick from the observed situation.
- Decision owner: Configured model decider.
- Supporting / enforcement mechanisms: Snapshot assembler, catalog, planner, verified actions and rule fallback.
- Closure path: The daemon collects the resulting state and feeds it to the next tick.
- Boundary reachability: The llm configuration constructs ModelDecider and planner receives each assembled snapshot.
- Why this is / is not agent-owned: Model chooses actions; runtime validates and executes them.
- Evidence: [src/dfagent_harness/daemon.py](https://github.com/nordicnode/urist/blob/0cbf8b63db7829ac117fe8f1061ec0c370c90623/src/dfagent_harness/daemon.py#L2834-L2851), [src/dfagent_harness/daemon.py](https://github.com/nordicnode/urist/blob/0cbf8b63db7829ac117fe8f1061ec0c370c90623/src/dfagent_harness/daemon.py#L4326-L4334), [src/dfagent_harness/daemon.py](https://github.com/nordicnode/urist/blob/0cbf8b63db7829ac117fe8f1061ec0c370c90623/src/dfagent_harness/daemon.py#L4605-L4635), [src/dfagent_harness/planner.py](https://github.com/nordicnode/urist/blob/0cbf8b63db7829ac117fe8f1061ec0c370c90623/src/dfagent_harness/planner.py#L6803-L6835), [src/dfagent_harness/decision_llm.py](https://github.com/nordicnode/urist/blob/0cbf8b63db7829ac117fe8f1061ec0c370c90623/src/dfagent_harness/decision_llm.py#L1677-L1736)
- Caveats: Rule-only fallback is not the autonomous model mode.
- Basis: structural
- Confidence: medium

## S2 — Coordination

- State: —
- Function: No distinct inter-unit operational coordination established.
- Disturbance / variety regulated: Potential interference of action batches or two alternative deciders.
- Decisive decision or feedback right: No inter-S1 coordination discretion established.
- Decision owner: Not established.
- Supporting / enforcement mechanisms: One tick owner, action-target interference detection, separate diary mode and external inbox.
- Closure path: Action verification may be serialized; no distinct S1 conflict loop shown.
- Why this is / is not agent-owned: Actions within one model's tick are not separate S1 units. Rule and model deciders are alternative owners of the same play loop.
- Evidence: [src/dfagent_harness/planner.py](https://github.com/nordicnode/urist/blob/0cbf8b63db7829ac117fe8f1061ec0c370c90623/src/dfagent_harness/planner.py#L5452-L5534), [src/dfagent_harness/daemon.py](https://github.com/nordicnode/urist/blob/0cbf8b63db7829ac117fe8f1061ec0c370c90623/src/dfagent_harness/daemon.py#L2834-L2851), [docs/HAL_DECIDER_WORKER.md](https://github.com/nordicnode/urist/blob/0cbf8b63db7829ac117fe8f1061ec0c370c90623/docs/HAL_DECIDER_WORKER.md), [docs/HAL_DIARY_WORKER.md](https://github.com/nordicnode/urist/blob/0cbf8b63db7829ac117fe8f1061ec0c370c90623/docs/HAL_DIARY_WORKER.md)
- Caveats: Diary consumes records, but no concrete inter-unit disturbance and feedback between game play and diary owner is established.
- Basis: structural
- Confidence: medium

### Absence scope

- Surfaces inspected: Planner target interference, decider modes, external inbox and diary worker documentation.
- Plausible first-party paths checked: Simultaneous agent-owned game operations, fallback handoff, diary/game conflicts.
- Why no material first-party path remains: The target guard serializes actions within one operational unit; external/model/rule modes substitute for one another. Diary writes are reporting output; no qualifying inter-S1 conflict relation located.

## S3 — Inside-and-now control

- State: P
- Function: Regulate the whole current fortress-running commitment by holding and resuming it.
- Disturbance / variety regulated: A running or stalled game commitment may need intervention based on current status.
- Decisive decision or feedback right: Choose whether the entire live planner/game loop may continue.
- Decision owner: Authorized operator acting as parent of this daemon.
- Supporting / enforcement mechanisms: Daemon status, planner counters, journal, authenticated control endpoints and persisted pause flag.
- Closure path: Returned pause changes the live game and suppresses future planner ticks; resume re-enables them.
- Boundary reachability: The HTTP control routes call set_loop_paused; planner consults the flag.
- Why this is / is not agent-owned: Operator makes the whole-run intervention; fixed guards enforce it.
- Evidence: [src/dfagent_harness/daemon.py](https://github.com/nordicnode/urist/blob/0cbf8b63db7829ac117fe8f1061ec0c370c90623/src/dfagent_harness/daemon.py#L12514-L12559), [src/dfagent_harness/daemon.py](https://github.com/nordicnode/urist/blob/0cbf8b63db7829ac117fe8f1061ec0c370c90623/src/dfagent_harness/daemon.py#L3592-L3599), [src/dfagent_harness/server/routes_events.py](https://github.com/nordicnode/urist/blob/0cbf8b63db7829ac117fe8f1061ec0c370c90623/src/dfagent_harness/server/routes_events.py#L288-L301), [src/dfagent_harness/planner.py](https://github.com/nordicnode/urist/blob/0cbf8b63db7829ac117fe8f1061ec0c370c90623/src/dfagent_harness/planner.py#L8644-L8679), [docs/DAEMON.md](https://github.com/nordicnode/urist/blob/0cbf8b63db7829ac117fe8f1061ec0c370c90623/docs/DAEMON.md)
- Caveats: Narrow current-control mode over one installation, not agent-owned strategic regulation.
- Basis: structural
- Confidence: medium

- Whole-system current view: Daemon status exposes reachability, pause state, planner counters, journal counts and current run state; live observation and spectator provide game context.
- Current-control decision scope: Operator can suspend or resume the whole ongoing play commitment with persistent return into subsequent ticks.

## S3* — Complementary audit

- State: C
- Function: Corroborate reported unit deaths against separately acquired subsequent unit samples and suppress false needs-control responses.
- Disturbance / variety regulated: A watcher death event can falsely claim a unit is dead.
- Decisive decision or feedback right: Determine whether later recorded live samples refute the reported death.
- Decision owner: Fixed corroboration rule over independent observation evidence; no autonomous audit judgment actor established.
- Supporting / enforcement mechanisms: Store histories, refutation helper, journal and planner refutation filtering.
- Closure path: Refuted death is journaled and excluded from subsequent need-death control decisions.
- Boundary reachability: The daemon's live record-death path calls the corroboration helper and passes journal refutations to the planner.
- Why this is / is not agent-owned: This is a specific alternate evidence channel challenging the ordinary event report, but the refutation criterion is fixed.
- Evidence: [src/dfagent_harness/daemon.py](https://github.com/nordicnode/urist/blob/0cbf8b63db7829ac117fe8f1061ec0c370c90623/src/dfagent_harness/daemon.py#L5664-L5733), [src/dfagent_harness/daemon.py](https://github.com/nordicnode/urist/blob/0cbf8b63db7829ac117fe8f1061ec0c370c90623/src/dfagent_harness/daemon.py#L4489-L4495), [src/dfagent_harness/daemon.py](https://github.com/nordicnode/urist/blob/0cbf8b63db7829ac117fe8f1061ec0c370c90623/src/dfagent_harness/daemon.py#L4631-L4635), [src/dfagent_harness/planner.py](https://github.com/nordicnode/urist/blob/0cbf8b63db7829ac117fe8f1061ec0c370c90623/src/dfagent_harness/planner.py#L1072-L1114), [src/dfagent_harness/death_backfill.py](https://github.com/nordicnode/urist/blob/0cbf8b63db7829ac117fe8f1061ec0c370c90623/src/dfagent_harness/death_backfill.py#L107-L161)
- Caveats: Narrow death-report corroboration only; routine postconditions and generic logging are not credited.
- Basis: structural
- Confidence: medium

- Claim being audited: Watcher UNIT_DEATH report for a particular unit and tick.
- Ordinary reporting path: Recent event bus records.
- Complementary access path: Later independently collected live-unit samples in Store.
- Independence boundary: Different observation path and time from the reported death; fixed criterion, not a separate autonomous reviewer.
- Who acts on findings: Daemon journals refutation; planner filters the affected death from need-triggered responses.

## S4 — Outside-and-then intelligence

- State: —
- Function: No distinct adaptation of harness capability established.
- Disturbance / variety regulated: Possible future changes to game knowledge and provider availability.
- Decisive decision or feedback right: No separate prospective adaptation right established.
- Decision owner: Not established.
- Supporting / enforcement mechanisms: Wiki query, rule/model fallback, game planning, evaluation and diary.
- Closure path: Game decisions and immediate provider fallback affect current play, not a distinct prospective capability decision.
- Why this is / is not agent-owned: Environmental game planning is the S1 purpose; changing game state is not necessarily adapting the harness.
- Evidence: [README.md](https://github.com/nordicnode/urist/blob/0cbf8b63db7829ac117fe8f1061ec0c370c90623/README.md), [src/dfagent_harness/decision_llm.py](https://github.com/nordicnode/urist/blob/0cbf8b63db7829ac117fe8f1061ec0c370c90623/src/dfagent_harness/decision_llm.py#L1677-L1736), [src/dfagent_harness/wiki.py](https://github.com/nordicnode/urist/blob/0cbf8b63db7829ac117fe8f1061ec0c370c90623/src/dfagent_harness/wiki.py#L72-L130), [docs/EVALUATION.md](https://github.com/nordicnode/urist/blob/0cbf8b63db7829ac117fe8f1061ec0c370c90623/docs/EVALUATION.md), [docs/HAL_DECIDER_WORKER.md](https://github.com/nordicnode/urist/blob/0cbf8b63db7829ac117fe8f1061ec0c370c90623/docs/HAL_DECIDER_WORKER.md)
- Caveats: No inference from documented temporary trial or developer work.
- Basis: structural
- Confidence: medium

### Absence scope

- Surfaces inspected: Game planner, wiki search, provider failover, external decider config, evaluation and diary surfaces.
- Plausible first-party paths checked: Prospective capability choice based on environmental intelligence, trial feedback returning into an adaptation decision.
- Why no material first-party path remains: Wiki and forecasts serve play; fallback is immediate recovery. Trial and evaluation are developer/operator-adjacent without a packaged adaptation-decision loop.

## S5 — Policy and identity

- State: —
- Function: No runtime ultimate-policy closure established.
- Disturbance / variety regulated: Potential tension between survival purpose and future capability.
- Decisive decision or feedback right: No distinct identity-level adjudication path found.
- Decision owner: Not established.
- Supporting / enforcement mechanisms: Fixed system prompt, rule policy, goals API and operator config.
- Closure path: Operational goals and controls are returned to play, not ultimate-policy decisions.
- Why this is / is not agent-owned: Fixed priorities and configuration are constraints, not evidence of identity-level issue resolution.
- Evidence: [src/dfagent_harness/decision_llm.py](https://github.com/nordicnode/urist/blob/0cbf8b63db7829ac117fe8f1061ec0c370c90623/src/dfagent_harness/decision_llm.py#L147-L241), [src/dfagent_harness/server/routes_goals.py](https://github.com/nordicnode/urist/blob/0cbf8b63db7829ac117fe8f1061ec0c370c90623/src/dfagent_harness/server/routes_goals.py#L10-L69), [src/dfagent_harness/daemon.py](https://github.com/nordicnode/urist/blob/0cbf8b63db7829ac117fe8f1061ec0c370c90623/src/dfagent_harness/daemon.py#L12536-L12559), [docs/HARNESS_ROLE.md](https://github.com/nordicnode/urist/blob/0cbf8b63db7829ac117fe8f1061ec0c370c90623/docs/HARNESS_ROLE.md)
- Caveats: Parent authority over deployment is not disputed; no qualifying S5 return established.
- Basis: structural
- Confidence: medium

### Absence scope

- Surfaces inspected: Model system prompt, goals, control and configuration, external decider mode, harness role documentation.
- Plausible first-party paths checked: Escalation of identity/purpose conflicts, parent adjudication and return, autonomous ultimate-policy revision.
- Why no material first-party path remains: Reviewed mode supplies task goals and fixed priorities, not a specific identity/policy decision loop.

## Recursion

One daemon operates one fortress. Multiple independent instances are separate deployments, not evidence of VSM recursion.

## Variety and escalation

Live state and model selection absorb game-local variety; fallback, verification, action budgets and operator pause bound activity. Tick-stagnation guards surface and suppress stale decisions; no separately evidenced algedonic organizational channel is claimed.

## Evidence gaps

Static pinned source inspection only. No live game or provider execution, performance verification or independent semantic audit. External HAL scheduling is outside the credited first-party distribution. Death corroboration is narrowly scoped to the evidenced alternate data path.
