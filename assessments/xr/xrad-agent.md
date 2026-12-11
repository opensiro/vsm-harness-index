---
harness_id: xrad-agent
project_name: xrad-agent
repository: https://github.com/CallMeDiegoJr/xrad-agent
review_ref: c19f8f1900a2ae40ac172a22611bc39c52f8df2b
reviewed_at: 2026-12-11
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
# xrad-agent

## Review boundary

- System in focus: The shipped xrad configuration skill, local detector, model recommender and config exporters.
- Purpose and identity: Help an operator allocate models to roles and export an approved portable setup.
- Relevant environment: Installed external coding harnesses, local model configuration, model capabilities, prices and operator requirements.
- Standard-distribution boundary: Agent Skills instructions plus standalone Python scripts and their emitted config fragments.
- Credited operating / distribution surfaces: Detect/recommend/export commands, approved host-assisted setup, target-specific role definitions and output-limit settings.
- Adjacent first-party surfaces excluded from ownership: Maintainer workflow, design plans, historical cost examples, tests, and task execution in independently operated host harnesses.
- First-party operating / deployment modes considered: Scripted recommend/export and the host-loaded setup skill. OpenCode and Claude agent fragments, Codex profiles and generic output were checked.
- Recursion level: One installation of the xrad setup utility.
- Reviewed revision: c19f8f1900a2ae40ac172a22611bc39c52f8df2b
- Observation date: 2026-12-11
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The detector produces a list of model candidates. The recommender ranks that list, prefers a cheap primary and tries to seat a supervisor from a different family. The setup skill requests approval and exports configuration. The CLI writes text to stdout or a specified file. Target harnesses supply execution and any subsequent operational state. [README.md:40-53](https://github.com/CallMeDiegoJr/xrad-agent/blob/c19f8f1900a2ae40ac172a22611bc39c52f8df2b/README.md#L40-L53), [SKILL.md:22-31](https://github.com/CallMeDiegoJr/xrad-agent/blob/c19f8f1900a2ae40ac172a22611bc39c52f8df2b/SKILL.md#L22-L31), [scripts/_core.py:122-179](https://github.com/CallMeDiegoJr/xrad-agent/blob/c19f8f1900a2ae40ac172a22611bc39c52f8df2b/scripts/_core.py#L122-L179), [scripts/export.py:426-498](https://github.com/CallMeDiegoJr/xrad-agent/blob/c19f8f1900a2ae40ac172a22611bc39c52f8df2b/scripts/export.py#L426-L498).

## Operational model

The delivered outcome is a role assignment or configuration fragment approved by an operator. The scripts compute and serialize it. The optional host skill can guide an interactive configuration exercise. The target host owns the downstream agent loop and actual task outcomes. This revision is a configuration aid outside the autonomous-harness inclusion boundary.

## S1 — Operations

- State: —
- Function: Model-seat configuration.
- Disturbance / variety regulated: Differences in available models, price and target configuration formats.
- Decisive decision or feedback right: Choose whether to apply the recommended assignment.
- Decision owner: Operator, supported by deterministic recommendation and a host setup assistant.
- Supporting / enforcement mechanisms: Detector, price/capability scoring and target exporters.
- Closure path: Configuration is returned or written after the setup interaction. Actual operational task execution belongs to the configured host.
- Why this is / is not agent-owned: Host-assisted config authoring does not establish a first-party agent runtime for downstream work.
- Evidence: [README.md:40-53](https://github.com/CallMeDiegoJr/xrad-agent/blob/c19f8f1900a2ae40ac172a22611bc39c52f8df2b/README.md#L40-L53), [SKILL.md:22-31](https://github.com/CallMeDiegoJr/xrad-agent/blob/c19f8f1900a2ae40ac172a22611bc39c52f8df2b/SKILL.md#L22-L31), [scripts/export.py:412-498](https://github.com/CallMeDiegoJr/xrad-agent/blob/c19f8f1900a2ae40ac172a22611bc39c52f8df2b/scripts/export.py#L412-L498)
- Basis: structural
- Confidence: high
- Caveats: Exported subagent definitions are meaningful host configuration.

### Absence scope

- Surfaces inspected: Install instructions, all three script entry points, setup skill and target export paths.
- Plausible first-party paths checked: Shipped CLI loop, host skill, exported OpenCode/Claude operations and Codex profiles.
- Why no material first-party path remains: The operational entry points end at detection, recommendation and export. The configured host supplies the subsequent agent loop.

## S2 — Coordination

- State: —
- Function: No runtime coordination between autonomous xrad work units.
- Disturbance / variety regulated: Potential conflicts and repeated reviews in target hosts.
- Decisive decision or feedback right: Configure role labels and separation boundaries.
- Decision owner: Operator and static exporter settings.
- Supporting / enforcement mechanisms: Role descriptions, review caps and permission settings.
- Closure path: Config fragments describe downstream role behavior. The setup utility never receives interference reports or changes executing work units.
- Why this is / is not agent-owned: The shipped model-seat workflow does not operate multiple autonomous work units.
- Evidence: [SKILL.md:12-20](https://github.com/CallMeDiegoJr/xrad-agent/blob/c19f8f1900a2ae40ac172a22611bc39c52f8df2b/SKILL.md#L12-L20), [scripts/export.py:180-233](https://github.com/CallMeDiegoJr/xrad-agent/blob/c19f8f1900a2ae40ac172a22611bc39c52f8df2b/scripts/export.py#L180-L233), [scripts/export.py:236-258](https://github.com/CallMeDiegoJr/xrad-agent/blob/c19f8f1900a2ae40ac172a22611bc39c52f8df2b/scripts/export.py#L236-L258)
- Basis: structural
- Confidence: high
- Caveats: Standalone host coordination can use the generated configuration.

### Absence scope

- Surfaces inspected: Role instructions, OpenCode/Claude role export and package scope.
- Plausible first-party paths checked: Distinct jobs, read-only review role, package limits and host role separation.
- Why no material first-party path remains: Roles are exported, with no supplied cross-unit conflict and feedback loop inside xrad operation.

## S3 — Inside-and-now control

- State: —
- Function: No inside-and-now regulation of running work.
- Disturbance / variety regulated: Desired model spending and review round limits.
- Decisive decision or feedback right: Select budget preference and approve config.
- Decision owner: Operator.
- Supporting / enforcement mechanisms: Deterministic seat scoring and output cap fragments.
- Closure path: The budget input changes the recommended assignment. No live task portfolio is observed or revised.
- Why this is / is not agent-owned: Static capacity settings are available for the host, while the tool ends before execution.
- Evidence: [SKILL.md:12-31](https://github.com/CallMeDiegoJr/xrad-agent/blob/c19f8f1900a2ae40ac172a22611bc39c52f8df2b/SKILL.md#L12-L31), [scripts/_core.py:100-179](https://github.com/CallMeDiegoJr/xrad-agent/blob/c19f8f1900a2ae40ac172a22611bc39c52f8df2b/scripts/_core.py#L100-L179), [scripts/export.py:426-498](https://github.com/CallMeDiegoJr/xrad-agent/blob/c19f8f1900a2ae40ac172a22611bc39c52f8df2b/scripts/export.py#L426-L498)
- Basis: structural
- Confidence: high
- Caveats: Target hosts may apply supported caps.

### Absence scope

- Surfaces inspected: Scoring and exports, setup workflow, role budgets.
- Plausible first-party paths checked: Exported output ceilings, approval step, supervisor round guidance and budget preference.
- Why no material first-party path remains: None takes current workload observations and returns a whole-workload resource or commitment decision.

## S3* — Complementary audit

- State: —
- Function: No closed complementary audit of shipped operations.
- Disturbance / variety regulated: Potential correlated omissions in host-produced work.
- Decisive decision or feedback right: Supply a different-family read-only reviewer definition.
- Decision owner: Operator/host supplies invocation and disposition.
- Supporting / enforcement mechanisms: Family preference and restrictions on generated reviewer roles.
- Closure path: A supervisor can be configured to inspect a completed deliverable. The export path does not invoke it, collect findings, or return them into xrad current control.
- Why this is / is not agent-owned: Audit engineering in the host is distinct from producing reviewer configuration.
- Evidence: [SKILL.md:12-19](https://github.com/CallMeDiegoJr/xrad-agent/blob/c19f8f1900a2ae40ac172a22611bc39c52f8df2b/SKILL.md#L12-L19), [scripts/_core.py:163-176](https://github.com/CallMeDiegoJr/xrad-agent/blob/c19f8f1900a2ae40ac172a22611bc39c52f8df2b/scripts/_core.py#L163-L176), [scripts/export.py:200-216](https://github.com/CallMeDiegoJr/xrad-agent/blob/c19f8f1900a2ae40ac172a22611bc39c52f8df2b/scripts/export.py#L200-L216), [scripts/export.py:236-248](https://github.com/CallMeDiegoJr/xrad-agent/blob/c19f8f1900a2ae40ac172a22611bc39c52f8df2b/scripts/export.py#L236-L248)
- Basis: structural
- Confidence: high
- Caveats: The alternative-family recommendation does not in itself demonstrate independence.

### Absence scope

- Surfaces inspected: Review instructions, supervisor selection and both tool-restricted exporter paths.
- Plausible first-party paths checked: Raw artifact review, separate model family, mandated verdict and second review.
- Why no material first-party path remains: The cited paths configure a possible audit in a host. Xrad itself has no producer-claim intake or feedback channel.

## S4 — Outside-and-then intelligence

- State: —
- Function: No prospective adaptation loop over operational capability.
- Disturbance / variety regulated: Differences in present model availability and self-reported cost tiers.
- Decisive decision or feedback right: Approve a one-time assignment or rerun the setup.
- Decision owner: Operator.
- Supporting / enforcement mechanisms: Detection and budget-dependent recommendation.
- Closure path: Detected models feed one assignment/export. No shipped measurement of applied operational results feeds back into a future model or capability decision.
- Why this is / is not agent-owned: The same tool can be manually rerun without internally owning an adaptation cycle.
- Evidence: [SKILL.md:22-35](https://github.com/CallMeDiegoJr/xrad-agent/blob/c19f8f1900a2ae40ac172a22611bc39c52f8df2b/SKILL.md#L22-L35), [scripts/_core.py:100-145](https://github.com/CallMeDiegoJr/xrad-agent/blob/c19f8f1900a2ae40ac172a22611bc39c52f8df2b/scripts/_core.py#L100-L145), [scripts/export.py:464-498](https://github.com/CallMeDiegoJr/xrad-agent/blob/c19f8f1900a2ae40ac172a22611bc39c52f8df2b/scripts/export.py#L464-L498)
- Basis: structural
- Confidence: high
- Caveats: The tool provides useful model-selection input for a separate system.

### Absence scope

- Surfaces inspected: Detection and recommendation paths, setup/re-export, recommendation fallback guidance.
- Plausible first-party paths checked: Model scanning, cost calculation, alternative providers and user approval.
- Why no material first-party path remains: Those channels produce an approved setup, with no present-operation feedback path or prospective evaluation cycle.

## S5 — Policy and identity

- State: —
- Function: No deployment-level identity or ultimate-policy decision loop.
- Disturbance / variety regulated: Preference changes over cost and model use.
- Decisive decision or feedback right: Choose configuration and authorize edits.
- Decision owner: Operator.
- Supporting / enforcement mechanisms: Static policy in instructions and exported permissions.
- Closure path: User approval controls the configuration edit. No identity-level escalation and returned decision path is supplied.
- Why this is / is not agent-owned: The setup approval governs the local requested action.
- Evidence: [SKILL.md:10-31](https://github.com/CallMeDiegoJr/xrad-agent/blob/c19f8f1900a2ae40ac172a22611bc39c52f8df2b/SKILL.md#L10-L31), [scripts/export.py:180-233](https://github.com/CallMeDiegoJr/xrad-agent/blob/c19f8f1900a2ae40ac172a22611bc39c52f8df2b/scripts/export.py#L180-L233)
- Basis: structural
- Confidence: high
- Caveats: Defaults reflect the maintainer's design choices.

### Absence scope

- Surfaces inspected: Installed skill policy, approval, roles, export settings.
- Plausible first-party paths checked: Changes to model-seat policy and permissions, user veto and contributor designs.
- Why no material first-party path remains: The documented pathways control setup or host invocation and carry no higher-recursion identity matter back into an xrad operation.

## Recursion, variety, and escalation

Model-family and cost differences are absorbed by the recommendation and the operator's approval. Agent execution, task recovery and authority reside with the configured host. The setup permission is scoped to the requested edits.

## Evidence gaps

Pinned first-party source and structural paths were inspected. No model or target-host integration was run. The review does not generalize to independently composed host configurations.
