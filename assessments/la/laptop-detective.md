---
harness_id: laptop-detective
project_name: Laptop Detective
repository: https://github.com/ajlalm/agent-harness
review_ref: 006f7ba554baf2b1323ef4357c3ae6e982f7a438
reviewed_at: 2026-12-29
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.10
profile_version: 0.2.4
assessment_procedure_version: 0.3.10
status: included
autonomy_s1: A
autonomy_s2: —
autonomy_s3: —
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---

# Laptop Detective

## Review boundary

- System in focus: The Laptop Detective Python CLI and process-local runtime.
- Purpose and identity: Investigate Windows performance symptoms using machine checks and optionally manipulate text within the workspace.
- Relevant environment: Local Windows host, Gemini provider, a user and task-local files.
- Standard-distribution boundary: The repository's CLI, Gemini request adapter, diagnostic/tool implementations and report writer.
- Credited operating / distribution surfaces: Built-in diagnostic and file tools via the supported CLI.
- Adjacent first-party surfaces excluded from ownership: Provider internals, operating-system internals and mocked tests.
- First-party operating / deployment modes considered: Interactive diagnosis and consent-gated workspace operations.
- Recursion level: One CLI agent with a single interactive history. Tool functions are actions of that agent.
- Reviewed revision: 006f7ba554baf2b1323ef4357c3ae6e982f7a438
- Observation date: 2026-12-29
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.10
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.10

## Repository architecture

