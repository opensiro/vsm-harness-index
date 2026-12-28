---
harness_id: pdlcflow
project_name: pdlcflow
repository: https://github.com/pdlc-os/pdlcflow
review_ref: b93c0db0d71adcb68b8e2ffbf079a229d31a1c9b
reviewed_at: 2026-12-19
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: —
autonomy_s3: P
autonomy_s3_star: C
autonomy_s4: P
autonomy_s5: ?
---

# pdlcflow

## Review boundary

- System in focus: One tenant's pdlcflow installed PDLC agent service, including its feature-run graphs and tenant administration, not the enterprise using its output.
- Purpose and identity: Produce and advance feature discovery, requirements, plans and delivery artifacts through a phase-based agent workflow.
- Relevant environment: Product requests, connected project repositories, user feedback, model providers and optional local workspace/tool execution.
- Standard-distribution boundary: LangGraph package, FastAPI engine and Studio, included provider and execution adapters; third-party LLM and external project teams are environment.
- Credited operating / distribution surfaces: Meta/brainstorm/build/ship/night-shift graphs, tenant admin routes, runtime LLM and scanner wiring.
- Adjacent first-party surfaces excluded from ownership: CI/nightly evals, upstream development/migration work, research roadmap, stub tests and deployment infrastructure do not independently own functions in the tenant runtime.
- First-party operating / deployment modes considered: Human-supervised tenant workflow, night-shift for a contracted non-production feature, provider-wired service with optional execution/scanning and rate limiting; offline stub is not evidence of agent decisions.
- Recursion level: Tenant PDLC operation with feature-run operational units; no claim about the tenant's business as a whole.
- Reviewed revision: b93c0db0d71adcb68b8e2ffbf079a229d31a1c9b
- Observation date: 2026-12-19
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

