---
harness_id: decepticon
project_name: Decepticon
repository: https://github.com/BitterSecurity/Decepticon
review_ref: 55871d737d5026311b67aa52b0cf9576b0931855
reviewed_at: 2026-12-27
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: A
autonomy_s3: A
autonomy_s3_star: A
autonomy_s4: —
autonomy_s5: —
---

# Decepticon

## Review boundary

- System in focus: A single operator-authorized engagement, with a controlling agent, delegated specialists and a versioned work plan.
- Purpose and identity: Produce an evidence-backed account of completed, unresolved and invalidated work within an approved mandate.
- Relevant environment: The commissioning operator, the material being assessed, evidence in the shared workspace, available services and inference capacity.
- Standard-distribution boundary: The open Python agent assembly and the Quantum runtime in the same source revision, with separate evidence for each. The source checkout and an installed release can have different runtimes.
- Credited operating / distribution surfaces: The standard role registry, specialist graphs, objective ledger, delegation checks, evidence review and report handoff. The resource example applies only when its integration is available.
- Adjacent first-party surfaces excluded from ownership: The desktop preview, migration plans, developer tooling, benchmarks and test fixtures. The revocation test corroborates behavior but owns no decision.
- First-party operating / deployment modes considered: The documented Python distribution and the source Compose runtime. Optional planning, local observation and individual human approvals were checked as possible alternative paths.
- Recursion level: One engagement. A separate conversation, role name or runtime process does not define another viable organization.
- Reviewed revision: [55871d737d5026311b67aa52b0cf9576b0931855](https://github.com/BitterSecurity/Decepticon/tree/55871d737d5026311b67aa52b0cf9576b0931855).
- Observation date: 2026-12-27
- Generated Profile version: `0.2.4`
- Generated Methodology version: `0.3.8`
- Current Profile version: `0.2.4`
- Current Methodology version: `0.3.8`

## Repository architecture

The repository distinguishes its published Python distribution from the Quantum server selected in source Compose. The runtime contract still records compatibility gaps. A preview desktop request therefore cannot supply a missing authority path in the standard clients.

The controller keeps an objective graph with owners, evidence dependencies and a revision. Specialists get distinct contexts and return evidence. Planning artifacts, execution state, findings and reports have separate owners. The coordinator receives an updated work view on later turns.

## Operational model

A specialist owns a local conclusion. The coordinating agent decides whether a dependency remains credible and whether the whole engagement should change course. When the evidence workflow calls for independent judgment, a different role can contest a recorded conclusion before the reporter uses it.

## S1 — Operations

- State: A
- Function: Resolve a delegated objective and return a bounded, attributable conclusion.
- Disturbance / variety regulated: An observation may be inconclusive or evidence may be unavailable.
- Decisive decision or feedback right: Choose what to examine next, decide whether the evidence is adequate and report limitations.
- Decision owner: The model-backed specialist assigned to the objective.
- Supporting / enforcement mechanisms: The role registry constructs the worker. A bound workspace and transcript carry observations and outcomes.
- Closure path: The specialist records its result or blocker. The controller reads the returned evidence and updates the work graph before proceeding.
- Why this is / is not agent-owned: The plan can determine who receives work, but it cannot supply a specialist’s judgment that the available evidence is insufficient.
- Boundary reachability: The Python controller discovers role specifications, including the analyst, and constructs their graphs. Quantum separately assembles a delegation layer and plan controls.
- Evidence: [distribution distinction](https://github.com/BitterSecurity/Decepticon/blob/55871d737d5026311b67aa52b0cf9576b0931855/docs/architecture/runtime-contract.md#L22-L36), [specialist lifecycle](https://github.com/BitterSecurity/Decepticon/blob/55871d737d5026311b67aa52b0cf9576b0931855/docs/engagement-workflow.md#L64-L74), [artifact ownership](https://github.com/BitterSecurity/Decepticon/blob/55871d737d5026311b67aa52b0cf9576b0931855/docs/engagement-workflow.md#L85-L96), [discovery and binding](https://github.com/BitterSecurity/Decepticon/blob/55871d737d5026311b67aa52b0cf9576b0931855/packages/decepticon/decepticon/agents/standard/decepticon.py#L163-L195), [analyst creation](https://github.com/BitterSecurity/Decepticon/blob/55871d737d5026311b67aa52b0cf9576b0931855/packages/decepticon/decepticon/agents/standard/analyst.py#L142-L178), [analyst membership](https://github.com/BitterSecurity/Decepticon/blob/55871d737d5026311b67aa52b0cf9576b0931855/packages/decepticon/decepticon/agents/standard/analyst.py#L191-L205), [decision and return](https://github.com/BitterSecurity/Decepticon/blob/55871d737d5026311b67aa52b0cf9576b0931855/packages/decepticon/decepticon/agents/prompts/standard/analyst.md#L12-L26), [Quantum assembly](https://github.com/BitterSecurity/Decepticon/blob/55871d737d5026311b67aa52b0cf9576b0931855/runtime/quantum-agent/src/agent.rs#L281-L319).
- Basis: structural
- Confidence: high
- Caveats: An optional role that fails to load cannot serve as a witness in that deployment.

## S2 — Coordination

- State: A
- Function: Prevent one work unit’s withdrawn evidence from silently supporting another unit’s conclusion.
- Disturbance / variety regulated: A previously valid input is disproved while dependent work is already running or recorded complete.
- Decisive decision or feedback right: Judge whether the shared fact should be withdrawn and decide what to reconsider after invalidation.
- Decision owner: The coordinating agent makes the evidence and reassignment decisions. The graph computes their consequences.
- Supporting / enforcement mechanisms: The runtime records the reason, follows dependency edges, preserves alternatives and rejects stale or unsupported assignments.
- Closure path: The next controller turn receives the revised graph. Affected work cannot proceed on the old premise. The controller can retry it against valid evidence or cancel it.
- Why this is / is not agent-owned: Propagation follows fixed rules. It is the agent that judges the change of evidence, invokes withdrawal and chooses a new disposition.
- Boundary reachability: The Python plan instructions and dispatcher share the versioned state. Quantum also registers the withdrawal operation and checks prerequisites before delegation.
- Distinct S1 units: A specialist producing a recorded fact and another specialist whose objective depends on it.
- Inter-S1 disturbance: Downstream work retains an obsolete dependency even after its producer’s evidence has been overturned.
- Attenuating coordination relation: Withdrawal blocks affected consumers transitively and preserves unrelated work and a consumer with another satisfied prerequisite.
- Feedback into subsequent S1 behaviour: Revised readiness is injected on the next turn. The dispatcher checks the current owner, revision and prerequisites before any subsequent assignment.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: An already completed result can lose standing after its input is withdrawn. Ordinary ordering of task starts cannot account for this correction.
- Evidence: [relationship and invalidation](https://github.com/BitterSecurity/Decepticon/blob/55871d737d5026311b67aa52b0cf9576b0931855/docs/red-team/opplan-dag.md#L9-L21), [agent responsibility](https://github.com/BitterSecurity/Decepticon/blob/55871d737d5026311b67aa52b0cf9576b0931855/packages/decepticon/decepticon/middleware/opplan.py#L236-L268), [recorded consequences](https://github.com/BitterSecurity/Decepticon/blob/55871d737d5026311b67aa52b0cf9576b0931855/packages/decepticon/decepticon/tools/opplan.py#L858-L953), [next-turn state](https://github.com/BitterSecurity/Decepticon/blob/55871d737d5026311b67aa52b0cf9576b0931855/packages/decepticon/decepticon/middleware/opplan.py#L729-L791), [dispatch check](https://github.com/BitterSecurity/Decepticon/blob/55871d737d5026311b67aa52b0cf9576b0931855/packages/decepticon/decepticon/middleware/opplan_dispatch.py#L53-L89), [Quantum registration](https://github.com/BitterSecurity/Decepticon/blob/55871d737d5026311b67aa52b0cf9576b0931855/runtime/quantum-agent/src/agent.rs#L298-L316), [selective propagation](https://github.com/BitterSecurity/Decepticon/blob/55871d737d5026311b67aa52b0cf9576b0931855/runtime/quantum-agent/src/opplan/fact/revoke.rs#L76-L115), [independent alternative retained](https://github.com/BitterSecurity/Decepticon/blob/55871d737d5026311b67aa52b0cf9576b0931855/runtime/quantum-agent/src/opplan/fact/revoke/tests.rs#L62-L88), [Quantum dispatch](https://github.com/BitterSecurity/Decepticon/blob/55871d737d5026311b67aa52b0cf9576b0931855/runtime/quantum-agent/src/opplan/dispatch.rs#L275-L284).
- Basis: structural
- Confidence: medium
- Caveats: The finding is limited to declared dependencies in versioned plans. It does not imply immediate termination of every in-flight process.

## S3 — Inside-and-now control

- State: A
- Function: Reconcile remaining objectives and commitments for the whole engagement.
- Disturbance / variety regulated: A specialist returns new information that can remove the need for work or keep a shared resource necessary.
- Decisive decision or feedback right: Revise the outstanding graph and decide whether to retain a shared resource based on remaining commitments.
- Decision owner: The engagement’s coordinating agent.
- Supporting / enforcement mechanisms: Plan revision checks protect current work. A separate service applies resource changes when connected. Budget enforcement remains a constraint.
- Closure path: The controller commits a revised set of objectives and later selects work from its updated view. The optional resource path keeps or releases capacity after a specialist returns.
- Why this is / is not agent-owned: A revision check can reject a stale write, but it cannot judge which pending objectives are still worthwhile.
- Boundary reachability: The Python factory mounts the plan machinery and conditionally exposes resource control. Quantum separately registers plan revisions and supplies status to the model.
- Whole-system current view: A revisioned plan covers outstanding, active, blocked and resolved work. The root receives a refreshed status block along with specialist returns.
- Current-control decision scope: Revise pending commitments in response to results and govern the continued use of resources across objectives.
- Evidence: [controller mandate](https://github.com/BitterSecurity/Decepticon/blob/55871d737d5026311b67aa52b0cf9576b0931855/packages/decepticon/decepticon/agents/prompts/standard/decepticon.md#L1-L9), [whole-plan revision](https://github.com/BitterSecurity/Decepticon/blob/55871d737d5026311b67aa52b0cf9576b0931855/packages/decepticon/decepticon/middleware/opplan.py#L174-L187), [status returned](https://github.com/BitterSecurity/Decepticon/blob/55871d737d5026311b67aa52b0cf9576b0931855/packages/decepticon/decepticon/middleware/opplan.py#L760-L791), [conditional resource binding](https://github.com/BitterSecurity/Decepticon/blob/55871d737d5026311b67aa52b0cf9576b0931855/packages/decepticon/decepticon/agents/standard/decepticon.py#L197-L225), [shared resource decision](https://github.com/BitterSecurity/Decepticon/blob/55871d737d5026311b67aa52b0cf9576b0931855/packages/decepticon/decepticon/agents/prompts/standard/decepticon.md#L93-L98), [Quantum work view](https://github.com/BitterSecurity/Decepticon/blob/55871d737d5026311b67aa52b0cf9576b0931855/runtime/quantum-agent/src/opplan/status.rs#L47-L86), [Quantum graph editing](https://github.com/BitterSecurity/Decepticon/blob/55871d737d5026311b67aa52b0cf9576b0931855/runtime/quantum-agent/src/agent.rs#L298-L318), [standard middleware selection](https://github.com/BitterSecurity/Decepticon/blob/55871d737d5026311b67aa52b0cf9576b0931855/packages/decepticon/decepticon/agents/middleware_slots.py#L506-L528), [optional steering hook](https://github.com/BitterSecurity/Decepticon/blob/55871d737d5026311b67aa52b0cf9576b0931855/packages/decepticon/decepticon/middleware/operator_steering.py#L159-L171), [Quantum guidance interface](https://github.com/BitterSecurity/Decepticon/blob/55871d737d5026311b67aa52b0cf9576b0931855/runtime/quantum-agent/src/steering.rs#L128-L138).
- Basis: structural
- Confidence: medium
- Caveats: The plan decision is independent of the optional resource integration. The Python guidance hook can inject a message, but the default slot map does not show that hook. Queuing or acknowledging guidance in Quantum also leaves open who commits a whole-plan change. A distinct parent control mode remains unestablished.

## S3* — Complementary audit

- State: A
- Function: Obtain a judgment that can reverse the producing specialist’s recorded conclusion.
- Disturbance / variety regulated: An apparently settled conclusion may rest on evidence that fails to distinguish competing explanations.
- Decisive decision or feedback right: Decide whether the claim is supported, refuted or still unresolved on the underlying evidence.
- Decision owner: The separately appointed finding verifier. The reporter consumes the verdict.
- Supporting / enforcement mechanisms: Role discovery, artifact references, revision identity and status fields keep the review attached to the relevant claim.
- Closure path: The verifier writes a reasoned status. The reporter must respect that disposition. A changed candidate requires a renewed handoff in the Python path.
- Why this is / is not agent-owned: The verifier can reach a different conclusion from the author. The status field only carries that decision.
- Boundary reachability: The standard Python distribution registers separate verification and reporting roles under the coordinator. The source runtime embeds the corresponding role instructions. The positive claim relies on the registered Python path.
- Claim being audited: The specific conclusion supported by a recorded finding, including a negative conclusion.
- Ordinary reporting path: A specialist returns a result and points to saved evidence.
- Complementary access path: The verifier receives a separate assignment with access to the underlying artifact and evidence and can challenge the original interpretation.
- Independence boundary: The reviewer is distinct from the original author and can record disagreement. The shared workspace and provider can still produce correlated errors.
- Who acts on findings: The reporter keeps an unresolved item out of confirmed results. The controller reconciles the returned status before closure.
- Evidence: [role registration](https://github.com/BitterSecurity/Decepticon/blob/55871d737d5026311b67aa52b0cf9576b0931855/packages/decepticon/pyproject.toml#L177-L183), [separate reviewer](https://github.com/BitterSecurity/Decepticon/blob/55871d737d5026311b67aa52b0cf9576b0931855/packages/decepticon/decepticon/agents/standard/finding_verifier.py#L19-L29), [reviewer mandate](https://github.com/BitterSecurity/Decepticon/blob/55871d737d5026311b67aa52b0cf9576b0931855/packages/decepticon/decepticon/agents/prompts/standard/finding_verifier.md#L1-L11), [judgment categories](https://github.com/BitterSecurity/Decepticon/blob/55871d737d5026311b67aa52b0cf9576b0931855/packages/decepticon/decepticon/agents/prompts/standard/finding_verifier.md#L35-L44), [reporting constraint](https://github.com/BitterSecurity/Decepticon/blob/55871d737d5026311b67aa52b0cf9576b0931855/packages/decepticon/decepticon/agents/prompts/standard/finding_reporter.md#L8-L25), [version-bound return](https://github.com/BitterSecurity/Decepticon/blob/55871d737d5026311b67aa52b0cf9576b0931855/packages/decepticon/decepticon/agents/prompts/standard/decepticon.md#L114-L127), [Quantum prompt selection](https://github.com/BitterSecurity/Decepticon/blob/55871d737d5026311b67aa52b0cf9576b0931855/runtime/quantum-agent/src/agent/prompt.rs#L19-L28).
- Basis: structural
- Confidence: high
- Caveats: Credit is limited to the independent evidence path. A routine quality check, a second role label or a draft status alone would be insufficient.

## S4 — Outside-and-then intelligence

- State: —
- Function: Develop future capability options from environmental change and return them to present control.
- Disturbance / variety regulated: The project discusses future changes, updates its knowledge catalog and can observe the current environment.
- Decisive decision or feedback right: Choose between prospective capability responses and negotiate adoption with engagement control.
- Decision owner: No such owner identified at this boundary.
- Supporting / enforcement mechanisms: Optional planning, current observations, bundle synchronization and the product roadmap.
- Closure path: The planner prepares material for an engagement. Catalog synchronization applies a released bundle. A proposed broader feedback loop remains future work.
- Why this is / is not agent-owned: The agents can change the current plan. No inspected agent or supported parent path closes the longer-horizon adaptation decision.
- Evidence: [planning remit](https://github.com/BitterSecurity/Decepticon/blob/55871d737d5026311b67aa52b0cf9576b0931855/docs/engagement-workflow.md#L29-L52), [mode limitations](https://github.com/BitterSecurity/Decepticon/blob/55871d737d5026311b67aa52b0cf9576b0931855/docs/engagement-workflow.md#L76-L83), [catalog synchronization](https://github.com/BitterSecurity/Decepticon/blob/55871d737d5026311b67aa52b0cf9576b0931855/docs/skillogy.md#L60-L77), [status of the broader proposal](https://github.com/BitterSecurity/Decepticon/blob/55871d737d5026311b67aa52b0cf9576b0931855/README.md#L323-L327).
- Basis: structural
- Confidence: medium
- Caveats: Maintainer-led product evolution is outside the chosen recursion.

### Absence scope

- Surfaces inspected: Planning and observation modes, the live work graph, catalog maintenance and stated roadmap.
- Plausible first-party paths checked: Adapting the current plan, incorporating a catalog update and returning observed lessons into a prospective capability choice.
- Why no material first-party path remains: The first two affect existing work or packaged content. The cross-mode capability loop is described as planned, without an established operating return path.

## S5 — Policy and identity

- State: —
- Function: Adjudicate a dispute over ultimate policy or engagement identity.
- Disturbance / variety regulated: A requested change may exceed the operator-approved mandate.
- Decisive decision or feedback right: Return an authoritative resolution of a governing conflict into the active organization.
- Decision owner: The operator supplies the initial mandate. The work controller operates within it.
- Supporting / enforcement mechanisms: Scope records, mode boundaries and optional action-level approval checkpoints.
- Closure path: A permitted action can continue. Switching conversation does not widen scope, and changing the underlying authorization remains a separate operator task.
- Why this is / is not agent-owned: The agent cannot replace the governing mandate through planning. An individual permission decision also does not establish parent-level policy adjudication.
- Evidence: [mandate creation](https://github.com/BitterSecurity/Decepticon/blob/55871d737d5026311b67aa52b0cf9576b0931855/docs/engagement-workflow.md#L10-L26), [limits of planning](https://github.com/BitterSecurity/Decepticon/blob/55871d737d5026311b67aa52b0cf9576b0931855/docs/engagement-workflow.md#L31-L52), [approval semantics](https://github.com/BitterSecurity/Decepticon/blob/55871d737d5026311b67aa52b0cf9576b0931855/docs/security/hitl-approval.md#L84-L103), [separate preview contract](https://github.com/BitterSecurity/Decepticon/blob/55871d737d5026311b67aa52b0cf9576b0931855/docs/architecture/runtime-contract.md#L165-L191), [distribution status](https://github.com/BitterSecurity/Decepticon/blob/55871d737d5026311b67aa52b0cf9576b0931855/README.md#L153-L160).
- Basis: structural
- Confidence: medium
- Caveats: The scope owner may resolve disputes outside the software. That would require separate evidence of return to the assessed system.

### Absence scope

- Surfaces inspected: Operator workflow, scope provisioning, planning boundaries, approvals and the separate desktop preview.
- Plausible first-party paths checked: A scope change during planning, approval of an individual request and a preview authorization record.
- Why no material first-party path remains: The active distribution enforces existing scope or handles individual actions. The preview’s records do not establish an integrated identity decision and return in the assessed runtime.

## Distributed OSS parent arrangement

Project contributors maintain the distribution and decide future releases. The operator’s engagement mandate is local. Neither establishes project-wide parent governance over every running instance.

## Self-hosted and non-human modes

The standard role bundle supports agent-led plan control. Human checkpoint behavior is optional. The review does not transfer a capability from a desktop preview to a released client or assume parity between Python and Quantum.

## Recursion

An objective tree records dependency and responsibility. It does not establish that each specialist implements a complete viable system. The unit here is the authorized engagement.

## Variety and escalation

A disproved premise changes readiness for the affected branch. Independent branches can retain their outcomes. A blocked objective is ordinary operational feedback unless a distinct exceptional route is established.

## Evidence gaps

This is a static review of one source revision, including its own description of the release split. No installed binary or remote deployment was exercised. The source does not establish that all workflows invoke an independent review or that every available operator control is wired into the same client.
