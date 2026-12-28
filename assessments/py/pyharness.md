---
harness_id: pyharness
project_name: pyharness
repository: https://github.com/Onenightcarnival/pyharness
review_ref: c1851cec619ec2fcc34be44445cb61bd10da2ae4
reviewed_at: 2026-12-04
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: C
autonomy_s3: P
autonomy_s3_star: —
autonomy_s4: A(P)
autonomy_s5: —
---

# pyharness (PyxisHarness)

## Review boundary

- System in focus: One PyxisHarness profile with its model-driven sessions and native creator extension mode.
- Purpose and identity: Plugin-composed agent runtime that executes user tasks and can extend its reusable capabilities.
- Relevant environment: User requests, workspace, models, external plugin catalog, service APIs and profile environment.
- Standard-distribution boundary: Base bundle, native DeepAgents graph integration, agent service, profile manager, creator preset and supervisor.
- Credited operating / distribution surfaces: Base bundle and creator mode, session and profile lifecycle, native plugin-management tools, operator web/API.
- Adjacent first-party surfaces excluded from ownership: Repository maintenance, test fixtures, example third-party audit bundle and development CI.
- First-party operating / deployment modes considered: Standard and creator presets, supervised local worker, workspace-write and full-access permissions, configured real provider.
- Recursion level: One profile and its operating sessions, not developer organization or multiple profiles.
- Reviewed revision: c1851cec619ec2fcc34be44445cb61bd10da2ae4
- Observation date: 2026-12-04
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The base bundle builds a model/tool graph and persistent session service over DeepAgents, with pluggable middleware, tools and checkpointers. The supervisor starts a new worker generation after validated profile changes; native creator skills expose inspection and plugin authoring. [packages/meta/pyxis_harness_bundle_base/bundle.yaml](https://github.com/Onenightcarnival/pyharness/blob/c1851cec619ec2fcc34be44445cb61bd10da2ae4/packages/meta/pyxis_harness_bundle_base/bundle.yaml); [packages/agent-loop-deepagents/pyxis_harness_agent_loop_deepagents/graph.py](https://github.com/Onenightcarnival/pyharness/blob/c1851cec619ec2fcc34be44445cb61bd10da2ae4/packages/agent-loop-deepagents/pyxis_harness_agent_loop_deepagents/graph.py); [packages/agent/pyxis_harness_agent/service.py](https://github.com/Onenightcarnival/pyharness/blob/c1851cec619ec2fcc34be44445cb61bd10da2ae4/packages/agent/pyxis_harness_agent/service.py); [packages/plugin-manager/pyxis_harness_plugin_manager/plugin.py](https://github.com/Onenightcarnival/pyharness/blob/c1851cec619ec2fcc34be44445cb61bd10da2ae4/packages/plugin-manager/pyxis_harness_plugin_manager/plugin.py); [packages/launcher/pyxis_harness_launcher/supervisor.py](https://github.com/Onenightcarnival/pyharness/blob/c1851cec619ec2fcc34be44445cb61bd10da2ae4/packages/launcher/pyxis_harness_launcher/supervisor.py).

## Operational model

Model-directed sessions and delegated agents perform user tasks. Creator sessions can choose a reusable plugin in response to an unmet capability need. Profile mutations share a transaction boundary; the operator can observe and intervene across current sessions. Native gates implement permission decisions but do not alone establish audit or identity ownership.

## S1 — Operations

- State: A
- Function: Execute supplied workspace and tool tasks.
- Disturbance / variety regulated: Task uncertainty, tool outcomes and model errors.
- Decisive decision or feedback right: Choose tool actions and subsequent steps.
- Decision owner: Model-backed native configured agent.
- Supporting / enforcement mechanisms: DeepAgents graph, tool registry, checkpoint/store, event middleware and permission modes.
- Closure path: Graph consumes model-selected tool results and streams subsequent steps; session service records outcomes and supports continuation.
- Boundary reachability: Base bundle wires agent loop and service with built graph, including general-purpose subagent.
- Why this is / is not agent-owned: User configures provider and task; the model still chooses actions rather than a fixed graph sequence.
- Evidence: [packages/meta/pyxis_harness_bundle_base/bundle.yaml](https://github.com/Onenightcarnival/pyharness/blob/c1851cec619ec2fcc34be44445cb61bd10da2ae4/packages/meta/pyxis_harness_bundle_base/bundle.yaml); [packages/agent-loop-deepagents/pyxis_harness_agent_loop_deepagents/graph.py](https://github.com/Onenightcarnival/pyharness/blob/c1851cec619ec2fcc34be44445cb61bd10da2ae4/packages/agent-loop-deepagents/pyxis_harness_agent_loop_deepagents/graph.py); [packages/agent/pyxis_harness_agent/service.py](https://github.com/Onenightcarnival/pyharness/blob/c1851cec619ec2fcc34be44445cb61bd10da2ae4/packages/agent/pyxis_harness_agent/service.py)
- Basis: structural
- Confidence: high
- Caveats: Echo default is a bootstrap provider, not evidence of real model autonomy; a real provider is supported. No live model run.


## S2 — Coordination

- State: C
- Function: Prevent interference between concurrent profile-changing sessions.
- Disturbance / variety regulated: Two creator sessions can concurrently mutate shared profile files, dependency lock and environment; rollback could otherwise overwrite another mutation.
- Decisive decision or feedback right: Serialize complete shared-state mutation transactions and return result to calling session.
- Decision owner: Runtime lock/transaction rules; autonomous semantic resolution is not supplied.
- Supporting / enforcement mechanisms: Process lock, profile file lock, snapshot/rollback and preflight; restart admission gate.
- Closure path: A competing transaction waits before reading snapshot and mutating state; later transaction proceeds on serialized state; rejection or saved result returns to agent.
- Boundary reachability: Creator tool in base bundle invokes locked management functions; creator sessions may share one profile.
- Why this is / is not agent-owned: Conflict-specific transaction machinery exists but it does not arbitrate competing semantic goals autonomously.
- Evidence: [packages/plugin-manager/pyxis_harness_plugin_manager/plugin.py](https://github.com/Onenightcarnival/pyharness/blob/c1851cec619ec2fcc34be44445cb61bd10da2ae4/packages/plugin-manager/pyxis_harness_plugin_manager/plugin.py); [packages/core/pyxis_harness/manage.py](https://github.com/Onenightcarnival/pyharness/blob/c1851cec619ec2fcc34be44445cb61bd10da2ae4/packages/core/pyxis_harness/manage.py); [packages/core/pyxis_harness/profile.py](https://github.com/Onenightcarnival/pyharness/blob/c1851cec619ec2fcc34be44445cb61bd10da2ae4/packages/core/pyxis_harness/profile.py#L329-L344); [packages/core/pyxis_harness/lifecycle.py](https://github.com/Onenightcarnival/pyharness/blob/c1851cec619ec2fcc34be44445cb61bd10da2ae4/packages/core/pyxis_harness/lifecycle.py); [docs/lifecycle.md](https://github.com/Onenightcarnival/pyharness/blob/c1851cec619ec2fcc34be44445cb61bd10da2ae4/docs/lifecycle.md)
- Basis: structural
- Confidence: medium
- Caveats: Narrow shared profile changes only, not arbitrary workspace edits. Cross-process flock is unavailable where fcntl is absent; in-process lock remains.
- Distinct S1 units: Independently operating creator sessions within one profile.
- Inter-S1 disturbance: Overlapping mutation and rollback of shared profile state.
- Attenuating coordination relation: Exclusive transaction covering snapshot, install, validation and rollback.
- Feedback into subsequent S1 behaviour: Waiting operation resumes only after predecessor releases lock; transaction outcome is returned and agent may retry or revise.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: Lock protects shared mutation and rollback against concrete competing writes, rather than merely sequencing tasks.

## S3 — Inside-and-now control

- State: P
- Function: Regulate current profile session commitments.
- Disturbance / variety regulated: Stalled or failed runs, unwanted access or resource use, pending restart.
- Decisive decision or feedback right: Choose session cancellation, retry, model and permission mode; request profile restart from current status.
- Decision owner: Human operator as parent.
- Supporting / enforcement mechanisms: Session list with busy status, turn trajectory, failure and pending approval, health and restart status, cancellation and graph reconfiguration.
- Closure path: Cancel stops current turn; retry resumes failed step; new mode/model applies on following run; restart drains active holds.
- Boundary reachability: Native session and harness REST routes in required base API.
- Why this is / is not agent-owned: Operator chooses current commitments; fixed limits and drain mechanism enforce. No separate autonomous portfolio manager established.
- Evidence: [packages/api/pyxis_harness_api/routes_sessions.py](https://github.com/Onenightcarnival/pyharness/blob/c1851cec619ec2fcc34be44445cb61bd10da2ae4/packages/api/pyxis_harness_api/routes_sessions.py); [packages/api/pyxis_harness_api/routes_harness.py](https://github.com/Onenightcarnival/pyharness/blob/c1851cec619ec2fcc34be44445cb61bd10da2ae4/packages/api/pyxis_harness_api/routes_harness.py); [packages/agent/pyxis_harness_agent/service.py](https://github.com/Onenightcarnival/pyharness/blob/c1851cec619ec2fcc34be44445cb61bd10da2ae4/packages/agent/pyxis_harness_agent/service.py); [packages/core/pyxis_harness/lifecycle.py](https://github.com/Onenightcarnival/pyharness/blob/c1851cec619ec2fcc34be44445cb61bd10da2ae4/packages/core/pyxis_harness/lifecycle.py)
- Basis: structural
- Confidence: medium
- Caveats: Bounded to one profile and sessions visible through API; no autonomous S3 credit for isolated tool review or restart scheduling.
- Whole-system current view: Profile health/restart and session inventory with busy status; each session exposes pending approvals, failure, messages and recorded turns.
- Current-control decision scope: Cancel selected work, retry, change mode/model and coordinate profile restart.

## S3* — Complementary audit

- State: —
- Function: No complementary audit judgment with independent operational-reality access established.
- Disturbance / variety regulated: False or incomplete claims about task execution.
- Decisive decision or feedback right: No qualifying independent audit owner demonstrated.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Pre-tool model auto-review, preflight, workspace diff and example audit log.
- Closure path: Not applicable.
- Boundary reachability: Not applicable.
- Why this is / is not agent-owned: Auto-review judges proposed tool action from supplied history/schema/arguments before execution; it does not independently inspect operational reality. Separate preflight is routine install acceptance.
- Evidence: [packages/auto-review/pyxis_harness_auto_review/middleware.py](https://github.com/Onenightcarnival/pyharness/blob/c1851cec619ec2fcc34be44445cb61bd10da2ae4/packages/auto-review/pyxis_harness_auto_review/middleware.py); [packages/auto-review/pyxis_harness_auto_review/review.py](https://github.com/Onenightcarnival/pyharness/blob/c1851cec619ec2fcc34be44445cb61bd10da2ae4/packages/auto-review/pyxis_harness_auto_review/review.py); [packages/core/pyxis_harness/manage.py](https://github.com/Onenightcarnival/pyharness/blob/c1851cec619ec2fcc34be44445cb61bd10da2ae4/packages/core/pyxis_harness/manage.py); [examples/pyxis-harness-audit/README.md](https://github.com/Onenightcarnival/pyharness/blob/c1851cec619ec2fcc34be44445cb61bd10da2ae4/examples/pyxis-harness-audit/README.md); [packages/api/pyxis_harness_api/routes_sessions.py](https://github.com/Onenightcarnival/pyharness/blob/c1851cec619ec2fcc34be44445cb61bd10da2ae4/packages/api/pyxis_harness_api/routes_sessions.py)
- Basis: structural
- Confidence: medium
- Caveats: Separate reviewer model can be configured, but different model alone does not establish complementary access.

### Absence scope

- Surfaces inspected: Auto-review input and middleware, preflight, changed-file API and example audit plugin.
- Plausible first-party paths checked: Risk verdict before execution, independent startup process, raw diff and tool-event log.
- Why no material first-party path remains: Risk review is authorization from pending call data, not audit of operational reality; startup validation is routine; log/diff surfaces lack a supplied independent judgment-to-control loop.


## S4 — Outside-and-then intelligence

- State: A(P)
- Function: Adapt reusable profile capability to user/environment demands beyond current tool set.
- Disturbance / variety regulated: External user needs not served by existing tools; available external plugins and service interface changes.
- Decisive decision or feedback right: Choose and implement or select a future reusable plugin, then commit or approve its installation into the profile.
- Decision owner: Agent in creator/full-access mode; parent user owns final install choice when explicit approval is required.
- Supporting / enforcement mechanisms: Creator skills, inspector, market catalog, templates, checks, transaction/preflight, generation restart, rollback and continuation.
- Closure path: Agent assesses missing capability, selects/writes plugin, validates and installs; successful change persists for all profile sessions, new generation resumes session and agent exercises capability; rejected preflight or rollback returns feedback.
- Boundary reachability: Base bundle includes plugin manager/inspect/market; creator exposes skills and writable plugin sources; full-access mode omits interrupts, workspace-write can require approval.
- Why this is / is not agent-owned: The agent authors/selects reusable adaptation rather than just completing a local task; user in gated mode decides whether durable profile change is authorized.
- Evidence: [packages/plugin-manager/pyxis_harness_plugin_manager/skills/pyxis-harness-plugin-development/SKILL.md](https://github.com/Onenightcarnival/pyharness/blob/c1851cec619ec2fcc34be44445cb61bd10da2ae4/packages/plugin-manager/pyxis_harness_plugin_manager/skills/pyxis-harness-plugin-development/SKILL.md); [packages/plugin-manager/pyxis_harness_plugin_manager/plugin.py](https://github.com/Onenightcarnival/pyharness/blob/c1851cec619ec2fcc34be44445cb61bd10da2ae4/packages/plugin-manager/pyxis_harness_plugin_manager/plugin.py); [packages/meta/pyxis_harness_bundle_base/bundle.yaml](https://github.com/Onenightcarnival/pyharness/blob/c1851cec619ec2fcc34be44445cb61bd10da2ae4/packages/meta/pyxis_harness_bundle_base/bundle.yaml); [packages/agent-loop-deepagents/pyxis_harness_agent_loop_deepagents/graph.py](https://github.com/Onenightcarnival/pyharness/blob/c1851cec619ec2fcc34be44445cb61bd10da2ae4/packages/agent-loop-deepagents/pyxis_harness_agent_loop_deepagents/graph.py); [packages/agent-loop-deepagents/pyxis_harness_agent_loop_deepagents/config.toml](https://github.com/Onenightcarnival/pyharness/blob/c1851cec619ec2fcc34be44445cb61bd10da2ae4/packages/agent-loop-deepagents/pyxis_harness_agent_loop_deepagents/config.toml); [packages/core/pyxis_harness/manage.py](https://github.com/Onenightcarnival/pyharness/blob/c1851cec619ec2fcc34be44445cb61bd10da2ae4/packages/core/pyxis_harness/manage.py); [packages/core/pyxis_harness/lifecycle.py](https://github.com/Onenightcarnival/pyharness/blob/c1851cec619ec2fcc34be44445cb61bd10da2ae4/packages/core/pyxis_harness/lifecycle.py); [packages/agent/pyxis_harness_agent/service.py](https://github.com/Onenightcarnival/pyharness/blob/c1851cec619ec2fcc34be44445cb61bd10da2ae4/packages/agent/pyxis_harness_agent/service.py); [packages/launcher/pyxis_harness_launcher/supervisor.py](https://github.com/Onenightcarnival/pyharness/blob/c1851cec619ec2fcc34be44445cb61bd10da2ae4/packages/launcher/pyxis_harness_launcher/supervisor.py)
- Basis: structural
- Confidence: medium
- Caveats: Not continuous autonomous horizon scanning. Positive mode limited to user/environment capability demand and persistent capability adaptation; default auto-review may change authorization route. No actual plugin installed during assessment.
- External distinction: User-requested capability not present in current tool set and candidate external package catalog.
- Future / prospective distinction: Plugin persists across sessions and generations, expanding future operating capability rather than only modifying current task artifact.
- Adaptation option generated: New or selected reusable plugin with inspected API and validated bundle.
- Path back into current capability / S3: Profile install transaction, drain/restart, continuation and exercise in new generation.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Creator agent in full-access | Unmet capability need | Agent selects/designs and installs validated plugin; new generation verifies capability | [packages/plugin-manager/pyxis_harness_plugin_manager/skills/pyxis-harness-plugin-development/SKILL.md](https://github.com/Onenightcarnival/pyharness/blob/c1851cec619ec2fcc34be44445cb61bd10da2ae4/packages/plugin-manager/pyxis_harness_plugin_manager/skills/pyxis-harness-plugin-development/SKILL.md); [packages/agent-loop-deepagents/pyxis_harness_agent_loop_deepagents/graph.py](https://github.com/Onenightcarnival/pyharness/blob/c1851cec619ec2fcc34be44445cb61bd10da2ae4/packages/agent-loop-deepagents/pyxis_harness_agent_loop_deepagents/graph.py); [packages/plugin-manager/pyxis_harness_plugin_manager/plugin.py](https://github.com/Onenightcarnival/pyharness/blob/c1851cec619ec2fcc34be44445cb61bd10da2ae4/packages/plugin-manager/pyxis_harness_plugin_manager/plugin.py) |
| Parent (`P`) | Profile operator in explicit workspace-write approval mode | Proposed durable plugin installation | Approval/rejection controls installation; accepted validated change becomes next generation capability | [packages/plugin-manager/pyxis_harness_plugin_manager/plugin.py](https://github.com/Onenightcarnival/pyharness/blob/c1851cec619ec2fcc34be44445cb61bd10da2ae4/packages/plugin-manager/pyxis_harness_plugin_manager/plugin.py); [packages/agent-loop-deepagents/pyxis_harness_agent_loop_deepagents/graph.py](https://github.com/Onenightcarnival/pyharness/blob/c1851cec619ec2fcc34be44445cb61bd10da2ae4/packages/agent-loop-deepagents/pyxis_harness_agent_loop_deepagents/graph.py); [packages/agent/pyxis_harness_agent/service.py](https://github.com/Onenightcarnival/pyharness/blob/c1851cec619ec2fcc34be44445cb61bd10da2ae4/packages/agent/pyxis_harness_agent/service.py); [packages/launcher/pyxis_harness_launcher/supervisor.py](https://github.com/Onenightcarnival/pyharness/blob/c1851cec619ec2fcc34be44445cb61bd10da2ae4/packages/launcher/pyxis_harness_launcher/supervisor.py) |

## S5 — Policy and identity

- State: —
- Function: No supplied ultimate identity-policy closure at profile boundary.
- Disturbance / variety regulated: Potential conflict of purpose, policy and future adaptation.
- Decisive decision or feedback right: No function-specific ultimate authority arbitration path established.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Permission modes, prompt sections, plugin approval and profile configuration.
- Closure path: Not applicable.
- Boundary reachability: Not applicable.
- Why this is / is not agent-owned: Permission policy and capability install approval regulate operation and adaptation respectively, not ultimate purpose arbitration.
- Evidence: [packages/agent-loop-deepagents/pyxis_harness_agent_loop_deepagents/graph.py](https://github.com/Onenightcarnival/pyharness/blob/c1851cec619ec2fcc34be44445cb61bd10da2ae4/packages/agent-loop-deepagents/pyxis_harness_agent_loop_deepagents/graph.py); [packages/agent-loop-deepagents/pyxis_harness_agent_loop_deepagents/config.toml](https://github.com/Onenightcarnival/pyharness/blob/c1851cec619ec2fcc34be44445cb61bd10da2ae4/packages/agent-loop-deepagents/pyxis_harness_agent_loop_deepagents/config.toml); [packages/plugin-manager/pyxis_harness_plugin_manager/plugin.py](https://github.com/Onenightcarnival/pyharness/blob/c1851cec619ec2fcc34be44445cb61bd10da2ae4/packages/plugin-manager/pyxis_harness_plugin_manager/plugin.py); [packages/api/pyxis_harness_api/routes_harness.py](https://github.com/Onenightcarnival/pyharness/blob/c1851cec619ec2fcc34be44445cb61bd10da2ae4/packages/api/pyxis_harness_api/routes_harness.py)
- Basis: structural
- Confidence: medium
- Caveats: Human can configure profile; no demonstrated runtime identity dispute and authoritative return loop.

### Absence scope

- Surfaces inspected: Graph policy and presets, plugin approval and configuration routes.
- Plausible first-party paths checked: Prompt changes, full-access choice, user install approval and restart.
- Why no material first-party path remains: These expose operating constraints and adaptation decisions without an explicit identity/ultimate-policy closure.


## Recursion

Sessions and configured delegated agents are operational units. A child graph or new process generation alone does not establish nested viable-system recursion.

## Variety and escalation

Tool observations, permissions, session cancellation, profile transaction locks, preflight and generation rollback regulate failures; creator mode can propose a persistent capability change, while approval modes preserve parent authority.

## Evidence gaps

Static source review at frozen revision; no live provider, plugin install, UI or generation restart was executed. Cross-process lock portability and reviewer independence limits are explicit. Current Skills main is 0.3.9; Index active release is 0.3.8.
