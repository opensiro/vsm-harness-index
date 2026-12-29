---
harness_id: agent-sdk-harness-hairglasses
project_name: Agent SDK Harness (hairglasses)
repository: https://github.com/hairglasses-oss/agent-sdk-harness
review_ref: 109d1711eb28531bccea37c004b8e896c73b49b5
reviewed_at: 2026-12-29
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.10
profile_version: 0.2.4
assessment_procedure_version: 0.3.10
status: included
autonomy_s1: A
autonomy_s2: —
autonomy_s3: —
autonomy_s3_star: A
autonomy_s4: —
autonomy_s5: —
---

# Agent SDK Harness (hairglasses)

## Review boundary

- System in focus: The Agent SDK Harness package and SDK-backed agent team operating in item directories.
- Purpose and identity: Split a user request, produce verifiable work in scoped directories, and return a durable done, failed or unknown result.
- Relevant environment: Caller, local artifact directories, Claude Agent SDK/provider and replay log.
- Standard-distribution boundary: First-party run/task, CLI demo, model role adapter, policy, budget and diff/log implementation.
- Credited operating / distribution surfaces: SDK-backed demo and runTask API, fresh/resume worker flow, default guarded review.
- Adjacent first-party surfaces excluded from ownership: Test-only fake model, release CI, adjacent SDK internals and unrelated project directories.
- First-party operating / deployment modes considered: Live configured SDK planner/workers/reviewer, item retry and crash/resume; scripted tests corroborate behavior.
- Recursion level: One run-level team. Distinct worker instances implement items in separate directories; planning and complementary review attach to that team.
- Reviewed revision: 109d1711eb28531bccea37c004b8e896c73b49b5
- Observation date: 2026-12-29
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.10
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.10

## Repository architecture

