---
harness_id: design-harness
project_name: Design Harness
repository: https://github.com/aneettadvs/design-harness
review_ref: b2fb880cc53e36a15493a1e1a097851be86b01f5
reviewed_at: 2026-12-09
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: A
autonomy_s3: —
autonomy_s3_star: —
autonomy_s4: P
autonomy_s5: P
---
# Design Harness

## Review boundary

- System in focus: Installed first-party design harness workflow and adapters, not the host model platform.
- Purpose and identity: Evidence-based critique and rule-constrained design repair for one project.
- Relevant environment: Product users, owner feedback, screenshots, code, tokens, Figma and optional research.
- Standard-distribution boundary: Shipped AGENTS instructions, role files, workflows, project rule templates, checks and adapters.
- Credited operating / distribution surfaces: Installed Claude Code subagent mode and generic sequential role-pass mode; user-approved setup and rule growth.
- Adjacent first-party surfaces excluded from ownership: Example project, template evals and generic host runtime capabilities not invoked by workflows.
- First-party operating / deployment modes considered: Configured agent tool, optional subagents, auto-fix and interactive rule growth; scheduled template proposes only.
- Recursion level: One installed project design workflow, including repeated engagements.
- Reviewed revision: b2fb880cc53e36a15493a1e1a097851be86b01f5
- Observation date: 2026-12-09
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

