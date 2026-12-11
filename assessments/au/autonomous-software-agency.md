---
harness_id: autonomous-software-agency
project_name: Autonomous Software Agency
repository: https://github.com/ArjunKheni/autonomous-software-agency
review_ref: b107d2bac6aa0d5d972cff518eb2d9b69ecef1ac
reviewed_at: 2026-12-11
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: —
autonomy_s3: P
autonomy_s3_star: A
autonomy_s4: A
autonomy_s5: —
---
# Autonomous Software Agency

## Review boundary

- System in focus: The first-party daily project delivery organization and its persistent roster on the agency’s working tree.
- Purpose and identity: Discover and deliver small software projects while checking release readiness and regulating the active roster.
- Relevant environment: Public discovery feeds, local project workspace, model provider or local CLI, operator and output repository.
- Standard-distribution boundary: Python daily driver, provider router, tool/file binding, project ledger, verification and role replacement. Configured release path is considered as a gate, without running it.
- Credited operating / distribution surfaces: Supported non-mock daily roles, direct read-only review, recurring discovery and owner-operated staffing decisions.
- Adjacent first-party surfaces excluded from ownership: Demo backends and showcase claims as evidence of live agents; generated role catalog entries absent from the actual driver; external host installers, store workflow deployment, provider internals and third-party project operations.
- First-party operating / deployment modes considered: Real provider-backed repeated daily run, optional publish mode, operator scorecard and explicit manual staffing. Mock flow is inspected only as a boundary exclusion.
- Recursion level: Daily studio and its scoped role calls. Each nominal division is not assumed to be a separate viable organization.
- Reviewed revision: b107d2bac6aa0d5d972cff518eb2d9b69ecef1ac
- Observation date: 2026-12-11
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The daily Python entry point runs a staged scout-to-product pipeline, selecting model backends through a provider router. Actual model roles are invoked as needed with read or write scope. The ledger records claimed roster assignments and real stage delivery; HR accumulates attributed outcomes and loads replacement roles for later runs. [orchestrator/run_daily.py:26–33](https://github.com/ArjunKheni/autonomous-software-agency/blob/b107d2bac6aa0d5d972cff518eb2d9b69ecef1ac/orchestrator/run_daily.py#L26-L33), [orchestrator/run_daily.py:72–102](https://github.com/ArjunKheni/autonomous-software-agency/blob/b107d2bac6aa0d5d972cff518eb2d9b69ecef1ac/orchestrator/run_daily.py#L72-L102), [orchestrator/llm.py:81–125](https://github.com/ArjunKheni/autonomous-software-agency/blob/b107d2bac6aa0d5d972cff518eb2d9b69ecef1ac/orchestrator/llm.py#L81-L125), [orchestrator/run_daily.py:345–365](https://github.com/ArjunKheni/autonomous-software-agency/blob/b107d2bac6aa0d5d972cff518eb2d9b69ecef1ac/orchestrator/run_daily.py#L345-L365), [docs/HIRE-AND-FIRE.md:7–21](https://github.com/ArjunKheni/autonomous-software-agency/blob/b107d2bac6aa0d5d972cff518eb2d9b69ecef1ac/docs/HIRE-AND-FIRE.md#L7-L21)

## Operational model

Scout roles generate candidate products. A model panel scores alternatives, the runtime applies weights, and the top choice enters planning, design and build. Separate models write code and tests, with outcomes returned from validation and review. HR can replace a role holder without changing the daily production responsibility of the role.

## S1 — Operations

- State: A
- Function: Produce project designs, software implementations, tests and supporting release documentation.
- Disturbance / variety regulated: Different opportunities, designs, failures and validation feedback call for different changes in the workspace.
- Decisive decision or feedback right: Choose the implementation, tests and repair content for the selected project.
- Decision owner: Model roles called by the first-party daily driver, particularly design, engineering and QA.
- Supporting / enforcement mechanisms: Read/write context, native CLI and constrained file protocol, allowed workspace scope, test and reporting runners.
- Closure path: Model-selected changes reach the project workspace; missing outputs and failed checks return to the relevant role or stop the run; accepted output can enter publishing.
- Boundary reachability: The normal auto/Claude backend can invoke the real model roles and persist their work. The mock path is distinct.
- Why this is / is not agent-owned: The scripted stage runs and gates cannot generate context-specific implementations on their own. The model determines the design and concrete file outputs.
- Evidence: [orchestrator/run_daily.py:72–91](https://github.com/ArjunKheni/autonomous-software-agency/blob/b107d2bac6aa0d5d972cff518eb2d9b69ecef1ac/orchestrator/run_daily.py#L72-L91), [orchestrator/run_daily.py:211–234](https://github.com/ArjunKheni/autonomous-software-agency/blob/b107d2bac6aa0d5d972cff518eb2d9b69ecef1ac/orchestrator/run_daily.py#L211-L234), [orchestrator/run_daily.py:257–278](https://github.com/ArjunKheni/autonomous-software-agency/blob/b107d2bac6aa0d5d972cff518eb2d9b69ecef1ac/orchestrator/run_daily.py#L257-L278), [orchestrator/llm.py:81–125](https://github.com/ArjunKheni/autonomous-software-agency/blob/b107d2bac6aa0d5d972cff518eb2d9b69ecef1ac/orchestrator/llm.py#L81-L125), [orchestrator/fileproto.py:60–72](https://github.com/ArjunKheni/autonomous-software-agency/blob/b107d2bac6aa0d5d972cff518eb2d9b69ecef1ac/orchestrator/fileproto.py#L60-L72)
- Basis: structural
- Confidence: high
- Caveats: README roster size and demo/generated artifacts do not count as independently running production units.

## S2 — Coordination

- State: —
- Function: A distinct inter-role anti-interference function was investigated in the actual daily driver.
- Disturbance / variety regulated: Potential conflicting writes or contradictory commitments across design, engineering and QA roles.
- Decisive decision or feedback right: No independent coordination decision path adjusts the relationship between interfering production units.
- Decision owner: The stage order and role scopes are fixed by developer configuration; role models own their work products.
- Supporting / enforcement mechanisms: Pipeline stage sequence, handoff briefs, roster and ledger task ownership, current quality corrections.
- Closure path: Planning assignments enter ledger rows. The driver invokes selected roles directly and marks ledger tasks from the corresponding fixed stages. Test failures revise the current product through a repair call.
- Why this is / is not agent-owned: Serial handoff and product correction do not expose a decision over inter-unit disturbance such as reciprocal work, conflicting authority or competing commitments.
- Evidence: [orchestrator/run_daily.py:195–234](https://github.com/ArjunKheni/autonomous-software-agency/blob/b107d2bac6aa0d5d972cff518eb2d9b69ecef1ac/orchestrator/run_daily.py#L195-L234), [orchestrator/run_daily.py:247–278](https://github.com/ArjunKheni/autonomous-software-agency/blob/b107d2bac6aa0d5d972cff518eb2d9b69ecef1ac/orchestrator/run_daily.py#L247-L278), [orchestrator/llm.py:116–138](https://github.com/ArjunKheni/autonomous-software-agency/blob/b107d2bac6aa0d5d972cff518eb2d9b69ecef1ac/orchestrator/llm.py#L116-L138), [docs/PIPELINE.md:8–21](https://github.com/ArjunKheni/autonomous-software-agency/blob/b107d2bac6aa0d5d972cff518eb2d9b69ecef1ac/docs/PIPELINE.md#L8-L21)
- Basis: structural
- Confidence: high
- Caveats: Role description or external installation templates do not show reachability in the assessed pipeline.

### Absence scope

- Surfaces inspected: Daily dispatch, plan/ledger write and role calls, shared project checks, provider handoff and role documentation.
- Plausible first-party paths checked: Plan-driven delegation, conflict between QA and implementation assignments, handoff retrial or peer arbitration.
- Why no material first-party path remains: The plan has a reporting destination, while role execution follows fixed stage calls. Failure feedback repairs the output, and provider fallback retries the same task. No cross-unit intervention loop is supplied.

## S3 — Inside-and-now control

- State: P
- Function: Regulate current production staffing using attributable outcomes across the organization’s invoked roles.
- Disturbance / variety regulated: Repeated failures, protected role incidents, and different consequences for distinct stages and providers.
- Decisive decision or feedback right: Review the portfolio scorecards and decide whether to override a protected or otherwise active role appointment.
- Decision owner: Human agency operator in the supported scorecard and manual replacement mode.
- Supporting / enforcement mechanisms: Stage outcome attribution, performance records, rule-based thresholds, escalation for protected executives, archive/override generation and resolver.
- Closure path: A protected role appears as needs-human and retains its appointment until the owner acts. A manual selection archives that holder, generates a successor and causes later role invocations to resolve to it.
- Boundary reachability: The ordinary driver persists scorecards even after blocked runs. The first-party operator command writes the replacement state the next driver loads.
- Whole-system current view: The aggregate performance board and stage ledger cover invoked production, evaluation and support roles, including stage-attributed streak and event history.
- Current-control decision scope: Keep or replace an incumbent in a current operational responsibility. The operator’s judgment can override fixed review consequences.
- Why this is / is not agent-owned: Automatic dismissal and model-tier advancement follow a fixed table. Model-authored assignments are ledger material and the CEO memo is logged, while actual staffed roles change through policy or authorized parent choice.
- Evidence: [orchestrator/run_daily.py:72–91](https://github.com/ArjunKheni/autonomous-software-agency/blob/b107d2bac6aa0d5d972cff518eb2d9b69ecef1ac/orchestrator/run_daily.py#L72-L91), [orchestrator/run_daily.py:195–234](https://github.com/ArjunKheni/autonomous-software-agency/blob/b107d2bac6aa0d5d972cff518eb2d9b69ecef1ac/orchestrator/run_daily.py#L195-L234), [orchestrator/run_daily.py:345–356](https://github.com/ArjunKheni/autonomous-software-agency/blob/b107d2bac6aa0d5d972cff518eb2d9b69ecef1ac/orchestrator/run_daily.py#L345-L356), [orchestrator/hr.py:107–145](https://github.com/ArjunKheni/autonomous-software-agency/blob/b107d2bac6aa0d5d972cff518eb2d9b69ecef1ac/orchestrator/hr.py#L107-L145), [orchestrator/hr.py:151–179](https://github.com/ArjunKheni/autonomous-software-agency/blob/b107d2bac6aa0d5d972cff518eb2d9b69ecef1ac/orchestrator/hr.py#L151-L179), [orchestrator/hr.py:210–251](https://github.com/ArjunKheni/autonomous-software-agency/blob/b107d2bac6aa0d5d972cff518eb2d9b69ecef1ac/orchestrator/hr.py#L210-L251), [docs/HIRE-AND-FIRE.md:15–21](https://github.com/ArjunKheni/autonomous-software-agency/blob/b107d2bac6aa0d5d972cff518eb2d9b69ecef1ac/docs/HIRE-AND-FIRE.md#L15-L21), [docs/HIRE-AND-FIRE.md:37–46](https://github.com/ArjunKheni/autonomous-software-agency/blob/b107d2bac6aa0d5d972cff518eb2d9b69ecef1ac/docs/HIRE-AND-FIRE.md#L37-L46)
- Basis: structural
- Confidence: high
- Caveats: The protected role decision is covered as current staffing while responsibility and reporting relationships are inherited. Fixed thresholds supply no autonomous model-owned HR role.

## S3* — Complementary audit

- State: A
- Function: Inspect actual project artifacts independently of the producing engineer’s stage report.
- Disturbance / variety regulated: An apparently completed project may fail release-readiness conditions overlooked by its producer or ordinary tests.
- Decisive decision or feedback right: Read the built project, select and characterize material findings and return them as release-gating evidence.
- Decision owner: Separately invoked read-only reviewer model. The pipeline enforces the returned findings with objective checks and engineering repair.
- Supporting / enforcement mechanisms: Workspace-scoped review inputs, separate read tools or source listing, severity parser, deterministic gate and repeated checks.
- Closure path: Blocking findings return to engineering and trigger a second independent review. Remaining blockers cause termination before publication.
- Boundary reachability: The standard production security stage starts the reviewer against the built workspace independently of the engineer call. It can read actual files in the scoped backend mode.
- Claim being audited: The built project is fit to progress from the ordinary build and test stages into release.
- Ordinary reporting path: Engineer deliverables, completion record and regular test output.
- Complementary access path: Separate role receives read-only access to the project workspace or an independent source listing, and returns direct findings.
- Independence boundary: Distinct model invocation and role scope with direct access. The producing role does not supply or control the reviewer’s judgment.
- Who acts on findings: The deterministic gate invokes the engineer to correct blocking findings and stops release when they remain.
- Why this is / is not agent-owned: The review model chooses which observations are material. Deterministic severity handling and regular test runners implement controls, but do not own that judgment.
- Evidence: [orchestrator/run_daily.py:26–30](https://github.com/ArjunKheni/autonomous-software-agency/blob/b107d2bac6aa0d5d972cff518eb2d9b69ecef1ac/orchestrator/run_daily.py#L26-L30), [orchestrator/run_daily.py:279–314](https://github.com/ArjunKheni/autonomous-software-agency/blob/b107d2bac6aa0d5d972cff518eb2d9b69ecef1ac/orchestrator/run_daily.py#L279-L314), [orchestrator/llm.py:56–79](https://github.com/ArjunKheni/autonomous-software-agency/blob/b107d2bac6aa0d5d972cff518eb2d9b69ecef1ac/orchestrator/llm.py#L56-L79), [orchestrator/llm.py:81–97](https://github.com/ArjunKheni/autonomous-software-agency/blob/b107d2bac6aa0d5d972cff518eb2d9b69ecef1ac/orchestrator/llm.py#L81-L97), [orchestrator/fileproto.py:28–43](https://github.com/ArjunKheni/autonomous-software-agency/blob/b107d2bac6aa0d5d972cff518eb2d9b69ecef1ac/orchestrator/fileproto.py#L28-L43)
- Basis: structural
- Confidence: high
- Caveats: The workspace access path varies by backend. For text-only providers it is a bounded file listing, not interactive inspection of all files.

## S4 — Outside-and-then intelligence

- State: A
- Function: Reconsider the agency’s future product portfolio from current markets and technical opportunities.
- Disturbance / variety regulated: Changing public problems, new projects/services and alternative product directions with distinct impact, feasibility, novelty and distribution.
- Decisive decision or feedback right: Synthesize prospective offerings from external signals and provide the discretionary assessment values used to select the next product direction.
- Decision owner: Scout and ranking models under the agency’s fixed decision criteria.
- Supporting / enforcement mechanisms: Public discovery queries or bounded source tools, past release history, emitted candidate evidence, deterministic weighted selection and project planning.
- Closure path: The project with highest model-derived score becomes the actual design/build commitment, then enters the product history for subsequent opportunity reviews.
- Boundary reachability: The normal repeating daily driver routes public-source options through model score fields that are consumed by the following build stages.
- External distinction: Recent public applications, repository signals and user pain points expose potential gaps and adoption opportunities.
- Future / prospective distinction: Candidate product concepts are assessed before production for feasibility and expected user impact and distribution.
- Adaptation option generated: Alternative new products or tool directions with audience, pitch, evidence and comparative scores.
- Path back into current capability / S3: Weighted ranking selects the idea to which the next development and verification resources are committed. Completed products change portfolio history for the next cycle.
- Why this is / is not agent-owned: Weights are predetermined but the model proposes alternatives and differentiates them. Removing those model judgments removes the evidenced adaptation loop; the CEO memo is only recorded.
- Evidence: [orchestrator/run_daily.py:26–33](https://github.com/ArjunKheni/autonomous-software-agency/blob/b107d2bac6aa0d5d972cff518eb2d9b69ecef1ac/orchestrator/run_daily.py#L26-L33), [orchestrator/run_daily.py:142–199](https://github.com/ArjunKheni/autonomous-software-agency/blob/b107d2bac6aa0d5d972cff518eb2d9b69ecef1ac/orchestrator/run_daily.py#L142-L199), [orchestrator/run_daily.py:211–228](https://github.com/ArjunKheni/autonomous-software-agency/blob/b107d2bac6aa0d5d972cff518eb2d9b69ecef1ac/orchestrator/run_daily.py#L211-L228), [orchestrator/run_daily.py:357–362](https://github.com/ArjunKheni/autonomous-software-agency/blob/b107d2bac6aa0d5d972cff518eb2d9b69ecef1ac/orchestrator/run_daily.py#L357-L362), [orchestrator/llm.py:81–93](https://github.com/ArjunKheni/autonomous-software-agency/blob/b107d2bac6aa0d5d972cff518eb2d9b69ecef1ac/orchestrator/llm.py#L81-L93), [orchestrator/sources.py:19–35](https://github.com/ArjunKheni/autonomous-software-agency/blob/b107d2bac6aa0d5d972cff518eb2d9b69ecef1ac/orchestrator/sources.py#L19-L35)
- Basis: structural
- Confidence: medium
- Caveats: Credit is limited to adaptive product-portfolio selection on a daily horizon. Fixed lesson thresholds and model selection fallbacks are not the S4 witness.

## S5 — Policy and identity

- State: —
- Function: Ultimate authority to alter the organization’s identity or purpose was checked in daily executive, roster and release surfaces.
- Disturbance / variety regulated: Potential conflict between strategic intent, operational staffing and release constraints.
- Decisive decision or feedback right: No product-level identity or ultimate-policy decision is exercised through a first-party agent or parent loop at this boundary.
- Decision owner: Developer-authored mission and standing rules constrain operation. The operator can make bounded staffing and release choices.
- Supporting / enforcement mechanisms: Generated role hierarchy, protected executive role policy, logged CEO memo and documented publication gates.
- Closure path: The memo is logged after the candidate has already been selected. Manual HR substitutes the holder within an existing role. Release routes enforce configuration and content requirements for individual outcomes.
- Why this is / is not agent-owned: The cited executive actors do not decide and return a change to the agency’s ultimate policy. Static configuration and product-level release gates do not show this function.
- Evidence: [orchestrator/run_daily.py:185–210](https://github.com/ArjunKheni/autonomous-software-agency/blob/b107d2bac6aa0d5d972cff518eb2d9b69ecef1ac/orchestrator/run_daily.py#L185-L210), [orchestrator/run_daily.py:326–356](https://github.com/ArjunKheni/autonomous-software-agency/blob/b107d2bac6aa0d5d972cff518eb2d9b69ecef1ac/orchestrator/run_daily.py#L326-L356), [orchestrator/hr.py:182–206](https://github.com/ArjunKheni/autonomous-software-agency/blob/b107d2bac6aa0d5d972cff518eb2d9b69ecef1ac/orchestrator/hr.py#L182-L206), [orchestrator/hr.py:216–236](https://github.com/ArjunKheni/autonomous-software-agency/blob/b107d2bac6aa0d5d972cff518eb2d9b69ecef1ac/orchestrator/hr.py#L216-L236), [.github/workflows/store-release.yml:1–35](https://github.com/ArjunKheni/autonomous-software-agency/blob/b107d2bac6aa0d5d972cff518eb2d9b69ecef1ac/.github/workflows/store-release.yml#L1-L35)
- Basis: structural
- Confidence: high
- Caveats: Organization-level maintainer repository governance is adjacent to the daily execution system.

### Absence scope

- Surfaces inspected: Executive role routing, CEO memo, performance-policy file and override logic, publication and store release gates.
- Plausible first-party paths checked: Whether go/no-go memo binds build; whether protected role intervention changes ultimate authority; whether manual launch selects an organization policy.
- Why no material first-party path remains: Memo only enters the ledger; successors inherit level and relationship; release acts on one selected product. No shipped identity or ultimate-policy return loop remains.

## Recursion

The driver invokes concrete role contexts within one organization and maps them to a roster hierarchy. Invocation scopes and role templates do not establish independently viable nested organizations.

## Variety and escalation

Workspace scope, model-provider fallback, repeatable validations and HR escalation attenuate failures. Fixed thresholds and cost controls are enforcement mechanisms. Unsupported backend modes and mock output do not establish real agency behaviour.

## Evidence gaps

Static assessment of the pinned tree. No provider, daily publication, external testing or generated project execution was performed. Marketing and roster counts were not treated as operating evidence.
