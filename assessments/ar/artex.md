---
harness_id: artex
project_name: ARTEX
repository: https://github.com/BaaRai/ARTEX
review_ref: 4b4d6495d46c871f78f65990ed3e9f39a84502a9
reviewed_at: 2026-12-27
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
autonomy_s5: —
---

# ARTEX

## Review boundary

- System in focus: One authorized task in the BaaRai community continuation of ARTEX, including its planner, concurrent workers, task record and optional retest.
- Purpose and identity: Organize an authorized review, record the supporting observations and determine which commitments still require work.
- Relevant environment: The operator, changing evidence, the reviewed environment, available workers, inference services and time limits.
- Standard-distribution boundary: The Go server, bundled agent roles and operator panel at the pinned revision of BaaRai/ARTEX. This continuation has its own changes. No behavior is attributed to the original project or to another fork.
- Credited operating / distribution surfaces: The task engine, role assembly, planner and worker contexts, shared graph, coordination guard, operator goal controls, separate retest conversation and persistence layer.
- Adjacent first-party surfaces excluded from ownership: Benchmark runners, development proposals, external model training and the governance of the source project. Tests corroborate a binding and have no decision rights.
- First-party operating / deployment modes considered: Unattended planning, interactive task management and an operator-initiated retest. Conditional coordination, background consolidation, cross-task lessons and the optional predictive service were checked separately.
- Recursion level: One task across all its active and pending work. The server may host many tasks. Server administration and project maintenance sit at other levels.
- Reviewed revision: [4b4d6495d46c871f78f65990ed3e9f39a84502a9](https://github.com/BaaRai/ARTEX/tree/4b4d6495d46c871f78f65990ed3e9f39a84502a9).
- Observation date: 2026-12-27
- Generated Profile version: `0.2.4`
- Generated Methodology version: `0.3.8`
- Current Profile version: `0.2.4`
- Current Methodology version: `0.3.8`

## Repository architecture

The engine separates planning from execution. The planner reads a task-wide graph and can change the work in flight. A worker owns an individual assignment, called an intent, and records its results in the graph. The panel gives the operator a separate view of progress and authority over open goals. A retest has its own conversation and storage record.

## Operational model

A change in goals or a worker result can wake the planner. Workers claim ready assignments, report observations and return capacity to the pool. The planner can change the next commitment or intervene while work is under way. The review below distinguishes a decision to redirect competing workers, a decision to change the plan as a whole and a subsequent challenge to a particular result.

## S1 — Operations

- State: A
- Function: Carry out an assigned review and create a durable account of what was observed.
- Disturbance / variety regulated: The assignment describes a question. The evidence needed to answer it changes during the work.
- Decisive decision or feedback right: Choose the next observation, decide what the evidence supports and record the result.
- Decision owner: The model-driven worker for the claimed assignment.
- Supporting / enforcement mechanisms: The engine issues a claim, installs limits and hooks, and records the worker’s activity.
- Closure path: The worker writes observations to the graph. The engine receives the reason for stopping and the write count. The planner can use the result in a later round.
- Why this is / is not agent-owned: The claim selects the assignment. The worker interprets the evidence within it and determines the content of the record.
- Boundary reachability: The standard server builds the worker and the engine invokes it for a claimed assignment under the active task context.
- Evidence: [project lineage](https://github.com/BaaRai/ARTEX/blob/4b4d6495d46c871f78f65990ed3e9f39a84502a9/README.md#L1320-L1322), [task life cycle](https://github.com/BaaRai/ARTEX/blob/4b4d6495d46c871f78f65990ed3e9f39a84502a9/docs/ARCHITECTURE.md#L88-L99), [worker boundary](https://github.com/BaaRai/ARTEX/blob/4b4d6495d46c871f78f65990ed3e9f39a84502a9/agent/worker.go#L25-L29), [worker assembly](https://github.com/BaaRai/ARTEX/blob/4b4d6495d46c871f78f65990ed3e9f39a84502a9/server/task_llm.go#L891-L898), [execution handoff](https://github.com/BaaRai/ARTEX/blob/4b4d6495d46c871f78f65990ed3e9f39a84502a9/server/engine.go#L2419-L2426), [worker return](https://github.com/BaaRai/ARTEX/blob/4b4d6495d46c871f78f65990ed3e9f39a84502a9/agent/worker.go#L1036-L1044), [result triggers](https://github.com/BaaRai/ARTEX/blob/4b4d6495d46c871f78f65990ed3e9f39a84502a9/agent/planner.go#L247-L252).
- Basis: structural
- Confidence: high
- Caveats: A running server with no configured model cannot by itself exercise this judgment.

## S2 — Coordination

- State: A
- Function: Prevent two workers from interfering with one another while changing shared state.
- Disturbance / variety regulated: A second assignment could change the same state while the first worker still relies on it.
- Decisive decision or feedback right: Decide whether to defer competing work, assign compatible work or retire a stale holder.
- Decision owner: The planner in a task with the stateful coordination guard active.
- Supporting / enforcement mechanisms: The guard records the holder, signals a conflict, enforces temporary exclusion and releases the claim at the end of the assignment.
- Closure path: The planner receives the holder’s status and adjusts dispatch. An intervention can stop a stale assignment. A waiting worker can proceed after release.
- Why this is / is not agent-owned: The guard enforces exclusivity. The planner decides how to change the work in response to the particular conflict.
- Boundary reachability: The engine installs the same guard for planning and execution when enabled. The planner has a live intervention callback. This path excludes the mode in which the engine omits the guard.
- Distinct S1 units: Independently executing workers with separate assignment IDs and outputs.
- Inter-S1 disturbance: Concurrent changes to a shared resource can invalidate another worker’s observations.
- Attenuating coordination relation: The planner uses ownership and freshness to decide which work can continue alongside the current holder.
- Feedback into subsequent S1 behaviour: The competing assignment is withheld or changed. Cancellation and normal exit release the holder so pending work can resume.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The relation addresses a specific conflict between independently progressing assignments. The queue and message channel alone do not resolve it.
- Evidence: [mode boundary](https://github.com/BaaRai/ARTEX/blob/4b4d6495d46c871f78f65990ed3e9f39a84502a9/server/engine.go#L2906-L2916), [planner context](https://github.com/BaaRai/ARTEX/blob/4b4d6495d46c871f78f65990ed3e9f39a84502a9/server/engine.go#L1493-L1498), [worker context and release](https://github.com/BaaRai/ARTEX/blob/4b4d6495d46c871f78f65990ed3e9f39a84502a9/server/engine.go#L2352-L2356), [conflict signal](https://github.com/BaaRai/ARTEX/blob/4b4d6495d46c871f78f65990ed3e9f39a84502a9/intercept/stateful_guard.go#L3737-L3748), [planner decision](https://github.com/BaaRai/ARTEX/blob/4b4d6495d46c871f78f65990ed3e9f39a84502a9/agent/planner.go#L737), [intervention binding](https://github.com/BaaRai/ARTEX/blob/4b4d6495d46c871f78f65990ed3e9f39a84502a9/server/task_llm.go#L922-L928), [cancellation](https://github.com/BaaRai/ARTEX/blob/4b4d6495d46c871f78f65990ed3e9f39a84502a9/server/engine.go#L1166-L1176), [holder state and release tests](https://github.com/BaaRai/ARTEX/blob/4b4d6495d46c871f78f65990ed3e9f39a84502a9/agent/lease_status_test.go#L36-L86).
- Basis: structural
- Confidence: high
- Caveats: This witness covers a specific shared-state conflict. It does not imply coordination of every pair of assignments or a guarantee of progress.

## S3 — Inside-and-now control

- State: A(P)
- Function: Decide which outstanding commitments the task should keep, redirect or close.
- Disturbance / variety regulated: Results accumulate unevenly. An earlier commitment can lose its value while workers and time remain limited.
- Decisive decision or feedback right: Change the active work plan in light of aggregate progress and remaining obligations.
- Decision owner: The planner during automatic rounds. The supervising operator when revising or waiving the active task’s commitments through the panel.
- Supporting / enforcement mechanisms: The overview gathers goals, work and results. The engine delivers steering, checks open-goal status, records the operator decision and wakes planning.
- Closure path: The next eligible worker action receives the revised direction. An operator change updates the goal ledger and triggers a new assessment of remaining work.
- Why this is / is not agent-owned: The planner selects interventions across assignments. In the supervisory mode the operator decides which goal remains binding, and the planner works from that revised commitment.
- Boundary reachability: The server binds the planner controls and exposes authenticated goal management alongside the task overview. The stored change is passed back to the planner.
- Whole-system current view: The planner sees the goal set, recent results, ongoing work and applicable time constraints. The panel combines progress, active work, assignments and findings for the same task.
- Current-control decision scope: Allocate attention among outstanding goals, redirect in-flight work and revise the set of commitments against which overall completion is judged.
- Evidence: [round inputs](https://github.com/BaaRai/ARTEX/blob/4b4d6495d46c871f78f65990ed3e9f39a84502a9/agent/planner.go#L866-L888), [allocation under constraints](https://github.com/BaaRai/ARTEX/blob/4b4d6495d46c871f78f65990ed3e9f39a84502a9/agent/planner.go#L719-L731), [planner wiring](https://github.com/BaaRai/ARTEX/blob/4b4d6495d46c871f78f65990ed3e9f39a84502a9/server/task_llm.go#L911-L928), [live planning round](https://github.com/BaaRai/ARTEX/blob/4b4d6495d46c871f78f65990ed3e9f39a84502a9/server/engine.go#L1921-L1924), [worker handoff](https://github.com/BaaRai/ARTEX/blob/4b4d6495d46c871f78f65990ed3e9f39a84502a9/server/engine.go#L2392-L2398), [steering effect](https://github.com/BaaRai/ARTEX/blob/4b4d6495d46c871f78f65990ed3e9f39a84502a9/server/engine.go#L1094-L1100), [combined task view](https://github.com/BaaRai/ARTEX/blob/4b4d6495d46c871f78f65990ed3e9f39a84502a9/web/src/app/(main)/function/tasks/detail/_tabs/overview-tab.tsx#L362-L378), [supervisory controls](https://github.com/BaaRai/ARTEX/blob/4b4d6495d46c871f78f65990ed3e9f39a84502a9/server/server.go#L1218-L1225), [open goal revision](https://github.com/BaaRai/ARTEX/blob/4b4d6495d46c871f78f65990ed3e9f39a84502a9/server/goals_api.go#L223-L239), [goal change event](https://github.com/BaaRai/ARTEX/blob/4b4d6495d46c871f78f65990ed3e9f39a84502a9/server/manager.go#L3005-L3017), [waiver and reconsideration](https://github.com/BaaRai/ARTEX/blob/4b4d6495d46c871f78f65990ed3e9f39a84502a9/server/goals_api.go#L172-L195).
- Basis: structural
- Confidence: high
- Caveats: A stop button or one approval in isolation would fall short. The parent path changes what the whole task must still deliver.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Planner | Results or constraints call for a different use of current capacity | An instruction changes a running assignment before its next eligible action | [steering delivery](https://github.com/BaaRai/ARTEX/blob/4b4d6495d46c871f78f65990ed3e9f39a84502a9/server/engine.go#L1094-L1100) |
| Parent (`P`) | Task operator | Progress warrants withdrawing an open commitment from the required set | A recorded waiver wakes the planner to reassess all remaining goals | [decision and return](https://github.com/BaaRai/ARTEX/blob/4b4d6495d46c871f78f65990ed3e9f39a84502a9/server/goals_api.go#L176-L195) |

## S3* — Complementary audit

- State: A
- Function: Check whether a previously recorded finding still holds and return a separate disposition.
- Disturbance / variety regulated: The original record can remain unchanged even after the underlying condition has changed.
- Decisive decision or feedback right: Determine whether the new evidence supports the previous conclusion, shows a correction or leaves the matter unresolved.
- Decision owner: The separately assigned retester. The operator selects the case and the database enforces the return rules.
- Supporting / enforcement mechanisms: A dedicated conversation binds the case to a single review result. Conclusive verdicts require additional evidence. Completion and cancellation have different effects.
- Closure path: A completed fixed verdict changes the item’s triage status and uses the notification path. Formal verification has a separate evidence requirement.
- Why this is / is not agent-owned: The retester weighs fresh evidence and can disagree or abstain. A person initiating the review does not supply the verdict.
- Boundary reachability: The server seeds the retest role and exposes an authenticated request that creates and runs the separate conversation. The standard path is on demand.
- Claim being audited: Whether the condition described in a specific recorded result persists.
- Ordinary reporting path: A worker enters an observation or finding during the original task.
- Complementary access path: A new conversation receives the original record and requires a fresh check and corroboration before a conclusive result.
- Independence boundary: The reviewer has a distinct assignment and may return an inconclusive verdict. It can share a provider and see the original claim. Independence concerns the new observation and judgment.
- Who acts on findings: The server applies a completed correction to triage and informs the operator through the normal status path. An interrupted or inconclusive review cannot establish a correction.
- Evidence: [ordinary record](https://github.com/BaaRai/ARTEX/blob/4b4d6495d46c871f78f65990ed3e9f39a84502a9/docs/ARCHITECTURE.md#L95-L99), [role seed](https://github.com/BaaRai/ARTEX/blob/4b4d6495d46c871f78f65990ed3e9f39a84502a9/server/finding_retests.go#L212-L225), [operator entry](https://github.com/BaaRai/ARTEX/blob/4b4d6495d46c871f78f65990ed3e9f39a84502a9/server/server.go#L1267-L1269), [new conversation](https://github.com/BaaRai/ARTEX/blob/4b4d6495d46c871f78f65990ed3e9f39a84502a9/server/finding_retests.go#L95-L115), [separate judgment](https://github.com/BaaRai/ARTEX/blob/4b4d6495d46c871f78f65990ed3e9f39a84502a9/agent/retester.go#L6-L13), [single result and corroboration](https://github.com/BaaRai/ARTEX/blob/4b4d6495d46c871f78f65990ed3e9f39a84502a9/db/finding_retests.go#L230-L257), [terminal result checks](https://github.com/BaaRai/ARTEX/blob/4b4d6495d46c871f78f65990ed3e9f39a84502a9/db/finding_retests.go#L268-L293), [verification boundary](https://github.com/BaaRai/ARTEX/blob/4b4d6495d46c871f78f65990ed3e9f39a84502a9/db/finding_retests.go#L300-L315), [triage and notification](https://github.com/BaaRai/ARTEX/blob/4b4d6495d46c871f78f65990ed3e9f39a84502a9/db/finding_retests.go#L317-L340).
- Basis: structural
- Confidence: high
- Caveats: The executable fixed-status branch changes triage even though a nearby comment describes status as untouched. It does not promote formal verification. No always-on review is claimed.

## S4 — Outside-and-then intelligence

- State: —
- Function: Develop alternatives for adapting the task’s capabilities to a changing external environment.
- Disturbance / variety regulated: New observations can surprise a predictor, previous work may contain useful lessons and requested capabilities can be missing.
- Decisive decision or feedback right: Compare prospective capability changes with what current operations can sustain and return a choice to the controller.
- Decision owner: No such owner identified at this boundary.
- Supporting / enforcement mechanisms: The predictive sidecar can affect current priority. Background consolidation can add work. Earlier lessons can enter a prompt, and the platform lists missing skills.
- Closure path: These paths alter immediate work, supply context or report unmet needs. The documented harness improvement loop remains a proposal.
- Why this is / is not agent-owned: The predictive path anticipates an individual outcome. No reviewed path develops alternatives for future capability and negotiates them with current control.
- Evidence: [predictive modes](https://github.com/BaaRai/ARTEX/blob/4b4d6495d46c871f78f65990ed3e9f39a84502a9/docs/jepa.md#L22-L30), [scope of effects](https://github.com/BaaRai/ARTEX/blob/4b4d6495d46c871f78f65990ed3e9f39a84502a9/docs/jepa.md#L200-L205), [signal return](https://github.com/BaaRai/ARTEX/blob/4b4d6495d46c871f78f65990ed3e9f39a84502a9/server/jepa.go#L288-L298), [background additions](https://github.com/BaaRai/ARTEX/blob/4b4d6495d46c871f78f65990ed3e9f39a84502a9/docs/dreamer-background.md#L10-L18), [effect on planning](https://github.com/BaaRai/ARTEX/blob/4b4d6495d46c871f78f65990ed3e9f39a84502a9/docs/dreamer-background.md#L137-L143), [lesson modes](https://github.com/BaaRai/ARTEX/blob/4b4d6495d46c871f78f65990ed3e9f39a84502a9/server/lessons.go#L17-L41), [read-only skill backlog](https://github.com/BaaRai/ARTEX/blob/4b4d6495d46c871f78f65990ed3e9f39a84502a9/server/skill_gaps.go#L9-L13), [improvement contract and current state](https://github.com/BaaRai/ARTEX/blob/4b4d6495d46c871f78f65990ed3e9f39a84502a9/RSI.md#L1-L20).
- Basis: structural
- Confidence: medium
- Caveats: External training and a future implementation of the proposed improvement process could change this boundary.

### Absence scope

- Surfaces inspected: The optional predictive service, background consolidation, cross-task memory, skill-gap reporting and the improvement contract.
- Plausible first-party paths checked: Forecasting a single outcome, reprioritizing ready work, inserting a new assignment, returning a lesson and proposing a harness edit.
- Why no material first-party path remains: The implemented paths support current work or record a gap. The documented capability-change process is explicitly unbuilt. No path connects a prospective choice about the external environment to a change in the task’s capabilities.

## S5 — Policy and identity

- State: —
- Function: Resolve a dispute about the task’s ultimate mandate and return a binding policy decision.
- Disturbance / variety regulated: An operator can change an open goal or decline an action while authorization boundaries remain in force.
- Decisive decision or feedback right: Settle a conflict over the enduring purpose or governing policy of the system in focus.
- Decision owner: No such decision owner established in the supported task modes.
- Supporting / enforcement mechanisms: The operator controls task commitments and individual approvals. Separate controls enforce scope.
- Closure path: A waiver changes completion criteria and a scope decision constrains current work. These are decisions within the commissioned purpose.
- Why this is / is not agent-owned: The evidence shows who can intervene in the current assignment. It does not identify a path for adjudicating a conflict over the mandate itself.
- Evidence: [separate approval domains](https://github.com/BaaRai/ARTEX/blob/4b4d6495d46c871f78f65990ed3e9f39a84502a9/docs/managed-execution-scope-and-audit.md#L107-L111), [decision attribution](https://github.com/BaaRai/ARTEX/blob/4b4d6495d46c871f78f65990ed3e9f39a84502a9/docs/ARCHITECTURE.md#L143-L147), [operator waiver](https://github.com/BaaRai/ARTEX/blob/4b4d6495d46c871f78f65990ed3e9f39a84502a9/server/goals_api.go#L172-L192), [change of instance](https://github.com/BaaRai/ARTEX/blob/4b4d6495d46c871f78f65990ed3e9f39a84502a9/server/retarget.go#L16-L20), [future policy work](https://github.com/BaaRai/ARTEX/blob/4b4d6495d46c871f78f65990ed3e9f39a84502a9/docs/managed-execution-scope-and-audit.md#L171-L186).
- Basis: structural
- Confidence: medium
- Caveats: Authority in a commissioning institution may exist outside the public task runtime.

### Absence scope

- Surfaces inspected: Task management, goal waivers, reassignment to a replacement instance, permission boundaries and the documented policy roadmap.
- Plausible first-party paths checked: An authenticated operator changes a commitment, grants a bounded permission or replaces the reviewed instance.
- Why no material first-party path remains: The decisions remain bounded by the original mandate. Proposed policy controls are distinct from an operating route for escalating and resolving an identity-level issue.

## Distributed OSS parent arrangement

The repository identifies itself as a community continuation with independent changes. Its maintainers decide what ships. This does not give them a standing right to resolve the commitments of a particular installation. The parent right credited here belongs to the task operator.

## Self-hosted and non-human modes

Automated planning and worker decisions remain possible without continuous supervision. A configured model is required. The optional retest needs a request, while the independent judgment remains with its assigned role. The shared-state coordination claim is limited to the enabled path.

## Recursion

The active task sets the scope of the whole-system view. Cross-task orchestration, product development and external governance sit outside this assessment.

## Variety and escalation

A live conflict narrows which worker can act. A changed goal reshapes the task as a whole. A retest can revise triage without satisfying the distinct formal verification gate. These paths send different information to different decision holders.

## Evidence gaps

Static source review of the specified continuation only. No runtime, other fork, production deployment, external policy process or accuracy measurement was examined. A separate version needs its own review. The documentation and tests describe supported paths, without demonstrating how often they are exercised.