File-based harness installs roles, rules, workflow prompts, checks and host adapters. Claude adapter provides separate specialist subagents; otherwise the same roles run as passes. Critique produces a trace, makers build previews, and reviewers verify. Rules are maintained via PENDING, FINDINGS and human approval. Evidence: [AGENTS.md](https://github.com/aneettadvs/design-harness/blob/b2fb880cc53e36a15493a1e1a097851be86b01f5/AGENTS.md), [adapters/claude-code/README.md](https://github.com/aneettadvs/design-harness/blob/b2fb880cc53e36a15493a1e1a097851be86b01f5/adapters/claude-code/README.md).

## Operational model

Owner supplies project context and a design input; agent applies active rules and generates/revises options. Separate subagents can perform specialist judgments, while the lead reconciles conflicts. Persistent trace feedback drives proposals for subsequent operation.

## S1 — Operations

- State: A
- Function: Critique and repair design artifacts against project goals.
- Disturbance / variety regulated: Different inputs, design issues, rule gaps and failed fix variants.
- Decisive decision or feedback right: Select findings, fix options, revisions and outputs based on evidence.
- Decision owner: Model in configured design agent, specialist reviewer and maker roles.
- Supporting / enforcement mechanisms: Project rules, fact sheet, contrast checker, adapters and traces.
- Closure path: Critique extracts facts, specialists produce findings, makers generate/render variants, reviewers return failures for retry, accepted variant applied or presented.
- Why this is / is not agent-owned: Model exercises design and evidence judgments; rules constrain rather than select every outcome.
- Evidence: [AGENTS.md](https://github.com/aneettadvs/design-harness/blob/b2fb880cc53e36a15493a1e1a097851be86b01f5/AGENTS.md); [workflows/critique.md](https://github.com/aneettadvs/design-harness/blob/b2fb880cc53e36a15493a1e1a097851be86b01f5/workflows/critique.md); [workflows/fix.md](https://github.com/aneettadvs/design-harness/blob/b2fb880cc53e36a15493a1e1a097851be86b01f5/workflows/fix.md); [adapters/claude-code/README.md](https://github.com/aneettadvs/design-harness/blob/b2fb880cc53e36a15493a1e1a097851be86b01f5/adapters/claude-code/README.md)
- Basis: structural
- Confidence: medium
- Caveats: Shipped instructions and configured adapter; no live deployment was executed.
- Boundary reachability: Installed Claude adapter and generic role-pass workflow explicitly invoke these roles; configured external agent supplies inference/tools.

## S2 — Coordination

- State: A
- Function: Resolve incompatible judgments and interacting design changes across specialized work.
- Disturbance / variety regulated: Opposing findings such as concision versus explanation; fixes introducing conflicts.
- Decisive decision or feedback right: Lead agent interprets priority order and settles conflicts; maker handoff resolves coupled changes.
- Decision owner: Lead reviewer and maker roles in the installed workflow.
- Supporting / enforcement mechanisms: Rubric PRI rules, shared fact sheet, ranked critique, version verdict merge.
- Closure path: Lead merges findings, settles oppositions and passes resolved critique to makers; interacting fixes are rechecked and failed variants returned.
- Why this is / is not agent-owned: Distinct specialist outputs are reconciled by agent judgment under human-authored priorities.
- Evidence: [roles/lead-reviewer.md](https://github.com/aneettadvs/design-harness/blob/b2fb880cc53e36a15493a1e1a097851be86b01f5/roles/lead-reviewer.md); [workflows/critique.md](https://github.com/aneettadvs/design-harness/blob/b2fb880cc53e36a15493a1e1a097851be86b01f5/workflows/critique.md); [workflows/fix.md](https://github.com/aneettadvs/design-harness/blob/b2fb880cc53e36a15493a1e1a097851be86b01f5/workflows/fix.md)
- Basis: structural
- Confidence: medium
- Caveats: Shipped instructions and configured adapter; no live deployment was executed.
- Boundary reachability: Claude Code adapter installs distinct specialists; critique explicitly launches parallel reviewer subagents and lead merge.
- Distinct S1 units: UX, UI, accessibility and copy review agents in subagent mode; makers produce specialized changes.
- Inter-S1 disturbance: Contradictory findings and interacting fixes on one screen.
- Attenuating coordination relation: Lead applies priority rubric to incompatible findings and records conflict; makers hand off dependent work.
- Feedback into subsequent S1 behaviour: Merged findings constrain fix generation; failed interactions return to makers for revised variants.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: Explicit opposing recommendations and conflict resolution change downstream work, not only message dispatch.

## S3 — Inside-and-now control

- State: —
- Function: No distinct whole-harness current resource/commitment regulation evidenced.
- Disturbance / variety regulated: Per-critique findings, version count and retry limits.
- Decisive decision or feedback right: No discretionary whole-harness resource or operational commitment decision.
- Decision owner: Human config defines limits; lead ranks local findings.
- Supporting / enforcement mechanisms: Config caps and automatic fix scope.
- Closure path: Limits bound local workflow, not a whole-harness commitment allocation loop.
- Why this is / is not agent-owned: Ranking the output and executing local workflow do not alone establish S3.
- Evidence: [harness/config.yml](https://github.com/aneettadvs/design-harness/blob/b2fb880cc53e36a15493a1e1a097851be86b01f5/harness/config.yml); [roles/lead-reviewer.md](https://github.com/aneettadvs/design-harness/blob/b2fb880cc53e36a15493a1e1a097851be86b01f5/roles/lead-reviewer.md); [workflows/fix.md](https://github.com/aneettadvs/design-harness/blob/b2fb880cc53e36a15493a1e1a097851be86b01f5/workflows/fix.md); [AGENTS.md](https://github.com/aneettadvs/design-harness/blob/b2fb880cc53e36a15493a1e1a097851be86b01f5/AGENTS.md)
- Basis: structural
- Confidence: medium
- Caveats: Shipped instructions and configured adapter; no live deployment was executed.

### Absence scope

- Surfaces inspected: Config, lead reviewer, fix and session instructions.
- Plausible first-party paths checked: Finding ranking, retry limits, automatic application, human variant choice.
- Why no material first-party path remains: No cross-engagement resource/commitment regulation or parent-mode whole-system current-control loop is shipped.

## S3* — Complementary audit

- State: —
- Function: No separate complementary audit loop beyond routine operational review and rule maintenance evidenced.
- Disturbance / variety regulated: False design claims and rule drift.
- Decisive decision or feedback right: Ordinary reviewer verification and health checking; no distinct audit authority over operational reporting.
- Decision owner: Specialist reviewers and rule checker.
- Supporting / enforcement mechanisms: Rendered variants, measurements, traces, rule ID checks.
- Closure path: Normal fix verification rejects variants; rule checks suggest changes.
- Why this is / is not agent-owned: Maker/reviewer separation supports routine QA, but no additional sporadic operational audit path beyond it is established.
- Evidence: [workflows/fix.md](https://github.com/aneettadvs/design-harness/blob/b2fb880cc53e36a15493a1e1a097851be86b01f5/workflows/fix.md); [workflows/check-rules.md](https://github.com/aneettadvs/design-harness/blob/b2fb880cc53e36a15493a1e1a097851be86b01f5/workflows/check-rules.md); [harness/review.md](https://github.com/aneettadvs/design-harness/blob/b2fb880cc53e36a15493a1e1a097851be86b01f5/harness/review.md); [checks/README.md](https://github.com/aneettadvs/design-harness/blob/b2fb880cc53e36a15493a1e1a097851be86b01f5/checks/README.md); [evals/README.md](https://github.com/aneettadvs/design-harness/blob/b2fb880cc53e36a15493a1e1a097851be86b01f5/evals/README.md)
- Basis: structural
- Confidence: medium
- Caveats: Shipped instructions and configured adapter; no live deployment was executed.

### Absence scope

- Surfaces inspected: Critique and fix verification, rule health checks, measurement scripts, eval descriptions.
- Plausible first-party paths checked: Independent role separation, raw rendering and on-demand rule checking.
- Why no material first-party path remains: Rendered review is the ordinary acceptance path; rule health checks examine rule files rather than independently sampling operational claims; template evals do not establish another shipped audit loop.

## S4 — Outside-and-then intelligence

- State: P
- Function: Adapt future design behavior to recurrent external user corrections, preferences and research gaps.
- Disturbance / variety regulated: Repeated user disagreements, version choices, correction and missing capability.
- Decisive decision or feedback right: Authorize a new/changed rule or design-system capability.
- Decision owner: Human project owner; agent identifies patterns and generates proposals.
- Supporting / enforcement mechanisms: Traces, repeat threshold, PENDING, grow-rules, add-rule and consolidated rule references.
- Closure path: User feedback is recorded, agent groups recurrent patterns and drafts future rules, person approves/edits/skips; accepted changes are written and read on subsequent tasks.
- Why this is / is not agent-owned: Agent drafts options but cannot change active rules without approval.
- Evidence: [workflows/grow-rules.md](https://github.com/aneettadvs/design-harness/blob/b2fb880cc53e36a15493a1e1a097851be86b01f5/workflows/grow-rules.md); [workflows/add-rule.md](https://github.com/aneettadvs/design-harness/blob/b2fb880cc53e36a15493a1e1a097851be86b01f5/workflows/add-rule.md); [AGENTS.md](https://github.com/aneettadvs/design-harness/blob/b2fb880cc53e36a15493a1e1a097851be86b01f5/AGENTS.md); [roles/researcher.md](https://github.com/aneettadvs/design-harness/blob/b2fb880cc53e36a15493a1e1a097851be86b01f5/roles/researcher.md)
- Basis: structural
- Confidence: medium
- Caveats: Shipped instructions and configured adapter; no live deployment was executed.
- Boundary reachability: Default workflows record trace feedback, propose changes, and require human approval before saving active rules.
- External distinction: Human corrections, rejected findings, preferred variants and research-derived user needs.
- Future / prospective distinction: Recurring gaps motivate future reusable rules rather than only repairing the current screen.
- Adaptation option generated: New, revised or retired rule, input change, new token/component or priority rule.
- Path back into current capability / S3: Approved changes update every active rule occurrence; subsequent agents reload config and rules. No independent S3 mapping is implied.

## S5 — Policy and identity

- State: P
- Function: Set and resolve ultimate project design principles and risk priorities governing the harness.
- Disturbance / variety regulated: Conflicting design priorities, non-negotiable product risks and principle changes.
- Decisive decision or feedback right: Approve or alter governing priorities and active principles, including conflict resolution policy.
- Decision owner: Human project owner.
- Supporting / enforcement mechanisms: PRODUCT, principles, rubric PRI, draft approval, add-rule and explicit prohibition on unapproved rule changes.
- Closure path: Draft conflicting choices and priority proposals reach person; approved rule/priority is saved consistently and governs later reviewer conflict decisions.
- Why this is / is not agent-owned: Only person authorizes active governing principles; agents propose and apply them.
- Evidence: [install/review-drafts.md](https://github.com/aneettadvs/design-harness/blob/b2fb880cc53e36a15493a1e1a097851be86b01f5/install/review-drafts.md); [workflows/add-rule.md](https://github.com/aneettadvs/design-harness/blob/b2fb880cc53e36a15493a1e1a097851be86b01f5/workflows/add-rule.md); [workflows/grow-rules.md](https://github.com/aneettadvs/design-harness/blob/b2fb880cc53e36a15493a1e1a097851be86b01f5/workflows/grow-rules.md); [roles/lead-reviewer.md](https://github.com/aneettadvs/design-harness/blob/b2fb880cc53e36a15493a1e1a097851be86b01f5/roles/lead-reviewer.md); [AGENTS.md](https://github.com/aneettadvs/design-harness/blob/b2fb880cc53e36a15493a1e1a097851be86b01f5/AGENTS.md)
- Basis: structural
- Confidence: medium
- Caveats: Shipped instructions and configured adapter; no live deployment was executed.
- Boundary reachability: Setup draft review and later add-rule workflow cover principles and PRI changes; lead applies the saved priorities.
- Identity / ultimate-policy issue: Project-level design principles, critical risks and priority ordering when design requirements conflict (not every ordinary rule).
- Ultimate authority in each claimed mode: Human project owner for active principle/priority changes; no autonomous mode.
- Return-to-operation path: Approval removes DRAFT or saves approved priority/rule; later critique loads active rules and applies PRI ordering.

## Recursion

Specialists are operational units in the multi-agent adapter, but no full independent viable recursion is evidenced. Sequential role passes are not distinct simultaneous agents.

## Variety and escalation

Rule conflicts are resolved by documented priorities; absent rules and missing inputs become gaps; repeated gaps reach owner approval rather than changing rules unilaterally.

## Evidence gaps

Static source assessment of distributed prompts and checks; host setup, real agent execution, outcome reliability and external research quality were not independently tested.

