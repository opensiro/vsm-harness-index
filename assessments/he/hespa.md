---
harness_id: hespa
project_name: Hespa
repository: https://github.com/rawprogress/hespa
review_ref: 48d98ee2377002232c96cf79edfbd1c2dd4ecd45
reviewed_at: 2026-12-08
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: A
autonomy_s3: C(P)
autonomy_s3_star: A
autonomy_s4: A(P)
autonomy_s5: —
---
# Hespa

## Review boundary

- System in focus: Hespa daemon's multi-bot engineering and adaptation organization.
- Purpose and identity: Deliver project work using native agent CLI sessions, coordinating across sessions and improving reusable bot capabilities.
- Relevant environment: Local repositories, native agent CLI engines, operator, forge, user corrections and tool environment.
- Standard-distribution boundary: Rust daemon, native engine adapters, bundled CLI/TUI/Web/MCP surfaces and scheduled evolution. External engines provide operational discretion but their unrelated internal functions are not credited.
- Credited operating / distribution surfaces: crates/hespa-daemon, hespa-engine, hespa-cli, hespa-proto, hespa-memory, bundled client surfaces; epic, Kanban, review and evolution.
- Adjacent first-party surfaces excluded from ownership: development CI, tests, replay fixtures, contributor and release activity. Layer-B code variants are not treated as automatically deployed into Hespa.
- First-party operating / deployment modes considered: Native CLI bots, epic/isolated Kanban workers with reviewer, operator-managed board, trusted Layer-A evolution with auto-confirm on or off, shared user core, scheduled jobs.
- Recursion level: Board/bot collective for project delivery; Layer-A adapts the operational capabilities of constituent bots in that collective.
- Reviewed revision: 48d98ee2377002232c96cf79edfbd1c2dd4ecd45
- Observation date: 2026-12-08
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Rust daemon owns durable SQLite state and launches native CLI subprocesses with a harness MCP endpoint and supplemental note. Epic planning creates Kanban DAG cards; daemon dispatches ready workers with per-bot concurrency and worktrees, tracks goals, launches separate review sessions and accepts status decisions. Operator clients can inspect and change board commitments and resume blocked tasks. Evolution mines logged friction, uses a fresh reflective agent to propose skill/context/memory artifacts and either auto-promotes or waits for operator review; subsequent workspace/persona changes and Pareto rollback affect future operations. See [README.md](https://github.com/rawprogress/hespa/blob/48d98ee2377002232c96cf79edfbd1c2dd4ecd45/README.md), [crates/hespa-daemon/src/manager.rs](https://github.com/rawprogress/hespa/blob/48d98ee2377002232c96cf79edfbd1c2dd4ecd45/crates/hespa-daemon/src/manager.rs), [crates/hespa-daemon/src/kanban.rs](https://github.com/rawprogress/hespa/blob/48d98ee2377002232c96cf79edfbd1c2dd4ecd45/crates/hespa-daemon/src/kanban.rs), [crates/hespa-daemon/src/evolution/agent_evo.rs](https://github.com/rawprogress/hespa/blob/48d98ee2377002232c96cf79edfbd1c2dd4ecd45/crates/hespa-daemon/src/evolution/agent_evo.rs).

## Operational model

Individual assigned task sessions are S1 delivery cells. The architect creates dependency-aware isolated work; actual dispatch is deterministic. A board-wide agent controller is composable through task observation and specific commitment tools, rather than an automatically closed ongoing management actor. Separate reviewer judgment routes to workers and board completion. Layer-A reflection changes future bot capabilities under either automatic or operator-approved activation. Shared user core principally stores durable preferences and context.
## S1 — Operations
- State: A
- Function: Deliver assigned project work through native CLI agent sessions.
- Disturbance / variety regulated: Task-specific implementation and tool feedback, execution failures and completion conditions.
- Decisive decision or feedback right: The assigned native model selects actions, observes tool results and revises its work.
- Decision owner: Agent operating in the assigned Hespa bot session.
- Supporting / enforcement mechanisms: Worktree dispatch, native engine process, task MCP, goal and quality gates.
- Closure path: Task prompt → model/tool iterations → artifacts and completion or blocker report → board state.
- Boundary reachability: Native bot sessions are launched through the shipped daemon and engine factory.
- Why this is / is not agent-owned: The model chooses the operative actions; the daemon supplies and enforces the execution context.
- Evidence: [manager.rs](https://github.com/rawprogress/hespa/blob/48d98ee2377002232c96cf79edfbd1c2dd4ecd45/crates/hespa-daemon/src/manager.rs#L2597-L2705), [kanban.rs](https://github.com/rawprogress/hespa/blob/48d98ee2377002232c96cf79edfbd1c2dd4ecd45/crates/hespa-daemon/src/kanban.rs#L143-L287), [completion](https://github.com/rawprogress/hespa/blob/48d98ee2377002232c96cf79edfbd1c2dd4ecd45/crates/hespa-daemon/src/mcp.rs#L1579-L1634).
- Basis: Source-backed native CLI integration.
- Confidence: High.
- Caveats: No live execution; native engine internals not independently credited.

## S2 — Coordination
- State: A
- Function: Coordinate dependent and potentially interfering implementation tasks.
- Disturbance / variety regulated: Concurrent writes to shared workspaces and dependent consumers starting before producers finish.
- Decisive decision or feedback right: Architect agent selects concrete task decomposition and dependency edges based on repository structure.
- Decision owner: Architect model in epic planning.
- Supporting / enforcement mechanisms: Parent IDs, isolated worktrees, serialization of shared bot CWD, dependency-aware dispatch.
- Closure path: Agent-selected DAG → ready dispatch → parent completion → dependent task promotion and launch.
- Boundary reachability: Shipped epic planning, Kanban dispatch and completion paths.
- Why this is / is not agent-owned: Dependency and task decomposition decisions are model-owned; readiness and isolation enforcement are deterministic.
- Distinct S1 units: Individual assigned bot task sessions.
- Inter-S1 disturbance: Competing workspace writes and dependencies between task outputs.
- Attenuating coordination relation: Agent-selected dependency edges and isolated execution.
- Feedback into subsequent S1 behaviour: Completion of the upstream task releases downstream execution; shared CWD serialization prevents simultaneous writes.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: Dependencies encode substantive implementation ordering and workspace isolation attenuates interference.
- Evidence: [epic planner](https://github.com/rawprogress/hespa/blob/48d98ee2377002232c96cf79edfbd1c2dd4ecd45/crates/hespa-daemon/src/manager_v5.rs#L1012-L1083), [dispatch](https://github.com/rawprogress/hespa/blob/48d98ee2377002232c96cf79edfbd1c2dd4ecd45/crates/hespa-daemon/src/kanban.rs#L45-L210), [promotion](https://github.com/rawprogress/hespa/blob/48d98ee2377002232c96cf79edfbd1c2dd4ecd45/crates/hespa-daemon/src/db/kanban.rs#L472-L520), [completion propagation](https://github.com/rawprogress/hespa/blob/48d98ee2377002232c96cf79edfbd1c2dd4ecd45/crates/hespa-daemon/src/manager_v5.rs#L787-L807).
- Basis: Source-backed agent-selected coordination.
- Confidence: High.
- Caveats: No automatic resolution of arbitrary merge conflicts; worktree isolation does not guarantee semantic compatibility.

## S3 — Control
- State: C(P)
- Function: Observe and intervene in current board-wide operational commitments.
- Disturbance / variety regulated: Blocked tasks, assignment or scope mismatch, progress and dependency bottlenecks.
- Decisive decision or feedback right: Select intervention, task commitment or reassignment in response to current board evidence.
- Decision owner: Composable supervisory agent or operator in the parent mode.
- Supporting / enforcement mechanisms: Kanban list/show/create, task artifacts/comments, scoped block/complete rights, authenticated board update and reply.
- Closure path: Board observation → commitment or intervention decision → board/task mutation or operator reply → dispatch and resumed worker behaviour.
- Boundary reachability: Native MCP board operations and authenticated operator board API.
- Why this is / is not agent-owned: The shipped primitives are function-specific, but a continuously responsible board-wide supervisory agent and its full rights are not closed by default. The operator can close the loop.
- Whole-system current view: Board task statuses, dependencies, assignments, artifacts and comments.
- Current-control decision scope: Create intervention tasks; assigned/reviewer rights to block or complete; operator can change assignments, scope and status and resume blocked work.
- Evidence: [MCP board](https://github.com/rawprogress/hespa/blob/48d98ee2377002232c96cf79edfbd1c2dd4ecd45/crates/hespa-daemon/src/mcp.rs#L1402-L1564), [scoped block](https://github.com/rawprogress/hespa/blob/48d98ee2377002232c96cf79edfbd1c2dd4ecd45/crates/hespa-daemon/src/mcp.rs#L1634-L1671), [operator API](https://github.com/rawprogress/hespa/blob/48d98ee2377002232c96cf79edfbd1c2dd4ecd45/crates/hespa-daemon/src/server.rs#L1472-L1580), [reply and resume](https://github.com/rawprogress/hespa/blob/48d98ee2377002232c96cf79edfbd1c2dd4ecd45/crates/hespa-daemon/src/manager_v5.rs#L695-L757).
- Basis: Source-backed composable control and parent closure.
- Confidence: Moderate.
- Caveats: Initial epic decomposition is not evidence of continuous autonomous whole-board control; MCP rights are scoped.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`C`) | Composed supervisory agent | Board observations | Add intervention commitment or exercise assigned task rights; actor and mandate require composition | [MCP board](https://github.com/rawprogress/hespa/blob/48d98ee2377002232c96cf79edfbd1c2dd4ecd45/crates/hespa-daemon/src/mcp.rs#L1402-L1564) |
| Parent (`P`) | Operator | Board deviation or blocked task | Update task or send decision and resume worker | [operator API](https://github.com/rawprogress/hespa/blob/48d98ee2377002232c96cf79edfbd1c2dd4ecd45/crates/hespa-daemon/src/server.rs#L1472-L1580), [resume](https://github.com/rawprogress/hespa/blob/48d98ee2377002232c96cf79edfbd1c2dd4ecd45/crates/hespa-daemon/src/manager_v5.rs#L695-L757) |

## S3* — Audit
- State: A
- Function: Obtain complementary examination of worker changes independent of ordinary worker reporting.
- Disturbance / variety regulated: Defects and unsupported completion claims in implementation work.
- Decisive decision or feedback right: Inspect changes, decide approval or findings, and return corrective feedback.
- Decision owner: Separate configured reviewer bot in its own session.
- Supporting / enforcement mechanisms: Review dispatch, worktree diff extraction, comments, bot messages, completion and block tools.
- Closure path: Worker quality gates → review state → separate reviewer examines actual changes → approval/completion or findings returned to worker.
- Boundary reachability: Native cross-engine review path with reviewer configured.
- Why this is / is not agent-owned: The reviewer model decides findings and approval, not the deterministic gate.
- Claim being audited: Worker completion and correctness of implementation.
- Ordinary reporting path: Worker status, artifacts and gate results.
- Complementary access path: Reviewer receives actual full changes/diff from the worker worktree, with separate session context.
- Independence boundary: Distinct reviewer bot/thread, optionally different engine; shared filesystem, not an enforced read-only sandbox.
- Who acts on findings: Reviewer can complete, block or return findings to coder via comment/message; coder revises.
- Evidence: [review dispatch](https://github.com/rawprogress/hespa/blob/48d98ee2377002232c96cf79edfbd1c2dd4ecd45/crates/hespa-daemon/src/kanban.rs#L288-L354), [review transition](https://github.com/rawprogress/hespa/blob/48d98ee2377002232c96cf79edfbd1c2dd4ecd45/crates/hespa-daemon/src/manager_v5.rs#L808-L865), [review decision rights](https://github.com/rawprogress/hespa/blob/48d98ee2377002232c96cf79edfbd1c2dd4ecd45/crates/hespa-daemon/src/mcp.rs#L1579-L1671).
- Basis: Source-backed distinct reviewer access and corrective path.
- Confidence: High.
- Caveats: Reviewer configuration is required; same-engine configuration is possible; diff extraction can fail; not every completion path is forced through review.

## S4 — Intelligence
- State: A(P)
- Function: Adapt future operational capability using observed user corrections and environmental execution friction.
- Disturbance / variety regulated: Repeated tool failures, quality-gate problems and corrections from users.
- Decisive decision or feedback right: Reflect on evidence and select durable skill, context or memory adaptations; optionally operator selects promotion.
- Decision owner: Reflective agent in automatic mode; operator in parent-confirmation mode.
- Supporting / enforcement mechanisms: Friction mining, scheduled reflection, candidate persistence, promotion into native persona/skill/memory, rollback of regressions.
- Closure path: Recorded friction → reflective agent proposes adaptation → auto-promotion or parent approval → native capability updates used by later sessions.
- Boundary reachability: Shipped Layer-A evolution job, native CLI/server promotion and selectable auto-confirm.
- Why this is / is not agent-owned: The model selects the adaptation content and candidate; automatic promotion executes that selection. Disabling auto-confirm transfers the promotion decision to the operator.
- External distinction: User corrections and tool-environment failures are recorded and mined from operational events.
- Future / prospective distinction: Reflection explicitly produces reusable changes for future work rather than merely repairing the current task.
- Adaptation option generated: Durable skill, context delta or memory fact.
- Path back into current capability / S3: Promotion changes native workspace skills, persona or active memory; later sessions consume those capabilities. Measured regression can trigger rollback.
- Evidence: [friction miner](https://github.com/rawprogress/hespa/blob/48d98ee2377002232c96cf79edfbd1c2dd4ecd45/crates/hespa-daemon/src/evolution/miner.rs), [reflection and candidate selection](https://github.com/rawprogress/hespa/blob/48d98ee2377002232c96cf79edfbd1c2dd4ecd45/crates/hespa-daemon/src/evolution/agent_evo.rs#L210-L528), [promotion](https://github.com/rawprogress/hespa/blob/48d98ee2377002232c96cf79edfbd1c2dd4ecd45/crates/hespa-daemon/src/evolution/agent_evo.rs#L613-L710), [scheduled job](https://github.com/rawprogress/hespa/blob/48d98ee2377002232c96cf79edfbd1c2dd4ecd45/crates/hespa-daemon/src/manager.rs#L1048-L1120), [auto-confirm](https://github.com/rawprogress/hespa/blob/48d98ee2377002232c96cf79edfbd1c2dd4ecd45/crates/hespa-daemon/src/manager.rs#L436-L449), [operator decision](https://github.com/rawprogress/hespa/blob/48d98ee2377002232c96cf79edfbd1c2dd4ecd45/crates/hespa-daemon/src/server.rs#L2121-L2140), [rollback](https://github.com/rawprogress/hespa/blob/48d98ee2377002232c96cf79edfbd1c2dd4ecd45/crates/hespa-daemon/src/evolution/pareto.rs#L155-L182).
- Basis: Source-backed prospective adaptation with selectable authority.
- Confidence: High.
- Caveats: No live demonstration of benefit. README approval framing differs from default automatic confirmation in implementation. Layer-B candidate branches and evaluator scores do not establish automatic deployment of new harness code.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Reflective model | Mined friction / scheduled evolution with auto-confirm enabled | Selected adaptation automatically promoted into later bot capability | [reflection and promotion](https://github.com/rawprogress/hespa/blob/48d98ee2377002232c96cf79edfbd1c2dd4ecd45/crates/hespa-daemon/src/evolution/agent_evo.rs#L420-L528) |
| Parent (`P`) | Operator | Pending candidate with auto-confirm disabled | Promote or reject; promotion updates native capability | [operator decision](https://github.com/rawprogress/hespa/blob/48d98ee2377002232c96cf79edfbd1c2dd4ecd45/crates/hespa-daemon/src/server.rs#L2121-L2140), [promotion](https://github.com/rawprogress/hespa/blob/48d98ee2377002232c96cf79edfbd1c2dd4ecd45/crates/hespa-daemon/src/evolution/agent_evo.rs#L613-L710) |

## S5 — Policy
- State: —
- Function: Resolve ultimate-policy and identity tensions for the whole harness.
- Disturbance / variety regulated: Potential conflict between durable operating principles, authority and identity.
- Decisive decision or feedback right: No function-specific ultimate-policy decision right established.
- Decision owner: Not established for S5.
- Supporting / enforcement mechanisms: Operator configuration, shared user core, persona imports, and durable preference/context proposals.
- Closure path: Preference and context proposals can be written into shared user core, but no evidenced ultimate-policy conflict-resolution loop.
- Why this is / is not agent-owned: An agent can propose durable preferences, and these may be automatically confirmed. This does not establish responsibility for ultimate policy or identity arbitration.
- Evidence: [user core definition](https://github.com/rawprogress/hespa/blob/48d98ee2377002232c96cf79edfbd1c2dd4ecd45/crates/hespa-daemon/src/db/mod.rs#L170-L180), [proposal flow](https://github.com/rawprogress/hespa/blob/48d98ee2377002232c96cf79edfbd1c2dd4ecd45/crates/hespa-daemon/src/mcp.rs#L1110-L1154), [user core persistence](https://github.com/rawprogress/hespa/blob/48d98ee2377002232c96cf79edfbd1c2dd4ecd45/crates/hespa-daemon/src/db/jobs.rs#L685-L755), [persona imports](https://github.com/rawprogress/hespa/blob/48d98ee2377002232c96cf79edfbd1c2dd4ecd45/crates/hespa-daemon/src/db/bots.rs#L17-L39), [confirmation configuration](https://github.com/rawprogress/hespa/blob/48d98ee2377002232c96cf79edfbd1c2dd4ecd45/crates/hespa-daemon/src/manager.rs#L436-L449).
- Basis: Bounded negative finding from first-party implementation.
- Confidence: Moderate.
- Caveats: User core can contain high-level context; arbitrary content capacity is not itself an S5 mandate. README explicit-approval language must be qualified by the implementation's default auto-confirm behaviour.

### Absence scope
- Surfaces inspected: Shared user core proposals and confirmation, native personas, evolution candidate generation and promotion, bot permissions and operator configuration.
- Plausible first-party paths checked: Durable preferences/context proposals, Layer-A context deltas, operator approval and persona inheritance.
- Why no material first-party path remains: The examined mechanisms govern preferences, operational adaptation or fixed authority configuration, not an explicit ultimate-policy issue, arbitration decision and return path for the whole harness.

## Distributed OSS parent arrangement

The operator is an external parent for board intervention and optional adaptation approval. This is not a claim that the OSS maintainers operate the deployed board or that the repository development process supplies runtime S5. Native engine providers are execution dependencies, not automatically parent owners of Hespa functions.

## Self-hosted and non-human modes

The self-hosted daemon can launch native CLI bots and execute autonomous scheduled evolution. Parent confirmation is selectable. Authentication and trust boundaries constrain access, and untrusted webhook contexts are restricted. No general-purpose non-human parent with separately evidenced whole-system ultimate-policy authority is credited.

## Recursion

The assessed level is the Hespa board/bot collective; task sessions act as S1 units. Native CLI engines may contain their own internal functions, which are outside this assessment unless Hespa explicitly realizes the corresponding relation. Per-bot skill adaptation changes the capability of units within the assessed collective.

## Variety and escalation

Dependencies and isolated worktrees attenuate task interference; operator board updates and blocked-task replies supply a parent escalation path. Reviewer findings provide a complementary correction path. Friction mining and evolution proposals convert selected recurrent disturbances into durable adaptations. Auto-confirm settings determine the authority mode of promotion.

## Evidence gaps

Source and documentation inspection only, pinned to the reviewed commit. No native engine execution, cross-engine review experiment, or longitudinal adaptation test was performed. No claim of actual quality improvement, complete enforcement of review across all paths, or automatic deployment of Layer-B code variants. S3 remains composable rather than an always-active board-wide agent; S5 is not established by the inspected paths.
