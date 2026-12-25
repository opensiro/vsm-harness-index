---
harness_id: rust-agent-harness-jagadeesh
project_name: Rust Agent Harness (Jagadeesh)
repository: https://github.com/jagadeesh1991/rust-agent-harness
review_ref: 4be8c1dba6d66bd4526bedeb1535cd85db77da3b
reviewed_at: 2026-12-25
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

# Rust Agent Harness (Jagadeesh)

## Review boundary

- System in focus: Shipped Rust ai-harness library and command-line agent runtime at frozen revision.
- Purpose and identity: Run one model-directed file-oriented task subject to tool and resource boundaries; preserve trace evidence.
- Relevant environment: Anthropic Messages API, local filesystem root, terminal operator, trace files and separate CLI trace tools.
- Standard-distribution boundary: Agent, Registry, Executor, path-restricted tools, approval, trace, audit, replay, explanation and CLI.
- Credited operating / distribution surfaces: Actual CLI/model runtime, library default deny-all and configurable approval, trace verify/explain/publish CLI; mock only as a structural witness.
- Adjacent first-party surfaces excluded from ownership: Maintainer governance, docs plans, external provider internals; external human decisions not returned by a shipped runtime pathway.
- First-party operating / deployment modes considered: CLI with StdinApprover, library with default DenyAll and optional trace, scripted example and independent post-run trace commands.
- Recursion level: One bounded task-solving conversation and its tool infrastructure.
- Reviewed revision: 4be8c1dba6d66bd4526bedeb1535cd85db77da3b
- Observation date: 2026-12-25
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The main binary receives a directory and task, constructs Root, a Registry of ListDir/ReadFile/WriteFile, an Anthropic client, a StdinApprover, and a trace, then calls Agent.run. Agent.drive builds a Messages request with registered definitions, loops until model completion or resource stop, forwards selected tool results and retries transient stream failures before any tool is called. Executor validates each selected call, uses the declared Effect to group adjacent reads and serialize writes, requests approval for non-read-only tools, and returns result or error to the model. Default library behavior denies modifications. Root canonicalizes paths; it is explicitly not a robust process sandbox against simultaneous external path manipulation. Trace records replies, tool execution, approvals, failures and outcome; a hash chain can be checked against a separately retained head. Standalone replay/explain tools redact selected fields or compute deterministic diagnostic findings from the trace, not from an independent live model or product evaluator. The scripted example uses hand-authored mock messages and real temporary-file operations, with a path-based test policy; it is not evidence that a live provider solved its example.

