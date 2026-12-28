---
harness_id: pentagi
project_name: PentAGI
repository: https://github.com/vxcontrol/pentagi
review_ref: bfe9bf15a5748c71d265cad6c1ef8eab293ce98b
reviewed_at: 2026-12-27
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: —
autonomy_s3: A(P)
autonomy_s3_star: A
autonomy_s4: —
autonomy_s5: —
---

# PentAGI

## Review boundary

- System in focus: One self-hosted PentAGI flow and its active task, including any assistant attached to that flow.
- Purpose and identity: Return a review and an accountable record of work under a user mandate.
- Relevant environment: User requests, changing observations, the model provider, stored evidence and finite execution capacity.
- Standard-distribution boundary: The backend controllers and providers, bundled role instructions, persisted task state, local web client and permission-checked API.
- Credited operating / distribution surfaces: The flow, task and subtask workers, primary agent, plan refiner, progress mentor, flow-aware assistant, usage view and user input path.
- Adjacent first-party surfaces excluded from ownership: Installer workflows, diagnostic tools, development tests, contributor processes and management of external inference or observability services.
- First-party operating / deployment modes considered: The automatic task loop and an operator-supported flow with the first-party assistant. Separate user flows are outside the unit of analysis.
- Recursion level: One flow’s current commitment. The task queue and individual agent turns sit below it.
- Reviewed revision: [bfe9bf15a5748c71d265cad6c1ef8eab293ce98b](https://github.com/vxcontrol/pentagi/tree/bfe9bf15a5748c71d265cad6c1ef8eab293ce98b).
- Observation date: 2026-12-27
- Generated Profile version: `0.2.4`
- Generated Methodology version: `0.3.8`
- Current Profile version: `0.2.4`
- Current Methodology version: `0.3.8`

## Repository architecture

The flow worker passes a request to an active task. A task takes the next subtask from persistent storage and runs an agent against its own message chain. The worker distinguishes a request for input from a completed result. After a step finishes, the refiner can change the outstanding plan. A reporting stage writes the result.

An optional assistant has a separate conversation. The controller supplies a live connection to the flow, making status and plan changes available under explicit state constraints. The monitoring path samples execution independently of the final write-up.

## Operational model

The primary agent owns local completion. The refiner can change which commitments will remain after it. An assistant can answer separate questions or carry a user intervention. Those are different roles even when they share a provider.

## S1 — Operations

- State: A
- Function: Carry a bounded subtask through observation, decision and return of a result.
- Disturbance / variety regulated: A worker may encounter new evidence, incomplete input or an unsuccessful intermediate action.
- Decisive decision or feedback right: Choose the next response, request missing information or declare the local work complete.
- Decision owner: The primary agent attached to the subtask.
- Supporting / enforcement mechanisms: The controller maintains state, dispatches turns and records waiting, completion and failure.
- Closure path: Results re-enter the message chain. A user reply resumes the waiting item. Completion returns control to the task worker.
- Why this is / is not agent-owned: The worker can persist and resume the conversation. It cannot decide what evidence is sufficient without the agent’s result.
- Boundary reachability: The task loop starts a subtask worker, which calls the primary provider and interprets its distinct return states.
- Evidence: [task loop](https://github.com/vxcontrol/pentagi/blob/bfe9bf15a5748c71d265cad6c1ef8eab293ce98b/backend/pkg/controller/task.go#L382-L416), [worker outcome handling](https://github.com/vxcontrol/pentagi/blob/bfe9bf15a5748c71d265cad6c1ef8eab293ce98b/backend/pkg/controller/subtask.go#L293-L350), [completion and question paths](https://github.com/vxcontrol/pentagi/blob/bfe9bf15a5748c71d265cad6c1ef8eab293ce98b/backend/pkg/providers/provider.go#L855-L924), [primary execution](https://github.com/vxcontrol/pentagi/blob/bfe9bf15a5748c71d265cad6c1ef8eab293ce98b/backend/pkg/providers/provider.go#L928-L942), [feedback in the chain](https://github.com/vxcontrol/pentagi/blob/bfe9bf15a5748c71d265cad6c1ef8eab293ce98b/backend/pkg/providers/performer.go#L221-L263), [reply delivery](https://github.com/vxcontrol/pentagi/blob/bfe9bf15a5748c71d265cad6c1ef8eab293ce98b/backend/pkg/controller/subtask.go#L259-L275).
- Basis: structural
- Confidence: high
- Caveats: Waiting for information transfers the specific answer to a user. It does not delegate every subsequent decision.

## S2 — Coordination

- State: —
- Function: Stabilize interference between distinct operational units in one flow.
- Disturbance / variety regulated: A plan edit can invalidate a worker that still refers to an earlier queue entry.
- Decisive decision or feedback right: Resolve incompatible local claims between separate producers and return the adjustment to both.
- Decision owner: No such inter-unit owner established. The flow controller serializes execution and protects plan changes.
- Supporting / enforcement mechanisms: The state check refuses an edit while work is running. Replacing entries invalidates stale worker references.
- Closure path: A revised plan affects the next item selected by the same execution loop.
- Why this is / is not agent-owned: The demonstrated collision is between a supervisory edit and its execution state. An independently acting second producer conflicting over that assignment is not demonstrated.
- Evidence: [serial task consumption](https://github.com/vxcontrol/pentagi/blob/bfe9bf15a5748c71d265cad6c1ef8eab293ce98b/backend/pkg/controller/task.go#L382-L416), [idle task settlement](https://github.com/vxcontrol/pentagi/blob/bfe9bf15a5748c71d265cad6c1ef8eab293ce98b/backend/pkg/controller/flow.go#L994-L1016), [assistant run lock](https://github.com/vxcontrol/pentagi/blob/bfe9bf15a5748c71d265cad6c1ef8eab293ce98b/backend/pkg/controller/assistant.go#L623-L628), [assistant intervention rules](https://github.com/vxcontrol/pentagi/blob/bfe9bf15a5748c71d265cad6c1ef8eab293ce98b/backend/pkg/templates/prompts/assistant.tmpl#L365-L391), [live edit guard](https://github.com/vxcontrol/pentagi/blob/bfe9bf15a5748c71d265cad6c1ef8eab293ce98b/backend/pkg/providers/assistant.go#L593-L604), [stale worker handling](https://github.com/vxcontrol/pentagi/blob/bfe9bf15a5748c71d265cad6c1ef8eab293ce98b/backend/pkg/providers/assistant.go#L658-L682), [next worker selection](https://github.com/vxcontrol/pentagi/blob/bfe9bf15a5748c71d265cad6c1ef8eab293ce98b/backend/pkg/controller/subtasks.go#L181-L206), [user file conflict check](https://github.com/vxcontrol/pentagi/blob/bfe9bf15a5748c71d265cad6c1ef8eab293ce98b/frontend/src/features/flows/files/flow-files-conflicts.ts#L16-L38).
- Basis: structural
- Confidence: medium
- Caveats: Several agents and conversations can exist in the product. This judgment is confined to the active flow.

### Absence scope

- Surfaces inspected: Subtask scheduling, assistant operations, plan replacement, cache invalidation and user file conflict handling.
- Plausible first-party paths checked: An idle task settled before a new message, the assistant’s run lock, a plan edit while work is active, duplicate entries removed by the refiner and file overwrite prompts.
- Why no material first-party path remains: These paths control one queue, maintain referential consistency or protect a user operation. None establishes a separate adjustment between independently producing work units.

## S3 — Inside-and-now control

- State: A(P)
- Function: Reallocate a flow’s remaining commitments in light of progress.
- Disturbance / variety regulated: Completed work makes some planned items redundant while the number of remaining slots declines.
- Decisive decision or feedback right: Remove, consolidate or reprioritize commitments in the remaining plan.
- Decision owner: The refiner in the automatic loop. In an explicit plan intervention the authorized flow operator decides the change and the assistant carries it out.
- Supporting / enforcement mechanisms: The provider assembles the current view. Storage, plan validation, permission checks and the ceiling enforce the choice.
- Closure path: A successful revision replaces pending entries. On resumption the next worker reads the revised list.
- Why this is / is not agent-owned: The ceiling limits the size of the result. The refiner or intervening operator chooses which commitments to retain.
- Boundary reachability: The task loop calls the refiner after execution. The controller also connects a live flow to the assistant and registers control callbacks when available.
- Whole-system current view: The refiner receives the task history, completed and planned items, available slots and, when space permits, execution summaries. A flow operator can inspect status, outstanding work, outcomes and aggregate usage.
- Current-control decision scope: The current plan as a whole, including removing obsolete commitments and changing what will run next.
- Evidence: [refiner inputs](https://github.com/vxcontrol/pentagi/blob/bfe9bf15a5748c71d265cad6c1ef8eab293ce98b/backend/pkg/providers/provider.go#L455-L498), [rendered decision context](https://github.com/vxcontrol/pentagi/blob/bfe9bf15a5748c71d265cad6c1ef8eab293ce98b/backend/pkg/providers/provider.go#L517-L552), [priority and capacity rule](https://github.com/vxcontrol/pentagi/blob/bfe9bf15a5748c71d265cad6c1ef8eab293ce98b/backend/pkg/templates/prompts/refiner.tmpl#L145-L155), [decision applied](https://github.com/vxcontrol/pentagi/blob/bfe9bf15a5748c71d265cad6c1ef8eab293ce98b/backend/pkg/providers/performers.go#L301-L352), [persistence and reread](https://github.com/vxcontrol/pentagi/blob/bfe9bf15a5748c71d265cad6c1ef8eab293ce98b/backend/pkg/controller/subtasks.go#L123-L206), [operator view](https://github.com/vxcontrol/pentagi/blob/bfe9bf15a5748c71d265cad6c1ef8eab293ce98b/frontend/src/features/flows/dashboard/flow-dashboard-overview.tsx#L13-L66), [edit authority](https://github.com/vxcontrol/pentagi/blob/bfe9bf15a5748c71d265cad6c1ef8eab293ce98b/backend/pkg/graph/schema.resolvers.go#L93-L161), [assistant binding](https://github.com/vxcontrol/pentagi/blob/bfe9bf15a5748c71d265cad6c1ef8eab293ce98b/backend/pkg/controller/assistant.go#L295-L305), [control registration](https://github.com/vxcontrol/pentagi/blob/bfe9bf15a5748c71d265cad6c1ef8eab293ce98b/backend/pkg/tools/tools.go#L958-L984), [operator plan revision](https://github.com/vxcontrol/pentagi/blob/bfe9bf15a5748c71d265cad6c1ef8eab293ce98b/backend/pkg/templates/prompts/assistant.tmpl#L351-L390), [changed work](https://github.com/vxcontrol/pentagi/blob/bfe9bf15a5748c71d265cad6c1ef8eab293ce98b/backend/pkg/providers/assistant.go#L638-L699).
- Basis: structural
- Confidence: high
- Caveats: A failed advisory revision may leave an existing plan intact. A simple answer to a subtask question is insufficient for the parent mode.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Plan refiner | Results change the value of pending work | A validated change replaces the plan read by the next subtask | [refinement loop](https://github.com/vxcontrol/pentagi/blob/bfe9bf15a5748c71d265cad6c1ef8eab293ce98b/backend/pkg/controller/subtasks.go#L123-L197) |
| Parent (`P`) | Authorized flow operator | The user intervenes in the current plan after inspecting its state | The assistant carries the requested revision into the waiting flow and returns it to execution | [intervention protocol](https://github.com/vxcontrol/pentagi/blob/bfe9bf15a5748c71d265cad6c1ef8eab293ce98b/backend/pkg/templates/prompts/assistant.tmpl#L351-L390) |

## S3* — Complementary audit

- State: A
- Function: Challenge the current worker’s apparent progress during an extended execution.
- Disturbance / variety regulated: Repeated activity may conceal a stalled assignment before the worker reports a result.
- Decisive decision or feedback right: Judge whether the observed sequence advances the stated objective and return a corrective assessment.
- Decision owner: A separately invoked adviser in the mentor role. The primary agent decides how to respond.
- Supporting / enforcement mechanisms: An execution monitor selects occasions for review. The runtime captures the trace and returns the resulting advice.
- Closure path: The mentor assessment accompanies the original observation into the worker’s next decision. The worker can revise or end the current effort.
- Why this is / is not agent-owned: The threshold chooses a sample. It cannot judge whether the recorded activity was useful. That interpretation is delegated to the adviser.
- Boundary reachability: The primary executor registers the adviser. With monitoring enabled, the executor can call it without the worker requesting a review.
- Claim being audited: Continued activity still serves the active subtask.
- Ordinary reporting path: The worker reports its own outcome, which later contributes to the task write-up.
- Complementary access path: The runtime supplies recent messages, logged actions, the current observation and the stored subtask objective before completion.
- Independence boundary: The monitor controls sampling and a separate model call makes the judgment. The adviser sees a bounded execution record, without independent access to all external facts.
- Who acts on findings: The worker receives the assessment in its live chain. It is advisory and does not directly replace the plan.
- Evidence: [ordinary report](https://github.com/vxcontrol/pentagi/blob/bfe9bf15a5748c71d265cad6c1ef8eab293ce98b/backend/pkg/controller/task.go#L421-L458), [adviser available](https://github.com/vxcontrol/pentagi/blob/bfe9bf15a5748c71d265cad6c1ef8eab293ce98b/backend/pkg/tools/tools.go#L1042-L1058), [monitor trigger](https://github.com/vxcontrol/pentagi/blob/bfe9bf15a5748c71d265cad6c1ef8eab293ce98b/backend/pkg/providers/helpers.go#L166-L210), [runtime sampling](https://github.com/vxcontrol/pentagi/blob/bfe9bf15a5748c71d265cad6c1ef8eab293ce98b/backend/pkg/providers/performer.go#L418-L433), [raw evidence selection](https://github.com/vxcontrol/pentagi/blob/bfe9bf15a5748c71d265cad6c1ef8eab293ce98b/backend/pkg/providers/performers.go#L916-L962), [separate adviser call](https://github.com/vxcontrol/pentagi/blob/bfe9bf15a5748c71d265cad6c1ef8eab293ce98b/backend/pkg/providers/handlers.go#L208-L234), [reply recorded](https://github.com/vxcontrol/pentagi/blob/bfe9bf15a5748c71d265cad6c1ef8eab293ce98b/backend/pkg/providers/performer.go#L226-L259), [interpretation of feedback](https://github.com/vxcontrol/pentagi/blob/bfe9bf15a5748c71d265cad6c1ef8eab293ce98b/backend/docs/flow_execution.md#L1075-L1088).
- Basis: structural
- Confidence: medium
- Caveats: This narrow claim concerns progress. It does not establish that the final report was independently verified or that the adviser can compel a correction.

## S4 — Outside-and-then intelligence

- State: —
- Function: Develop prospective adaptations of the flow’s capability in response to its environment.
- Disturbance / variety regulated: Current plans may become obsolete and previous observations may be useful again.
- Decisive decision or feedback right: Select a future capability change and return it for consideration against present commitments.
- Decision owner: No such owner identified in the reviewed flow.
- Supporting / enforcement mechanisms: Planning, memory retrieval, the refiner and the operator’s plan editor.
- Closure path: Persisted experience can inform present tasks. The refiner reallocates the remaining work within the existing mandate.
- Why this is / is not agent-owned: A change of plan or a retrieved memory does not on its own establish a prospective capability decision.
- Evidence: [task planner](https://github.com/vxcontrol/pentagi/blob/bfe9bf15a5748c71d265cad6c1ef8eab293ce98b/backend/pkg/providers/performers.go#L824-L862), [knowledge lifecycle](https://github.com/vxcontrol/pentagi/blob/bfe9bf15a5748c71d265cad6c1ef8eab293ce98b/backend/docs/flow_execution.md#L722-L740), [memory lookup](https://github.com/vxcontrol/pentagi/blob/bfe9bf15a5748c71d265cad6c1ef8eab293ce98b/backend/pkg/tools/memory.go#L50-L97), [scope of plan revision](https://github.com/vxcontrol/pentagi/blob/bfe9bf15a5748c71d265cad6c1ef8eab293ce98b/backend/pkg/templates/prompts/refiner.tmpl#L145-L156), [operator return](https://github.com/vxcontrol/pentagi/blob/bfe9bf15a5748c71d265cad6c1ef8eab293ce98b/backend/pkg/templates/prompts/assistant.tmpl#L373-L383).
- Basis: structural
- Confidence: medium
- Caveats: The finding does not extend to an organization learning from multiple completed flows.

### Absence scope

- Surfaces inspected: Planner, memory, mentor, refiner, operator controls and reporting.
- Plausible first-party paths checked: Earlier experience retrieved for a new question, a suggested course correction and a user changing pending work.
- Why no material first-party path remains: Each identified decision serves an existing assignment. No path develops alternatives for future environmental conditions and negotiates their adoption with current control.

## S5 — Policy and identity

- State: —
- Function: Settle a dispute about the flow’s governing purpose or ultimate rules.
- Disturbance / variety regulated: A task may need clarification, an authorized edit or early termination.
- Decisive decision or feedback right: Resolve an identity-level question and return the governing decision into later operation.
- Decision owner: The user commissions work. The reviewed interfaces assign no separate policy-resolution role.
- Supporting / enforcement mechanisms: Permission checks, user questions, task input and terminal state transitions.
- Closure path: A reply continues the pending task, or a permitted intervention changes its plan or ends it.
- Why this is / is not agent-owned: The agent’s discretion to request clarification does not extend to settling ultimate policy.
- Evidence: [flow editing rights](https://github.com/vxcontrol/pentagi/blob/bfe9bf15a5748c71d265cad6c1ef8eab293ce98b/backend/pkg/graph/schema.resolvers.go#L93-L168), [input semantics](https://github.com/vxcontrol/pentagi/blob/bfe9bf15a5748c71d265cad6c1ef8eab293ce98b/backend/pkg/controller/flow.go#L1499-L1551), [question and return](https://github.com/vxcontrol/pentagi/blob/bfe9bf15a5748c71d265cad6c1ef8eab293ce98b/backend/docs/flow_execution.md#L910-L921), [operational boundaries](https://github.com/vxcontrol/pentagi/blob/bfe9bf15a5748c71d265cad6c1ef8eab293ce98b/backend/pkg/templates/prompts/assistant.tmpl#L381-L391).
- Basis: structural
- Confidence: medium
- Caveats: Installation policy and organizational authority may be supplied outside this flow.

### Absence scope

- Surfaces inspected: Flow creation, user input, permission checks, assistant intervention and completion handling.
- Plausible first-party paths checked: A user deciding a pending question, redirecting a plan or closing the flow.
- Why no material first-party path remains: These enforce an existing assignment or start another one. The reviewed system does not route a conflict of governing purpose to an authority and apply a returned policy.

## Distributed OSS parent arrangement

No maintainer decision is needed for a running flow to change its plan. The relevant human authority is local to the authorized operator of that flow.

## Self-hosted and non-human modes

The self-hosted task loop can refine work without an assistant. Intervention through the assistant is a separate supported mode. Monitoring can be disabled, which removes the progress-review witness for that deployment.

## Recursion

A task and its subtasks form a work hierarchy. The evidence supports a local operational loop without establishing a complete viable system at every nested level.

## Variety and escalation

A waiting state carries missing information back to a user. The mentor can interrupt an unproductive pattern with advice. These ordinary routes do not by themselves establish an exceptional channel across regulatory levels.

## Evidence gaps

Static evidence does not establish the frequency of effective intervention, the independence of underlying model providers or whether workers follow the mentor’s advice. The separate question of independent validation of final conclusions remains open.
