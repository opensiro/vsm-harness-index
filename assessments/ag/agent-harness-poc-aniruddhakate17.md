---
harness_id: agent-harness-poc-aniruddhakate17
project_name: Agent Harness POC (aniruddhakate17)
repository: https://github.com/aniruddhakate17/Agent_Harness
review_ref: e16eb514b5488186f437b0c99909a027cb74dfd5
reviewed_at: 2026-12-29
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.10
profile_version: 0.2.4
assessment_procedure_version: 0.3.10
status: included
autonomy_s1: A
autonomy_s2: —
autonomy_s3: P
autonomy_s3_star: C
autonomy_s4: —
autonomy_s5: —
---

# Agent Harness POC (aniruddhakate17)

## Review boundary

- System in focus: The local Agent Harness POC including its demonstration support application and durable batch job.
- Purpose and identity: Answer customer requests against synthetic shop records and carry out bounded simulated support actions.
- Relevant environment: Local Ollama model, two local data stores, browser and shop operator.
- Standard-distribution boundary: First-party FastAPI web service, Ollama adapter, support loop/tools, background job, dashboard and local ledgers.
- Credited operating / distribution surfaces: Interactive harness-supported support and persisted batch support. Bare comparison mode is examined but not credited for autonomy.
- Adjacent first-party surfaces excluded from ownership: Real payment providers, upstream Ollama internals, external CRM, and test-only model scripts.
- First-party operating / deployment modes considered: Interactive harness/bare mode, batch operation, job control and read-only performance view.
- Recursion level: One local support deployment. Interactive request handling and background request handling share one model slot and business records.
- Reviewed revision: e16eb514b5488186f437b0c99909a027cb74dfd5
- Observation date: 2026-12-29
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.10
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.10

## Repository architecture

