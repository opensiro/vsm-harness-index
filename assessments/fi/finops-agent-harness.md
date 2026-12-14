---
harness_id: finops-agent-harness
project_name: FinOps Agent Harness
repository: https://github.com/chenyeDestroyer/finops-agent-harness
review_ref: a8f5d62e4bd07e63eff5385f14a9d191684f0fcd
reviewed_at: 2026-12-14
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
# FinOps Agent Harness

## Review boundary

- System in focus: Shipped local FinOps investigation desk with model mode and optional Kubernetes/OpenCost monitor.
- Purpose and identity: Detect and investigate cloud-cost anomalies, deliver reviewable handoff and verify subsequent cost outcome.
- Relevant environment: Configured model endpoint, local operator, external workload owners, Kubernetes, OpenCost, local SQLite and permitted source data.
- Standard-distribution boundary: finops_main, companion_harness/finops runtime, monitor, API and web desk.
- Credited operating / distribution surfaces: execute_job, ResearchWorkers, ResearchQueue, CaseStore, Detector, documented --model/--monitor modes.
- Adjacent first-party surfaces excluded from ownership: Synthetic benchmark, comparison architectures, experimental evidence-first adapter and development policy selection; downstream workload changes made outside desk.
- First-party operating / deployment modes considered: Model investigation, deterministic/offline demo, automatic monitor enqueue, human approval and monitor recheck.
- Recursion level: One FinOps desk deployment; cases are service work items rather than separate viable departments.
- Reviewed revision: a8f5d62e4bd07e63eff5385f14a9d191684f0fcd
- Observation date: 2026-12-14
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The optional live model is configured in finops_main and injected into create_app. Background workers claim versioned SQLite cases under fenced leases. execute_job chooses tools or a final finding, persists calls before dispatch, returns actual receipts and validation feedback, and saves a verified proposal. Operator approval creates a digest-bound handoff; actual workload mutation remains external. Detector scans complete cost windows, observes deployment identity and permits, merges repeat incidents, optionally queues investigations, and checks later bills after handoff. The default audited profile and optional reconciled checks are shipped; evidence-first evaluation adapters are not a production adaptation loop. [README.md](https://github.com/chenyeDestroyer/finops-agent-harness/blob/a8f5d62e4bd07e63eff5385f14a9d191684f0fcd/README.md); [docs/operations.md](https://github.com/chenyeDestroyer/finops-agent-harness/blob/a8f5d62e4bd07e63eff5385f14a9d191684f0fcd/docs/operations.md); [finops_main.py](https://github.com/chenyeDestroyer/finops-agent-harness/blob/a8f5d62e4bd07e63eff5385f14a9d191684f0fcd/finops_main.py); [companion_harness/finops/api.py](https://github.com/chenyeDestroyer/finops-agent-harness/blob/a8f5d62e4bd07e63eff5385f14a9d191684f0fcd/companion_harness/finops/api.py); [companion_harness/finops/research_runtime.py](https://github.com/chenyeDestroyer/finops-agent-harness/blob/a8f5d62e4bd07e63eff5385f14a9d191684f0fcd/companion_harness/finops/research_runtime.py); [companion_harness/finops/research_jobs.py](https://github.com/chenyeDestroyer/finops-agent-harness/blob/a8f5d62e4bd07e63eff5385f14a9d191684f0fcd/companion_harness/finops/research_jobs.py); [companion_harness/finops/store.py](https://github.com/chenyeDestroyer/finops-agent-harness/blob/a8f5d62e4bd07e63eff5385f14a9d191684f0fcd/companion_harness/finops/store.py); [companion_harness/finops/monitor/engine.py](https://github.com/chenyeDestroyer/finops-agent-harness/blob/a8f5d62e4bd07e63eff5385f14a9d191684f0fcd/companion_harness/finops/monitor/engine.py)

## Operational model

One model-driven investigation service performs bounded case work; workers are parallel instances of the same role. The runtime validates, queues and records evidence, the human decides case handoff and external owners implement any workload changes. The monitor supplies operational sensing and follow-up, not a second discretionary organizational unit.

## S1 — Operations

- State: A
- Function: Investigate a bounded cloud-cost anomaly and produce an evidence-linked disposition proposal.
- Disturbance / variety regulated: Missing, conflicting or historical cost, deployment and approval evidence.
- Decisive decision or feedback right: Model chooses next reads/comparisons, scope within allowed limits, and final finding or evidence request.
- Decision owner: Configured investigation model.
- Supporting / enforcement mechanisms: ResearchQueue checkpoint, source tools, read pool, schema/citation/coverage checks, token and call limits.
- Closure path: execute_job binds available tools, invokes model, records pending calls, dispatches reads and returns receipts and rejection reasons in next context; verified proposal enters review.
- Boundary reachability: finops_main --model creates ChatOpenAI, create_app starts ResearchWorkers, worker invokes execute_job; monitor may enqueue new cases automatically.
- Why this is / is not agent-owned: Agent chooses investigative sequence and conclusion; runtime constrains rather than substitutes choice.
- Evidence: [finops_main.py](https://github.com/chenyeDestroyer/finops-agent-harness/blob/a8f5d62e4bd07e63eff5385f14a9d191684f0fcd/finops_main.py); [docs/operations.md](https://github.com/chenyeDestroyer/finops-agent-harness/blob/a8f5d62e4bd07e63eff5385f14a9d191684f0fcd/docs/operations.md); [companion_harness/finops/api.py](https://github.com/chenyeDestroyer/finops-agent-harness/blob/a8f5d62e4bd07e63eff5385f14a9d191684f0fcd/companion_harness/finops/api.py); [companion_harness/finops/research_runtime.py](https://github.com/chenyeDestroyer/finops-agent-harness/blob/a8f5d62e4bd07e63eff5385f14a9d191684f0fcd/companion_harness/finops/research_runtime.py); [companion_harness/finops/research_sources.py](https://github.com/chenyeDestroyer/finops-agent-harness/blob/a8f5d62e4bd07e63eff5385f14a9d191684f0fcd/companion_harness/finops/research_sources.py); [companion_harness/finops/research_jobs.py](https://github.com/chenyeDestroyer/finops-agent-harness/blob/a8f5d62e4bd07e63eff5385f14a9d191684f0fcd/companion_harness/finops/research_jobs.py); [companion_harness/finops/fieldwork.py](https://github.com/chenyeDestroyer/finops-agent-harness/blob/a8f5d62e4bd07e63eff5385f14a9d191684f0fcd/companion_harness/finops/fieldwork.py)
- Basis: structural
- Confidence: high
- Caveats: Source inspection, no live provider execution or independent secondary audit.

## S2 — Coordination

- State: —
- Function: No interference-specific coordination between independently accountable operational units established.
- Disturbance / variety regulated: Concurrent cases, duplicate investigations, bounded tool pool and repeated anomaly observations.
- Decisive decision or feedback right: None established beyond deterministic case isolation and admission.
- Decision owner: No qualifying decision owner.
- Supporting / enforcement mechanisms: Database leases and FIFO, per-case checkpoints, bounded shared read pool, duplicate incident merge.
- Closure path: Expired lease recovered; unique valid owner commits; pool serializes capacity; same workload repeats merged into existing case.
- Why this is / is not agent-owned: Parallel workers implement the same investigation service, and external read calls are not autonomous S1 units. No reciprocal regulation of distinct S1 commitments.
- Evidence: [companion_harness/finops/research_jobs.py](https://github.com/chenyeDestroyer/finops-agent-harness/blob/a8f5d62e4bd07e63eff5385f14a9d191684f0fcd/companion_harness/finops/research_jobs.py); [companion_harness/finops/research_runtime.py](https://github.com/chenyeDestroyer/finops-agent-harness/blob/a8f5d62e4bd07e63eff5385f14a9d191684f0fcd/companion_harness/finops/research_runtime.py); [companion_harness/finops/monitor/engine.py](https://github.com/chenyeDestroyer/finops-agent-harness/blob/a8f5d62e4bd07e63eff5385f14a9d191684f0fcd/companion_harness/finops/monitor/engine.py); [companion_harness/finops/api.py](https://github.com/chenyeDestroyer/finops-agent-harness/blob/a8f5d62e4bd07e63eff5385f14a9d191684f0fcd/companion_harness/finops/api.py)
- Basis: structural
- Confidence: high
- Caveats: Source inspection, no live provider execution or independent secondary audit.

### Absence scope

- Surfaces inspected: Queue take/active, worker lifecycle, parallel dispatch and monitor merge.
- Plausible first-party paths checked: Cross-case contention, handoff duplication, agent-to-agent cooperation and shared budget.
- Why no material first-party path remains: Fencing and capacity limit execution; merge concerns duplicate observations of one incident, not conflict between S1 units.

## S3 — Inside-and-now control

- State: —
- Function: No discretionary whole-harness internal-control loop established.
- Disturbance / variety regulated: Current case backlog, evidence errors, budget exhaustion and pending reviews.
- Decisive decision or feedback right: No evidenced whole-system allocation or intervention decision right.
- Decision owner: Local operator decides individual case investigation, handoff and resolution; fixed scheduler enforces limits.
- Supporting / enforcement mechanisms: Case queue, batch enqueue, approval digest, leases, bounded workers and monitor status.
- Closure path: Operator selects case or batch, sees proposal, approves a specific version; DB moves case to handed_off; fixed queue admits work.
- Why this is / is not agent-owned: Case-specific choices are meaningful but neither agent nor operator receives a shipped whole-system supervisory allocation/commitment mechanism beyond task intake and approvals. Queue visibility alone does not establish parent S3.
- Evidence: [web/finops/desk.js](https://github.com/chenyeDestroyer/finops-agent-harness/blob/a8f5d62e4bd07e63eff5385f14a9d191684f0fcd/web/finops/desk.js); [companion_harness/finops/api.py](https://github.com/chenyeDestroyer/finops-agent-harness/blob/a8f5d62e4bd07e63eff5385f14a9d191684f0fcd/companion_harness/finops/api.py); [companion_harness/finops/store.py](https://github.com/chenyeDestroyer/finops-agent-harness/blob/a8f5d62e4bd07e63eff5385f14a9d191684f0fcd/companion_harness/finops/store.py); [companion_harness/finops/research_jobs.py](https://github.com/chenyeDestroyer/finops-agent-harness/blob/a8f5d62e4bd07e63eff5385f14a9d191684f0fcd/companion_harness/finops/research_jobs.py); [companion_harness/finops/research_runtime.py](https://github.com/chenyeDestroyer/finops-agent-harness/blob/a8f5d62e4bd07e63eff5385f14a9d191684f0fcd/companion_harness/finops/research_runtime.py); [companion_harness/finops/monitor/service.py](https://github.com/chenyeDestroyer/finops-agent-harness/blob/a8f5d62e4bd07e63eff5385f14a9d191684f0fcd/companion_harness/finops/monitor/service.py)
- Basis: structural
- Confidence: high
- Caveats: Source inspection, no live provider execution or independent secondary audit.

### Absence scope

- Surfaces inspected: Queue/search UI, per-case and batch admission, research lifecycle, approval/resolve and monitor status.
- Plausible first-party paths checked: Parent current control, cross-case priority/reallocation, worker supervision, shared resource adjustment.
- Why no material first-party path remains: FIFO and startup worker count are fixed enforcement; approval and evidence edits are scoped case decisions, not an evidenced whole-system discretionary feedback loop.

## S3* — Complementary audit

- State: —
- Function: No qualifying independent audit of internal operational claims established.
- Disturbance / variety regulated: Unsupported citations, incorrect calculations and inaccurate cost-recovery claims.
- Decisive decision or feedback right: No independent organizational audit judgment established.
- Decision owner: Deterministic evidence validators and external-cost follow-up monitor; human reviews case.
- Supporting / enforcement mechanisms: Citation/coverage checks, reconciliation, approval records, fresh allocation and deployment identity checks.
- Closure path: Invalid proposal rejected back to same investigation; after handoff monitor reads fresh billing and can close on verified reduction or retain pending state.
- Why this is / is not agent-owned: Post-handoff monitor is independent of model output in its data access but verifies external workload outcome after owner action, not complementary audit of the harness's internal S1/S3 accounts. Proposal checks are routine task validation.
- Evidence: [docs/operations.md](https://github.com/chenyeDestroyer/finops-agent-harness/blob/a8f5d62e4bd07e63eff5385f14a9d191684f0fcd/docs/operations.md); [companion_harness/finops/research_runtime.py](https://github.com/chenyeDestroyer/finops-agent-harness/blob/a8f5d62e4bd07e63eff5385f14a9d191684f0fcd/companion_harness/finops/research_runtime.py); [companion_harness/finops/research_checks.py](https://github.com/chenyeDestroyer/finops-agent-harness/blob/a8f5d62e4bd07e63eff5385f14a9d191684f0fcd/companion_harness/finops/research_checks.py); [companion_harness/finops/research_reconcile.py](https://github.com/chenyeDestroyer/finops-agent-harness/blob/a8f5d62e4bd07e63eff5385f14a9d191684f0fcd/companion_harness/finops/research_reconcile.py); [companion_harness/finops/monitor/engine.py](https://github.com/chenyeDestroyer/finops-agent-harness/blob/a8f5d62e4bd07e63eff5385f14a9d191684f0fcd/companion_harness/finops/monitor/engine.py); [companion_harness/finops/store.py](https://github.com/chenyeDestroyer/finops-agent-harness/blob/a8f5d62e4bd07e63eff5385f14a9d191684f0fcd/companion_harness/finops/store.py)
- Basis: structural
- Confidence: high
- Caveats: Source inspection, no live provider execution or independent secondary audit.

### Absence scope

- Surfaces inspected: Submission validation, numeric reconciliation, human review and monitor post-handoff _check.
- Plausible first-party paths checked: Independent verification of operation, evidence recomputation, post-handoff external outcome and return to current case state.
- Why no material first-party path remains: Checks concern correctness of case product and external cost resolution; no internal complementary audit actor/right with return to organizational regulation.

## S4 — Outside-and-then intelligence

- State: —
- Function: No prospective adaptation of harness capability established.
- Disturbance / variety regulated: Changing deployment conditions, cost patterns, prior cases and performance of investigation policies.
- Decisive decision or feedback right: No evidenced prospective capability adaptation decision right.
- Decision owner: Case agent selects evidence; developer/operator selects shipped profile at startup.
- Supporting / enforcement mechanisms: Historical case search, monitor watch, profile-specific guides and experimental evaluations.
- Closure path: Historical summaries feed current case; monitor detects new events; evaluation-only policies do not update production capability.
- Why this is / is not agent-owned: External sensing is tied to current cases and future billing verification, not selection and implementation of alternative future harness capabilities.
- Evidence: [README.md](https://github.com/chenyeDestroyer/finops-agent-harness/blob/a8f5d62e4bd07e63eff5385f14a9d191684f0fcd/README.md); [docs/operations.md](https://github.com/chenyeDestroyer/finops-agent-harness/blob/a8f5d62e4bd07e63eff5385f14a9d191684f0fcd/docs/operations.md); [finops_main.py](https://github.com/chenyeDestroyer/finops-agent-harness/blob/a8f5d62e4bd07e63eff5385f14a9d191684f0fcd/finops_main.py); [companion_harness/finops/research_runtime.py](https://github.com/chenyeDestroyer/finops-agent-harness/blob/a8f5d62e4bd07e63eff5385f14a9d191684f0fcd/companion_harness/finops/research_runtime.py); [companion_harness/finops/research_memory.py](https://github.com/chenyeDestroyer/finops-agent-harness/blob/a8f5d62e4bd07e63eff5385f14a9d191684f0fcd/companion_harness/finops/research_memory.py); [companion_harness/finops/monitor/engine.py](https://github.com/chenyeDestroyer/finops-agent-harness/blob/a8f5d62e4bd07e63eff5385f14a9d191684f0fcd/companion_harness/finops/monitor/engine.py)
- Basis: structural
- Confidence: high
- Caveats: Source inspection, no live provider execution or independent secondary audit.

### Absence scope

- Surfaces inspected: Monitor, historical case search, startup profile selection, documented experimental evidence-first adapter.
- Plausible first-party paths checked: Future capability options, learning from prior cases, changes in cost environment and developer evaluation.
- Why no material first-party path remains: No operational prospective options/decision/return path into current capability; experiment results and fixed launch configuration are adjacent.

## S5 — Policy and identity

- State: —
- Function: No identity/ultimate-policy decision loop established.
- Disturbance / variety regulated: Permits, approved evidence scope and model access policy.
- Decisive decision or feedback right: None beyond predetermined configuration and case review.
- Decision owner: Operator configures permitted workload/cluster and approves cases; runtime enforces.
- Supporting / enforcement mechanisms: LocalOnlyMiddleware, launch flags, permit JSON, frozen task scope, read-only tools, digest checks.
- Closure path: Config constrains subsequent detection and investigation; case approval produces handoff, external owner performs change.
- Why this is / is not agent-owned: A temporary replica permit concerns workload authorization, not harness identity or ultimate policy; no first-party identity-level matter/decision/return loop.
- Evidence: [docs/operations.md](https://github.com/chenyeDestroyer/finops-agent-harness/blob/a8f5d62e4bd07e63eff5385f14a9d191684f0fcd/docs/operations.md); [finops_main.py](https://github.com/chenyeDestroyer/finops-agent-harness/blob/a8f5d62e4bd07e63eff5385f14a9d191684f0fcd/finops_main.py); [companion_harness/finops/api.py](https://github.com/chenyeDestroyer/finops-agent-harness/blob/a8f5d62e4bd07e63eff5385f14a9d191684f0fcd/companion_harness/finops/api.py); [companion_harness/finops/research_memory.py](https://github.com/chenyeDestroyer/finops-agent-harness/blob/a8f5d62e4bd07e63eff5385f14a9d191684f0fcd/companion_harness/finops/research_memory.py); [companion_harness/finops/research_runtime.py](https://github.com/chenyeDestroyer/finops-agent-harness/blob/a8f5d62e4bd07e63eff5385f14a9d191684f0fcd/companion_harness/finops/research_runtime.py); [companion_harness/finops/monitor/engine.py](https://github.com/chenyeDestroyer/finops-agent-harness/blob/a8f5d62e4bd07e63eff5385f14a9d191684f0fcd/companion_harness/finops/monitor/engine.py); [companion_harness/finops/store.py](https://github.com/chenyeDestroyer/finops-agent-harness/blob/a8f5d62e4bd07e63eff5385f14a9d191684f0fcd/companion_harness/finops/store.py)
- Basis: structural
- Confidence: high
- Caveats: Source inspection, no live provider execution or independent secondary audit.

### Absence scope

- Surfaces inspected: Launch configuration, permits, operator review, guide, tool scope and external change boundary.
- Plausible first-party paths checked: Policy conflict, parent ultimate authority and controlled identity revision.
- Why no material first-party path remains: Static constraints and operational permissions do not supply a closed ultimate-policy governance path.

## Recursion

One service deployment; independent Kubernetes workloads belong to its environment. No nested viable harness ownership established.

## Variety and escalation

Case-specific source scope, call budgets, validation rejection, leases and evidence requests attenuate variety. Failures return to model or operator; unresolved external cost keeps the case open. These mechanisms do not alone establish metasystem ownership.

## Evidence gaps

Pinned source review only. No live model or cluster run, external owner action or independent secondary audit observed. Upstream license not verified; no upstream code redistributed. Negative claims bounded to shipped modes.
