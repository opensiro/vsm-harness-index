---
harness_id: icolink
project_name: icolink
repository: https://github.com/Octangulus-1130/icolink
review_ref: 4136f4d4ebc3b05292fc1a124b0966be3c65f8a1
reviewed_at: 2026-12-08
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: A
autonomy_s3: P
autonomy_s3_star: A
autonomy_s4: —
autonomy_s5: —
---

# icolink

## Review boundary

- System in focus: One installed icolink collaboration run with a configured roster of local agent CLIs.
- Purpose and identity: Deliver a shared answer or project task graph by combining separate agents' work.
- Relevant environment: User task, local workspace, selected CLI agents, current outputs, progress and shared run budget.
- Standard-distribution boundary: CLI, server and MCP run surfaces, orchestration and task graph, board, artifact and session records, budget controls.
- Credited operating / distribution surfaces: Broadcast, relay, roundtable and lead graph modes; configured local CLI agent processes and operator controls.
- Adjacent first-party surfaces excluded from ownership: Vendor CLI internals, user-selected external clients beyond registered roles, product repository CI and release ownership.
- First-party operating / deployment modes considered: Broadcast/relay, repeated roundtable, lead graph with optional named reviewer and budget-awaiting-authorization modes.
- Recursion level: One collaboration run containing separate configured agent work units.
- Reviewed revision: 4136f4d4ebc3b05292fc1a124b0966be3c65f8a1
- Observation date: 2026-12-08
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