Primary architecture sources: [src/main.rs](https://github.com/jagadeesh1991/rust-agent-harness/blob/4be8c1dba6d66bd4526bedeb1535cd85db77da3b/src/main.rs); [src/agent.rs](https://github.com/jagadeesh1991/rust-agent-harness/blob/4be8c1dba6d66bd4526bedeb1535cd85db77da3b/src/agent.rs); [src/exec.rs](https://github.com/jagadeesh1991/rust-agent-harness/blob/4be8c1dba6d66bd4526bedeb1535cd85db77da3b/src/exec.rs); [src/tool.rs](https://github.com/jagadeesh1991/rust-agent-harness/blob/4be8c1dba6d66bd4526bedeb1535cd85db77da3b/src/tool.rs); [src/approval.rs](https://github.com/jagadeesh1991/rust-agent-harness/blob/4be8c1dba6d66bd4526bedeb1535cd85db77da3b/src/approval.rs); [src/tools/fs.rs](https://github.com/jagadeesh1991/rust-agent-harness/blob/4be8c1dba6d66bd4526bedeb1535cd85db77da3b/src/tools/fs.rs); [src/trace.rs](https://github.com/jagadeesh1991/rust-agent-harness/blob/4be8c1dba6d66bd4526bedeb1535cd85db77da3b/src/trace.rs); [src/audit.rs](https://github.com/jagadeesh1991/rust-agent-harness/blob/4be8c1dba6d66bd4526bedeb1535cd85db77da3b/src/audit.rs); [src/replay.rs](https://github.com/jagadeesh1991/rust-agent-harness/blob/4be8c1dba6d66bd4526bedeb1535cd85db77da3b/src/replay.rs); [src/explain.rs](https://github.com/jagadeesh1991/rust-agent-harness/blob/4be8c1dba6d66bd4526bedeb1535cd85db77da3b/src/explain.rs); [src/bin/explain-trace.rs](https://github.com/jagadeesh1991/rust-agent-harness/blob/4be8c1dba6d66bd4526bedeb1535cd85db77da3b/src/bin/explain-trace.rs); [examples/scripted_run.rs](https://github.com/jagadeesh1991/rust-agent-harness/blob/4be8c1dba6d66bd4526bedeb1535cd85db77da3b/examples/scripted_run.rs).

## Operational model

One model-directed task solver is the S1 actor, with tool execution and returned feedback. Deterministic infrastructure implements retries and robust task boundaries; CLI operator approves selected effects. Separate trace-processing utilities support observability and forensic review, but no returned intervention/adaptation path is bound to the task runtime at the reviewed revision.

## S1 — Operations

- State: A
- Function: Resolve a user's file-oriented task through model-selected reads/writes and a delivered answer.
- Disturbance / variety regulated: Variable file contents, task requirements, rejected actions, errors and changed artifacts.
- Decisive decision or feedback right: Model selects the next tool or final reply, and can change its answer or next call after real tool outcomes.
- Decision owner: The model bound by Agent::new and Agent::drive in the first-party runtime, not the approval hook.
- Supporting / enforcement mechanisms: Registry and Executor implement typed tools, validation, deadline and budgets; path checks and approvals constrain writes.
- Closure path: CLI run → first_request → streamed model reply → tool calls → Executor.run_all → tool results appended as user message → next model request or EndTurn → outcome.
- Boundary reachability: main constructs the client, list/read/write tools and StdinApprover and calls run; Agent.drive invokes the provider and feeds results back. The scripted example binds a MockHttpClient, separately from live production.
- Why this is / is not agent-owned: Removing model decisions leaves deterministic file operations but no task interpretation, selection of reads/writes, or answer generation.
- Evidence: [src/main.rs](https://github.com/jagadeesh1991/rust-agent-harness/blob/4be8c1dba6d66bd4526bedeb1535cd85db77da3b/src/main.rs); [src/agent.rs](https://github.com/jagadeesh1991/rust-agent-harness/blob/4be8c1dba6d66bd4526bedeb1535cd85db77da3b/src/agent.rs); [src/exec.rs](https://github.com/jagadeesh1991/rust-agent-harness/blob/4be8c1dba6d66bd4526bedeb1535cd85db77da3b/src/exec.rs); [src/tools/fs.rs](https://github.com/jagadeesh1991/rust-agent-harness/blob/4be8c1dba6d66bd4526bedeb1535cd85db77da3b/src/tools/fs.rs); [examples/scripted_run.rs](https://github.com/jagadeesh1991/rust-agent-harness/blob/4be8c1dba6d66bd4526bedeb1535cd85db77da3b/examples/scripted_run.rs)
- Basis: structural
- Confidence: high
- Caveats: Frozen source reconstruction, including explicit distinction between production and scripted modes; no live provider call, test execution on candidate, or independent reviewer claim.

## S2 — Coordination

- State: —
- Function: Potential resolution of disturbance among distinct S1 units.
- Disturbance / variety regulated: Concurrent reads and write barriers are possible intra-run disturbance, not demonstrated inter-unit autonomy.
- Decisive decision or feedback right: No distinct S1-to-S1 conflict-resolution owner is supplied.
- Decision owner: One model conversation; Executor owns deterministic ordering of calls.
- Supporting / enforcement mechanisms: Executor.run_all chunks adjacent read-only calls, performs other calls alone, preserves results order.
- Closure path: Calls from a single reply → deterministic read grouping/write barriers → results back to the same conversation.
- Boundary reachability: Production CLI constructs one Agent/registry; no cooperating agent tasks or independently operational unit interface beyond typed tools.
- Why this is / is not agent-owned: Scheduling competing requests from a single actor is not S2 between autonomous productive units; generic tool registration cannot supply it.
- Evidence: [src/agent.rs](https://github.com/jagadeesh1991/rust-agent-harness/blob/4be8c1dba6d66bd4526bedeb1535cd85db77da3b/src/agent.rs); [src/exec.rs](https://github.com/jagadeesh1991/rust-agent-harness/blob/4be8c1dba6d66bd4526bedeb1535cd85db77da3b/src/exec.rs); [src/tool.rs](https://github.com/jagadeesh1991/rust-agent-harness/blob/4be8c1dba6d66bd4526bedeb1535cd85db77da3b/src/tool.rs); [src/main.rs](https://github.com/jagadeesh1991/rust-agent-harness/blob/4be8c1dba6d66bd4526bedeb1535cd85db77da3b/src/main.rs); [examples/scripted_run.rs](https://github.com/jagadeesh1991/rust-agent-harness/blob/4be8c1dba6d66bd4526bedeb1535cd85db77da3b/examples/scripted_run.rs)
- Basis: structural
- Confidence: high
- Caveats: Frozen source reconstruction, including explicit distinction between production and scripted modes; no live provider call, test execution on candidate, or independent reviewer claim.

### Absence scope

- Surfaces inspected: Agent loop, registered file tools, execution grouping and scripted example.
- Plausible first-party paths checked: Checked whether parallel calls were independent S1 units or whether a coordination actor or supported inter-agent conflict interface was instantiated.
- Why no material first-party path remains: One model selects all calls; tools return deterministic results and grouping is within a reply; no distinct operational unit relation in shipped runtime.

## S3 — Current control

- State: —
- Function: Potential discretionary current whole-system control over run commitments.
- Disturbance / variety regulated: Run token/turn/deadline limits, individual destructive or changing actions, tool and stream failures.
- Decisive decision or feedback right: Approver decides only whether an individual non-readonly call may proceed; limits stop automatically. No demonstrated whole-current intervention with returned commitment.
- Decision owner: CLI human StdinApprover or default DenyAll; example SourceOnly is predefined narrow policy. Model drives only its operation.
- Supporting / enforcement mechanisms: Limits and timeout, validated Effect, per-call allow/deny and audit event, retry classes.
- Closure path: Call validation → approver allow/deny → tool or error result; limits/stop terminate. No active run recommit or queue reallocation route.
- Boundary reachability: CLI takes one directory/task and returns Stop, with no status/resume intervention mode; custom approver receives one tool/effect/input, not a whole-current commitment interface.
- Why this is / is not agent-owned: This is genuine local protection but not discretionary whole-system current-control. Model can repair its own rejected tool action, which is S1.
- Evidence: [src/main.rs](https://github.com/jagadeesh1991/rust-agent-harness/blob/4be8c1dba6d66bd4526bedeb1535cd85db77da3b/src/main.rs); [src/agent.rs](https://github.com/jagadeesh1991/rust-agent-harness/blob/4be8c1dba6d66bd4526bedeb1535cd85db77da3b/src/agent.rs); [src/approval.rs](https://github.com/jagadeesh1991/rust-agent-harness/blob/4be8c1dba6d66bd4526bedeb1535cd85db77da3b/src/approval.rs); [src/exec.rs](https://github.com/jagadeesh1991/rust-agent-harness/blob/4be8c1dba6d66bd4526bedeb1535cd85db77da3b/src/exec.rs); [src/tool.rs](https://github.com/jagadeesh1991/rust-agent-harness/blob/4be8c1dba6d66bd4526bedeb1535cd85db77da3b/src/tool.rs); [examples/scripted_run.rs](https://github.com/jagadeesh1991/rust-agent-harness/blob/4be8c1dba6d66bd4526bedeb1535cd85db77da3b/examples/scripted_run.rs)
- Basis: structural
- Confidence: high
- Caveats: Frozen source reconstruction, including explicit distinction between production and scripted modes; no live provider call, test execution on candidate, or independent reviewer claim.

### Absence scope

- Surfaces inspected: CLI, public Agent run/drive/config/limits, approval trait/default/terminal implementation, Executor retries and scripted policy.
- Plausible first-party paths checked: Checked end-of-run outcome and budgets, denial feedback, per-call policy composition and whether any whole-run view has a legitimate recommitting owner.
- Why no material first-party path remains: Run ends on fixed stop/budget; custom decisions are scoped to one validated call. No shipped whole-system commitment decision and return.

## S3* — Complementary audit

- State: —
- Function: Potential complementary inspection of actual operations and corrective feedback to control.
- Disturbance / variety regulated: Untrustworthy success reports, tampered traces, repeated failed calls, delays and incomplete runs.
- Decisive decision or feedback right: Audit verify checks hash-chain and optional retained head; Explain detects diagnostic patterns from trace; no separate corrective-control decision returned to the run.
- Decision owner: Deterministic verifier/explainer and external human who may inspect output; no shipped actor owning returned corrective control.
- Supporting / enforcement mechanisms: Trace records complete model replies and actual tool/approval events; verify-trace accepts an optional head; explain-trace computes findings; replay redacts and requires human review before publication.
- Closure path: Trace → verify/explain/readable output or replay file. CLI prints findings and can export, but no invocation or result consumption by Agent.drive or control operator pathway responding to findings within the harness.
- Boundary reachability: Separate binaries are reachable post-run, and externally anchored head can expose edits. They inspect instrumentation rather than just a final answer, but audit judgment is integrity/diagnostic-only, and action on it is external.
- Why this is / is not agent-owned: Instrumentation can support complementary audit. Here no supported audit-to-control return for operational reality is shown. Neither chain integrity nor diagnostic pattern detection establishes a corrective organizational audit loop.
- Evidence: [src/trace.rs](https://github.com/jagadeesh1991/rust-agent-harness/blob/4be8c1dba6d66bd4526bedeb1535cd85db77da3b/src/trace.rs); [src/audit.rs](https://github.com/jagadeesh1991/rust-agent-harness/blob/4be8c1dba6d66bd4526bedeb1535cd85db77da3b/src/audit.rs); [src/explain.rs](https://github.com/jagadeesh1991/rust-agent-harness/blob/4be8c1dba6d66bd4526bedeb1535cd85db77da3b/src/explain.rs); [src/bin/explain-trace.rs](https://github.com/jagadeesh1991/rust-agent-harness/blob/4be8c1dba6d66bd4526bedeb1535cd85db77da3b/src/bin/explain-trace.rs); [src/bin/verify-trace.rs](https://github.com/jagadeesh1991/rust-agent-harness/blob/4be8c1dba6d66bd4526bedeb1535cd85db77da3b/src/bin/verify-trace.rs); [src/replay.rs](https://github.com/jagadeesh1991/rust-agent-harness/blob/4be8c1dba6d66bd4526bedeb1535cd85db77da3b/src/replay.rs); [src/main.rs](https://github.com/jagadeesh1991/rust-agent-harness/blob/4be8c1dba6d66bd4526bedeb1535cd85db77da3b/src/main.rs); [src/agent.rs](https://github.com/jagadeesh1991/rust-agent-harness/blob/4be8c1dba6d66bd4526bedeb1535cd85db77da3b/src/agent.rs)
- Basis: structural
- Confidence: high
- Caveats: Frozen source reconstruction, including explicit distinction between production and scripted modes; no live provider call, test execution on candidate, or independent reviewer claim.

### Absence scope

- Surfaces inspected: Trace events and head, verify and explain binaries, replay export, runtime receipt and the main agent loop.
- Plausible first-party paths checked: Checked independent integrity anchor, real tool event evidence, post-run failure/loop findings, human display and whether findings are delivered into a legitimate returned control decision.
- Why no material first-party path remains: Separate post-run readout does not close into a supported intervention, and trace integrity only confirms chain identity rather than independent product correctness. External manual use is possible but not attributed.

## S4 — Intelligence

- State: —
- Function: Potential external/future sensing, option judgment and adoption of durable new capability.
- Disturbance / variety regulated: Environment or task distribution changing across runs, new provider/tool needs.
- Decisive decision or feedback right: No prospective capability adaptation decision-and-return is provided.
- Decision owner: Caller provides model/system/registry/limits anew; same S1 loop interprets present task.
- Supporting / enforcement mechanisms: Config, trace/explain/replay, configurable tool Registry and developer docs.
- Closure path: Each invocation constructs current run; post-run diagnostics end in print/export; no future capability proposal/adoption feeding later runs.
- Boundary reachability: main and Agent.drive are current-task execution; separate trace commands do not update config or registry.
- Why this is / is not agent-owned: Model correcting current failures and developers interpreting diagnostics do not establish S4; configurable Rust types are generic setup rather than a future adaptation constructor.
- Evidence: [src/main.rs](https://github.com/jagadeesh1991/rust-agent-harness/blob/4be8c1dba6d66bd4526bedeb1535cd85db77da3b/src/main.rs); [src/agent.rs](https://github.com/jagadeesh1991/rust-agent-harness/blob/4be8c1dba6d66bd4526bedeb1535cd85db77da3b/src/agent.rs); [src/tool.rs](https://github.com/jagadeesh1991/rust-agent-harness/blob/4be8c1dba6d66bd4526bedeb1535cd85db77da3b/src/tool.rs); [src/explain.rs](https://github.com/jagadeesh1991/rust-agent-harness/blob/4be8c1dba6d66bd4526bedeb1535cd85db77da3b/src/explain.rs); [src/bin/explain-trace.rs](https://github.com/jagadeesh1991/rust-agent-harness/blob/4be8c1dba6d66bd4526bedeb1535cd85db77da3b/src/bin/explain-trace.rs); [src/replay.rs](https://github.com/jagadeesh1991/rust-agent-harness/blob/4be8c1dba6d66bd4526bedeb1535cd85db77da3b/src/replay.rs)
- Basis: structural
- Confidence: high
- Caveats: Frozen source reconstruction, including explicit distinction between production and scripted modes; no live provider call, test execution on candidate, or independent reviewer claim.

### Absence scope

- Surfaces inspected: Agent config, registry, trace explain/export, production invocation and docs boundaries.
- Plausible first-party paths checked: Checked change of tools, model/config, retrospective diagnostics and retry for a prospective environment-adaptation and durable capability return.
- Why no material first-party path remains: No first-party future-oriented learning or adoption mechanism is connected to later agent instances; external developers can revise code outside boundary.

## S5 — Policy

- State: —
- Function: Potential authoritative identity or ultimate policy conflict resolution returned to operations.
- Disturbance / variety regulated: Conflicts over purpose and permissible behavior beyond individual call admission.
- Decisive decision or feedback right: No supplied identity/policy question resolution; approval is limited to per-tool actions and runtime defaults.
- Decision owner: Caller sets task/config; terminal human decides one action; no explicit policy feedback owner.
- Supporting / enforcement mechanisms: Root restriction, Effect and Approver, user task, configuration and source-only mock policy.
- Closure path: Initial task → operational loop; a local deny/allow returns to same operation; no policy-resolution route.
- Boundary reachability: main/direct API accept initial task and config; approval interface explicitly takes tool/effect/input; policy example implements fixed path test.
- Why this is / is not agent-owned: Static rules and individual tool approvals do not establish resolution of the system's purpose or ultimate policy.
- Evidence: [src/main.rs](https://github.com/jagadeesh1991/rust-agent-harness/blob/4be8c1dba6d66bd4526bedeb1535cd85db77da3b/src/main.rs); [src/agent.rs](https://github.com/jagadeesh1991/rust-agent-harness/blob/4be8c1dba6d66bd4526bedeb1535cd85db77da3b/src/agent.rs); [src/approval.rs](https://github.com/jagadeesh1991/rust-agent-harness/blob/4be8c1dba6d66bd4526bedeb1535cd85db77da3b/src/approval.rs); [src/tools/fs.rs](https://github.com/jagadeesh1991/rust-agent-harness/blob/4be8c1dba6d66bd4526bedeb1535cd85db77da3b/src/tools/fs.rs); [src/exec.rs](https://github.com/jagadeesh1991/rust-agent-harness/blob/4be8c1dba6d66bd4526bedeb1535cd85db77da3b/src/exec.rs); [examples/scripted_run.rs](https://github.com/jagadeesh1991/rust-agent-harness/blob/4be8c1dba6d66bd4526bedeb1535cd85db77da3b/examples/scripted_run.rs)
- Basis: structural
- Confidence: high
- Caveats: Frozen source reconstruction, including explicit distinction between production and scripted modes; no live provider call, test execution on candidate, or independent reviewer claim.

### Absence scope

- Surfaces inspected: CLI input, Agent config and system prompt, path scope, approval contract, scripted policy example.
- Plausible first-party paths checked: Checked whether human approval or configurable system prompt materializes a legitimate runtime policy-question return distinct from current action admission.
- Why no material first-party path remains: Approval decides only the presented action; no identity conflict or governing-policy decision path is exposed.

## Recursion

No separately viable nested agent organization is shipped; the typed tool registry is a component interface, not a recursive VSM.

## Variety and escalation

The model absorbs task and artifact variety. Validation, path bounds, effect gating and retry/deadline limits attenuate failures. Denial or error returns to the model; a limit/API stop returns to CLI as failure. Trace findings are retrospective evidence, not an automatic algedonic control channel.

## Evidence gaps

Static first-party source inspection only. No live Anthropic task, independent audit, or execution of candidate tests is claimed. Scripted messages are hand authored and tool operations are real within the example. Trace hash-chain integrity relies on a separately retained head to establish full tamper evidence; output redaction does not prove all private data absent.
