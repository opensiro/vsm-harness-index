---
harness_id: diderot
project_name: Diderot
repository: https://github.com/bluesky-social/diderot
review_ref: 3b8db09c3cbf8e87a1a4b419a29f7d46fa0ae89c
reviewed_at: 2026-11-29
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: —
autonomy_s3: P
autonomy_s3_star: —
autonomy_s4: P
autonomy_s5: P
---

# Diderot

## Review boundary

- System in focus: One deployed Diderot knowledge service, including Ask, corpus workers, optional observability investigator and its administration plane.
- Purpose and identity: Answer organizational questions from authorized evidence and maintain the capability to serve those answers.
- Relevant environment: Users and organizational sources, PostgreSQL and Qdrant, identity systems, model gateways and optional read-only observability MCP servers.
- Standard-distribution boundary: Shipped server, Ask runtime, corpus access policy, supported connectors, worker lifecycle and administrative interfaces.
- Credited operating / distribution surfaces: Slack and API/MCP Ask, optional child investigator, admin overview and operations, model catalog and deployment/setup control.
- Adjacent first-party surfaces excluded from ownership: External coding agents whose sessions are ingested, external MCP tool implementations, provider internals, development commands and test doubles.
- First-party operating / deployment modes considered: Self-hosted ordinary and tool-connected deployments, with scoped users and an authenticated administrator.
- Recursion level: One deployed knowledge service. A bounded investigation is a subordinate activity. The deployment administrator is the parent authority.
- Reviewed revision: 3b8db09c3cbf8e87a1a4b419a29f7d46fa0ae89c
- Observation date: 2026-11-29
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Connectors ingest material into a typed Postgres event log. Workers embed passages into Qdrant. Diderot's Ask runner chooses tools against a session's authorized scopes and persists the model/tool exchange and final answer. A configured investigator has its own read-only tool set and reports back to the root. The control plane exposes source health, live job status, policy settings and model lifecycle information.

## Operational model

The Ask model selects what evidence to retrieve, expand or investigate, and decides its answer. An investigator can close a delegated telemetry inquiry during a turn. Ingestion mechanisms and budgets are deterministic supporting paths. The administrator decides service-wide interventions, model replacement and whether ordinary users may access Ask.

## S1 — Operations

