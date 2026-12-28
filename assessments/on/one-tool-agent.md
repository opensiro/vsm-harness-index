---
harness_id: one-tool-agent
project_name: One Tool Agent
repository: https://github.com/family-digital/one-tool-agent
review_ref: 738ed7786f56afeff63eb0f329ff485cad50a988
reviewed_at: 2026-12-17
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: —
autonomy_s3: —
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---
# One Tool Agent

## Review boundary

- System in focus: The released Python agent loop for one task, including its interpreter sandbox and native transcript modes, as instantiated by the experiment runner.
- Purpose and identity: Model-directed completion of a bounded task using a persistent Python execution tool.
- Relevant environment: Task statement and input files, external Anthropic model endpoint, Docker host, operator-selected configuration.
- Standard-distribution boundary: The first-party rerun package, not the original production harness used for the published experiments.
- Credited operating / distribution surfaces: Native model-call loop, seven prompt arms, persistent interpreter, tool-result return, context-edit modes, run limits and runner's native instantiation.
- Adjacent first-party surfaces excluded from ownership: Research campaign scheduler, external Claude Code comparison arm, post-run grading/statistics and repository development/CI are not organs of the single-task runtime. [METHOD.md](https://github.com/family-digital/one-tool-agent/blob/738ed7786f56afeff63eb0f329ff485cad50a988/METHOD.md#L162-L180) distinguishes original runs from the released rebuild.
- First-party operating / deployment modes considered: Minimal, framed, prescriptive, Freehand, Freehand without meter, no-prompt and be-curious; all native Python-loop modes. Hosted inference and container infrastructure are supporting dependencies.
- Recursion level: One native task agent and its tool loop; replicated experiment jobs are separate instances.
- Reviewed revision: 738ed7786f56afeff63eb0f329ff485cad50a988
- Observation date: 2026-12-17
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The launcher stages a per-task workspace, chooses an arm and creates an interpreter container. The native loop supplies the task, tool schema and optional guidance to a model; replies with tool calls dispatch Python and append results, while an answer without calls ends the run. The same Python process retains variables between calls unless reset or terminated. The Freehand arms additionally let the model modify its own serialized conversation with validation and fallback. The campaign driver grades outcomes after the run and stores separate records. [harness/run.py](https://github.com/family-digital/one-tool-agent/blob/738ed7786f56afeff63eb0f329ff485cad50a988/harness/run.py#L102-L142), [harness/agent.py](https://github.com/family-digital/one-tool-agent/blob/738ed7786f56afeff63eb0f329ff485cad50a988/harness/agent.py#L249-L365), [harness/sandbox.py](https://github.com/family-digital/one-tool-agent/blob/738ed7786f56afeff63eb0f329ff485cad50a988/harness/sandbox.py#L104-L147).

## Operational model

One model-directed task cell chooses code, consumes interpreter feedback and chooses whether to continue or answer. The deterministic host meters cost/time/steps, maintains the conversation, and isolates tool execution. Parallel experiment runs are not delegated workers of this cell; each has its own task, model and workspace.

## S1 — Operations

- State: A
- Function: Complete the given task through model-directed Python actions and iterative observations.
- Disturbance / variety regulated: Task input differences, intermediate results, tool failures, lost interpreter state and limited context.
- Decisive decision or feedback right: Choose executable code and subsequent calls or terminate with an answer.
- Decision owner: The model in the native agent loop.
- Supporting / enforcement mechanisms: Prompt arm, message transport, Python tool schema, interpreter, meter, context validation and finite run limits.
- Closure path: Model call selects code, interpreter executes, result returns to model, which selects the next action or answer.
- Boundary reachability: The documented runner calls the first-party agent.run with a native Sandbox in every non-Claude-Code arm; no user-built orchestration is necessary.
- Why this is / is not agent-owned: The host constrains and executes calls, but cannot select materially equivalent task-specific code or completion without the model.
- Evidence: [harness/agent.py](https://github.com/family-digital/one-tool-agent/blob/738ed7786f56afeff63eb0f329ff485cad50a988/harness/agent.py#L249-L336); [harness/run.py](https://github.com/family-digital/one-tool-agent/blob/738ed7786f56afeff63eb0f329ff485cad50a988/harness/run.py#L102-L120); [harness/sandbox.py](https://github.com/family-digital/one-tool-agent/blob/738ed7786f56afeff63eb0f329ff485cad50a988/harness/sandbox.py#L104-L147); [tests/test_agent.py](https://github.com/family-digital/one-tool-agent/blob/738ed7786f56afeff63eb0f329ff485cad50a988/tests/test_agent.py#L63-L89)
- Basis: structural
- Confidence: high
- Caveats: Source and test inspection only; no provider call or sandbox execution in this assessment.

## S2 — Coordination

- State: —
- Function: No distinct in-boundary inter-S1 coordination function.
- Disturbance / variety regulated: Possible overlapping interpreter calls or parallel experiment jobs.
- Decisive decision or feedback right: No inter-unit interference resolution among autonomous operational units.
- Decision owner: Not established.
- Supporting / enforcement mechanisms: Sequential dispatch, per-run container/workspace isolation and experiment pool/record lock.
- Closure path: Tool results return to their single caller; independent trial records are appended, not fed to peer agents.
- Why this is / is not agent-owned: Tool plurality and independent repetitions do not form cooperating S1 units or an explicitly resolving coordination relation.
- Evidence: [harness/agent.py](https://github.com/family-digital/one-tool-agent/blob/738ed7786f56afeff63eb0f329ff485cad50a988/harness/agent.py#L289-L327); [harness/run.py](https://github.com/family-digital/one-tool-agent/blob/738ed7786f56afeff63eb0f329ff485cad50a988/harness/run.py#L187-L230).
- Basis: structural
- Confidence: high
- Caveats: No inference from campaign concurrency to an organizational system.

### Absence scope

- Surfaces inspected: Native loop, tool schema/dispatch, sandbox and experiment thread pool.
- Plausible first-party paths checked: Multiple tool calls, shared interpreter state, independent trial scheduling and record synchronization.
- Why no material first-party path remains: Calls are actions of one task cell, while separate trials neither exchange commitments nor receive conflict-resolution feedback.

## S3 — Inside-and-now control

- State: —
- Function: No established organizational current-control loop beyond bounded task execution.
- Disturbance / variety regulated: Local run spending, time, step limit and interpreter failures.
- Decisive decision or feedback right: No whole-current resource/commitment or priority decision regulating the operations of the system as a whole separately from the task.
- Decision owner: Not established; experiment operator provides parameters.
- Supporting / enforcement mechanisms: Limits, Meter, timeout, sandbox stop/reset and campaign spending threshold.
- Closure path: Predetermined limits end the run or prevent a new experiment job, while the model uses meter/tool feedback to continue its task.
- Why this is / is not agent-owned: Local metering and action/resource enforcement are task operation, and the campaign cap is a separate research-run admission rule, not an operator feedback organ exposed by the task runtime.
- Evidence: [harness/agent.py](https://github.com/family-digital/one-tool-agent/blob/738ed7786f56afeff63eb0f329ff485cad50a988/harness/agent.py#L147-L160); [harness/agent.py](https://github.com/family-digital/one-tool-agent/blob/738ed7786f56afeff63eb0f329ff485cad50a988/harness/agent.py#L249-L339); [harness/run.py](https://github.com/family-digital/one-tool-agent/blob/738ed7786f56afeff63eb0f329ff485cad50a988/harness/run.py#L200-L232).
- Basis: structural
- Confidence: high
- Caveats: The run-level control mechanism and campaign cap are real constraints but no separate first-party current-control decision/return path was found.

### Absence scope

- Surfaces inspected: Run limits, meter, interpreter lifecycle, campaign cap, operator arguments.
- Plausible first-party paths checked: Agent self-budgeting, deterministic stops, human selecting limits at launch, account-refusal halt, pooled trial admission.
- Why no material first-party path remains: These expose preset per-task constraints, operation decisions and adjacent experiment control, not an in-boundary S3-specific management or legitimate parent decision-feedback loop.

## S3* — Complementary audit

- State: —
- Function: No independent corrective audit path in the assessed runtime.
- Disturbance / variety regulated: Correctness of answer and observability of execution.
- Decisive decision or feedback right: No complementary independent judgment returned to shared control for corrective operation.
- Decision owner: Not established; post-run score is computed by experiment evaluator.
- Supporting / enforcement mechanisms: Tool results, logs, transcript validation, grade function.
- Closure path: Tool results and malformed-transcript feedback affect the same operational model; scoring occurs after the workspace is removed and records results only.
- Why this is / is not agent-owned: The independent answer key scores a completed trial, without feeding findings back into the operational cell for correction.
- Evidence: [harness/agent.py](https://github.com/family-digital/one-tool-agent/blob/738ed7786f56afeff63eb0f329ff485cad50a988/harness/agent.py#L341-L365); [harness/run.py](https://github.com/family-digital/one-tool-agent/blob/738ed7786f56afeff63eb0f329ff485cad50a988/harness/run.py#L125-L142); [harness/grade.py](https://github.com/family-digital/one-tool-agent/blob/738ed7786f56afeff63eb0f329ff485cad50a988/harness/grade.py#L115-L121).
- Basis: structural
- Confidence: high
- Caveats: No assumption that test fixtures or benchmark scoring are runtime audit.

### Absence scope

- Surfaces inspected: Tool observation, transcript checks, grader, runner recording and test fixtures.
- Plausible first-party paths checked: Model self-check, API rejected edits, independent answer-key grading and retained records.
- Why no material first-party path remains: Validation is routine host enforcement; the grader is terminal and does not request or enforce corrective change in a running system.

## S4 — Outside-and-then intelligence

- State: —
- Function: No established prospective adaptation of the runtime's organizational capability.
- Disturbance / variety regulated: Current task information and context size.
- Decisive decision or feedback right: No outside-and-future-informed choice of capability or organizational adaptation.
- Decision owner: Not established.
- Supporting / enforcement mechanisms: Editable conversation, context-validation fallback, external campaign comparison and fixed selectable arms.
- Closure path: Model edits context for subsequent calls of the same task; research results are retained outside it.
- Why this is / is not agent-owned: Context management modifies working information in S1; research of different harness designs is not a shipped adaptation organ that selects and deploys a new organizational capability.
- Evidence: [harness/agent.py](https://github.com/family-digital/one-tool-agent/blob/738ed7786f56afeff63eb0f329ff485cad50a988/harness/agent.py#L113-L145); [harness/agent.py](https://github.com/family-digital/one-tool-agent/blob/738ed7786f56afeff63eb0f329ff485cad50a988/harness/agent.py#L341-L365); [METHOD.md](https://github.com/family-digital/one-tool-agent/blob/738ed7786f56afeff63eb0f329ff485cad50a988/METHOD.md#L162-L180).
- Basis: structural
- Confidence: high
- Caveats: Research project's published changes and original production harness are adjacent evidence, not proof of a first-party deployment mode closing S4.

### Absence scope

- Surfaces inspected: Arm definitions, model-editable context, transcript fallback, campaign driver and method description.
- Plausible first-party paths checked: Context trimming, retry after API rejection, operator arm selection, external research comparison.
- Why no material first-party path remains: No runtime path senses a prospective external change, generates/selects organizational adaptation options and returns the choice to capability or S3.

## S5 — Policy and identity

- State: —
- Function: No identity or ultimate-policy decision-return loop in the native runtime.
- Disturbance / variety regulated: Task mandate, permitted tool scope and run budget.
- Decisive decision or feedback right: No established ultimate-policy or boundary-arbitration authority path.
- Decision owner: Not established; operator launches a selected fixed arm.
- Supporting / enforcement mechanisms: Fixed prompt arm, model choice, sandbox restrictions, operator flags and limits.
- Closure path: Startup inputs and sandbox enforce constraints; no identity-policy issue is routed for an authoritative returned decision.
- Why this is / is not agent-owned: Task specification, static guidance and tool permissions are not ultimate-policy closure; editable conversation does not decide the governed system's identity.
- Evidence: [harness/agent.py](https://github.com/family-digital/one-tool-agent/blob/738ed7786f56afeff63eb0f329ff485cad50a988/harness/agent.py#L113-L185); [harness/sandbox.py](https://github.com/family-digital/one-tool-agent/blob/738ed7786f56afeff63eb0f329ff485cad50a988/harness/sandbox.py#L49-L85); [harness/run.py](https://github.com/family-digital/one-tool-agent/blob/738ed7786f56afeff63eb0f329ff485cad50a988/harness/run.py#L156-L183).
- Basis: structural
- Confidence: high
- Caveats: Parent configuration alone is not a qualifying P mode.

### Absence scope

- Surfaces inspected: Prompt options, tool schema, launcher and isolation/limit configuration.
- Plausible first-party paths checked: Operator selecting a task/arm/limit, context editing, predetermined sandbox policy and account-refusal halt.
- Why no material first-party path remains: None establishes identity/ultimate-policy arbitration and a returned authoritative decision governing the organization.

## Recursion

No nested native autonomous tasks or recursive viable organization is established. The interpreter is a tool; separate campaign runs instantiate independent task cells.

## Variety and escalation

The model receives tool errors and may retry or select another action; timeout and lost interpreter state are reported, and transcript errors trigger fallback. Budget, time and step limits terminate the operation. Account refusal halts the campaign rather than reaching an in-boundary metasystem decision path.

## Evidence gaps

Static inspection of the exact public commit, including native tests; no live inference, Docker or experiment rerun. Original production runs are reported in the repository but not attributed to the assessed rebuild. External provider/Claude Code functionality and arbitrary user-written Python extensions are not credited.
