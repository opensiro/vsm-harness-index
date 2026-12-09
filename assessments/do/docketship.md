---
harness_id: docketship
project_name: docketship
repository: https://github.com/docketship/docketship
review_ref: d63b2564d929f9c257df87ba9df2f095cd1e567a
reviewed_at: 2026-12-09
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: A
autonomy_s3: P
autonomy_s3_star: A
autonomy_s4: A(P)
autonomy_s5: P
---
# docketship

## Review boundary

- System in focus: Docketship hub, agents, story and pull-request lifecycle across tracked repositories in a configured owner workspace.
- Purpose and identity: Deliver approved product work through bounded coding threads and repository policy.
- Relevant environment: GitHub issues, PRs, CI, stakeholder review, available machines and model providers.
- Standard-distribution boundary: Hub, machine agent, native launch, story and review templates, policy, verification, curator and lessons modules.
- Credited operating / distribution surfaces: Configured hub with command-enabled agent link, T3 or direct Claude Code backend, configured autostart, AI review and optional curator command; owner interface and story rules.
- Adjacent first-party surfaces excluded from ownership: Standalone marketing/docs, external GitHub and model-provider internals, arbitrary extensions. External agent execution is credited only through shipped session harness integration.
- First-party operating / deployment modes considered: Configured autostart and owner-triggered story work; optional AI review, merge batch, and curator/lesson promotion modes. Not an out-of-box configuration guarantee.
- Recursion level: Workspace delivery control plane over concurrent repo/story threads; not an assessment of the whole customer organization.
- Reviewed revision: d63b2564d929f9c257df87ba9df2f095cd1e567a
- Observation date: 2026-12-09
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Hub schedules story work through a machine agent and session harness; GitHub records story and PR state. Hub automates lifecycle transitions; specialist threads handle fixes, reviews and lessons. See [ARCHITECTURE.md](https://github.com/docketship/docketship/blob/d63b2564d929f9c257df87ba9df2f095cd1e567a/ARCHITECTURE.md) and [src/harness/types.ts](https://github.com/docketship/docketship/blob/d63b2564d929f9c257df87ba9df2f095cd1e567a/src/harness/types.ts).

## Operational model

Approved issues supply Done-when criteria and a bounded worktree; a model-backed session edits, tests and opens a PR. Hub receives observations, starts corrective threads or asks the owner, and enforces merge and capacity policy.

## S1 — Operations

- State: A
- Function: Transform approved stories into tested changes and PRs.
- Disturbance / variety regulated: Repo state, failing tests, issue criteria and tool results.
- Decisive decision or feedback right: Choose implementation, tool calls and corrections within approved story.
- Decision owner: Model-backed story thread via SessionHarness.
- Supporting / enforcement mechanisms: Worktree, story brief, launch limits and checks.
- Closure path: Launch from issue, edit/test, open PR, receive checks and resume/fix until settlement.
- Boundary reachability: Shipped T3/direct Claude Code integration and hub launch path.
- Why this is / is not agent-owned: Model decides concrete implementation rather than rendering a deterministic result.
- Evidence: [packages/agent/src/harness-agent.ts](https://github.com/docketship/docketship/blob/d63b2564d929f9c257df87ba9df2f095cd1e567a/packages/agent/src/harness-agent.ts); [src/templates/start-issue.md](https://github.com/docketship/docketship/blob/d63b2564d929f9c257df87ba9df2f095cd1e567a/src/templates/start-issue.md); [README.md](https://github.com/docketship/docketship/blob/d63b2564d929f9c257df87ba9df2f095cd1e567a/README.md)
- Basis: Source-level implementation and operational contract.
- Confidence: High.
- Caveats: Requires configured model backend; no live execution.



## S2 — Coordination

- State: A
- Function: Resolve interference between concurrently generated changes.
- Disturbance / variety regulated: Conflicting branches and overlapping sibling PRs on the same base.
- Decisive decision or feedback right: Select semantic conflict resolution and repair combined-state failures.
- Decision owner: Fix/story model thread; deterministic hub selects timing and routes conflict.
- Supporting / enforcement mechanisms: Overlap-aware defer, per-head fix cap, rebase instructions, merge batch checks and bisection.
- Closure path: Conflict detected; wait for overlapping pending merge; launch fix with base/head context; model resolves and pushes; new head rechecked.
- Boundary reachability: Native fix selection and launch operate on tracked GitHub PRs.
- Why this is / is not agent-owned: Model owns resolution of code interference; scheduling and merge ordering alone are not credited.
- Evidence: [src/launch/autostart.ts](https://github.com/docketship/docketship/blob/d63b2564d929f9c257df87ba9df2f095cd1e567a/src/launch/autostart.ts); [packages/hub/src/automation-launch-rules.ts](https://github.com/docketship/docketship/blob/d63b2564d929f9c257df87ba9df2f095cd1e567a/packages/hub/src/automation-launch-rules.ts); [src/launch/fix-thread.ts](https://github.com/docketship/docketship/blob/d63b2564d929f9c257df87ba9df2f095cd1e567a/src/launch/fix-thread.ts); [packages/hub/src/merge-batch.ts](https://github.com/docketship/docketship/blob/d63b2564d929f9c257df87ba9df2f095cd1e567a/packages/hub/src/merge-batch.ts)
- Basis: Source-level conflict feedback and model fix path.
- Confidence: High.
- Caveats: Git conflicts and failed combined checks are evidenced; not generalized to all coordination.
- Distinct S1 units: Concurrent story threads producing different PRs/worktrees.
- Inter-S1 disturbance: Sibling changes overlap or conflict with a moving common base; batch checks can fail only in combination.
- Attenuating coordination relation: Hub delays overlapping fix while a sibling is pending, then sends conflict or batch failure context to corrective thread.
- Feedback into subsequent S1 behaviour: Fix thread rebases or repairs combined-state failure and pushes a new head that re-enters checks.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: Trigger depends explicitly on incompatible outputs of distinct work streams, and the model changes one output to restore compatibility.


## S3 — Inside-and-now control

- State: P
- Function: Manage present delivery commitments and limits across tracked repos.
- Disturbance / variety regulated: Current machine slots, budget/quotas, blocked stories, PR readiness and held merges.
- Decisive decision or feedback right: Owner decides current work admission, reprioritization, holds and merge-lane pause/resume; hub executes within ceilings.
- Decision owner: Human workspace owner.
- Supporting / enforcement mechanisms: Needs-you rows, current status, budget guards, deterministic autostart and owner write verbs.
- Closure path: Owner acts on current rows or lane; hub writes records/labels and starts, stops or resumes work and merges under floors.
- Boundary reachability: Owner UI and hub endpoints are first-party reachable.
- Why this is / is not agent-owned: Operational scheduling is largely deterministic; no evidenced autonomous model owner of workspace-wide allocation. Individual story decisions insufficient for S3=A.
- Evidence: [README.md](https://github.com/docketship/docketship/blob/d63b2564d929f9c257df87ba9df2f095cd1e567a/README.md); [packages/hub/src/row-github-verbs.ts](https://github.com/docketship/docketship/blob/d63b2564d929f9c257df87ba9df2f095cd1e567a/packages/hub/src/row-github-verbs.ts); [packages/hub/src/row-thread-verbs.ts](https://github.com/docketship/docketship/blob/d63b2564d929f9c257df87ba9df2f095cd1e567a/packages/hub/src/row-thread-verbs.ts); [packages/hub/src/merge-lane-service.ts](https://github.com/docketship/docketship/blob/d63b2564d929f9c257df87ba9df2f095cd1e567a/packages/hub/src/merge-lane-service.ts); [packages/hub/src/automation-budget.ts](https://github.com/docketship/docketship/blob/d63b2564d929f9c257df87ba9df2f095cd1e567a/packages/hub/src/automation-budget.ts)
- Basis: Source-level parent control and deterministic enforcement.
- Confidence: High.
- Caveats: P concerns owner-mediated workspace delivery, not a fully autonomous allocator.
- Whole-system current view: Tracked repo stories/PRs, readiness, machine slots, running threads, needs-you cards, quotas and merge lane state.
- Current-control decision scope: Admit or hold current stories and merges, stop/resume attempts, pause/resume repo or workspace merge lanes, configure operating limits.

## S3* — Complementary audit

- State: A
- Function: Independently challenge claims that a change is ready for delivery.
- Disturbance / variety regulated: Green CI or author reports that omit defects and unresolved findings.
- Decisive decision or feedback right: Review model chooses findings and required dispositions from direct PR evidence.
- Decision owner: Separate per-head AI review thread.
- Supporting / enforcement mechanisms: AI review configuration, exact head binding, findings parser, fix selection and independent Done-when runner.
- Closure path: Green PR triggers review; required unresolved findings block clearance; fix thread changes head; new head needs review.
- Boundary reachability: Configured autostart with afterPr=ai-review, native review and fix templates.
- Why this is / is not agent-owned: Reviewer exercises discretionary judgment in a distinct thread and evidence path.
- Evidence: [src/templates/review-ai-pr.md](https://github.com/docketship/docketship/blob/d63b2564d929f9c257df87ba9df2f095cd1e567a/src/templates/review-ai-pr.md); [src/core/review-standard.ts](https://github.com/docketship/docketship/blob/d63b2564d929f9c257df87ba9df2f095cd1e567a/src/core/review-standard.ts); [src/launch/autostart.ts](https://github.com/docketship/docketship/blob/d63b2564d929f9c257df87ba9df2f095cd1e567a/src/launch/autostart.ts); [packages/hub/src/automation-launch-rules.ts](https://github.com/docketship/docketship/blob/d63b2564d929f9c257df87ba9df2f095cd1e567a/packages/hub/src/automation-launch-rules.ts); [src/done-check/done-check.ts](https://github.com/docketship/docketship/blob/d63b2564d929f9c257df87ba9df2f095cd1e567a/src/done-check/done-check.ts)
- Basis: Source-level review and corrective loop.
- Confidence: High.
- Caveats: Distinct context and no-edit rule, not guaranteed separate model weights or security isolation. Configured mode.
- Claim being audited: PR readiness/completion despite green checks and author report.
- Ordinary reporting path: Author thread creates PR and reports story/test results; hub reads CI status.
- Complementary access path: Review thread reads actual diff, changed files, checks and story criteria, runs commands to substantiate findings, and posts SHA-bound structured findings.
- Independence boundary: Separate review launch/context; template prohibits editing code; old findings do not clear a new head.
- Who acts on findings: Hub holds uncleared required findings and launches corrective thread; new head re-enters review.


## S4 — Outside-and-then intelligence

- State: A(P)
- Function: Adapt future repo delivery behaviour to recurrent external feedback.
- Disturbance / variety regulated: Human PR corrections, failing checks, repeated mistakes and contradicted lessons.
- Decisive decision or feedback right: Model chooses reusable lessons, scope and supersession; owner can accept, retire or promote lessons.
- Decision owner: Configured curator model; owner in explicit lesson-management mode.
- Supporting / enforcement mechanisms: Settled-thread facts, validated curator delta, lesson index, cross-story helped/harmed credits, promotion threshold and rule PR.
- Closure path: Curator proposes future-facing imperative; lesson becomes active after recurrence or owner acceptance; future briefs carry it; policy may trigger rule PR and normal merge, or owner promotes/retires.
- Boundary reachability: Shipped curator command adapter, hub settle hook, lesson store, brief injection and promotion paths.
- Why this is / is not agent-owned: Model originates/selects prospective adaptation content; deterministic thresholds govern activation and promotion. Parent can explicitly determine lifecycle.
- Evidence: [src/core/curator-prompt.ts](https://github.com/docketship/docketship/blob/d63b2564d929f9c257df87ba9df2f095cd1e567a/src/core/curator-prompt.ts); [packages/hub/src/curator-facts.ts](https://github.com/docketship/docketship/blob/d63b2564d929f9c257df87ba9df2f095cd1e567a/packages/hub/src/curator-facts.ts); [packages/hub/src/curator.ts](https://github.com/docketship/docketship/blob/d63b2564d929f9c257df87ba9df2f095cd1e567a/packages/hub/src/curator.ts); [packages/hub/src/serve.ts](https://github.com/docketship/docketship/blob/d63b2564d929f9c257df87ba9df2f095cd1e567a/packages/hub/src/serve.ts); [src/core/lesson.ts](https://github.com/docketship/docketship/blob/d63b2564d929f9c257df87ba9df2f095cd1e567a/src/core/lesson.ts); [packages/hub/src/lesson-credit.ts](https://github.com/docketship/docketship/blob/d63b2564d929f9c257df87ba9df2f095cd1e567a/packages/hub/src/lesson-credit.ts); [src/templates/briefs.ts](https://github.com/docketship/docketship/blob/d63b2564d929f9c257df87ba9df2f095cd1e567a/src/templates/briefs.ts); [packages/hub/src/lesson-service.ts](https://github.com/docketship/docketship/blob/d63b2564d929f9c257df87ba9df2f095cd1e567a/packages/hub/src/lesson-service.ts); [packages/hub/src/lesson-auto-promote.ts](https://github.com/docketship/docketship/blob/d63b2564d929f9c257df87ba9df2f095cd1e567a/packages/hub/src/lesson-auto-promote.ts); [src/templates/promote-lesson.md](https://github.com/docketship/docketship/blob/d63b2564d929f9c257df87ba9df2f095cd1e567a/src/templates/promote-lesson.md)
- Basis: Source-level environmental feedback to future capability, configured mode.
- Confidence: High.
- Caveats: Clean merge credits are proxies, not causal proof. Curator requires configured command. Durable rule merge remains subject to repo policy.
- External distinction: Human review corrections and GitHub check failures, independently read from repository/CI, distinguish repeatable problems from unhelpful prior guidance.
- Future / prospective distinction: Curator is explicitly asked for lessons later threads can act on, not fixes to the completed thread.
- Adaptation option generated: New scoped imperative, supersession or harm report; reusable instruction content authored by model.
- Path back into current capability / S3: Active lessons injected into subsequent launch briefs; cross-story outcome counts control retirement/promotion; rule PR goes through delivery lane and becomes repository guidance.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Curator model | Settled thread with corrections and external PR/check evidence | Select scoped future lesson; activate on recurrence; inject into later briefs; policy-gated promotion | [src/core/curator-prompt.ts](https://github.com/docketship/docketship/blob/d63b2564d929f9c257df87ba9df2f095cd1e567a/src/core/curator-prompt.ts); [src/templates/briefs.ts](https://github.com/docketship/docketship/blob/d63b2564d929f9c257df87ba9df2f095cd1e567a/src/templates/briefs.ts) |
| Parent (`P`) | Owner | Proposed or active lesson presented for acceptance, retirement or promotion | Explicit lesson operation changes future guidance state or opens rule PR | [packages/hub/src/lesson-service.ts](https://github.com/docketship/docketship/blob/d63b2564d929f9c257df87ba9df2f095cd1e567a/packages/hub/src/lesson-service.ts) |


## S5 — Policy and identity

- State: P
- Function: Resolve nondelegated product/business direction and authority exceptions.
- Disturbance / variety regulated: Executive/product/pricing decisions, major cross-repo architecture choices and nondelegable authority floors.
- Decisive decision or feedback right: Owner decides executive/product direction and reserved decisions; model recommends but cannot appropriate owner-only authority.
- Decision owner: Human owner as parent system.
- Supporting / enforcement mechanisms: Explicit owner-only class list, decision tiers, Needs-you and parked questions, answer pass exclusion, repository/workspace ceilings.
- Closure path: Model identifies owner-only executive issue, states recommendation and consequences; owner replies or approves via hub; answer recorded and thread resumes under decision.
- Boundary reachability: Shipped owner-only and decision templates, live owner reply and issue-answer routes; not inferred merely from config.
- Why this is / is not agent-owned: Identity-level product/business decisions expressly reserved to owner; no evidence agent has ultimate policy authority.
- Evidence: [src/templates/_owner-only.md](https://github.com/docketship/docketship/blob/d63b2564d929f9c257df87ba9df2f095cd1e567a/src/templates/_owner-only.md); [src/templates/rules/owner-only.md](https://github.com/docketship/docketship/blob/d63b2564d929f9c257df87ba9df2f095cd1e567a/src/templates/rules/owner-only.md); [src/templates/rules/decisions.md](https://github.com/docketship/docketship/blob/d63b2564d929f9c257df87ba9df2f095cd1e567a/src/templates/rules/decisions.md); [src/templates/answer-issue.md](https://github.com/docketship/docketship/blob/d63b2564d929f9c257df87ba9df2f095cd1e567a/src/templates/answer-issue.md); [packages/hub/src/row-thread-verbs.ts](https://github.com/docketship/docketship/blob/d63b2564d929f9c257df87ba9df2f095cd1e567a/packages/hub/src/row-thread-verbs.ts); [src/policy/ceiling.ts](https://github.com/docketship/docketship/blob/d63b2564d929f9c257df87ba9df2f095cd1e567a/src/policy/ceiling.ts)
- Basis: Source-level explicit parent escalation and decision return.
- Confidence: Medium.
- Caveats: Parent mode narrowly covers executive/product decisions of delivered product; routine approvals alone do not establish S5. No autonomous S5 claim.
- Identity / ultimate-policy issue: Product or business direction/pricing, executive choices and consequential changes affecting wider product architecture, expressly distinct from reversible implementation choices.
- Ultimate authority in each claimed mode: Workspace/product owner, whose executive decision is reserved by the shipped owner-only contract.
- Return-to-operation path: Decision card or parked question carries recommendation and alternatives; owner's answer resumes thread or is written to issue Answered section, clearing decision hold when complete; implementation proceeds under decision.



## Recursion

Workspace coordinates repositories and multiple story threads; no inferred full VSM profile for each story or external provider.

## Variety and escalation

Concurrent changes feed conflict/fix loops; budget guards and owner holds constrain delivery; review findings feed corrections; human correction and check outcomes feed future lessons; nondelegated executive decisions return through owner replies.

## Evidence gaps

Static inspection of pinned public source and shipped operating contracts. No live model, multi-machine, curator or GitHub integration trial; no independent semantic assessor. Configured modes establish reachability, not default enablement or empirical performance.