The main loop calls Gemini directly and sends the tool declaration set. Diagnostics read psutil or local filesystem observations. The file adapter handles user approval and backup, while report saving collects the diagnostic results from the turn. [harness.py](https://github.com/ajlalm/agent-harness/blob/006f7ba554baf2b1323ef4357c3ae6e982f7a438/harness.py#L57-L155), [detective.py](https://github.com/ajlalm/agent-harness/blob/006f7ba554baf2b1323ef4357c3ae6e982f7a438/detective.py), [tools.py](https://github.com/ajlalm/agent-harness/blob/006f7ba554baf2b1323ef4357c3ae6e982f7a438/tools.py).

## Operational model

The model must request a tool on the first step, then can choose follow-up checks or answer. The harness executes one requested call, attaches results and sends the expanded history. Checked turns produce a local evidence report.

## S1 — Operations

- State: A
- Function: Investigate machine symptoms and return a diagnosis.
- Disturbance / variety regulated: Uncertain CPU, memory, process and disk observations.
- Decisive decision or feedback right: Select the next diagnostic tool, interpret results and decide when to answer.
- Decision owner: The Gemini model in the first-party CLI loop.
- Supporting / enforcement mechanisms: Function declarations, single-call dispatch, turn cap and task-local report.
- Closure path: Model tool request → local result → next model request → diagnosis/report.
- Boundary reachability: The supported entrypoint constructs and runs the same turn loop with the configured provider and declared tools.
- Why this is / is not agent-owned: The model controls selection and subsequent use of observations even when file mutations remain user-gated.
- Evidence: [harness.py](https://github.com/ajlalm/agent-harness/blob/006f7ba554baf2b1323ef4357c3ae6e982f7a438/harness.py#L57-L106), [harness.py](https://github.com/ajlalm/agent-harness/blob/006f7ba554baf2b1323ef4357c3ae6e982f7a438/harness.py#L108-L155), [tools.py](https://github.com/ajlalm/agent-harness/blob/006f7ba554baf2b1323ef4357c3ae6e982f7a438/tools.py#L199-L221), [test_harness.py](https://github.com/ajlalm/agent-harness/blob/006f7ba554baf2b1323ef4357c3ae6e982f7a438/test_harness.py#L110-L127)
- Basis: structural
- Confidence: high
- Caveats: No claim of autonomous permission to write or delete files.

## S2 — Coordination

- State: —
- Function: Stabilization between distinct operational units.
- Disturbance / variety regulated: Potential conflicts between tasks if multiple sessions share a workspace.
- Decisive decision or feedback right: No first-party inter-unit adjustment appears in the CLI.
- Decision owner: One model conversation and ordinary file operations.
- Supporting / enforcement mechanisms: Per-turn serial calls, file preconditions and operator confirmation.
- Closure path: The turn receives its own tool result only.
- Boundary reachability: Checked main session lifecycle, tool sequencing and workspace mutation surfaces.
- Why this is / is not agent-owned: The guards regulate one conversation and individual files without feedback among distinct operators.
- Evidence: [harness.py](https://github.com/ajlalm/agent-harness/blob/006f7ba554baf2b1323ef4357c3ae6e982f7a438/harness.py#L86-L106), [harness.py](https://github.com/ajlalm/agent-harness/blob/006f7ba554baf2b1323ef4357c3ae6e982f7a438/harness.py#L123-L155), [tools.py](https://github.com/ajlalm/agent-harness/blob/006f7ba554baf2b1323ef4357c3ae6e982f7a438/tools.py#L99-L150)
- Basis: structural
- Confidence: high
- Caveats: Separate processes need external coordination.

### Absence scope

- Surfaces inspected: [harness.py](https://github.com/ajlalm/agent-harness/blob/006f7ba554baf2b1323ef4357c3ae6e982f7a438/harness.py#L86-L106), [harness.py](https://github.com/ajlalm/agent-harness/blob/006f7ba554baf2b1323ef4357c3ae6e982f7a438/harness.py#L123-L155), [tools.py](https://github.com/ajlalm/agent-harness/blob/006f7ba554baf2b1323ef4357c3ae6e982f7a438/tools.py#L99-L150)
- Plausible first-party paths checked: Checked main session lifecycle, tool sequencing and workspace mutation surfaces.
- Why no material first-party path remains: The guards regulate one conversation and individual files without feedback among distinct operators.

## S3 — Inside-and-now control

- State: —
- Function: Current control across an operational whole.
- Disturbance / variety regulated: Current workload, priorities and resource contention.
- Decisive decision or feedback right: No whole-system intervention or accountability decision found.
- Decision owner: Caller controls its one turn, and the runtime enforces a fixed step bound.
- Supporting / enforcement mechanisms: Terminal loop, bounded call counts and consent prompts.
- Closure path: A consent or cancellation changes one transaction or turn.
- Boundary reachability: Checked runtime limits, reports and authorization handling.
- Why this is / is not agent-owned: The shipped view is turn-local without arbitration of commitments across multiple operating units.
- Evidence: [harness.py](https://github.com/ajlalm/agent-harness/blob/006f7ba554baf2b1323ef4357c3ae6e982f7a438/harness.py#L86-L121), [harness.py](https://github.com/ajlalm/agent-harness/blob/006f7ba554baf2b1323ef4357c3ae6e982f7a438/harness.py#L123-L155), [tools.py](https://github.com/ajlalm/agent-harness/blob/006f7ba554baf2b1323ef4357c3ae6e982f7a438/tools.py#L19-L37)
- Basis: structural
- Confidence: high
- Caveats: A human may use the report for their own wider decision.

### Absence scope

- Surfaces inspected: [harness.py](https://github.com/ajlalm/agent-harness/blob/006f7ba554baf2b1323ef4357c3ae6e982f7a438/harness.py#L86-L121), [harness.py](https://github.com/ajlalm/agent-harness/blob/006f7ba554baf2b1323ef4357c3ae6e982f7a438/harness.py#L123-L155), [tools.py](https://github.com/ajlalm/agent-harness/blob/006f7ba554baf2b1323ef4357c3ae6e982f7a438/tools.py#L19-L37)
- Plausible first-party paths checked: Checked runtime limits, reports and authorization handling.
- Why no material first-party path remains: The shipped view is turn-local without arbitration of commitments across multiple operating units.

## S3* — Complementary audit

- State: —
- Function: Complementary audit of an operational claim.
- Disturbance / variety regulated: A model diagnosis can diverge from measured clues.
- Decisive decision or feedback right: No in-distribution alternate audit judgment and feedback to control.
- Decision owner: Runtime writes ordinary tool evidence and the user may inspect it.
- Supporting / enforcement mechanisms: Local report includes the tool results available to the model.
- Closure path: Report returns ordinary data to the operator without an independent judgment channel.
- Boundary reachability: Checked report generation, psutil sources and offline assertions.
- Why this is / is not agent-owned: Measurements feed the ordinary diagnostic loop. Report formatting and test fixtures do not establish complementary audit.
- Evidence: [harness.py](https://github.com/ajlalm/agent-harness/blob/006f7ba554baf2b1323ef4357c3ae6e982f7a438/harness.py#L108-L121), [detective.py](https://github.com/ajlalm/agent-harness/blob/006f7ba554baf2b1323ef4357c3ae6e982f7a438/detective.py), [test_detective.py](https://github.com/ajlalm/agent-harness/blob/006f7ba554baf2b1323ef4357c3ae6e982f7a438/test_detective.py)
- Basis: structural
- Confidence: high
- Caveats: Clues support manual review outside the runtime.

### Absence scope

- Surfaces inspected: [harness.py](https://github.com/ajlalm/agent-harness/blob/006f7ba554baf2b1323ef4357c3ae6e982f7a438/harness.py#L108-L121), [detective.py](https://github.com/ajlalm/agent-harness/blob/006f7ba554baf2b1323ef4357c3ae6e982f7a438/detective.py), [test_detective.py](https://github.com/ajlalm/agent-harness/blob/006f7ba554baf2b1323ef4357c3ae6e982f7a438/test_detective.py)
- Plausible first-party paths checked: Checked report generation, psutil sources and offline assertions.
- Why no material first-party path remains: Measurements feed the ordinary diagnostic loop. Report formatting and test fixtures do not establish complementary audit.

## S4 — Outside-and-then intelligence

- State: —
- Function: Prospective external adaptation of the harness.
- Disturbance / variety regulated: Changing host workload and environment.
- Decisive decision or feedback right: No prospective capability option/selection and return path found.
- Decision owner: Operator can act on advice externally.
- Supporting / enforcement mechanisms: Host sensors and system prompt.
- Closure path: The diagnosis addresses the incident observed in that turn.
- Boundary reachability: Checked host observations, report and provider routing.
- Why this is / is not agent-owned: Current-state diagnosis and advice leave capability decisions outside the installed CLI.
- Evidence: [detective.py](https://github.com/ajlalm/agent-harness/blob/006f7ba554baf2b1323ef4357c3ae6e982f7a438/detective.py), [harness.py](https://github.com/ajlalm/agent-harness/blob/006f7ba554baf2b1323ef4357c3ae6e982f7a438/harness.py#L57-L121)
- Basis: structural
- Confidence: high
- Caveats: The software can recommend user changes without adapting itself.

### Absence scope

- Surfaces inspected: [detective.py](https://github.com/ajlalm/agent-harness/blob/006f7ba554baf2b1323ef4357c3ae6e982f7a438/detective.py), [harness.py](https://github.com/ajlalm/agent-harness/blob/006f7ba554baf2b1323ef4357c3ae6e982f7a438/harness.py#L57-L121)
- Plausible first-party paths checked: Checked host observations, report and provider routing.
- Why no material first-party path remains: Current-state diagnosis and advice leave capability decisions outside the installed CLI.

## S5 — Policy and identity

- State: —
- Function: Ultimate identity and policy decision.
- Disturbance / variety regulated: Conflicting user requests and the mandate of laptop diagnosis.
- Decisive decision or feedback right: No identity or ultimate-policy issue resolution channel.
- Decision owner: Maintainer sets scope and user decides individual writes.
- Supporting / enforcement mechanisms: Fixed refusal, tool declarations and file consent.
- Closure path: A scope refusal or tool response returns within the turn.
- Boundary reachability: Checked initial refusal, tool scope and approval flow.
- Why this is / is not agent-owned: Predeclared policy and individual consent apply fixed constraints without a process for deciding ultimate policy and returning it to operation.
- Evidence: [harness.py](https://github.com/ajlalm/agent-harness/blob/006f7ba554baf2b1323ef4357c3ae6e982f7a438/harness.py#L86-L106), [tools.py](https://github.com/ajlalm/agent-harness/blob/006f7ba554baf2b1323ef4357c3ae6e982f7a438/tools.py#L19-L37), [tools.py](https://github.com/ajlalm/agent-harness/blob/006f7ba554baf2b1323ef4357c3ae6e982f7a438/tools.py#L149-L221)
- Basis: structural
- Confidence: high
- Caveats: Deployment maintenance is a separate boundary.

### Absence scope

- Surfaces inspected: [harness.py](https://github.com/ajlalm/agent-harness/blob/006f7ba554baf2b1323ef4357c3ae6e982f7a438/harness.py#L86-L106), [tools.py](https://github.com/ajlalm/agent-harness/blob/006f7ba554baf2b1323ef4357c3ae6e982f7a438/tools.py#L19-L37), [tools.py](https://github.com/ajlalm/agent-harness/blob/006f7ba554baf2b1323ef4357c3ae6e982f7a438/tools.py#L149-L221)
- Plausible first-party paths checked: Checked initial refusal, tool scope and approval flow.
- Why no material first-party path remains: Predeclared policy and individual consent apply fixed constraints without a process for deciding ultimate policy and returning it to operation.

## Recursion

One CLI agent with a single interactive history. Tool functions are actions of that agent.

## Variety and escalation

The runtime bounds a turn to ten tool steps, offers a model-directed retry from tool failures, and accepts only operator-authorized file mutations. A canceled or failed turn loses unsaved conversation and does not roll back an already approved file change.

## Evidence gaps

Pinned Linux execution of the harness and diagnostic unittest modules passed 19 of 20 tests. The folder scan test requires a Windows absolute path and failed on Linux. No live Gemini call or Windows-only junction check. Public GitHub SPDX metadata is NOASSERTION.
