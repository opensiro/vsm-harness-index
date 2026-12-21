---
harness_id: migration-agent-brusia
project_name: Migration Agent (brusia)
repository: https://github.com/brusia/migration-agent
review_ref: 09f81421930dfd61ea54e7ff1ea94f86c40a1a98
reviewed_at: 2026-12-21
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

# Migration Agent (brusia)

## Review boundary

- System in focus: The published eai-phase-agent distribution and its gate plugin, bound to the supported Hermes host; not the host in isolation.
- Purpose and identity: Phase-bounded software migration with explicit engineer acceptance gates.
- Relevant environment: Target project, repository, tests, library/API compatibility, engineer decisions and supported Hermes host.
- Standard-distribution boundary: Public distribution manifest, role/skills, executable plugin and documented install integration at the pinned revision. Manifest declares Proprietary; public readability is not an open-source license grant.
- Credited operating / distribution surfaces: Model-directed phase work, phase-specific skills, gate approval, state writer, technical checks, budget and policy hooks.
- Adjacent first-party surfaces excluded from ownership: Private original migration protocol, upstream Hermes features not specifically wired here, demo services, scripted evaluation actors and dashboards without a production decision path.
- First-party operating / deployment modes considered: Installed profile with human-in-the-loop gates; no unattended gate closure mode evidenced.
- Recursion level: One migration project / installed agent workflow; no claim about whole company migration governance.
- Reviewed revision: 09f81421930dfd61ea54e7ff1ea94f86c40a1a98
- Observation date: 2026-12-21
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The shipped profile supplies role, config and generated phase skills on a pinned host. The plugin binds gate status and approval events to an external ledger and mirrored project state, and enforces budget and policy. Phase tasks and validation are model-directed. Public phase skill content is generic: detailed original company phase protocol is not distributed.

## Operational model

The model performs bounded project changes and tests according to the active phase; it reports outcomes and requests an engineer decision via the gate tool. Confirmed events unlock progress, denied requests do not. This is agentic implementation inside a human acceptance lifecycle, not autonomous closure of the complete migration.

## S1 — Operations

