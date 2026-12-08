---
harness_id: harnesswalk
project_name: Harnesswalk
repository: https://github.com/vynci/harnesswalk
review_ref: 74553938249f55ac0fdaba7d8b86f2b6eb68e619
reviewed_at: 2026-12-08
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: —
autonomy_s3: P
autonomy_s3_star: C
autonomy_s4: P
autonomy_s5: —
---

# Harnesswalk

## Review boundary

- System in focus: A first-party Harnesswalk governed-assistant deployment serving configured packs and user sessions, including the shipped local/private operator surfaces.
- Purpose and identity: Demonstrate and execute governed tool-using assistant work with inspectable harness components.
- Relevant environment: User requests, pack knowledge and tools, provider capabilities, changing model performance and operating limits.
- Standard-distribution boundary: Runtime, HTTP gateway, execution loop, stores, evaluation, artifact releases and tuning/canary surfaces.
- Credited operating / distribution surfaces: Configured real-provider execution, private/dev operator release control and configured evaluator/tuning paths.
- Adjacent first-party surfaces excluded from ownership: Documentation examples, scripted fake model as autonomous evidence, repository CI and maintainer decisions outside deployment.
- First-party operating / deployment modes considered: Local/dev/private real-provider modes; public sandbox restricts editing and promotion; fake mode is demonstrative.
- Recursion level: One deployment; independent user-facing assistant sessions are operational instances sharing pack/release infrastructure.
- Reviewed revision: 74553938249f55ac0fdaba7d8b86f2b6eb68e619
- Observation date: 2026-12-08
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The runtime constructs pack-specific assistant components over shared stores, providers, budgets, gateway and evaluation infrastructure. The loop invokes a model, executes selected tools and returns observations. The gateway records turns, usage and checkpoints; artifacts are versioned and reloadable between turns. Operators can inspect traces, run evaluations, release or roll back artifacts, and curate/train/compare model candidates for staged promotion. [README.md](https://github.com/vynci/harnesswalk/blob/74553938249f55ac0fdaba7d8b86f2b6eb68e619/README.md), [harnesswalk/runtime.py](https://github.com/vynci/harnesswalk/blob/74553938249f55ac0fdaba7d8b86f2b6eb68e619/harnesswalk/runtime.py), [harnesswalk/execution/loop.py](https://github.com/vynci/harnesswalk/blob/74553938249f55ac0fdaba7d8b86f2b6eb68e619/harnesswalk/execution/loop.py), [harnesswalk/control/gateway.py](https://github.com/vynci/harnesswalk/blob/74553938249f55ac0fdaba7d8b86f2b6eb68e619/harnesswalk/control/gateway.py), [harnesswalk/ops/release.py](https://github.com/vynci/harnesswalk/blob/74553938249f55ac0fdaba7d8b86f2b6eb68e619/harnesswalk/ops/release.py), [harnesswalk/ops/tune/__init__.py](https://github.com/vynci/harnesswalk/blob/74553938249f55ac0fdaba7d8b86f2b6eb68e619/harnesswalk/ops/tune/__init__.py)

## Operational model

A configured assistant responds to a user within a session, selecting available tools and incorporating their results. Shared budgets, authorization, tool policy and release selection bound work. Multiple sessions do not automatically establish a coordinating multi-agent organization.

## S1 — Operations

- State: A
- Function: Execute user-facing tool-supported assistant tasks.
- Disturbance / variety regulated: Variable requests, knowledge retrieval and tool observations.
- Decisive decision or feedback right: Choose tool calls or a final response from accumulated context.
- Decision owner: Configured real-provider assistant model.
- Supporting / enforcement mechanisms: Gateway, pack configuration, model router, tool execution and guardrails.
- Closure path: Loop appends observations as tool messages before the next model step; final response closes the turn.
- Boundary reachability: Shipped runtime and loop invoke configured providers; offline fake mode is not credited.
- Why this is / is not agent-owned: Removing the model removes discretionary tool/answer selection; limits and execution mechanisms remain.
- Evidence: [harnesswalk/runtime.py](https://github.com/vynci/harnesswalk/blob/74553938249f55ac0fdaba7d8b86f2b6eb68e619/harnesswalk/runtime.py), [harnesswalk/control/gateway.py](https://github.com/vynci/harnesswalk/blob/74553938249f55ac0fdaba7d8b86f2b6eb68e619/harnesswalk/control/gateway.py), [harnesswalk/execution/loop.py](https://github.com/vynci/harnesswalk/blob/74553938249f55ac0fdaba7d8b86f2b6eb68e619/harnesswalk/execution/loop.py), [harnesswalk/execution/model_layer.py](https://github.com/vynci/harnesswalk/blob/74553938249f55ac0fdaba7d8b86f2b6eb68e619/harnesswalk/execution/model_layer.py)
- Basis: explicit / structural
- Confidence: high
- Caveats: No live provider performance claimed.

## S2 — Coordination

- State: —
- Function: No established inter-S1 coordination.
- Disturbance / variety regulated: Potential concurrent-session contention.
- Decisive decision or feedback right: No distinct function-specific decision established.
- Decision owner: No qualifying owner established.
- Supporting / enforcement mechanisms: Per-session turn exclusion, hosted concurrency caps, server lease and shared quotas.
- Closure path: These reject or bound admission and process ownership; no separate inter-S1 conflict-resolution feedback established.
- Boundary reachability: Reviewed deployment gateway and shared stores.
- Why this is / is not agent-owned: Infrastructure admission and quotas are not coordination of distinct operational actors.
- Evidence: [harnesswalk/control/gateway.py](https://github.com/vynci/harnesswalk/blob/74553938249f55ac0fdaba7d8b86f2b6eb68e619/harnesswalk/control/gateway.py), [harnesswalk/ops/lease.py](https://github.com/vynci/harnesswalk/blob/74553938249f55ac0fdaba7d8b86f2b6eb68e619/harnesswalk/ops/lease.py), [harnesswalk/runtime.py](https://github.com/vynci/harnesswalk/blob/74553938249f55ac0fdaba7d8b86f2b6eb68e619/harnesswalk/runtime.py), [harnesswalk/control/budgets.py](https://github.com/vynci/harnesswalk/blob/74553938249f55ac0fdaba7d8b86f2b6eb68e619/harnesswalk/control/budgets.py)
- Basis: structural
- Confidence: medium
- Caveats: Boundary-relative; no credit for generic locks.

### Absence scope

- Surfaces inspected: Gateway admission, lease, budgets and runtime pack/session topology.
- Plausible first-party paths checked: Session exclusion, shared hosted capacity, owner takeover and pack isolation.
- Why no material first-party path remains: Session exclusion prevents duplicate execution in one session; process lease prevents competing servers; limits govern resource capacity without demonstrated inter-unit conflict-resolution relation.

## S3 — Inside-and-now control

- State: P
- Function: Inspect and change current deployment operating constraints.
- Disturbance / variety regulated: Exhausted quotas, degraded service and unsuitable current policy or artifacts.
- Decisive decision or feedback right: Choose shared policy/budget changes or rollback of current served configuration after inspecting operating evidence.
- Decision owner: Authorized local/private/dev operator.
- Supporting / enforcement mechanisms: Turn traces/receipts, usage ledger, artifact editor, release gate, reload and rollback.
- Closure path: Operator edits policy or selects prior release; activation reloads artifact components and configures tenant budgets for subsequent turns.
- Boundary reachability: Shipped non-public operator endpoints and runtime reload path.
- Why this is / is not agent-owned: Operator makes the discretionary current control choice; automated checks enforce it.
- Evidence: [harnesswalk/control/http_ops.py](https://github.com/vynci/harnesswalk/blob/74553938249f55ac0fdaba7d8b86f2b6eb68e619/harnesswalk/control/http_ops.py), [harnesswalk/control/budgets.py](https://github.com/vynci/harnesswalk/blob/74553938249f55ac0fdaba7d8b86f2b6eb68e619/harnesswalk/control/budgets.py), [harnesswalk/runtime.py](https://github.com/vynci/harnesswalk/blob/74553938249f55ac0fdaba7d8b86f2b6eb68e619/harnesswalk/runtime.py), [harnesswalk/ops/release.py](https://github.com/vynci/harnesswalk/blob/74553938249f55ac0fdaba7d8b86f2b6eb68e619/harnesswalk/ops/release.py)
- Basis: structural
- Confidence: medium
- Caveats: Current configuration control credited, not per-tool approval alone; public mode restricts edits.
- Whole-system current view: Operational traces and turn outcomes/usage plus active pack/release state and hosted budget view in dev.
- Current-control decision scope: Change shared served policy/limits or roll back current release; activation changes subsequent assistant behaviour.

## S3* — Complementary audit

- State: C
- Function: Independently inspect actual completed turn quality beyond the assistant's own answer.
- Disturbance / variety regulated: Unsupported answer claims, irrelevant replies and hidden causes of failures.
- Decisive decision or feedback right: Obtain trace-backed judgment and diagnose failing layer; discretionary corrective response is not assigned to an autonomous auditor.
- Decision owner: Separate configured judge supplies scores; operator must decide corrective action.
- Supporting / enforcement mechanisms: Sampled online evaluation, stored model request payload, independent judge call, diagnosis and trace detail.
- Closure path: Scores and diagnosis are exposed alongside the receipt; operator can use findings to edit or roll back active artifacts; no automatic score-triggered correction established.
- Boundary reachability: Shipped online evaluation and inspection endpoints; optional configured judge.
- Why this is / is not agent-owned: Complementary inspection is function-specific; judgment alone does not establish a closed autonomous audit-to-control owner.
- Evidence: [harnesswalk/ops/eval/online.py](https://github.com/vynci/harnesswalk/blob/74553938249f55ac0fdaba7d8b86f2b6eb68e619/harnesswalk/ops/eval/online.py), [harnesswalk/ops/eval/judge.py](https://github.com/vynci/harnesswalk/blob/74553938249f55ac0fdaba7d8b86f2b6eb68e619/harnesswalk/ops/eval/judge.py), [harnesswalk/ops/eval/diagnose.py](https://github.com/vynci/harnesswalk/blob/74553938249f55ac0fdaba7d8b86f2b6eb68e619/harnesswalk/ops/eval/diagnose.py), [harnesswalk/control/http_ops.py](https://github.com/vynci/harnesswalk/blob/74553938249f55ac0fdaba7d8b86f2b6eb68e619/harnesswalk/control/http_ops.py), [harnesswalk/ops/release.py](https://github.com/vynci/harnesswalk/blob/74553938249f55ac0fdaba7d8b86f2b6eb68e619/harnesswalk/ops/release.py)
- Basis: structural
- Confidence: medium
- Caveats: Online sampling may be disabled; judge scores do not directly drive canary gate.
- Claim being audited: Returned answer is relevant and faithful to supplied context.
- Ordinary reporting path: Assistant answer, exit/status and usage receipt.
- Complementary access path: Recorded actual model request/context and reply supplied to separate judge; stored trace diagnosis.
- Independence boundary: Separate scoring call over recorded evidence rather than the assistant self-report; provider/model may be shared.
- Who acts on findings: Authorized operator selects corrective artifact change or rollback; autonomous corrective closure not established.

## S4 — Outside-and-then intelligence

- State: P
- Function: Prepare and select future serving capability under changing task/model conditions.
- Disturbance / variety regulated: Candidate model performance, prospective scenario variation and live user rejection/failures.
- Decisive decision or feedback right: Choose tuning candidate, comparison packs and staged/full promotion or rollback.
- Decision owner: Operator initiates curation/training/comparison and chooses promotion stage/fraction.
- Supporting / enforcement mechanisms: Teacher-generated scenario rewrites, trainer, candidate evaluation, canary collateral gates and release store.
- Closure path: Candidate model alias and traffic split are written to models artifact and gated release activates router configuration; live failures and bad feedback inform full-promotion gate.
- Boundary reachability: Shipped non-public tuning API and runtime/release integration.
- Why this is / is not agent-owned: Model teacher and trainers generate candidates/evidence; parent operator decides adoption rather than autonomous agent intelligence.
- Evidence: [harnesswalk/ops/tune/__init__.py](https://github.com/vynci/harnesswalk/blob/74553938249f55ac0fdaba7d8b86f2b6eb68e619/harnesswalk/ops/tune/__init__.py), [harnesswalk/ops/tune/curate.py](https://github.com/vynci/harnesswalk/blob/74553938249f55ac0fdaba7d8b86f2b6eb68e619/harnesswalk/ops/tune/curate.py), [harnesswalk/ops/tune/store.py](https://github.com/vynci/harnesswalk/blob/74553938249f55ac0fdaba7d8b86f2b6eb68e619/harnesswalk/ops/tune/store.py), [harnesswalk/control/http_tune.py](https://github.com/vynci/harnesswalk/blob/74553938249f55ac0fdaba7d8b86f2b6eb68e619/harnesswalk/control/http_tune.py), [harnesswalk/ops/release.py](https://github.com/vynci/harnesswalk/blob/74553938249f55ac0fdaba7d8b86f2b6eb68e619/harnesswalk/ops/release.py), [harnesswalk/runtime.py](https://github.com/vynci/harnesswalk/blob/74553938249f55ac0fdaba7d8b86f2b6eb68e619/harnesswalk/runtime.py)
- Basis: structural
- Confidence: medium
- Caveats: Curation uses golden cases and variants, not directly live feedback; canary uses live outcomes and explicit user feedback. No training run reproduced.
- External distinction: Task-pack scenario diversity and real user feedback/failure rates under candidate serving.
- Future / prospective distinction: Compare and test an alternative model before wider deployment, with collateral packs and canary.
- Adaptation option generated: Curated/trained candidate model and proposed traffic split, or retained incumbent.
- Path back into current capability / S3: Operator promotion writes model configuration, gated release activates it and runtime reloads the serving router.

## S5 — Policy and identity

- State: —
- Function: No distinct ultimate identity/policy arbitration established.
- Disturbance / variety regulated: Possible conflicts between deployment purposes or ultimate policy commitments.
- Decisive decision or feedback right: No evidenced identity-level decision loop.
- Decision owner: No qualifying owner established.
- Supporting / enforcement mechanisms: Pack prompts, policy artifacts, mode restrictions, tool approvals and operator releases.
- Closure path: Artifact changes configure operations; no separate issue-to-ultimate-policy decision and return path demonstrated.
- Boundary reachability: Reviewed artifact and policy control within shipped runtime.
- Why this is / is not agent-owned: Ordinary configuration and safety rules do not establish identity arbitration.
- Evidence: [README.md](https://github.com/vynci/harnesswalk/blob/74553938249f55ac0fdaba7d8b86f2b6eb68e619/README.md), [harnesswalk/control/http_ops.py](https://github.com/vynci/harnesswalk/blob/74553938249f55ac0fdaba7d8b86f2b6eb68e619/harnesswalk/control/http_ops.py), [harnesswalk/control/gateway.py](https://github.com/vynci/harnesswalk/blob/74553938249f55ac0fdaba7d8b86f2b6eb68e619/harnesswalk/control/gateway.py), [harnesswalk/ops/release.py](https://github.com/vynci/harnesswalk/blob/74553938249f55ac0fdaba7d8b86f2b6eb68e619/harnesswalk/ops/release.py), [harnesswalk/runtime.py](https://github.com/vynci/harnesswalk/blob/74553938249f55ac0fdaba7d8b86f2b6eb68e619/harnesswalk/runtime.py)
- Basis: structural
- Confidence: medium
- Caveats: Absence is bounded to the assessed deployment.

### Absence scope

- Surfaces inspected: Pack/runtime configuration, authorization and artifact release control.
- Plausible first-party paths checked: Policy editing, prompt selection, per-tool approval and rollback.
- Why no material first-party path remains: These establish current constraints and future capability selection, not a distinct ultimate-purpose conflict decision with legitimate authority and closure.

## Recursion

Sessions are separate operational instances within a shared deployment, not demonstrated self-contained viable organizations. Packs define operating content rather than independent metasystems.

## Variety and escalation

Tool feedback, guarded permissions, budget bounds, trace inspection and release gates attenuate uncertainty; prospective model candidates require explicit non-public operator promotion.

## Evidence gaps

Source inspection at the frozen commit; no independent semantic audit, live provider trial, tuning run or deployment benchmark claimed. Configured modes are assessed, not inferred production effectiveness.
