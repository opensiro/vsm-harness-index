---
harness_id: ple-agent-harness
project_name: PLE Agent Harness
repository: https://github.com/bangfadli121-arch/ple-agent-harness
review_ref: b49ffc0f86f37e2d6b9b35c09342b4e89b78bbfd
reviewed_at: 2026-12-08
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: —
autonomy_s3: —
autonomy_s3_star: A
autonomy_s4: —
autonomy_s5: —
---
# PLE Agent Harness

## Review boundary

- System in focus: PLE competition harness (README names it ple-recall-harness).
- Purpose and identity: Produce physical-engineering deliverables within one isolated evaluation task.
- Relevant environment: Evaluation task container, task inputs, model API and task MCP servers.
- Standard-distribution boundary: serve.py and submission.yaml entry point plus shipped harness modules and taskbridge.
- Credited operating / distribution surfaces: serve.py, harness/prompts.py, verify_tools.py, context.py, memory.py, mcp_client.py, taskbridge.py.
- Adjacent first-party surfaces excluded from ownership: eval-local, proxy development configuration, PLAN.md, M0-REPORT.md, competition grading and CI. The upstream competition kit is credited only where its code is actually shipped.
- First-party operating / deployment modes considered: Per-task planner/worker/verifier WebSocket solve, with time permitting verification and fix rounds.
- Recursion level: One engineering task and its deliverables.
- Reviewed revision: b49ffc0f86f37e2d6b9b35c09342b4e89b78bbfd
- Observation date: 2026-12-08
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

A derivative of the competition kit's plan-verify sample. serve.py creates separate planner, worker and verifier conversations over a shared task container, with model/tool feedback and fixed time shares. The worker writes artifacts; the verifier reads artifacts and returns gaps; format checks and CSV recomputation can trigger one further worker correction. SQLite stores trajectories for post-hoc analysis only. The shipped submission manifest is still a draft. See [README.md](https://github.com/bangfadli121-arch/ple-agent-harness/blob/b49ffc0f86f37e2d6b9b35c09342b4e89b78bbfd/README.md), [serve.py](https://github.com/bangfadli121-arch/ple-agent-harness/blob/b49ffc0f86f37e2d6b9b35c09342b4e89b78bbfd/serve.py), [harness/prompts.py](https://github.com/bangfadli121-arch/ple-agent-harness/blob/b49ffc0f86f37e2d6b9b35c09342b4e89b78bbfd/harness/prompts.py), [submission.yaml](https://github.com/bangfadli121-arch/ple-agent-harness/blob/b49ffc0f86f37e2d6b9b35c09342b4e89b78bbfd/submission.yaml).

## Operational model

One worker is the S1 unit delivering engineering files. The planner designs the current task plan; the verifier is a separate complementary review role. The runtime sequences them and enforces static time allocations. There is no persistent cross-task decision loop.
## S1 — Operations

