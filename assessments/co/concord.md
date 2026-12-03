---
harness_id: concord
project_name: Concord
repository: https://github.com/bqp007/concord-agent-harness
review_ref: b7cc249fd2c701a96033d5f7bfa5bfe23e7eccfd
reviewed_at: 2026-12-03
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: A
autonomy_s3: A(P)
autonomy_s3_star: A
autonomy_s4: P
autonomy_s5: P
---

# Concord

## Review boundary

- System in focus: Installed Concord coding workflow governing a repository's ticket execution, review and reusable workflow rules.
- Purpose and identity: Deliver reviewed correct code efficiently under owner-approved product decisions.
- Relevant environment: User, target repository, callers, external coding-agent providers, costs and available models.
- Standard-distribution boundary: Shipped Python dispatcher and worktree/governance tools plus installed Claude Code adapter, commands, skills and roles. Host model and executor APIs are dependencies.
- Credited operating / distribution surfaces: Execute and delegate workflows, scoped concurrent runs, verifier and reviewer packets, governed ticket page and weekly rules review.
- Adjacent first-party surfaces excluded from ownership: Concord development CI, demo fixtures and project-maintainer governance of the Concord source itself.
- First-party operating / deployment modes considered: Planner executes or delegates; ordinary and governed tickets; phase and PR reviews; owner-supervised prospective rule changes.
- Recursion level: Target repository's Concord-governed work, with tickets and phases as operational units.
- Reviewed revision: b7cc249fd2c701a96033d5f7bfa5bfe23e7eccfd
- Observation date: 2026-12-03
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The installed adapter supplies planner, implementer and reviewer roles. The dispatcher checks the exact approved plan hash, regulates concurrent file scopes, runs acceptance checks and records verdicts; worktree forks isolate colliding writers. Review packets bind findings to graded candidate or PR head, with recorded tier coverage. The governance page persists owner decisions with assignment revision and hold fences. [adapters/claude-code/commands/run.md L12-L48](https://github.com/bqp007/concord-agent-harness/blob/b7cc249fd2c701a96033d5f7bfa5bfe23e7eccfd/adapters/claude-code/commands/run.md#L12-L48); [concord/concord.py L2397-L2451](https://github.com/bqp007/concord-agent-harness/blob/b7cc249fd2c701a96033d5f7bfa5bfe23e7eccfd/concord/concord.py#L2397-L2451); [concord/concord.py L4054-L4089](https://github.com/bqp007/concord-agent-harness/blob/b7cc249fd2c701a96033d5f7bfa5bfe23e7eccfd/concord/concord.py#L4054-L4089); [concord/concord.py L4419-L4454](https://github.com/bqp007/concord-agent-harness/blob/b7cc249fd2c701a96033d5f7bfa5bfe23e7eccfd/concord/concord.py#L4419-L4454); [adapters/claude-code/skills/review-change/gate.md L3-L16](https://github.com/bqp007/concord-agent-harness/blob/b7cc249fd2c701a96033d5f7bfa5bfe23e7eccfd/adapters/claude-code/skills/review-change/gate.md#L3-L16).

## Operational model

Planner selects implementation/delegation within the approved scope, supervises current execution and resolves overlap using ordering and forks. Independent plan and change reviewers can reject claims from direct code inspection. The human owns go/no-go, consequential decisions and durable workflow-policy approval.

## S1 — Operations

- State: A
- Function: Implement approved target-repository work.
- Disturbance / variety regulated: Task-specific code and test failures.
- Decisive decision or feedback right: Choose implementation and local repairs within agreed behavior.
- Decision owner: Planner or delegated model executor.
- Supporting / enforcement mechanisms: Role prompts, phase contract, dispatcher, host tools and acceptance checks.
- Closure path: Agent edits scoped files, returns work; acceptance and verdict determine subsequent phase.
- Boundary reachability: Installed run command invokes planner or selected external executor.
- Why this is / is not agent-owned: Model chooses implementation means rather than executing predetermined edits.
- Evidence: [adapters/claude-code/commands/run.md L25-L41](https://github.com/bqp007/concord-agent-harness/blob/b7cc249fd2c701a96033d5f7bfa5bfe23e7eccfd/adapters/claude-code/commands/run.md#L25-L41); [concord/CONTRACT.md L3-L39](https://github.com/bqp007/concord-agent-harness/blob/b7cc249fd2c701a96033d5f7bfa5bfe23e7eccfd/concord/CONTRACT.md#L3-L39); [adapters/claude-code/CLAUDE.md L4-L12](https://github.com/bqp007/concord-agent-harness/blob/b7cc249fd2c701a96033d5f7bfa5bfe23e7eccfd/adapters/claude-code/CLAUDE.md#L4-L12).
- Basis: structural
- Confidence: High
- Caveats: Provider inference and coding tools are dependencies.

## S2 — Coordination

- State: A
- Function: Attenuate interference between concurrent ticket or phase writers.
- Disturbance / variety regulated: Overlapping write scopes and conflicting changes in shared checkout.
- Decisive decision or feedback right: Choose disjoint phases, dependency order or fork/join isolation.
- Decision owner: Planner agent.
- Supporting / enforcement mechanisms: Scope locks, worktree forks, overlap detection and approved plan.
- Closure path: Lock refuses overlap; planner isolates or orders work and joins only graded compatible results.
- Boundary reachability: Installed run command explicitly directs conflict-specific response.
- Why this is / is not agent-owned: Planner chooses the response; lock enforces previously selected scopes.
- Evidence: [adapters/claude-code/commands/run.md L16-L36](https://github.com/bqp007/concord-agent-harness/blob/b7cc249fd2c701a96033d5f7bfa5bfe23e7eccfd/adapters/claude-code/commands/run.md#L16-L36); [concord/concord.py L2397-L2451](https://github.com/bqp007/concord-agent-harness/blob/b7cc249fd2c701a96033d5f7bfa5bfe23e7eccfd/concord/concord.py#L2397-L2451); [adapters/claude-code/CLAUDE.md L4-L12](https://github.com/bqp007/concord-agent-harness/blob/b7cc249fd2c701a96033d5f7bfa5bfe23e7eccfd/adapters/claude-code/CLAUDE.md#L4-L12).
- Basis: structural
- Confidence: High
- Caveats: Static locks alone are not autonomous S2.
- Distinct S1 units: Independently executing planner and delegated phases or multiple tickets.
- Inter-S1 disturbance: Overlapping file scopes produce destructive concurrent edits.
- Attenuating coordination relation: Refuse shared writer scopes; choose ordering or fork and graded join.
- Feedback into subsequent S1 behaviour: Refusal changes assignment placement or order; compatible graded fork changes return to ticket.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: Native overlap check and corrective isolation explicitly address shared-file contention.

## S3 — Current control

- State: A(P)
- Function: Regulate current ticket commitments, resources and exceptional failures.
- Disturbance / variety regulated: Failed execution, provider refusal, drift, unsafe scope or held assignment.
- Decisive decision or feedback right: Choose retry, current executor and intervention; owner holds or amends governed work.
- Decision owner: Planner agent; human owner for distinct supervisory mode.
- Supporting / enforcement mechanisms: Run ledger, current verdicts, drift clock, assignment decision fence and govern UI.
- Closure path: Planner changes retry/feedback; owner decision changes assignment instruction, blocks start or invalidates superseded credit.
- Boundary reachability: Run command, dispatcher verdict and governed ticket UI are shipped.
- Why this is / is not agent-owned: Planner has discretion within approved scope; owner mode has separately closed current decision rights.
- Evidence: [adapters/claude-code/commands/run.md L21-L48](https://github.com/bqp007/concord-agent-harness/blob/b7cc249fd2c701a96033d5f7bfa5bfe23e7eccfd/adapters/claude-code/commands/run.md#L21-L48); [concord/concord.py L4054-L4089](https://github.com/bqp007/concord-agent-harness/blob/b7cc249fd2c701a96033d5f7bfa5bfe23e7eccfd/concord/concord.py#L4054-L4089); [concord/concord.py L4092-L4159](https://github.com/bqp007/concord-agent-harness/blob/b7cc249fd2c701a96033d5f7bfa5bfe23e7eccfd/concord/concord.py#L4092-L4159); [concord/concord.py L8030-L8075](https://github.com/bqp007/concord-agent-harness/blob/b7cc249fd2c701a96033d5f7bfa5bfe23e7eccfd/concord/concord.py#L8030-L8075); [README.md L103-L119](https://github.com/bqp007/concord-agent-harness/blob/b7cc249fd2c701a96033d5f7bfa5bfe23e7eccfd/README.md#L103-L119).
- Basis: structural
- Confidence: High
- Caveats: Owner page is advisory for identity authentication, not an enforced authority channel for budget or irreversible actions.
- Whole-system current view: Per-ticket reports, run verdicts, phase states, resource estimates and governed assignment state.
- Current-control decision scope: Choose executor, retry/repair, stop for drift or change current commitment through owner hold/amend.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Planner | Current failure or scope/resource disturbance | Choose corrective retry or intervention from recorded run results | [adapters/claude-code/commands/run.md L38-L49](https://github.com/bqp007/concord-agent-harness/blob/b7cc249fd2c701a96033d5f7bfa5bfe23e7eccfd/adapters/claude-code/commands/run.md#L38-L49) |
| Parent (`P`) | Owner | Current governed assignment question or hold | Commit bounded instruction/hold; dispatcher fences future starts and stale verdicts | [concord/concord.py L4054-L4089](https://github.com/bqp007/concord-agent-harness/blob/b7cc249fd2c701a96033d5f7bfa5bfe23e7eccfd/concord/concord.py#L4054-L4089); [concord/concord.py L8030-L8059](https://github.com/bqp007/concord-agent-harness/blob/b7cc249fd2c701a96033d5f7bfa5bfe23e7eccfd/concord/concord.py#L8030-L8059) |

## S3* — Complementary audit

- State: A
- Function: Challenge claimed plan correctness and implementation completion independently.
- Disturbance / variety regulated: Weak acceptance, false PASS, missed defects and uncovered changes.
- Decisive decision or feedback right: Judge concrete defects, failed clauses and review coverage.
- Decision owner: Fresh verifier or reviewer model.
- Supporting / enforcement mechanisms: Approved-plan hash, pinned candidate/PR packet, raw source reads, findings ledger and tier gate.
- Closure path: Reviewer verdict rejects plan or raises findings; planner fixes and reviewer rechecks; PR coverage/status refuses unresolved high findings.
- Boundary reachability: Installed verify-plan and review-change paths explicitly spawn separate roles.
- Why this is / is not agent-owned: Reviewer judgment is distinct from executor report and deterministic acceptance grade.
- Evidence: [adapters/claude-code/skills/verify-plan/SKILL.md L7-L20](https://github.com/bqp007/concord-agent-harness/blob/b7cc249fd2c701a96033d5f7bfa5bfe23e7eccfd/adapters/claude-code/skills/verify-plan/SKILL.md#L7-L20); [adapters/claude-code/skills/review-change/SKILL.md L7-L17](https://github.com/bqp007/concord-agent-harness/blob/b7cc249fd2c701a96033d5f7bfa5bfe23e7eccfd/adapters/claude-code/skills/review-change/SKILL.md#L7-L17); [adapters/claude-code/agents/reviewer-delta.md L1-L14](https://github.com/bqp007/concord-agent-harness/blob/b7cc249fd2c701a96033d5f7bfa5bfe23e7eccfd/adapters/claude-code/agents/reviewer-delta.md#L1-L14); [adapters/claude-code/skills/review-change/gate.md L3-L16](https://github.com/bqp007/concord-agent-harness/blob/b7cc249fd2c701a96033d5f7bfa5bfe23e7eccfd/adapters/claude-code/skills/review-change/gate.md#L3-L16); [concord/concord.py L5893-L5938](https://github.com/bqp007/concord-agent-harness/blob/b7cc249fd2c701a96033d5f7bfa5bfe23e7eccfd/concord/concord.py#L5893-L5938).
- Basis: structural
- Confidence: High
- Caveats: Dispatcher checks reported reviewer name/hash, not independent actor identity cryptographically; no live audit executed.
- Claim being audited: Plan implementability and graded change correctness or PR coverage.
- Ordinary reporting path: Executor report and dispatcher acceptance/verdict.
- Complementary access path: Fresh verifier reads actual target code; independent reviewer reads pinned candidate or PR diff and callers.
- Independence boundary: Separate role/context, read-only reviewer, distinct model family at high risk.
- Who acts on findings: Planner revises plan or fixes implementation; review gate records re-review and blocks incomplete coverage.

## S4 — Adaptation

- State: P
- Function: Adapt reusable reviewer/executor choices and workflow capability for future tickets.
- Disturbance / variety regulated: Provider model availability, cost, recurring defects and review effectiveness.
- Decisive decision or feedback right: Choose prospective rule/model capability revisions and approve one diff.
- Decision owner: Human owner, supported by planner proposal and fresh agent.
- Supporting / enforcement mechanisms: Model catalog verification, cross-ticket run and review ledgers, weekly rules review.
- Closure path: Agent synthesizes options for future reviewer tiers, tests and tooling; owner approves rule change that governs later work.
- Boundary reachability: Installed rules-review command reads recorded cross-ticket evidence; dispatcher can check provider catalog.
- Why this is / is not agent-owned: Agent proposes; approval of reusable capability change is reserved to owner.
- Evidence: [adapters/claude-code/commands/rules-review.md L1-L12](https://github.com/bqp007/concord-agent-harness/blob/b7cc249fd2c701a96033d5f7bfa5bfe23e7eccfd/adapters/claude-code/commands/rules-review.md#L1-L12); [concord/concord.py L8951-L8982](https://github.com/bqp007/concord-agent-harness/blob/b7cc249fd2c701a96033d5f7bfa5bfe23e7eccfd/concord/concord.py#L8951-L8982); [adapters/claude-code/commands/run.md L43-L60](https://github.com/bqp007/concord-agent-harness/blob/b7cc249fd2c701a96033d5f7bfa5bfe23e7eccfd/adapters/claude-code/commands/run.md#L43-L60); [adapters/claude-code/CLAUDE.md L4-L12](https://github.com/bqp007/concord-agent-harness/blob/b7cc249fd2c701a96033d5f7bfa5bfe23e7eccfd/adapters/claude-code/CLAUDE.md#L4-L12).
- Basis: structural
- Confidence: Medium
- Caveats: External provider availability and billing are explicit; internal memory alone not credited. No autonomous promotion path.
- External distinction: External model catalogs, provider refusal/cost and available model families; recorded reviewer performance informs choices.
- Future / prospective distinction: Weekly rule and reviewer-tier proposals apply across later tickets rather than only the current run.
- Adaptation option generated: Retire or revise rules, reviewer selection and durable tests/lints/hooks.
- Path back into current capability / S3: Owner-approved single diff changes installed workflow and rules that govern future execution; dispatcher model catalog informs capability selection.

## S5 — Policy and identity

- State: P
- Function: Maintain durable workflow ethos and ultimate quality/cost/authority policy.
- Disturbance / variety regulated: Tension between speed, efficiency, simplicity, audit rigor and owner-reserved choices.
- Decisive decision or feedback right: Approve or reject durable workflow-rule revision and consequential authority decisions.
- Decision owner: Human owner.
- Supporting / enforcement mechanisms: Weekly rule audit and proposed single diff; installed CLAUDE rules, review guidance and scoped dispatcher.
- Closure path: Fresh agent and planner identify contradictions or bloat; owner approves before rules change; subsequent sessions are governed by revised installed rules.
- Boundary reachability: Shipped rules-review command expressly covers CLAUDE.md, REVIEW.md, run workflow and skills.
- Why this is / is not agent-owned: Policy-level discretion is reserved to owner, not inferred from task go/no-go.
- Evidence: [adapters/claude-code/commands/rules-review.md L1-L12](https://github.com/bqp007/concord-agent-harness/blob/b7cc249fd2c701a96033d5f7bfa5bfe23e7eccfd/adapters/claude-code/commands/rules-review.md#L1-L12); [adapters/claude-code/CLAUDE.md L4-L12](https://github.com/bqp007/concord-agent-harness/blob/b7cc249fd2c701a96033d5f7bfa5bfe23e7eccfd/adapters/claude-code/CLAUDE.md#L4-L12); [adapters/claude-code/skills/design-review/SKILL.md L9-L23](https://github.com/bqp007/concord-agent-harness/blob/b7cc249fd2c701a96033d5f7bfa5bfe23e7eccfd/adapters/claude-code/skills/design-review/SKILL.md#L9-L23).
- Basis: structural
- Confidence: Medium
- Caveats: Ordinary task approvals are not S5; the distinct reusable workflow-rule decision path is credited. Advisory UI does not authenticate owner identity.
- Identity / ultimate-policy issue: Whether durable rules continue to express the owner's speed, quality and simplicity priorities, including review rigor and authority boundaries.
- Ultimate authority in each claimed mode: Owner explicitly approves the weekly single diff before anything changes.
- Decision returned: Approved durable workflow/CLAUDE/REVIEW/skill rule revision.
- Return-to-operation path: Installed adapter loads revised instructions in later runs; review and execution use them.
- Why this is policy rather than ordinary approval: Cross-ticket rule retirement and durable governance changes alter the system's enduring operating commitments.

## Recursion

Tickets and phases have distinct commitments but are not proven independent viable systems. The selected boundary is the installed workflow governing target-repository work.

## Variety and escalation

Scoped locks attenuate writer collisions. Failed or blocked runs return to planner; consequential decisions and drift beyond delegated scope reach owner. Fresh reviewers challenge plan and candidate evidence. Weekly rule review returns durable changes only after owner approval.

## Evidence gaps

Pinned source and documentation review only. No live paid provider execution, native integration test execution or independent second semantic review performed. Native claims are bounded by the documented non-authenticated advisory channel, reported reviewer identity and role-prompt enforcement limitations.
