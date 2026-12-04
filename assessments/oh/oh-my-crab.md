---
harness_id: oh-my-crab
project_name: oh-my-crab
repository: https://github.com/JoakimCarlsson/oh-my-crab
review_ref: 60d79c1c64482a6f6545530b509e13291ed017a5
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

# oh-my-crab

## Review boundary

- System in focus: One native crab conversation, lead agent and its operational subagents/crew.
- Purpose and identity: Interactive or goal-driven coding agent harness with delegated work.
- Relevant environment: Reader objectives, project tree, model providers, tools and client commands.
- Standard-distribution boundary: Rust crab native agent, built-in subagent roles, crew board, session and wire protocol; compatible client as operator interface.
- Credited operating / distribution surfaces: Native model-tool loop, task and persistent crew tools, built-in reviewer, goal mode and operator wire commands.
- Adjacent first-party surfaces excluded from ownership: Development CI, tests, repository maintenance and separately distributed Pandemonium frontend.
- First-party operating / deployment modes considered: Model-backed crab serve session with configured provider, task delegation and long-lived crew; reader-driven controls via native protocol.
- Recursion level: One conversation and its operating crew, not a fleet or maintainer organization.
- Reviewed revision: 60d79c1c64482a6f6545530b509e13291ed017a5
- Observation date: 2026-12-04
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Rust native coding-agent loop assembles provider requests from conversation history and registered tools, executes model tool calls and appends results. Task subagents run their own loops; a persistent crew shares a dependency-aware board and messaging while the lead controls assignments. Session protocol publishes subagent events and accepts intervention commands. [crates/omc-agent/src/agent.rs](https://github.com/JoakimCarlsson/oh-my-crab/blob/60d79c1c64482a6f6545530b509e13291ed017a5/crates/omc-agent/src/agent.rs#L582-L842); [crates/omc-agent/src/task.rs](https://github.com/JoakimCarlsson/oh-my-crab/blob/60d79c1c64482a6f6545530b509e13291ed017a5/crates/omc-agent/src/task.rs); [docs/tools/subagents.md](https://github.com/JoakimCarlsson/oh-my-crab/blob/60d79c1c64482a6f6545530b509e13291ed017a5/docs/tools/subagents.md); [crates/omc-session/src/session.rs](https://github.com/JoakimCarlsson/oh-my-crab/blob/60d79c1c64482a6f6545530b509e13291ed017a5/crates/omc-session/src/session.rs#L290-L310).

## Operational model

Lead and subagents select and execute project actions. Crew members negotiate access to available work via atomic claims; the lead can inspect and change current assignments. A dedicated reviewer can inspect patch evidence independently from worker reports. Goal mode supports ongoing execution against reader-set objectives.

## S1 — Operations

- State: A
- Function: Perform coding and investigation work through model-selected tool actions.
- Disturbance / variety regulated: Task uncertainty, tool results and provider failures.
- Decisive decision or feedback right: Select tool calls, act on returned evidence and decide next steps.
- Decision owner: Native model-backed lead and subagent loops.
- Supporting / enforcement mechanisms: Tool registry, provider routing, execution and approval mechanisms, conversation journal.
- Closure path: Model request returns calls; runtime executes and appends tool results to the history used in subsequent requests.
- Boundary reachability: Native run_turn_steered/carry_on/drive and task tools are part of the standard runtime.
- Why this is / is not agent-owned: Model chooses operational actions; execution primitives do not prescribe a fixed workflow.
- Evidence: [crates/omc-agent/src/agent.rs](https://github.com/JoakimCarlsson/oh-my-crab/blob/60d79c1c64482a6f6545530b509e13291ed017a5/crates/omc-agent/src/agent.rs#L582-L842); [crates/omc-agent/src/task.rs](https://github.com/JoakimCarlsson/oh-my-crab/blob/60d79c1c64482a6f6545530b509e13291ed017a5/crates/omc-agent/src/task.rs); [docs/tools/subagents.md](https://github.com/JoakimCarlsson/oh-my-crab/blob/60d79c1c64482a6f6545530b509e13291ed017a5/docs/tools/subagents.md)
- Basis: structural
- Confidence: high
- Caveats: Static source inspection; no live provider call.

## S2 — Coordination

- State: A
- Function: Prevent duplicate and premature concurrent crew work and reconcile worktree interference.
- Disturbance / variety regulated: Independent agents can attempt to claim the same card or work before dependencies finish; isolated edits may conflict.
- Decisive decision or feedback right: Choose which available task to claim/release and choose another after refusal; lead can reconcile reported conflicting patches.
- Decision owner: Crew members and lead model; runtime enforces exclusive claims and dependency rules.
- Supporting / enforcement mechanisms: Atomic board, dependency checks, owner checks, peer messaging; optional worktree isolation and conflict reporting.
- Closure path: A conflicting claim returns owner and pick-another-task feedback to the member; members read board and select alternative work or release. Failed patch integration returns conflict files and saved patch to the lead for resolution.
- Boundary reachability: Native crew_tasks is exposed to persistent subagents, with distinct member and lead authority; task isolation is supplied.
- Why this is / is not agent-owned: The board rejects incompatible moves deterministically, but agents select and revise commitments on that feedback rather than a fixed queue selecting for them.
- Evidence: [crates/omc-agent/src/board.rs](https://github.com/JoakimCarlsson/oh-my-crab/blob/60d79c1c64482a6f6545530b509e13291ed017a5/crates/omc-agent/src/board.rs); [crates/omc-agent/src/crew.rs](https://github.com/JoakimCarlsson/oh-my-crab/blob/60d79c1c64482a6f6545530b509e13291ed017a5/crates/omc-agent/src/crew.rs); [docs/tools/subagents.md](https://github.com/JoakimCarlsson/oh-my-crab/blob/60d79c1c64482a6f6545530b509e13291ed017a5/docs/tools/subagents.md)
- Basis: structural
- Confidence: high
- Caveats: Crew board is in-process; no cross-conversation arbitration claimed. Isolation is optional and may be unavailable outside a repository.
- Distinct S1 units: Separate long-lived model-backed crew members performing assignments.
- Inter-S1 disturbance: Competing ownership of the same task and unmet dependencies; parallel edits can also conflict.
- Attenuating coordination relation: Exclusive atomic claims, dependency gates and feedback to competing agents; optional isolated patch handoff.
- Feedback into subsequent S1 behaviour: Claim failure identifies current owner and requests alternative task; member chooses next claim, release or communication. Patch conflict identifies files for lead reconciliation.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The native conflict-specific refusal changes permissible work and is returned to the actor that chooses the next action.

## S3 — Inside-and-now control

- State: A(P)
- Function: Manage current operating commitments of the lead's crew.
- Disturbance / variety regulated: Stalled work, uneven commitments, failed workers and unwanted execution.
- Decisive decision or feedback right: Inspect current crew and board, assign/reassign/release tasks, send follow-up, stop workers; parent can intervene in current execution.
- Decision owner: Lead model in base mode; reader using native client commands in parent intervention mode.
- Supporting / enforcement mechanisms: agent_list, agent_wait, crew_tasks, agent_send, agent_kill, roster events, StopSubagent/Cancel and goal controls.
- Closure path: Lead receives state and results, chooses reassignment or termination; stopped member releases unfinished tasks. Reader stop propagates through roster and returns stopped-by-reader feedback rather than autonomous restart.
- Boundary reachability: Native crew tools and session command dispatcher; client is only interface to reader authority.
- Why this is / is not agent-owned: Lead decides resource/task allocation rather than fixed scheduling. Reader independently chooses selective stop or pause/budget/whole-turn stop from reported state.
- Evidence: [crates/omc-agent/src/crew.rs](https://github.com/JoakimCarlsson/oh-my-crab/blob/60d79c1c64482a6f6545530b509e13291ed017a5/crates/omc-agent/src/crew.rs); [crates/omc-agent/src/board.rs](https://github.com/JoakimCarlsson/oh-my-crab/blob/60d79c1c64482a6f6545530b509e13291ed017a5/crates/omc-agent/src/board.rs); [docs/tools/subagents.md](https://github.com/JoakimCarlsson/oh-my-crab/blob/60d79c1c64482a6f6545530b509e13291ed017a5/docs/tools/subagents.md); [crates/omc-session/src/session.rs](https://github.com/JoakimCarlsson/oh-my-crab/blob/60d79c1c64482a6f6545530b509e13291ed017a5/crates/omc-session/src/session.rs#L290-L310); [docs/goals.md](https://github.com/JoakimCarlsson/oh-my-crab/blob/60d79c1c64482a6f6545530b509e13291ed017a5/docs/goals.md); [docs/wire-protocol.md](https://github.com/JoakimCarlsson/oh-my-crab/blob/60d79c1c64482a6f6545530b509e13291ed017a5/docs/wire-protocol.md)
- Basis: structural
- Confidence: high
- Caveats: Bounded to conversation and crew; not a global fleet supervisor. Reader does not own every lead decision.
- Whole-system current view: Lead sees entire crew status, assignments, replies owed and shared task states; client receives start/end subagent events and goal state.
- Current-control decision scope: Reassign/release current work, send new direction or kill workers; parent may stop specific subagents, stop turn, pause/resume goal or change budget.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Lead model | Current crew state, results, stalled commitments | Reassign/release, send follow-up or kill; subsequent agent actions follow revised commitments | [crates/omc-agent/src/crew.rs](https://github.com/JoakimCarlsson/oh-my-crab/blob/60d79c1c64482a6f6545530b509e13291ed017a5/crates/omc-agent/src/crew.rs); [crates/omc-agent/src/board.rs](https://github.com/JoakimCarlsson/oh-my-crab/blob/60d79c1c64482a6f6545530b509e13291ed017a5/crates/omc-agent/src/board.rs); [docs/tools/subagents.md](https://github.com/JoakimCarlsson/oh-my-crab/blob/60d79c1c64482a6f6545530b509e13291ed017a5/docs/tools/subagents.md) |
| Parent (`P`) | Reader | Subagent events, current goal and execution state | StopSubagent/Cancel or goal controls change running work and return stopped status | [crates/omc-session/src/session.rs](https://github.com/JoakimCarlsson/oh-my-crab/blob/60d79c1c64482a6f6545530b509e13291ed017a5/crates/omc-session/src/session.rs#L290-L310); [docs/tools/subagents.md](https://github.com/JoakimCarlsson/oh-my-crab/blob/60d79c1c64482a6f6545530b509e13291ed017a5/docs/tools/subagents.md); [docs/goals.md](https://github.com/JoakimCarlsson/oh-my-crab/blob/60d79c1c64482a6f6545530b509e13291ed017a5/docs/goals.md); [docs/wire-protocol.md](https://github.com/JoakimCarlsson/oh-my-crab/blob/60d79c1c64482a6f6545530b509e13291ed017a5/docs/wire-protocol.md) |

## S3* — Complementary audit

- State: A
- Function: Independently inspect changes for defects and provide an actionable verdict to controlling lead.
- Disturbance / variety regulated: Worker completion or quality claims can omit bugs, consumer-side mismatches or security defects.
- Decisive decision or feedback right: Review actual diff and modified files, judge concrete findings and return verdict.
- Decision owner: Separately invoked model-backed built-in reviewer subagent.
- Supporting / enforcement mechanisms: Native reviewer definition, distinct subagent context, read/grep/glob/bash tools and task result channel.
- Closure path: Reviewer reads diff and file/consumer context, produces evidence-anchored findings and correctness verdict; result returns to lead as tool feedback for subsequent correction or acceptance decisions.
- Boundary reachability: Built-in reviewer is shipped and selectable through native task tool; results delivered to lead.
- Why this is / is not agent-owned: The separate reviewer chooses findings from primary artifacts, not just worker summary or fixed test results.
- Evidence: [crates/omc-context/src/prompts/agent_reviewer.md](https://github.com/JoakimCarlsson/oh-my-crab/blob/60d79c1c64482a6f6545530b509e13291ed017a5/crates/omc-context/src/prompts/agent_reviewer.md); [crates/omc-context/src/agents.rs](https://github.com/JoakimCarlsson/oh-my-crab/blob/60d79c1c64482a6f6545530b509e13291ed017a5/crates/omc-context/src/agents.rs); [crates/omc-agent/src/task.rs](https://github.com/JoakimCarlsson/oh-my-crab/blob/60d79c1c64482a6f6545530b509e13291ed017a5/crates/omc-agent/src/task.rs); [docs/tools/subagents.md](https://github.com/JoakimCarlsson/oh-my-crab/blob/60d79c1c64482a6f6545530b509e13291ed017a5/docs/tools/subagents.md); [crates/omc-agent/src/agent.rs](https://github.com/JoakimCarlsson/oh-my-crab/blob/60d79c1c64482a6f6545530b509e13291ed017a5/crates/omc-agent/src/agent.rs#L582-L842)
- Basis: structural
- Confidence: medium
- Caveats: Opt-in reviewer invocation, not mandatory audit on every task. Reviewer is instructed not to edit or build; bash is listed, so no hard read-only sandbox guarantee is claimed for this role. Default goal completion/plan review is summary-only and not credited.
- Claim being audited: Correctness/security of a proposed code patch or worker-produced changes.
- Ordinary reporting path: Worker task result and normal lead execution report.
- Complementary access path: Separate built-in reviewer inspects git diff/PR diff, full file context and consuming-side dispatch.
- Independence boundary: Separate subagent context and designated review role, with direct artifact access; no requirement for separate provider or security-isolated process.
- Who acts on findings: Lead receives review verdict and findings via task results, and can correct or accept in subsequent model steps.

## S4 — Outside-and-then intelligence

- State: —
- Function: No supplied prospective capability adaptation loop established.
- Disturbance / variety regulated: Potential changes in external requirements and future operating capabilities.
- Decisive decision or feedback right: No function-specific prospective adaptation right and closure established.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Memory, skills/agent definitions, model slots, scout and goal continuation.
- Closure path: Not applicable.
- Boundary reachability: Not applicable.
- Why this is / is not agent-owned: These supply retrospective learning, configurable capabilities and current task research, not a demonstrated loop that evaluates future external conditions and commits a changed system capability.
- Evidence: [docs/memory.md](https://github.com/JoakimCarlsson/oh-my-crab/blob/60d79c1c64482a6f6545530b509e13291ed017a5/docs/memory.md); [docs/extending/skills-and-agents.md](https://github.com/JoakimCarlsson/oh-my-crab/blob/60d79c1c64482a6f6545530b509e13291ed017a5/docs/extending/skills-and-agents.md); [docs/models-and-slots.md](https://github.com/JoakimCarlsson/oh-my-crab/blob/60d79c1c64482a6f6545530b509e13291ed017a5/docs/models-and-slots.md); [docs/goals.md](https://github.com/JoakimCarlsson/oh-my-crab/blob/60d79c1c64482a6f6545530b509e13291ed017a5/docs/goals.md); [docs/tools/subagents.md](https://github.com/JoakimCarlsson/oh-my-crab/blob/60d79c1c64482a6f6545530b509e13291ed017a5/docs/tools/subagents.md)
- Basis: structural
- Confidence: medium
- Caveats: User or model may build improvements during coding work; generic file editing and configuration do not establish an S4 mechanism.

### Absence scope

- Surfaces inspected: Memory, skills/agent definition loading, provider/model slots, scout/task delegation and goal continuation.
- Plausible first-party paths checked: Persistent lessons and preferences, loaded skills and roles, provider fallback, research and guided goals.
- Why no material first-party path remains: No supplied external/future distinction and reusable adaptation decision-to-admission loop; current-task search, retrospective memory and config loading alone do not close S4.

## S5 — Policy and identity

- State: —
- Function: No ultimate identity-policy closure established at conversation boundary.
- Disturbance / variety regulated: Potential conflicts of enduring purpose or policy and adaptation.
- Decisive decision or feedback right: No demonstrated authority path that arbitrates identity/policy and returns a binding decision.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Project trust, tool approvals, goal scope and stop conditions, reader settings.
- Closure path: Not applicable.
- Boundary reachability: Not applicable.
- Why this is / is not agent-owned: Reader can set operational goals and permissions; these do not demonstrate adjudication of ultimate identity across present and future control.
- Evidence: [docs/extending/project-trust.md](https://github.com/JoakimCarlsson/oh-my-crab/blob/60d79c1c64482a6f6545530b509e13291ed017a5/docs/extending/project-trust.md); [docs/goals.md](https://github.com/JoakimCarlsson/oh-my-crab/blob/60d79c1c64482a6f6545530b509e13291ed017a5/docs/goals.md); [docs/wire-protocol.md](https://github.com/JoakimCarlsson/oh-my-crab/blob/60d79c1c64482a6f6545530b509e13291ed017a5/docs/wire-protocol.md); [crates/omc-session/src/session.rs](https://github.com/JoakimCarlsson/oh-my-crab/blob/60d79c1c64482a6f6545530b509e13291ed017a5/crates/omc-session/src/session.rs#L290-L310); [crates/omc-agent/src/review.rs](https://github.com/JoakimCarlsson/oh-my-crab/blob/60d79c1c64482a6f6545530b509e13291ed017a5/crates/omc-agent/src/review.rs)
- Basis: structural
- Confidence: medium
- Caveats: Parent authority over particular goals and interventions is credited in S3, not automatically in S5.

### Absence scope

- Surfaces inspected: Trust and permissions, reader commands, guided-goal and plan/completion reviews.
- Plausible first-party paths checked: Goal definition and boundaries, trust approval, cancel/pause, model review and settings.
- Why no material first-party path remains: Controls govern task execution, access and completion; no separate ultimate-policy dispute, decision and binding return loop established.

## Recursion

Nested task calls and persistent crew members supply distinct operational actors. The review does not infer a nested viable system solely from agent hierarchy.

## Variety and escalation

Tool feedback, claim refusal, dependency gating, patch conflict evidence, reviewer findings, goal block and reader cancellation regulate current uncertainty; fixed guards enforce rather than own decisions.

## Evidence gaps

Static source review at the frozen revision. No live model/provider, reviewer invocation, concurrency or client run executed. Reviewer independence is contextual and artifact-based, not hard isolation. Current Skills main is 0.3.9; Index active release is 0.3.8.
