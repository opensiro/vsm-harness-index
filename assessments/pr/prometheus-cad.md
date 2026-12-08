---
harness_id: prometheus-cad
project_name: Prometheus CAD
repository: https://github.com/wilsonchenghy/prometheus-cad-harness
review_ref: 7ef6d599055d870c79eae2a344cc6745e96f7ca9
reviewed_at: 2026-12-08
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: —
autonomy_s3: P
autonomy_s3_star: C
autonomy_s4: —
autonomy_s5: —
---

# Prometheus CAD

## Review boundary

- System in focus: Prometheus CAD's shipped agent-assisted model/build/review loop for civil product design.
- Purpose and identity: Generate and refine mechanical design artifacts from a person-supplied brief and show checked versions.
- Relevant environment: A person specifying the design, an agent host or configured model API, a browser viewer and CAD dependencies.
- Standard-distribution boundary: Installed skill, CLI/viewer and shared build/Studio modules. The external assistant, external CAD application and provider do not supply in-boundary organizational ownership.
- Credited operating / distribution surfaces: Skill/instructions, build and check CLI, versioned viewer with feedback and optional model editor, shared Studio generation and review APIs.
- Adjacent first-party surfaces excluded from ownership: Gallery examples, benchmark scripts, stand-in model simulator, test fixtures and contributor development.
- First-party operating / deployment modes considered: Installed design skill and viewer, optional API-backed edit mode, and library composition of the vision critic. Optional SolidCraft integration is used for modeling only.
- Recursion level: One whole design project and its agent-guided iterative operating loop.
- Reviewed revision: [7ef6d599055d870c79eae2a344cc6745e96f7ca9](https://github.com/wilsonchenghy/prometheus-cad-harness/tree/7ef6d599055d870c79eae2a344cc6745e96f7ca9)
- Observation date: 2026-12-08
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The assistant emits CAD program changes. The builder generates geometry, measures it against declared checks and emits artifacts. The viewer records versions, operator annotations and stop/restore decisions. A dedicated Studio critique implementation takes visual evidence and can return repair requests in the shared generation component.

## Operational model

The agent owns scoped modeling actions. The person supplies requirements, can stop or redirect the current design and makes costly decisions. The deterministic builder provides feedback that may be complemented by a separately composed model review.

## S1 — Operations

- State: A
- Function: Design and revise a mechanical CAD program against a supplied brief.
- Disturbance / variety regulated: Geometry, assembly and fabrication requirements expose different problems as the design evolves.
- Decisive decision or feedback right: Choose modelling changes, interpret check feedback and decide the next repair.
- Decision owner: The model agent in the installed design skill or API-backed editor mode.
- Supporting / enforcement mechanisms: The model receives installation-specific design instructions and uses native build/check/viewer functions, geometry and test results.
- Closure path: The model generates or edits CAD code, observes build and design findings, repairs or hands back a material decision and returns a version.
- Boundary reachability: The optional installed skill invokes the shipped build loop. The browser's model-backed edit action also has a concrete source route when configured.
- Why this is / is not agent-owned: Engineering changes within the current brief are model decisions. The runner builds and measures the artifact under declared constraints.
- Evidence: [.claude/skills/prometheus-cad/SKILL.md](https://github.com/wilsonchenghy/prometheus-cad-harness/blob/7ef6d599055d870c79eae2a344cc6745e96f7ca9/.claude/skills/prometheus-cad/SKILL.md), [occ_services/agent_instructions.md](https://github.com/wilsonchenghy/prometheus-cad-harness/blob/7ef6d599055d870c79eae2a344cc6745e96f7ca9/occ_services/agent_instructions.md), [cad_bench/agent_build.py](https://github.com/wilsonchenghy/prometheus-cad-harness/blob/7ef6d599055d870c79eae2a344cc6745e96f7ca9/cad_bench/agent_build.py#L300-L405), [cad_bench/studio_view.py](https://github.com/wilsonchenghy/prometheus-cad-harness/blob/7ef6d599055d870c79eae2a344cc6745e96f7ca9/cad_bench/studio_view.py#L1347-L1421)
- Confidence: High
- Caveats: The agent requires a supported host and modeling dependencies; commercial or costly commitments remain with the person.
- Basis: Static inspection of pinned first-party source and supported runtime wiring.

## S2 — Coordination

- State: —
- Function: Regulate disturbance between distinct design-operation units.
- Disturbance / variety regulated: Concurrent requests may try to replace the same design version.
- Decisive decision or feedback right: No shipped function-specific decision established.
- Decision owner: No corresponding owner in the assessed boundary.
- Supporting / enforcement mechanisms: A builder serializes runs and can supersede the active one; the viewer persists requests and versions.
- Closure path: No qualifying closed feedback path established.
- Why this is / is not agent-owned: These controls stage and replace work for one design unit; they do not change peer-S1 behaviour through a conflict feedback relation.
- Evidence: [cad_bench/studio_view.py](https://github.com/wilsonchenghy/prometheus-cad-harness/blob/7ef6d599055d870c79eae2a344cc6745e96f7ca9/cad_bench/studio_view.py#L794-L866), [cad_bench/agent_build.py](https://github.com/wilsonchenghy/prometheus-cad-harness/blob/7ef6d599055d870c79eae2a344cc6745e96f7ca9/cad_bench/agent_build.py), [.claude/skills/prometheus-cad/SKILL.md](https://github.com/wilsonchenghy/prometheus-cad-harness/blob/7ef6d599055d870c79eae2a344cc6745e96f7ca9/.claude/skills/prometheus-cad/SKILL.md)
- Confidence: Medium
- Caveats: The finding is limited to the reviewed distribution.
- Basis: Static inspection of pinned first-party source and supported runtime wiring.

### Absence scope

- Surfaces inspected: Builder queue, watcher, feedback handoff, model edit and stage sequencing.
- Plausible first-party paths checked: Checked concurrent jobs and whether a separate checker or UI works as a peer operating unit.
- Why no material first-party path remains: The examined path runs one design loop; checks and rendering return evidence for that operation. No peer coordination path was found.

## S3 — Inside-and-now control

- State: P
- Function: Control the active design commitment from results and project constraints.
- Disturbance / variety regulated: A version may use too much budget, violate the user's manufacturing constraints or continue a design the user no longer wants.
- Decisive decision or feedback right: Stop an active build, change the substance of the requirement or direct a new iteration across the same design project.
- Decision owner: The responsible human designer/customer with the shipped viewer and explicit requirements handoff.
- Supporting / enforcement mechanisms: Version history, check outputs, view/annotation store and stop/restore actions.
- Closure path: The person observes the design and results, cancels or replaces the commitment, and returns marked instructions to the design agent for a new checked program.
- Boundary reachability: The viewer's stop handler cancels its builder and leaves a stop marker observed by agent-side runs. Its feedback bundle supplies a return path to the model's next design cycle.
- Why this is / is not agent-owned: The person owns design-level constraints and costly exceptions. Build timers and routine model repairs do not decide those commitments.
- Evidence: [AGENTS.md](https://github.com/wilsonchenghy/prometheus-cad-harness/blob/7ef6d599055d870c79eae2a344cc6745e96f7ca9/AGENTS.md), [cad_bench/studio_view.py](https://github.com/wilsonchenghy/prometheus-cad-harness/blob/7ef6d599055d870c79eae2a344cc6745e96f7ca9/cad_bench/studio_view.py#L562-L615), [cad_bench/studio_view.py](https://github.com/wilsonchenghy/prometheus-cad-harness/blob/7ef6d599055d870c79eae2a344cc6745e96f7ca9/cad_bench/studio_view.py#L2323-L2367), [cad_bench/agent_build.py](https://github.com/wilsonchenghy/prometheus-cad-harness/blob/7ef6d599055d870c79eae2a344cc6745e96f7ca9/cad_bench/agent_build.py#L237-L254), [.claude/skills/prometheus-cad/SKILL.md](https://github.com/wilsonchenghy/prometheus-cad-harness/blob/7ef6d599055d870c79eae2a344cc6745e96f7ca9/.claude/skills/prometheus-cad/SKILL.md)
- Confidence: Medium
- Caveats: This concerns the whole current design, not governance over unrelated projects.
- Basis: Static inspection of pinned first-party source and supported runtime wiring.
- Whole-system current view: The person can see the whole current design, version history, marked regions and build/check outcomes in one running session.
- Current-control decision scope: Interrupt, restore or redirect the whole current design after seeing version and check results; decide cost-bearing requirements and returned changes.

## S3* — Complementary audit

- State: C
- Function: Independently check whether the built artifact meets the design brief, beyond its normal computed checks.
- Disturbance / variety regulated: A program can run and report clean measurements while the visible artifact violates the user's intent.
- Decisive decision or feedback right: Use a separate visual judgment to identify discrepancies and decide whether to return them for another repair round.
- Decision owner: The function-specific critic is implemented. Its operational invocation as a distinct judge must be composed by a caller using the library surface.
- Supporting / enforcement mechanisms: Code for a context-separated critic builds a review request from the brief, available references and rendered outputs. The generation API parses findings and can send them back as repair input.
- Closure path: A caller composes the generation API; an adverse review becomes substantive repair feedback in the generation path.
- Boundary reachability: The repository ships the critic and verdict-to-repair component in the shared Studio module. The default installed skill uses its own builder/viewer, and does not itself invoke this distinct critic loop.
- Why this is / is not agent-owned: The critic uses a separate request and inputs rather than the generator's transcript. A distinct installed critic route is not established in the ordinary skill or viewer-edit mode.
- Evidence: [occ_services/studio.py](https://github.com/wilsonchenghy/prometheus-cad-harness/blob/7ef6d599055d870c79eae2a344cc6745e96f7ca9/occ_services/studio.py#L1058-L1098), [occ_services/studio.py](https://github.com/wilsonchenghy/prometheus-cad-harness/blob/7ef6d599055d870c79eae2a344cc6745e96f7ca9/occ_services/studio.py#L1441-L1488), [cad_bench/agent_build.py](https://github.com/wilsonchenghy/prometheus-cad-harness/blob/7ef6d599055d870c79eae2a344cc6745e96f7ca9/cad_bench/agent_build.py#L41-L54), [install.sh](https://github.com/wilsonchenghy/prometheus-cad-harness/blob/7ef6d599055d870c79eae2a344cc6745e96f7ca9/install.sh)
- Confidence: Medium
- Caveats: C credits the shipped purpose-built review component and its repair return path. Benchmark and stand-in runners do not establish autonomous installed audit.
- Basis: Static inspection of pinned first-party source and supported runtime wiring.
- Claim being audited: The built CAD output matches the brief and is functionally plausible.
- Ordinary reporting path: Builder output, computed finding list, and the generator's own claim.
- Complementary access path: The critic receives the brief/reference and actual rendered views/part drawings in a fresh visual review request.
- Independence boundary: The generated conversation is not supplied to the critic; its verdict comes from observed design artifacts. Reusing the provider does not import the original claim.
- Who acts on findings: The shipped generation component turns specific negative findings into a repair call. A caller must compose the operating mode.

## S4 — Outside-and-then intelligence

- State: —
- Function: Choose an adaptation for the harness's future capabilities from outside evidence.
- Disturbance / variety regulated: New tooling or constraints could change the capability required across future design jobs.
- Decisive decision or feedback right: No shipped function-specific decision established.
- Decision owner: No corresponding owner in the assessed boundary.
- Supporting / enforcement mechanisms: Reference intake, tooling libraries, comparison checks and bench scripts expose outside design evidence and measured behavior.
- Closure path: No qualifying closed feedback path established.
- Why this is / is not agent-owned: The examined loops adapt the current artifact. No shipped loop evaluates a prospective change to the harness and returns an adoption decision.
- Evidence: [occ_services/agent_instructions.md](https://github.com/wilsonchenghy/prometheus-cad-harness/blob/7ef6d599055d870c79eae2a344cc6745e96f7ca9/occ_services/agent_instructions.md), [.claude/skills/prometheus-cad/SKILL.md](https://github.com/wilsonchenghy/prometheus-cad-harness/blob/7ef6d599055d870c79eae2a344cc6745e96f7ca9/.claude/skills/prometheus-cad/SKILL.md), [occ_services/studio.py](https://github.com/wilsonchenghy/prometheus-cad-harness/blob/7ef6d599055d870c79eae2a344cc6745e96f7ca9/occ_services/studio.py), [cad_bench/functional_bench.py](https://github.com/wilsonchenghy/prometheus-cad-harness/blob/7ef6d599055d870c79eae2a344cc6745e96f7ca9/cad_bench/functional_bench.py)
- Confidence: Medium
- Caveats: The finding is limited to the reviewed distribution.
- Basis: Static inspection of pinned first-party source and supported runtime wiring.

### Absence scope

- Surfaces inspected: Installed design loop, reference and component inputs, evaluation scripts and optional viewer repair.
- Plausible first-party paths checked: Checked reference-to-design feedback, recurring findings, and workflow comparison tooling.
- Why no material first-party path remains: Those inputs change a design or measure an experiment. No productized adoption route changes future harness capability on that basis.

## S5 — Policy and identity

- State: —
- Function: Resolve the harness's ultimate policy or identity questions.
- Disturbance / variety regulated: A proposed design may exceed the authority supplied by the current agreement.
- Decisive decision or feedback right: No shipped function-specific decision established.
- Decision owner: No corresponding owner in the assessed boundary.
- Supporting / enforcement mechanisms: The installer and skill encode static defaults; human approval governs design costs and exceptions.
- Closure path: No qualifying closed feedback path established.
- Why this is / is not agent-owned: Setting a project brief or declaring an advisory check governs the current job but does not return a changed ultimate policy for the harness.
- Evidence: [AGENTS.md](https://github.com/wilsonchenghy/prometheus-cad-harness/blob/7ef6d599055d870c79eae2a344cc6745e96f7ca9/AGENTS.md), [.claude/skills/prometheus-cad/SKILL.md](https://github.com/wilsonchenghy/prometheus-cad-harness/blob/7ef6d599055d870c79eae2a344cc6745e96f7ca9/.claude/skills/prometheus-cad/SKILL.md), [occ_services/check_plan.py](https://github.com/wilsonchenghy/prometheus-cad-harness/blob/7ef6d599055d870c79eae2a344cc6745e96f7ca9/occ_services/check_plan.py), [install.sh](https://github.com/wilsonchenghy/prometheus-cad-harness/blob/7ef6d599055d870c79eae2a344cc6745e96f7ca9/install.sh)
- Confidence: Medium
- Caveats: The finding is limited to the reviewed distribution.
- Basis: Static inspection of pinned first-party source and supported runtime wiring.

### Absence scope

- Surfaces inspected: Human/agent design instructions, check-level declarations and installer/skill.
- Plausible first-party paths checked: Checked cost decisions, optional edit gates, switched check tiers and installation settings.
- Why no material first-party path remains: The person governs job-level commitments. No first-party authority route resolves changes to the overall harness mandate or policy.

## Recursion

The design project forms the assessed recursion. Builders and external CAD tools execute artifact-level operations without separate organizational ownership.

## Variety and escalation

Geometry and check signals return to the editor. The person can intervene through the shipped viewer and change which current design commitments proceed.

## Evidence gaps

No live model calls, mechanical builds or physical validations were performed. The independent review result is scoped to the shipped constructor and does not establish that the ordinary installed skill uses it.
