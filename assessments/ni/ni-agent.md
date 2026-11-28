---
harness_id: ni-agent
project_name: Ni Agent
repository: https://github.com/zhimoe/ni-agent
review_ref: 1d2fdc5e8cbdc959d5e22fd3e6c823bc0c48101c
reviewed_at: 2026-11-28
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: A
autonomy_s3: A
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---

# Ni Agent

## Review boundary

- System in focus: One Ni coding-agent installation at the scope of an active workspace run, including its optional built-in worker pool.
- Purpose and identity: Complete coding tasks and parallel read-only investigations with a model and workspace tools.
- Relevant environment: Local project workspace, a configured provider, user and project Pi-layout resources, optional MCP servers.
- Standard-distribution boundary: Nim CLI with interactive, print, JSON and RPC frontends, tool registry and bundled worker command.
- Credited operating / distribution surfaces: Native turn loop, workspace tools, persisted sessions, project trust and the opt-in bundled worker pool.
- Adjacent first-party surfaces excluded from ownership: External model/provider and MCP server internals, inherited Pi implementation, benchmark/test fixtures and repository planning.
- First-party operating / deployment modes considered: Interactive, print, JSON and RPC operation, including the supported --subagents mode with worker tools enabled.
- Recursion level: One active main run with zero or more independently inferred read-only worker tasks.
- Reviewed revision: 1d2fdc5e8cbdc959d5e22fd3e6c823bc0c48101c
- Observation date: 2026-11-28
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The CLI assembles a provider, tools, sessions, trust rules and runtime resources. The runtime initializes a pool for each enabled run. Worker subprocesses use fresh, nonpersistent sessions with a restricted read-only repository toolset.

## Operational model

The main runtime selects tools and consumes outcomes. In worker mode, independent actors own read-only investigations. The main model can assign tasks and intervene over the whole worker portfolio. Workspace trust and tool configuration remain with the operator.

## S1 — Operations