The runner validates a structured plan, schedules item workers, snapshots their directories, applies deterministic acceptance, and opens an SDK reviewer invocation over the actual diff. Role gating, budget charging and the append-only run log provide enforcement and persistence. [src/demo.ts](https://github.com/hairglasses-oss/agent-sdk-harness/blob/109d1711eb28531bccea37c004b8e896c73b49b5/src/demo.ts), [src/run.ts](https://github.com/hairglasses-oss/agent-sdk-harness/blob/109d1711eb28531bccea37c004b8e896c73b49b5/src/run.ts#L117-L235), [src/run.ts](https://github.com/hairglasses-oss/agent-sdk-harness/blob/109d1711eb28531bccea37c004b8e896c73b49b5/src/run.ts#L236-L334), [src/sdk-client.ts](https://github.com/hairglasses-oss/agent-sdk-harness/blob/109d1711eb28531bccea37c004b8e896c73b49b5/src/sdk-client.ts#L228-L290), [src/diff.ts](https://github.com/hairglasses-oss/agent-sdk-harness/blob/109d1711eb28531bccea37c004b8e896c73b49b5/src/diff.ts), [src/runlog.ts](https://github.com/hairglasses-oss/agent-sdk-harness/blob/109d1711eb28531bccea37c004b8e896c73b49b5/src/runlog.ts).

## Operational model

The planner proposes work items from a task; live workers choose actions through the SDK role/tool options. After deterministic checks, a separate read-only reviewer judges actual work. Accept closes, reject returns reasons for a bounded worker retry, and uncertainty yields unknown.

## S1 — Operations

- State: A
- Function: Implement items with model-directed artifact operations.
- Disturbance / variety regulated: Varied objectives, item instructions, tool failures and output quality.
- Decisive decision or feedback right: Select tool operations, consume results and adjust work; choose subsequent action within the item.
- Decision owner: Configured SDK worker model, with the planner model creating tasks.
- Supporting / enforcement mechanisms: First-party worker binding, SDK message loop, permission hooks, snapshots and bounded outputs.
- Closure path: Plan → scoped worker request → SDK tool actions/results → worker continues → artifacts and claim → deterministic checks and review.
- Boundary reachability: The default demo constructs SdkModel and calls runTask. The real worker uses the same standard run path as the harness.
- Why this is / is not agent-owned: The SDK is wired into the first-party runtime as a dependency for executing model-owned action/feedback; the model is not a scripted worker in this mode.
- Evidence: [src/demo.ts](https://github.com/hairglasses-oss/agent-sdk-harness/blob/109d1711eb28531bccea37c004b8e896c73b49b5/src/demo.ts), [src/run.ts](https://github.com/hairglasses-oss/agent-sdk-harness/blob/109d1711eb28531bccea37c004b8e896c73b49b5/src/run.ts#L215-L270), [src/sdk-client.ts](https://github.com/hairglasses-oss/agent-sdk-harness/blob/109d1711eb28531bccea37c004b8e896c73b49b5/src/sdk-client.ts#L114-L168), [src/sdk-client.ts](https://github.com/hairglasses-oss/agent-sdk-harness/blob/109d1711eb28531bccea37c004b8e896c73b49b5/src/sdk-client.ts#L228-L275), [src/policy.ts](https://github.com/hairglasses-oss/agent-sdk-harness/blob/109d1711eb28531bccea37c004b8e896c73b49b5/src/policy.ts#L6-L20)
- Basis: structural
- Confidence: high
- Caveats: Offline scripted workers confirm wiring and envelope behavior, not live model competence.

## S2 — Coordination

- State: —
- Function: Stabilization between concurrently dispatched distinct items.
- Disturbance / variety regulated: Two generated items may have incompatible dependencies or contend for resources.
- Decisive decision or feedback right: No shipped feedback relation is evidenced that lets one S1 item adjust after the actions or state of another.
- Decision owner: Planner asks for initial item breakdown; deterministic queue and isolation enforce separate work.
- Supporting / enforcement mechanisms: Worker pool, item directories, fixed run and item caps.
- Closure path: A result changes that item's terminal state and available shared budget. No inter-item adaptation channel consumes sibling outcomes.
- Boundary reachability: Checked item planning, pool, working directories and rejection feedback.
- Why this is / is not agent-owned: The shipped arrangement deliberately isolates work and directs review feedback to the same item. It does not expose a corrective inter-item coordination relation.
- Evidence: [src/run.ts](https://github.com/hairglasses-oss/agent-sdk-harness/blob/109d1711eb28531bccea37c004b8e896c73b49b5/src/run.ts#L211-L249), [src/run.ts](https://github.com/hairglasses-oss/agent-sdk-harness/blob/109d1711eb28531bccea37c004b8e896c73b49b5/src/run.ts#L276-L334), [src/sdk-client.ts](https://github.com/hairglasses-oss/agent-sdk-harness/blob/109d1711eb28531bccea37c004b8e896c73b49b5/src/sdk-client.ts#L245-L275), [README.md](https://github.com/hairglasses-oss/agent-sdk-harness/blob/109d1711eb28531bccea37c004b8e896c73b49b5/README.md#L40-L49)
- Basis: structural
- Confidence: high
- Caveats: The README records an earlier failed prerequisite split; the fix guides the initial planner instead of introducing runtime coordination.

### Absence scope

- Surfaces inspected: [src/run.ts](https://github.com/hairglasses-oss/agent-sdk-harness/blob/109d1711eb28531bccea37c004b8e896c73b49b5/src/run.ts#L211-L249), [src/run.ts](https://github.com/hairglasses-oss/agent-sdk-harness/blob/109d1711eb28531bccea37c004b8e896c73b49b5/src/run.ts#L276-L334), [src/sdk-client.ts](https://github.com/hairglasses-oss/agent-sdk-harness/blob/109d1711eb28531bccea37c004b8e896c73b49b5/src/sdk-client.ts#L245-L275), [README.md](https://github.com/hairglasses-oss/agent-sdk-harness/blob/109d1711eb28531bccea37c004b8e896c73b49b5/README.md#L40-L49)
- Plausible first-party paths checked: Checked item planning, pool, working directories and rejection feedback.
- Why no material first-party path remains: The shipped arrangement deliberately isolates work and directs review feedback to the same item. It does not expose a corrective inter-item coordination relation.

## S3 — Inside-and-now control

- State: —
- Function: Current control across all active operational items.
- Disturbance / variety regulated: Workers compete for available turns, spend and run commitments.
- Decisive decision or feedback right: No continuing whole-run comparison and discretionary reallocation loop was found.
- Decision owner: Caller sets config; planner establishes initial work; runtime applies fixed scheduling and charging.
- Supporting / enforcement mechanisms: Aggregate budget totals, per-item counters, replay and fixed concurrency.
- Closure path: Limits affect whether further calls can start. Item review decides local rework only.
- Boundary reachability: Checked run-level budget telemetry, initial plan, worker pool and final aggregation.
- Why this is / is not agent-owned: The planner is not called again with live whole-run evidence, and no operator control path changes current allocations during the run.
- Evidence: [src/config.ts](https://github.com/hairglasses-oss/agent-sdk-harness/blob/109d1711eb28531bccea37c004b8e896c73b49b5/src/config.ts), [src/budget.ts](https://github.com/hairglasses-oss/agent-sdk-harness/blob/109d1711eb28531bccea37c004b8e896c73b49b5/src/budget.ts), [src/run.ts](https://github.com/hairglasses-oss/agent-sdk-harness/blob/109d1711eb28531bccea37c004b8e896c73b49b5/src/run.ts#L139-L229), [src/run.ts](https://github.com/hairglasses-oss/agent-sdk-harness/blob/109d1711eb28531bccea37c004b8e896c73b49b5/src/run.ts#L314-L334)
- Basis: structural
- Confidence: high
- Caveats: Fixed budget enforcement does not establish a current-control decision owner.

### Absence scope

- Surfaces inspected: [src/config.ts](https://github.com/hairglasses-oss/agent-sdk-harness/blob/109d1711eb28531bccea37c004b8e896c73b49b5/src/config.ts), [src/budget.ts](https://github.com/hairglasses-oss/agent-sdk-harness/blob/109d1711eb28531bccea37c004b8e896c73b49b5/src/budget.ts), [src/run.ts](https://github.com/hairglasses-oss/agent-sdk-harness/blob/109d1711eb28531bccea37c004b8e896c73b49b5/src/run.ts#L139-L229), [src/run.ts](https://github.com/hairglasses-oss/agent-sdk-harness/blob/109d1711eb28531bccea37c004b8e896c73b49b5/src/run.ts#L314-L334)
- Plausible first-party paths checked: Checked run-level budget telemetry, initial plan, worker pool and final aggregation.
- Why no material first-party path remains: The planner is not called again with live whole-run evidence, and no operator control path changes current allocations during the run.

## S3* — Complementary audit

- State: A
- Function: Complementary audit of worker completion against actual artifacts.
- Disturbance / variety regulated: A worker's self-report can overstate compliance with the user's task.
- Decisive decision or feedback right: Decide whether actual changes meet the assigned item and acceptance, request correction or declare uncertainty.
- Decision owner: A distinct SDK reviewer inference session, whose verdict is enforced by the runner.
- Supporting / enforcement mechanisms: Fresh reviewer request, independent snapshots and diff, read-only gate, structured verdict and bounded rework.
- Closure path: The worker's ordinary claim is logged. After the cheap ordinary checks, the reviewer sees a diff and can read artifacts. Rejection reasons return to the worker or terminate, acceptance gates done, and uncertainty gates unknown.
- Boundary reachability: In the standard pipeline the orchestrator builds an explicit diff packet and hands it to the shipped SDK reviewer role with no worker session resume ID.
- Why this is / is not agent-owned: The reviewer model forms the substantive judgment from complementary artifact access. Deterministic parsing and terminal state enforcement implement that judgment.
- Evidence: [src/run.ts](https://github.com/hairglasses-oss/agent-sdk-harness/blob/109d1711eb28531bccea37c004b8e896c73b49b5/src/run.ts#L254-L313), [src/sdk-client.ts](https://github.com/hairglasses-oss/agent-sdk-harness/blob/109d1711eb28531bccea37c004b8e896c73b49b5/src/sdk-client.ts#L260-L292), [src/policy.ts](https://github.com/hairglasses-oss/agent-sdk-harness/blob/109d1711eb28531bccea37c004b8e896c73b49b5/src/policy.ts#L6-L20), [src/diff.ts](https://github.com/hairglasses-oss/agent-sdk-harness/blob/109d1711eb28531bccea37c004b8e896c73b49b5/src/diff.ts), [test/run.test.ts](https://github.com/hairglasses-oss/agent-sdk-harness/blob/109d1711eb28531bccea37c004b8e896c73b49b5/test/run.test.ts#L33-L56)
- Basis: structural
- Confidence: high
- Caveats: Same-family models may share blind spots, large diffs are truncated, and directory scoping is not OS sandboxing.

- Claim being audited: The worker's delivered item satisfies the intended acceptance conditions, beyond just the worker's own claim or file-presence checks.
- Ordinary reporting path: Worker reply detail and tool activity are emitted to the run log. Deterministic no-change and acceptance checks precede review.
- Complementary access path: Independently reconstructed before/after artifact diff plus reviewer-scoped reads of the actual item directory.
- Independence boundary: Independent SDK invocation, review packet excludes worker transcript/claim, reviewer has read-only tools and receives no worker resume session.
- Who acts on findings: Runner gates done/unknown/failure and sends bounded rejection reasons to the worker for another attempt.

## S4 — Outside-and-then intelligence

- State: —
- Function: Externally informed prospective capability adaptation.
- Disturbance / variety regulated: Task environments and model performance may change.
- Decisive decision or feedback right: No operational channel generates prospective capability options and applies them to current control.
- Decision owner: Caller selects models, priorities and limits externally.
- Supporting / enforcement mechanisms: Role config, task planning and resumable diagnostics.
- Closure path: Feedback changes the current item; configuration changes enter through another caller invocation.
- Boundary reachability: Checked planner input, reviewer retry and model options.
- Why this is / is not agent-owned: Planning answers current requests. The shipped loop does not model external futures or make a returned capability decision.
- Evidence: [src/config.ts](https://github.com/hairglasses-oss/agent-sdk-harness/blob/109d1711eb28531bccea37c004b8e896c73b49b5/src/config.ts), [src/run.ts](https://github.com/hairglasses-oss/agent-sdk-harness/blob/109d1711eb28531bccea37c004b8e896c73b49b5/src/run.ts#L215-L234), [src/run.ts](https://github.com/hairglasses-oss/agent-sdk-harness/blob/109d1711eb28531bccea37c004b8e896c73b49b5/src/run.ts#L276-L313), [src/sdk-client.ts](https://github.com/hairglasses-oss/agent-sdk-harness/blob/109d1711eb28531bccea37c004b8e896c73b49b5/src/sdk-client.ts#L250-L291)
- Basis: structural
- Confidence: high
- Caveats: First-party smoke-run fixes are maintainership activity.

### Absence scope

- Surfaces inspected: [src/config.ts](https://github.com/hairglasses-oss/agent-sdk-harness/blob/109d1711eb28531bccea37c004b8e896c73b49b5/src/config.ts), [src/run.ts](https://github.com/hairglasses-oss/agent-sdk-harness/blob/109d1711eb28531bccea37c004b8e896c73b49b5/src/run.ts#L215-L234), [src/run.ts](https://github.com/hairglasses-oss/agent-sdk-harness/blob/109d1711eb28531bccea37c004b8e896c73b49b5/src/run.ts#L276-L313), [src/sdk-client.ts](https://github.com/hairglasses-oss/agent-sdk-harness/blob/109d1711eb28531bccea37c004b8e896c73b49b5/src/sdk-client.ts#L250-L291)
- Plausible first-party paths checked: Checked planner input, reviewer retry and model options.
- Why no material first-party path remains: Planning answers current requests. The shipped loop does not model external futures or make a returned capability decision.

## S5 — Policy and identity

- State: —
- Function: Ultimate identity and policy decision of the harness.
- Disturbance / variety regulated: A task or tool can conflict with the scope or allowed effects.
- Decisive decision or feedback right: No first-party mechanism resolves a policy exception and returns a changed mandate.
- Decision owner: Caller/developer chooses fixed guards and scope.
- Supporting / enforcement mechanisms: Role policies, gate logs and failure outcomes.
- Closure path: Policy rejects or permits an item call. The worker may adjust its action within current bounds.
- Boundary reachability: Checked default guard config, deny receipt and result propagation.
- Why this is / is not agent-owned: Predeclared policy and override injection do not constitute an operating policy decision channel.
- Evidence: [src/config.ts](https://github.com/hairglasses-oss/agent-sdk-harness/blob/109d1711eb28531bccea37c004b8e896c73b49b5/src/config.ts), [src/policy.ts](https://github.com/hairglasses-oss/agent-sdk-harness/blob/109d1711eb28531bccea37c004b8e896c73b49b5/src/policy.ts), [src/run.ts](https://github.com/hairglasses-oss/agent-sdk-harness/blob/109d1711eb28531bccea37c004b8e896c73b49b5/src/run.ts#L150-L209)
- Basis: structural
- Confidence: high
- Caveats: A caller can choose another configuration outside the runtime loop.

### Absence scope

- Surfaces inspected: [src/config.ts](https://github.com/hairglasses-oss/agent-sdk-harness/blob/109d1711eb28531bccea37c004b8e896c73b49b5/src/config.ts), [src/policy.ts](https://github.com/hairglasses-oss/agent-sdk-harness/blob/109d1711eb28531bccea37c004b8e896c73b49b5/src/policy.ts), [src/run.ts](https://github.com/hairglasses-oss/agent-sdk-harness/blob/109d1711eb28531bccea37c004b8e896c73b49b5/src/run.ts#L150-L209)
- Plausible first-party paths checked: Checked default guard config, deny receipt and result propagation.
- Why no material first-party path remains: Predeclared policy and override injection do not constitute an operating policy decision channel.

## Recursion

One run-level team. Distinct worker instances implement items in separate directories; planning and complementary review attach to that team.

## Variety and escalation

Structured plan/verdict checks, item and run budgets, directory-scoped tools and log replay constrain execution. User-visible outcomes distinguish failure from missing evidence. The default allowlist is tool policy, with no OS isolation claim.

## Evidence gaps

Five pinned budget tests passed locally after Node type stripping. Upstream exact-head [CI run 52081083345](https://github.com/hairglasses-oss/agent-sdk-harness/actions/runs/52081083345) succeeded. Live SDK/provider calls were not repeated. The README's small smoke history is first-party reported evidence only.
