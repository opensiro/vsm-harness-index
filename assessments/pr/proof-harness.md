---
harness_id: proof-harness
project_name: Proof Harness
repository: https://github.com/dionyziuz/proof_harness
review_ref: ccd9ac4998666303aac7a293df471be0332404ae
reviewed_at: 2026-12-02
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: —
autonomy_s3: P
autonomy_s3_star: A
autonomy_s4: A
autonomy_s5: —
---

# Proof Harness

## Review boundary

- System in focus: One mathematical reasoning installation including shipped CLI, optional hosted proof queue and post-evaluation remediation mode.
- Purpose and identity: Produce mathematical answers and proof candidates under computational checks.
- Relevant environment: Mathematical tasks, external model provider, Python/Lean tools, TurboVec, benchmarks and local operator.
- Standard-distribution boundary: Solver, prover, audit, remediation, memory and optional web portal; model provider is dependency.
- Credited operating / distribution surfaces: core_engine CLI/runtime, remediation and web queue.
- Adjacent first-party surfaces excluded from ownership: Historical evaluation outputs, experiment scripts, papers, tests as actors and upstream governance.
- First-party operating / deployment modes considered: CLI solving/proving, explicit remediation, hosted queue with administrator priority control.
- Recursion level: One installation with separate problem sessions.
- Reviewed revision: ccd9ac4998666303aac7a293df471be0332404ae
- Observation date: 2026-12-02
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The CLI exposes proving, solving, falsification, discovery and remediation. Model-generated code executes in persistent kernels; candidate proofs receive separate adversarial audits. Hosted workers instantiate provers per queued job; remediation can persist heuristics or patch the engine. [core_engine/cli.py:622–717](https://github.com/dionyziuz/proof_harness/blob/ccd9ac4998666303aac7a293df471be0332404ae/core_engine/cli.py#L622-L717); [web/queue_manager.py:53–165](https://github.com/dionyziuz/proof_harness/blob/ccd9ac4998666303aac7a293df471be0332404ae/web/queue_manager.py#L53-L165).

## Operational model

S1 units are mathematical problem sessions. Models choose approaches and experiments. Kernel limits and queue enforcement support, rather than own, discretionary decisions. Cognitive roles within one proof are not automatically distinct S1 units.

## S1 — Operations

- State: A
- Function: Solve mathematical problems and construct proof candidates.
- Disturbance / variety regulated: Uncertain search, failed computations and candidate defects.
- Decisive decision or feedback right: Choose mathematical reasoning, generated code and subsequent repair.
- Decision owner: Runtime model-driven solver/prover.
- Supporting / enforcement mechanisms: Kernel, turn limits, messages and candidate extraction.
- Closure path: Model proposes code; kernel executes; result/error returns to model; answer is emitted.
- Boundary reachability: Shipped solve/prove command invokes the loop.
- Why this is / is not agent-owned: Removing the model leaves machinery but no discretionary mathematical search.
- Evidence: [core_engine/cli.py:108–155](https://github.com/dionyziuz/proof_harness/blob/ccd9ac4998666303aac7a293df471be0332404ae/core_engine/cli.py#L108-L155); [core_engine/solver.py:1255–1340](https://github.com/dionyziuz/proof_harness/blob/ccd9ac4998666303aac7a293df471be0332404ae/core_engine/solver.py#L1255-L1340).
- Basis: structural
- Confidence: High
- Caveats: No live model run.

## S2 — Coordination

- State: —
- Function: No material inter-S1 coordination decision path.
- Disturbance / variety regulated: Potential contention for shared model compute.
- Decisive decision or feedback right: No qualifying inter-session discretionary coordination right.
- Decision owner: None established for S2.
- Supporting / enforcement mechanisms: Fixed queue, worker cap, separate kernels.
- Closure path: Dispatch obeys limits; no S2-specific actor feedback established.
- Why this is / is not agent-owned: Fixed allocation survives removal of model; proof/referee stages concern one S1 outcome.
- Evidence: [web/queue_manager.py:53–98](https://github.com/dionyziuz/proof_harness/blob/ccd9ac4998666303aac7a293df471be0332404ae/web/queue_manager.py#L53-L98); [web/database.py:253–272](https://github.com/dionyziuz/proof_harness/blob/ccd9ac4998666303aac7a293df471be0332404ae/web/database.py#L253-L272); [core_engine/prover.py:1290–1350](https://github.com/dionyziuz/proof_harness/blob/ccd9ac4998666303aac7a293df471be0332404ae/core_engine/prover.py#L1290-L1350).
- Basis: structural
- Confidence: Medium
- Caveats: Bounded to shipped modes.

### Absence scope

- Surfaces inspected: CLI, web queue/database, prover/auditor and shared memory.
- Plausible first-party paths checked: Cross-job contention, role partitioning, heuristic retrieval.
- Why no material first-party path remains: Fixed dispatch enforces operator policy; intra-proof sequencing and memory retrieval are not inter-S1 interference-specific discretionary paths.

## S3 — Inside-and-now control

- State: P
- Function: Regulate present shared compute commitments between web proof work and operator benchmark work.
- Disturbance / variety regulated: Competing work for limited worker capacity.
- Decisive decision or feedback right: Hold/release web queue for operator computation.
- Decision owner: Authenticated deployment administrator as legitimate parent.
- Supporting / enforcement mechanisms: Admin endpoints, persistent lock, worker cap and queue metrics.
- Closure path: Admin sees aggregate jobs/worker state, sets lock, worker stops new dispatch and resumes on release.
- Boundary reachability: First-party web server exposes settings/lock and queue worker.
- Why this is / is not agent-owned: Admin decides; model proof scores trigger fixed overtime but not overall resource discretion.
- Evidence: [web/server.py:146–205](https://github.com/dionyziuz/proof_harness/blob/ccd9ac4998666303aac7a293df471be0332404ae/web/server.py#L146-L205); [web/server.py:291–308](https://github.com/dionyziuz/proof_harness/blob/ccd9ac4998666303aac7a293df471be0332404ae/web/server.py#L291-L308); [web/queue_manager.py:53–98](https://github.com/dionyziuz/proof_harness/blob/ccd9ac4998666303aac7a293df471be0332404ae/web/queue_manager.py#L53-L98); [web/database.py:135–145](https://github.com/dionyziuz/proof_harness/blob/ccd9ac4998666303aac7a293df471be0332404ae/web/database.py#L135-L145); [web/database.py:273–290](https://github.com/dionyziuz/proof_harness/blob/ccd9ac4998666303aac7a293df471be0332404ae/web/database.py#L273-L290); [core_engine/prover.py:1374–1403](https://github.com/dionyziuz/proof_harness/blob/ccd9ac4998666303aac7a293df471be0332404ae/core_engine/prover.py#L1374-L1403).
- Basis: structural
- Confidence: High
- Caveats: Hold prevents new dispatch, not immediate preemption; no autonomous S3 owner shown.
- Whole-system current view: Admin job listing and aggregate queue metrics.
- Current-control decision scope: Installation-wide admission/dispatch hold and release for shared capacity.

## S3* — Complementary audit

- State: A
- Function: Independently challenge proof claims beyond solver's own computation/reporting.
- Disturbance / variety regulated: Unsound claims, false witnesses and unjustified restrictions surviving ordinary solving.
- Decisive decision or feedback right: Generate falsification tests and issue referee verdict/defect findings.
- Decision owner: Dedicated model auditor calls with their own prompts and ephemeral AuditorKernel.
- Supporting / enforcement mechanisms: Isolated kernel, verdict parser, candidate pool and acceptance/revision gates.
- Closure path: Counterexamples and referee results affect candidate ranking, acceptance or later repair; prior defects are reconsidered.
- Boundary reachability: MathProver invokes _audit_proof_draft in its shipped proof loop.
- Why this is / is not agent-owned: Model chooses concrete tests and mathematical judgments rather than merely parsing a fixed result.
- Evidence: [core_engine/prover_auditor.py:82–150](https://github.com/dionyziuz/proof_harness/blob/ccd9ac4998666303aac7a293df471be0332404ae/core_engine/prover_auditor.py#L82-L150); [core_engine/prover_auditor.py:186–355](https://github.com/dionyziuz/proof_harness/blob/ccd9ac4998666303aac7a293df471be0332404ae/core_engine/prover_auditor.py#L186-L355); [core_engine/prover_kernel.py:281–303](https://github.com/dionyziuz/proof_harness/blob/ccd9ac4998666303aac7a293df471be0332404ae/core_engine/prover_kernel.py#L281-L303); [core_engine/prover.py:1290–1374](https://github.com/dionyziuz/proof_harness/blob/ccd9ac4998666303aac7a293df471be0332404ae/core_engine/prover.py#L1290-L1374).
- Basis: structural
- Confidence: High
- Caveats: Same model provider may be used; independence is contextual and execution-state separation, not independent institution or soundness guarantee. Abstract/no-test paths have less complementary access.
- Claim being audited: Solver candidate proof and concrete mathematical witnesses.
- Ordinary reporting path: Solver-generated reasoning, kernel outputs and proof draft.
- Complementary access path: Fresh auditor-generated executable counterexample search against task and draft in separate kernel plus fresh referee context.
- Independence boundary: Auditor does not inherit solver kernel variables or conversation; it can reject against primary mathematical checks.
- Who acts on findings: Prover runtime and subsequent model turns.

## S4 — Outside-and-then intelligence

- State: A
- Function: Adapt future solving capability in response to externally supplied benchmark failures.
- Disturbance / variety regulated: Unseen problem classes and recurrent harness failures exposed by benchmark ground truth.
- Decisive decision or feedback right: Diagnose failure, select remediation tier and formulate reusable heuristic or bounded engine patch.
- Decision owner: Remediation model; validation, persistence and rollback are deterministic support.
- Supporting / enforcement mechanisms: Remediation CLI, heuristic validation, bounded patch scope, AST check, regression suite and rollback.
- Closure path: Model diagnosis produces a heuristic persisted to memory or tested source patch; subsequent solving retrieves heuristics or runs changed engine.
- Boundary reachability: Shipped remediate CLI auto-applies unless disabled; not merely a historical benchmark script.
- Why this is / is not agent-owned: Removing model removes diagnosis and discretionary adaptation content; gates only constrain/validate.
- Evidence: [core_engine/cli.py:517–538](https://github.com/dionyziuz/proof_harness/blob/ccd9ac4998666303aac7a293df471be0332404ae/core_engine/cli.py#L517-L538); [core_engine/remediation.py:398–480](https://github.com/dionyziuz/proof_harness/blob/ccd9ac4998666303aac7a293df471be0332404ae/core_engine/remediation.py#L398-L480); [core_engine/remediation.py:577–742](https://github.com/dionyziuz/proof_harness/blob/ccd9ac4998666303aac7a293df471be0332404ae/core_engine/remediation.py#L577-L742); [core_engine/remediation.py:744–825](https://github.com/dionyziuz/proof_harness/blob/ccd9ac4998666303aac7a293df471be0332404ae/core_engine/remediation.py#L744-L825); [core_engine/prover.py:670–710](https://github.com/dionyziuz/proof_harness/blob/ccd9ac4998666303aac7a293df471be0332404ae/core_engine/prover.py#L670-L710).
- Basis: structural
- Confidence: Medium
- Caveats: Operator initiates remediation; complex patches are parked and tier-2 suggestions are not installed automatically. No independent parent adaptation return loop established. No live remediation run performed.
- External distinction: Benchmark failure telemetry against externally supplied mathematical tasks/expected results.
- Future / prospective distinction: Recurrent classes of future failures, not only current-answer repair.
- Adaptation option generated: Reusable procedural heuristic or bounded engine fix.
- Path back into current capability / S3: Persisted retrieval and installed source replacement with regression gate; later runs consume updated capability under existing operator control.

## S5 — Policy and identity

- State: —
- Function: No material first-party ultimate-policy/identity loop established.
- Disturbance / variety regulated: Potential changes in mission and ultimate policy boundaries.
- Decisive decision or feedback right: No identity-level discretionary adjudication established.
- Decision owner: None established for S5.
- Supporting / enforcement mechanisms: Fixed prompts, security/iteration rules, admin access and bounded remediation.
- Closure path: No identity matter routed to ultimate authority and returned to subsequent operation.
- Why this is / is not agent-owned: Remediation adapts bounded capability; invitations and queue priority are not identity adjudication.
- Evidence: [core_engine/remediation.py:398–480](https://github.com/dionyziuz/proof_harness/blob/ccd9ac4998666303aac7a293df471be0332404ae/core_engine/remediation.py#L398-L480); [core_engine/remediation.py:577–742](https://github.com/dionyziuz/proof_harness/blob/ccd9ac4998666303aac7a293df471be0332404ae/core_engine/remediation.py#L577-L742); [web/server.py:291–331](https://github.com/dionyziuz/proof_harness/blob/ccd9ac4998666303aac7a293df471be0332404ae/web/server.py#L291-L331).
- Basis: structural
- Confidence: Medium
- Caveats: Upstream maintainer governance is outside installation boundary.

### Absence scope

- Surfaces inspected: CLI remediation, diagnosis/policy rubric, code patch gates, web administrator settings and invitations.
- Plausible first-party paths checked: Tier-2 invariant proposals, bounded engine edits, operator lock and authentication.
- Why no material first-party path remains: Tier-2 disposition is a recommendation, not an ultimate-policy return mechanism; engine patches are capability changes; admin lock/access regulate present work rather than identity. Generic source editing does not establish a shipped S5 loop.

## Recursion

Individual proof sessions and cognitive stages are not shown to form recursively viable systems.

## Variety and escalation

Kernel constraints, candidate ranking, independent audit, turn ceilings and memory reduce mathematical search variety. Operator hold/release regulates compute commitments; complex remediation is parked, not assumed a complete algedonic or S5 path.

## Evidence gaps

Static pinned-source inspection only; no model, proof kernel, queue or patch execution was performed. Benchmark results are not independently reproduced. Optional runtime configurations need not share the same ownership vector.
