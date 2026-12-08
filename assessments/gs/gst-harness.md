---
harness_id: gst-harness
project_name: GST Harness
repository: https://github.com/Nerolithos/GST-Harness
review_ref: 426eefb058737496854713ace256c69743ccef77
reviewed_at: 2026-12-08
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: —
autonomy_s3: —
autonomy_s3_star: C
autonomy_s4: —
autonomy_s5: —
---

# GST Harness

## Review boundary

- System in focus: One configured GST scored artifact-improvement run and its scoped experiment journal.
- Purpose and identity: Improve a supplied artifact against a repeatable external grader while preserving validity and protected score buckets.
- Relevant environment: Artifact bundle, task, configured development and optional validation evaluators, model endpoint and measured feedback.
- Standard-distribution boundary: Python package, CLI, proposer/reviewer adapters, edit application, evaluator protocol, journal, and optional holdout gate.
- Credited operating / distribution surfaces: CLI run and resume with the model adapter; optional separate reviewer and separately configured validation gate.
- Adjacent first-party surfaces excluded from ownership: Offline/replay/holdout benchmark drivers and tests, historical MTASA system, external model internals and user-authored evaluator implementations.
- First-party operating / deployment modes considered: Configured live model proposer with off/self/independent/adaptive review; text and structured edits; optional holdout evaluator; scoped journal reuse.
- Recursion level: A single optimization run. Student, Teacher and Genius are roles within that run, not three independently productive S1 units.
- Reviewed revision: 426eefb058737496854713ace256c69743ccef77
- Observation date: 2026-12-08
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The CLI loads an artifact bundle, model endpoint, fixed policy and trusted evaluator command. The runtime evaluates the baseline and asks the Student for structured changes. It validates and scores proposals, optionally tests a candidate on a separate holdout, and records the decision in SQLite. Review is advisory and configurable, including an adaptive trigger after two unsuccessful rounds. The next model request receives the retained artifact, recent outcomes and scoped retrieved score evidence. [evidence_harness/cli.py](https://github.com/Nerolithos/GST-Harness/blob/426eefb058737496854713ace256c69743ccef77/evidence_harness/cli.py#L11-L61), [evidence_harness/core.py](https://github.com/Nerolithos/GST-Harness/blob/426eefb058737496854713ace256c69743ccef77/evidence_harness/core.py#L154-L293), [evidence_harness/adapters.py](https://github.com/Nerolithos/GST-Harness/blob/426eefb058737496854713ace256c69743ccef77/evidence_harness/adapters.py#L54-L147), [evidence_harness/core.py](https://github.com/Nerolithos/GST-Harness/blob/426eefb058737496854713ace256c69743ccef77/evidence_harness/core.py#L98-L151), [evidence_harness/memory.py](https://github.com/Nerolithos/GST-Harness/blob/426eefb058737496854713ace256c69743ccef77/evidence_harness/memory.py)

## Operational model

One model-guided experiment produces successive candidate artifacts. The deterministic promotion policy may reject a gain in aggregate cost when a protected bucket worsens. The optional Teacher advises the Student; neither Teacher nor Genius independently delivers a separate operational product at this recursion. [evidence_harness/core.py](https://github.com/Nerolithos/GST-Harness/blob/426eefb058737496854713ace256c69743ccef77/evidence_harness/core.py#L202-L244), [evidence_harness/core.py](https://github.com/Nerolithos/GST-Harness/blob/426eefb058737496854713ace256c69743ccef77/evidence_harness/core.py#L247-L289)

## S1 — Operations

- State: A
- Function: Iteratively improve a supplied artifact through model-selected edits.
- Disturbance / variety regulated: Changing measured scores, invalid proposals, regressions and stalled improvements.
- Decisive decision or feedback right: Choose the next hypothesis and artifact edits based on the incumbent and feedback.
- Decision owner: The configured proposer model.
- Supporting / enforcement mechanisms: Structured output, atomic edit validation, external evaluator protocol, fixed promotion gate and journal.
- Closure path: The accepted incumbent or rejected outcome and recent evidence shape the next proposal.
- Boundary reachability: The CLI instantiates ChatModel and calls run; the same first-party loop applies model edits.
- Why this is / is not agent-owned: Removing the proposer removes the substantive choice of candidate changes, although the gate still evaluates supplied artifacts.
- Evidence: [evidence_harness/cli.py](https://github.com/Nerolithos/GST-Harness/blob/426eefb058737496854713ace256c69743ccef77/evidence_harness/cli.py#L11-L61), [evidence_harness/core.py](https://github.com/Nerolithos/GST-Harness/blob/426eefb058737496854713ace256c69743ccef77/evidence_harness/core.py#L154-L293), [evidence_harness/adapters.py](https://github.com/Nerolithos/GST-Harness/blob/426eefb058737496854713ace256c69743ccef77/evidence_harness/adapters.py#L54-L147)
- Basis: structural
- Confidence: medium
- Caveats: No claim of unrestricted tool execution or live model quality; the action space is bounded to configured artifact edits.

## S2 — Coordination

- State: —
- Function: No separate inter-S1 coordination loop at the run boundary.
- Disturbance / variety regulated: Potential conflicting concurrent operational commitments.
- Decisive decision or feedback right: No material first-party decisive path established.
- Decision owner: No qualifying decision owner established.
- Supporting / enforcement mechanisms: Sequential review/proposal/evaluation, SQLite journal and documented one-process-per-run-ID constraint.
- Closure path: No function-specific return loop established.
- Boundary reachability: Reviewed core and CLI, optional review modes and journal.
- Why this is / is not agent-owned: The inspected components operate inside the scored experiment rather than closing this organizational function.
- Evidence: [evidence_harness/core.py](https://github.com/Nerolithos/GST-Harness/blob/426eefb058737496854713ace256c69743ccef77/evidence_harness/core.py#L154-L293), [evidence_harness/core.py](https://github.com/Nerolithos/GST-Harness/blob/426eefb058737496854713ace256c69743ccef77/evidence_harness/core.py#L98-L151), [README.md](https://github.com/Nerolithos/GST-Harness/blob/426eefb058737496854713ace256c69743ccef77/README.md#L48-L81)
- Basis: structural
- Confidence: medium
- Caveats: Multiple roles do not establish distinct operating units.

### Absence scope

- Surfaces inspected: Core loop, CLI, model roles, journal and documented run/resume semantics.
- Plausible first-party paths checked: Teacher feedback, candidate hashes, SQLite run identity and separate runs sharing scope.
- Why no material first-party path remains: The roles form a single sequential production loop; run identity and scoped evidence do not arbitrate a demonstrated inter-S1 disturbance.

## S3 — Inside-and-now control

- State: —
- Function: No separate whole-system current-control decision path established.
- Disturbance / variety regulated: Resource or commitment tension among operations.
- Decisive decision or feedback right: No material first-party decisive path established.
- Decision owner: No qualifying decision owner established.
- Supporting / enforcement mechanisms: Fixed round limit, output/review token caps, protected buckets, promotion and resume policy.
- Closure path: No function-specific return loop established.
- Boundary reachability: The configured run policy is applied inside the single operational loop.
- Why this is / is not agent-owned: The inspected components operate inside the scored experiment rather than closing this organizational function.
- Evidence: [evidence_harness/core.py](https://github.com/Nerolithos/GST-Harness/blob/426eefb058737496854713ace256c69743ccef77/evidence_harness/core.py#L154-L293), [evidence_harness/cli.py](https://github.com/Nerolithos/GST-Harness/blob/426eefb058737496854713ace256c69743ccef77/evidence_harness/cli.py#L11-L61), [evidence_harness/core.py](https://github.com/Nerolithos/GST-Harness/blob/426eefb058737496854713ace256c69743ccef77/evidence_harness/core.py#L247-L289)
- Basis: structural
- Confidence: medium
- Caveats: A user can configure and extend a run; this does not establish a distinct whole-system supervisory feedback loop.

### Absence scope

- Surfaces inspected: CLI configuration, core run and journal, acceptance/review policy and resume interface.
- Plausible first-party paths checked: Adaptive review scheduling, deterministic promotion, operator-selected round limit and resumed execution.
- Why no material first-party path remains: These bound or advance one scored task, rather than provide a separate system-wide current-control decision over operational commitments.

## S3* — Complementary audit

- State: C
- Function: Challenge the development evaluator's promotion claim with complementary validation data.
- Disturbance / variety regulated: A candidate improves development scores by exploiting shortcuts or overfitting observed cases.
- Decisive decision or feedback right: Provide a separately scoped holdout evaluator and use its result to veto a candidate that otherwise passes development.
- Decision owner: The configured independent holdout evaluator supplies judgment; the host applies a deterministic veto. A developer must supply the audit evaluator/data, including any autonomous audit actor.
- Supporting / enforcement mechanisms: Separate evaluator inputs and holdout identity digest, private journal results, fail-closed validity and non-regression checks.
- Closure path: The incumbent is retained on validation rejection/error; later proposals operate on the retained incumbent and see the disposition without detailed holdout scores.
- Boundary reachability: The optional holdout path is wired into CLI configuration and run, invoked only after a candidate passes the development gate.
- Why this is / is not agent-owned: A function-specific complementary validation path is shipped, but the code does not instantiate an autonomous audit judgment owner. The optional Teacher sees ordinary context and is not the credited audit witness.
- Evidence: [evidence_harness/cli.py](https://github.com/Nerolithos/GST-Harness/blob/426eefb058737496854713ace256c69743ccef77/evidence_harness/cli.py#L11-L61), [evidence_harness/core.py](https://github.com/Nerolithos/GST-Harness/blob/426eefb058737496854713ace256c69743ccef77/evidence_harness/core.py#L247-L289), [README.md](https://github.com/Nerolithos/GST-Harness/blob/426eefb058737496854713ace256c69743ccef77/README.md#L48-L81), [tests/test_holdout.py](https://github.com/Nerolithos/GST-Harness/blob/426eefb058737496854713ace256c69743ccef77/tests/test_holdout.py)
- Basis: structural
- Confidence: medium
- Caveats: Complementarity depends on operator-supplied separate data and a trusted evaluator. A holdout signal can leak through repeated decisions; final test separation is recommended.

- Claim being audited: Development-passing candidate improves the artifact without unacceptable regression beyond the development set.
- Ordinary reporting path: Development evaluator scores, validity, protected buckets and normal promotion logic.
- Complementary access path: Separately supplied holdout evaluator reads the candidate bundle and separate input split; detailed holdout scores stay in the journal.
- Independence boundary: The proposer does not receive detailed validation scores; the evaluator is configured separately and its judgment can defeat a development pass.
- Who acts on findings: The core veto retains the incumbent; the proposer receives the outcome on later rounds.

## S4 — Outside-and-then intelligence

- State: —
- Function: No distinct external/prospective harness adaptation loop established.
- Disturbance / variety regulated: Future changes in the harness's environment or capabilities.
- Decisive decision or feedback right: No material first-party decisive path established.
- Decision owner: No qualifying decision owner established.
- Supporting / enforcement mechanisms: Evidence retrieval, task/evaluator scoping, alternative candidate hypotheses and optional review.
- Closure path: No function-specific return loop established.
- Boundary reachability: These operate in the declared scored task and scoped journal.
- Why this is / is not agent-owned: The inspected components operate inside the scored experiment rather than closing this organizational function.
- Evidence: [evidence_harness/core.py](https://github.com/Nerolithos/GST-Harness/blob/426eefb058737496854713ace256c69743ccef77/evidence_harness/core.py#L154-L293), [evidence_harness/memory.py](https://github.com/Nerolithos/GST-Harness/blob/426eefb058737496854713ace256c69743ccef77/evidence_harness/memory.py), [evidence_harness/core.py](https://github.com/Nerolithos/GST-Harness/blob/426eefb058737496854713ace256c69743ccef77/evidence_harness/core.py#L98-L151), [README.md](https://github.com/Nerolithos/GST-Harness/blob/426eefb058737496854713ace256c69743ccef77/README.md#L48-L81)
- Basis: structural
- Confidence: medium
- Caveats: An improved candidate may generalize, but that does not establish an outside-and-then metasystem.

### Absence scope

- Surfaces inspected: Core proposal/evaluation loop, memory retrieval, evaluator config and holdout handling.
- Plausible first-party paths checked: Cross-run scoped evidence, alternative hypothesis generation, validation and changed evaluator identity.
- Why no material first-party path remains: These optimize the supplied artifact and preserve task-specific evidence. No shipped path senses future environment changes and returns adaptation options to the harness's current-control capability.

## S5 — Policy and identity

- State: —
- Function: No ultimate-policy adjudication loop established.
- Disturbance / variety regulated: Conflicting purposes or identity-level constraints.
- Decisive decision or feedback right: No material first-party decisive path established.
- Decision owner: No qualifying decision owner established.
- Supporting / enforcement mechanisms: Operator-defined task, fixed policy, evaluator configuration and protected score buckets.
- Closure path: No function-specific return loop established.
- Boundary reachability: CLI and core apply the selected configuration.
- Why this is / is not agent-owned: The inspected components operate inside the scored experiment rather than closing this organizational function.
- Evidence: [evidence_harness/cli.py](https://github.com/Nerolithos/GST-Harness/blob/426eefb058737496854713ace256c69743ccef77/evidence_harness/cli.py#L11-L61), [evidence_harness/core.py](https://github.com/Nerolithos/GST-Harness/blob/426eefb058737496854713ace256c69743ccef77/evidence_harness/core.py#L154-L293), [evidence_harness/core.py](https://github.com/Nerolithos/GST-Harness/blob/426eefb058737496854713ace256c69743ccef77/evidence_harness/core.py#L247-L289)
- Basis: structural
- Confidence: medium
- Caveats: Task objectives and validity rules are not ultimate-policy closure.

### Absence scope

- Surfaces inspected: CLI task/policy configuration, core run, review modes, resume identity and evaluator gate.
- Plausible first-party paths checked: Operator changes to task/evaluator configuration, score-based promotion and Teacher advice.
- Why no material first-party path remains: The runtime enforces a supplied scored task; no identity-level dispute reaches an ultimate authority and returns a binding decision.

## Recursion

One configured run is the operational unit; multiple scored rounds and the three role names do not establish viable nested units. A caller can run multiple experiments, but their coordination is outside the witnessed boundary.

## Variety and escalation

Protected buckets and optional holdout vetoes attenuate bad candidate changes. Adaptive review increases advice after stalled rounds. The journal preserves provenance and lets later proposals use earlier measured results. These are bounded by the configured evaluator and artifact interface.

## Evidence gaps

Source-pinned inspection and prior local execution at the frozen revision: unittest reported 29 tests, of which 27 passed and two MTASA-dependent tests were skipped; offline, replay and holdout commands exited successfully in the recorded session. No live external model run, independent secondary semantic assessment or generalization claim is made.
