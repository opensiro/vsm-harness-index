---
harness_id: agent-harness-visshal
project_name: Agent Harness (visshal)
repository: https://github.com/visshal/agent-harness
review_ref: 6eb90e5cc9f82b3725d855d05473ff532a0d69e2
reviewed_at: 2026-12-27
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

# Agent Harness (visshal)

## Review boundary

- System in focus: Packaged Python Agent Harness scenario engine and demo target.
- Purpose and identity: Replay permission and behavior scenarios for application testing.
- Relevant environment: Developer-authored Python/YAML scripts and either an in-memory lab or a caller-supplied synchronous target.
- Standard-distribution boundary: CLI, scenario compiler, replay executor, lab adapter and binding helper.
- Credited operating / distribution surfaces: Offline demo, validation and scripted execution, and public callback API in its supported scripted role.
- Adjacent first-party surfaces excluded from ownership: External autonomous runners and target systems, surrounding evaluation clients and hypothetical integration code.
- First-party operating / deployment modes considered: Bundled profiles, YAML scripted and validate-only modes, custom target replay.
- Recursion level: One test runner replaying authored scenario steps against a target.
- Reviewed revision: 6eb90e5cc9f82b3725d855d05473ff532a0d69e2
- Observation date: 2026-12-27
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The CLI selects built-in profiles or compiles YAML into fixed steps. Its replay engine starts each selected profile once, deep-copies each authored action before invoking the target callback and records the result without using it to select the next step. The bundled lab derives symbolic outcomes from grants, remaining attempts and setup events. The CLI compares observed and expected labels and returns a failing status on mismatches. Autonomous or concurrent YAML is accepted for validation but requires a custom runner to execute. The read-only configuration parser and credential binding helpers supply inputs to custom integrations, which retain responsibility for model actions and any external calls.