[README.md](https://github.com/pdlc-os/pdlcflow/blob/b93c0db0d71adcb68b8e2ffbf079a229d31a1c9b/README.md) describes a Python LangGraph runtime, FastAPI service, Studio, persisted artifacts and provider selection. [packages/pdlc-graph/pdlc_graph/graphs/meta.py](https://github.com/pdlc-os/pdlcflow/blob/b93c0db0d71adcb68b8e2ffbf079a229d31a1c9b/packages/pdlc-graph/pdlc_graph/graphs/meta.py) dispatches phase/subgraphs; agent calls are separated from deterministic rendering and human gates. [packages/pdlc-graph/pdlc_graph/graphs/night_shift.py](https://github.com/pdlc-os/pdlcflow/blob/b93c0db0d71adcb68b8e2ffbf079a229d31a1c9b/packages/pdlc-graph/pdlc_graph/graphs/night_shift.py) provides a bounded unattended construction/operation route after contract acceptance. Build's TDD loop still has simulated inputs and discarded completion output in places; the assessed operational model is not a claim that arbitrary application code is autonomously built and shipped. Tenant controls and external-provider configuration are in the installed engine. No provider-backed deployment was executed for this review.

## Operational model

Ordinary feature runs generate discovery/PRD/design artifacts by specialized model personas, with persisted phase state and subsequent gates. Feature runs are operational cells; pitches within a single cell are not automatically independent S1s. The human chooses approvals and tenant-wide constraints where exposed; deterministic graphs and gates transport/enforce these decisions.

## S1 — Operations

- State: A
- Function: Agent-driven product discovery and specification as a delivered operational artifact.
- Disturbance / variety regulated: Varied feature requests, problem statements, requirements and risk context.
- Decisive decision or feedback right: Choose substantive problem, user, requirements and acceptance content from the discovery record, not merely format a fixed template.
- Decision owner: Atlas persona in the LLM-wired Graph; other role completions contribute to discovery.
- Supporting / enforcement mechanisms: LLM port, renderer, artifact store, graph routing, approval gates.
- Closure path: Discovery synthesis persists summary and updates log; define_prd uses log to draft each section and persists PRD ref which reaches approval and later phases.
- Boundary reachability: The supported provider-wired engine invokes the shipped production phase graph; the offline stub is not credited.
- Why this is / is not agent-owned: Removing the LLM leaves deterministic structure but not the same substantive product specification choices.
- Evidence: [packages/pdlc-graph/pdlc_graph/graphs/brainstorm/discover.py](https://github.com/pdlc-os/pdlcflow/blob/b93c0db0d71adcb68b8e2ffbf079a229d31a1c9b/packages/pdlc-graph/pdlc_graph/graphs/brainstorm/discover.py); [packages/pdlc-graph/pdlc_graph/graphs/brainstorm/define.py](https://github.com/pdlc-os/pdlcflow/blob/b93c0db0d71adcb68b8e2ffbf079a229d31a1c9b/packages/pdlc-graph/pdlc_graph/graphs/brainstorm/define.py); [services/pdlc-engine/app/runtime/llm_backend.py](https://github.com/pdlc-os/pdlcflow/blob/b93c0db0d71adcb68b8e2ffbf079a229d31a1c9b/services/pdlc-engine/app/runtime/llm_backend.py)
- Basis: structural
- Confidence: high
- Caveats: User gates remain for commitment; no claim that simulated TDD equals real end-to-end software engineering.

## S2 — Coordination

- State: —
- Function: No established agent-specific inter-feature coordination loop within the tenant boundary.
- Disturbance / variety regulated: Potential interference from shared dependencies and competing feature work.
- Decisive decision or feedback right: No evidenced discretionary coordination feedback between feature runs.
- Decision owner: No established autonomous coordination owner.
- Supporting / enforcement mechanisms: Wave computation, parties, shared artifacts and tenant scoping.
- Closure path: Wave kickoff and design-roundtable calls discard return values; sequencing is based on existing task dependencies, not resulting coordination judgments.
- Why this is / is not agent-owned: Neither aggregation nor deterministic scheduling makes a distinct S2 feedback owner.
- Evidence: [packages/pdlc-graph/pdlc_graph/graphs/build/loop.py](https://github.com/pdlc-os/pdlcflow/blob/b93c0db0d71adcb68b8e2ffbf079a229d31a1c9b/packages/pdlc-graph/pdlc_graph/graphs/build/loop.py); [packages/pdlc-graph/pdlc_graph/graphs/parties/orchestrator.py](https://github.com/pdlc-os/pdlcflow/blob/b93c0db0d71adcb68b8e2ffbf079a229d31a1c9b/packages/pdlc-graph/pdlc_graph/graphs/parties/orchestrator.py); [packages/pdlc-graph/pdlc_graph/graphs/brainstorm/plan.py](https://github.com/pdlc-os/pdlcflow/blob/b93c0db0d71adcb68b8e2ffbf079a229d31a1c9b/packages/pdlc-graph/pdlc_graph/graphs/brainstorm/plan.py); [services/pdlc-engine/app/routes/admin/squads.py](https://github.com/pdlc-os/pdlcflow/blob/b93c0db0d71adcb68b8e2ffbf079a229d31a1c9b/services/pdlc-engine/app/routes/admin/squads.py)
- Basis: structural
- Confidence: high
- Caveats: Scope limited to supplied graph and tenant operation; team interaction outside the runtime not credited.

### Absence scope

- Surfaces inspected: Phase routing, build wave and roundtable paths, party consensus source, task planning dependencies, squad admin statistics.
- Plausible first-party paths checked: Hidden-dependency kickoff, multi-domain roundtable, task ordering, cross-squad scoreboard.
- Why no material first-party path remains: The kickoff/roundtable output is not applied to subsequent task order; computed waves process already declared dependencies within a feature, and the scoreboard is observational. No specific inter-feature conflict resolution-and-return path is supplied in these reviewed surfaces.
## S3 — Inside-and-now control

- State: P
- Function: Tenant-wide current resource constraint management across running feature cells.
- Disturbance / variety regulated: Aggregate model consumption and contention for tenant request capacity.
- Decisive decision or feedback right: Choose current tenant-wide requests/minute and budget constraints in response to live activity and consumption.
- Decision owner: Authenticated tenant admin/owner, not an LLM.
- Supporting / enforcement mechanisms: Admin role guard, org-scoped live feed, budget view, quota store and invalidate cache; backend rate limiter enforces configured limit.
- Closure path: Owner sees org live activity/aggregate consumption, changes org quota; invalidate cache makes later provider completions acquire against returned quota and reject when exceeded.
- Boundary reachability: Installed admin API and runtime backend share tenant quota state in the enabled rate-limit mode.
- Why this is / is not agent-owned: Removing the admin leaves enforcement of an earlier bound, not a new discretionary tenant resource decision.
- Evidence: [services/pdlc-engine/app/routes/admin/live.py](https://github.com/pdlc-os/pdlcflow/blob/b93c0db0d71adcb68b8e2ffbf079a229d31a1c9b/services/pdlc-engine/app/routes/admin/live.py); [services/pdlc-engine/app/routes/admin/pricing.py](https://github.com/pdlc-os/pdlcflow/blob/b93c0db0d71adcb68b8e2ffbf079a229d31a1c9b/services/pdlc-engine/app/routes/admin/pricing.py); [services/pdlc-engine/app/routes/admin/_guard.py](https://github.com/pdlc-os/pdlcflow/blob/b93c0db0d71adcb68b8e2ffbf079a229d31a1c9b/services/pdlc-engine/app/routes/admin/_guard.py); [services/pdlc-engine/app/llm/rate_limit.py](https://github.com/pdlc-os/pdlcflow/blob/b93c0db0d71adcb68b8e2ffbf079a229d31a1c9b/services/pdlc-engine/app/llm/rate_limit.py); [services/pdlc-engine/app/runtime/llm_backend.py](https://github.com/pdlc-os/pdlcflow/blob/b93c0db0d71adcb68b8e2ffbf079a229d31a1c9b/services/pdlc-engine/app/runtime/llm_backend.py)
- Basis: structural
- Confidence: high
- Caveats: Rate limiting must be enabled; budget thresholds are soft alerts. Night-shift Sentinel is deterministic and does not establish a separate agent-owned current-control mode.
- Whole-system current view: Tenant-scoped event feed across squads and monthly spend rollup.
- Current-control decision scope: Set tenant-wide consumption constraints applicable to subsequent completions.
## S3* — Complementary audit

- State: C
- Function: Independent evidence access to security condition of built artifacts, separate from ordinary persona/phase reports.
- Disturbance / variety regulated: False clean or incomplete reports about dependency vulnerabilities and secrets.
- Decisive decision or feedback right: Direct inspection of workspace independent of normal agent report and return of actual findings into signoff; autonomous audit judgment would need composition.
- Decision owner: Shipped scanner port/deterministic tool backend; no autonomous audit judgment demonstrated.
- Supporting / enforcement mechanisms: Execution context, subprocess scanner, scan result fields, smoke gate.
- Closure path: Security checks call dependency and secret scanners; findings set smoke_results.security, blocks night-shift auto approval at smoke gate.
- Boundary reachability: Execution-enabled engine wires the shipped scanner; the graph exposes the function-specific scanner port and consumes returned findings.
- Why this is / is not agent-owned: Phantom's natural-language note is advisory; the actual evidence/judgment comes from the scanner. Removing the persona preserves the blocking finding.
- Evidence: [packages/pdlc-graph/pdlc_graph/security_scan_port.py](https://github.com/pdlc-os/pdlcflow/blob/b93c0db0d71adcb68b8e2ffbf079a229d31a1c9b/packages/pdlc-graph/pdlc_graph/security_scan_port.py); [services/pdlc-engine/app/runtime/security_backend.py](https://github.com/pdlc-os/pdlcflow/blob/b93c0db0d71adcb68b8e2ffbf079a229d31a1c9b/services/pdlc-engine/app/runtime/security_backend.py); [packages/pdlc-graph/pdlc_graph/graphs/ship/verify.py](https://github.com/pdlc-os/pdlcflow/blob/b93c0db0d71adcb68b8e2ffbf079a229d31a1c9b/packages/pdlc-graph/pdlc_graph/graphs/ship/verify.py)
- Basis: structural
- Confidence: high
- Caveats: No tools or workspace means skipped, not clean; scanner is not an autonomous auditor.
- Claim being audited: Security of implementation intended for release.
- Ordinary reporting path: Build and Party Review reports and status.
- Complementary access path: Scanner reads checked-out workspace directly with dependency audit and secret scan.
- Independence boundary: Independent evidence from workspace rather than the build agent's declaration; no independent agent-owned verdict.
- Who acts on findings: Smoke sign-off gate consumes findings; human resolves blockers in supervised operation.
## S4 — Outside-and-then intelligence

- State: P
- Function: Prospective tenant model-provider capability selection.
- Disturbance / variety regulated: Changes in external provider availability, connectivity, model support or latency; uncertainty about a candidate provider before future deployment.
- Decisive decision or feedback right: Test alternative candidate provider/model before adopting it as default or fallback; decide which configuration to activate.
- Decision owner: Tenant admin/owner.
- Supporting / enforcement mechanisms: Candidate probe, versioned org provider configuration, model and tier resolver, failover enforcement.
- Closure path: Candidate test sends a probe with selected provider/model and returns health/latency/error; authorized owner adopts a configuration through org-default, and subsequent completions resolve the new provider/tier mapping.
- Boundary reachability: Installed provider administration includes candidate testing and explicit versioned activation in the same service used by live LLM calls.
- Why this is / is not agent-owned: Removing the owner leaves probes and preconfigured fallback, not selection of future provider capability.
- Evidence: [services/pdlc-engine/app/routes/admin/models.py](https://github.com/pdlc-os/pdlcflow/blob/b93c0db0d71adcb68b8e2ffbf079a229d31a1c9b/services/pdlc-engine/app/routes/admin/models.py); [services/pdlc-engine/app/llm/probe.py](https://github.com/pdlc-os/pdlcflow/blob/b93c0db0d71adcb68b8e2ffbf079a229d31a1c9b/services/pdlc-engine/app/llm/probe.py); [services/pdlc-engine/app/runtime/llm_backend.py](https://github.com/pdlc-os/pdlcflow/blob/b93c0db0d71adcb68b8e2ffbf079a229d31a1c9b/services/pdlc-engine/app/runtime/llm_backend.py); [docs/wiki/03-configuration.md](https://github.com/pdlc-os/pdlcflow/blob/b93c0db0d71adcb68b8e2ffbf079a229d31a1c9b/docs/wiki/03-configuration.md)
- Basis: structural
- Confidence: high
- Caveats: Only provider capability adaptation credited; ordinary product roadmap, retrospective and current-incident failover do not imply wider autonomous S4.
- External distinction: Reachability and response of candidate external model service.
- Future / prospective distinction: Candidate test before activation for later runs, not merely current telemetry.
- Adaptation option generated: New provider/model tier/default or fallback configuration chosen from supported candidates.
- Path back into current capability / S3: Org-default write returns chosen capability into later backend resolution.
## S5 — Policy and identity

- State: ?
- Function: No established returned ultimate-policy decision loop at tenant boundary.
- Disturbance / variety regulated: Potential disputes about hard safety rules and the tenant-wide identity/policy of its persona set.
- Decisive decision or feedback right: Unresolved: whether replacement prompt/override is an operative authoritative response to an ultimate-policy matter, beyond configuration.
- Decision owner: Human owner controls prompt activation and override confirmation; no demonstrated complete policy loop.
- Supporting / enforcement mechanisms: Role guard, prompt version activation, override audit log.
- Closure path: Override records confirmation, but no consumer of override_log beyond record found; active persona prompts can change subsequent LLM behavior but a policy issue-to-authority loop was not established.
- Why this is / is not agent-owned: No established agent-owned identity decision; cannot infer S5 from static persona prompt or task gate.
- Evidence: [packages/pdlc-graph/pdlc_graph/graphs/utility/override.py](https://github.com/pdlc-os/pdlcflow/blob/b93c0db0d71adcb68b8e2ffbf079a229d31a1c9b/packages/pdlc-graph/pdlc_graph/graphs/utility/override.py); [services/pdlc-engine/app/routes/admin/prompts.py](https://github.com/pdlc-os/pdlcflow/blob/b93c0db0d71adcb68b8e2ffbf079a229d31a1c9b/services/pdlc-engine/app/routes/admin/prompts.py); [services/pdlc-engine/app/runtime/prompt_backend.py](https://github.com/pdlc-os/pdlcflow/blob/b93c0db0d71adcb68b8e2ffbf079a229d31a1c9b/services/pdlc-engine/app/runtime/prompt_backend.py); [packages/pdlc-graph/pdlc_graph/graphs/night_shift.py](https://github.com/pdlc-os/pdlcflow/blob/b93c0db0d71adcb68b8e2ffbf079a229d31a1c9b/packages/pdlc-graph/pdlc_graph/graphs/night_shift.py)
- Basis: structural
- Confidence: low
- Caveats: Concrete unresolved shipped prompt activation path; need distinguish identity-level decision from ordinary persona tuning.

## Distributed OSS parent arrangement

The public project's contributors and releases are outside the tenant operation. The tenant operator is the credited parent only for the current quota and prospective provider choice paths.

## Self-hosted and non-human modes

Self-hosted/tenant provider-wired operation and supervised/nigh-shift feature execution are supported. Night-shift gate auto-resolution and Sentinel do not confer agent-owned metasystem decisions.

## Recursion

Feature runs and specialized personas do not establish repeating VSM structure at nested recursions.

## Variety and escalation

Approval gates, night-shift contract and Sentinel aborts constrain run variety. Strike-panel interrupts and telemetry may communicate exceptional conditions but are not proof of S5.

## Evidence gaps

Static pinned review; no live provider, quota, scanner or project deployment tests. S5 prompt activation is a plausible returned rule surface, but the reviewed code does not establish a function-specific ultimate-policy matter and authoritative return. The tenant resource and provider paths are supported modes, not claims about every deployment. No independent audit or performance comparison.
