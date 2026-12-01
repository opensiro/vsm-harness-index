---
harness_id: q
project_name: q
repository: https://github.com/coinerd/q
review_ref: eab4715ce77e897849696388e151459106a7ba7d
reviewed_at: 2026-12-01
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: —
autonomy_s3: P
autonomy_s3_star: A
autonomy_s4: P
autonomy_s5: —
---

# q

## Review boundary

- System in focus: One installed q coding runtime serving a project, including its shipped GSD campaign mode.
- Purpose and identity: Model-assisted software work and verified delivery.
- Relevant environment: Local source, Git, model providers, developer and delivery endpoints.
- Standard-distribution boundary: Racket agent runtime, built-in tools, TUI commands and shipped GSD extension.
- Credited operating / distribution surfaces: Interactive loop, spawn tools, GSD campaign and native fresh reviewer, budget resume, model switching.
- Adjacent first-party surfaces excluded from ownership: Repository-maintenance CI, archived experiments and dogfood artifacts, tests, external provider infrastructure.
- First-party operating / deployment modes considered: Interactive coding, parallel delegated coding, opt-in GSD campaign, configured review and operator adaptation.
- Recursion level: One project-facing harness, not the repository's developer organization.
- Reviewed revision: eab4715ce77e897849696388e151459106a7ba7d
- Observation date: 2026-12-01
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The runtime drives provider turns with state and tool feedback. Spawn tools build bounded worker batches. The GSD campaign request carries an explicit delivery coordinator and separate reviewer-session factory. [agent/iteration/main-loop.rkt L217-L287](https://github.com/coinerd/q/blob/eab4715ce77e897849696388e151459106a7ba7d/agent/iteration/main-loop.rkt#L217-L287); [tools/builtins/spawn-coordinator.rkt L289-L335](https://github.com/coinerd/q/blob/eab4715ce77e897849696388e151459106a7ba7d/tools/builtins/spawn-coordinator.rkt#L289-L335); [extensions/gsd/command-handlers.rkt L809-L832](https://github.com/coinerd/q/blob/eab4715ce77e897849696388e151459106a7ba7d/extensions/gsd/command-handlers.rkt#L809-L832).

## Operational model

Model-backed coding sessions execute local tasks; delegated workers have local tool loops. Campaign execution adds durable delivery, budget and audit paths without equating every named MAS role with a VSM function.

## S1 — Operations

- State: A
- Function: Transform coding requests into workspace changes and results.
- Disturbance / variety regulated: Variable source, task requirements and tool observations.
- Decisive decision or feedback right: Choose tool actions and termination.
- Decision owner: Root and spawned coding models.
- Supporting / enforcement mechanisms: Provider loop, tool registry, iteration limits and permission enforcement.
- Closure path: Model response interpreted; updated context and counters re-enter the loop.
- Boundary reachability: Shipped agent loop and spawn tools.
- Why this is / is not agent-owned: Model chooses actions within runtime constraints.
- Evidence: [agent/iteration/main-loop.rkt L217-L287](https://github.com/coinerd/q/blob/eab4715ce77e897849696388e151459106a7ba7d/agent/iteration/main-loop.rkt#L217-L287); [tools/builtins/spawn-coordinator.rkt L276-L335](https://github.com/coinerd/q/blob/eab4715ce77e897849696388e151459106a7ba7d/tools/builtins/spawn-coordinator.rkt#L276-L335)
- Basis: source trace
- Confidence: High
- Caveats: No provider-backed run executed.

## S2 — Coordination

- State: —
- Function: No distinct discretionary inter-S1 conflict-settlement path established.
- Disturbance / variety regulated: Concurrent worker interference in a shared working directory.
- Decisive decision or feedback right: No evidenced agent choice resolving a specific collision among independent worker obligations.
- Decision owner: Not established.
- Supporting / enforcement mechanisms: Bounded parallel spawn, blackboard context and campaign lease.
- Closure path: Parallel jobs receive ordered outputs; duplicate ownership of a single campaign is refused, rather than a demonstrated settlement between distinct S1 commitments.
- Boundary reachability: Spawn and campaign modes shipped; no qualifying actor demonstrated.
- Why this is / is not agent-owned: Fixed concurrency/routing and exclusion of duplicate campaign execution are not by themselves agentic inter-unit coordination.
- Evidence: [tools/builtins/spawn-coordinator.rkt L429-L501](https://github.com/coinerd/q/blob/eab4715ce77e897849696388e151459106a7ba7d/tools/builtins/spawn-coordinator.rkt#L429-L501); [agent/roles/supervisor.rkt L39-L66](https://github.com/coinerd/q/blob/eab4715ce77e897849696388e151459106a7ba7d/agent/roles/supervisor.rkt#L39-L66); [extensions/gsd/campaign-lease.rkt L48-L82](https://github.com/coinerd/q/blob/eab4715ce77e897849696388e151459106a7ba7d/extensions/gsd/campaign-lease.rkt#L48-L82); [extensions/gsd/go-orchestrator.rkt L1340-L1353](https://github.com/coinerd/q/blob/eab4715ce77e897849696388e151459106a7ba7d/extensions/gsd/go-orchestrator.rkt#L1340-L1353); [extensions/gsd/wave-scope.rkt L38-L89](https://github.com/coinerd/q/blob/eab4715ce77e897849696388e151459106a7ba7d/extensions/gsd/wave-scope.rkt#L38-L89)
- Basis: bounded source inspection
- Confidence: Medium
- Caveats: Campaign lease is real exclusion; no claim that workers never conflict.

### Absence scope

- Surfaces inspected: Spawn coordinator, blackboard injection, supervisor router, campaign lease and retained checkout scope.
- Plausible first-party paths checked: Parallel workspace workers, duplicate campaign execution, reviewer/author scope.
- Why no material first-party path remains: No supplied distinct S1 worker decision loop settles concrete inter-unit conflicts; the lease protects a single campaign and worktree scope is fixed per attempt.

## S3 — Inside-and-now control

- State: P
- Function: Regulate aggregate campaign spending and continuation.
- Disturbance / variety regulated: Accumulated token/cost use can exhaust campaign resources across waves.
- Decisive decision or feedback right: Decide whether to raise/remove the campaign ceiling or leave commitments paused.
- Decision owner: Project operator through project/user settings.
- Supporting / enforcement mechanisms: Usage accounting, durable pause, notification and resume checks.
- Closure path: Campaign remains paused until the changed ceiling permits continuation; /go reloads authoritative state.
- Boundary reachability: The shipped GSD campaign calls resume-after-budget-pause and budget enforcement.
- Why this is / is not agent-owned: The operator selects the resource ceiling; fixed runtime checks enforce it, not agent discretion.
- Evidence: [extensions/gsd/campaign-budgets.rkt L130-L213](https://github.com/coinerd/q/blob/eab4715ce77e897849696388e151459106a7ba7d/extensions/gsd/campaign-budgets.rkt#L130-L213); [extensions/gsd/go-orchestrator.rkt L251-L261](https://github.com/coinerd/q/blob/eab4715ce77e897849696388e151459106a7ba7d/extensions/gsd/go-orchestrator.rkt#L251-L261); [extensions/gsd/go-orchestrator.rkt L738-L751](https://github.com/coinerd/q/blob/eab4715ce77e897849696388e151459106a7ba7d/extensions/gsd/go-orchestrator.rkt#L738-L751)
- Basis: source trace
- Confidence: High
- Caveats: Scoped to campaign resource control; transcript goal evaluation is not separately credited as whole-system discretionary control.

- Whole-system current view: Durable campaign usage across waves and persisted pause state.
- Current-control decision scope: Aggregate resource ceiling and continuation of the campaign.

## S3* — Complementary audit

- State: A
- Function: Independently challenge delivered source and inherited evidence before acceptance.
- Disturbance / variety regulated: Author report may overstate completion or proof validity.
- Decisive decision or feedback right: Decide approved/request-changes/review-failed against pinned source and raw outputs.
- Decision owner: Fresh non-author reviewer model in GSD production review.
- Supporting / enforcement mechanisms: Receipt/attempt pins, isolated reviewer session, restricted tools, typed verdict and controller gates.
- Closure path: Typed rejection bound to receipt enters review checkpoint and author retry; approval must pass trusted controller.
- Boundary reachability: /go constructs make-auto-review-runner; request carries it separately from implementation runner.
- Why this is / is not agent-owned: Model owns review judgment; controller authenticates/enforces it and cannot substitute fabricated gate facts.
- Evidence: [extensions/gsd/command-handlers.rkt L816-L832](https://github.com/coinerd/q/blob/eab4715ce77e897849696388e151459106a7ba7d/extensions/gsd/command-handlers.rkt#L816-L832); [extensions/gsd/review-session.rkt L198-L234](https://github.com/coinerd/q/blob/eab4715ce77e897849696388e151459106a7ba7d/extensions/gsd/review-session.rkt#L198-L234); [extensions/gsd/review-session.rkt L261-L296](https://github.com/coinerd/q/blob/eab4715ce77e897849696388e151459106a7ba7d/extensions/gsd/review-session.rkt#L261-L296); [extensions/gsd/review-session.rkt L321-L355](https://github.com/coinerd/q/blob/eab4715ce77e897849696388e151459106a7ba7d/extensions/gsd/review-session.rkt#L321-L355); [extensions/gsd/review-dispatch.rkt L335-L419](https://github.com/coinerd/q/blob/eab4715ce77e897849696388e151459106a7ba7d/extensions/gsd/review-dispatch.rkt#L335-L419); [extensions/gsd/delivery-finalize.rkt L557-L586](https://github.com/coinerd/q/blob/eab4715ce77e897849696388e151459106a7ba7d/extensions/gsd/delivery-finalize.rkt#L557-L586)
- Basis: source trace
- Confidence: High
- Caveats: Configured provider is required and missing/ambiguous registration fails; acknowledgement is not proof of actual reads. No live reviewer executed.
- Claim being audited: Correctness of delivered implementation and owned verification evidence.
- Ordinary reporting path: Author wave output and delivery receipt.
- Complementary access path: Fresh reviewer reads pinned source and raw owned outputs via separate tools.
- Independence boundary: Separate session with no inherited author memory or credentials; receipt/generation bound.
- Who acts on findings: Trusted delivery controller and campaign review checkpoint route rejection to repair or block.

## S4 — Outside-and-then intelligence

- State: P
- Function: Change capability for subsequent coding work by selecting model/provider.
- Disturbance / variety regulated: Available external models/endpoints and differing context capacity.
- Decisive decision or feedback right: Choose a future model/provider option.
- Decision owner: Operator.
- Supporting / enforcement mechanisms: Model registry, list command, provider factory and explicit session override.
- Closure path: Switch atomically sets provider/model and later prompts honor the override.
- Boundary reachability: TUI /model invokes set-model! on the live session.
- Why this is / is not agent-owned: Operator chooses alternatives; no autonomous prospective policy is evidenced.
- Evidence: [tui/commands/model.rkt L35-L104](https://github.com/coinerd/q/blob/eab4715ce77e897849696388e151459106a7ba7d/tui/commands/model.rkt#L35-L104); [runtime/session/session-controls.rkt L77-L116](https://github.com/coinerd/q/blob/eab4715ce77e897849696388e151459106a7ba7d/runtime/session/session-controls.rkt#L77-L116); [runtime/provider/model-registry.rkt L319-L350](https://github.com/coinerd/q/blob/eab4715ce77e897849696388e151459106a7ba7d/runtime/provider/model-registry.rkt#L319-L350); [wiring/run-modes/loop.rkt L149-L174](https://github.com/coinerd/q/blob/eab4715ce77e897849696388e151459106a7ba7d/wiring/run-modes/loop.rkt#L149-L174)
- Basis: source trace
- Confidence: Medium
- Caveats: Bounded to available model capability adaptation; memory reflection alone is not S4.
- External distinction: Configured external provider/model alternatives and differing context capacities.
- Future / prospective distinction: Capability for subsequent prompts and tasks.
- Adaptation option generated: List and resolve available provider/model alternatives.
- Path back into current capability / S3: Explicit session override updates provider and model for subsequent prompts.

## S5 — Policy and identity

- State: —
- Function: No evidenced ultimate-policy decision loop.
- Disturbance / variety regulated: Tension between project commitments and durable purpose.
- Decisive decision or feedback right: No identity-level adjudication established.
- Decision owner: Not established.
- Supporting / enforcement mechanisms: Project settings and scoped authorization.
- Closure path: Scoped settings govern operations, not a demonstrated ultimate-policy settlement.
- Why this is / is not agent-owned: Operational choices do not establish identity-level authority.
- Evidence: [settings reload](https://github.com/coinerd/q/blob/eab4715ce77e897849696388e151459106a7ba7d/wiring/run-modes/loop.rkt#L149-L189); [campaign scope](https://github.com/coinerd/q/blob/eab4715ce77e897849696388e151459106a7ba7d/extensions/gsd/command-handlers.rkt#L816-L832).
- Basis: bounded source inspection
- Confidence: Medium
- Caveats: External maintainer governance is outside the runtime boundary.

### Absence scope

- Surfaces inspected: Settings, campaign authorization, model selection.
- Plausible first-party paths checked: Settings reload and scoped campaign authority.
- Why no material first-party path remains: These paths govern resources and local actions rather than resolution of a specific identity-level issue.

## Recursion

Worker loops alone do not establish viable recursive units.

## Variety and escalation

Budget pauses and review failures enter distinct operational feedback paths.

## Evidence gaps

Static source review only; no live provider, reviewer, delivery or upstream test execution.
