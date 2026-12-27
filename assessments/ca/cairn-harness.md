---
harness_id: cairn-harness
project_name: Cairn Harness
repository: https://github.com/olegmarchan/cairn-harness
review_ref: da1359626d966c97167570815cbadda4c37015a9
reviewed_at: 2026-12-27
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: A
autonomy_s3: A(P)
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---

# Cairn Harness

## Review boundary

- System in focus: Cairn project-local task orchestrator with installed planner guidance, task graph and worker execution.
- Purpose and identity: Implement a multi-task project via verifiable worktree tasks and fresh-context handoffs, then deliver local integration.
- Relevant environment: A local Git repo and task worktrees, external supported coding CLI/model, planner or human operator, SQLite graph and verification commands.
- Standard-distribution boundary: Bundled launcher, CLI, project initialization/guidance, task graph store, worker adapters and hooks, verifier/local integration, inspection surfaces.
- Credited operating / distribution surfaces: Project-local planner mode using installed instructions and actual CLI; headless worker flow; direct human operator/recovery mode.
- Adjacent first-party surfaces excluded from ownership: External provider internals, project-supplied check logic, final main/push decisions outside local integration, example fake worker implementation as test fixture.
- First-party operating / deployment modes considered: Planner-led and manual operation, Claude Code/Copilot/CodeMie Claude or configured command adapter, verified workers and handoff recovery.
- Recursion level: One project graph and its live fleet, with per-task worker cells at the subordinate scope.
- Reviewed revision: da1359626d966c97167570815cbadda4c37015a9
- Observation date: 2026-12-27
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Project initialization installs a planner bootstrap and managed skill with specific commands for scheduling and recovery. The planner or operator writes a dependency graph and executable task checks. Runner claims ready tasks with leases, creates/reuses task worktrees, supplies a graph-derived brief and launches a configured agent CLI. Post-tool and stop hooks encourage handoff and bound continuation. A worker records commits, notes, subtask decisions, handoff or a completion claim. After exit, runner ingests work, runs configured verification and merges eligible branches into a separate integration worktree, then verifies there too. A conflict or failed check becomes graph feedback for new work. Readiness is recomputed from dependencies and leases. Task views and logs feed follow-up decisions.

