---
harness_id: formwork
project_name: Formwork
repository: https://github.com/makariim/formwork
review_ref: 11cf438ccad29a5f4f64e575552bcec3dd34e61f
reviewed_at: 2026-12-02
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: C
autonomy_s3: C(P)
autonomy_s3_star: C
autonomy_s4: P
autonomy_s5: P
---

# Formwork

## Review boundary

- System in focus: One project running the installed Formwork kit on Claude Code, including its optional parallel operations pack.
- Purpose and identity: Bounded agent project delivery under human-owned direction.
- Relevant environment: Project files, task requirements, available models and external skills, human operator.
- Standard-distribution boundary: Generated agent roles, workflow instructions, project records, CLI checks and hooks; external model execution is a host dependency.
- Credited operating / distribution surfaces: Claude Code generated roles and adapter, director/lead/worker method, operations pack, skill and role installation, guards and checks.
- Adjacent first-party surfaces excluded from ownership: Kit maintainer governance, dogfood history, routing evaluation and release machinery.
- First-party operating / deployment modes considered: Installed Claude Code project, split briefs and parallel lanes, operator-controlled project.
- Recursion level: One project; no nested viable organization assumed.
- Reviewed revision: 11cf438ccad29a5f4f64e575552bcec3dd34e61f
- Observation date: 2026-12-02
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Formwork installs bounded role definitions and hook guards into an external coding agent, with durable briefs, reports and standing state. The human starts the next brief. The supplied kit is not a standalone inference engine. [FORMWORK.md L7-L30](https://github.com/makariim/formwork/blob/11cf438ccad29a5f4f64e575552bcec3dd34e61f/FORMWORK.md#L7-L30); [formwork/adapters/claude-code/README.md L6-L41](https://github.com/makariim/formwork/blob/11cf438ccad29a5f4f64e575552bcec3dd34e61f/formwork/adapters/claude-code/README.md#L6-L41).

## Operational model

Working sessions deliver a brief; specialist agents edit and test within role boundaries. The lead can spawn specialists, collect results and return corrections. The director maintains project-level state and the human owns direction.

## S1 — Operations

- State: A
- Function: Deliver bounded project work through coding and testing.
- Disturbance / variety regulated: Variable implementation requirements and test failures.
- Decisive decision or feedback right: Choose implementation actions within the accepted brief.
- Decision owner: Runtime worker agent.
- Supporting / enforcement mechanisms: Generated backend role with read/write/run tools, brief/report protocol and aggregate checks.
- Closure path: Agent performs work, checks outcome, records report and stops; another brief requires human initiation.
- Boundary reachability: Installed Claude Code role has actual working tool grants.
- Why this is / is not agent-owned: Worker selects the actions within the brief rather than merely invoking a fixed script.
- Evidence: [.claude/agents/backend.md L1-L28](https://github.com/makariim/formwork/blob/11cf438ccad29a5f4f64e575552bcec3dd34e61f/.claude/agents/backend.md#L1-L28); [formwork/loop.md L3-L36](https://github.com/makariim/formwork/blob/11cf438ccad29a5f4f64e575552bcec3dd34e61f/formwork/loop.md#L3-L36); [formwork/threads.md L20-L38](https://github.com/makariim/formwork/blob/11cf438ccad29a5f4f64e575552bcec3dd34e61f/formwork/threads.md#L20-L38).
- Basis: structural
- Confidence: High
- Caveats: Host runtime supplies model loop; human initiates briefs, no live execution performed.

## S2 — Coordination

- State: C
- Function: Attenuate overlapping edits, dependency races and shared build interference.
- Disturbance / variety regulated: Concurrent specialist sessions can edit one file or corrupt a shared build.
- Decisive decision or feedback right: Allocate disjoint files, order dependent work and return conflicting pieces.
- Decision owner: Composed lead/controller following the supplied method; not an independently established autonomous scheduler.
- Supporting / enforcement mechanisms: Worker briefs, frozen shared contract with owner, status and touched-outside-files reports.
- Closure path: Lead returns wrong pieces to their owners, stops unresolved overlap, and sequences dependent work before subsequent execution.
- Boundary reachability: Generated lead includes spawn; parallel method and template are shipped.
- Why this is / is not agent-owned: A concrete constructor path exists; no independent runtime coordination loop is demonstrated.
- Evidence: [formwork/roles/method/lead.md L141-L170](https://github.com/makariim/formwork/blob/11cf438ccad29a5f4f64e575552bcec3dd34e61f/formwork/roles/method/lead.md#L141-L170); [formwork/roles/method/lead.md L204-L235](https://github.com/makariim/formwork/blob/11cf438ccad29a5f4f64e575552bcec3dd34e61f/formwork/roles/method/lead.md#L204-L235); [formwork/operations/README.md L148-L161](https://github.com/makariim/formwork/blob/11cf438ccad29a5f4f64e575552bcec3dd34e61f/formwork/operations/README.md#L148-L161); [formwork/operations/parallel.md L20-L44](https://github.com/makariim/formwork/blob/11cf438ccad29a5f4f64e575552bcec3dd34e61f/formwork/operations/parallel.md#L20-L44).
- Basis: explicit
- Confidence: Medium
- Caveats: Parallel guidance explicitly is not mechanically enforced.
- Distinct S1 units: Specialist worker sessions on separate briefs.
- Inter-S1 disturbance: Overlapping file writes, incompatible shared contracts and dependence on incomplete outputs.
- Attenuating coordination relation: Disjoint file allocations, shared contract owner and ordering of dependent pieces.
- Feedback into subsequent S1 behaviour: Reported overlap or faulty piece returns to owner or stops dispatch.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The method explicitly targets shared-file interference and changes assignments or order to avoid it.

## S3 — Current control

- State: C(P)
- Function: Regulate current project commitments, resource use and intervention across lanes.
- Disturbance / variety regulated: Stalled workers, defective routes and exhausted iteration or spending budgets.
- Decisive decision or feedback right: Hold routes, order remeasurement or decide whether to fund or continue a stage.
- Decision owner: Director/controller for within-direction rulings; human for next-stage commitment and spending.
- Supporting / enforcement mechanisms: Standing state, worker reports, evidence-linked decision log, optional brief gates and budget caps.
- Closure path: Director holds a route or orders new work through a brief; human authorizes the stage or withholds it; working sessions implement the resulting commitment.
- Boundary reachability: Director and operations pack shipped; brief and report workflow is installed.
- Why this is / is not agent-owned: Director's discretionary rulings have a concrete composition path but the kit does not establish independent execution of that control loop. Human explicitly owns funding and stage continuation.
- Evidence: [formwork/operations/README.md L85-L101](https://github.com/makariim/formwork/blob/11cf438ccad29a5f4f64e575552bcec3dd34e61f/formwork/operations/README.md#L85-L101); [formwork/operations/README.md L105-L122](https://github.com/makariim/formwork/blob/11cf438ccad29a5f4f64e575552bcec3dd34e61f/formwork/operations/README.md#L105-L122); [formwork/operations/README.md L165-L178](https://github.com/makariim/formwork/blob/11cf438ccad29a5f4f64e575552bcec3dd34e61f/formwork/operations/README.md#L165-L178); [formwork/roles/method/director.md L241-L264](https://github.com/makariim/formwork/blob/11cf438ccad29a5f4f64e575552bcec3dd34e61f/formwork/roles/method/director.md#L241-L264).
- Basis: explicit
- Confidence: Medium
- Caveats: Operations pack is optional and its worker-monitoring guidance is not enforced by code.
- Whole-system current view: Standing brief, reports, lane outputs and numbered rulings.
- Current-control decision scope: Route holds, remeasurement, shared effort and stage funding, not ultimate project direction.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`C`) | Composed director/controller | Lane evidence or repeated failure | Ruling changes lane work and the next brief | [formwork/operations/README.md L165-L178](https://github.com/makariim/formwork/blob/11cf438ccad29a5f4f64e575552bcec3dd34e61f/formwork/operations/README.md#L165-L178) |
| Parent (`P`) | Human operator | Stage funding or project continuation decision | Funds or withholds stage; next accepted brief changes work | [formwork/operations/README.md L105-L122](https://github.com/makariim/formwork/blob/11cf438ccad29a5f4f64e575552bcec3dd34e61f/formwork/operations/README.md#L105-L122); [formwork/loop.md L3-L36](https://github.com/makariim/formwork/blob/11cf438ccad29a5f4f64e575552bcec3dd34e61f/formwork/loop.md#L3-L36) |

## S3* — Complementary audit

- State: C
- Function: Independently challenge evidence about the delivered artifact and its integrity.
- Disturbance / variety regulated: Builder self-grading, unverified findings and falsely reported success.
- Decisive decision or feedback right: Form independent findings and refute or retain serious ones against direct evidence.
- Decision owner: Separate reviewer and verifier roles in the composed review method.
- Supporting / enforcement mechanisms: Generated read-only reviewer, release checklist and evidence-specific review/refutation procedure.
- Closure path: Lead merges findings by evidence, sends serious findings to a different verifier and reports remaining defects; the release procedure holds failed rows and routes work back for correction.
- Boundary reachability: Reviewer and lead roles are shipped; independent recheck is an optional operating method.
- Why this is / is not agent-owned: Complementary access and feedback are explicit, but the kit does not establish automatic invocation or autonomous corrective closure.
- Evidence: [.claude/agents/reviewer.md L1-L24](https://github.com/makariim/formwork/blob/11cf438ccad29a5f4f64e575552bcec3dd34e61f/.claude/agents/reviewer.md#L1-L24); [formwork/roles/method/reviewer.md L24-L38](https://github.com/makariim/formwork/blob/11cf438ccad29a5f4f64e575552bcec3dd34e61f/formwork/roles/method/reviewer.md#L24-L38); [formwork/roles/method/lead.md L239-L260](https://github.com/makariim/formwork/blob/11cf438ccad29a5f4f64e575552bcec3dd34e61f/formwork/roles/method/lead.md#L239-L260); [formwork/operations/README.md L182-L203](https://github.com/makariim/formwork/blob/11cf438ccad29a5f4f64e575552bcec3dd34e61f/formwork/operations/README.md#L182-L203).
- Basis: explicit
- Confidence: Medium
- Caveats: Aggregate checks alone are not credited as independent audit.
- Claim being audited: Delivered changes and readiness to release.
- Ordinary reporting path: Worker report and aggregate check.
- Complementary access path: Independent reader opens changed and neighboring files; non-builder checks fresh release.
- Independence boundary: Reviewer cannot edit; serious findings go to a different verifier.
- Who acts on findings: Lead consolidates and returns unresolved work, with human retaining release authority.

## S4 — Adaptation

- State: P
- Function: Change future operational capability in response to external skill availability or capability gaps.
- Disturbance / variety regulated: New upstream skill versions, missing specialist knowledge and future work requiring new roles.
- Decisive decision or feedback right: Accept or reject an external skill update or new role, including its scope and tools.
- Decision owner: Human operator; director proposes new roles and working session installs approved changes.
- Supporting / enforcement mechanisms: Upstream commit and licence records, skill-provenance check, role generator and generated-current check.
- Closure path: Operator selects upstream change or accepts role brief; installation regenerates runtime role definitions and checks them, making capability available for later work.
- Boundary reachability: Skill binding on Claude Code and role generation are first-party kit operations.
- Why this is / is not agent-owned: Same-ref re-review (2026-12-02, [Index #3733](https://github.com/opensiro/vsm-harness-index/issues/3733)) retains P. The project-role constructor exposes general role ownership and tools, and the skill recipe exposes an S4-specific parent selection/install path. Neither exposes a distinct supported autonomous adaptation decision owner. A developer could compose a project role to compare vetted candidate revisions and recommend retain/update; the core rules permit reversible choices but reserve consequential decisions that determine later work. The native brief forbids undecided decisions, the director stops for the human's decision, and the report requires human acceptance before closure. A role choosing a reversible staging option is not yet a binding S4 commitment; later skill binding after a human-selected update demonstrates P, not C. A custom role plus a new delegation policy could be hypothesized, but is not evidence that the first-party boundary already supports that autonomous mode.
- Evidence: [formwork/bring-a-skill.md L10-L36](https://github.com/makariim/formwork/blob/11cf438ccad29a5f4f64e575552bcec3dd34e61f/formwork/bring-a-skill.md#L10-L36); [formwork/bring-a-skill.md L63-L111](https://github.com/makariim/formwork/blob/11cf438ccad29a5f4f64e575552bcec3dd34e61f/formwork/bring-a-skill.md#L63-L111); [formwork/roles/HOW-TO-ADD-A-ROLE.md L5-L26](https://github.com/makariim/formwork/blob/11cf438ccad29a5f4f64e575552bcec3dd34e61f/formwork/roles/HOW-TO-ADD-A-ROLE.md#L5-L26); [formwork/roles/method/director.md L108-L117](https://github.com/makariim/formwork/blob/11cf438ccad29a5f4f64e575552bcec3dd34e61f/formwork/roles/method/director.md#L108-L117).
- Additional same-ref evidence: [Core decision rule](https://github.com/makariim/formwork/blob/11cf438ccad29a5f4f64e575552bcec3dd34e61f/formwork/rules/core.md#L29-L44); [project brief authority](https://github.com/makariim/formwork/blob/11cf438ccad29a5f4f64e575552bcec3dd34e61f/formwork/templates/brief.md#L74-L88); [human report acceptance](https://github.com/makariim/formwork/blob/11cf438ccad29a5f4f64e575552bcec3dd34e61f/formwork/templates/report.md#L47-L67); [director decision boundary](https://github.com/makariim/formwork/blob/11cf438ccad29a5f4f64e575552bcec3dd34e61f/formwork/roles/method/director.md#L16-L28); [project role template](https://github.com/makariim/formwork/blob/11cf438ccad29a5f4f64e575552bcec3dd34e61f/formwork/roles/TEMPLATE.md#L1-L31); [skill provenance checker scope](https://github.com/makariim/formwork/blob/11cf438ccad29a5f4f64e575552bcec3dd34e61f/formwork/check/checks/skill-provenance#L6-L26); [current-control rulings versus direction](https://github.com/makariim/formwork/blob/11cf438ccad29a5f4f64e575552bcec3dd34e61f/formwork/operations/README.md#L165-L178); [human-started loop](https://github.com/makariim/formwork/blob/11cf438ccad29a5f4f64e575552bcec3dd34e61f/formwork/loop.md#L3-L36).
- Basis: explicit
- Confidence: Medium
- Caveats: No automatic external skill catalogue or fetcher; product research and maintainer dogfood are not credited. Static native-composition counterfactual only: keep current role generator, checks, brief and report machinery but remove the hypothesized adaptation selector; the supported human choice and installation path still works. Removing the human's decisive update choice instead leaves no source-established lawful substitute. A positive C(P) witness would need a first-party supported project-role/brief configuration in which an agent can make and effect either update or retain under predelegated scope, with a returned capability/S3 disposition and no human per-revision selection. Generic role composition and local hash checks are insufficient; no prototype or live Claude Code test performed.
- External distinction: New external skill revisions and capability needs not met by existing roles.
- Future / prospective distinction: New capability serves later briefs rather than correcting the current artifact.
- Adaptation option generated: Director drafts new role; operator evaluates candidate upstream skill or revision.
- Path back into current capability / S3: Approved role and skill are bound by generation and checked before subsequent dispatch.

## S5 — Policy and identity

- State: P
- Function: Decide the project's ultimate direction and the kit's governing authority boundaries.
- Disturbance / variety regulated: Proposed work or policy changes can conflict with accepted project direction and protection requirements.
- Decisive decision or feedback right: Accept a change of direction or alter governing rules and permitted agent actions.
- Decision owner: Human project operator.
- Supporting / enforcement mechanisms: Decision records, standing brief, protected configuration, rule and hook checks.
- Closure path: Human writes or accepts the decision; director updates standing state and briefs; human-controlled policy settings affect later checks and agent actions.
- Boundary reachability: Direction decisions, configuration and policy checks are shipped for installed projects.
- Why this is / is not agent-owned: Director may recommend but cannot author accepted decisions; protection settings are reserved to the person.
- Evidence: [formwork/roles/method/director.md L184-L218](https://github.com/makariim/formwork/blob/11cf438ccad29a5f4f64e575552bcec3dd34e61f/formwork/roles/method/director.md#L184-L218); [formwork/operations/README.md L165-L178](https://github.com/makariim/formwork/blob/11cf438ccad29a5f4f64e575552bcec3dd34e61f/formwork/operations/README.md#L165-L178); [FORMWORK.md L114-L149](https://github.com/makariim/formwork/blob/11cf438ccad29a5f4f64e575552bcec3dd34e61f/FORMWORK.md#L114-L149); [formwork/guard/protected-files L14-L37](https://github.com/makariim/formwork/blob/11cf438ccad29a5f4f64e575552bcec3dd34e61f/formwork/guard/protected-files#L14-L37).
- Basis: explicit
- Confidence: Medium
- Caveats: This is project policy, not repository maintainer governance; guards explicitly are not security locks.
- Identity / ultimate-policy issue: Who determines project direction and can change the governing rules.
- Ultimate authority in each claimed mode: Human operator; no agent-owned ultimate decision mode.
- Return-to-operation path: Accepted direction becomes standing state and later briefs; policy edits alter guard behaviour.

## Recursion

Specialist sessions and the director/lead split are not evidence of nested viable systems.

## Variety and escalation

Repeated failure, unresolved overlapping work, missing reviewer and red checks have explicit stop or escalation paths. The turn-end guard has a bounded refusal budget and then informs the person.

## Evidence gaps

Static source and distribution review only. No live Claude Code runs or upstream test execution; no independent autonomous control loop inferred from role instructions. Other runtime adapters are not credited with equivalent enforcement. Same-ref source re-review retains the six-function vector; no independently executed secondary assessment or native integration test is claimed.

