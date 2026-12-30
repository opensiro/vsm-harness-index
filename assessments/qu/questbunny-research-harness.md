---
harness_id: questbunny-research-harness
project_name: QuestBunny Research Harness
repository: https://github.com/IshaaWagh/research-agent-harness
review_ref: a88dc7a2ae02d96c71782cb112bbdc12cd9847fb
reviewed_at: 2026-12-30
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.10
profile_version: 0.2.4
assessment_procedure_version: 0.3.10
status: proposed
autonomy_s1: A
autonomy_s2: —
autonomy_s3: —
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---

# QuestBunny Research Harness

## Review boundary

- System in focus: The standalone QuestBunny terminal research program.
- Purpose and identity: Find and report evidence-backed discoveries in response to one research query.
- Relevant environment: Public web search and pages, configured Gemini provider, user and local run journal.
- Standard-distribution boundary: First-party CLI, research graph configuration, search/read tools, run-local trail and report verification.
- Credited operating / distribution surfaces: One query and a fresh trail per CLI invocation, either configured search provider path, structured report and saved receipt.
- Adjacent first-party surfaces excluded from ownership: QuestBunny product, DeepAgents development/reference surfaces and provider internals.
- First-party operating / deployment modes considered: Configured Gemini graph with optional search provider and all of the supported report/no-report paths.
- Recursion level: One researcher agent per invocation. Parallel calls are actions of that agent.
- Reviewed revision: a88dc7a2ae02d96c71782cb112bbdc12cd9847fb
- Observation date: 2026-12-30
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.10
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.10

## Repository architecture

The entrypoint creates a fresh trail and builds a single DeepAgents graph with explicit search/read tools and a structured response. The run tracer renders the checked report and saves structured evidence. The configured profile disables the framework's default subagent. [questbunny_harness/__main__.py](https://github.com/IshaaWagh/research-agent-harness/blob/a88dc7a2ae02d96c71782cb112bbdc12cd9847fb/questbunny_harness/__main__.py#L18-L76), [questbunny_harness/agent.py](https://github.com/IshaaWagh/research-agent-harness/blob/a88dc7a2ae02d96c71782cb112bbdc12cd9847fb/questbunny_harness/agent.py#L22-L81), [questbunny_harness/trail.py](https://github.com/IshaaWagh/research-agent-harness/blob/a88dc7a2ae02d96c71782cb112bbdc12cd9847fb/questbunny_harness/trail.py#L56-L149), [questbunny_harness/trace.py](https://github.com/IshaaWagh/research-agent-harness/blob/a88dc7a2ae02d96c71782cb112bbdc12cd9847fb/questbunny_harness/trace.py#L63-L131).

## Operational model

The model chooses search queries and known URLs to read or follow. Returned results enter its graph context. It may retry an invalid report schema or submit a report. A deterministic output step classifies quote grounding against the text already recorded in the trail.

## S1 — Operations