- State: A
- Function: Implement and validate migration work within the currently allowed phase.
- Disturbance / variety regulated: Project-specific code, compatibility, tests and errors, engineer feedback.
- Decisive decision or feedback right: Choose how to perform phase work, inspect code, use tools, test and correct outcomes.
- Decision owner: Installed model agent, with engineer retaining gate approval.
- Supporting / enforcement mechanisms: Hermes host tools; phase skill; state writer; approval protocol and plugin enforcement.
- Closure path: Read phase status -> choose project work -> tests/validation -> present results -> approval or denial -> adapt or continue.
- Boundary reachability: Profile and phase skills are bound by the supported install and plugin registration.
- Why this is / is not agent-owned: Operational discretion lies with the model; the deterministic approval protocol constrains it and does not substitute for implementation decisions.
- Evidence: [README.md](https://github.com/brusia/migration-agent/blob/09f81421930dfd61ea54e7ff1ea94f86c40a1a98/README.md); [distribution/SOUL.md](https://github.com/brusia/migration-agent/blob/09f81421930dfd61ea54e7ff1ea94f86c40a1a98/distribution/SOUL.md); [distribution/config.yaml](https://github.com/brusia/migration-agent/blob/09f81421930dfd61ea54e7ff1ea94f86c40a1a98/distribution/config.yaml); [distribution/skills/phase-07/SKILL.md](https://github.com/brusia/migration-agent/blob/09f81421930dfd61ea54e7ff1ea94f86c40a1a98/distribution/skills/phase-07/SKILL.md); [backend/gate_plugin/src/gate_plugin/plugin.py](https://github.com/brusia/migration-agent/blob/09f81421930dfd61ea54e7ff1ea94f86c40a1a98/backend/gate_plugin/src/gate_plugin/plugin.py); [backend/gate_plugin/src/gate_plugin/gate_tool.py](https://github.com/brusia/migration-agent/blob/09f81421930dfd61ea54e7ff1ea94f86c40a1a98/backend/gate_plugin/src/gate_plugin/gate_tool.py)
- Basis: structural
- Confidence: high
- Caveats: Public skills are stubs relative to the original internal workflow; full real migration performance not demonstrated here.

## S2 — Coordination

- State: —
- Function: Regulate disturbance among distinct operating units.
- Disturbance / variety regulated: Potential conflicts between implementation and comparison work.
- Decisive decision or feedback right: No distinct cross-unit coordination decision path evidenced.
- Decision owner: None identified.
- Supporting / enforcement mechanisms: Shared project state, phase order and a bounded comparison subagent.
- Closure path: Sequential phases and a delegated comparison return to the same project agent, not a closed inter-unit coordination loop.
- Why this is / is not agent-owned: A specialized comparison delegate is not evidenced as a separate continuing S1 unit; fixed phase sequencing is not S2.
- Evidence: [distribution/SOUL.md](https://github.com/brusia/migration-agent/blob/09f81421930dfd61ea54e7ff1ea94f86c40a1a98/distribution/SOUL.md); [distribution/skills/phase-07/SKILL.md](https://github.com/brusia/migration-agent/blob/09f81421930dfd61ea54e7ff1ea94f86c40a1a98/distribution/skills/phase-07/SKILL.md); [backend/gate_plugin/src/gate_plugin/state.py](https://github.com/brusia/migration-agent/blob/09f81421930dfd61ea54e7ff1ea94f86c40a1a98/backend/gate_plugin/src/gate_plugin/state.py); [backend/gate_plugin/src/gate_plugin/gate_tool.py](https://github.com/brusia/migration-agent/blob/09f81421930dfd61ea54e7ff1ea94f86c40a1a98/backend/gate_plugin/src/gate_plugin/gate_tool.py); [docs/architecture-divergences.md](https://github.com/brusia/migration-agent/blob/09f81421930dfd61ea54e7ff1ea94f86c40a1a98/docs/architecture-divergences.md)
- Basis: structural
- Confidence: high
- Caveats: No claim about coordination in private migration protocol.

### Absence scope

- Surfaces inspected: Role, generated phase skills, state and gate ordering, delegated comparison.
- Plausible first-party paths checked: Checked whether comparator has independently recurring productive work and whether phase order regulates interaction between distinct S1 units.
- Why no material first-party path remains: Comparator is a subordinate report-producing task; no distinct cross-unit disturbance and subsequent coordination feedback evidenced.

## S3 — Current control

- State: —
- Function: Whole-system current regulation beyond ordinary phase execution.
- Disturbance / variety regulated: Gate denials, token limits, project progress and compliance.
- Decisive decision or feedback right: No separate whole-system allocation or operational trade-off right established.
- Decision owner: None evidenced at this recursion level.
- Supporting / enforcement mechanisms: Static session and phase token limits, ledger, engineer gate confirmations and verification hooks.
- Closure path: Budget and approvals constrain the same ongoing phase, without demonstrated current-control selection among operating capabilities.
- Why this is / is not agent-owned: Human gate decision is ordinary phase acceptance, not itself whole-system S3; deterministic limits are not an agent owner.
- Evidence: [distribution/config.yaml](https://github.com/brusia/migration-agent/blob/09f81421930dfd61ea54e7ff1ea94f86c40a1a98/distribution/config.yaml); [distribution/skills/phase-07/SKILL.md](https://github.com/brusia/migration-agent/blob/09f81421930dfd61ea54e7ff1ea94f86c40a1a98/distribution/skills/phase-07/SKILL.md); [backend/gate_plugin/src/gate_plugin/budget.py](https://github.com/brusia/migration-agent/blob/09f81421930dfd61ea54e7ff1ea94f86c40a1a98/backend/gate_plugin/src/gate_plugin/budget.py); [backend/gate_plugin/src/gate_plugin/gate_tool.py](https://github.com/brusia/migration-agent/blob/09f81421930dfd61ea54e7ff1ea94f86c40a1a98/backend/gate_plugin/src/gate_plugin/gate_tool.py); [backend/gate_plugin/src/gate_plugin/plugin.py](https://github.com/brusia/migration-agent/blob/09f81421930dfd61ea54e7ff1ea94f86c40a1a98/backend/gate_plugin/src/gate_plugin/plugin.py); [backend/gate_plugin/src/gate_plugin/state.py](https://github.com/brusia/migration-agent/blob/09f81421930dfd61ea54e7ff1ea94f86c40a1a98/backend/gate_plugin/src/gate_plugin/state.py)
- Basis: structural
- Confidence: medium
- Caveats: Human oversight exists; negative concerns the distinct S3 function, not the presence of oversight.

### Absence scope

- Surfaces inspected: Budget, phase status, engineer confirmation, telemetry and plugin checks.
- Plausible first-party paths checked: Checked project-wide control through gate and token limits, including whether the engineer can regulate a distinct operating portfolio through shipped interfaces.
- Why no material first-party path remains: Only fixed bounds and phase acceptance are directly evidenced; no distinct whole-system allocation/control feedback is supplied.

## S3* — Audit

- State: —
- Function: Complementary access into operating units beyond ordinary reporting.
- Disturbance / variety regulated: Incorrect claims, compatibility mismatches, fabricated gate status.
- Decisive decision or feedback right: No independent complementary audit path evidenced.
- Decision owner: None identified.
- Supporting / enforcement mechanisms: External ledger, tolerance checks, comparison delegate and plugin verification.
- Closure path: Ledger and result checks enforce ordinary gate transitions; evaluator is not shown as a shipped independent corrective audit.
- Why this is / is not agent-owned: Routine quality gates, deterministic verification and test fixtures alone do not constitute independent S3*.
- Evidence: [distribution/SOUL.md](https://github.com/brusia/migration-agent/blob/09f81421930dfd61ea54e7ff1ea94f86c40a1a98/distribution/SOUL.md); [backend/gate_plugin/src/gate_plugin/ledger.py](https://github.com/brusia/migration-agent/blob/09f81421930dfd61ea54e7ff1ea94f86c40a1a98/backend/gate_plugin/src/gate_plugin/ledger.py); [backend/gate_plugin/src/gate_plugin/tolerance.py](https://github.com/brusia/migration-agent/blob/09f81421930dfd61ea54e7ff1ea94f86c40a1a98/backend/gate_plugin/src/gate_plugin/tolerance.py); [backend/gate_plugin/src/gate_plugin/plugin.py](https://github.com/brusia/migration-agent/blob/09f81421930dfd61ea54e7ff1ea94f86c40a1a98/backend/gate_plugin/src/gate_plugin/plugin.py); [backend/gate_plugin/src/gate_plugin/gate_tool.py](https://github.com/brusia/migration-agent/blob/09f81421930dfd61ea54e7ff1ea94f86c40a1a98/backend/gate_plugin/src/gate_plugin/gate_tool.py); [evals/REPORT.md](https://github.com/brusia/migration-agent/blob/09f81421930dfd61ea54e7ff1ea94f86c40a1a98/evals/REPORT.md)
- Basis: structural
- Confidence: high
- Caveats: Scripted evaluation results are reported by upstream, not independently replicated.

### Absence scope

- Surfaces inspected: Comparison role, tolerance judge, ledger, verification hooks and scripted evaluation report.
- Plausible first-party paths checked: Checked whether these access operations independently of ordinary phase reporting and trigger a separate management action.
- Why no material first-party path remains: They support ordinary gate/report integrity or offline evaluation; no complementary audit owner and return route established.

## S4 — Intelligence

- State: —
- Function: Prospective adaptation of the harness to external changes.
- Disturbance / variety regulated: Changes in libraries, project environment and migration needs.
- Decisive decision or feedback right: No prospective capability-selection decision path evidenced.
- Decision owner: None identified.
- Supporting / enforcement mechanisms: Compatibility checks, phase-specific exploration, version-pinned profile.
- Closure path: Current migration inspection and recovery feed current implementation; no shipped harness-level future option and adoption path.
- Why this is / is not agent-owned: Task analysis and static contract checks do not demonstrate S4 adaptation at the reviewed recursion level.
- Evidence: [distribution/SOUL.md](https://github.com/brusia/migration-agent/blob/09f81421930dfd61ea54e7ff1ea94f86c40a1a98/distribution/SOUL.md); [distribution/config.yaml](https://github.com/brusia/migration-agent/blob/09f81421930dfd61ea54e7ff1ea94f86c40a1a98/distribution/config.yaml); [backend/gate_plugin/src/gate_plugin/api_check.py](https://github.com/brusia/migration-agent/blob/09f81421930dfd61ea54e7ff1ea94f86c40a1a98/backend/gate_plugin/src/gate_plugin/api_check.py); [docs/architecture-divergences.md](https://github.com/brusia/migration-agent/blob/09f81421930dfd61ea54e7ff1ea94f86c40a1a98/docs/architecture-divergences.md)
- Basis: structural
- Confidence: high
- Caveats: Unpublished protocol and possible manual operator improvements excluded.

### Absence scope

- Surfaces inspected: Role, configuration, library/API checks and architecture-divergence document.
- Plausible first-party paths checked: Checked whether environment checks create prospective adaptation options for the migration harness and feed them into current governance.
- Why no material first-party path remains: Evidence shows current task checks and manually supplied constraints, not a prospective harness adaptation loop.

## S5 — Policy

- State: —
- Function: Resolve identity and ultimate-policy tensions and return to operations.
- Disturbance / variety regulated: Protocol boundary, engineer gate decisions, role and safety restrictions.
- Decisive decision or feedback right: No supplied identity-level decision-and-return loop.
- Decision owner: None identified.
- Supporting / enforcement mechanisms: Static role/configuration, branch and gate policy, explicit engineer phase acceptance.
- Closure path: Operator acceptance controls phase progress within fixed policy; no policy-resolution route beyond changing distribution externally.
- Why this is / is not agent-owned: Static role declarations and human routine approvals are not S5.
- Evidence: [distribution/distribution.yaml](https://github.com/brusia/migration-agent/blob/09f81421930dfd61ea54e7ff1ea94f86c40a1a98/distribution/distribution.yaml); [distribution/SOUL.md](https://github.com/brusia/migration-agent/blob/09f81421930dfd61ea54e7ff1ea94f86c40a1a98/distribution/SOUL.md); [distribution/config.yaml](https://github.com/brusia/migration-agent/blob/09f81421930dfd61ea54e7ff1ea94f86c40a1a98/distribution/config.yaml); [backend/gate_plugin/src/gate_plugin/policy.py](https://github.com/brusia/migration-agent/blob/09f81421930dfd61ea54e7ff1ea94f86c40a1a98/backend/gate_plugin/src/gate_plugin/policy.py); [backend/gate_plugin/src/gate_plugin/gate_tool.py](https://github.com/brusia/migration-agent/blob/09f81421930dfd61ea54e7ff1ea94f86c40a1a98/backend/gate_plugin/src/gate_plugin/gate_tool.py)
- Basis: structural
- Confidence: high
- Caveats: No credit for inherited host controls or private company governance.

### Absence scope

- Surfaces inspected: Distribution manifest, role, configuration, policy and gate tool.
- Plausible first-party paths checked: Checked whether engineer approval or configuration is an operationally connected ultimate-policy authority over the harness identity.
- Why no material first-party path remains: They constrain or accept phases under supplied policy; no identity-tension decision and enacted return to operation shown.

## Recursion

Project agent operations form the assessed system. Phase stages and delegated verification are not automatically separate viable systems. The upstream host, confidential enterprise protocol and operator organization are outside the boundary.

## Variety and escalation

Model choice and tool/test feedback absorb project-level task variety. The phase protocol and explicit approval ledger limit unsafe transition variety; fixed limits and role constraints narrow permitted behaviour. Distinct higher-system regulation is not inferred from these mechanisms.

## Evidence gaps

No execution of the installed Hermes profile or new tests against a live model was conducted. The public distribution explicitly describes generic phase stubs and proprietary licensing; the assessment is original analysis of publicly readable evidence, not an OSS license or a claim that the private protocol is available.