icolink launches configured local agent CLIs and collates their results over a shared board and persistent run record. It offers broadcast, relay, repeated roundtable and lead graph modes. Graph mode validates dependencies and assignments, dispatches downstream work against prior outputs and can call an eligible distinct agent to audit a task. [README.md](https://github.com/Octangulus-1130/icolink/blob/4136f4d4ebc3b05292fc1a124b0966be3c65f8a1/README.md#L58-L81), [README.md](https://github.com/Octangulus-1130/icolink/blob/4136f4d4ebc3b05292fc1a124b0966be3c65f8a1/README.md#L528-L562), [src/orchestrator.js](https://github.com/Octangulus-1130/icolink/blob/4136f4d4ebc3b05292fc1a124b0966be3c65f8a1/src/orchestrator.js), [src/task-graph/executor.js](https://github.com/Octangulus-1130/icolink/blob/4136f4d4ebc3b05292fc1a124b0966be3c65f8a1/src/task-graph/executor.js), [src/board.js](https://github.com/Octangulus-1130/icolink/blob/4136f4d4ebc3b05292fc1a124b0966be3c65f8a1/src/board.js)

## Operational model

Individual configured CLI agents own the content and local actions of their assigned work. In roundtable mode agents issue and modify independent positions against peers. In lead mode a configured agent proposes initial commitments, the executor enforces graph and resource rules, reviewers judge selected outputs, and the local operator can reset limits for the active run.

## S1 — Operations

- State: A
- Function: Produce independent responses and assigned workspace deliverables.
- Disturbance / variety regulated: Variable task and tool/workspace observations across configured agents.
- Decisive decision or feedback right: Choose an answer, work actions and how to revise a result.
- Decision owner: Configured operational CLI agent for each step.
- Supporting / enforcement mechanisms: Adapters, workspace selection, prompts, output capture and trace records.
- Closure path: Agent-produced responses and artifacts feed subsequent steps and final delivery.
- Boundary reachability: Supported collaboration modes call live configured agent CLIs through the normal runner.
- Why this is / is not agent-owned: Removing the external-but-integrated role actor leaves dispatch and collection without discretionary operational output.
- Evidence: [src/orchestrator.js](https://github.com/Octangulus-1130/icolink/blob/4136f4d4ebc3b05292fc1a124b0966be3c65f8a1/src/orchestrator.js#L1538-L1548), [src/orchestrator.js](https://github.com/Octangulus-1130/icolink/blob/4136f4d4ebc3b05292fc1a124b0966be3c65f8a1/src/orchestrator.js#L2528-L2555), [src/runner.js](https://github.com/Octangulus-1130/icolink/blob/4136f4d4ebc3b05292fc1a124b0966be3c65f8a1/src/runner.js), [README.md](https://github.com/Octangulus-1130/icolink/blob/4136f4d4ebc3b05292fc1a124b0966be3c65f8a1/README.md#L528-L549)
- Basis: structural
- Confidence: high
- Caveats: Agent internals and autonomous coverage beyond the work contract are outside this run.

## S2 — Coordination

- State: A
- Function: Attenuate unresolved conflict among participant answers through agent-owned mutual adjustment.
- Disturbance / variety regulated: Competing claims, missed constraints and inconsistent proposals in parallel participant outputs.
- Decisive decision or feedback right: Reconcile objections and declare consensus or leave disagreement open in each participant's response.
- Decision owner: Roundtable participant agents.
- Supporting / enforcement mechanisms: Round cap, peer material assembly and unanimous-marker gate.
- Closure path: Each following round provides peer outputs and silent-participant status. Each participant responds/corrects its position, and only unanimous valid agreement ends the roundtable early.
- Boundary reachability: `roundtable` is a supported run mode dispatched by the orchestrator.
- Why this is / is not agent-owned: The agents decide how to resolve the disagreement and whether to claim agreement. The runtime only advances and reads markers.
- Evidence: [README.md](https://github.com/Octangulus-1130/icolink/blob/4136f4d4ebc3b05292fc1a124b0966be3c65f8a1/README.md#L58-L77), [src/orchestrator.js](https://github.com/Octangulus-1130/icolink/blob/4136f4d4ebc3b05292fc1a124b0966be3c65f8a1/src/orchestrator.js#L62-L119), [src/orchestrator.js](https://github.com/Octangulus-1130/icolink/blob/4136f4d4ebc3b05292fc1a124b0966be3c65f8a1/src/orchestrator.js#L2105-L2185)
- Basis: structural
- Confidence: medium
- Caveats: This maps the repeated roundtable mode, with no claim about preventing overlapping file writes.
- Distinct S1 units: Configured peer CLI agents independently develop task responses.
- Inter-S1 disturbance: Independent responses may contain incompatible claims, unresolved disputes or incompatible constraints for the joint result.
- Attenuating coordination relation: Repeated peer critique and revision with each participant explicitly retaining an open/consensus stance.
- Feedback into subsequent S1 behaviour: Last-round peer outputs and dissent are included in the next round prompts; the participants revise their own responses.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The mode explicitly requires peer correction and converges only after all productive participants signal agreement; generic broadcast does not exercise this decision loop.

## S3 — Inside-and-now control

- State: P
- Function: Regulate current collaboration commitments when a shared resource limit is breached.
- Disturbance / variety regulated: Run-wide time, round, concurrency or output pressure.
- Decisive decision or feedback right: Decide whether to expand limits and resume or deny and stop the current run.
- Decision owner: Authorized local operator via UI or CLI in pause-for-authorization mode.
- Supporting / enforcement mechanisms: Budget accounting, run progress record, paused state and evaluation before new steps.
- Closure path: Grant raises shared limits and releases the waiter, then the orchestrator re-evaluates admission of subsequent work. Denial stops the run.
- Boundary reachability: Lead and other orchestration modes call the budget gate; the UI/API exposes explicit grant and deny.
- Why this is / is not agent-owned: Automatic decline and degradation enforce preset rules. Discretionary runtime intervention belongs to the operator.
- Evidence: [src/orchestrator.js](https://github.com/Octangulus-1130/icolink/blob/4136f4d4ebc3b05292fc1a124b0966be3c65f8a1/src/orchestrator.js#L1430-L1510), [src/budget.js](https://github.com/Octangulus-1130/icolink/blob/4136f4d4ebc3b05292fc1a124b0966be3c65f8a1/src/budget.js#L369-L468), [src/server.js](https://github.com/Octangulus-1130/icolink/blob/4136f4d4ebc3b05292fc1a124b0966be3c65f8a1/src/server.js#L1324-L1341), [README.md](https://github.com/Octangulus-1130/icolink/blob/4136f4d4ebc3b05292fc1a124b0966be3c65f8a1/README.md#L528-L549)
- Basis: structural
- Confidence: high
- Caveats: Initial lead planning and automatic fallback do not establish agent-owned live regulation.
- Whole-system current view: Run-wide budget and breach, progress/steps and persisted execution results.
- Current-control decision scope: Authorize more resources for the current run or end its remaining commitments.

## S3* — Complementary audit

- State: A
- Function: Independently audit selected task output before releasing graph successors.
- Disturbance / variety regulated: Incomplete products, invalid claims or missing promised artifacts after a worker reports success.
- Decisive decision or feedback right: Pass, request changes or reject a selected task based on the actual output and artifacts.
- Decision owner: Eligible separate CLI reviewer selected for a graph task.
- Supporting / enforcement mechanisms: Reviewer exclusion of executor, task requirements, delivered output, workspace artifact paths, verdict parser and revision limits.
- Closure path: A revision verdict enters the next builder prompt. Failed or exhausted work blocks downstream; accepted work can release it.
- Boundary reachability: The shipped lead graph invokes the reviewer for tasks with an explicit reviewer and different eligible agent.
- Why this is / is not agent-owned: The separate agent judges actual material; the executor enforces disposition and revision bounds.
- Evidence: [src/orchestrator.js](https://github.com/Octangulus-1130/icolink/blob/4136f4d4ebc3b05292fc1a124b0966be3c65f8a1/src/orchestrator.js#L2485-L2555), [src/task-graph/review.js](https://github.com/Octangulus-1130/icolink/blob/4136f4d4ebc3b05292fc1a124b0966be3c65f8a1/src/task-graph/review.js#L36-L86), [src/task-graph/review.js](https://github.com/Octangulus-1130/icolink/blob/4136f4d4ebc3b05292fc1a124b0966be3c65f8a1/src/task-graph/review.js#L173-L196), [src/task-graph/executor.js](https://github.com/Octangulus-1130/icolink/blob/4136f4d4ebc3b05292fc1a124b0966be3c65f8a1/src/task-graph/executor.js#L165-L260)
- Basis: structural
- Confidence: high
- Caveats: Available to tasks with explicit reviewer and eligible distinct actor; generic quality report is rules-based.
- Claim being audited: A task's completed output covers the required deliverables and quality conditions.
- Ordinary reporting path: Worker response, completed process state and artifact inventory.
- Complementary access path: Fresh distinct CLI call with task criteria, actual printed content and workspace artifact references.
- Independence boundary: Reviewer selection excludes the task executor and runs its own step.
- Who acts on findings: Task graph runner routes revision findings into a later worker invocation and controls successor readiness.

## S4 — Outside-and-then intelligence

- State: —
- Function: No demonstrated prospective adaptation loop for the assessed collaboration run.
- Disturbance / variety regulated: Changes in CLI availability, candidate features, or future workflows.
- Decisive decision or feedback right: No in-run decision loop evaluates future repertoire options and adopts one into capability.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Capability probes, compatibility ranks, session branching, knowledge records and application update checks.
- Closure path: These configure or resume current work, or manage installed release availability outside the run.
- Boundary reachability: Read lead graph assignment, profiles and update code for an adaptation return path.
- Why this is / is not agent-owned: Capability evidence informs present assignment under preset requirements.
- Evidence: [src/task-graph/assign.js](https://github.com/Octangulus-1130/icolink/blob/4136f4d4ebc3b05292fc1a124b0966be3c65f8a1/src/task-graph/assign.js), [src/capabilities.js](https://github.com/Octangulus-1130/icolink/blob/4136f4d4ebc3b05292fc1a124b0966be3c65f8a1/src/capabilities.js), [src/harness-check.js](https://github.com/Octangulus-1130/icolink/blob/4136f4d4ebc3b05292fc1a124b0966be3c65f8a1/src/harness-check.js), [src/update.js](https://github.com/Octangulus-1130/icolink/blob/4136f4d4ebc3b05292fc1a124b0966be3c65f8a1/src/update.js), [README.md](https://github.com/Octangulus-1130/icolink/blob/4136f4d4ebc3b05292fc1a124b0966be3c65f8a1/README.md#L528-L610)
- Basis: structural
- Confidence: medium
- Caveats: The tool has a packaged release update path beyond a collaboration run.

### Absence scope

- Surfaces inspected: Capability diagnostics, task assignment, session branching, update checks and knowledge.
- Plausible first-party paths checked: Prospective agent/tool replacement from results; adoption of new pipeline via knowledge or an external release.
- Why no material first-party path remains: The run uses observed profiles to assign present tasks. The enclosing application update path distributes releases without a run-level adaptation judgment.

## S5 — Policy and identity

- State: —
- Function: No established ultimate-policy adjudication at collaboration-run level.
- Disturbance / variety regulated: Conflict between user goal, workspace restrictions and collaboration settings.
- Decisive decision or feedback right: No open-ended issue goes to legitimate identity/policy authority and returns as binding new policy.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Workspace authorization, profile settings, launch policy and budget approval.
- Closure path: Controls apply configured constraints or return a decision on a current resource limit.
- Boundary reachability: Checked operator endpoints, budget gate and workspace authorization.
- Why this is / is not agent-owned: A budget grant governs current resources, and workspace access follows authored policy.
- Evidence: [src/server.js](https://github.com/Octangulus-1130/icolink/blob/4136f4d4ebc3b05292fc1a124b0966be3c65f8a1/src/server.js#L1060-L1101), [src/server.js](https://github.com/Octangulus-1130/icolink/blob/4136f4d4ebc3b05292fc1a124b0966be3c65f8a1/src/server.js#L1324-L1341), [src/budget.js](https://github.com/Octangulus-1130/icolink/blob/4136f4d4ebc3b05292fc1a124b0966be3c65f8a1/src/budget.js), [src/security.js](https://github.com/Octangulus-1130/icolink/blob/4136f4d4ebc3b05292fc1a124b0966be3c65f8a1/src/security.js)
- Basis: structural
- Confidence: medium
- Caveats: The operator sets the ultimate purpose of the run externally.

### Absence scope

- Surfaces inspected: Run configuration, workspace boundaries, approval routes and branch/resume options.
- Plausible first-party paths checked: Escalation of project scope, policy modification through operator controls, final synthesis as ultimate authority.
- Why no material first-party path remains: Run-goal authoring is input. The effective feedback channels address current output, execution capacity and task completion rather than ultimate policy.

## Recursion

The collaboration run dispatches independently operating CLI agents, but source does not establish that each carries a complete nested VSM inside this boundary.

## Variety and escalation

Roundtable iteration attenuates peer disagreement. Graph retries, alternate executors and review bound local recovery. A run budget exception can reach the operator and affect subsequent work.

## Evidence gaps

Source-first assessment at the frozen commit. No new local/remote agent run, independent assessment or provider calls were made.

## TLDR

icolink joins local agent CLIs in several collaboration modes. Roundtable participants revise their positions against peer responses. Lead graphs can use a separate reviewer, and an operator can grant more budget to a paused run.
