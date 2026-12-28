---
harness_id: masslab-sii-harness2
project_name: Harness2
repository: https://github.com/MassLab-SII/Harness2
review_ref: 642645866a231625c12b7b118b64bec6ffc50ef4
reviewed_at: 2026-12-11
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
# Harness2

## Review boundary

- System in focus: The MassLab-SII desktop agent harness and its supplied evaluation campaign, including the model-driven episodes that the first-party runtime conducts.
- Purpose and identity: Run and compare repeatable autonomous GUI tasks under different output, action and context contracts.
- Relevant environment: Task suites, selected model providers, OSWorld desktop backend or manager, campaign operator and live desktop state.
- Standard-distribution boundary: First-party CLI, model protocol, typed action and episode loop, local and remote backend adapters, grader call, campaign dispatcher and results.
- Credited operating / distribution surfaces: Non-synthetic model-driven episode, independently scoped episode jobs, runtime observation/action loop and campaign admission controls.
- Adjacent first-party surfaces excluded from ownership: External desktop/image infrastructure, upstream OSWorld grader authorship, research paper performance claims, frozen fixture data by itself and example/offline decode as an agent.
- First-party operating / deployment modes considered: Real local or remote episode, configured provider and optional completion classifier, bounded first-party batch matrix.
- Recursion level: Campaign and its independently executed desktop-work episodes.
- Reviewed revision: 642645866a231625c12b7b118b64bec6ffc50ef4
- Observation date: 2026-12-11
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The repository packages a configurable GUI agent runner, executable harness contracts and an OSWorld task suite. The first-party episode driver selects an observation and tool presentation, calls the configured model, decodes its choices, executes GUI actions, observes results and records the episode. A separate experimental campaign dispatcher starts episodes, retains scored evidence and hands infrastructure blocks to its operator. [README.md:12–33](https://github.com/MassLab-SII/Harness2/blob/642645866a231625c12b7b118b64bec6ffc50ef4/README.md#L12-L33), [README.md:83–106](https://github.com/MassLab-SII/Harness2/blob/642645866a231625c12b7b118b64bec6ffc50ef4/README.md#L83-L106), [harness2/runner.py:46–91](https://github.com/MassLab-SII/Harness2/blob/642645866a231625c12b7b118b64bec6ffc50ef4/harness2/runner.py#L46-L91), [harness2/runner.py:162–217](https://github.com/MassLab-SII/Harness2/blob/642645866a231625c12b7b118b64bec6ffc50ef4/harness2/runner.py#L162-L217), [tools/run_matrix.py:102–154](https://github.com/MassLab-SII/Harness2/blob/642645866a231625c12b7b118b64bec6ffc50ef4/tools/run_matrix.py#L102-L154)

## Operational model

Each job binds a user-like task instruction to an owned desktop and a configured model. The action loop applies chosen operations and returns screenshots until termination. Each episode has both an operation trace and a distinct task-grade outcome. The campaign launches more jobs only within its continued dispatch rules and respects a scope-specific stop marker and scored record checks.

## S1 — Operations

- State: A
- Function: Complete specified desktop tasks by choosing and executing GUI actions on the assigned environment.
- Disturbance / variety regulated: Different tasks, live screen state, action effects and differences in tool encoding, all under a fixed decision budget.
- Decisive decision or feedback right: Choose the next GUI actions in response to images and task context and decide when to declare completion.
- Decision owner: The model invoked within the first-party episode runner.
- Supporting / enforcement mechanisms: Frozen prompt and history setup, output contract, provider adapter, scope-specific environment session, validation and desktop execution backend.
- Closure path: The runner observes the environment, requests a model response, validates and executes the selected actions, feeds the resulting screenshot and execution record into subsequent model calls, and finalizes when the model or bounded runtime terminates.
- Boundary reachability: The documented run command and dispatcher invoke the first-party episode loop with real configured backends. Offline prompt/parse utilities are separate.
- Why this is / is not agent-owned: The fixed parser and action schema limit authority; a literal replay cannot make the observed, task-specific choices made by the model. The supplied reward grader is separate from task execution.
- Evidence: [harness2/cli.py:45–89](https://github.com/MassLab-SII/Harness2/blob/642645866a231625c12b7b118b64bec6ffc50ef4/harness2/cli.py#L45-L89), [harness2/runner.py:70–115](https://github.com/MassLab-SII/Harness2/blob/642645866a231625c12b7b118b64bec6ffc50ef4/harness2/runner.py#L70-L115), [harness2/runner.py:162–203](https://github.com/MassLab-SII/Harness2/blob/642645866a231625c12b7b118b64bec6ffc50ef4/harness2/runner.py#L162-L203), [harness2/backend.py:55–79](https://github.com/MassLab-SII/Harness2/blob/642645866a231625c12b7b118b64bec6ffc50ef4/harness2/backend.py#L55-L79), [harness2/backend.py:170–196](https://github.com/MassLab-SII/Harness2/blob/642645866a231625c12b7b118b64bec6ffc50ef4/harness2/backend.py#L170-L196)
- Basis: structural
- Confidence: high
- Caveats: Scope is actual evaluation workload. The classification does not depend on reported leaderboard scores.

## S2 — Coordination

- State: —
- Function: Regulation of interference between model-driven episode units was investigated at the campaign boundary.
- Disturbance / variety regulated: Parallel jobs could otherwise contend for desktop backing or duplicate the same output position.
- Decisive decision or feedback right: No first-party decision path coordinates the operating behaviour of two interfering agent episodes.
- Decision owner: The configuration and launcher fix job identity and submission limits. The selected desktop manager owns external allocation.
- Supporting / enforcement mechanisms: Output-scope lock, per-job destination, owned desktop/session identifiers and scoped remote lease confirmation.
- Closure path: The launcher prevents duplicate ownership by multiple launchers and isolates episode records. Backends use their own desktop/session identities; faults can halt campaign admission rather than negotiate work between agents.
- Why this is / is not agent-owned: Resource leases, fixed isolation and predetermined launch order implement protection. No episode-to-episode conflict report, repair judgment or feedback reflecting a change in coordinated work is exposed.
- Evidence: [tools/run_matrix.py:33–65](https://github.com/MassLab-SII/Harness2/blob/642645866a231625c12b7b118b64bec6ffc50ef4/tools/run_matrix.py#L33-L65), [tools/run_matrix.py:85–119](https://github.com/MassLab-SII/Harness2/blob/642645866a231625c12b7b118b64bec6ffc50ef4/tools/run_matrix.py#L85-L119), [tools/run_matrix.py:120–153](https://github.com/MassLab-SII/Harness2/blob/642645866a231625c12b7b118b64bec6ffc50ef4/tools/run_matrix.py#L120-L153), [harness2/backend.py:170–219](https://github.com/MassLab-SII/Harness2/blob/642645866a231625c12b7b118b64bec6ffc50ef4/harness2/backend.py#L170-L219)
- Basis: structural
- Confidence: high
- Caveats: This finding is bounded to the MassLab-SII launcher and clients; external desktop manager internals are excluded.

### Absence scope

- Surfaces inspected: Matrix scheduling and job identity, local and remote environment setup and lease validation, and episode loop inputs.
- Plausible first-party paths checked: Duplicate campaign/episode output, shared runtime resources, external desktop session collision and failure handling.
- Why no material first-party path remains: Fixed isolation prevents cross-unit access and the shared worker cap controls submission. Episode models receive no peer state and the campaign supplies no specific feedback loop coordinating interfering operational behaviour.

## S3 — Inside-and-now control

- State: P
- Function: Regulate the current comparison campaign’s work admission and continuation around shared resources and failures.
- Disturbance / variety regulated: Multiple active and pending runs, unscored results, identity mismatch and cleanup failures can compromise the campaign.
- Decisive decision or feedback right: The campaign operator decides to drain active work without starting new episodes and whether to resume the same campaign after reviewing blocked output and evidence.
- Decision owner: The authorized operator controlling the campaign output and launch.
- Supporting / enforcement mechanisms: Campaign progress and diagnostics, concurrency bound, freeze/identity checks, recognized stop-dispatch control, fail-closed infrastructure states and verified resume of remaining work.
- Closure path: A deliberate stop marker switches dispatch to draining and leaves active workers to complete. Failure likewise returns a structured review-required state. Later execution validates preserved artifacts and starts only pending jobs after the operator chooses to resume.
- Boundary reachability: The shipped matrix entry point exposes both the current campaign progress and portfolio-specific stop/resume interpretation through its documented ordinary execution path.
- Whole-system current view: Progress lists planned, active, existing and remaining episodes and identifies infrastructure failures for the whole selected campaign.
- Current-control decision scope: Decide whether additional campaign work may be admitted or a drained campaign may be resumed after review.
- Why this is / is not agent-owned: The runtime enforces fixed cutoffs and status gates. The owner has the portfolio admission decision through the observed stop and intentional restart path. The episode model does not manage the campaign.
- Evidence: [README.md:150–164](https://github.com/MassLab-SII/Harness2/blob/642645866a231625c12b7b118b64bec6ffc50ef4/README.md#L150-L164), [tools/run_matrix.py:75–119](https://github.com/MassLab-SII/Harness2/blob/642645866a231625c12b7b118b64bec6ffc50ef4/tools/run_matrix.py#L75-L119), [tools/run_matrix.py:133–154](https://github.com/MassLab-SII/Harness2/blob/642645866a231625c12b7b118b64bec6ffc50ef4/tools/run_matrix.py#L133-L154), [docs/implementation_notes.md:68–76](https://github.com/MassLab-SII/Harness2/blob/642645866a231625c12b7b118b64bec6ffc50ef4/docs/implementation_notes.md#L68-L76)
- Basis: structural
- Confidence: high
- Caveats: Resumption is bounded by the campaign identity and record validation. A failed episode is not automatically accepted as scored or silently overwritten.

## S3* — Complementary audit

- State: C
- Function: Complementary audit of the model-completed desktop task through an independently grounded result.
- Disturbance / variety regulated: A completion declaration or receipt of an action does not prove that the desired desktop state was achieved.
- Decisive decision or feedback right: Determine actual task achievement when judging the attained desktop state against the task evaluator.
- Decision owner: The separately supplied OSWorld task evaluator. The harness wires it to the result and campaign gating; it does not supply an autonomous agent auditor.
- Supporting / enforcement mechanisms: Independent local or remote evaluate invocation, raw grade diagnostic, strict score status, campaign record checks and report.
- Closure path: The task evaluator measures the live environment after the model’s terminal decision. Its score replaces any self-reported success in the accepted episode result. An absent/invalid score surfaces as a review gate which prevents further normal dispatch.
- Boundary reachability: The documented local and remote episode backends contain an explicit scoring path reading the environment after termination. They enter the first-party campaign’s accepted records.
- Claim being audited: The acting model’s declaration or apparent operational progress corresponds to the specified result.
- Ordinary reporting path: Terminal declaration, operation descriptions, tool calls and executor receipts from the episode.
- Complementary access path: Task-defined external evaluator queries attained OSWorld environment state directly; the score is recorded with separate diagnostics.
- Independence boundary: The acting model cannot write the task criterion, choose the score or treat its textual assertion as the grade. The separate completion classifier only detects declaration intent.
- Who acts on findings: The campaign accepts scored evidence for reporting or suspends new work when grading cannot establish a valid result. The operator owns review and continuation.
- Why this is / is not agent-owned: The first-party environment-grader contract establishes alternate access and a return to campaign control. The semantic/task criterion is externally supplied by the backend and task author, without a shipped agent-owned outcome-audit decision.
- Evidence: [harness2/runner.py:116–149](https://github.com/MassLab-SII/Harness2/blob/642645866a231625c12b7b118b64bec6ffc50ef4/harness2/runner.py#L116-L149), [harness2/runner.py:203–217](https://github.com/MassLab-SII/Harness2/blob/642645866a231625c12b7b118b64bec6ffc50ef4/harness2/runner.py#L203-L217), [harness2/backend.py:109–112](https://github.com/MassLab-SII/Harness2/blob/642645866a231625c12b7b118b64bec6ffc50ef4/harness2/backend.py#L109-L112), [harness2/backend.py:257–270](https://github.com/MassLab-SII/Harness2/blob/642645866a231625c12b7b118b64bec6ffc50ef4/harness2/backend.py#L257-L270), [harness2/judge.py:7–14](https://github.com/MassLab-SII/Harness2/blob/642645866a231625c12b7b118b64bec6ffc50ef4/harness2/judge.py#L7-L14), [tools/run_matrix.py:141–154](https://github.com/MassLab-SII/Harness2/blob/642645866a231625c12b7b118b64bec6ffc50ef4/tools/run_matrix.py#L141-L154)
- Basis: structural
- Confidence: high
- Caveats: This is the directly graded outcome path. Protocol-exhaustion scores and the prose classifier are not evidence of independent state inspection.

## S4 — Outside-and-then intelligence

- State: —
- Function: Prospective adaptation of the installation’s operational capability was assessed across matrix and reporting paths.
- Disturbance / variety regulated: Model–configuration performance differences could motivate altered future deployment.
- Decisive decision or feedback right: No supplied first-party decision uses observed differences to adopt or revise a production harness for future work.
- Decision owner: Researcher authors select plans and interpret reports externally. The report computes comparisons.
- Supporting / enforcement mechanisms: Frozen plan, task selection, model identities, per-condition results and paired aggregates.
- Closure path: Comparison outputs convey observations, while later execution obeys an explicitly supplied plan. The runner does not return a selected adaptation to operating control.
- Why this is / is not agent-owned: A reproducible comparison is evidence that can inform an external researcher's decisions. Runtime configuration remains an experimental input in this boundary.
- Evidence: [README.md:65–82](https://github.com/MassLab-SII/Harness2/blob/642645866a231625c12b7b118b64bec6ffc50ef4/README.md#L65-L82), [README.md:166–173](https://github.com/MassLab-SII/Harness2/blob/642645866a231625c12b7b118b64bec6ffc50ef4/README.md#L166-L173), [tools/run_matrix.py:23–65](https://github.com/MassLab-SII/Harness2/blob/642645866a231625c12b7b118b64bec6ffc50ef4/tools/run_matrix.py#L23-L65), [harness2/report.py:58–81](https://github.com/MassLab-SII/Harness2/blob/642645866a231625c12b7b118b64bec6ffc50ef4/harness2/report.py#L58-L81), [harness2/cli.py:128–154](https://github.com/MassLab-SII/Harness2/blob/642645866a231625c12b7b118b64bec6ffc50ef4/harness2/cli.py#L128-L154)
- Basis: structural
- Confidence: high
- Caveats: External publication or future harness improvements based on the paper are beyond the pinned runtime.

### Absence scope

- Surfaces inspected: Model/config matrix definition, campaign entry, plan provenance and aggregate report.
- Plausible first-party paths checked: Performance-to-configuration selection, capability adoption and researcher-approved feedback into the next runtime.
- Why no material first-party path remains: Paired comparisons end as records. The next campaign consumes a new explicit plan, without a supplied adaptation decision or adoption loop.

## S5 — Policy and identity

- State: —
- Function: Standing governance of identity or ultimate policy was investigated across runner, campaign and backend contracts.
- Disturbance / variety regulated: Potential changes in research mandate, release/decision rights and organizational scope.
- Decisive decision or feedback right: No in-boundary path makes an authoritative identity or ultimate-policy decision.
- Decision owner: Research authors define the static protocol. Campaign operators choose the bounded scope, current continuation and compatible execution parameters.
- Supporting / enforcement mechanisms: Recorded plan and campaign identity, supported output and backend contracts, configuration validation.
- Closure path: Validated selections bind the same campaign refinements and reproducibility constraints. They do not update a first-party policy authority relationship or change organizational purpose.
- Why this is / is not agent-owned: Explicit frozen study conditions govern what a campaign can execute. A choice of experimental setting or disposition of current work is not an ultimate authority loop.
- Evidence: [tools/run_matrix.py:23–44](https://github.com/MassLab-SII/Harness2/blob/642645866a231625c12b7b118b64bec6ffc50ef4/tools/run_matrix.py#L23-L44), [tools/run_matrix.py:75–84](https://github.com/MassLab-SII/Harness2/blob/642645866a231625c12b7b118b64bec6ffc50ef4/tools/run_matrix.py#L75-L84), [harness2/runner.py:46–65](https://github.com/MassLab-SII/Harness2/blob/642645866a231625c12b7b118b64bec6ffc50ef4/harness2/runner.py#L46-L65), [docs/protocol.md:41–65](https://github.com/MassLab-SII/Harness2/blob/642645866a231625c12b7b118b64bec6ffc50ef4/docs/protocol.md#L41-L65)
- Basis: structural
- Confidence: high
- Caveats: Maintainer governance and hosting policies are outside the evaluated organization.

### Absence scope

- Surfaces inspected: Shipped CLI and matrix identity fields, reference configuration, execution manifest and completion policy.
- Plausible first-party paths checked: Runtime policy updates, owner authority transitions and changes to rules or identity returning to the operation.
- Why no material first-party path remains: Immutability and scope come from the frozen comparison contract; user choices concern deployment parameters or current workload. No first-party ultimate-policy arbitration is supplied.

## Recursion

Multiple isolated model-backed episode jobs are operational units of an evaluation campaign. No independently viable organization is established inside each episode.

## Variety and escalation

The runtime treats format faults, execution observations and grading failures separately, binds them to recorded scope and returns campaign-level infrastructure failure to the owner. Episode retries operate within the preselected contract.

## Evidence gaps

Pinned source review only. The architecture evidence establishes live-capable code paths; no OSWorld VM, provider, policy action or leaderboard run was executed. External checker internals and empirical calibration are beyond this assessment.
