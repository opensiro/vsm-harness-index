---
harness_id: justrua
project_name: JustRUA
repository: https://github.com/ZefanW/JustRUA
review_ref: 3a23247c8301cbc1042b5c9427967e8fc15a82e6
reviewed_at: 2026-12-08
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

# JustRUA

## Review boundary

- System in focus: The shipped JustRUA policy adapter executing one robot-use episode in its documented RoboDojo/XPolicyLab integration.
- Purpose and identity: Model-directed simulated robot manipulation under measured environmental feedback.
- Relevant environment: Simulated robot, cameras, objects, task and physical step budget.
- Standard-distribution boundary: First-party policy, deployment factory, observation enrichment and native coding client; required external planner, simulator and Codex runtime used as dependencies.
- Credited operating / distribution surfaces: The episode factory wires the observer and one persistent coding conversation to the EEF policy.
- Adjacent first-party surfaces excluded from ownership: Paper, benchmark comparisons, replay explorer, experimental variants not shipped as policy, developer/test infrastructure.
- First-party operating / deployment modes considered: Standard live model episode; debug transport mode lacks autonomous actor and is not credited.
- Recursion level: One agent controlling one episode, including both arms as effectors.
- Reviewed revision: 3a23247c8301cbc1042b5c9427967e8fc15a82e6
- Observation date: 2026-12-08
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Deployment creates an observer and a CodingClient, instantiates JustRUAPolicy over the upstream Direct EEF planner and delegates episode execution to the native runner. The policy supplies three RGB/depth views and measured robot/camera state, uses a persistent conversation with restricted local coding, limits a motion to 20 controls and returns measured execution feedback before the next choice. Pending-motion confirmation restores gripper goals for discarded suffixes. The configured native runtime explicitly disables multi-agent, memory and skill discovery. The debug mode exercises transport without a live model/physics. [policy/JustRUA/deploy.py](https://github.com/ZefanW/JustRUA/blob/3a23247c8301cbc1042b5c9427967e8fc15a82e6/policy/JustRUA/deploy.py), [policy/JustRUA/policy.py](https://github.com/ZefanW/JustRUA/blob/3a23247c8301cbc1042b5c9427967e8fc15a82e6/policy/JustRUA/policy.py), [policy/JustRUA/actor/runtime.py](https://github.com/ZefanW/JustRUA/blob/3a23247c8301cbc1042b5c9427967e8fc15a82e6/policy/JustRUA/actor/runtime.py), [policy/JustRUA/actor/client.py](https://github.com/ZefanW/JustRUA/blob/3a23247c8301cbc1042b5c9427967e8fc15a82e6/policy/JustRUA/actor/client.py), [README.md](https://github.com/ZefanW/JustRUA/blob/3a23247c8301cbc1042b5c9427967e8fc15a82e6/README.md)

## Operational model

One model-backed actor chooses robot actions and local calculations; the deterministic planner and the two arms execute those choices. Measured sensor results and the executed prefix are returned to the same actor, not to separate operational divisions.

## S1 — Operations

- State: A
- Function: Perform simulated manipulation tasks.
- Disturbance / variety regulated: Changing object geometry, contact, gripper state and arrival errors.
- Decisive decision or feedback right: Choose the next absolute end-effector target or action using sensor data and local computation.
- Decision owner: One configured model-backed CodingClient conversation.
- Supporting / enforcement mechanisms: Observer, native coding tools, motion planner, action transport and bounded motion prefix.
- Closure path: Executed physical-step feedback, measured state and images enter the next decision.
- Boundary reachability: The shipped deploy factory creates the observer/client and policy; native model runtime and external planner are explicit dependencies.
- Why this is / is not agent-owned: Removing the model leaves observation/planning infrastructure but eliminates discretionary target choice.
- Evidence: [policy/JustRUA/deploy.py](https://github.com/ZefanW/JustRUA/blob/3a23247c8301cbc1042b5c9427967e8fc15a82e6/policy/JustRUA/deploy.py), [policy/JustRUA/policy.py](https://github.com/ZefanW/JustRUA/blob/3a23247c8301cbc1042b5c9427967e8fc15a82e6/policy/JustRUA/policy.py), [policy/JustRUA/actor/client.py](https://github.com/ZefanW/JustRUA/blob/3a23247c8301cbc1042b5c9427967e8fc15a82e6/policy/JustRUA/actor/client.py), [policy/JustRUA/actor/runtime.py](https://github.com/ZefanW/JustRUA/blob/3a23247c8301cbc1042b5c9427967e8fc15a82e6/policy/JustRUA/actor/runtime.py), [policy/JustRUA/tests/test_control.py](https://github.com/ZefanW/JustRUA/blob/3a23247c8301cbc1042b5c9427967e8fc15a82e6/policy/JustRUA/tests/test_control.py)
- Basis: explicit / structural
- Confidence: high
- Caveats: No claim of physical robot deployment, provider quality or independently replicated benchmark performance.

## S2 — Coordination

- State: —
- Function: No distinct inter-S1 coordination.
- Disturbance / variety regulated: Potential interference of simultaneous operations.
- Decisive decision or feedback right: No material first-party decisive path established.
- Decision owner: No qualifying owner established.
- Supporting / enforcement mechanisms: One conversation selects actions across both arms; deterministic motion planning and prefix confirmation.
- Closure path: No distinct function-specific closure.
- Boundary reachability: Reviewed shipped episode adapter and documented mode.
- Why this is / is not agent-owned: Mechanism remains part of single actor's operational loop.
- Evidence: [policy/JustRUA/policy.py](https://github.com/ZefanW/JustRUA/blob/3a23247c8301cbc1042b5c9427967e8fc15a82e6/policy/JustRUA/policy.py), [policy/JustRUA/deploy.py](https://github.com/ZefanW/JustRUA/blob/3a23247c8301cbc1042b5c9427967e8fc15a82e6/policy/JustRUA/deploy.py), [policy/JustRUA/actor/runtime.py](https://github.com/ZefanW/JustRUA/blob/3a23247c8301cbc1042b5c9427967e8fc15a82e6/policy/JustRUA/actor/runtime.py)
- Basis: structural
- Confidence: high
- Caveats: Boundary-relative absence, not impossibility of an extension.

### Absence scope

- Surfaces inspected: Policy, deploy factory and native runtime configuration.
- Plausible first-party paths checked: Dual arms, multiple cameras, batch entry point and agent settings.
- Why no material first-party path remains: Arms are effectors of one actor, not distinct S1 units; batch entry requires one environment per conversation and multi-agent is disabled.

## S3 — Inside-and-now control

- State: —
- Function: No separate current-control layer.
- Disturbance / variety regulated: Episode resource/time constraints and motion errors.
- Decisive decision or feedback right: No material first-party decisive path established.
- Decision owner: No qualifying owner established.
- Supporting / enforcement mechanisms: Simulator step budget, fixed motion prefix, runtime sandbox and pending-motion confirmation.
- Closure path: No distinct function-specific closure.
- Boundary reachability: Reviewed shipped episode adapter and documented mode.
- Why this is / is not agent-owned: Mechanism remains part of single actor's operational loop.
- Evidence: [policy/JustRUA/policy.py](https://github.com/ZefanW/JustRUA/blob/3a23247c8301cbc1042b5c9427967e8fc15a82e6/policy/JustRUA/policy.py), [policy/JustRUA/deploy.py](https://github.com/ZefanW/JustRUA/blob/3a23247c8301cbc1042b5c9427967e8fc15a82e6/policy/JustRUA/deploy.py), [policy/JustRUA/actor/runtime.py](https://github.com/ZefanW/JustRUA/blob/3a23247c8301cbc1042b5c9427967e8fc15a82e6/policy/JustRUA/actor/runtime.py)
- Basis: structural
- Confidence: high
- Caveats: Boundary-relative absence, not impossibility of an extension.

### Absence scope

- Surfaces inspected: Episode policy, actor runtime, deployment and control fixture.
- Plausible first-party paths checked: Step budget, planner, reset, prefix/confirmation and user configuration.
- Why no material first-party path remains: These enforce fixed episode constraints and return operational feedback to the same actor, not a whole-system resource/commitment owner or operator feedback mode.

## S3* — Complementary audit

- State: —
- Function: No separate complementary audit path.
- Disturbance / variety regulated: Potential discrepancy between predicted and executed actions.
- Decisive decision or feedback right: No material first-party decisive path established.
- Decision owner: No qualifying owner established.
- Supporting / enforcement mechanisms: Measured state, audit_config metadata, recorded transport tests and benchmark/replays.
- Closure path: No distinct function-specific closure.
- Boundary reachability: Reviewed shipped episode adapter and documented mode.
- Why this is / is not agent-owned: Mechanism remains part of single actor's operational loop.
- Evidence: [policy/JustRUA/policy.py](https://github.com/ZefanW/JustRUA/blob/3a23247c8301cbc1042b5c9427967e8fc15a82e6/policy/JustRUA/policy.py), [policy/JustRUA/tests/test_control.py](https://github.com/ZefanW/JustRUA/blob/3a23247c8301cbc1042b5c9427967e8fc15a82e6/policy/JustRUA/tests/test_control.py), [README.md](https://github.com/ZefanW/JustRUA/blob/3a23247c8301cbc1042b5c9427967e8fc15a82e6/README.md)
- Basis: structural
- Confidence: high
- Caveats: Boundary-relative absence, not impossibility of an extension.

### Absence scope

- Surfaces inspected: Policy feedback and audit metadata, test fixture and published benchmark/replay surfaces.
- Plausible first-party paths checked: Measured arrival error, executed-prefix receipt, evaluation and debug transport.
- Why no material first-party path remains: Sensor/error feedback is ordinary S1 feedback; metadata and external experiment results do not form a distinct current-control audit with corrective authority.

## S4 — Outside-and-then intelligence

- State: —
- Function: No prospective capability adaptation loop.
- Disturbance / variety regulated: Future task/environment changes.
- Decisive decision or feedback right: No material first-party decisive path established.
- Decision owner: No qualifying owner established.
- Supporting / enforcement mechanisms: Persistent per-episode scratch, geometry calculation, experimental harness comparisons.
- Closure path: No distinct function-specific closure.
- Boundary reachability: Reviewed shipped episode adapter and documented mode.
- Why this is / is not agent-owned: Mechanism remains part of single actor's operational loop.
- Evidence: [policy/JustRUA/actor/runtime.py](https://github.com/ZefanW/JustRUA/blob/3a23247c8301cbc1042b5c9427967e8fc15a82e6/policy/JustRUA/actor/runtime.py), [policy/JustRUA/policy.py](https://github.com/ZefanW/JustRUA/blob/3a23247c8301cbc1042b5c9427967e8fc15a82e6/policy/JustRUA/policy.py), [README.md](https://github.com/ZefanW/JustRUA/blob/3a23247c8301cbc1042b5c9427967e8fc15a82e6/README.md)
- Basis: structural
- Confidence: high
- Caveats: Boundary-relative absence, not impossibility of an extension.

### Absence scope

- Surfaces inspected: Runtime settings, episode reset, observation policy and README experimental variants.
- Plausible first-party paths checked: Persistent history, local code, self-written skill library investigated outside shipped policy.
- Why no material first-party path remains: History/scratch stay within one episode; memory/skill discovery disabled; experiment-level alternatives are not adopted by the shipped actor across future episodes.

## S5 — Policy and identity

- State: —
- Function: No ultimate-policy decision loop.
- Disturbance / variety regulated: Identity/purpose conflicts beyond the task.
- Decisive decision or feedback right: No material first-party decisive path established.
- Decision owner: No qualifying owner established.
- Supporting / enforcement mechanisms: System message, fixed permissions and externally assigned task.
- Closure path: No distinct function-specific closure.
- Boundary reachability: Reviewed shipped episode adapter and documented mode.
- Why this is / is not agent-owned: Mechanism remains part of single actor's operational loop.
- Evidence: [policy/JustRUA/policy.py](https://github.com/ZefanW/JustRUA/blob/3a23247c8301cbc1042b5c9427967e8fc15a82e6/policy/JustRUA/policy.py), [policy/JustRUA/actor/runtime.py](https://github.com/ZefanW/JustRUA/blob/3a23247c8301cbc1042b5c9427967e8fc15a82e6/policy/JustRUA/actor/runtime.py), [policy/JustRUA/deploy.py](https://github.com/ZefanW/JustRUA/blob/3a23247c8301cbc1042b5c9427967e8fc15a82e6/policy/JustRUA/deploy.py)
- Basis: structural
- Confidence: high
- Caveats: Boundary-relative absence, not impossibility of an extension.

### Absence scope

- Surfaces inspected: Policy system prompt, permissions and actor/deploy settings.
- Plausible first-party paths checked: Task instruction, approval configuration and simulator constraints.
- Why no material first-party path remains: These are fixed operational boundaries; no identity-level issue, legitimate ultimate decision and return-to-operation circuit.

## Recursion

One episode is a single operational cell. Two arms and external dependencies are not separate viable units.

## Variety and escalation

Measured sensor and executed-prefix feedback attenuate local physical uncertainty; fixed permission and step constraints limit action. No separate metasystem escalation is claimed.

## Evidence gaps

Source-backed assessment at the frozen revision; no external simulator/model run or test-suite PASS claimed. Reported paper scores not independently replicated. No independent semantic agreement.