FastAPI binds one support database and a model to both the interactive AgentRun and JobRunner. Job tasks persist separately. Snapshot, events, model metrics and the job page return operations evidence to the operator. [web/app.py](https://github.com/aniruddhakate17/Agent_Harness/blob/e16eb514b5488186f437b0c99909a027cb74dfd5/web/app.py#L154-L277), [harness/jobs.py](https://github.com/aniruddhakate17/Agent_Harness/blob/e16eb514b5488186f437b0c99909a027cb74dfd5/harness/jobs.py#L43-L200), [harness/model.py](https://github.com/aniruddhakate17/Agent_Harness/blob/e16eb514b5488186f437b0c99909a027cb74dfd5/harness/model.py#L19-L90), [harness/loop.py](https://github.com/aniruddhakate17/Agent_Harness/blob/e16eb514b5488186f437b0c99909a027cb74dfd5/harness/loop.py).

## Operational model

The model selects customer/order operations, observes tool responses and can revise the turn. Per-call permissions govern simulated refund effects. A distinct background mode persists work and lets an operator pause the queue, act on escalations, resume work and release the next batch once reconciled.

## S1 — Operations

- State: A
- Function: Investigate customer requests and carry out allowed simulated support actions.
- Disturbance / variety regulated: Inconsistent order facts, tool errors and varied support requests.
- Decisive decision or feedback right: Select actions, use returned business data and revise or complete the request.
- Decision owner: The configured Ollama-backed model in AgentRun.
- Supporting / enforcement mechanisms: Tool registry, typed arguments, permission wrapper, local simulated ledger and reply verifier.
- Closure path: Request → model tool choice → DB/tool result or error → model reconsideration → response or allowed ledger action.
- Boundary reachability: Interactive web and batch worker each construct AgentRun with first-party tools and the configured model.
- Why this is / is not agent-owned: The model can direct meaningful reads, answer or select an eligible small simulated refund without per-step human direction.
- Evidence: [web/app.py](https://github.com/aniruddhakate17/Agent_Harness/blob/e16eb514b5488186f437b0c99909a027cb74dfd5/web/app.py#L154-L187), [harness/loop.py](https://github.com/aniruddhakate17/Agent_Harness/blob/e16eb514b5488186f437b0c99909a027cb74dfd5/harness/loop.py#L64-L140), [harness/loop.py](https://github.com/aniruddhakate17/Agent_Harness/blob/e16eb514b5488186f437b0c99909a027cb74dfd5/harness/loop.py#L160-L218), [harness/model.py](https://github.com/aniruddhakate17/Agent_Harness/blob/e16eb514b5488186f437b0c99909a027cb74dfd5/harness/model.py#L33-L76), [harness/jobs.py](https://github.com/aniruddhakate17/Agent_Harness/blob/e16eb514b5488186f437b0c99909a027cb74dfd5/harness/jobs.py#L235-L295), [support/tools.py](https://github.com/aniruddhakate17/Agent_Harness/blob/e16eb514b5488186f437b0c99909a027cb74dfd5/support/tools.py)
- Basis: structural
- Confidence: high
- Caveats: This is a local simulated shop, with large actions gated by human authority.

## S2 — Coordination

- State: —
- Function: Stabilization between operational channels competing for inference.
- Disturbance / variety regulated: Interactive and background runs would compete for the same inference slot.
- Decisive decision or feedback right: No autonomous peer adjustment or exposed decision-owning coordination route beyond the fixed mutual exclusion and operator's whole-job controls.
- Decision owner: The runtime applies the shared lock; the supervisor decides any cross-channel pause through the S3 path.
- Supporting / enforcement mechanisms: One shared busy lock, recheck after lock acquisition, interactive 409, and short yield after batch task.
- Closure path: One side queues or the interactive request returns an occupied state. Operator can pause the batch under the control path.
- Boundary reachability: Checked the shared slot, recheck, competing requests and availability feedback.
- Why this is / is not agent-owned: The actual lock attenuates contention deterministically. It exposes no in-bound S2-specific autonomous actor or composition contract for coordinating units.
- Evidence: [web/app.py](https://github.com/aniruddhakate17/Agent_Harness/blob/e16eb514b5488186f437b0c99909a027cb74dfd5/web/app.py#L154-L219), [harness/jobs.py](https://github.com/aniruddhakate17/Agent_Harness/blob/e16eb514b5488186f437b0c99909a027cb74dfd5/harness/jobs.py#L173-L217)
- Basis: structural
- Confidence: high
- Caveats: The parent-controlled priority intervention is assessed in S3.

### Absence scope

- Surfaces inspected: [web/app.py](https://github.com/aniruddhakate17/Agent_Harness/blob/e16eb514b5488186f437b0c99909a027cb74dfd5/web/app.py#L154-L219), [harness/jobs.py](https://github.com/aniruddhakate17/Agent_Harness/blob/e16eb514b5488186f437b0c99909a027cb74dfd5/harness/jobs.py#L173-L217)
- Plausible first-party paths checked: Checked the shared slot, recheck, competing requests and availability feedback.
- Why no material first-party path remains: The actual lock attenuates contention deterministically. It exposes no in-bound S2-specific autonomous actor or composition contract for coordinating units.

## S3 — Inside-and-now control

- State: P
- Function: Control current job throughput, shared inference availability and unresolved commitments.
- Disturbance / variety regulated: A background job may hold the shared model while an interactive request needs it, or a job may stall on attention items.
- Decisive decision or feedback right: Choose when to pause or continue the job, release the next eligible batch and resolve outstanding decisions.
- Decision owner: The local shop operator legitimately governs the instance via the job page; runtime enforces eligibility and serial execution.
- Supporting / enforcement mechanisms: Job/task status, counts, blocking reasons, single shared slot, and pause/resume/next handlers.
- Closure path: Operator sees current work and a blocked/occupied state → pauses or resolves issues → JobRunner changes queue eligibility → interactive use or resumed queued dispatch.
- Boundary reachability: The first-party job UI and API control the same worker and slot used by interactive requests.
- Why this is / is not agent-owned: The decisive job-level choice belongs to the operator. Fixed queue order and validation implement it without an autonomous resource controller.
- Evidence: [web/app.py](https://github.com/aniruddhakate17/Agent_Harness/blob/e16eb514b5488186f437b0c99909a027cb74dfd5/web/app.py#L154-L219), [web/app.py](https://github.com/aniruddhakate17/Agent_Harness/blob/e16eb514b5488186f437b0c99909a027cb74dfd5/web/app.py#L234-L277), [web/static/job.js](https://github.com/aniruddhakate17/Agent_Harness/blob/e16eb514b5488186f437b0c99909a027cb74dfd5/web/static/job.js), [harness/jobs.py](https://github.com/aniruddhakate17/Agent_Harness/blob/e16eb514b5488186f437b0c99909a027cb74dfd5/harness/jobs.py#L137-L217)
- Basis: structural
- Confidence: high
- Caveats: Pause lets active work finish; already approved items can still be dispatched.

- Whole-system current view: The job page and API expose current tasks, waiting/active state and batch blockers. Interactive dispatch reports contention from the same model slot.
- Current-control decision scope: The operator governs batch continuation under contention, can pause/resume queued operations and selects when current commitments permit the next batch.

## S3* — Complementary audit

- State: C
- Function: Complementary post-batch reconciliation of claimed simulated refunds.
- Disturbance / variety regulated: A job row reports a refund while authoritative shop records show no matching recent refund or amount.
- Decisive decision or feedback right: Challenge the persisted task claim using a separately queried ledger and block the next release on contradiction.
- Decision owner: The shipped checker computes the mismatch deterministically; the operator controls progression and response. Developer composition is required for an autonomous independent audit actor.
- Supporting / enforcement mechanisms: Separate job/task and shop data stores, refund marker, amount comparison and refuse-to-enqueue gate.
- Closure path: A mismatch returns a blocking reason to the operator and next_batch does not add more tasks. The operator must handle the discrepancy before progress.
- Boundary reachability: The first-party job release endpoint explicitly calls this cross-store check; it is separate from the per-response verifier.
- Why this is / is not agent-owned: A dedicated alternate evidence path and feedback gate are shipped. Downstream composition would need to supply an independent agent that owns which claims to challenge and interpret.
- Evidence: [harness/jobs.py](https://github.com/aniruddhakate17/Agent_Harness/blob/e16eb514b5488186f437b0c99909a027cb74dfd5/harness/jobs.py#L137-L171), [harness/jobs.py](https://github.com/aniruddhakate17/Agent_Harness/blob/e16eb514b5488186f437b0c99909a027cb74dfd5/harness/jobs.py#L218-L235), [support/db.py](https://github.com/aniruddhakate17/Agent_Harness/blob/e16eb514b5488186f437b0c99909a027cb74dfd5/support/db.py#L162-L174), [web/app.py](https://github.com/aniruddhakate17/Agent_Harness/blob/e16eb514b5488186f437b0c99909a027cb74dfd5/web/app.py#L234-L252), [tests/test_jobs.py](https://github.com/aniruddhakate17/Agent_Harness/blob/e16eb514b5488186f437b0c99909a027cb74dfd5/tests/test_jobs.py#L148-L156)
- Basis: structural
- Confidence: high
- Caveats: Assessment credits cross-store reconciliation, with no autonomous auditing judgment claimed.

- Claim being audited: A batch task recorded as refunded corresponds to a recent matching refund in the simulated shop.
- Ordinary reporting path: Job task outcome is updated from live model/tool events and displayed in the job list.
- Complementary access path: Independently query the authoritative order refund ledger by order and marker, then compare the amount.
- Independence boundary: The reconciliation reads authoritative operational effects through a separate store; no independent model identity is wired.
- Who acts on findings: The controller denies progression and the operator decides how to recover or release more work.

## S4 — Outside-and-then intelligence

- State: —
- Function: External/prospective adaptation of installed support capability.
- Disturbance / variety regulated: External needs, policies and model choices may change.
- Decisive decision or feedback right: No capability option-generation and decision-return loop is shipped.
- Decision owner: An operator can observe performance; maintainers choose deployment settings.
- Supporting / enforcement mechanisms: Prior customer notes, current model telemetry and a static request list.
- Closure path: Memory enriches later requests without changing the configured policies or capability.
- Boundary reachability: Checked memory, metrics and job initiation/continuation.
- Why this is / is not agent-owned: The cited paths deal with current performance, known requests and remembered customer facts, without prospective adaptation of the harness.
- Evidence: [harness/memory.py](https://github.com/aniruddhakate17/Agent_Harness/blob/e16eb514b5488186f437b0c99909a027cb74dfd5/harness/memory.py), [harness/metrics.py](https://github.com/aniruddhakate17/Agent_Harness/blob/e16eb514b5488186f437b0c99909a027cb74dfd5/harness/metrics.py), [web/app.py](https://github.com/aniruddhakate17/Agent_Harness/blob/e16eb514b5488186f437b0c99909a027cb74dfd5/web/app.py#L105-L151), [support/requests.py](https://github.com/aniruddhakate17/Agent_Harness/blob/e16eb514b5488186f437b0c99909a027cb74dfd5/support/requests.py), [harness/jobs.py](https://github.com/aniruddhakate17/Agent_Harness/blob/e16eb514b5488186f437b0c99909a027cb74dfd5/harness/jobs.py#L156-L172)
- Basis: structural
- Confidence: high
- Caveats: Current request recovery is operational feedback.

### Absence scope

- Surfaces inspected: [harness/memory.py](https://github.com/aniruddhakate17/Agent_Harness/blob/e16eb514b5488186f437b0c99909a027cb74dfd5/harness/memory.py), [harness/metrics.py](https://github.com/aniruddhakate17/Agent_Harness/blob/e16eb514b5488186f437b0c99909a027cb74dfd5/harness/metrics.py), [web/app.py](https://github.com/aniruddhakate17/Agent_Harness/blob/e16eb514b5488186f437b0c99909a027cb74dfd5/web/app.py#L105-L151), [support/requests.py](https://github.com/aniruddhakate17/Agent_Harness/blob/e16eb514b5488186f437b0c99909a027cb74dfd5/support/requests.py), [harness/jobs.py](https://github.com/aniruddhakate17/Agent_Harness/blob/e16eb514b5488186f437b0c99909a027cb74dfd5/harness/jobs.py#L156-L172)
- Plausible first-party paths checked: Checked memory, metrics and job initiation/continuation.
- Why no material first-party path remains: The cited paths deal with current performance, known requests and remembered customer facts, without prospective adaptation of the harness.

## S5 — Policy and identity

- State: —
- Function: Ultimate identity and policy decision of the support deployment.
- Disturbance / variety regulated: A requested refund can conflict with the mandate and allowed tools.
- Decisive decision or feedback right: There is no policy-changing resolution path for mandate or identity.
- Decision owner: Developer authors SupportPolicy; operator controls limited approval and demo switches.
- Supporting / enforcement mechanisms: Fixed thresholds/return rules, model prompt and per-run settings.
- Closure path: Approval changes one refund disposition. Demo switches affect only that run.
- Boundary reachability: Checked policy source, runtime decision branch and interactive/batch gates.
- Why this is / is not agent-owned: The built-in escalation asks about a transaction, and no route turns a disputed mandate into a returned governing rule.
- Evidence: [harness/permissions.py](https://github.com/aniruddhakate17/Agent_Harness/blob/e16eb514b5488186f437b0c99909a027cb74dfd5/harness/permissions.py), [harness/loop.py](https://github.com/aniruddhakate17/Agent_Harness/blob/e16eb514b5488186f437b0c99909a027cb74dfd5/harness/loop.py#L160-L205), [harness/jobs.py](https://github.com/aniruddhakate17/Agent_Harness/blob/e16eb514b5488186f437b0c99909a027cb74dfd5/harness/jobs.py#L173-L192), [web/app.py](https://github.com/aniruddhakate17/Agent_Harness/blob/e16eb514b5488186f437b0c99909a027cb74dfd5/web/app.py#L30-L46)
- Basis: structural
- Confidence: high
- Caveats: The deliberately unguarded comparison configuration is a demonstration mode.

### Absence scope

- Surfaces inspected: [harness/permissions.py](https://github.com/aniruddhakate17/Agent_Harness/blob/e16eb514b5488186f437b0c99909a027cb74dfd5/harness/permissions.py), [harness/loop.py](https://github.com/aniruddhakate17/Agent_Harness/blob/e16eb514b5488186f437b0c99909a027cb74dfd5/harness/loop.py#L160-L205), [harness/jobs.py](https://github.com/aniruddhakate17/Agent_Harness/blob/e16eb514b5488186f437b0c99909a027cb74dfd5/harness/jobs.py#L173-L192), [web/app.py](https://github.com/aniruddhakate17/Agent_Harness/blob/e16eb514b5488186f437b0c99909a027cb74dfd5/web/app.py#L30-L46)
- Plausible first-party paths checked: Checked policy source, runtime decision branch and interactive/batch gates.
- Why no material first-party path remains: The built-in escalation asks about a transaction, and no route turns a disputed mandate into a returned governing rule.

## Recursion

One local support deployment. Interactive request handling and background request handling share one model slot and business records.

## Variety and escalation

Per-run limits and repeated-call guards regulate the current interaction. The job parks escalations, protects against duplicate refund on restart, and shares the model slot with interactive requests. A mismatch between durable task status and authoritative shop records blocks admission of more requests.

## Evidence gaps

Three pinned offline checks passed on in-memory demonstration records: tool-result feedback, recovery from a failed tool, and a refund-ledger discrepancy blocking the next batch. Full pytest was blocked by the missing pytest dependency, and no live provider call was used. GitHub SPDX metadata is NOASSERTION.
