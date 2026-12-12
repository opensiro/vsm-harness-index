---
harness_id: drash
project_name: Drash
repository: https://github.com/timhwang/drash
review_ref: e3b4311fa85d368fff56eeecf860b6b07c99e8da
reviewed_at: 2026-12-12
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

# Drash

## Review boundary

- System in focus: One normal Drash CLI or Python investigation run, including packaged proof integration and the optional submission handoff as an observed boundary.
- Purpose and identity: Produce a source-grounded study of a Torah passage or question, with a formal theorem and exegesis where proof succeeds.
- Relevant environment: Operator-supplied study question or passage, configured Claude provider, Torah corpus, Remez, optional Sefaria and shared theorem shelf.
- Standard-distribution boundary: Installed Drash command and library through report persistence. The optional submit adapter is inspected through its returned receipt.
- Credited operating / distribution surfaces: Packaged model roles, exploration tools and local resources, candidate assessment and proof dispatch, source confirmation, report and artifact persistence.
- Adjacent first-party surfaces excluded from ownership: Repository CI, publisher and fixture runs. External library administration and the maintainers of external data and model services.
- First-party operating / deployment modes considered: Normal passage or question, bounded exploration with optional sources and shelf, Python invocation, optional operator-triggered publication handoff.
- Recursion level: One Drash study cell. Explore, propose, judge, prove and write are stages of the same end-to-end operation.
- Reviewed revision: e3b4311fa85d368fff56eeecf860b6b07c99e8da
- Observation date: 2026-12-12
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The CLI constructs settings, instantiates Claude and sends the request to `generate`. Long inputs can trigger model-directed textual focus. A bounded exploration step exposes formal tools, then proposal and judge calls produce and refine candidate goals. Drash checks syntax and citation provenance and attempts ranked goals through Remez. It saves the selected proof, generated reading and full run, or reports the lack of a successful proof. [src/drash/cli.py:86-130](https://github.com/timhwang/drash/blob/e3b4311fa85d368fff56eeecf860b6b07c99e8da/src/drash/cli.py#L86-L130), [src/drash/pipeline.py:110-166](https://github.com/timhwang/drash/blob/e3b4311fa85d368fff56eeecf860b6b07c99e8da/src/drash/pipeline.py#L110-L166), [src/drash/pipeline.py:181-283](https://github.com/timhwang/drash/blob/e3b4311fa85d368fff56eeecf860b6b07c99e8da/src/drash/pipeline.py#L181-L283), [src/drash/pipeline.py:334-371](https://github.com/timhwang/drash/blob/e3b4311fa85d368fff56eeecf860b6b07c99e8da/src/drash/pipeline.py#L334-L371), [tests/test_pipeline.py:78-124](https://github.com/timhwang/drash/blob/e3b4311fa85d368fff56eeecf860b6b07c99e8da/tests/test_pipeline.py#L78-L124).

## Operational model

The operative unit is the study loop. Its models choose the parts of the text, candidate hypotheses, critiques and synthesis. The exact proof claim is certified by the kernel, with citation matching and proof-attempt limits enforced by code. The optional library submission belongs to a separately invoked publication handoff.

## S1 — Operations

- State: A
- Function: Investigate an input passage or question and produce a study artifact.
- Disturbance / variety regulated: Different textual scopes, candidate goals, supporting source evidence and tool results.
- Decisive decision or feedback right: Choose investigative focus, exploration actions, formal hypotheses, refinement and the explanatory interpretation.
- Decision owner: The configured Claude-backed study calls.
- Supporting / enforcement mechanisms: The CLI sets limits. Remez solves/checks formal goals and source code verifies citations and saves the outcome.
- Closure path: Focus and tool results feed proposal and refinement. Candidate outputs become proof attempts, and a checked proof is used in the model-written exegesis and persisted report.
- Boundary reachability: The installed CLI instantiates the model client and enters the same generate pipeline exported for Python use.
- Why this is / is not agent-owned: Without those model judgments, the proof kernel and renderer have no task-specific goal or explanatory reading to produce.
- Evidence: [src/drash/cli.py:86-130](https://github.com/timhwang/drash/blob/e3b4311fa85d368fff56eeecf860b6b07c99e8da/src/drash/cli.py#L86-L130), [src/drash/pipeline.py:150-204](https://github.com/timhwang/drash/blob/e3b4311fa85d368fff56eeecf860b6b07c99e8da/src/drash/pipeline.py#L150-L204), [src/drash/pipeline.py:226-283](https://github.com/timhwang/drash/blob/e3b4311fa85d368fff56eeecf860b6b07c99e8da/src/drash/pipeline.py#L226-L283), [src/drash/pipeline.py:334-371](https://github.com/timhwang/drash/blob/e3b4311fa85d368fff56eeecf860b6b07c99e8da/src/drash/pipeline.py#L334-L371)
- Basis: structural
- Confidence: high
- Caveats: Proof correctness is bounded to the formalized statement and the kernel. A run can terminate without a theorem.

## S2 — Coordination

- State: —
- Function: Coordination was checked at the study-cell recursion.
- Disturbance / variety regulated: undefined
- Decisive decision or feedback right: No function-specific discretionary channel was found.
- Decision owner: No owner for this organizational function was established.
- Supporting / enforcement mechanisms: undefined
- Closure path: undefined
- Why this is / is not agent-owned: The cited production roles and mechanics do not close this function.
- Caveats: This finding is bounded to the installed study cell and the documented publication handoff.
- Evidence: [src/drash/pipeline.py:141-166](https://github.com/timhwang/drash/blob/e3b4311fa85d368fff56eeecf860b6b07c99e8da/src/drash/pipeline.py#L141-L166), [src/drash/pipeline.py:198-261](https://github.com/timhwang/drash/blob/e3b4311fa85d368fff56eeecf860b6b07c99e8da/src/drash/pipeline.py#L198-L261), [src/drash/cli.py:353-391](https://github.com/timhwang/drash/blob/e3b4311fa85d368fff56eeecf860b6b07c99e8da/src/drash/cli.py#L353-L391)
- Basis: structural
- Confidence: high

### Absence scope

- Surfaces inspected: Pipeline stages, model calls, shared shelf checks and CLI invocation.
- Plausible first-party paths checked: Cross-run collisions on the same theorem and disjoint roles exchanging findings and feedback.
- Why no material first-party path remains: A single study is sequenced by the pipeline. Shelf exclusion filters prior published theorem artifacts and supplies no mutual-adjustment path between independent running study units.

## S3 — Inside-and-now control

- State: —
- Function: Inside-and-now control was checked at the study-cell recursion.
- Disturbance / variety regulated: undefined
- Decisive decision or feedback right: No function-specific discretionary channel was found.
- Decision owner: No owner for this organizational function was established.
- Supporting / enforcement mechanisms: undefined
- Closure path: undefined
- Why this is / is not agent-owned: The cited production roles and mechanics do not close this function.
- Caveats: This finding is bounded to the installed study cell and the documented publication handoff.
- Evidence: [src/drash/cli.py:86-104](https://github.com/timhwang/drash/blob/e3b4311fa85d368fff56eeecf860b6b07c99e8da/src/drash/cli.py#L86-L104), [src/drash/pipeline.py:206-283](https://github.com/timhwang/drash/blob/e3b4311fa85d368fff56eeecf860b6b07c99e8da/src/drash/pipeline.py#L206-L283), [src/drash/cli.py:353-393](https://github.com/timhwang/drash/blob/e3b4311fa85d368fff56eeecf860b6b07c99e8da/src/drash/cli.py#L353-L393)
- Basis: structural
- Confidence: high

### Absence scope

- Surfaces inspected: Whole run state, ranking, model settings, proof retry and publication command.
- Plausible first-party paths checked: Judge rank controlling attempted claims, operator choosing global run limits, and possible return control from external publication.
- Why no material first-party path remains: The judge selects subject matter inside one study. The operator sets per-request settings or submits an already finished result. No first-party supervisory loop revises current commitments based on a whole-system current view.

## S3* — Complementary audit

- State: —
- Function: Complementary audit was checked at the study-cell recursion.
- Disturbance / variety regulated: undefined
- Decisive decision or feedback right: No function-specific discretionary channel was found.
- Decision owner: No owner for this organizational function was established.
- Supporting / enforcement mechanisms: undefined
- Closure path: undefined
- Why this is / is not agent-owned: The cited production roles and mechanics do not close this function.
- Caveats: This finding is bounded to the installed study cell and the documented publication handoff.
- Evidence: [src/drash/pipeline.py:206-279](https://github.com/timhwang/drash/blob/e3b4311fa85d368fff56eeecf860b6b07c99e8da/src/drash/pipeline.py#L206-L279), [src/drash/pipeline.py:334-371](https://github.com/timhwang/drash/blob/e3b4311fa85d368fff56eeecf860b6b07c99e8da/src/drash/pipeline.py#L334-L371), [src/drash/cli.py:353-396](https://github.com/timhwang/drash/blob/e3b4311fa85d368fff56eeecf860b6b07c99e8da/src/drash/cli.py#L353-L396), [tests/test_pipeline.py:259-267](https://github.com/timhwang/drash/blob/e3b4311fa85d368fff56eeecf860b6b07c99e8da/tests/test_pipeline.py#L259-L267)
- Basis: structural
- Confidence: high

### Absence scope

- Surfaces inspected: Model judge, proof kernel, source confirmation, saved proof and library submission path.
- Plausible first-party paths checked: Independent replay of operational claims entering a separate correction/control loop, including the publication service's recheck.
- Why no material first-party path remains: Judging, source matching and proof checks are standard production steps, and the post-run external publisher returns submission status. Drash exposes replayable artifacts but does not wire a complementary audit decision back into operational control.

## S4 — Outside-and-then intelligence

- State: —
- Function: Outside-and-then intelligence was checked at the study-cell recursion.
- Disturbance / variety regulated: undefined
- Decisive decision or feedback right: No function-specific discretionary channel was found.
- Decision owner: No owner for this organizational function was established.
- Supporting / enforcement mechanisms: undefined
- Closure path: undefined
- Why this is / is not agent-owned: The cited production roles and mechanics do not close this function.
- Caveats: This finding is bounded to the installed study cell and the documented publication handoff.
- Evidence: [src/drash/pipeline.py:141-166](https://github.com/timhwang/drash/blob/e3b4311fa85d368fff56eeecf860b6b07c99e8da/src/drash/pipeline.py#L141-L166), [src/drash/pipeline.py:181-204](https://github.com/timhwang/drash/blob/e3b4311fa85d368fff56eeecf860b6b07c99e8da/src/drash/pipeline.py#L181-L204), [src/drash/cli.py:353-396](https://github.com/timhwang/drash/blob/e3b4311fa85d368fff56eeecf860b6b07c99e8da/src/drash/cli.py#L353-L396)
- Basis: structural
- Confidence: high

### Absence scope

- Surfaces inspected: External citations, theorem shelf, focus/exploration and result submission.
- Plausible first-party paths checked: Using new literature or library contents to choose a prospective capability change and return it into a later operating mode.
- Why no material first-party path remains: External evidence and shelf updates enter study content and duplicate screening. The installed source does not develop operating-capability options or close a prospective adaptation path.

## S5 — Policy and identity

- State: —
- Function: Policy and identity was checked at the study-cell recursion.
- Disturbance / variety regulated: undefined
- Decisive decision or feedback right: No function-specific discretionary channel was found.
- Decision owner: No owner for this organizational function was established.
- Supporting / enforcement mechanisms: undefined
- Closure path: undefined
- Why this is / is not agent-owned: The cited production roles and mechanics do not close this function.
- Caveats: This finding is bounded to the installed study cell and the documented publication handoff.
- Evidence: [src/drash/cli.py:63-104](https://github.com/timhwang/drash/blob/e3b4311fa85d368fff56eeecf860b6b07c99e8da/src/drash/cli.py#L63-L104), [src/drash/pipeline.py:135-143](https://github.com/timhwang/drash/blob/e3b4311fa85d368fff56eeecf860b6b07c99e8da/src/drash/pipeline.py#L135-L143), [src/drash/cli.py:353-396](https://github.com/timhwang/drash/blob/e3b4311fa85d368fff56eeecf860b6b07c99e8da/src/drash/cli.py#L353-L396)
- Basis: structural
- Confidence: high

### Absence scope

- Surfaces inspected: CLI settings, fixed stage prompts, model options and library-admission flow.
- Plausible first-party paths checked: Escalation of a study-policy dispute into an authority decision that changes subsequent Drash operation.
- Why no material first-party path remains: Study style and model flags are per-run options. The publish handoff determines disposition of an artifact in another system; no shipped path decides Drash identity or ultimate policy and returns it to later operation.

## Recursion

The staged calls contribute to one study and lack separate viable units with their own metasystems.

## Variety and escalation

Text focusing, bounded tool use, candidate refinement and deterministic checks absorb study variety. CLI provider errors and no-proof exits return to the operator.

## Evidence gaps

Source-based assessment. Checked-in runs and fixtures were reviewed as evidence of the artifact contract. No live model or external-library submission was invoked.
