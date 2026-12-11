---
harness_id: presales-harness
project_name: Presales Harness
repository: https://github.com/WZ2819365003/presales-harness
review_ref: ac94134163fafa698ca35c9eab72b05556ff0070
reviewed_at: 2026-12-11
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: A
autonomy_s3: P
autonomy_s3_star: C
autonomy_s4: P
autonomy_s5: —
---
# Presales Harness

## Review boundary

- System in focus: Shipped Presales service and workers orchestrating intake, chapter authoring and document release, plus its packaged optimization adapter.
- Purpose and identity: Generate and revise customer-facing presales Word proposals with auditable intermediate material and controlled reuse.
- Relevant environment: Customers and their briefs/revision feedback, document authors and operators, model provider, and project workspace.
- Standard-distribution boundary: The source-distributed API/CLI, live writer runtime, document assembly, diagnosis and the Presales-configured SkillOpt mode.
- Credited operating / distribution surfaces: Chapter sessions and planner, validated wave state, user outline/budget retry, raw-attempt diagnostics and optional project-feedback-to-prompt machinery.
- Adjacent first-party surfaces excluded from ownership: Public historical demonstration, private examples and content library, recorded-only tests and developer CI.
- First-party operating / deployment modes considered: Live configured model service. Diagnostic and operator-owned SkillOpt CLI modes checked separately. Replay evidence describes structure and carries no live ownership.
- Recursion level: One deployed proposal service, with chapter writers as operating units for a single running proposal and adaptation across successive customer projects.
- Reviewed revision: ac94134163fafa698ca35c9eab72b05556ff0070
- Observation date: 2026-12-11
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The packaged worker runs write, publish and diagnose stages with per-run state and budget checkpoints. A model plans nonoverlapping coverage and writes sections in chapter-scoped sessions. Wave checkpoints and summaries enter subsequent jobs. The release step assembles a Word document. Operators can revise outlines or spend limits through run retry and inspect a separate diagnostic. The packaged optimizer links multiple projects' customer and gate feedback to approved changes of future runtime prompts. [src/presales/pipeline/materials.py:351-447](https://github.com/WZ2819365003/presales-harness/blob/ac94134163fafa698ca35c9eab72b05556ff0070/src/presales/pipeline/materials.py#L351-L447), [src/presales/agents/writer.py:219-260](https://github.com/WZ2819365003/presales-harness/blob/ac94134163fafa698ca35c9eab72b05556ff0070/src/presales/agents/writer.py#L219-L260), [src/presales/pipeline/materials.py:782-833](https://github.com/WZ2819365003/presales-harness/blob/ac94134163fafa698ca35c9eab72b05556ff0070/src/presales/pipeline/materials.py#L782-L833), [src/presales/pipeline/stages.py:497-514](https://github.com/WZ2819365003/presales-harness/blob/ac94134163fafa698ca35c9eab72b05556ff0070/src/presales/pipeline/stages.py#L497-L514), [pyproject.toml:39-41](https://github.com/WZ2819365003/presales-harness/blob/ac94134163fafa698ca35c9eab72b05556ff0070/pyproject.toml#L39-L41), [src/presales/skillopt_adapter.py:18-59](https://github.com/WZ2819365003/presales-harness/blob/ac94134163fafa698ca35c9eab72b05556ff0070/src/presales/skillopt_adapter.py#L18-L59).

## Operational model

Chapter agents choose the actual technical narrative and its revised wording within section commitments and budget guards. The planner owns the allocation of competing narrative claims. The operator owns consequential same-run budget/scope intervention and adoption of future prompt changes.

## S1 — Operations

