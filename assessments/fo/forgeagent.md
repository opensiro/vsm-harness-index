---
harness_id: forgeagent
project_name: ForgeAgent
repository: https://github.com/tangjh-hub/ForgeAgent
review_ref: 2fb5ee1f3b023581113b861642a7d9688caa6393
reviewed_at: 2026-12-14
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: —
autonomy_s3: —
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---
# ForgeAgent

## Review boundary

- System in focus: Shipped local data-center incident and inspection harness, including the first-party model-capable core and its task execution modes.
- Purpose and identity: Look up incident evidence, produce handoff reports, and reconcile simulated device inspection and work orders.
- Relevant environment: Operator, model endpoint, local incident records, SOP MCP process, SQLite task and downstream order stores, simulated devices.
- Standard-distribution boundary: src/main.mts and dcim/shift.mts core/handoff, analyze and server modes, runtime CLI and lab workflow as shipped demonstration modes.
- Credited operating / distribution surfaces: core.run/model.ask, handoff and review, analyze with optional Decide, runtime worker/lease/approval/receipt and lab workflow.
- Adjacent first-party surfaces excluded from ownership: evals, tests, developer notes and teaching reports as evaluation or development, not operating control actors.
- First-party operating / deployment modes considered: Explicit --live core and handoff, offline deterministic default, optional injected decision callback, simulated inspection and local server.
- Recursion level: One supported harness deployment; individual incident/inspection jobs are task-level operations, not independently viable departments.
- Reviewed revision: 2fb5ee1f3b023581113b861642a7d9688caa6393
- Observation date: 2026-12-14
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The basic core run obtains model action text, parses validated JSON, executes tools and feeds observations into subsequent model calls. The default model is a deterministic demonstration; --live switches the first-party adapter to a configured HTTP model. Handoff restricts the first worker to incident lookup, captures real evidence, invokes a scripted SOP child and prepares a report requiring a matching digest for persistence. The separate analyze mode uses optional Decide, a fixed plan/pending sequence, scoped MCP child and verify/retry loop. Runtime tasks use SQLite queue/leases, checkpoint, retry, deadline and idempotent downstream receipt; lab collects simulated devices concurrently, freezes the report and waits for operator approval. [README.en.md](https://github.com/tangjh-hub/ForgeAgent/blob/2fb5ee1f3b023581113b861642a7d9688caa6393/README.en.md); [src/main.mts](https://github.com/tangjh-hub/ForgeAgent/blob/2fb5ee1f3b023581113b861642a7d9688caa6393/src/main.mts); [src/models/model.mts](https://github.com/tangjh-hub/ForgeAgent/blob/2fb5ee1f3b023581113b861642a7d9688caa6393/src/models/model.mts); [src/core/agent.mts](https://github.com/tangjh-hub/ForgeAgent/blob/2fb5ee1f3b023581113b861642a7d9688caa6393/src/core/agent.mts); [src/dcim/handoff.mts](https://github.com/tangjh-hub/ForgeAgent/blob/2fb5ee1f3b023581113b861642a7d9688caa6393/src/dcim/handoff.mts); [src/harness/analyze.mts](https://github.com/tangjh-hub/ForgeAgent/blob/2fb5ee1f3b023581113b861642a7d9688caa6393/src/harness/analyze.mts); [src/runtime/worker.mts](https://github.com/tangjh-hub/ForgeAgent/blob/2fb5ee1f3b023581113b861642a7d9688caa6393/src/runtime/worker.mts); [src/lab/workflow.mts](https://github.com/tangjh-hub/ForgeAgent/blob/2fb5ee1f3b023581113b861642a7d9688caa6393/src/lab/workflow.mts)

## Operational model

The live model-backed core is an S1 task actor; caller-supplied configuration enables an already wired decision/action/observation loop. The SOP child and device inspection models are scripted and do not supply independent discretionary S1 units. The advanced offline analysis and worker workflows deliberately constrain action order and authorize report writes. These are not autonomous metasystem actors.

## S1 — Operations

- State: A
- Function: Transform an incident query into tool-grounded output.
- Disturbance / variety regulated: Uncertain incident record, malformed proposal, permitted tools and provider responses.
- Decisive decision or feedback right: Choose valid lookup/tool or final output using returned observations.
- Decision owner: Configured live model-backed core agent.
- Supporting / enforcement mechanisms: core.run, model.ask, parse, catalog, context, hooks, limit and signal.
- Closure path: run appends model action and actual observation; next call sees latest history and chooses action or final.
- Boundary reachability: src/main.mts constructs run; models/model.mts switches to live fetch when --live is supplied. dcim/shift invokes handoff, which calls run with scoped evidence capture.
- Why this is / is not agent-owned: Without model choice, only fixed offline demonstration or tool execution remains; live mode does not require developer to construct loop.
- Evidence: [src/main.mts](https://github.com/tangjh-hub/ForgeAgent/blob/2fb5ee1f3b023581113b861642a7d9688caa6393/src/main.mts); [src/models/model.mts](https://github.com/tangjh-hub/ForgeAgent/blob/2fb5ee1f3b023581113b861642a7d9688caa6393/src/models/model.mts); [src/core/agent.mts](https://github.com/tangjh-hub/ForgeAgent/blob/2fb5ee1f3b023581113b861642a7d9688caa6393/src/core/agent.mts); [src/tools/tools.mts](https://github.com/tangjh-hub/ForgeAgent/blob/2fb5ee1f3b023581113b861642a7d9688caa6393/src/tools/tools.mts); [src/dcim/handoff.mts](https://github.com/tangjh-hub/ForgeAgent/blob/2fb5ee1f3b023581113b861642a7d9688caa6393/src/dcim/handoff.mts); [src/dcim/shift.mts](https://github.com/tangjh-hub/ForgeAgent/blob/2fb5ee1f3b023581113b861642a7d9688caa6393/src/dcim/shift.mts)
- Basis: structural
- Confidence: high
- Caveats: Live mode source-proven, not executed; default scenarios and telemetry are synthetic.

## S2 — Coordination

- State: —
- Function: No inter-S1 interference regulation established.
- Disturbance / variety regulated: Potential contention over tools, device jobs, task leases and evidence sequence.
- Decisive decision or feedback right: No function-specific organizational decision right established.
- Decision owner: None established.
- Supporting / enforcement mechanisms: pool resource read/write locks, family shared budget, scheduler claim, lease fencing and task isolation.
- Closure path: Locks release as calls complete; next queued task executes. Analyze uses one pending action and scripted SOP child.
- Why this is / is not agent-owned: The pool is generic tool-job scheduling, not a path for distinct autonomous S1 units resolving mutual interference. Inspection jobs use scripted model decisions.
- Evidence: [src/harness/pool.mts](https://github.com/tangjh-hub/ForgeAgent/blob/2fb5ee1f3b023581113b861642a7d9688caa6393/src/harness/pool.mts); [src/harness/family.mts](https://github.com/tangjh-hub/ForgeAgent/blob/2fb5ee1f3b023581113b861642a7d9688caa6393/src/harness/family.mts); [src/harness/analyze.mts](https://github.com/tangjh-hub/ForgeAgent/blob/2fb5ee1f3b023581113b861642a7d9688caa6393/src/harness/analyze.mts); [src/harness/child.mts](https://github.com/tangjh-hub/ForgeAgent/blob/2fb5ee1f3b023581113b861642a7d9688caa6393/src/harness/child.mts); [src/dcim/inspection.mts](https://github.com/tangjh-hub/ForgeAgent/blob/2fb5ee1f3b023581113b861642a7d9688caa6393/src/dcim/inspection.mts); [src/runtime/scheduler.mts](https://github.com/tangjh-hub/ForgeAgent/blob/2fb5ee1f3b023581113b861642a7d9688caa6393/src/runtime/scheduler.mts); [src/runtime/worker.mts](https://github.com/tangjh-hub/ForgeAgent/blob/2fb5ee1f3b023581113b861642a7d9688caa6393/src/runtime/worker.mts)
- Basis: structural
- Confidence: high
- Caveats: Pinned source inspection; no live provider or independent secondary audit.

### Absence scope

- Surfaces inspected: Pool, child/family, scripted review and inspection, analyze and worker schedule.
- Plausible first-party paths checked: Shared budget, resource locks, delegation, task leases and parallel lab device collection.
- Why no material first-party path remains: No shipped distinct autonomous operations with interference-specific coordination decision and feedback; the available locks serve tool jobs.

## S3 — Inside-and-now control

- State: —
- Function: No discretionary whole-harness current-control owner.
- Disturbance / variety regulated: Incomplete evidence, duplicate writes, interruptions, task queue and deadlines.
- Decisive decision or feedback right: No function-specific organizational decision right established.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Task status/events, approval digest, cancel, queue, retry/lease and idempotency.
- Closure path: Operator approves a specific WAITING report or cancels an identified task; worker enforces state transition and writes/reconciles receipt.
- Why this is / is not agent-owned: Report authorization is local task control. No whole-system view and discretionary allocation/commitment regulation across S1 units is supplied; fixed queue order enforces policy.
- Evidence: [src/runtime/cli.mts](https://github.com/tangjh-hub/ForgeAgent/blob/2fb5ee1f3b023581113b861642a7d9688caa6393/src/runtime/cli.mts); [src/runtime/control.mts](https://github.com/tangjh-hub/ForgeAgent/blob/2fb5ee1f3b023581113b861642a7d9688caa6393/src/runtime/control.mts); [src/runtime/task.mts](https://github.com/tangjh-hub/ForgeAgent/blob/2fb5ee1f3b023581113b861642a7d9688caa6393/src/runtime/task.mts); [src/runtime/scheduler.mts](https://github.com/tangjh-hub/ForgeAgent/blob/2fb5ee1f3b023581113b861642a7d9688caa6393/src/runtime/scheduler.mts); [src/runtime/idempotency.mts](https://github.com/tangjh-hub/ForgeAgent/blob/2fb5ee1f3b023581113b861642a7d9688caa6393/src/runtime/idempotency.mts); [src/dcim/handoff.mts](https://github.com/tangjh-hub/ForgeAgent/blob/2fb5ee1f3b023581113b861642a7d9688caa6393/src/dcim/handoff.mts); [src/lab/workflow.mts](https://github.com/tangjh-hub/ForgeAgent/blob/2fb5ee1f3b023581113b861642a7d9688caa6393/src/lab/workflow.mts)
- Basis: structural
- Confidence: high
- Caveats: Pinned source inspection; no live provider or independent secondary audit.

### Absence scope

- Surfaces inspected: CLI status/events/approve/cancel, queue selection, worker retry, lab and report approval.
- Plausible first-party paths checked: Parent approval or cancellation, shared task budget, scheduler and receipt discrepancy escalation.
- Why no material first-party path remains: A per-task operator command and deterministic queue are not a first-party organizational current-control loop over the whole; no separate qualifying parent return.

## S3* — Complementary audit

- State: —
- Function: No claim-relative complementary audit owner established within assessed operation.
- Disturbance / variety regulated: Premature completion, incorrect report evidence or lost downstream receipts.
- Decisive decision or feedback right: No function-specific organizational decision right established.
- Decision owner: None established.
- Supporting / enforcement mechanisms: verify checks known evidence/pending, read-only SOP child, trace, idempotency lookup and tests.
- Closure path: verify returns missing SOP to same analysis loop; downstream lookup reconciles the already authorized write. Handoff's child reads a procedure, not an independent judgment of parent operational accounts.
- Why this is / is not agent-owned: Routine task evidence checking and receipt recovery are not an independent direct audit of S1/S3 reporting with corrective management return.
- Evidence: [src/harness/verify.mts](https://github.com/tangjh-hub/ForgeAgent/blob/2fb5ee1f3b023581113b861642a7d9688caa6393/src/harness/verify.mts); [src/harness/analyze.mts](https://github.com/tangjh-hub/ForgeAgent/blob/2fb5ee1f3b023581113b861642a7d9688caa6393/src/harness/analyze.mts); [src/harness/child.mts](https://github.com/tangjh-hub/ForgeAgent/blob/2fb5ee1f3b023581113b861642a7d9688caa6393/src/harness/child.mts); [src/dcim/review.mts](https://github.com/tangjh-hub/ForgeAgent/blob/2fb5ee1f3b023581113b861642a7d9688caa6393/src/dcim/review.mts); [src/dcim/handoff.mts](https://github.com/tangjh-hub/ForgeAgent/blob/2fb5ee1f3b023581113b861642a7d9688caa6393/src/dcim/handoff.mts); [src/runtime/idempotency.mts](https://github.com/tangjh-hub/ForgeAgent/blob/2fb5ee1f3b023581113b861642a7d9688caa6393/src/runtime/idempotency.mts); [tests/lab.mts](https://github.com/tangjh-hub/ForgeAgent/blob/2fb5ee1f3b023581113b861642a7d9688caa6393/tests/lab.mts)
- Basis: structural
- Confidence: high
- Caveats: Pinned source inspection; no live provider or independent secondary audit.

### Absence scope

- Surfaces inspected: Verifier, evidence map, child scope, handoff, independent downstream store, failure tests.
- Plausible first-party paths checked: Read-only SOP review, missing evidence correction, receipt discrepancy and external fixture evaluation.
- Why no material first-party path remains: No shipped audit judgment actor or S3-specific constructor independently samples operational reality against a management account and returns corrective findings; deterministic checks are routine task closure.

## S4 — Outside-and-then intelligence

- State: —
- Function: No prospective organizational capability adaptation loop.
- Disturbance / variety regulated: Potential changes in incident patterns, SOPs and future capability demand.
- Decisive decision or feedback right: No function-specific organizational decision right established.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Task-specific cognition memory, revision-scoped restoration, fixed skills, user style and evaluation report.
- Closure path: Restored task state is revalidated against current scope; retrieved SOP informs current report. No adaptation option is selected and installed into future operating capability.
- Why this is / is not agent-owned: Memory and style preferences support existing tasks; evaluation and teaching notes are adjacent, not S4 authority.
- Evidence: [src/harness/cognition.mts](https://github.com/tangjh-hub/ForgeAgent/blob/2fb5ee1f3b023581113b861642a7d9688caa6393/src/harness/cognition.mts); [src/harness/memory.mts](https://github.com/tangjh-hub/ForgeAgent/blob/2fb5ee1f3b023581113b861642a7d9688caa6393/src/harness/memory.mts); [src/memory/memory.mts](https://github.com/tangjh-hub/ForgeAgent/blob/2fb5ee1f3b023581113b861642a7d9688caa6393/src/memory/memory.mts); [src/harness/analyze.mts](https://github.com/tangjh-hub/ForgeAgent/blob/2fb5ee1f3b023581113b861642a7d9688caa6393/src/harness/analyze.mts); [src/main.mts](https://github.com/tangjh-hub/ForgeAgent/blob/2fb5ee1f3b023581113b861642a7d9688caa6393/src/main.mts); [README.en.md](https://github.com/tangjh-hub/ForgeAgent/blob/2fb5ee1f3b023581113b861642a7d9688caa6393/README.en.md); [evals/report.mts](https://github.com/tangjh-hub/ForgeAgent/blob/2fb5ee1f3b023581113b861642a7d9688caa6393/evals/report.mts)
- Basis: structural
- Confidence: high
- Caveats: Pinned source inspection; no live provider or independent secondary audit.

### Absence scope

- Surfaces inspected: Cognition restore/remember, preference, model/skill configuration, evaluation scripts, documentation.
- Plausible first-party paths checked: SOP retrieval, changed evidence revision, tool extension, operator style and developer improvement.
- Why no material first-party path remains: No first-party prospective environmental distinction, adaptation selection and capability return; no legitimate parent S4 closure.

## S5 — Policy and identity

- State: —
- Function: No ultimate-policy decision/return established.
- Disturbance / variety regulated: Potential conflict about identity, purpose or governing policy.
- Decisive decision or feedback right: No function-specific organizational decision right established.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Static system instruction, site/grants checks, server principal, report digest approval and task allowed flag.
- Closure path: Rules enforce permitted lookup/report action; operator chooses individual report issue/cancel, not organizational identity or ultimate policy resolution.
- Why this is / is not agent-owned: Authorization and safety enforcement are not ultimate policy discretion; no explicit policy issue and authoritative return.
- Evidence: [src/core/agent.mts](https://github.com/tangjh-hub/ForgeAgent/blob/2fb5ee1f3b023581113b861642a7d9688caa6393/src/core/agent.mts); [src/harness/policy.mts](https://github.com/tangjh-hub/ForgeAgent/blob/2fb5ee1f3b023581113b861642a7d9688caa6393/src/harness/policy.mts); [src/security/identity.mts](https://github.com/tangjh-hub/ForgeAgent/blob/2fb5ee1f3b023581113b861642a7d9688caa6393/src/security/identity.mts); [src/security/approval.mts](https://github.com/tangjh-hub/ForgeAgent/blob/2fb5ee1f3b023581113b861642a7d9688caa6393/src/security/approval.mts); [src/server/server.mts](https://github.com/tangjh-hub/ForgeAgent/blob/2fb5ee1f3b023581113b861642a7d9688caa6393/src/server/server.mts); [src/runtime/control.mts](https://github.com/tangjh-hub/ForgeAgent/blob/2fb5ee1f3b023581113b861642a7d9688caa6393/src/runtime/control.mts)
- Basis: structural
- Confidence: high
- Caveats: Pinned source inspection; no live provider or independent secondary audit.

### Absence scope

- Surfaces inspected: Core instructions, scope policy, principal mapping, operator approval and task state.
- Plausible first-party paths checked: Grant config, report approval, server identity, cancellation and parent policy edits.
- Why no material first-party path remains: No supported identity-level decision route with returned governing policy; configured constraints alone do not establish P or C.

## Recursion

Task actor, deterministic SOP child and inspection jobs are not a recursive viable organization. Queue and work-order storage support deployment operation.

## Variety and escalation

Tool scope, JSON validation, evidence verification, finite budgets, leases, retry and digest/receipt checks constrain local variety. Failures are reported or escalated as individual task errors; no separate algedonic organizational return is established.

## Evidence gaps

Pinned read-only source and test inspection; default examples are deterministic, synthetic and educational. No live model, lab or fault test run by this reviewer; no independent secondary audit. NOASSERTION upstream license; no source redistribution.