- State: A
- Function: Answer an authorized organizational question with evidence.
- Disturbance / variety regulated: Varied questions, uneven corpus coverage and tool observations.
- Decisive decision or feedback right: Select sources and tool actions, then synthesize and deliver the answer.
- Decision owner: The running Ask model, with a subordinate model for configured investigations.
- Supporting / enforcement mechanisms: Eino runners, scoped retrieval, dialogue state, tool and citation recording.
- Closure path: The selected tools return data to the runner. It emits an answer and the service commits it to the session.
- Why this is / is not agent-owned: The native service dynamically builds and invokes the agent runner. Model tool and answer choices control the operation.
- Boundary reachability: The deployed Ask API/MCP and chat paths call the native Ask service. The optional investigator is registered in the same production assembly.
- Evidence: [README.md](https://github.com/bluesky-social/diderot/blob/3b8db09c3cbf8e87a1a4b419a29f7d46fa0ae89c/README.md#L28-L42), [internal/ask/service.go](https://github.com/bluesky-social/diderot/blob/3b8db09c3cbf8e87a1a4b419a29f7d46fa0ae89c/internal/ask/service.go#L385-L423), [internal/ask/service.go](https://github.com/bluesky-social/diderot/blob/3b8db09c3cbf8e87a1a4b419a29f7d46fa0ae89c/internal/ask/service.go#L630-L756), [internal/ask/prompt_runtime.go](https://github.com/bluesky-social/diderot/blob/3b8db09c3cbf8e87a1a4b419a29f7d46fa0ae89c/internal/ask/prompt_runtime.go#L48-L74).
- Basis: structural
- Confidence: high
- Caveats: The organization supplies scopes and a configured inference provider.

## S2 — Coordination

- State: —
- Function: Attenuate interference between accountable operational units.
- Disturbance / variety regulated: Root and child may compete for time or duplicate research.
- Decisive decision or feedback right: No inter-unit conflict decision was demonstrated.
- Decision owner: Ask selects a research request. The runtime bounds the subordinate call.
- Supporting / enforcement mechanisms: Isolated child context, separate tools and tool/time caps.
- Closure path: The root receives a report or failure as a tool result.
- Why this is / is not agent-owned: The investigator is a bounded subordinate of one root turn and the native tool call blocks for its result.
- Evidence: [cmd/diderot/ask_mcp.go](https://github.com/bluesky-social/diderot/blob/3b8db09c3cbf8e87a1a4b419a29f7d46fa0ae89c/cmd/diderot/ask_mcp.go#L167-L205), [internal/ask/observability_investigate.go](https://github.com/bluesky-social/diderot/blob/3b8db09c3cbf8e87a1a4b419a29f7d46fa0ae89c/internal/ask/observability_investigate.go#L276-L350), [docs/design.md](https://github.com/bluesky-social/diderot/blob/3b8db09c3cbf8e87a1a4b419a29f7d46fa0ae89c/docs/design.md#L143-L159).
- Basis: structural
- Confidence: medium
- Caveats: The report can change root behavior within the same turn.

### Absence scope

- Surfaces inspected: Ask, optional investigator, ingest worker ownership and supervisor.
- Plausible first-party paths checked: Budget routing, handoff, partial failure, worker supervision and scheduled reports.
- Why no material first-party path remains: One request's research handoff and fixed runtime constraints supply no reciprocal or discretionary regulation of interference between independently accountable operating units.

## S3 — Inside-and-now control

- State: P
- Function: Control current knowledge-service operations across source, processing and search work.
- Disturbance / variety regulated: Backlogged transformations, broken source state and competing rework commitments.
- Decisive decision or feedback right: Choose whether to pause processing or which active source populations to rebuild.
- Decision owner: The authenticated administrator.
- Supporting / enforcement mechanisms: Service overview, source/job progress, audit-logged mutations and worker supervisor.
- Closure path: The selected pause or scoped rebuild changes the leader's actual processing and job state.
- Why this is / is not agent-owned: Runtime control executes fixed rules. A parent selects and scopes the current intervention.
- Boundary reachability: The shipped admin UI reports the deployed service and calls the native worker-control endpoints.
- Whole-system current view: Overview and Operations combine Ask health/activity, sources, processing and outstanding fleet jobs at the deployment recursion.
- Current-control decision scope: Pause or resume session summarization and commit rebuild operations against selected currently enabled sources.
- Evidence: [internal/adminui/overview.go](https://github.com/bluesky-social/diderot/blob/3b8db09c3cbf8e87a1a4b419a29f7d46fa0ae89c/internal/adminui/overview.go#L116-L211), [internal/adminui/operations.go](https://github.com/bluesky-social/diderot/blob/3b8db09c3cbf8e87a1a4b419a29f7d46fa0ae89c/internal/adminui/operations.go#L165-L197), [internal/adminui/operations.go](https://github.com/bluesky-social/diderot/blob/3b8db09c3cbf8e87a1a4b419a29f7d46fa0ae89c/internal/adminui/operations.go#L373-L428), [docs/design.md](https://github.com/bluesky-social/diderot/blob/3b8db09c3cbf8e87a1a4b419a29f7d46fa0ae89c/docs/design.md#L143-L159).
- Basis: structural
- Confidence: high
- Caveats: Forced synthesis and per-turn budgets are keeping one operation within bounds.

## S3* — Complementary audit

- State: —
- Function: Complementary audit of a substantive operational claim.
- Disturbance / variety regulated: A retrieval answer or derived store could overstate its evidence.
- Decisive decision or feedback right: No supplied independent agent judgment with findings returned for corrective action.
- Decision owner: Read-only child for directed research and deterministic comparison for vector integrity.
- Supporting / enforcement mechanisms: Citation tracking, a separate investigator context and Qdrant/Postgres comparison.
- Closure path: The child reports requested telemetry. The maintenance command queues repairs based on predefined invariants.
- Why this is / is not agent-owned: The child investigates an assigned question and does not receive and adjudicate an operational claim under an audit role. Storage comparison supplies predefined mechanical checks.
- Evidence: [internal/ask/observability_investigate.go](https://github.com/bluesky-social/diderot/blob/3b8db09c3cbf8e87a1a4b419a29f7d46fa0ae89c/internal/ask/observability_investigate.go#L276-L350), [cmd/diderot/qdrant_audit.go](https://github.com/bluesky-social/diderot/blob/3b8db09c3cbf8e87a1a4b419a29f7d46fa0ae89c/cmd/diderot/qdrant_audit.go#L23-L72), [internal/adminui/feedback.go](https://github.com/bluesky-social/diderot/blob/3b8db09c3cbf8e87a1a4b419a29f7d46fa0ae89c/internal/adminui/feedback.go#L380-L410).
- Basis: structural
- Confidence: medium
- Caveats: The command explicitly audits data integrity at its own deterministic maintenance scope.

### Absence scope

- Surfaces inspected: Root/child evidence flows, Ask feedback, and direct vector-store audit.
- Plausible first-party paths checked: Independent child context, source citation feedback and direct discrepancy detection.
- Why no material first-party path remains: The investigator is a research delegate. User ratings and fixed discrepancy repairs supply no first-party decision path for an autonomous independent audit actor.

## S4 — Outside-and-then intelligence

- State: P
- Function: Anticipate external model changes and replace a dependency before service capability deteriorates.
- Disturbance / variety regulated: Providers deprecate or retire models, change capabilities and stop serving current jobs.
- Decisive decision or feedback right: Select, validate and authorize a replacement model or migration in response to externally published model facts.
- Decision owner: The authenticated administrator.
- Supporting / enforcement mechanisms: Provider/catalog polling, retirement windows, model checks, role bindings and worker restarts or background embedding migration.
- Closure path: A confirmed model choice changes future Ask runners or migrates the corpus to a replacement embedding collection before switchover.
- Why this is / is not agent-owned: The runtime gathers signals and transfers workload. An operator decides whether and how the service adapts.
- Boundary reachability: The standard admin Models page and deployed workers implement prospective model warnings, selection and effective replacement.
- External distinction: Published provider inventories and third-party catalogs outside the deployment identify model changes.
- Future / prospective distinction: Deprecation and retirement windows identify a future dependency failure before it occurs.
- Adaptation option generated: Choose and check another eligible model, or confirm a staged re-embedding migration to a different model.
- Path back into current capability / S3: The accepted model binding rebuilds Ask on each replica or starts the replacement corpus job and eventually switches the active search collection.
- Evidence: [docs/setup.md](https://github.com/bluesky-social/diderot/blob/3b8db09c3cbf8e87a1a4b419a29f7d46fa0ae89c/docs/setup.md#L90-L141), [docs/setup.md](https://github.com/bluesky-social/diderot/blob/3b8db09c3cbf8e87a1a4b419a29f7d46fa0ae89c/docs/setup.md#L147-L161), [docs/setup.md](https://github.com/bluesky-social/diderot/blob/3b8db09c3cbf8e87a1a4b419a29f7d46fa0ae89c/docs/setup.md#L163-L218).
- Basis: structural
- Confidence: high
- Caveats: The root Ask model has no authority to change server model bindings.

## S5 — Policy and identity

- State: P
- Function: Set the deployment's governing audience and when the knowledge service is open to it.
- Disturbance / variety regulated: Conflicting access, privacy, and service-readiness requirements across channels and identities.
- Decisive decision or feedback right: Decide the authorized audience and choose whether the deployment operates in setup-only or ordinary-use identity.
- Decision owner: Administrator or deployment owner holding the protected control plane.
- Supporting / enforcement mechanisms: Admin group policy, caller scopes, audit identity and replica setup-state refresh.
- Closure path: The chosen service state gates Ask and scheduled operations and propagates across replicas. Policy scopes constrain actual retrieval.
- Why this is / is not agent-owned: The Ask model acts under the access and service identity returned by the deployment owner.
- Boundary reachability: Live deployment separates authenticated administrators from normal callers and exposes the shipped go-live/go-back controls.
- Identity / ultimate-policy issue: Who the deployment is permitted to answer, which organizational material it may use, and whether it operates as an internal setup service or an ordinary-facing knowledge service.
- Ultimate authority in each claimed mode: The legitimate administrator controls deployment state and the owner-supplied access policy. Ask is a scoped operational actor.
- Return-to-operation path: The saved setup/live state and configured policy apply to route admission, scheduled work and authorized corpus filters.
- Evidence: [docs/auth.md](https://github.com/bluesky-social/diderot/blob/3b8db09c3cbf8e87a1a4b419a29f7d46fa0ae89c/docs/auth.md#L37-L60), [docs/auth.md](https://github.com/bluesky-social/diderot/blob/3b8db09c3cbf8e87a1a4b419a29f7d46fa0ae89c/docs/auth.md#L94-L122), [docs/setup.md](https://github.com/bluesky-social/diderot/blob/3b8db09c3cbf8e87a1a4b419a29f7d46fa0ae89c/docs/setup.md#L220-L242), [internal/authorization/authorization.go](https://github.com/bluesky-social/diderot/blob/3b8db09c3cbf8e87a1a4b419a29f7d46fa0ae89c/internal/authorization/authorization.go#L104-L144).
- Basis: structural
- Confidence: high
- Caveats: The published mode is conditional on legitimate admin access.

## Recursion

One deployment contains the Ask operating unit and subordinated investigation. The deployment owner bounds identity, current intervention and prospective model decisions.

## Variety and escalation

The root agent deals with evidence gaps via retrieval and optionally delegated investigation. Service health and retirement signals go to the parent control surface.

## Evidence gaps

Source-backed review of supported paths. No provider-backed task, production migration or latency measurement was executed.