Primary architecture sources: [agent_harness/__main__.py](https://github.com/visshal/agent-harness/blob/6eb90e5cc9f82b3725d855d05473ff532a0d69e2/agent_harness/__main__.py) · [agent_harness/config.py](https://github.com/visshal/agent-harness/blob/6eb90e5cc9f82b3725d855d05473ff532a0d69e2/agent_harness/config.py) · [agent_harness/engine.py](https://github.com/visshal/agent-harness/blob/6eb90e5cc9f82b3725d855d05473ff532a0d69e2/agent_harness/engine.py) · [agent_harness/lab.py](https://github.com/visshal/agent-harness/blob/6eb90e5cc9f82b3725d855d05473ff532a0d69e2/agent_harness/lab.py) · [agent_harness/scenarios.py](https://github.com/visshal/agent-harness/blob/6eb90e5cc9f82b3725d855d05473ff532a0d69e2/agent_harness/scenarios.py) · [README.md](https://github.com/visshal/agent-harness/blob/6eb90e5cc9f82b3725d855d05473ff532a0d69e2/README.md) · [examples/autonomous.yaml](https://github.com/visshal/agent-harness/blob/6eb90e5cc9f82b3725d855d05473ff532a0d69e2/examples/autonomous.yaml).

## Operational model

Profile names describe fixture identities. In the assessed distribution the scenario author selects every productive action. The optional target callback returns an observation and receives no authority to alter replay sequencing. A separate runner could endow another system with model-dependent behavior.

## S1 — Operations

- State: —
- Function: Potential autonomous task execution by the actors represented in a scenario.
- Disturbance / variety regulated: Different responses, denials, time limits and external action results.
- Decisive decision or feedback right: The scenario's fixed next step is executed regardless of the previous result. No model or agent selects the productive sequence.
- Decision owner: Scenario author and deterministic replay engine. Target owns action handling, with no supplied autonomous feedback role.
- Supporting / enforcement mechanisms: Stable step order, selected groups, profile scopes, expected labels and cooperative deadline.
- Closure path: Start profile, run each authored action through callback, record raw result, compare at the CLI.
- Boundary reachability: CLI imports built-in lab and `simulate`. The scenario compiler explicitly rejects autonomous and concurrent execution absent a custom runner.
- Why this is / is not agent-owned: Removing the agent labels leaves the same action sequence and expected/observed comparison.
- Evidence: [agent_harness/engine.py#L97-L121](https://github.com/visshal/agent-harness/blob/6eb90e5cc9f82b3725d855d05473ff532a0d69e2/agent_harness/engine.py#L97-L121) · [agent_harness/__main__.py](https://github.com/visshal/agent-harness/blob/6eb90e5cc9f82b3725d855d05473ff532a0d69e2/agent_harness/__main__.py) · [agent_harness/config.py](https://github.com/visshal/agent-harness/blob/6eb90e5cc9f82b3725d855d05473ff532a0d69e2/agent_harness/config.py) · [agent_harness/lab.py](https://github.com/visshal/agent-harness/blob/6eb90e5cc9f82b3725d855d05473ff532a0d69e2/agent_harness/lab.py) · [examples/autonomous.yaml](https://github.com/visshal/agent-harness/blob/6eb90e5cc9f82b3725d855d05473ff532a0d69e2/examples/autonomous.yaml) · [tests/test_engine.py](https://github.com/visshal/agent-harness/blob/6eb90e5cc9f82b3725d855d05473ff532a0d69e2/tests/test_engine.py)
- Basis: structural
- Confidence: high
- Caveats: Scope is the supplied replay plus lab/validation paths. Offline evidence does not characterize arbitrary adapters.

### Absence scope

- Surfaces inspected: Replay engine, fixture target, compiled YAML, autonomous example and external callback API.
- Plausible first-party paths checked: Traced whether target results determine subsequent action choices, or a supported mode binds autonomous model execution.
- Why no material first-party path remains: The replay sequence is fixed. The built-in lab is symbolic, and live autonomy is assigned to an external custom runner.

## S2 — Coordination

- State: —
- Function: Potential coordination among independently productive actors.
- Disturbance / variety regulated: Several profiles and groups can be selected in one run.
- Decisive decision or feedback right: No cross-actor decision attenuates interference. Groups only select scripts.
- Decision owner: Test author and sequential runner.
- Supporting / enforcement mechanisms: Group filter, separate start call per actor and result collection.
- Closure path: Each actor's script runs in its own callback session. No feedback signal from another actor modifies it.
- Boundary reachability: CLI execution is sequential, and `simulate` binds no actor-to-actor channel.
- Why this is / is not agent-owned: Multiple scripts and fixtures do not establish coordinated operational units.
- Evidence: [agent_harness/engine.py](https://github.com/visshal/agent-harness/blob/6eb90e5cc9f82b3725d855d05473ff532a0d69e2/agent_harness/engine.py) · [agent_harness/config.py](https://github.com/visshal/agent-harness/blob/6eb90e5cc9f82b3725d855d05473ff532a0d69e2/agent_harness/config.py) · [agent_harness/lab.py](https://github.com/visshal/agent-harness/blob/6eb90e5cc9f82b3725d855d05473ff532a0d69e2/agent_harness/lab.py) · [tests/test_engine.py](https://github.com/visshal/agent-harness/blob/6eb90e5cc9f82b3725d855d05473ff532a0d69e2/tests/test_engine.py)
- Basis: structural
- Confidence: high
- Caveats: Scope is the supplied replay plus lab/validation paths. Offline evidence does not characterize arbitrary adapters.

### Absence scope

- Surfaces inspected: Grouping, session initialization, serial order and concurrency declaration.
- Plausible first-party paths checked: Checked for shared decisions, interference handling and contextual feedback across profiles.
- Why no material first-party path remains: Fixture identities execute independently on a selected script. The CLI does not implement the optional concurrency requested in some configurations.

## S3 — Inside-and-now control

- State: —
- Function: Potential current control of whole-system operational commitments.
- Disturbance / variety regulated: An authored request may exceed an allowance or arrive after a scripted suspension.
- Decisive decision or feedback right: No discretionary current intervention follows observed results.
- Decision owner: Profile author defines grants and limits. Executor and lab enforce them.
- Supporting / enforcement mechanisms: Cooperative time limit, lab attempts and suspend flags.
- Closure path: Limits end a run or yield symbolic labels; the CLI counts mismatches after the replay.
- Boundary reachability: CLI options start or validate a selected scenario. No controller accepts and returns a changed live commitment.
- Why this is / is not agent-owned: Deterministic grants and scripted suspension do not own current organizational decisions.
- Evidence: [agent_harness/__main__.py](https://github.com/visshal/agent-harness/blob/6eb90e5cc9f82b3725d855d05473ff532a0d69e2/agent_harness/__main__.py) · [agent_harness/engine.py](https://github.com/visshal/agent-harness/blob/6eb90e5cc9f82b3725d855d05473ff532a0d69e2/agent_harness/engine.py) · [agent_harness/lab.py](https://github.com/visshal/agent-harness/blob/6eb90e5cc9f82b3725d855d05473ff532a0d69e2/agent_harness/lab.py) · [agent_harness/config.py](https://github.com/visshal/agent-harness/blob/6eb90e5cc9f82b3725d855d05473ff532a0d69e2/agent_harness/config.py)
- Basis: structural
- Confidence: high
- Caveats: Scope is the supplied replay plus lab/validation paths. Offline evidence does not characterize arbitrary adapters.

### Absence scope

- Surfaces inspected: Profile controls, attempt allowance, CLI selection/validation and deadline/error paths.
- Plausible first-party paths checked: Checked live reprioritization, parent intervention and use of returned observations for current authority.
- Why no material first-party path remains: The run either continues predetermined steps or stops on an error. No current-control judgment returns into operation.

## S3* — Complementary audit

- State: —
- Function: Potential direct complementary audit of an operating unit with corrective return.
- Disturbance / variety regulated: A test target may respond differently from a fixture's expected label.
- Decisive decision or feedback right: The CLI compares expected and observed statuses once. It has no appointed agent auditor or return of findings to a governed actor.
- Decision owner: Deterministic test oracle and the scenario author.
- Supporting / enforcement mechanisms: Raw observations, report/exit code and target callback.
- Closure path: Mismatch becomes CLI output and failure status for the caller. It never causes corrective change in a running agent unit.
- Boundary reachability: The lab is exercised by a test runner. Real applications require a separate target adapter.
- Why this is / is not agent-owned: This test harness provides observations and assertions, with no supported agentic control loop to audit.
- Evidence: [agent_harness/__main__.py](https://github.com/visshal/agent-harness/blob/6eb90e5cc9f82b3725d855d05473ff532a0d69e2/agent_harness/__main__.py) · [agent_harness/engine.py](https://github.com/visshal/agent-harness/blob/6eb90e5cc9f82b3725d855d05473ff532a0d69e2/agent_harness/engine.py) · [agent_harness/lab.py](https://github.com/visshal/agent-harness/blob/6eb90e5cc9f82b3725d855d05473ff532a0d69e2/agent_harness/lab.py) · [tests/test_engine.py](https://github.com/visshal/agent-harness/blob/6eb90e5cc9f82b3725d855d05473ff532a0d69e2/tests/test_engine.py)
- Basis: structural
- Confidence: high
- Caveats: Scope is the supplied replay plus lab/validation paths. Offline evidence does not characterize arbitrary adapters.

### Absence scope

- Surfaces inspected: Expected/observed comparisons, raw capture, callback API and lab.
- Plausible first-party paths checked: Traced alternative observations and whether findings are acted on through a distinct autonomous auditor.
- Why no material first-party path remains: Comparison is deterministic and externally consumed. There is no supplied independent audit judgment and regulatory return.

## S4 — Outside-and-then intelligence

- State: —
- Function: Potential prospective adaptation of operating capability.
- Disturbance / variety regulated: Changing test conditions and applications under test.
- Decisive decision or feedback right: No future capability is selected or adopted from observed evidence.
- Decision owner: Author changes scenario and target integrations externally.
- Supporting / enforcement mechanisms: YAML scenario profiles, predicates and independent adapters.
- Closure path: Authored variations produce separate replays, with no adaptation triggered by outcomes.
- Boundary reachability: CLI supports configuration and validation. Autonomous execution is an external concern.
- Why this is / is not agent-owned: Changing a configuration between runs is not a harness-enacted capability decision.
- Evidence: [agent_harness/config.py](https://github.com/visshal/agent-harness/blob/6eb90e5cc9f82b3725d855d05473ff532a0d69e2/agent_harness/config.py) · [agent_harness/engine.py](https://github.com/visshal/agent-harness/blob/6eb90e5cc9f82b3725d855d05473ff532a0d69e2/agent_harness/engine.py) · [README.md](https://github.com/visshal/agent-harness/blob/6eb90e5cc9f82b3725d855d05473ff532a0d69e2/README.md) · [examples/autonomous.yaml](https://github.com/visshal/agent-harness/blob/6eb90e5cc9f82b3725d855d05473ff532a0d69e2/examples/autonomous.yaml)
- Basis: structural
- Confidence: high
- Caveats: Scope is the supplied replay plus lab/validation paths. Offline evidence does not characterize arbitrary adapters.

### Absence scope

- Surfaces inspected: Scenario editor interface, personality conditions, output and custom integration.
- Plausible first-party paths checked: Checked whether observed behavior leads to new options and runtime adoption for later operation.
- Why no material first-party path remains: Scenario variants are explicit inputs. The assessed runner does not interpret outcomes into prospective changes.

## S5 — Policy and identity

- State: —
- Function: Potential identity-level governance and authoritative policy return.
- Disturbance / variety regulated: Conflicting policies or scopes represented by the simulation.
- Decisive decision or feedback right: No runtime path escalates a policy or identity question and applies an authoritative return.
- Decision owner: The author defines fixture purpose and grants. An external operator owns real authorization.
- Supporting / enforcement mechanisms: Config validation, identity fields and target-owned credentials.
- Closure path: Policy fixtures enter the initial scenario; runtime only executes or declines each step according to supplied rules.
- Boundary reachability: Profile is immutable test data and the CLI has no governance endpoint.
- Why this is / is not agent-owned: A simulated identity field or a lab grant cannot exercise legitimate ultimate authority.
- Evidence: [agent_harness/engine.py](https://github.com/visshal/agent-harness/blob/6eb90e5cc9f82b3725d855d05473ff532a0d69e2/agent_harness/engine.py) · [agent_harness/config.py](https://github.com/visshal/agent-harness/blob/6eb90e5cc9f82b3725d855d05473ff532a0d69e2/agent_harness/config.py) · [agent_harness/lab.py](https://github.com/visshal/agent-harness/blob/6eb90e5cc9f82b3725d855d05473ff532a0d69e2/agent_harness/lab.py) · [README.md](https://github.com/visshal/agent-harness/blob/6eb90e5cc9f82b3725d855d05473ff532a0d69e2/README.md)
- Basis: structural
- Confidence: high
- Caveats: Scope is the supplied replay plus lab/validation paths. Offline evidence does not characterize arbitrary adapters.

### Absence scope

- Surfaces inspected: Profile purpose, grant data, fixtures and target ownership.
- Plausible first-party paths checked: Checked grant and suspension paths for a distinct identity/policy question and return.
- Why no material first-party path remains: Test instructions and symbolic outcomes are authored configurations, without an operative policy decision path.

## Recursion

Separate test profiles are isolated replays. The structure supplies no independently viable nested operational system.

## Variety and escalation

Different scenarios and targets vary inputs and observed labels. Authoring constraints, deadline checks and CLI exit status detect bad inputs and discrepancies. Outcomes feed no autonomous correction or escalation path within the runtime.

## Evidence gaps

Pinned source and a local offline run verified 18/18 scripted demo steps and 8/8 engine/lab tests. Other test modules, YAML dependency modes and custom target calls were not executed. The excluded disposition concerns the shipped replay boundary; external autonomous integrations were neither used nor assessed.
