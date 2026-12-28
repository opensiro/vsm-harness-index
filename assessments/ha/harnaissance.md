---
harness_id: harnaissance
project_name: Harnaissance
repository: https://github.com/lucianodiisouza/harnaissance
review_ref: e0afd561659ca30c637be2b162120ecfd66d588c
reviewed_at: 2026-12-16
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: A
autonomy_s3: P
autonomy_s3_star: A
autonomy_s4: ?
autonomy_s5: ?
---
# Harnaissance

## Review boundary

- System in focus: One managed project board, its coding workers, planner and reviewer; multi-project server is an enclosing resource-sharing parent.
- Purpose and identity: Deliver verified software changes in isolated worktrees from a backlog.
- Relevant environment: Operator, target git repository, configured agent CLIs, issue trackers and model services.
- Standard-distribution boundary: harn CLI/server, board, planner, assistant, worktree runner, reviewer, routing, memory and update/bench controls. Agent CLIs are configured dependencies of the supplied run path.
- Credited operating / distribution surfaces: Per-card model invocation, executable checks, planner-authored touch/dependency commitments, scheduler, separate reviewer, operator board and autopilot.
- Adjacent first-party surfaces excluded from ownership: Development dogfood, CI/release workflows, fixture evaluation cases and upstream agent implementation details. Installed benchmark/update gate considered as a potential adaptation surface.
- First-party operating / deployment modes considered: CLI seed run, serve board with human queue/merge, autopilot queue/plan/land and standing goals, optional review and memory, provider routes.
- Recursion level: One managed project board; concurrent cards executed by separate workers are operational units.
- Reviewed revision: e0afd561659ca30c637be2b162120ecfd66d588c
- Observation date: 2026-12-16
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Rust harn dispatches configured coding-agent CLIs in git worktrees, captures cost/session/tool results, executes checks and retries with feedback. The board supports separate cards, planner-assigned file footprints and dependencies, conflict-aware dispatch and a separate reviewer. Project chat sees the board and applies typed actions; the operator can choose priorities. Autopilot plans and optionally lands reviewed changes. Project memory distills lessons after merge and injects them into later contexts. [README.md](https://github.com/lucianodiisouza/harnaissance/blob/e0afd561659ca30c637be2b162120ecfd66d588c/README.md#L9-L25); [README.md](https://github.com/lucianodiisouza/harnaissance/blob/e0afd561659ca30c637be2b162120ecfd66d588c/README.md#L195-L229); [README.md](https://github.com/lucianodiisouza/harnaissance/blob/e0afd561659ca30c637be2b162120ecfd66d588c/README.md#L242-L277); [crates/harn/src/run.rs](https://github.com/lucianodiisouza/harnaissance/blob/e0afd561659ca30c637be2b162120ecfd66d588c/crates/harn/src/run.rs#L620-L684); [crates/harn/src/serve.rs](https://github.com/lucianodiisouza/harnaissance/blob/e0afd561659ca30c637be2b162120ecfd66d588c/crates/harn/src/serve.rs#L6950-L7004); [README.md](https://github.com/lucianodiisouza/harnaissance/blob/e0afd561659ca30c637be2b162120ecfd66d588c/README.md#L675-L685).

## Operational model

S1 units are distinct worktree coding workers whose outcomes are checked patches. The planner makes coordination commitments about overlapping files and dependencies; the deterministic scheduler implements them. Operator-level priority and queue decisions govern the project board as a whole; ordinary chat is human-directed. Standing-goal autonomous current-control discretion beyond task generation is not established by that path alone. The optional reviewer inspects the actual change and sends findings back.

## S1 — Operations

- State: A
- Function: Produce implementation patches in separate worktrees.
- Disturbance / variety regulated: Task requirements, source state, check failures and reviewer findings.
- Decisive decision or feedback right: Select semantic code/tool actions and repair strategy.
- Decision owner: Configured coding agent invoked by harn.
- Supporting / enforcement mechanisms: Worktree, agent adapter, checks, attempt cap, cost cap, logging and resume.
- Closure path: Run agent, capture result, execute checks, return check/review feedback and continue or finish.
- Boundary reachability: Normal CLI and board execution use the configured agent invocation; no custom orchestrator is required.
- Why this is / is not agent-owned: Agent chooses implementation and repair; controller enforces acceptance rules.
- Evidence: [README.md](https://github.com/lucianodiisouza/harnaissance/blob/e0afd561659ca30c637be2b162120ecfd66d588c/README.md#L9-L25); [README.md](https://github.com/lucianodiisouza/harnaissance/blob/e0afd561659ca30c637be2b162120ecfd66d588c/README.md#L205-L210); [crates/harn/src/run.rs](https://github.com/lucianodiisouza/harnaissance/blob/e0afd561659ca30c637be2b162120ecfd66d588c/crates/harn/src/run.rs#L620-L684); [crates/harn/src/run.rs](https://github.com/lucianodiisouza/harnaissance/blob/e0afd561659ca30c637be2b162120ecfd66d588c/crates/harn/src/run.rs#L803-L876)
- Basis: structural
- Confidence: high
- Caveats: No live provider run; provider internals not assessed.

## S2 — Coordination

- State: A
- Function: Regulate cross-card interference over overlapping code and dependent outputs.
- Disturbance / variety regulated: Concurrent edits to the same files and consumers starting before prerequisite changes land.
- Decisive decision or feedback right: Planner chooses concrete touch footprints and dependencies using other cards and task/code context.
- Decision owner: Native planner agent in automatic planning mode.
- Supporting / enforcement mechanisms: Worktrees, cycle checks, scheduler overlap check and waiting status.
- Closure path: Planner returns touches/dependencies; controller persists them on cards, queues eligible work and blocks overlapping or unfulfilled tasks until prior units finish.
- Boundary reachability: Autopilot plan and queue use shipped planner and scheduler; model commitments reach Ready-card dispatch.
- Why this is / is not agent-owned: Without planner, fallback file prediction and serialization remain but semantic dependency/footprint decisions from other-card context are lost.
- Evidence: [README.md](https://github.com/lucianodiisouza/harnaissance/blob/e0afd561659ca30c637be2b162120ecfd66d588c/README.md#L214-L216); [README.md](https://github.com/lucianodiisouza/harnaissance/blob/e0afd561659ca30c637be2b162120ecfd66d588c/README.md#L244-L263); [crates/harn/src/planner.rs](https://github.com/lucianodiisouza/harnaissance/blob/e0afd561659ca30c637be2b162120ecfd66d588c/crates/harn/src/planner.rs#L230-L259); [crates/harn/src/serve.rs](https://github.com/lucianodiisouza/harnaissance/blob/e0afd561659ca30c637be2b162120ecfd66d588c/crates/harn/src/serve.rs#L2593-L2662); [crates/harn/src/serve.rs](https://github.com/lucianodiisouza/harnaissance/blob/e0afd561659ca30c637be2b162120ecfd66d588c/crates/harn/src/serve.rs#L6955-L7004)
- Basis: structural
- Confidence: high
- Caveats: Planned touches are not guaranteed actual edits; not all manually queued cards use planner.

- Distinct S1 units: Independently dispatched coding workers on distinct cards/worktrees.
- Inter-S1 disturbance: Overlapping changes and unmet code prerequisites between cards.
- Attenuating coordination relation: Planner assigns file footprints and dependency commitments relative to other cards; scheduler suppresses conflicting dispatch and waits for prerequisites.
- Feedback into subsequent S1 behaviour: Board shows wait reason; dispatch resumes when interfering work ends or dependencies land, changing subsequent worker start and available code.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: Commitments describe concrete shared-code interference and prerequisites; dispatch consumes them to prevent this disturbance.

## S3 — Inside-and-now control

- State: P
- Function: Parent project-wide regulation of current commitments and worker priorities.
- Disturbance / variety regulated: Stuck cards, cost, failures and competing work.
- Decisive decision or feedback right: Choose relative priorities, queue or defer project work and intervene in failed or reviewing commitments from current board view.
- Decision owner: Project operator in human-controlled mode.
- Supporting / enforcement mechanisms: Board and Team view, assistant-mediated actions, scheduler and limits.
- Closure path: Operator inspects statuses and costs, edits priorities/queue or sends corrective requests; persistent fields govern subsequent selection and resumed work.
- Boundary reachability: Shipped serve UI and chat expose live card status, priority, queue and correction actions; worker consumes those fields.
- Why this is / is not agent-owned: Human chooses commitments/priority; deterministic dispatch enforces them. Chat prompt requires human direction; standing goals generate cards but autonomous current-control discretion beyond that is not established.
- Evidence: [README.md](https://github.com/lucianodiisouza/harnaissance/blob/e0afd561659ca30c637be2b162120ecfd66d588c/README.md#L203-L229); [README.md](https://github.com/lucianodiisouza/harnaissance/blob/e0afd561659ca30c637be2b162120ecfd66d588c/README.md#L242-L275); [crates/harn/src/assistant.rs](https://github.com/lucianodiisouza/harnaissance/blob/e0afd561659ca30c637be2b162120ecfd66d588c/crates/harn/src/assistant.rs#L493-L539); [crates/harn/src/serve.rs](https://github.com/lucianodiisouza/harnaissance/blob/e0afd561659ca30c637be2b162120ecfd66d588c/crates/harn/src/serve.rs#L2958-L2988); [crates/harn/src/serve.rs](https://github.com/lucianodiisouza/harnaissance/blob/e0afd561659ca30c637be2b162120ecfd66d588c/crates/harn/src/serve.rs#L6955-L7004); [crates/harn/src/serve.rs](https://github.com/lucianodiisouza/harnaissance/blob/e0afd561659ca30c637be2b162120ecfd66d588c/crates/harn/src/serve.rs#L860-L897)
- Basis: structural
- Confidence: high
- Caveats: One project board, not the whole hosting institution.

- Whole-system current view: Board and Team view cover all project cards, worker load, running activity, Ready, failures, review and progress.
- Current-control decision scope: Project-wide commitment order, priority and intervention in nonterminal work, with scheduler applying decisions.

## S3* — Complementary audit

- State: A
- Function: Separate reviewer judges real worktree changes against task criteria after ordinary checks.
- Disturbance / variety regulated: Incorrect completion claims and defects missed by checks.
- Decisive decision or feedback right: Approve or issue concrete changes-required findings.
- Decision owner: Separately invoked reviewer agent.
- Supporting / enforcement mechanisms: Fresh session, base/diff instructions, separate role, round/cost caps and landing gate.
- Closure path: Reviewer verdict is parsed and logged; changes verdict goes to implementer; autopilot requires approval before landing.
- Boundary reachability: Review-enabled mode invokes reviewer from normal successful-check run path; autopilot landing requires it.
- Why this is / is not agent-owned: Reviewer chooses findings from actual diff/code, not a predetermined check result.
- Evidence: [crates/harn/src/run.rs](https://github.com/lucianodiisouza/harnaissance/blob/e0afd561659ca30c637be2b162120ecfd66d588c/crates/harn/src/run.rs#L807-L869); [crates/harn/src/run.rs](https://github.com/lucianodiisouza/harnaissance/blob/e0afd561659ca30c637be2b162120ecfd66d588c/crates/harn/src/run.rs#L952-L970); [crates/harn/src/run.rs](https://github.com/lucianodiisouza/harnaissance/blob/e0afd561659ca30c637be2b162120ecfd66d588c/crates/harn/src/run.rs#L1004-L1055); [README.md](https://github.com/lucianodiisouza/harnaissance/blob/e0afd561659ca30c637be2b162120ecfd66d588c/README.md#L244-L257)
- Basis: structural
- Confidence: high
- Caveats: Read-only is a role instruction, not proof of OS isolation; separate session/role does not imply distinct weights.

- Claim being audited: Completed change satisfies task and acceptance criteria.
- Ordinary reporting path: Implementer result, checks, status and run summary.
- Complementary access path: Fresh reviewer reads actual worktree and git diff against base.
- Independence boundary: Separate reviewer invocation with resume None; instructed not to edit. Model/provider may coincide.
- Who acts on findings: Controller sends comments into another implementer attempt; configured autonomous landing requires approval.

## S4 — Outside-and-then intelligence

- State: ?
- Function: Prospective adaptation is plausible but not conclusively adjudicated.
- Disturbance / variety regulated: Recurring failures and changed capabilities of new releases.
- Decisive decision or feedback right: Memory reviewer chooses lessons; operator triggers version update with optional benchmark gate.
- Decision owner: Model for lesson extraction and operator for update initiation; qualifying S4 owner not established.
- Supporting / enforcement mechanisms: Project memory, context retrieval, benchmarks and update validation.
- Closure path: Lessons enter later worker context; update gate can permit/block new runtime revision. Outside-and-then adaptation rather than internal learning/maintenance remains unresolved.
- Why this is / is not agent-owned: Model chooses lessons, but external distinction and organizational adaptation decision need stronger boundary evidence.
- Evidence: [crates/harn/src/memory.rs](https://github.com/lucianodiisouza/harnaissance/blob/e0afd561659ca30c637be2b162120ecfd66d588c/crates/harn/src/memory.rs#L468-L530); [crates/harn/src/serve.rs](https://github.com/lucianodiisouza/harnaissance/blob/e0afd561659ca30c637be2b162120ecfd66d588c/crates/harn/src/serve.rs#L5283-L5295); [crates/harn/src/run.rs](https://github.com/lucianodiisouza/harnaissance/blob/e0afd561659ca30c637be2b162120ecfd66d588c/crates/harn/src/run.rs#L355-L374); [README.md](https://github.com/lucianodiisouza/harnaissance/blob/e0afd561659ca30c637be2b162120ecfd66d588c/README.md#L159-L171); [README.md](https://github.com/lucianodiisouza/harnaissance/blob/e0afd561659ca30c637be2b162120ecfd66d588c/README.md#L240-L240); [README.md](https://github.com/lucianodiisouza/harnaissance/blob/e0afd561659ca30c637be2b162120ecfd66d588c/README.md#L675-L685)
- Basis: unknown
- Confidence: low
- Caveats: Specific shipped update/benchmark and cross-run memory paths need deeper review.

## S5 — Policy and identity

- State: ?
- Function: Parent-confirmed brief changes govern future work but identity-level closure remains unresolved.
- Disturbance / variety regulated: Scope ambiguity and product-level decisions.
- Decisive decision or feedback right: Operator confirms scope; assistant produces brief-writing card.
- Decision owner: Operator for confirmed brief; qualifying ultimate-policy owner not established.
- Supporting / enforcement mechanisms: Brief action, card creation, planner context.
- Closure path: Confirmed brief is written by a card and read in planning; uncertain whether matter concerns producing organization identity rather than product specification.
- Why this is / is not agent-owned: Assistant is constrained by parent confirmation.
- Evidence: [crates/harn/src/assistant.rs](https://github.com/lucianodiisouza/harnaissance/blob/e0afd561659ca30c637be2b162120ecfd66d588c/crates/harn/src/assistant.rs#L503-L539); [crates/harn/src/serve.rs](https://github.com/lucianodiisouza/harnaissance/blob/e0afd561659ca30c637be2b162120ecfd66d588c/crates/harn/src/serve.rs#L2990-L3022); [crates/harn/src/planner.rs](https://github.com/lucianodiisouza/harnaissance/blob/e0afd561659ca30c637be2b162120ecfd66d588c/crates/harn/src/planner.rs#L225-L229); [crates/harn/src/run.rs](https://github.com/lucianodiisouza/harnaissance/blob/e0afd561659ca30c637be2b162120ecfd66d588c/crates/harn/src/run.rs#L366-L374)
- Basis: unknown
- Confidence: low
- Caveats: Product brief is not automatically ultimate organizational policy.

## Recursion

Project board coordinates card-level units; server-wide capacity is an enclosing constraint. Worker, planner and reviewer roles are not assumed separate viable systems.

## Variety and escalation

Check errors and reviewer findings return to implementers, overlapping work is deferred, and usage/cost limits constrain dispatch. ASK questions return to operator; task-level approval is not automatically S5.

## Evidence gaps

Pinned source review only; no live provider execution or independent secondary audit. S4 external/future distinction and ownership in scheduled bench/update/memory paths remain unresolved; S5 producing-organization policy versus product brief closure remains unresolved. Standing goal current-control discretion beyond backlog refill is not credited. No upstream source redistribution.