- State: A
- Function: Produce the substantive chapter material for a customer proposal.
- Disturbance / variety regulated: Heterogeneous source briefs, technical facts and corrections from quality checks.
- Decisive decision or feedback right: Decide substantive section text and how to correct targeted failures.
- Decision owner: Model agent for the chapter session.
- Supporting / enforcement mechanisms: Scoped chapter input, assembler, attempt logging and deterministic section gates.
- Closure path: A section job calls the chapter session for the draft, feeds localized gate feedback or a continuation to that same chapter session, merges corrected blocks and persists the resulting body.
- Why this is / is not agent-owned: A deterministic system can select failed blocks and enforce limits, but it does not determine the returned technical explanation.
- Boundary reachability: The normal live proposal job uses the bundled writer and configured model. Chapter calls and feedback are native stages.
- Evidence: [src/presales/agents/writer.py:64-103](https://github.com/WZ2819365003/presales-harness/blob/ac94134163fafa698ca35c9eab72b05556ff0070/src/presales/agents/writer.py#L64-L103), [src/presales/agents/writer.py:148-172](https://github.com/WZ2819365003/presales-harness/blob/ac94134163fafa698ca35c9eab72b05556ff0070/src/presales/agents/writer.py#L148-L172), [src/presales/agents/writer.py:219-260](https://github.com/WZ2819365003/presales-harness/blob/ac94134163fafa698ca35c9eab72b05556ff0070/src/presales/agents/writer.py#L219-L260), [src/presales/pipeline/materials.py:412-442](https://github.com/WZ2819365003/presales-harness/blob/ac94134163fafa698ca35c9eab72b05556ff0070/src/presales/pipeline/materials.py#L412-L442)
- Basis: structural
- Confidence: high
- Caveats: Scope is live-provider mode. Cassette replay alone would not demonstrate model-owned decisions.

## S2 — Coordination

- State: A
- Function: Keep independently drafted chapters consistent without repeating shared claims.
- Disturbance / variety regulated: Parallel chapter writers can elaborate the same source fact or diverge on its main purpose.
- Decisive decision or feedback right: Choose one main section and permitted back-references for each shared claim.
- Decision owner: Model planner in the supported live default mode.
- Supporting / enforcement mechanisms: Unique-owner representation, validation/retry, wave-specific prompt construction and durable cards.
- Closure path: The planner receives the complete brief and chooses primary ownership and cross-references. Validation returns problems to the planning agent. Writer prompts then enforce the resulting division, and subsequent waves receive actual prior chapter cards.
- Why this is / is not agent-owned: Changing the planner answer changes which unit elaborates the shared facts. Fixed wave order does not own those content-allocation decisions.
- Boundary reachability: Standard write_waves invokes the planner, passes its accepted division into independent chapter jobs, and reinjects cross-chapter cards between waves.
- Evidence: [src/presales/domain/plan.py:112-129](https://github.com/WZ2819365003/presales-harness/blob/ac94134163fafa698ca35c9eab72b05556ff0070/src/presales/domain/plan.py#L112-L129), [src/presales/domain/plan.py:430-452](https://github.com/WZ2819365003/presales-harness/blob/ac94134163fafa698ca35c9eab72b05556ff0070/src/presales/domain/plan.py#L430-L452), [src/presales/agents/planner.py:196-246](https://github.com/WZ2819365003/presales-harness/blob/ac94134163fafa698ca35c9eab72b05556ff0070/src/presales/agents/planner.py#L196-L246), [src/presales/pipeline/materials.py:407-447](https://github.com/WZ2819365003/presales-harness/blob/ac94134163fafa698ca35c9eab72b05556ff0070/src/presales/pipeline/materials.py#L407-L447)
- Basis: structural
- Confidence: high
- Caveats: Coordinating evidence is scoped to narrative claims and prior chapter summaries. Fixed order, isolated chapter sessions and fallback assignment alone do not prove this state.
- Distinct S1 units: Chapter-writing sessions independently composing separate deliverable sections.
- Inter-S1 disturbance: Duplicated or inconsistent elaboration of the same brief facts across chapters.
- Attenuating coordination relation: One model-chosen primary section per shared fact, with scoped back-reference instructions for peer sections.
- Feedback into subsequent S1 behaviour: Accepted coordination changes writer inputs and later waves receive cards from actual earlier output.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The feedback determines which writer can develop or refer to specific shared facts, directly dampening duplicate claims.

## S3 — Inside-and-now control

- State: P
- Function: Regulate the current proposal's commitments and shared run budget.
- Disturbance / variety regulated: A multi-chapter proposal may exceed its overall spend ceiling or require an outline correction before drafting.
- Decisive decision or feedback right: Authorize an updated financial constraint, continuation or revised whole-proposal outline.
- Decision owner: Authorized human run operator.
- Supporting / enforcement mechanisms: Aggregate run budget meter, budget-halted and outline-review checkpoints, authenticated retry and resumption.
- Closure path: The run holds at its check point. The operator feeds revised budget or outline instructions through retry; stored run settings change and dispatch resumes with those settings.
- Why this is / is not agent-owned: The system measures and pauses automatically. The decisive selection of the revised common constraint or scope belongs to the operator.
- Boundary reachability: The normal authenticated run-retry API updates a halted current proposal and queues the supported resumption path.
- Evidence: [src/presales/pipeline/stages.py:313-320](https://github.com/WZ2819365003/presales-harness/blob/ac94134163fafa698ca35c9eab72b05556ff0070/src/presales/pipeline/stages.py#L313-L320), [src/presales/pipeline/stages.py:589-600](https://github.com/WZ2819365003/presales-harness/blob/ac94134163fafa698ca35c9eab72b05556ff0070/src/presales/pipeline/stages.py#L589-L600), [src/presales/service/api.py:697-712](https://github.com/WZ2819365003/presales-harness/blob/ac94134163fafa698ca35c9eab72b05556ff0070/src/presales/service/api.py#L697-L712), [src/presales/pipeline/stages.py:942-975](https://github.com/WZ2819365003/presales-harness/blob/ac94134163fafa698ca35c9eab72b05556ff0070/src/presales/pipeline/stages.py#L942-L975)
- Basis: structural
- Confidence: high
- Caveats: This authority regulates the current whole proposal, with several operating chapter units. It is not evidence of cross-customer portfolio balancing.
- Whole-system current view: Run state, cross-chapter checkpoint, total cost meter and draft-outline progress for the complete proposal.
- Current-control decision scope: Change the shared run budget or request a new whole-document outline, then resume existing work.

## S3* — Complementary audit

- State: C
- Function: Complement operational progress reporting with independent raw-artifact reconciliation.
- Disturbance / variety regulated: A successfully delivered proposal can hide repeated material, warning-heavy revisions or a difference in measured scale/cost.
- Decisive decision or feedback right: Initiate deeper inspection and decide whether the evidence warrants changes.
- Decision owner: Admin/operator interprets findings. A separate diagnostic reader constructs the evidence.
- Supporting / enforcement mechanisms: Raw draft/gate/hook records, repetition and ledger analysis, and admin-only diagnostic endpoint.
- Closure path: After release, the diagnostic reads attempt files, native hook records, output measures and ledger independently of the reported success and publishes a report. An authorized operator can use the findings in the existing edit/retry and future optimization paths.
- Why this is / is not agent-owned: Routine in-band writer gates are excluded from this claim. The distinct artifact reader supplies the complementary evidence, while judgment/response is operator-mediated.
- Boundary reachability: The shipped diagnose stage writes reports retrievable through the admin-only API in the supported service.
- Evidence: [src/presales/report/diagnose.py:214-252](https://github.com/WZ2819365003/presales-harness/blob/ac94134163fafa698ca35c9eab72b05556ff0070/src/presales/report/diagnose.py#L214-L252), [src/presales/pipeline/stages.py:497-514](https://github.com/WZ2819365003/presales-harness/blob/ac94134163fafa698ca35c9eab72b05556ff0070/src/presales/pipeline/stages.py#L497-L514), [src/presales/service/api.py:697-737](https://github.com/WZ2819365003/presales-harness/blob/ac94134163fafa698ca35c9eab72b05556ff0070/src/presales/service/api.py#L697-L737), [src/presales/service/api.py:914-920](https://github.com/WZ2819365003/presales-harness/blob/ac94134163fafa698ca35c9eab72b05556ff0070/src/presales/service/api.py#L914-L920)
- Basis: structural
- Confidence: medium
- Caveats: Shared artifact provenance remains. The diagnostic does not automatically order a corrective run.
- Claim being audited: Delivery and section progress reports accurately reflect actual document repetition, warning history and usage.
- Ordinary reporting path: Pipeline event stream and final delivery status.
- Complementary access path: Post-release recomputation from raw draft, hook and ledger records.
- Independence boundary: Separate diagnostic code reads underlying artifacts instead of reusing the authoring model's judgment, with the same deployment storage.
- Who acts on findings: The operator may use them to request a targeted revision or investigate a future skill change.

## S4 — Outside-and-then intelligence

- State: P
- Function: Adapt future proposal-writing capability to recurring customer feedback.
- Disturbance / variety regulated: Feedback can reflect a one-off customer request, a program bug, or a recurring change in project expectations.
- Decisive decision or feedback right: Adopt or reject a proposed general writing/parameter/scoring change for future work.
- Decision owner: Human operator decides adoption after model classification and proposal generation.
- Supporting / enforcement mechanisms: Packaged SkillOpt CLI and Presales adapter, cross-project threshold, base hash check and rollback.
- Closure path: The adapter collects customer revision input and run artifacts. The model triages recurring defects and proposes a prompt change. Human review changes proposal state; apply then patches a runtime skill against its original hash, affecting future runs using the updated source distribution.
- Why this is / is not agent-owned: The model owns candidate synthesis. The deployed path requires the human to authorize a binding change.
- Boundary reachability: The distributed CLI and adapter explicitly target runtime writer, calculation and scoring prompts. Application updates those source artifacts in a writable deployment.
- Evidence: [pyproject.toml:39-41](https://github.com/WZ2819365003/presales-harness/blob/ac94134163fafa698ca35c9eab72b05556ff0070/pyproject.toml#L39-L41), [src/presales/skillopt_adapter.py:18-23](https://github.com/WZ2819365003/presales-harness/blob/ac94134163fafa698ca35c9eab72b05556ff0070/src/presales/skillopt_adapter.py#L18-L23), [src/presales/skillopt_adapter.py:43-76](https://github.com/WZ2819365003/presales-harness/blob/ac94134163fafa698ca35c9eab72b05556ff0070/src/presales/skillopt_adapter.py#L43-L76), [src/skillopt/engine.py:174-202](https://github.com/WZ2819365003/presales-harness/blob/ac94134163fafa698ca35c9eab72b05556ff0070/src/skillopt/engine.py#L174-L202), [src/skillopt/engine.py:257-296](https://github.com/WZ2819365003/presales-harness/blob/ac94134163fafa698ca35c9eab72b05556ff0070/src/skillopt/engine.py#L257-L296), [src/skillopt/engine.py:333-364](https://github.com/WZ2819365003/presales-harness/blob/ac94134163fafa698ca35c9eab72b05556ff0070/src/skillopt/engine.py#L333-L364)
- Basis: structural
- Confidence: high
- Caveats: Credit is limited to the supported operator-run optimizer; no autonomous adoption or cross-deployment rollout is evidenced.
- External distinction: Customer-submitted revisions across separate proposals, distinguished from internal gate and runtime failures.
- Future / prospective distinction: Recurring issues that should be prevented on later projects versus customer-specific preferences that should remain local.
- Adaptation option generated: A checked replacement/addition to an allowlisted operational prompt or rubric.
- Path back into current capability / S3: Approved apply writes the selected runtime prompt with a guarded backup, changing how subsequent operating runs are directed.

## S5 — Policy and identity

- State: —
- Function: No ultimate identity or strategic-policy arbitration loop established.
- Disturbance / variety regulated: The service faces varying customer requirements, permissions and skill-change requests.
- Decisive decision or feedback right: Select operational settings, report scope and prompt revisions.
- Decision owner: Human operators or maintainers within their local controls.
- Supporting / enforcement mechanisms: Run ownership, administrator routes, approved skill diffs and deployment configuration.
- Closure path: Run decisions affect current proposals and adopted prompt proposals affect skill behavior. No route was identified for resolving an ultimate service identity or policy issue between current and prospective activity.
- Why this is / is not agent-owned: Project and prompt authority does not establish an ultimate organizational identity mechanism in the distributed application.
- Evidence: [src/presales/service/api.py:417-455](https://github.com/WZ2819365003/presales-harness/blob/ac94134163fafa698ca35c9eab72b05556ff0070/src/presales/service/api.py#L417-L455), [src/presales/pipeline/stages.py:942-975](https://github.com/WZ2819365003/presales-harness/blob/ac94134163fafa698ca35c9eab72b05556ff0070/src/presales/pipeline/stages.py#L942-L975), [src/skillopt/engine.py:333-364](https://github.com/WZ2819365003/presales-harness/blob/ac94134163fafa698ca35c9eab72b05556ff0070/src/skillopt/engine.py#L333-L364)
- Basis: structural
- Confidence: high
- Caveats: A customer or hosting organization could impose separate governance outside the assessed service.

### Absence scope

- Surfaces inspected: Run ownership, operational resource/outline controls, admin surfaces and optimization review/apply.
- Plausible first-party paths checked: Revise client proposal, adjust permission/hosting configuration and approve standing prompt edits.
- Why no material first-party path remains: These paths resolve a bounded operating or skill matter. No first-party ultimate-policy escalation and returned whole-service identity decision was evidenced.

## Recursion, variety, and escalation

Chapter units have independent content decisions and remain coordinated by fact ownership and prior draft cards. The run can return to an operator when spending or scope needs an intervention. Customer feedback informs the separate future skill decision.

## Evidence gaps

Pinned source only. No live model call, deployment or diagnostic report run was executed. Credit for the packaged optimizer assumes the operator can apply changes to deployed runtime prompts.