- State: A
- Function: Workspace coding or read-only investigation.
- Disturbance / variety regulated: Task requests, retrieved workspace facts and tool failures.
- Decisive decision or feedback right: Choose tools and criteria for reporting a task outcome.
- Decision owner: Main model-backed agent; each worker owns the tool choices of its own investigation.
- Supporting / enforcement mechanisms: Built-in registry, restrictions and turn limit.
- Closure path: Tool results go to the relevant runtime session for subsequent inference and response.
- Boundary reachability: The CLI wires AgentRuntime into all supplied modes; worker entry invokes the same loop using a restricted registry.
- Why this is / is not agent-owned: A model selects substantive actions and outcome. Fixed shell rules condition execution.
- Evidence: [src/ni.nim](https://github.com/zhimoe/ni-agent/blob/1d2fdc5e8cbdc959d5e22fd3e6c823bc0c48101c/src/ni.nim#L681-L716), [src/ni/agent.nim](https://github.com/zhimoe/ni-agent/blob/1d2fdc5e8cbdc959d5e22fd3e6c823bc0c48101c/src/ni/agent.nim#L612-L640), [src/ni/agent.nim](https://github.com/zhimoe/ni-agent/blob/1d2fdc5e8cbdc959d5e22fd3e6c823bc0c48101c/src/ni/agent.nim#L663-L689), [src/ni/subagent_worker.nim](https://github.com/zhimoe/ni-agent/blob/1d2fdc5e8cbdc959d5e22fd3e6c823bc0c48101c/src/ni/subagent_worker.nim#L42-L82)
- Basis: Static inspection of pinned first-party implementation.
- Confidence: high
- Caveats: Providers implement inference; it is the supplied controller that closes tool feedback.

## S2 — Coordination

- State: A
- Function: Coordinate separate workspace investigations during a main coding run.
- Disturbance / variety regulated: Conflict risk from independent sibling work against the same workspace and overlapping investigation timing.
- Decisive decision or feedback right: The main model chooses task boundaries and which worker results to wait for or incorporate.
- Decision owner: Main model over independent workers, with runtime-enforced access separation.
- Supporting / enforcement mechanisms: Read-only worker-local tool registry, independent subprocesses and status/result handoff.
- Closure path: The model launches independent tasks in parallel, then reads selected outcomes and changes the next action.
- Boundary reachability: CLI adds worker tools when enabled; runPrompt binds the pool and appends tool results.
- Why this is / is not agent-owned: Model-selected partition and synchronization close a concrete relationship among independent operating workers.
- Evidence: [src/ni.nim](https://github.com/zhimoe/ni-agent/blob/1d2fdc5e8cbdc959d5e22fd3e6c823bc0c48101c/src/ni.nim#L665-L668), [src/ni/agent.nim](https://github.com/zhimoe/ni-agent/blob/1d2fdc5e8cbdc959d5e22fd3e6c823bc0c48101c/src/ni/agent.nim#L526-L537), [src/ni/agent.nim](https://github.com/zhimoe/ni-agent/blob/1d2fdc5e8cbdc959d5e22fd3e6c823bc0c48101c/src/ni/agent.nim#L635-L640), [src/ni/agent.nim](https://github.com/zhimoe/ni-agent/blob/1d2fdc5e8cbdc959d5e22fd3e6c823bc0c48101c/src/ni/agent.nim#L663-L675), [src/ni/subagent_worker.nim](https://github.com/zhimoe/ni-agent/blob/1d2fdc5e8cbdc959d5e22fd3e6c823bc0c48101c/src/ni/subagent_worker.nim#L42-L60), [src/ni/subagents.nim](https://github.com/zhimoe/ni-agent/blob/1d2fdc5e8cbdc959d5e22fd3e6c823bc0c48101c/src/ni/subagents.nim#L197-L244)
- Basis: Static inspection of pinned first-party implementation.
- Confidence: medium
- Caveats: Shared reads are live. The mode supplies neither snapshot isolation nor coordinated concurrent writes.
- Distinct S1 units: The main coding agent and at least two independently inferred read-only workers in the opt-in run.
- Inter-S1 disturbance: Siblings may investigate overlapping work while the main unit edits the same workspace.
- Attenuating coordination relation: Model-partitioned task briefs, read-only child enforcement and explicit per-worker wait/join.
- Feedback into subsequent S1 behaviour: Returned statuses and findings let the main model consume or redirect investigations before its next action.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The read-only split removes child write collisions and model-selected synchronization orders consumption of concurrent sibling work.

## S3 — Inside-and-now control

- State: A
- Function: Current intervention over the active worker portfolio.
- Disturbance / variety regulated: Slots consumed by pending, failed or no-longer-relevant investigations.
- Decisive decision or feedback right: Inspect all jobs and choose whether to retain, cancel or replace an active commitment.
- Decision owner: Main model-backed agent for this run's worker pool.
- Supporting / enforcement mechanisms: Pool limits, status and usage responses, cancellation and fresh spawn.
- Closure path: Cancel stops the selected job, returns updated state and lets a later spawn occupy the released concurrent capacity.
- Boundary reachability: The tools are available in the opt-in runtime, and their results enter the active session.
- Why this is / is not agent-owned: The parent model owns discretionary intervention among commitments. The pool enforces ceilings and termination.
- Evidence: [src/ni/subagents.nim](https://github.com/zhimoe/ni-agent/blob/1d2fdc5e8cbdc959d5e22fd3e6c823bc0c48101c/src/ni/subagents.nim#L65-L70), [src/ni/subagents.nim](https://github.com/zhimoe/ni-agent/blob/1d2fdc5e8cbdc959d5e22fd3e6c823bc0c48101c/src/ni/subagents.nim#L136-L156), [src/ni/subagents.nim](https://github.com/zhimoe/ni-agent/blob/1d2fdc5e8cbdc959d5e22fd3e6c823bc0c48101c/src/ni/subagents.nim#L182-L219), [src/ni/agent.nim](https://github.com/zhimoe/ni-agent/blob/1d2fdc5e8cbdc959d5e22fd3e6c823bc0c48101c/src/ni/agent.nim#L635-L640), [src/ni/agent.nim](https://github.com/zhimoe/ni-agent/blob/1d2fdc5e8cbdc959d5e22fd3e6c823bc0c48101c/src/ni/agent.nim#L663-L675)
- Basis: Static inspection of pinned first-party implementation.
- Confidence: medium
- Caveats: The view is run-local. The operator's CLI enablement and ordinary abort control do not establish a separate portfolio-governance mode.
- Whole-system current view: list_agents enumerates all active run-pool jobs with task preview, status, turns and usage.
- Current-control decision scope: The main agent can withdraw pending investigation commitments and release slots for other work.

## S3* — Complementary audit

- State: —
- Function: Complementary audit of operating claims.
- Disturbance / variety regulated: Possible discrepancy between reported work and primary workspace artifacts.
- Decisive decision or feedback right: No first-party audit-specific finding and disposition path identified.
- Decision owner: The operator can inspect diffs; caller-directed workers report findings on arbitrary tasks.
- Supporting / enforcement mechanisms: Read-only tools, separate worker sessions and workspace diff UI.
- Closure path: Generic worker output returns as a normal task result.
- Boundary reachability: Both generic workers and workspace inspection are reachable.
- Why this is / is not agent-owned: The worker can be prompted to review files, but the shipped worker contract supplies no claim selection or specific disposition of an audit finding.
- Evidence: [README.md](https://github.com/zhimoe/ni-agent/blob/1d2fdc5e8cbdc959d5e22fd3e6c823bc0c48101c/README.md#L81-L85), [src/ni/subagent_worker.nim](https://github.com/zhimoe/ni-agent/blob/1d2fdc5e8cbdc959d5e22fd3e6c823bc0c48101c/src/ni/subagent_worker.nim#L42-L60), [src/ni/subagents.nim](https://github.com/zhimoe/ni-agent/blob/1d2fdc5e8cbdc959d5e22fd3e6c823bc0c48101c/src/ni/subagents.nim#L224-L244), [src/ni/tui.nim](https://github.com/zhimoe/ni-agent/blob/1d2fdc5e8cbdc959d5e22fd3e6c823bc0c48101c/src/ni/tui.nim#L468-L481)
- Basis: Static inspection of pinned first-party implementation.
- Confidence: medium
- Caveats: A caller can construct a read-only review by prompting a worker.

### Absence scope

- Surfaces inspected: Independent worker setup, model prompts, wait responses and direct diff UI.
- Plausible first-party paths checked: Dedicated complementary claim inspection, review routing and consequential return.
- Why no material first-party path remains: The bundled worker is a generic task delegate; the diff view is operator observation without a shipped audit closure.

## S4 — Outside-and-then intelligence

- State: —
- Function: Outside-and-then adaptation.
- Disturbance / variety regulated: Potential changes in model, tool and workspace environment.
- Decisive decision or feedback right: No first-party prospective adaptation selection identified.
- Decision owner: The operator selects or reloads models, tools and reusable inputs.
- Supporting / enforcement mechanisms: Configuration discovery, manual reload and session compaction.
- Closure path: Preconfigured resources are discovered or reloaded into current runtime.
- Boundary reachability: Discovery and reload are wired to supplied operating modes.
- Why this is / is not agent-owned: The capability loader does not itself source an external distinction, judge prospective change and choose adaptation.
- Evidence: [src/ni.nim](https://github.com/zhimoe/ni-agent/blob/1d2fdc5e8cbdc959d5e22fd3e6c823bc0c48101c/src/ni.nim#L665-L679), [src/ni/tui.nim](https://github.com/zhimoe/ni-agent/blob/1d2fdc5e8cbdc959d5e22fd3e6c823bc0c48101c/src/ni/tui.nim#L1344-L1364), [src/ni/agent.nim](https://github.com/zhimoe/ni-agent/blob/1d2fdc5e8cbdc959d5e22fd3e6c823bc0c48101c/src/ni/agent.nim#L546-L558), [src/ni/skills.nim](https://github.com/zhimoe/ni-agent/blob/1d2fdc5e8cbdc959d5e22fd3e6c823bc0c48101c/src/ni/skills.nim#L182-L208)
- Basis: Static inspection of pinned first-party implementation.
- Confidence: medium
- Caveats: User-authored skills can change future behavior when loaded.

### Absence scope

- Surfaces inspected: Skills discovery, model switching, configuration reload, session compaction and worker results.
- Plausible first-party paths checked: Native prospective learning, model/skill adoption based on future-facing evidence and parent adaptation return.
- Why no material first-party path remains: Observed modes load user-selected resources or manage current inference state.

## S5 — Policy and identity

- State: —
- Function: Identity and ultimate policy.
- Disturbance / variety regulated: Potential challenge to the installation's governing mission or authority.
- Decisive decision or feedback right: No shipped issue-to-authoritative-judgment return at the system identity level identified.
- Decision owner: Operator owns workspace trust and configuration choices.
- Supporting / enforcement mechanisms: Project trust precedence, restrictions and optional approval prompt.
- Closure path: The selected trust state governs loading of protected project resources.
- Boundary reachability: Trust resolution and runtime config are ordinary startup paths.
- Why this is / is not agent-owned: Scoped trust and tool enforcement do not settle the system's identity or resolve an ultimate-policy dispute.
- Evidence: [src/ni.nim](https://github.com/zhimoe/ni-agent/blob/1d2fdc5e8cbdc959d5e22fd3e6c823bc0c48101c/src/ni.nim#L567-L580), [src/ni/trust.nim](https://github.com/zhimoe/ni-agent/blob/1d2fdc5e8cbdc959d5e22fd3e6c823bc0c48101c/src/ni/trust.nim#L217-L263), [src/ni/tui.nim](https://github.com/zhimoe/ni-agent/blob/1d2fdc5e8cbdc959d5e22fd3e6c823bc0c48101c/src/ni/tui.nim#L1344-L1364)
- Basis: Static inspection of pinned first-party implementation.
- Confidence: medium
- Caveats: Trusted resource loading and consent affect safety and runtime authority within assigned scope.

### Absence scope

- Surfaces inspected: Project trust resolution, persistent decisions, config reload and operator commands.
- Plausible first-party paths checked: Escalation of competing ultimate policies or a supported parent identity determination that returns to govern operation.
- Why no material first-party path remains: The observed channel applies a fixed trust decision tree and direct configuration, within the established workspace mandate.

## Recursion

The main run contains independent worker operations. Findings are returned to the main model. The worker configuration does not expose recursive delegation.

## Variety and escalation

The runtime bounds turns, slots and worker time. Cancel and wait are decision tools for the main agent. Trust and sandbox policy constrain workspace and command access.

## Evidence gaps

No Nim build, provider execution, subprocess deployment or sandbox behavior was exercised. S2 and S3 describe the opt-in worker mode and the run's worker portfolio.