Primary architecture sources: [orch/guidance.py](https://github.com/olegmarchan/cairn-harness/blob/da1359626d966c97167570815cbadda4c37015a9/orch/guidance.py) · [orch/cli.py](https://github.com/olegmarchan/cairn-harness/blob/da1359626d966c97167570815cbadda4c37015a9/orch/cli.py) · [orch/runner.py](https://github.com/olegmarchan/cairn-harness/blob/da1359626d966c97167570815cbadda4c37015a9/orch/runner.py) · [orch/agents.py](https://github.com/olegmarchan/cairn-harness/blob/da1359626d966c97167570815cbadda4c37015a9/orch/agents.py) · [orch/store.py](https://github.com/olegmarchan/cairn-harness/blob/da1359626d966c97167570815cbadda4c37015a9/orch/store.py) · [orch/brief.py](https://github.com/olegmarchan/cairn-harness/blob/da1359626d966c97167570815cbadda4c37015a9/orch/brief.py) · [orch/ctx.py](https://github.com/olegmarchan/cairn-harness/blob/da1359626d966c97167570815cbadda4c37015a9/orch/ctx.py) · [orch/gitops.py](https://github.com/olegmarchan/cairn-harness/blob/da1359626d966c97167570815cbadda4c37015a9/orch/gitops.py) · [orch/viz.py](https://github.com/olegmarchan/cairn-harness/blob/da1359626d966c97167570815cbadda4c37015a9/orch/viz.py).

## Operational model

Models choose project decomposition and actual code changes. A worker judges what to carry forward to a fresh session or whether to introduce a blocking subtask. Parent coordination/control changes graph structure and reactivates recoverable work. Lease and worktree isolation implement authority boundaries. Test command outcomes constrain integration and are returned as task evidence.

## S1 — Operations

- State: A
- Function: Transform bounded repo tasks into code changes, verifiable commits and updated graph state.
- Disturbance / variety regulated: Different code states, test outputs, incomplete work and context pressure.
- Decisive decision or feedback right: Worker decides investigation and implementation, what evidence to commit or hand over, and when to claim completion.
- Decision owner: Model in a supported headless worker, reached through the first-party adapter and brief.
- Supporting / enforcement mechanisms: Worktree checkout, task intent, CLI tools, leases, context hooks, verifier and local integration.
- Closure path: Planner creates task; runner prepares worktree and launches model; model works and writes task state; runner observes, tests, integrates or returns failure/handoff to a fresh model.
- Boundary reachability: The first-party runner supplies brief, actual workspace and explicit CLI adapter calls. This route is supported for production backends and mockable with command adapter.
- Why this is / is not agent-owned: Removing the worker model leaves deterministic graph/run infrastructure without a code solution or substantive handoff decisions.
- Evidence: [orch/runner.py#L169-L210](https://github.com/olegmarchan/cairn-harness/blob/da1359626d966c97167570815cbadda4c37015a9/orch/runner.py#L169-L210) · [orch/agents.py](https://github.com/olegmarchan/cairn-harness/blob/da1359626d966c97167570815cbadda4c37015a9/orch/agents.py) · [orch/brief.py](https://github.com/olegmarchan/cairn-harness/blob/da1359626d966c97167570815cbadda4c37015a9/orch/brief.py) · [orch/cli.py#L130-L160](https://github.com/olegmarchan/cairn-harness/blob/da1359626d966c97167570815cbadda4c37015a9/orch/cli.py#L130-L160) · [README.md](https://github.com/olegmarchan/cairn-harness/blob/da1359626d966c97167570815cbadda4c37015a9/README.md) · [tests/test_orch.py](https://github.com/olegmarchan/cairn-harness/blob/da1359626d966c97167570815cbadda4c37015a9/tests/test_orch.py)
- Basis: structural
- Confidence: high
- Caveats: Pinned source inspection; live provider execution was not performed.

## S2 — Coordination

- State: A
- Function: Prevent incompatible work on shared files/interfaces and revise inter-task ordering when independently produced work must combine.
- Disturbance / variety regulated: Parallel workers can make incompatible changes. Oversized tasks may also need another unit's outcome before continuing.
- Decisive decision or feedback right: Planner chooses file scopes/dependencies and safe parallelism. A worker can introduce a real blocking dependency when another deliverable is needed. A fresh worker decides how to reconcile recorded merge conflicts.
- Decision owner: Planner/worker models using the supplied graph policy, separate from deterministic leases and integration machinery.
- Supporting / enforcement mechanisms: File scope hints, dependency edges and merge mutex, isolated worktrees, conflict receipts and carried-forward briefs.
- Closure path: Planner identifies overlapping scopes and defines dependency order. A split adds a dependency from current to new task; runner waits until the subtask integrates before continuing. Integration conflicts are recorded and returned in the next brief so worker can reconcile.
- Boundary reachability: Managed planner guidance explicitly addresses two workers redesigning one file/interface and instructs exact graph operations. Worker-based subtask and integration feedback are wired in native CLI and runner.
- Why this is / is not agent-owned: The roles choose subdivisions and correction content. Deterministic readiness checks enforce those chosen relationships.
- Evidence: [orch/guidance.py#L39-L84](https://github.com/olegmarchan/cairn-harness/blob/da1359626d966c97167570815cbadda4c37015a9/orch/guidance.py#L39-L84) · [orch/cli.py#L58-L76](https://github.com/olegmarchan/cairn-harness/blob/da1359626d966c97167570815cbadda4c37015a9/orch/cli.py#L58-L76) · [orch/store.py#L146-L181](https://github.com/olegmarchan/cairn-harness/blob/da1359626d966c97167570815cbadda4c37015a9/orch/store.py#L146-L181) · [orch/brief.py](https://github.com/olegmarchan/cairn-harness/blob/da1359626d966c97167570815cbadda4c37015a9/orch/brief.py) · [orch/runner.py#L233-L296](https://github.com/olegmarchan/cairn-harness/blob/da1359626d966c97167570815cbadda4c37015a9/orch/runner.py#L233-L296) · [tests/test_orch.py](https://github.com/olegmarchan/cairn-harness/blob/da1359626d966c97167570815cbadda4c37015a9/tests/test_orch.py)
- Basis: structural
- Confidence: high
- Caveats: Offline tests witness graph and handoff mechanics. No new live conflict-resolution run with a provider.
- Distinct S1 units: Worker sessions on different graph tasks and distinct worktrees own code outcomes with separate verification contracts.
- Inter-S1 disturbance: Overlapping edits or incompatible interface assumptions cause integration conflicts or failed combined checks.
- Attenuating coordination relation: Planner maps conflicts to file scopes and directed dependencies, and a worker can split off prerequisite work. The runner captures actual integration conflict data.
- Feedback into subsequent S1 behaviour: A waiting task becomes runnable only after dependencies are integrated. Fresh briefings include merged dependency work and conflict evidence, which the model uses during reconciliation.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The mode is designed to keep conflicting contributions from proceeding as independent work and to rework actual conflicting changes after local integration.

## S3 — Inside-and-now control

- State: A(P)
- Function: Control current project execution commitments and worker capacity during blocked or incomplete graph operation.
- Disturbance / variety regulated: Stuck tasks, repeated handoffs, active claims, failures and coupled work that must be rescheduled.
- Decisive decision or feedback right: Choose whether to repair work or scope, reset/release a blocked task, introduce smaller work and choose the next execution allocation instead of repeating an unchanged attempt.
- Decision owner: In installed mode the separate planner model chooses interventions. In direct operator mode the parent project operator chooses recovery and runs the graph.
- Supporting / enforcement mechanisms: Live graph/list/show/brief views, status and claim tracking, retry caps, reset/reap, dependency data and runtime parallelism setting.
- Closure path: Inspect the whole current graph plus failed checks/logs, decide repair or scope adjustment, persist graph/branch change and reset or rerun, then ready-task selection and delegated work use updated conditions.
- Boundary reachability: Initialization writes bundled planner orchestration instructions and named built-in paths. README separately supports an operator inspecting and repairing stuck work, reset and restart. In both paths the native graph/runner closes the return.
- Why this is / is not agent-owned: The choice of scope, intervention and resource commitment belongs to the planner or operator, while the lease, scheduler and bounds implement it.
- Evidence: [orch/guidance.py#L35-L147](https://github.com/olegmarchan/cairn-harness/blob/da1359626d966c97167570815cbadda4c37015a9/orch/guidance.py#L35-L147) · [orch/guidance.py#L152-L179](https://github.com/olegmarchan/cairn-harness/blob/da1359626d966c97167570815cbadda4c37015a9/orch/guidance.py#L152-L179) · [orch/cli.py#L163-L222](https://github.com/olegmarchan/cairn-harness/blob/da1359626d966c97167570815cbadda4c37015a9/orch/cli.py#L163-L222) · [orch/runner.py](https://github.com/olegmarchan/cairn-harness/blob/da1359626d966c97167570815cbadda4c37015a9/orch/runner.py) · [orch/viz.py](https://github.com/olegmarchan/cairn-harness/blob/da1359626d966c97167570815cbadda4c37015a9/orch/viz.py) · [README.md](https://github.com/olegmarchan/cairn-harness/blob/da1359626d966c97167570815cbadda4c37015a9/README.md)
- Basis: structural
- Confidence: medium
- Caveats: Planner ownership depends on launching the documented model/CLI with the installed managed guidance. The operator path is a separate choice of owner, not a simultaneous second controller.
- Whole-system current view: Task graph exposes active and ready claims, dependencies, worktree/verification state, stuck tasks and repeated handoffs. Logs and briefs provide evidence for recovery.
- Current-control decision scope: The planner or direct project operator can alter the work graph/recovery plan, reset after fixing the blocking cause, and recommit a selected worker allocation through orch run.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Planner model in installed first-party guidance mode | Current graph reveals blocked, overlapping or overlarge commitments | Inspect active view and take concrete repair/graph/reset/run actions, then workers execute revised graph | [orch/guidance.py#L39-L147](https://github.com/olegmarchan/cairn-harness/blob/da1359626d966c97167570815cbadda4c37015a9/orch/guidance.py#L39-L147) · [orch/cli.py](https://github.com/olegmarchan/cairn-harness/blob/da1359626d966c97167570815cbadda4c37015a9/orch/cli.py) · [orch/runner.py](https://github.com/olegmarchan/cairn-harness/blob/da1359626d966c97167570815cbadda4c37015a9/orch/runner.py) |
| Parent (`P`) | Direct project operator | Interrupted or stuck work requires discretionary recommitment | Read graph and failed evidence, repair work or scope, reset and select new runner allocation | [README.md](https://github.com/olegmarchan/cairn-harness/blob/da1359626d966c97167570815cbadda4c37015a9/README.md) · [orch/cli.py#L163-L222](https://github.com/olegmarchan/cairn-harness/blob/da1359626d966c97167570815cbadda4c37015a9/orch/cli.py#L163-L222) · [orch/viz.py](https://github.com/olegmarchan/cairn-harness/blob/da1359626d966c97167570815cbadda4c37015a9/orch/viz.py) |

## S3* — Complementary audit

- State: —
- Function: Potential complementary audit of an otherwise trusted completion claim and directed corrective return.
- Disturbance / variety regulated: A worker's positive claim may disagree with actual files or behavior after merging with another worker.
- Decisive decision or feedback right: Runner executes a separate fixed command in task and integration contexts and mechanically acts on exit status. No autonomous, complementary judgment role beyond routine checking is supplied.
- Decision owner: The planner/operator supplies verification commands. Runtime runs them, and workers resolve returned failures.
- Supporting / enforcement mechanisms: Task and integration worktrees, `--verify`, result and conflict records, rollback, failure briefing.
- Closure path: Failed checks or conflict are written to graph and supplied to a subsequent worker. Final managed planner review inspects integration and reports project checks.
- Boundary reachability: Runner directly tests artifacts where configured. Omission of verify allows the completion claim itself, as recorded in source.
- Why this is / is not agent-owned: Separate worktree checks provide evidence beyond self-report, but remain routine task acceptance/integration checks. No supplied audit-specific actor or complementary inspection procedure is implemented.
- Evidence: [orch/runner.py#L233-L296](https://github.com/olegmarchan/cairn-harness/blob/da1359626d966c97167570815cbadda4c37015a9/orch/runner.py#L233-L296) · [orch/guidance.py#L108-L147](https://github.com/olegmarchan/cairn-harness/blob/da1359626d966c97167570815cbadda4c37015a9/orch/guidance.py#L108-L147) · [orch/brief.py](https://github.com/olegmarchan/cairn-harness/blob/da1359626d966c97167570815cbadda4c37015a9/orch/brief.py) · [orch/cli.py](https://github.com/olegmarchan/cairn-harness/blob/da1359626d966c97167570815cbadda4c37015a9/orch/cli.py) · [tests/test_orch.py](https://github.com/olegmarchan/cairn-harness/blob/da1359626d966c97167570815cbadda4c37015a9/tests/test_orch.py)
- Basis: structural
- Confidence: high
- Caveats: Pinned source inspection; live provider execution was not performed.

### Absence scope

- Surfaces inspected: Task and integration checks, failure receipts, read-only graph views, managed final review and worker recovery.
- Plausible first-party paths checked: Checked whether verification or final review is a complementary audit owner with a distinct audit evidence source and returned judgment, beyond ordinary accepted-product testing.
- Why no material first-party path remains: Configured tests and final integration inspection make up routine verification. The graph provides records but no shipped discretionary audit-specific constructor or actor.

## S4 — Outside-and-then intelligence

- State: —
- Function: Potential future-oriented sensing and adoption of durable new operational capability.
- Disturbance / variety regulated: Later projects, provider changes and persistent task difficulties.
- Decisive decision or feedback right: Workers and planner adjust current project tasks after handoffs and failures. No external/future distinction leads to adoption of new harness capability.
- Decision owner: Planner/operator chooses current execution. Developers configure adapter capabilities.
- Supporting / enforcement mechanisms: Fresh sessions, persisted graph notes, split thresholds, adapter and model options.
- Closure path: Notes inform next work on the same local task graph. A new arbitrary project or adapter changes through setup rather than an intelligence feedback path.
- Boundary reachability: Handoff and planner instructions reconstruct current work. Config loads selected worker backends.
- Why this is / is not agent-owned: Fresh access to old facts and changes to present scope do not themselves constitute an outside-and-then adaptation loop.
- Evidence: [orch/brief.py](https://github.com/olegmarchan/cairn-harness/blob/da1359626d966c97167570815cbadda4c37015a9/orch/brief.py) · [orch/guidance.py](https://github.com/olegmarchan/cairn-harness/blob/da1359626d966c97167570815cbadda4c37015a9/orch/guidance.py) · [orch/runner.py](https://github.com/olegmarchan/cairn-harness/blob/da1359626d966c97167570815cbadda4c37015a9/orch/runner.py) · [orch/agents.py](https://github.com/olegmarchan/cairn-harness/blob/da1359626d966c97167570815cbadda4c37015a9/orch/agents.py) · [orch/project.py](https://github.com/olegmarchan/cairn-harness/blob/da1359626d966c97167570815cbadda4c37015a9/orch/project.py)
- Basis: structural
- Confidence: high
- Caveats: Pinned source inspection; live provider execution was not performed.

### Absence scope

- Surfaces inspected: Handoff graph, old-attempt/fact notes, planner recovery, backlog split and adapter choices.
- Plausible first-party paths checked: Checked for an external sensing mechanism that plans alternatives and adopts new reusable capability.
- Why no material first-party path remains: Feedback is scoped to current task execution and retries, or comes from user-supplied configuration. No future-capability adoption path is shipped.

## S5 — Policy and identity

- State: —
- Function: Potential ultimate authority resolution of disputed identity or foundational policy.
- Disturbance / variety regulated: Conflicting product requirements or permission to move final work into public/main branch.
- Decisive decision or feedback right: Managed guidance asks the user to clarify ambiguous product choices and approve main/push. No specific policy issue adjudication and return governs harness identity.
- Decision owner: User authorizes task/product choices and final integration scope; managed project guidance defines the workflow.
- Supporting / enforcement mechanisms: Project policy text, isolated branch and conditional handoff/recovery workflow.
- Closure path: User answers requirement questions or approves a final operational merge. Returned instructions are scope/acceptance decisions within the project.
- Boundary reachability: Planner guidance is installed and includes user approval points but has no first-party process for authoritative identity-level decisions.
- Why this is / is not agent-owned: Providing a requirement or permission to integrate the product is operational governance at this boundary.
- Evidence: [orch/guidance.py](https://github.com/olegmarchan/cairn-harness/blob/da1359626d966c97167570815cbadda4c37015a9/orch/guidance.py) · [orch/brief.py](https://github.com/olegmarchan/cairn-harness/blob/da1359626d966c97167570815cbadda4c37015a9/orch/brief.py) · [orch/project.py](https://github.com/olegmarchan/cairn-harness/blob/da1359626d966c97167570815cbadda4c37015a9/orch/project.py) · [README.md](https://github.com/olegmarchan/cairn-harness/blob/da1359626d966c97167570815cbadda4c37015a9/README.md)
- Basis: structural
- Confidence: high
- Caveats: Pinned source inspection; live provider execution was not performed.

### Absence scope

- Surfaces inspected: Planner ownership rules, explicit ambiguous-product prompts and final approval boundary.
- Plausible first-party paths checked: Checked whether user consent resolves a change of governing purpose/identity rather than requirements or integration.
- Why no material first-party path remains: Supported human decisions concern project work, with no supplied ultimate policy mechanism and returned governance rule.

## Recursion

Project coordination and current control are assessed above separately scoped productive task worktrees. A worktree or resumed session is not an independently viable nested organization.

## Variety and escalation

Leases, dependency ordering, worktree isolation, context handoffs, command checks and merge serialization attenuate concurrency and failures. Agents and the operator can choose recovery from graph evidence. Stuck notifications support intervention; no separately governed system-wide algedonic channel was observed.

## Evidence gaps

Pinned source and 34/34 offline tests with a scripted worker covered the mechanics of claims, handoff, split, integration and failing checks. No new live provider or real-headless-agent test was run. Model ownership is source-based in the documented modes. Production adapter and project command isolation were not independently validated.