- State: A
- Function: Investigate a public-web query and report evidence-backed findings.
- Disturbance / variety regulated: A large space of search queries, returned snippets, known leads and pages.
- Decisive decision or feedback right: Choose further queries/page actions and prepare the report from returned observations.
- Decision owner: Gemini model in the first-party configured graph.
- Supporting / enforcement mechanisms: Search/read tools, report schema, call limit, trail and post-run quote filter.
- Closure path: User query → graph model chooses tool → result/lead links return to graph → another choice or report.
- Boundary reachability: The CLI creates the real provider graph and binds supported first-party tools rather than relying on a hypothetical integration.
- Why this is / is not agent-owned: The model chooses search and read actions and the graph returns their results, while validators shape which results are reported.
- Evidence: [questbunny_harness/__main__.py](https://github.com/IshaaWagh/research-agent-harness/blob/a88dc7a2ae02d96c71782cb112bbdc12cd9847fb/questbunny_harness/__main__.py#L42-L60), [questbunny_harness/agent.py](https://github.com/IshaaWagh/research-agent-harness/blob/a88dc7a2ae02d96c71782cb112bbdc12cd9847fb/questbunny_harness/agent.py#L37-L81), [questbunny_harness/trail.py](https://github.com/IshaaWagh/research-agent-harness/blob/a88dc7a2ae02d96c71782cb112bbdc12cd9847fb/questbunny_harness/trail.py#L194-L224), [tests/test_agent.py](https://github.com/IshaaWagh/research-agent-harness/blob/a88dc7a2ae02d96c71782cb112bbdc12cd9847fb/tests/test_agent.py#L31-L102)
- Basis: structural
- Confidence: high
- Caveats: It may end without a report, which the CLI records separately.

## S2 — Coordination

- State: —
- Function: Stabilization between distinct operational units.
- Disturbance / variety regulated: Multiple calls could contend for one run's budget.
- Decisive decision or feedback right: No distinct S1 units or decision path to adjust their behavior were supplied.
- Decision owner: One model chooses tool calls and locks protect its counters.
- Supporting / enforcement mechanisms: Per-run trail counters and declared framework profile.
- Closure path: A tool limit returns to the same agent.
- Boundary reachability: Checked single-agent profile, concurrent tool calls, and one-trail-per-query lifetime.
- Why this is / is not agent-owned: Synchronization preserves a single unit's budget and no subagent relationship is configured.
- Evidence: [questbunny_harness/agent.py](https://github.com/IshaaWagh/research-agent-harness/blob/a88dc7a2ae02d96c71782cb112bbdc12cd9847fb/questbunny_harness/agent.py#L37-L81), [questbunny_harness/trail.py](https://github.com/IshaaWagh/research-agent-harness/blob/a88dc7a2ae02d96c71782cb112bbdc12cd9847fb/questbunny_harness/trail.py#L56-L149), [tests/test_agent.py](https://github.com/IshaaWagh/research-agent-harness/blob/a88dc7a2ae02d96c71782cb112bbdc12cd9847fb/tests/test_agent.py#L170-L211)
- Basis: structural
- Confidence: high
- Caveats: Parallel tools are not separately authoritative operators.

### Absence scope

- Surfaces inspected: [questbunny_harness/agent.py](https://github.com/IshaaWagh/research-agent-harness/blob/a88dc7a2ae02d96c71782cb112bbdc12cd9847fb/questbunny_harness/agent.py#L37-L81), [questbunny_harness/trail.py](https://github.com/IshaaWagh/research-agent-harness/blob/a88dc7a2ae02d96c71782cb112bbdc12cd9847fb/questbunny_harness/trail.py#L56-L149), [tests/test_agent.py](https://github.com/IshaaWagh/research-agent-harness/blob/a88dc7a2ae02d96c71782cb112bbdc12cd9847fb/tests/test_agent.py#L170-L211)
- Plausible first-party paths checked: Checked single-agent profile, concurrent tool calls, and one-trail-per-query lifetime.
- Why no material first-party path remains: Synchronization preserves a single unit's budget and no subagent relationship is configured.

## S3 — Inside-and-now control

- State: —
- Function: Current control across a deployed operational whole.
- Disturbance / variety regulated: Quota, time and competing work commitments.
- Decisive decision or feedback right: No whole-system discretionary control and returned intervention path.
- Decision owner: The developer sets a fixed graph and call caps; user chooses a query.
- Supporting / enforcement mechanisms: Run caps, trail counters and error reporting.
- Closure path: Fixed limits can stop or curtail one invocation.
- Boundary reachability: Checked CLI, middleware limits, report and run persistence.
- Why this is / is not agent-owned: The package does not aggregate multiple operations or expose authoritative current priority/resource changes.
- Evidence: [questbunny_harness/__main__.py](https://github.com/IshaaWagh/research-agent-harness/blob/a88dc7a2ae02d96c71782cb112bbdc12cd9847fb/questbunny_harness/__main__.py#L18-L76), [questbunny_harness/agent.py](https://github.com/IshaaWagh/research-agent-harness/blob/a88dc7a2ae02d96c71782cb112bbdc12cd9847fb/questbunny_harness/agent.py#L23-L81), [questbunny_harness/runs.py](https://github.com/IshaaWagh/research-agent-harness/blob/a88dc7a2ae02d96c71782cb112bbdc12cd9847fb/questbunny_harness/runs.py)
- Basis: structural
- Confidence: high
- Caveats: Stored runs can inform external operator analysis.

### Absence scope

- Surfaces inspected: [questbunny_harness/__main__.py](https://github.com/IshaaWagh/research-agent-harness/blob/a88dc7a2ae02d96c71782cb112bbdc12cd9847fb/questbunny_harness/__main__.py#L18-L76), [questbunny_harness/agent.py](https://github.com/IshaaWagh/research-agent-harness/blob/a88dc7a2ae02d96c71782cb112bbdc12cd9847fb/questbunny_harness/agent.py#L23-L81), [questbunny_harness/runs.py](https://github.com/IshaaWagh/research-agent-harness/blob/a88dc7a2ae02d96c71782cb112bbdc12cd9847fb/questbunny_harness/runs.py)
- Plausible first-party paths checked: Checked CLI, middleware limits, report and run persistence.
- Why no material first-party path remains: The package does not aggregate multiple operations or expose authoritative current priority/resource changes.

## S3* — Complementary audit

- State: —
- Function: Complementary audit of an operational claim.
- Disturbance / variety regulated: A claimed quote might be absent or cite the wrong lead.
- Decisive decision or feedback right: No complementary actor with alternative evidence access and decision feedback into current control.
- Decision owner: A deterministic checker grades the report against text from the same operational tool trail.
- Supporting / enforcement mechanisms: Exact quote checking, excerpt labeling and duplicate detection.
- Closure path: Verified, excerpt-only and rejected records reach the user and JSON journal.
- Boundary reachability: Checked schema feedback and post-run checker for alternate access and a downstream control-return channel.
- Why this is / is not agent-owned: The checker reuses the ordinary run's captured sources and is a normal publication check. There is no separate audit path into current control.
- Evidence: [questbunny_harness/evidence.py](https://github.com/IshaaWagh/research-agent-harness/blob/a88dc7a2ae02d96c71782cb112bbdc12cd9847fb/questbunny_harness/evidence.py#L69-L139), [questbunny_harness/trace.py](https://github.com/IshaaWagh/research-agent-harness/blob/a88dc7a2ae02d96c71782cb112bbdc12cd9847fb/questbunny_harness/trace.py#L105-L131), [questbunny_harness/runs.py](https://github.com/IshaaWagh/research-agent-harness/blob/a88dc7a2ae02d96c71782cb112bbdc12cd9847fb/questbunny_harness/runs.py#L24-L79)
- Basis: structural
- Confidence: high
- Caveats: Report quote presence does not independently establish a source's correctness.

### Absence scope

- Surfaces inspected: [questbunny_harness/evidence.py](https://github.com/IshaaWagh/research-agent-harness/blob/a88dc7a2ae02d96c71782cb112bbdc12cd9847fb/questbunny_harness/evidence.py#L69-L139), [questbunny_harness/trace.py](https://github.com/IshaaWagh/research-agent-harness/blob/a88dc7a2ae02d96c71782cb112bbdc12cd9847fb/questbunny_harness/trace.py#L105-L131), [questbunny_harness/runs.py](https://github.com/IshaaWagh/research-agent-harness/blob/a88dc7a2ae02d96c71782cb112bbdc12cd9847fb/questbunny_harness/runs.py#L24-L79)
- Plausible first-party paths checked: Checked schema feedback and post-run checker for alternate access and a downstream control-return channel.
- Why no material first-party path remains: The checker reuses the ordinary run's captured sources and is a normal publication check. There is no separate audit path into current control.

## S4 — Outside-and-then intelligence

- State: —
- Function: Prospective external adaptation of system capability.
- Disturbance / variety regulated: External sources or search/model capabilities may change.
- Decisive decision or feedback right: No prospective capability-selection and adoption loop exists in the reviewed modes.
- Decision owner: Models and providers are selected in deployment settings. Current task choices belong to the researcher.
- Supporting / enforcement mechanisms: Trail discovery, provider config and saved report comparison.
- Closure path: New pages alter the current research trail and report only.
- Boundary reachability: Checked external search and follow-up, configuration and saved runs.
- Why this is / is not agent-owned: External information is sought to finish the current query, without an operative future capability option entering system control.
- Evidence: [questbunny_harness/agent.py](https://github.com/IshaaWagh/research-agent-harness/blob/a88dc7a2ae02d96c71782cb112bbdc12cd9847fb/questbunny_harness/agent.py#L37-L81), [questbunny_harness/trail.py](https://github.com/IshaaWagh/research-agent-harness/blob/a88dc7a2ae02d96c71782cb112bbdc12cd9847fb/questbunny_harness/trail.py#L80-L150), [questbunny_harness/runs.py](https://github.com/IshaaWagh/research-agent-harness/blob/a88dc7a2ae02d96c71782cb112bbdc12cd9847fb/questbunny_harness/runs.py)
- Basis: structural
- Confidence: high
- Caveats: Results may be compared externally.

### Absence scope

- Surfaces inspected: [questbunny_harness/agent.py](https://github.com/IshaaWagh/research-agent-harness/blob/a88dc7a2ae02d96c71782cb112bbdc12cd9847fb/questbunny_harness/agent.py#L37-L81), [questbunny_harness/trail.py](https://github.com/IshaaWagh/research-agent-harness/blob/a88dc7a2ae02d96c71782cb112bbdc12cd9847fb/questbunny_harness/trail.py#L80-L150), [questbunny_harness/runs.py](https://github.com/IshaaWagh/research-agent-harness/blob/a88dc7a2ae02d96c71782cb112bbdc12cd9847fb/questbunny_harness/runs.py)
- Plausible first-party paths checked: Checked external search and follow-up, configuration and saved runs.
- Why no material first-party path remains: External information is sought to finish the current query, without an operative future capability option entering system control.

## S5 — Policy and identity

- State: —
- Function: Ultimate identity and policy decision of the research harness.
- Disturbance / variety regulated: User queries may conflict with the scope or allowed source rules.
- Decisive decision or feedback right: No dispute/settlement path that updates the mandate and returns it to operations.
- Decision owner: Developer authors the tools and limits; operator chooses input and provider setup.
- Supporting / enforcement mechanisms: Provider profile, tool allowlist and explicit tool/source validation.
- Closure path: Rules constrain a single run and return errors for invalid action.
- Boundary reachability: Checked CLI, registered tool boundaries and page reader routing.
- Why this is / is not agent-owned: First-party settings and input checks apply fixed rules without deciding a changed identity or ultimate policy.
- Evidence: [questbunny_harness/agent.py](https://github.com/IshaaWagh/research-agent-harness/blob/a88dc7a2ae02d96c71782cb112bbdc12cd9847fb/questbunny_harness/agent.py#L23-L81), [questbunny_harness/__main__.py](https://github.com/IshaaWagh/research-agent-harness/blob/a88dc7a2ae02d96c71782cb112bbdc12cd9847fb/questbunny_harness/__main__.py#L24-L52), [questbunny_harness/trail.py](https://github.com/IshaaWagh/research-agent-harness/blob/a88dc7a2ae02d96c71782cb112bbdc12cd9847fb/questbunny_harness/trail.py#L194-L236)
- Basis: structural
- Confidence: high
- Caveats: External maintainers can revise those rules.

### Absence scope

- Surfaces inspected: [questbunny_harness/agent.py](https://github.com/IshaaWagh/research-agent-harness/blob/a88dc7a2ae02d96c71782cb112bbdc12cd9847fb/questbunny_harness/agent.py#L23-L81), [questbunny_harness/__main__.py](https://github.com/IshaaWagh/research-agent-harness/blob/a88dc7a2ae02d96c71782cb112bbdc12cd9847fb/questbunny_harness/__main__.py#L24-L52), [questbunny_harness/trail.py](https://github.com/IshaaWagh/research-agent-harness/blob/a88dc7a2ae02d96c71782cb112bbdc12cd9847fb/questbunny_harness/trail.py#L194-L236)
- Plausible first-party paths checked: Checked CLI, registered tool boundaries and page reader routing.
- Why no material first-party path remains: First-party settings and input checks apply fixed rules without deciding a changed identity or ultimate policy.

## Recursion

One researcher agent per invocation. Parallel calls are actions of that agent.

## Variety and escalation

The researcher has separate bounded search/read and model call counts. The trail preserves lead origin and tool evidence. The CLI distinguishes an answered run from provider errors or termination without a report.

## Evidence gaps

Pinned offline fixture assertions verified page-backed, excerpt-only and unsupported-quote outcomes. The full DeepAgents integration suite and live provider/search calls were outside execution because the pinned graph/test dependencies were unavailable. Quote matching verifies presence in returned text, not semantic entailment. GitHub SPDX metadata is NOASSERTION.
