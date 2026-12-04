---
harness_id: rheech-harness
project_name: Rheech Harness
repository: https://github.com/rheech22/harness
review_ref: 6d550f00bc0283c67783fb4f15f4297503f0b24d
reviewed_at: 2026-12-04
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: A
autonomy_s3: A(P)
autonomy_s3_star: A
autonomy_s4: —
autonomy_s5: —
---

# Rheech Harness

## Review boundary

- System in focus: Installed first-party coding and document-review skill harness.
- Purpose and identity: Evidence-backed code and documentation review and correction through supported coding agents.
- Relevant environment: User, target repository, source and tests, agent runtimes.
- Standard-distribution boundary: Shipped instructions, common skills and adapter integration; external agent runtime supplies execution substrate.
- Credited operating / distribution surfaces: Common profile, generated code-review and docs-review-loop skills, corresponding source workflows, Claude adapter.
- Adjacent first-party surfaces excluded from ownership: Harness maintenance, installation administration and CI; externally sourced skills are separately authored.
- First-party operating / deployment modes considered: Installed Claude Code with subagents, sequential fallback, user-driven review and configured runner workflow.
- Recursion level: One target review group or review cycle, not maintainers or fleet.
- Reviewed revision: 6d550f00bc0283c67783fb4f15f4297503f0b24d
- Observation date: 2026-12-04
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The manifest defines a common skill profile and external imports; generated skill bundles carry source workflows into supported agents through adapters. The harness is procedural rather than a native model loop. [harness.json](https://github.com/rheech22/harness/blob/6d550f00bc0283c67783fb4f15f4297503f0b24d/harness.json); [src/adapters/claude/README.md](https://github.com/rheech22/harness/blob/6d550f00bc0283c67783fb4f15f4297503f0b24d/src/adapters/claude/README.md); [dist/skills/docs-review-loop/SKILL.md](https://github.com/rheech22/harness/blob/6d550f00bc0283c67783fb4f15f4297503f0b24d/dist/skills/docs-review-loop/SKILL.md); [dist/skills/code-review/SKILL.md](https://github.com/rheech22/harness/blob/6d550f00bc0283c67783fb4f15f4297503f0b24d/dist/skills/code-review/SKILL.md).

## Operational model

Review workers inspect source and return findings; the central reviewer adjudicates findings and the document coordinator claims queue items, edits and validates, while fresh reviewers challenge final artifacts. The skill supplies procedure; Claude Code supplies the model/tool/subagent substrate. The user retains scope and exceptional authorization. [src/docs/common/code-review.md](https://github.com/rheech22/harness/blob/6d550f00bc0283c67783fb4f15f4297503f0b24d/src/docs/common/code-review.md#L89-L108); [src/docs/common/document-review-workflow.md](https://github.com/rheech22/harness/blob/6d550f00bc0283c67783fb4f15f4297503f0b24d/src/docs/common/document-review-workflow.md).

## S1 — Operations

- State: A
- Function: Inspect and correct documents; inspect code and produce validated findings.
- Disturbance / variety regulated: Uncertain source facts, inconsistent claims and test evidence.
- Decisive decision or feedback right: Choose checks, findings, edits and corrections within requested scope.
- Decision owner: Installed agent following first-party skill.
- Supporting / enforcement mechanisms: Source/tool access, generated skill bundle and verification commands.
- Closure path: Agent investigates, acts, validates and reports evidence or blockers.
- Boundary reachability: Common profile distributes agent instructions through documented adapter.
- Why this is / is not agent-owned: Agent decides substantive findings and actions; user task selection does not replace judgment.
- Evidence: [harness.json](https://github.com/rheech22/harness/blob/6d550f00bc0283c67783fb4f15f4297503f0b24d/harness.json); [dist/skills/docs-review-loop/SKILL.md](https://github.com/rheech22/harness/blob/6d550f00bc0283c67783fb4f15f4297503f0b24d/dist/skills/docs-review-loop/SKILL.md); [src/docs/common/document-review-workflow.md](https://github.com/rheech22/harness/blob/6d550f00bc0283c67783fb4f15f4297503f0b24d/src/docs/common/document-review-workflow.md); [src/docs/common/code-review.md](https://github.com/rheech22/harness/blob/6d550f00bc0283c67783fb4f15f4297503f0b24d/src/docs/common/code-review.md#L89-L108); [src/adapters/claude/README.md](https://github.com/rheech22/harness/blob/6d550f00bc0283c67783fb4f15f4297503f0b24d/src/adapters/claude/README.md)
- Basis: structural
- Confidence: high
- Caveats: Runtime/subagent availability required for corresponding mode; no live run.



## S2 — Coordination

- State: A
- Function: Regulate contradictory or dependent findings across review workers.
- Disturbance / variety regulated: Incompatible recommendations, conflicting facts and dependencies among axes.
- Decisive decision or feedback right: Central reviewer chooses reconciliation or targeted follow-up after comparing evidence.
- Decision owner: Agent central reviewer.
- Supporting / enforcement mechanisms: Frozen SHA/worktree identifiers, separate read-only axes, single writer and finding contract.
- Closure path: Conflicting findings checked against execution paths and counterexamples; predecessor evidence passed to dependent axis; incompatible recommendations withheld.
- Boundary reachability: Code-review skill distributed in common profile specifies independent subagents when available.
- Why this is / is not agent-owned: Central agent interprets actual conflict and selects resolution or escalation.
- Evidence: [src/docs/common/code-review.md](https://github.com/rheech22/harness/blob/6d550f00bc0283c67783fb4f15f4297503f0b24d/src/docs/common/code-review.md#L89-L108); [dist/skills/code-review/SKILL.md](https://github.com/rheech22/harness/blob/6d550f00bc0283c67783fb4f15f4297503f0b24d/dist/skills/code-review/SKILL.md); [src/docs/common/document-review-workflow.md](https://github.com/rheech22/harness/blob/6d550f00bc0283c67783fb4f15f4297503f0b24d/src/docs/common/document-review-workflow.md#L113-L145)
- Basis: structural
- Confidence: medium
- Caveats: Multi-worker mode only, not sequential fallback.
- Distinct S1 units: Independently tasked read-only reviewers producing evidence for assigned review axes.
- Inter-S1 disturbance: Conflicting facts and incompatible remedies; dependent review can rely on unsettled upstream conclusions.
- Attenuating coordination relation: Central evidence adjudication and selective cross-axis follow-up.
- Feedback into subsequent S1 behaviour: Predecessor evidence and changed questions passed to affected reviewers for re-check.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: Conflict-specific procedure resolves incompatible judgments and changes next affected review operation.


## S3 — Inside-and-now control

- State: A(P)
- Function: Regulate current review-cycle commitments and correction workload.
- Disturbance / variety regulated: Incomplete claims, scope expansion, blocked work and inconsistent closure evidence.
- Decisive decision or feedback right: Select priority and claim eligible work; invalidate completion, re-run review or withhold terminal state; parent decides exceptional scope and stale claims.
- Decision owner: Coordinator agent in normal cycle; user for explicit parent interventions.
- Supporting / enforcement mechanisms: Queue statuses, review grades, batch caps, verification commands and reports.
- Closure path: Coordinator advances or returns items by evidence, expands invalidated scope and rechecks; user resume/release or increase-scope choice changes subsequent selection.
- Boundary reachability: First-party docs-review-loop and default profile explicitly expose these paths.
- Why this is / is not agent-owned: Coordinator evaluates present evidence and priorities; parent retains stale-claim and exceptional batch decisions.
- Evidence: [dist/skills/docs-review-loop/SKILL.md](https://github.com/rheech22/harness/blob/6d550f00bc0283c67783fb4f15f4297503f0b24d/dist/skills/docs-review-loop/SKILL.md); [src/docs/common/document-review-workflow.md](https://github.com/rheech22/harness/blob/6d550f00bc0283c67783fb4f15f4297503f0b24d/src/docs/common/document-review-workflow.md); [src/docs/common/profiles/document-review.default.md](https://github.com/rheech22/harness/blob/6d550f00bc0283c67783fb4f15f4297503f0b24d/src/docs/common/profiles/document-review.default.md)
- Basis: structural
- Confidence: medium
- Caveats: No default scheduled fleet runner; configured runner instructions are not proof of implemented scheduler.
- Whole-system current view: Cycle inventory, item state, evidence coverage, grade, blockers and correction count.
- Current-control decision scope: Select eligible items, withhold/invalidate closure, repeat review, return unfinished items and enforce batch boundary.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Coordinator agent | Eligible queue and changing review evidence | Claims, rechecks, state transitions or release | [src/docs/common/document-review-workflow.md](https://github.com/rheech22/harness/blob/6d550f00bc0283c67783fb4f15f4297503f0b24d/src/docs/common/document-review-workflow.md) |
| Parent (`P`) | User | Existing in-progress claim or larger-than-default batch | Resume/release or explicit risk-approved scope changes next selection | [src/docs/common/document-review-workflow.md](https://github.com/rheech22/harness/blob/6d550f00bc0283c67783fb4f15f4297503f0b24d/src/docs/common/document-review-workflow.md); [src/docs/common/profiles/document-review.default.md](https://github.com/rheech22/harness/blob/6d550f00bc0283c67783fb4f15f4297503f0b24d/src/docs/common/profiles/document-review.default.md) |


## S3* — Complementary audit

- State: A
- Function: Independently challenge final document correctness and completeness.
- Disturbance / variety regulated: Coordinator may miss actual source mismatch or editorial defects.
- Decisive decision or feedback right: Fresh read-only reviewer judges final artifact against actual source and diff and returns passed or blocking findings.
- Decision owner: Separate reviewer agent, not editing coordinator.
- Supporting / enforcement mechanisms: Coverage matrix, evidence, no-uninspected rule, independent writing gate and final verification.
- Closure path: Blocking findings force corrections and fresh re-review before done; expanded inventory invalidates prior passes.
- Boundary reachability: Distributed docs-review-loop specifies fresh strict and distinct editorial reviewer modes.
- Why this is / is not agent-owned: Separate reviewer independently evaluates findings; coordinator acts and cannot substitute self-check for required independent gate.
- Evidence: [src/docs/common/document-review-workflow.md](https://github.com/rheech22/harness/blob/6d550f00bc0283c67783fb4f15f4297503f0b24d/src/docs/common/document-review-workflow.md); [dist/skills/docs-review-loop/SKILL.md](https://github.com/rheech22/harness/blob/6d550f00bc0283c67783fb4f15f4297503f0b24d/dist/skills/docs-review-loop/SKILL.md)
- Basis: structural
- Confidence: high
- Caveats: Strict source and standard/strict writing gate only; light self-check and unavailable-subagent fallback are not independent.
- Claim being audited: Final edited document matches current source and meets coverage and writing criteria.
- Ordinary reporting path: Coordinator edits, tracks inventory and performs coverage/validation checks.
- Complementary access path: Fresh reviewer independently inspects final document, actual diff, source and inventory evidence.
- Independence boundary: Different read-only reviewer; unavailable independent reviewer cannot yield writing gate passed.
- Who acts on findings: Coordinator corrects, invalidates closure and repeats review before setting done.


## S4 — Outside-and-then intelligence

- State: —
- Function: No first-party prospective adaptation loop at target review-group boundary.
- Disturbance / variety regulated: External changes and future capability needs.
- Decisive decision or feedback right: No first-party decision changing group capabilities from external prospective assessment.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Current source review, configurable profiles and externally imported find-skills.
- Closure path: Not applicable.
- Boundary reachability: Not applicable.
- Why this is / is not agent-owned: Current correction and profile selection are operational; imported discovery skill separately authored.
- Evidence: [harness.json](https://github.com/rheech22/harness/blob/6d550f00bc0283c67783fb4f15f4297503f0b24d/harness.json); [src/docs/common/document-review-workflow.md](https://github.com/rheech22/harness/blob/6d550f00bc0283c67783fb4f15f4297503f0b24d/src/docs/common/document-review-workflow.md); [dist/skills/find-skills/SKILL.md](https://github.com/rheech22/harness/blob/6d550f00bc0283c67783fb4f15f4297503f0b24d/dist/skills/find-skills/SKILL.md); [src/docs/harness/guides/agent-onboarding.md](https://github.com/rheech22/harness/blob/6d550f00bc0283c67783fb4f15f4297503f0b24d/src/docs/harness/guides/agent-onboarding.md)
- Basis: structural
- Confidence: medium
- Caveats: External skill discovery explicitly imported from vercel-labs/skills.

### Absence scope

- Surfaces inspected: Common manifest and skills, document cycle, onboarding and external imports.
- Plausible first-party paths checked: Cycle rollover, profile change, external find-skills and maintenance.
- Why no material first-party path remains: Cycle refresh is current review inventory; first-party adapter/setup does not itself supply prospective intelligence owner. Imported discovery is not first-party.


## S5 — Policy and identity

- State: —
- Function: No ultimate identity/policy closure at review-group boundary.
- Disturbance / variety regulated: Potential policy/identity disagreements.
- Decisive decision or feedback right: None established.
- Decision owner: None established.
- Supporting / enforcement mechanisms: User task and exception approvals, static rules and profiles.
- Closure path: Not applicable.
- Boundary reachability: Not applicable.
- Why this is / is not agent-owned: Review scope approvals and static conventions constrain current work rather than resolve identity-level policy.
- Evidence: [src/docs/common/document-review-workflow.md](https://github.com/rheech22/harness/blob/6d550f00bc0283c67783fb4f15f4297503f0b24d/src/docs/common/document-review-workflow.md); [AGENTS.md](https://github.com/rheech22/harness/blob/6d550f00bc0283c67783fb4f15f4297503f0b24d/AGENTS.md); [src/docs/harness/conventions/principles.md](https://github.com/rheech22/harness/blob/6d550f00bc0283c67783fb4f15f4297503f0b24d/src/docs/harness/conventions/principles.md)
- Basis: structural
- Confidence: medium
- Caveats: Harness-maintainer decisions belong to adjacent development system.

### Absence scope

- Surfaces inspected: Global instructions, common workflows, project profile and maintenance principles.
- Plausible first-party paths checked: User approvals for current scope, rule conflicts, maintenance policy.
- Why no material first-party path remains: Scope choices and unresolved rule conflicts are task control; no operational identity arbitration and return is supplied.


## Recursion

One review group/cycle contains autonomous reviewer work units. No recursive organization beyond bounded group claimed.

## Variety and escalation

Frozen source identifiers, independent read-only work, conflict reconciliation, queue limits and fresh review reduce variety; user decides ambiguous scope, exceptional size and unresolved rule conflicts.

## Evidence gaps

Static first-party source and distribution review only. No live agent execution, scheduler implementation or cross-runtime equivalence inferred. Independent reviewer capability depends on runtime.
