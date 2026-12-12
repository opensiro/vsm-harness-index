---
harness_id: tpo-harness
project_name: TPO Harness
repository: https://github.com/oraragon/TPO_Harness
review_ref: f4b1373ac0b6b502ec5ba85e2c816123340f1862
reviewed_at: 2026-12-12
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: —
autonomy_s3: —
autonomy_s3_star: A
autonomy_s4: —
autonomy_s5: —
---

# TPO Harness

## Review boundary

- System in focus: Installed TPO Harness plugin in a configured Claude Code project.
- Purpose and identity: Implement approved work and produce evidence-backed PRs with a separate read-only review path.
- Relevant environment: Claude Code sessions, project worktrees, GitHub issues/PRs, acceptance criteria and an authorized human project owner.
- Standard-distribution boundary: Packaged skills, implementer/reviewer, local hooks and run log, adopted per-project configuration.
- Credited operating / distribution surfaces: Feature/fix worktree, implementer tool rights, complementary review and corrective rerun, independent review command, project initialization and verification gates.
- Adjacent first-party surfaces excluded from ownership: Plugin development roadmap, its own CI/evals and operator-owned server-side merge decisions.
- First-party operating / deployment modes considered: Configured feature and bug-fix workflows, explicit branch/PR and whole-project review, project setup and existing-config audit.
- Recursion level: One installed repository's coding harness. A feature worktree and its roles close one bounded delivery operation.
- Reviewed revision: f4b1373ac0b6b502ec5ba85e2c816123340f1862
- Observation date: 2026-12-12
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The plugin binds host skills and role definitions to an approved project-specific plan. Its guard executes on tool entry and gate receipts are captured separately. A clean-context implementer edits source and tests in an isolated worktree. A separate reviewer can inspect raw source and Git state, and a model orchestrator sends blocking findings into corrective implementation before final project gates. The review skill can also inspect the base as a standalone whole-project audit. [.claude-plugin/plugin.json](https://github.com/oraragon/TPO_Harness/blob/f4b1373ac0b6b502ec5ba85e2c816123340f1862/.claude-plugin/plugin.json), [hooks/hooks.json:1-35](https://github.com/oraragon/TPO_Harness/blob/f4b1373ac0b6b502ec5ba85e2c816123340f1862/hooks/hooks.json#L1-L35), [skills/feature/SKILL.md:37-68](https://github.com/oraragon/TPO_Harness/blob/f4b1373ac0b6b502ec5ba85e2c816123340f1862/skills/feature/SKILL.md#L37-L68), [agents/implementer.md:1-30](https://github.com/oraragon/TPO_Harness/blob/f4b1373ac0b6b502ec5ba85e2c816123340f1862/agents/implementer.md#L1-L30), [agents/reviewer.md:1-33](https://github.com/oraragon/TPO_Harness/blob/f4b1373ac0b6b502ec5ba85e2c816123340f1862/agents/reviewer.md#L1-L33), [skills/review/SKILL.md:50-85](https://github.com/oraragon/TPO_Harness/blob/f4b1373ac0b6b502ec5ba85e2c816123340f1862/skills/review/SKILL.md#L50-L85).

## Operational model

The human authorizes the plan and retains merge authority. The model implementer decides the concrete code/test actions and local repairs. The reviewer independently decides findings against actual artifacts and the orchestrator uses those findings in the next iteration. Gate hooks enforce publication preconditions.

## S1 — Operations

- State: A
- Function: Implement an authorized change and produce inspectable source and tests.
- Disturbance / variety regulated: Repository architecture, failing tests, task-specific acceptance evidence and corrective review findings.
- Decisive decision or feedback right: Choose actual edits, local test additions and repair actions within the approved scope.
- Decision owner: The shipped Claude Code implementer role.
- Supporting / enforcement mechanisms: Host tools, isolated worktree, guard, plan and follow-up review.
- Closure path: Feature skill sends the approved plan into the implementer. Tool and test observations inform its next decisions. It returns files and evidence into the review and publication pipeline.
- Boundary reachability: The installed feature/fix skills invoke the packaged agent with edit and read tools in the documented host workflow.
- Why this is / is not agent-owned: Approval establishes scope; the implementation choices still require the model's source interpretation and feedback.
- Evidence: [skills/feature/SKILL.md:37-68](https://github.com/oraragon/TPO_Harness/blob/f4b1373ac0b6b502ec5ba85e2c816123340f1862/skills/feature/SKILL.md#L37-L68), [agents/implementer.md:1-30](https://github.com/oraragon/TPO_Harness/blob/f4b1373ac0b6b502ec5ba85e2c816123340f1862/agents/implementer.md#L1-L30), [hooks/hooks.json:1-23](https://github.com/oraragon/TPO_Harness/blob/f4b1373ac0b6b502ec5ba85e2c816123340f1862/hooks/hooks.json#L1-L23)
- Basis: structural
- Confidence: high
- Caveats: Requires the configured plugin, a working host model and the usual operator approval. Autonomous PR merge is outside the operation.

## S2 — Coordination

- State: —
- Function: Coordination was checked at this recursion.
- Disturbance / variety regulated: Potential overlap when different delivery groups operate on the same project and parallel reviewers inspect the same candidate.
- Decisive decision or feedback right: No function-specific decision channel was found.
- Decision owner: No first-party owner of this function was established.
- Supporting / enforcement mechanisms: Feature worktree creation, independent multi-reviewer fanout, batch fix and cleanup paths.
- Closure path: Worktree isolation protects each task checkout; a batch fix runs under one workflow and the reviewers are assurance roles. No shipped cross-worktree conflict-to-reassignment path between separate work-producing units was found.
- Why this is / is not agent-owned: The linked stages and controls do not establish this organizational right.
- Evidence: [skills/feature/SKILL.md:39-62](https://github.com/oraragon/TPO_Harness/blob/f4b1373ac0b6b502ec5ba85e2c816123340f1862/skills/feature/SKILL.md#L39-L62), [skills/fix/SKILL.md:11-26](https://github.com/oraragon/TPO_Harness/blob/f4b1373ac0b6b502ec5ba85e2c816123340f1862/skills/fix/SKILL.md#L11-L26), [skills/review/SKILL.md:50-70](https://github.com/oraragon/TPO_Harness/blob/f4b1373ac0b6b502ec5ba85e2c816123340f1862/skills/review/SKILL.md#L50-L70), [skills/cleanup/SKILL.md:14-45](https://github.com/oraragon/TPO_Harness/blob/f4b1373ac0b6b502ec5ba85e2c816123340f1862/skills/cleanup/SKILL.md#L14-L45)
- Basis: structural
- Confidence: high
- Caveats: The finding is limited to the reviewed distribution and recursion.

### Absence scope

- Surfaces inspected: Feature worktree creation, independent multi-reviewer fanout, batch fix and cleanup paths.
- Plausible first-party paths checked: Potential overlap when different delivery groups operate on the same project and parallel reviewers inspect the same candidate.
- Why no material first-party path remains: Worktree isolation protects each task checkout; a batch fix runs under one workflow and the reviewers are assurance roles. No shipped cross-worktree conflict-to-reassignment path between separate work-producing units was found.

## S3 — Inside-and-now control

- State: —
- Function: Inside-and-now control was checked at this recursion.
- Disturbance / variety regulated: Portfolio-level resource or commitment decisions across concurrently running project worktrees.
- Decisive decision or feedback right: No function-specific decision channel was found.
- Decision owner: No first-party owner of this function was established.
- Supporting / enforcement mechanisms: Plan approval, per-task iteration/time limits, issue label intake and worktree inspection.
- Closure path: Operator approval governs one authorized plan and orchestrator criteria govern that task. Worktree cleanup and current-issue intake do not produce a live cross-worktree commitment controller.
- Why this is / is not agent-owned: The linked stages and controls do not establish this organizational right.
- Evidence: [skills/feature/SKILL.md:25-45](https://github.com/oraragon/TPO_Harness/blob/f4b1373ac0b6b502ec5ba85e2c816123340f1862/skills/feature/SKILL.md#L25-L45), [skills/feature/SKILL.md:55-82](https://github.com/oraragon/TPO_Harness/blob/f4b1373ac0b6b502ec5ba85e2c816123340f1862/skills/feature/SKILL.md#L55-L82), [skills/cleanup/SKILL.md:14-45](https://github.com/oraragon/TPO_Harness/blob/f4b1373ac0b6b502ec5ba85e2c816123340f1862/skills/cleanup/SKILL.md#L14-L45), [docs/DESIGN.md:292-299](https://github.com/oraragon/TPO_Harness/blob/f4b1373ac0b6b502ec5ba85e2c816123340f1862/docs/DESIGN.md#L292-L299)
- Basis: structural
- Confidence: high
- Caveats: The finding is limited to the reviewed distribution and recursion.

### Absence scope

- Surfaces inspected: Plan approval, per-task iteration/time limits, issue label intake and worktree inspection.
- Plausible first-party paths checked: Portfolio-level resource or commitment decisions across concurrently running project worktrees.
- Why no material first-party path remains: Operator approval governs one authorized plan and orchestrator criteria govern that task. Worktree cleanup and current-issue intake do not produce a live cross-worktree commitment controller.

## S3* — Complementary audit

- State: A
- Function: Inspect work products independently and surface corrective findings into feature control.
- Disturbance / variety regulated: A coding agent's reported success can miss source, test or contract defects even when its own local checks pass.
- Decisive decision or feedback right: Select what to inspect and decide severity/findings from the actual candidate, then decide blocking disposition and corrective routing.
- Decision owner: The separate reviewer model owns finding judgments; the feature orchestrator applies them to implementation control.
- Supporting / enforcement mechanisms: Read-only role tool rights, fresh reviewer context, repo diff and raw sources, blocking thresholds and final gate receipts.
- Closure path: The reviewer examines the actual changes and reports findings. Blockers return to the implementer and the relevant reviewers recheck revised source. An explicitly invoked read-only review can also inspect an exact PR head or the base as a whole-project audit.
- Boundary reachability: The plugin ships a default reviewer in its template and the feature skill mandates it. The standalone review command independently reaches the raw artifact without the original author's session.
- Why this is / is not agent-owned: Removing the reviewer removes its inspection and discretionary findings; a gate receipt cannot produce the same source-based challenge.
- Evidence: [agents/reviewer.md:1-34](https://github.com/oraragon/TPO_Harness/blob/f4b1373ac0b6b502ec5ba85e2c816123340f1862/agents/reviewer.md#L1-L34), [skills/feature/SKILL.md:49-68](https://github.com/oraragon/TPO_Harness/blob/f4b1373ac0b6b502ec5ba85e2c816123340f1862/skills/feature/SKILL.md#L49-L68), [skills/review/SKILL.md:33-85](https://github.com/oraragon/TPO_Harness/blob/f4b1373ac0b6b502ec5ba85e2c816123340f1862/skills/review/SKILL.md#L33-L85), [templates/harness.config.yaml:28-37](https://github.com/oraragon/TPO_Harness/blob/f4b1373ac0b6b502ec5ba85e2c816123340f1862/templates/harness.config.yaml#L28-L37)
- Basis: structural
- Confidence: high
- Caveats: The corrective loop is specifically the active feature/fix flow. A standalone audit reports and leaves follow-up issue creation to the operator.
- Claim being audited: The implemented candidate conforms to its approved scope and tests and has no material defects the author overlooked.
- Ordinary reporting path: The implementer reports changed files, local tests and shortcomings to the feature orchestrator.
- Complementary access path: A separate read-only agent receives the plan, base and changed files and reads the actual source/diff. A standalone whole-project pass starts from a detached base worktree.
- Independence boundary: The reviewer has no write tools and has not authored the work. It derives judgments from raw source and Git evidence outside the implementation report.
- Who acts on findings: The orchestrator returns blockers or a gate-failure repair to the implementer, then reruns the implicated reviewer before final gates.

## S4 — Outside-and-then intelligence

- State: —
- Function: Outside-and-then intelligence was checked at this recursion.
- Disturbance / variety regulated: Potential adaptation from changing external conditions or capability requirements into a revised harness to serve future work.
- Decisive decision or feedback right: No function-specific decision channel was found.
- Decision owner: No first-party owner of this function was established.
- Supporting / enforcement mechanisms: PRD, plan, gate check, review follow-up and init inspection.
- Closure path: A PRD scopes a requested product deliverable. Init establishes or checks configuration, and follow-up issues queue project work. No shipped loop owns prospective harness capability option selection and adoption into active operation.
- Why this is / is not agent-owned: The linked stages and controls do not establish this organizational right.
- Evidence: [skills/prd/SKILL.md:13-49](https://github.com/oraragon/TPO_Harness/blob/f4b1373ac0b6b502ec5ba85e2c816123340f1862/skills/prd/SKILL.md#L13-L49), [skills/init/SKILL.md:26-34](https://github.com/oraragon/TPO_Harness/blob/f4b1373ac0b6b502ec5ba85e2c816123340f1862/skills/init/SKILL.md#L26-L34), [skills/init/SKILL.md:87-100](https://github.com/oraragon/TPO_Harness/blob/f4b1373ac0b6b502ec5ba85e2c816123340f1862/skills/init/SKILL.md#L87-L100), [skills/feature/SKILL.md:88-94](https://github.com/oraragon/TPO_Harness/blob/f4b1373ac0b6b502ec5ba85e2c816123340f1862/skills/feature/SKILL.md#L88-L94)
- Basis: structural
- Confidence: high
- Caveats: The finding is limited to the reviewed distribution and recursion.

### Absence scope

- Surfaces inspected: PRD, plan, gate check, review follow-up and init inspection.
- Plausible first-party paths checked: Potential adaptation from changing external conditions or capability requirements into a revised harness to serve future work.
- Why no material first-party path remains: A PRD scopes a requested product deliverable. Init establishes or checks configuration, and follow-up issues queue project work. No shipped loop owns prospective harness capability option selection and adoption into active operation.

## S5 — Policy and identity

- State: —
- Function: Policy and identity was checked at this recursion.
- Disturbance / variety regulated: A running identity or ultimate-policy issue routed back through a binding policy-change channel, including audit drift handling in adopted projects.
- Decisive decision or feedback right: No function-specific decision channel was found.
- Decision owner: No first-party owner of this function was established.
- Supporting / enforcement mechanisms: Project init, guard policy template, existing-configuration audit, protected branches, human merge and plan approval.
- Closure path: Initial setup captures the adopter's permissions. Existing-config audit reports drift, and normal feature/fix execution applies current project policy. These surfaces expose no closed adjudication path for an ultimate policy dispute of the running harness.
- Why this is / is not agent-owned: The linked stages and controls do not establish this organizational right.
- Evidence: [skills/init/SKILL.md:13-29](https://github.com/oraragon/TPO_Harness/blob/f4b1373ac0b6b502ec5ba85e2c816123340f1862/skills/init/SKILL.md#L13-L29), [skills/init/SKILL.md:87-100](https://github.com/oraragon/TPO_Harness/blob/f4b1373ac0b6b502ec5ba85e2c816123340f1862/skills/init/SKILL.md#L87-L100), [templates/harness.config.yaml:48-66](https://github.com/oraragon/TPO_Harness/blob/f4b1373ac0b6b502ec5ba85e2c816123340f1862/templates/harness.config.yaml#L48-L66), [skills/feature/SKILL.md:74-86](https://github.com/oraragon/TPO_Harness/blob/f4b1373ac0b6b502ec5ba85e2c816123340f1862/skills/feature/SKILL.md#L74-L86)
- Basis: structural
- Confidence: high
- Caveats: The finding is limited to the reviewed distribution and recursion.

### Absence scope

- Surfaces inspected: Project init, guard policy template, existing-configuration audit, protected branches, human merge and plan approval.
- Plausible first-party paths checked: A running identity or ultimate-policy issue routed back through a binding policy-change channel, including audit drift handling in adopted projects.
- Why no material first-party path remains: Initial setup captures the adopter's permissions. Existing-config audit reports drift, and normal feature/fix execution applies current project policy. These surfaces expose no closed adjudication path for an ultimate policy dispute of the running harness.

## Recursion

Worktree and role separation supplies bounded contribution scopes. The task roles do not evidence separate viable organizations that recreate the metasystem.

## Variety and escalation

Guardrails and configured gates address tool and evidence variety. Blocking findings and repeatedly failing gates stop publication and can be returned for corrective work or owner attention.

## Evidence gaps

The review closure is evidenced by the packaged role and workflow. No Claude Code session, target repository mutation or user approval was exercised during this assessment.
