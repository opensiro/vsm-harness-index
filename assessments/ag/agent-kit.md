---
harness_id: agent-kit
project_name: Agent Kit
repository: https://github.com/curedbylethe/agent-kit
review_ref: 7f7c96c0937005d5077a8c1d9d7e4e10ca66d887
reviewed_at: 2026-12-08
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: A
autonomy_s3: A(P)
autonomy_s3_star: A
autonomy_s4: —
autonomy_s5: P
---
# Agent Kit

## Review boundary

- System in focus: Installed Agent Kit engineering workflow on a supported coding host.
- Purpose and identity: Deliver verified engineering changes with scoped autonomy, explicit handoffs and reserved human decisions.
- Relevant environment: Target repository, coding host, forge, optional cmux and research sources.
- Standard-distribution boundary: First-party installed rules, contracts, role skills, validators and optional shipped adapters; external host provides execution primitives, not credited standalone ownership.
- Credited operating / distribution surfaces: skills, contracts, rules, scripts/install.py, scripts/init-project.py, validate-workflow.py, adapters/cmux.
- Adjacent first-party surfaces excluded from ownership: evals, CI, contributor and release workflows; optional external integrations not part of native ownership.
- First-party operating / deployment modes considered: /engineer and phase skills on supported Claude Code, Codex or OpenCode; single writer or host with fresh subagents, opt-in cmux reviewer, user-approved project-init.
- Recursion level: Project engineering workflow for a bounded change; project-wide standing overlay governs repeated invocations.
- Reviewed revision: 7f7c96c0937005d5077a8c1d9d7e4e10ca66d887
- Observation date: 2026-12-08
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The installer links first-party skills and shared contracts into supported coding hosts. /engineer sequences triage, optional research, issue, plan, implementation and isolated review, reading durable plan and git artifacts at phase boundaries. Native validators check plan shape and repository identity; host model performs decisions and edits. Multi-writer waves and optional worktrees are specified in implement-from-plan. review-plan anchors findings to a specific commit, address-review remediates, and project-init prepares a human-approved standing policy overlay. Instructions are soft controls; optional hooks are not security boundaries. See [README.md](https://github.com/curedbylethe/agent-kit/blob/7f7c96c0937005d5077a8c1d9d7e4e10ca66d887/README.md), [scripts/install.py](https://github.com/curedbylethe/agent-kit/blob/7f7c96c0937005d5077a8c1d9d7e4e10ca66d887/scripts/install.py), [skills/engineer/SKILL.md](https://github.com/curedbylethe/agent-kit/blob/7f7c96c0937005d5077a8c1d9d7e4e10ca66d887/skills/engineer/SKILL.md), [contracts/WORKFLOW.md](https://github.com/curedbylethe/agent-kit/blob/7f7c96c0937005d5077a8c1d9d7e4e10ca66d887/contracts/WORKFLOW.md).

## Operational model

Implementation workstreams produce independently verifiable changes. The orchestrating host model interprets the installed skill, allocates file ownership and verifies/integrates results. The human reserves consequential changes beyond the mandate and approves durable overlay policy. Fresh reviewer context is an explicit supported mode, not a universal property of every host.
## S1 — Operations

- State: A
- Function: Deliver scoped, tested engineering changes.
- Disturbance / variety regulated: Uncertain requirements, repository state, failed checks.
- Decisive decision or feedback right: Select implementation actions, judge results and repair or report blockers.
- Decision owner: Host model acting under the installed implementation skill.
- Supporting / enforcement mechanisms: Stage briefs, host tools, validator, verification gates, Git.
- Closure path: Agent reads target and plan, edits, verifies and revises until completion or mandated stop.
- Boundary reachability: Installed skill /engineer invokes /implement-from-plan automatically when questions and trade-offs are cleared; quick-task is an alternate supported path.
- Why this is / is not agent-owned: Host model exercises substantive action discretion; scripts alone do not implement changes.
- Evidence: [skills/engineer/SKILL.md](https://github.com/curedbylethe/agent-kit/blob/7f7c96c0937005d5077a8c1d9d7e4e10ca66d887/skills/engineer/SKILL.md); [skills/implement-from-plan/SKILL.md](https://github.com/curedbylethe/agent-kit/blob/7f7c96c0937005d5077a8c1d9d7e4e10ca66d887/skills/implement-from-plan/SKILL.md); [skills/quick-task/SKILL.md](https://github.com/curedbylethe/agent-kit/blob/7f7c96c0937005d5077a8c1d9d7e4e10ca66d887/skills/quick-task/SKILL.md); [scripts/install.py](https://github.com/curedbylethe/agent-kit/blob/7f7c96c0937005d5077a8c1d9d7e4e10ca66d887/scripts/install.py)
- Basis: Pinned implementation and shipped skill contracts.
- Confidence: High
- Caveats: Source-level skill contract; no live host run.

## S2 — Coordination

- State: A
- Function: Resolve interference between concurrent writing workstreams.
- Disturbance / variety regulated: Shared-file edits, semantic dependencies and build/test artifact collisions.
- Decisive decision or feedback right: Determine dependency graph and file ownership, serialize conflicting work, revise graph on divergence.
- Decision owner: Orchestrating model.
- Supporting / enforcement mechanisms: DEPENDENCIES.md, ownership briefs, optional isolated worktrees and sequential integration.
- Closure path: Subagent reports divergence; orchestrator amends graph before next wave; gates determine integration and subsequent work.
- Boundary reachability: Shipped implement-from-plan Steps 3–4 and 6 operate on hosts supporting subagents.
- Why this is / is not agent-owned: Model selects ownership, waves and graph corrections; git and worktree mechanics enforce selected arrangement.
- Evidence: [skills/implement-from-plan/SKILL.md#L65-L105](https://github.com/curedbylethe/agent-kit/blob/7f7c96c0937005d5077a8c1d9d7e4e10ca66d887/skills/implement-from-plan/SKILL.md#L65-L105); [skills/implement-from-plan/SKILL.md#L125-L141](https://github.com/curedbylethe/agent-kit/blob/7f7c96c0937005d5077a8c1d9d7e4e10ca66d887/skills/implement-from-plan/SKILL.md#L125-L141)
- Basis: Pinned implementation and shipped skill contracts.
- Confidence: High
- Caveats: Single-writer mode does not need S2; multi-writer mode supports it.
- Distinct S1 units: Independent writing subagents with stage-scoped deliverables.
- Inter-S1 disturbance: Shared-file changes, semantic dependencies, build artifact collisions or a worker crossing another's scope.
- Attenuating coordination relation: Ownership-based serialization, explicit semantic graph, isolated worktrees where needed, revision on divergence.
- Feedback into subsequent S1 behaviour: Reports and integration gates alter graph, scopes and execution order before next wave.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: Graph edges explicitly represent shared-file or semantic interference and are revised when actual interference appears.

## S3 — Inside-and-now control

- State: A(P)
- Function: Regulate current project change commitments and integration on behalf of the whole.
- Disturbance / variety regulated: Scope growth, incomplete criteria, cross-stage coupling, failed verification.
- Decisive decision or feedback right: Choose current route, wave commitments, integration eligibility and replanning; reserve consequential scope changes for parent.
- Decision owner: Orchestrating model in authorized scope; user as parent on material assumptions, blocking questions and new hard-stop conditions.
- Supporting / enforcement mechanisms: Plan, verification gates, issue, decisions and handoff files.
- Closure path: Orchestrator holds or combines work and corrects graph; material deviations stop for user decision, then plan/route changes before work resumes.
- Boundary reachability: Installed engineer, implementation and quick-task skills share contract; explicit parent stops and continuation are first-party.
- Why this is / is not agent-owned: Model exercises integration/commitment discretion; parent owns reserved scope decisions, not every tool approval.
- Evidence: [skills/engineer/SKILL.md](https://github.com/curedbylethe/agent-kit/blob/7f7c96c0937005d5077a8c1d9d7e4e10ca66d887/skills/engineer/SKILL.md); [skills/implement-from-plan/SKILL.md#L65-L105](https://github.com/curedbylethe/agent-kit/blob/7f7c96c0937005d5077a8c1d9d7e4e10ca66d887/skills/implement-from-plan/SKILL.md#L65-L105); [skills/implement-from-plan/SKILL.md#L118-L141](https://github.com/curedbylethe/agent-kit/blob/7f7c96c0937005d5077a8c1d9d7e4e10ca66d887/skills/implement-from-plan/SKILL.md#L118-L141); [contracts/WORKFLOW.md#L211-L261](https://github.com/curedbylethe/agent-kit/blob/7f7c96c0937005d5077a8c1d9d7e4e10ca66d887/contracts/WORKFLOW.md#L211-L261)
- Basis: Pinned implementation and shipped skill contracts.
- Confidence: High
- Caveats: No claim of organization-wide fleet or financial control.
- Whole-system current view: Plan-wide acceptance criteria, scope, all stage files, wave dependencies, verification and git state.
- Current-control decision scope: Route, allocate workstream commitments, integrate, amend plan, hold or escalate material changes.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Orchestrating model | Wave results and scope/verification | Commit, hold, revise and integrate under mandate | [skills/implement-from-plan/SKILL.md](https://github.com/curedbylethe/agent-kit/blob/7f7c96c0937005d5077a8c1d9d7e4e10ca66d887/skills/implement-from-plan/SKILL.md) |
| Parent (`P`) | User | Material plan assumption, scope or hard-stop issue | Returned decision authorizes revised plan or route | [contracts/WORKFLOW.md](https://github.com/curedbylethe/agent-kit/blob/7f7c96c0937005d5077a8c1d9d7e4e10ca66d887/contracts/WORKFLOW.md) |

## S3* — Complementary audit

- State: A
- Function: Independent artifact-based examination of implementation claims.
- Disturbance / variety regulated: Undetected correctness, security and acceptance defects despite producer verification.
- Decisive decision or feedback right: Inspect actual code and criteria, judge blocking findings and return them for remediation.
- Decision owner: Fresh-context reviewing model; orchestrator consumes findings.
- Supporting / enforcement mechanisms: review-plan, commit pin, separate session, optional detached cmux worktree, review file, address-review.
- Closure path: Engineer invokes isolated review at green HEAD; addresses blocking findings, re-reviews up to two rounds, stops on zero blocking findings or repeated failure.
- Boundary reachability: First-party engineer Step 4 invokes fresh-context review where supported; cmux adapter provides optional independent dispatch.
- Why this is / is not agent-owned: Reviewer judges actual code, not producer narrative; orchestrator retains repair decisions.
- Evidence: [skills/engineer/SKILL.md](https://github.com/curedbylethe/agent-kit/blob/7f7c96c0937005d5077a8c1d9d7e4e10ca66d887/skills/engineer/SKILL.md); [skills/review-plan/SKILL.md](https://github.com/curedbylethe/agent-kit/blob/7f7c96c0937005d5077a8c1d9d7e4e10ca66d887/skills/review-plan/SKILL.md); [skills/address-review/SKILL.md](https://github.com/curedbylethe/agent-kit/blob/7f7c96c0937005d5077a8c1d9d7e4e10ca66d887/skills/address-review/SKILL.md); [adapters/cmux/README.md](https://github.com/curedbylethe/agent-kit/blob/7f7c96c0937005d5077a8c1d9d7e4e10ca66d887/adapters/cmux/README.md); [adapters/cmux/dispatch-review.py](https://github.com/curedbylethe/agent-kit/blob/7f7c96c0937005d5077a8c1d9d7e4e10ca66d887/adapters/cmux/dispatch-review.py)
- Basis: Pinned implementation and shipped skill contracts.
- Confidence: High
- Caveats: A only in supported fresh-context subagent mode; without isolation separate review is handed off. No enforced read-only sandbox universally guaranteed.
- Claim being audited: Implementation satisfies the plan and acceptance criteria without blocking defects.
- Ordinary reporting path: Implementer tests, verification gate, commit and completion report.
- Complementary access path: Fresh reviewer reads actual diff, surrounding code, plan and criteria at green HEAD or pinned detached worktree.
- Independence boundary: Separate reviewer session, fresh context (Codex fork_turns none), no implementer transcript required; separate optional cmux model/harness.
- Who acts on findings: Orchestrator invokes address-review on blocking findings, then re-reviews.

## S4 — Outside-and-then intelligence

- State: —
- Function: No established loop adapting the engineering harness's own operating capability to a prospective external environment.
- Disturbance / variety regulated: External software feature choices and changing target requirements.
- Decisive decision or feedback right: No harness-capability adaptation decision established.
- Decision owner: None established.
- Supporting / enforcement mechanisms: research-feature, SOURCE-RESEARCH, trade-off approval, plan persistence; development evals excluded.
- Closure path: Research recommendations enter target implementation plans, not a demonstrated ongoing harness adaptation loop.
- Why this is / is not agent-owned: External source comparison for the target deliverable is part of S1 engineering; no separate adaptation of the workflow itself is established.
- Evidence: [skills/engineer/SKILL.md](https://github.com/curedbylethe/agent-kit/blob/7f7c96c0937005d5077a8c1d9d7e4e10ca66d887/skills/engineer/SKILL.md); [skills/research-feature/SKILL.md](https://github.com/curedbylethe/agent-kit/blob/7f7c96c0937005d5077a8c1d9d7e4e10ca66d887/skills/research-feature/SKILL.md); [contracts/SOURCE-RESEARCH.md](https://github.com/curedbylethe/agent-kit/blob/7f7c96c0937005d5077a8c1d9d7e4e10ca66d887/contracts/SOURCE-RESEARCH.md); [contracts/WORKFLOW.md](https://github.com/curedbylethe/agent-kit/blob/7f7c96c0937005d5077a8c1d9d7e4e10ca66d887/contracts/WORKFLOW.md); [evals/README.md](https://github.com/curedbylethe/agent-kit/blob/7f7c96c0937005d5077a8c1d9d7e4e10ca66d887/evals/README.md)
- Basis: Pinned implementation and shipped skill contracts.
- Confidence: Medium
- Caveats: Research can be highly prospective for the target product, but target feature work is the output of the assessed engineering harness.

### Absence scope

- Surfaces inspected: Research skill/contract, engineer reuse/routing, workflow overlay, installer and eval documentation.
- Plausible first-party paths checked: External feature alternatives and reuse, tool/config installation, eval feedback, project-init policy.
- Why no material first-party path remains: Feature research returns to issue/plan for the target product; installation and policy setup are explicit configuration, with no shipped external sensing/option selection/return loop for harness capability.

## S5 — Policy and identity

- State: P
- Function: Establish standing project-specific governing policy for the installed workflow.
- Disturbance / variety regulated: Conflicting or uncertain project-level verification, design, outward action and authority constraints.
- Decisive decision or feedback right: Approve exact durable overlay policy or decline it.
- Decision owner: Project owner/user as legitimate parent.
- Supporting / enforcement mechanisms: Read-only discovery, prepared proposal with overlay SHA and proposal digest, stale evidence rejection, single overlay writer.
- Closure path: project-init presents unresolved policy and exact proposed bytes; only after user approval applies .agents/workflow.md; later orientation and outward-action contract read and obey it.
- Boundary reachability: Shipped project-init skill and CLI prepare/apply path; contracts/WORKFLOW.md uses the overlay on subsequent phases.
- Why this is / is not agent-owned: Agent may propose policy but cannot authorize it; the parent decides the standing boundary.
- Evidence: [skills/project-init/SKILL.md#L39-L95](https://github.com/curedbylethe/agent-kit/blob/7f7c96c0937005d5077a8c1d9d7e4e10ca66d887/skills/project-init/SKILL.md#L39-L95); [scripts/init-project.py](https://github.com/curedbylethe/agent-kit/blob/7f7c96c0937005d5077a8c1d9d7e4e10ca66d887/scripts/init-project.py); [contracts/WORKFLOW.md](https://github.com/curedbylethe/agent-kit/blob/7f7c96c0937005d5077a8c1d9d7e4e10ca66d887/contracts/WORKFLOW.md); [contracts/OVERLAY-TEMPLATE.md](https://github.com/curedbylethe/agent-kit/blob/7f7c96c0937005d5077a8c1d9d7e4e10ca66d887/contracts/OVERLAY-TEMPLATE.md)
- Basis: Pinned implementation and shipped skill contracts.
- Confidence: High
- Caveats: P is standing project-level policy establishment, not ordinary PR merge approval; existing overlay is not overwritten by this path.
- Identity / ultimate-policy issue: Standing verification, project design, permission and outward-action rules defining how this workflow may operate across tasks.
- Ultimate authority in each claimed mode: User/project owner approves exact policy bytes; no autonomous S5 authority.
- Return-to-operation path: Prepared, approved overlay is persisted as .agents/workflow.md and loaded by subsequent skills.

## Distributed OSS parent arrangement

The project owner controls the installed project overlay and reserved task decisions. Repository maintainers of Agent Kit itself are outside the assessed workflow recursion.

## Self-hosted and non-human modes

Single-writer and multi-writer skills can be hosted locally. Agent-owned work is bounded by host permission rules; independent review is conditional on fresh-context support. Merge stays human-reserved.

## Recursion

Project change workflow contains scoped implementation cells; no claim that each cell itself has a complete VSM. The standing project overlay supplies policy across invocations.

## Variety and escalation

File ownership, dependency reordering, bounded debugging, evidence-based review and explicit trade-off stops absorb variety. Consequential hard stops go to the project owner.

## Evidence gaps

Source and shipped instruction contract assessment, not live execution of every host. Soft instructions are not security guarantees. Evaluation records are not credited as runtime ownership.