- State: A
- Function: Deliver engineering artifacts for a given task.
- Disturbance / variety regulated: Uncertain calculations, formats, task constraints and tool results.
- Decisive decision or feedback right: Choose tool calls, calculations, file contents and completion; correct plan where evidence contradicts it.
- Decision owner: Worker model.
- Supporting / enforcement mechanisms: Tool dispatch, context compression, model API, task MCP hub, taskbridge and time limits.
- Closure path: Tool results return to the worker conversation; worker produces files and summary and can revise after findings.
- Boundary reachability: submission.yaml runs serve.py, whose solve invokes the native model loop with worker tools.
- Why this is / is not agent-owned: Model decides and performs substantive engineering work; runtime only mediates and enforces.
- Evidence: [serve.py#L289-L405](https://github.com/bangfadli121-arch/ple-agent-harness/blob/b49ffc0f86f37e2d6b9b35c09342b4e89b78bbfd/serve.py#L289-L405); [serve.py#L509-L554](https://github.com/bangfadli121-arch/ple-agent-harness/blob/b49ffc0f86f37e2d6b9b35c09342b4e89b78bbfd/serve.py#L509-L554); [harness/prompts.py](https://github.com/bangfadli121-arch/ple-agent-harness/blob/b49ffc0f86f37e2d6b9b35c09342b4e89b78bbfd/harness/prompts.py); [submission.yaml](https://github.com/bangfadli121-arch/ple-agent-harness/blob/b49ffc0f86f37e2d6b9b35c09342b4e89b78bbfd/submission.yaml)
- Basis: Pinned source.
- Confidence: High
- Caveats: Pinned source, no live evaluator run.

## S2 — Coordination

- State: —
- Function: No inter-S1 interference-regulation path established.
- Disturbance / variety regulated: No distinct concurrent producer units at the assessed recursion.
- Decisive decision or feedback right: None established.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Serial roles, shared task container and time boundaries.
- Closure path: Plan and review handoffs operate on one production cell, not mutually interfering S1 units.
- Why this is / is not agent-owned: Planner and verifier are supporting/control roles, not independent engineering delivery cells.
- Evidence: [serve.py#L509-L645](https://github.com/bangfadli121-arch/ple-agent-harness/blob/b49ffc0f86f37e2d6b9b35c09342b4e89b78bbfd/serve.py#L509-L645); [harness/prompts.py](https://github.com/bangfadli121-arch/ple-agent-harness/blob/b49ffc0f86f37e2d6b9b35c09342b4e89b78bbfd/harness/prompts.py); [harness/mcp_client.py](https://github.com/bangfadli121-arch/ple-agent-harness/blob/b49ffc0f86f37e2d6b9b35c09342b4e89b78bbfd/harness/mcp_client.py)
- Basis: Pinned source.
- Confidence: High
- Caveats: Multiple roles alone do not establish S2.

### Absence scope

- Surfaces inspected: solve phases, worker tools, MCP hub and role prompts.
- Plausible first-party paths checked: Distinct delivery cells, shared artifact conflicts, task isolation and serial handoff.
- Why no material first-party path remains: One worker produces the task deliverables; plan/review/repair are serial parts of that cell's lifecycle and do not regulate inter-cell conflict.

## S3 — Inside-and-now control

- State: —
- Function: No discretionary whole-task resource or commitment controller beyond the ordinary production loop.
- Disturbance / variety regulated: Finite task time and incomplete work.
- Decisive decision or feedback right: None established beyond current task planning and bounded repair.
- Decision owner: Fixed developer-selected shares and gates; worker chooses local actions.
- Supporting / enforcement mechanisms: PLAN_SHARE, CHECK_SHARE, MAX_FIX_ROUNDS, time_for, wrap-up handling.
- Closure path: Runtime follows fixed stages and budgets; reviewer gaps re-enter worker but do not establish autonomous resource/commitment authority.
- Why this is / is not agent-owned: Planner determines local production method, not a whole-system resource controller; fixed allocation is enforcement.
- Evidence: [serve.py#L97-L109](https://github.com/bangfadli121-arch/ple-agent-harness/blob/b49ffc0f86f37e2d6b9b35c09342b4e89b78bbfd/serve.py#L97-L109); [serve.py#L297-L405](https://github.com/bangfadli121-arch/ple-agent-harness/blob/b49ffc0f86f37e2d6b9b35c09342b4e89b78bbfd/serve.py#L297-L405); [serve.py#L509-L645](https://github.com/bangfadli121-arch/ple-agent-harness/blob/b49ffc0f86f37e2d6b9b35c09342b4e89b78bbfd/serve.py#L509-L645); [harness/prompts.py](https://github.com/bangfadli121-arch/ple-agent-harness/blob/b49ffc0f86f37e2d6b9b35c09342b4e89b78bbfd/harness/prompts.py)
- Basis: Pinned source.
- Confidence: High
- Caveats: External evaluator deadline is a constraint, not a parent decision-return loop.

### Absence scope

- Surfaces inspected: solve stage scheduling, planner and worker prompts, verifier verdict gates and timeout handling.
- Plausible first-party paths checked: Planner discretion, time sharing, reviewer-triggered repair, parent/evaluator deadline.
- Why no material first-party path remains: The planner supplies one task method; resource scheduling and repair limits are predetermined; no whole-task discretionary current-control or parent revision path.

## S3* — Complementary audit

- State: A
- Function: Challenge ordinary production claims through separate artifact-based engineering review.
- Disturbance / variety regulated: Missing, invalid or numerically incorrect deliverables despite worker checks.
- Decisive decision or feedback right: Judge actual artifacts against requirements and report actionable gaps.
- Decision owner: Verifier model in a fresh conversation.
- Supporting / enforcement mechanisms: READ_ONLY tool list (bash is not enforced read-only), task/plan/summary, verdict parser, repair loop, domain validation.
- Closure path: Non-pass gaps enter original worker conversation for up to two fix rounds; domain checks supplement it.
- Boundary reachability: solve directly invokes verifier with a new conversation and routes findings back when time permits.
- Why this is / is not agent-owned: Separate model judges actual artifacts beyond ordinary worker reporting; domain scripts enforce checks but do not own judgment.
- Evidence: [serve.py#L132-L174](https://github.com/bangfadli121-arch/ple-agent-harness/blob/b49ffc0f86f37e2d6b9b35c09342b4e89b78bbfd/serve.py#L132-L174); [serve.py#L432-L450](https://github.com/bangfadli121-arch/ple-agent-harness/blob/b49ffc0f86f37e2d6b9b35c09342b4e89b78bbfd/serve.py#L432-L450); [serve.py#L555-L631](https://github.com/bangfadli121-arch/ple-agent-harness/blob/b49ffc0f86f37e2d6b9b35c09342b4e89b78bbfd/serve.py#L555-L631); [harness/prompts.py](https://github.com/bangfadli121-arch/ple-agent-harness/blob/b49ffc0f86f37e2d6b9b35c09342b4e89b78bbfd/harness/prompts.py); [harness/verify_tools.py](https://github.com/bangfadli121-arch/ple-agent-harness/blob/b49ffc0f86f37e2d6b9b35c09342b4e89b78bbfd/harness/verify_tools.py)
- Basis: Pinned source.
- Confidence: High
- Caveats: Time may skip audit or repair; empty verdict counts as no gap; no hard read-only isolation or fail-closed guarantee.
- Claim being audited: Worker deliverable correctness, completeness, paths, format and numerical results.
- Ordinary reporting path: Worker tool results, self-check and final summary.
- Complementary access path: Fresh verifier opens actual artifacts and recomputes key values.
- Independence boundary: Separate conversation excludes producer intermediate reasoning; shared filesystem and endpoint; bash restriction prompt-level.
- Who acts on findings: Worker receives verifier gaps and corrects deliverables if time permits.

## S4 — Outside-and-then intelligence

- State: —
- Function: No shipped prospective adaptation loop for harness.
- Disturbance / variety regulated: Changes in task mix, model and evaluation environment.
- Decisive decision or feedback right: None established.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Trajectory logging, context compression, dev evaluation, model config.
- Closure path: Trajectories explicitly post-hoc only; no return into future task capability.
- Why this is / is not agent-owned: Context compression and per-task plan correction are current work; future harness adaptation not shipped.
- Evidence: [harness/memory.py](https://github.com/bangfadli121-arch/ple-agent-harness/blob/b49ffc0f86f37e2d6b9b35c09342b4e89b78bbfd/harness/memory.py); [harness/context.py](https://github.com/bangfadli121-arch/ple-agent-harness/blob/b49ffc0f86f37e2d6b9b35c09342b4e89b78bbfd/harness/context.py); [serve.py#L509-L645](https://github.com/bangfadli121-arch/ple-agent-harness/blob/b49ffc0f86f37e2d6b9b35c09342b4e89b78bbfd/serve.py#L509-L645); [README.md](https://github.com/bangfadli121-arch/ple-agent-harness/blob/b49ffc0f86f37e2d6b9b35c09342b4e89b78bbfd/README.md); [PLAN.md](https://github.com/bangfadli121-arch/ple-agent-harness/blob/b49ffc0f86f37e2d6b9b35c09342b4e89b78bbfd/PLAN.md)
- Basis: Pinned source.
- Confidence: High
- Caveats: Development experiments are not operational S4.

### Absence scope

- Surfaces inspected: Trajectory store, context, plan/report, evaluator and model config.
- Plausible first-party paths checked: Cross-task memory reuse, failure mining, future capability adaptation.
- Why no material first-party path remains: Memory explicitly forbids cross-task reuse; development analysis and configuration do not establish a native external sensing/adaptation decision/return loop.

## S5 — Policy and identity

- State: —
- Function: No ultimate-policy resolution loop established.
- Disturbance / variety regulated: Potential tension between engineering performance and fair-play constraints.
- Decisive decision or feedback right: None established.
- Decision owner: Developer and external competition define fixed constraints.
- Supporting / enforcement mechanisms: Role prompts, isolation rule, submission configuration.
- Closure path: Fixed constraints govern tasks; no identity-level escalation and returned decision.
- Why this is / is not agent-owned: Static fair-play policy and evaluator limits are not S5 closure.
- Evidence: [README.md](https://github.com/bangfadli121-arch/ple-agent-harness/blob/b49ffc0f86f37e2d6b9b35c09342b4e89b78bbfd/README.md); [submission.yaml](https://github.com/bangfadli121-arch/ple-agent-harness/blob/b49ffc0f86f37e2d6b9b35c09342b4e89b78bbfd/submission.yaml); [harness/memory.py](https://github.com/bangfadli121-arch/ple-agent-harness/blob/b49ffc0f86f37e2d6b9b35c09342b4e89b78bbfd/harness/memory.py); [harness/prompts.py](https://github.com/bangfadli121-arch/ple-agent-harness/blob/b49ffc0f86f37e2d6b9b35c09342b4e89b78bbfd/harness/prompts.py); [serve.py#L509-L645](https://github.com/bangfadli121-arch/ple-agent-harness/blob/b49ffc0f86f37e2d6b9b35c09342b4e89b78bbfd/serve.py#L509-L645)
- Basis: Pinned source.
- Confidence: High
- Caveats: External competition governance excluded.

### Absence scope

- Surfaces inspected: Fair-play notes, prompts, taskbridge, submission manifest and solve lifecycle.
- Plausible first-party paths checked: Human/evaluator policy escalation, cross-task governance, runtime policy arbitration.
- Why no material first-party path remains: Shipped runner executes fixed boundaries; no path to resolve identity-level issue with legitimate authority and return decision.

## Distributed OSS parent arrangement

Competition and project maintainers outside per-task operational recursion. No distributed parent closure claimed.

## Self-hosted and non-human modes

Local and official evaluator are external environments; solve defines the role loop. No runtime human approval mode shown.

## Recursion

One delivery cell with supporting planner and complementary reviewer. No viable nested producer cells inferred.

## Variety and escalation

Model corrections, context trimming, retries, verifier findings and domain checks absorb task variety; fixed time limits may end verification early.

## Evidence gaps

No live model or competition kit execution. Draft submission, shared tool permissions and non-fail-closed verdict parser limit assurance claims. Source-level ownership classification.
