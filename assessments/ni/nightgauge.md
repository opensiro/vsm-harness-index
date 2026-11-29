---
harness_id: nightgauge
project_name: Nightgauge
repository: https://github.com/nightgauge/nightgauge
review_ref: 4d9d461770f3f35eb8e38b05a2b9f8529b732894
reviewed_at: 2026-11-29
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: A
autonomy_s3: A(P)
autonomy_s3_star: A
autonomy_s4: A
autonomy_s5: —
---

# Nightgauge

## Review boundary

- System in focus: Nightgauge's distributed issue-to-PR coding harness for a configured project/workspace.
- Purpose and identity: Turn project commitments into validated software changes with controlled dispatch, review and delivery.
- Relevant environment: Project repositories, issue boards, upstream coding CLIs and providers, forge, dependency and tool releases, local operator.
- Standard-distribution boundary: Shipped Go binary, first-party skills, plugin, extension and supported execution adapters; external model engines are substrates for the supplied roles.
- Credited operating / distribution surfaces: Native autonomous stage execution, workspace board scheduling, conflict recovery, backlog-groom apply, independent feature validation review and release-watch issue creation.
- Adjacent first-party surfaces excluded from ownership: Nightgauge's own development CI/governance, dogfood history as operation evidence, optional private services, and removed adaptive tuning runtime.
- First-party operating / deployment modes considered: Headless autonomous issue pipelines, manual operator supervision, explicitly authorized skill apply, configured non-interactive discovery; not every adapter is assumed equivalent.
- Recursion level: One configured workspace of issue pipelines with a common current-work control plane.
- Reviewed revision: 4d9d461770f3f35eb8e38b05a2b9f8529b732894
- Observation date: 2026-11-29
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The binary schedules scoped issue pipelines against board commitments, dispatches first-party agent roles and checks stage artifacts. Skills supply planning, development, validation, feedback and release-discovery behavior; the operator can supervise the shared workspace. [docs/AUTONOMOUS_ORCHESTRATOR.md](https://github.com/nightgauge/nightgauge/blob/4d9d461770f3f35eb8e38b05a2b9f8529b732894/docs/AUTONOMOUS_ORCHESTRATOR.md#L70-L149); [docs/AUTONOMOUS_ORCHESTRATOR.md](https://github.com/nightgauge/nightgauge/blob/4d9d461770f3f35eb8e38b05a2b9f8529b732894/docs/AUTONOMOUS_ORCHESTRATOR.md#L168-L228); [internal/orchestrator/agentic_phases.go](https://github.com/nightgauge/nightgauge/blob/4d9d461770f3f35eb8e38b05a2b9f8529b732894/internal/orchestrator/agentic_phases.go#L17-L71); [README.md](https://github.com/nightgauge/nightgauge/blob/4d9d461770f3f35eb8e38b05a2b9f8529b732894/README.md#L444-L505).

## Operational model

Independent issue pipelines take a board commitment through scoped planning, coding and validation into integration. Native headless instructions authorize reversible task decisions without waiting for a human and require a completed artifact or explicit failure. Runtime gates enforce evidence and dispatch, rather than themselves owning discretionary judgments. [claude-plugins/nightgauge/skills/_shared/AUTONOMY_CONTRACT.md](https://github.com/nightgauge/nightgauge/blob/4d9d461770f3f35eb8e38b05a2b9f8529b732894/claude-plugins/nightgauge/skills/_shared/AUTONOMY_CONTRACT.md#L1-L35); [internal/orchestrator/agentic_phases.go](https://github.com/nightgauge/nightgauge/blob/4d9d461770f3f35eb8e38b05a2b9f8529b732894/internal/orchestrator/agentic_phases.go#L17-L71).

## S1 — Operations

- State: A
- Function: Fulfil scoped software issue commitments.
- Disturbance / variety regulated: Variable implementation requirements, code state, failures and acceptance criteria.
- Decisive decision or feedback right: Choose the implementation, tests and repairs within the authorized issue.
- Decision owner: Native stage agent executing the shipped planning/development/validation role.
- Supporting / enforcement mechanisms: Context artifacts, worktrees, stage gates, board and provider adapters.
- Closure path: Issue claim → plan → agent implements and tests → artifact/gate outcome → validation or repair → integration path.
- Boundary reachability: Shipped autonomous stage pipeline on a supported installed coding CLI.
- Why this is / is not agent-owned: The native skills specify substantive discretionary work, not just routing to an independently selected external actor. The scheduler checks outcomes and does not choose code.
- Evidence: [claude-plugins/nightgauge/skills/_shared/AUTONOMY_CONTRACT.md](https://github.com/nightgauge/nightgauge/blob/4d9d461770f3f35eb8e38b05a2b9f8529b732894/claude-plugins/nightgauge/skills/_shared/AUTONOMY_CONTRACT.md#L1-L35); [internal/orchestrator/agentic_phases.go](https://github.com/nightgauge/nightgauge/blob/4d9d461770f3f35eb8e38b05a2b9f8529b732894/internal/orchestrator/agentic_phases.go#L17-L71); [README.md](https://github.com/nightgauge/nightgauge/blob/4d9d461770f3f35eb8e38b05a2b9f8529b732894/README.md#L444-L505).
- Basis: structural.
- Confidence: high.
- Caveats: Requires configured model/forge access; scope is software issue delivery, not all forms of work.

## S2 — Coordination

- State: A
- Function: Resolve interference between issue pipelines competing to integrate changes into a shared base.
- Disturbance / variety regulated: Concurrent branches can introduce incompatible edits as another branch lands.
- Decisive decision or feedback right: Reconcile both sides' substantive intent in a conflict-specific redispatch.
- Decision owner: Feature-dev agent re-entered on the existing PR branch.
- Supporting / enforcement mechanisms: Conflict capture, typed feedback, scheduler rewind, bounded retries, same branch push and validation.
- Closure path: Integration conflict → captured files/base/branch and feedback → re-enter feature-dev → agent chooses a coherent merged implementation preserving both changes → validate and retry integration.
- Boundary reachability: Native autonomous multi-issue scheduling and supplied conflict recovery, without custom coordinator.
- Why this is / is not agent-owned: Deterministic recovery detects the conflict and enforces a retry bound; the agent decides how to reconcile incompatible operational outputs.
- Evidence: [docs/AUTONOMOUS_ORCHESTRATOR.md](https://github.com/nightgauge/nightgauge/blob/4d9d461770f3f35eb8e38b05a2b9f8529b732894/docs/AUTONOMOUS_ORCHESTRATOR.md#L70-L149); [docs/AUTONOMOUS_ORCHESTRATOR.md](https://github.com/nightgauge/nightgauge/blob/4d9d461770f3f35eb8e38b05a2b9f8529b732894/docs/AUTONOMOUS_ORCHESTRATOR.md#L168-L228); [internal/orchestrator/recovery/conflict_recovery_loop.go](https://github.com/nightgauge/nightgauge/blob/4d9d461770f3f35eb8e38b05a2b9f8529b732894/internal/orchestrator/recovery/conflict_recovery_loop.go#L21-L51); [claude-plugins/nightgauge/skills/feature-dev/_includes/context-and-feedback-intake.md](https://github.com/nightgauge/nightgauge/blob/4d9d461770f3f35eb8e38b05a2b9f8529b732894/claude-plugins/nightgauge/skills/feature-dev/_includes/context-and-feedback-intake.md#L168-L225).
- Basis: structural.
- Confidence: high.
- Caveats: Simple dependency ordering or mechanical conflict handling is not the basis; exhausted attempts escalate.
- Distinct S1 units: Independently dispatched issue pipelines with separate issue commitments and branches.
- Inter-S1 disturbance: Overlapping changes in the shared repository base cause a later PR to conflict.
- Attenuating coordination relation: Conflict-specific capture and native repair dispatch against both sides of the collision.
- Feedback into subsequent S1 behaviour: Conflict artifacts enter development context; agent changes its implementation and revalidates the resulting branch.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The relation targets a concrete cross-unit integration incompatibility and changes the affected unit's subsequent output.

## S3 — Inside-and-now control

- State: A(P)
- Function: Regulate workspace-wide current commitments and dispatch priorities, with parent intervention.
- Disturbance / variety regulated: Obsolete and duplicate commitments, invalid premises, incorrect ranking, blocked dispatch, resource constraints.
- Decisive decision or feedback right: Judge whether to retain, close, re-rank, correct or re-parent existing work; in parent mode choose workspace dispatch focus, halt/resume and resource ceiling.
- Decision owner: Base: native backlog-groom assessors and independent verifier in apply mode; parent: legitimate workspace operator.
- Supporting / enforcement mechanisms: Full open issue inventory, thematic fan-out, adversarial verification, apply/readback, issue board scheduler, focus and budget controls.
- Closure path: Workspace inventory/current main → agent evaluates commitments → independent check → applied closure/priority/board mutations → next scheduler scan consumes current board; alternatively operator sets focus or resolves halt/budget constraint → scheduler changes dispatch.
- Boundary reachability: Installed backlog-groom --workspace --apply; operator CLI/extension controls in first-party autonomous workspace mode.
- Why this is / is not agent-owned: Judgment over what work remains worth doing and its relative ranking is assigned to supplied agent roles, not the fixed sorting algorithm. The parent has a distinct native control path.
- Evidence: [claude-plugins/nightgauge/skills/backlog-groom/SKILL.md](https://github.com/nightgauge/nightgauge/blob/4d9d461770f3f35eb8e38b05a2b9f8529b732894/claude-plugins/nightgauge/skills/backlog-groom/SKILL.md#L44-L90); [claude-plugins/nightgauge/skills/backlog-groom/SKILL.md](https://github.com/nightgauge/nightgauge/blob/4d9d461770f3f35eb8e38b05a2b9f8529b732894/claude-plugins/nightgauge/skills/backlog-groom/SKILL.md#L591-L661); [claude-plugins/nightgauge/skills/backlog-groom/SKILL.md](https://github.com/nightgauge/nightgauge/blob/4d9d461770f3f35eb8e38b05a2b9f8529b732894/claude-plugins/nightgauge/skills/backlog-groom/SKILL.md#L665-L725); [docs/AUTONOMOUS_ORCHESTRATOR.md](https://github.com/nightgauge/nightgauge/blob/4d9d461770f3f35eb8e38b05a2b9f8529b732894/docs/AUTONOMOUS_ORCHESTRATOR.md#L70-L149); [docs/AUTONOMOUS_ORCHESTRATOR.md](https://github.com/nightgauge/nightgauge/blob/4d9d461770f3f35eb8e38b05a2b9f8529b732894/docs/AUTONOMOUS_ORCHESTRATOR.md#L168-L228); [docs/AUTONOMOUS_ORCHESTRATOR.md](https://github.com/nightgauge/nightgauge/blob/4d9d461770f3f35eb8e38b05a2b9f8529b732894/docs/AUTONOMOUS_ORCHESTRATOR.md#L14-L49); [internal/orchestrator/attention_verb_primitives.go](https://github.com/nightgauge/nightgauge/blob/4d9d461770f3f35eb8e38b05a2b9f8529b732894/internal/orchestrator/attention_verb_primitives.go#L20-L83).
- Basis: structural.
- Confidence: high.
- Caveats: Apply is explicitly opted into; dry-run alone does not close the base path. The default priority algorithm and safety rails are deterministic, not autonomous S3.
- Whole-system current view: Workspace mode inventories open issues and boards across configured repositories; operator sees scheduler status and can select a focus across dispatch candidates.
- Current-control decision scope: Current commitment retention and ranking, and parent-owned dispatch/resource interventions; not ultimate product identity.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Native backlog-groom assessors and verifier | Authorized workspace apply | Verified semantic judgments become board mutations consumed by next scan | [claude-plugins/nightgauge/skills/backlog-groom/SKILL.md](https://github.com/nightgauge/nightgauge/blob/4d9d461770f3f35eb8e38b05a2b9f8529b732894/claude-plugins/nightgauge/skills/backlog-groom/SKILL.md#L591-L661); [claude-plugins/nightgauge/skills/backlog-groom/SKILL.md](https://github.com/nightgauge/nightgauge/blob/4d9d461770f3f35eb8e38b05a2b9f8529b732894/claude-plugins/nightgauge/skills/backlog-groom/SKILL.md#L665-L725); [docs/AUTONOMOUS_ORCHESTRATOR.md](https://github.com/nightgauge/nightgauge/blob/4d9d461770f3f35eb8e38b05a2b9f8529b732894/docs/AUTONOMOUS_ORCHESTRATOR.md#L168-L228) |
| Parent (`P`) | Workspace operator | Status, focus change, halt or budget intervention | Native control changes dispatch eligibility/order or ceiling | [docs/AUTONOMOUS_ORCHESTRATOR.md](https://github.com/nightgauge/nightgauge/blob/4d9d461770f3f35eb8e38b05a2b9f8529b732894/docs/AUTONOMOUS_ORCHESTRATOR.md#L14-L49); [docs/AUTONOMOUS_ORCHESTRATOR.md](https://github.com/nightgauge/nightgauge/blob/4d9d461770f3f35eb8e38b05a2b9f8529b732894/docs/AUTONOMOUS_ORCHESTRATOR.md#L186-L228); [internal/orchestrator/attention_verb_primitives.go](https://github.com/nightgauge/nightgauge/blob/4d9d461770f3f35eb8e38b05a2b9f8529b732894/internal/orchestrator/attention_verb_primitives.go#L20-L83) |

## S3* — Complementary audit

- State: A
- Function: Independently check claimed feature implementation against actual tree and issue.
- Disturbance / variety regulated: Incorrect success claims, missed defects and incomplete acceptance criteria.
- Decisive decision or feedback right: Discover substantive findings in a fresh review context and return them for corrective action.
- Decision owner: Independently dispatched reviewer agent; binary validates and routes findings.
- Supporting / enforcement mechanisms: Tree-specific bundle, non-forked subagent or binary-spawned reviewer, findings schema, gate metric, bounded repair/review loop.
- Closure path: Implementation reaches validation → independent reviewer inspects diff/issue/tree → catch blocks completion or returns fixes → revised tree is reviewed again → pass or failure/park.
- Boundary reachability: Shipped feature-validate independent review gate; configurable and may be disabled.
- Why this is / is not agent-owned: A separately contextualized agent judges complementary artifact evidence; the binary enforces tree-specific results and the ordinary writer must act on findings.
- Evidence: [claude-plugins/nightgauge/skills/feature-validate/_includes/ci-and-knowledge.md](https://github.com/nightgauge/nightgauge/blob/4d9d461770f3f35eb8e38b05a2b9f8529b732894/claude-plugins/nightgauge/skills/feature-validate/_includes/ci-and-knowledge.md#L637-L705); [internal/review/review.go](https://github.com/nightgauge/nightgauge/blob/4d9d461770f3f35eb8e38b05a2b9f8529b732894/internal/review/review.go#L1-L11); [internal/review/review.go](https://github.com/nightgauge/nightgauge/blob/4d9d461770f3f35eb8e38b05a2b9f8529b732894/internal/review/review.go#L810-L886).
- Basis: structural.
- Confidence: high.
- Caveats: Independent context is evidenced, not guaranteed provider diversity or correctness; disabling the gate removes this mode.
- Claim being audited: Actual feature tree satisfies issue and change-quality requirements.
- Ordinary reporting path: Development stage context and completion claim.
- Complementary access path: Actual diff, issue and working tree in the independent bundle.
- Independence boundary: Fresh non-forked subagent without inherited conversation, or binary-spawned reviewer.
- Who acts on findings: Validation stage repairs reported defects; binary gate prevents progress on failed/uncompleted review.

## S4 — Outside-and-then intelligence

- State: A
- Function: Detect and assess changing external coding-tool releases and admit actionable future adaptation work into the workspace.
- Disturbance / variety regulated: Upstream changes can make the existing pipeline/tooling obsolete, incompatible or capable of new behaviors.
- Decisive decision or feedback right: Evaluate relevance, formulate adaptation issues and select their type and scope within configured thresholds.
- Decision owner: Native release-watch analysis/issue-authoring agent in the authorized non-interactive mode.
- Supporting / enforcement mechanisms: Release fetch, assessment criteria, threshold/override rules, deduplication, bounded creation, board sync; scheduled artifact validation separates model analysis from writes.
- Closure path: External release → assessment and scoped adaptation proposal → authorized issue creation and Ready board sync → scheduler receives new current work → standard issue pipeline can implement adaptation.
- Boundary reachability: Shipped release-watch with creation enabled and explicit non-interactive authorization; scheduled discovery additionally documents opt-in analyze/apply. No claim that every consumer workspace installs scheduled workflows.
- Why this is / is not agent-owned: The skill evaluates implications and authors future changes; deterministic thresholds and board admission enforce configured limits rather than supplying the substantive adaptation design.
- Evidence: [claude-plugins/nightgauge/skills/release-watch/SKILL.md](https://github.com/nightgauge/nightgauge/blob/4d9d461770f3f35eb8e38b05a2b9f8529b732894/claude-plugins/nightgauge/skills/release-watch/SKILL.md#L920-L999); [claude-plugins/nightgauge/skills/release-watch/auto-issue-creation.md](https://github.com/nightgauge/nightgauge/blob/4d9d461770f3f35eb8e38b05a2b9f8529b732894/claude-plugins/nightgauge/skills/release-watch/auto-issue-creation.md#L402-L425); [claude-plugins/nightgauge/skills/release-watch/auto-issue-creation.md](https://github.com/nightgauge/nightgauge/blob/4d9d461770f3f35eb8e38b05a2b9f8529b732894/claude-plugins/nightgauge/skills/release-watch/auto-issue-creation.md#L551-L561); [docs/SCHEDULED_DISCOVERY.md](https://github.com/nightgauge/nightgauge/blob/4d9d461770f3f35eb8e38b05a2b9f8529b732894/docs/SCHEDULED_DISCOVERY.md#L27-L64); [docs/AUTONOMOUS_ORCHESTRATOR.md](https://github.com/nightgauge/nightgauge/blob/4d9d461770f3f35eb8e38b05a2b9f8529b732894/docs/AUTONOMOUS_ORCHESTRATOR.md#L70-L149); [docs/ADAPTIVE_PIPELINE.md](https://github.com/nightgauge/nightgauge/blob/4d9d461770f3f35eb8e38b05a2b9f8529b732894/docs/ADAPTIVE_PIPELINE.md#L1-L42).
- Basis: structural.
- Confidence: medium.
- Caveats: Bounded to external-tool adaptation commitments, not guaranteed implementation or unrestricted self-modification. Default preview/confirmation does not itself close autonomous mode; no credit to removed adaptive pipeline runtime or repository-only CI. Parent confirmation of a proposal alone is not a distinct S4 judgment mode.
- External distinction: New upstream tool/provider releases and breaking, deprecation, security or model-availability changes.
- Future / prospective distinction: Consequences for future pipeline reliability, compatibility and functionality.
- Adaptation option generated: Specific scoped feature, migration, bug or epic issue with relevant changes and priority.
- Path back into current capability / S3: Authorized creation sets project board Ready; the native scanner consumes that commitment. Scheduled proposal artifacts also persist accepted issues but are not independently assumed to dispatch.

## S5 — Policy and identity

- State: —
- Function: No material first-party ultimate identity/policy resolution loop established at the assessed workspace recursion.
- Disturbance / variety regulated: Unresolved owner-only decisions or competing product directions.
- Decisive decision or feedback right: Resolve the workspace's ultimate identity or policy, distinct from current work control.
- Decision owner: No function-specific closed path identified; owner retains reserved decisions.
- Supporting / enforcement mechanisms: Planning fail-fast, operator setup approvals, focus and existing product rules.
- Closure path: Owner-only decision is recognized as non-pipeline-actionable; no evidenced dedicated ultimate-policy resolution and return loop.
- Boundary reachability: Planning/setup/steering surfaces shipped; development governance excluded.
- Why this is / is not agent-owned: Choosing issue scope under existing direction, configuring rules and escalating unimplementable work are not authority over the direction itself.
- Evidence: [claude-plugins/nightgauge/skills/_shared/AUTONOMY_CONTRACT.md](https://github.com/nightgauge/nightgauge/blob/4d9d461770f3f35eb8e38b05a2b9f8529b732894/claude-plugins/nightgauge/skills/_shared/AUTONOMY_CONTRACT.md#L1-L35); [claude-plugins/nightgauge/skills/feature-planning/SKILL.md](https://github.com/nightgauge/nightgauge/blob/4d9d461770f3f35eb8e38b05a2b9f8529b732894/claude-plugins/nightgauge/skills/feature-planning/SKILL.md#L818-L840); [claude-plugins/nightgauge/skills/smart-setup/SKILL.md](https://github.com/nightgauge/nightgauge/blob/4d9d461770f3f35eb8e38b05a2b9f8529b732894/claude-plugins/nightgauge/skills/smart-setup/SKILL.md#L485-L543); [docs/AUTONOMOUS_ORCHESTRATOR.md](https://github.com/nightgauge/nightgauge/blob/4d9d461770f3f35eb8e38b05a2b9f8529b732894/docs/AUTONOMOUS_ORCHESTRATOR.md#L186-L228); [claude-plugins/nightgauge/skills/backlog-groom/SKILL.md](https://github.com/nightgauge/nightgauge/blob/4d9d461770f3f35eb8e38b05a2b9f8529b732894/claude-plugins/nightgauge/skills/backlog-groom/SKILL.md#L591-L661).
- Basis: structural.
- Confidence: medium.
- Caveats: Does not imply the parent organization has no identity or policy; only no established supplied S5 closure at this boundary.

### Absence scope

- Surfaces inspected: Autonomous planning contract, owner-reserved non-actionable work, smart setup, backlog product lens, focus and operator control, development governance boundary.
- Plausible first-party paths checked: Product-lens triage, setup approval and owner-reserved issue escalation as possible ultimate-policy ownership.
- Why no material first-party path remains: These surfaces either apply existing direction, establish configuration, or identify work outside the pipeline; none supplies a specific identity/policy conflict decision and return distinct from ordinary task or portfolio supervision.

## Recursion

Issue pipelines are the S1 units of one configured workspace; native coordination, backlog judgment and audit serve this recursion. Human operator is the parent for current-control interventions. The upstream provider's independent functions and Nightgauge development organization are excluded.

## Variety and escalation

Scope uncertainty, cross-branch conflicts, review catches, current commitment invalidity, resource ceilings and external release changes are treated separately. Fixed gates and algorithms do not by themselves imply agent judgment; explicit authorization and adapter availability bound reachability.

## Evidence gaps

Static frozen-source assessment only. No model-backed issue run, conflict reproduction, review, backlog apply or release-watch publication was executed. Optional S3, S3* and S4 modes require configuration, authority and supported execution context. S4 and S5 confidence are medium because the adaptation scope and ultimate-policy boundary are narrower than full organizational governance.
