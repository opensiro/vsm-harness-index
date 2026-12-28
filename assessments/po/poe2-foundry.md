---
harness_id: poe2-foundry
project_name: PoE2 Foundry
repository: https://github.com/11wonder/poe2-foundry
review_ref: 7ed78f24e1454bb1ac35247a80ec5f12ecfd055d
reviewed_at: 2026-12-10
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: —
autonomy_s3: —
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---
# PoE2 Foundry

## Review boundary

- System in focus: local PoE2 domain agent harness and offline atlas.
- Purpose and identity: produce grounded build, skill, gear and mechanics advice.
- Relevant environment: player questions, game data and patch changes, model API and local resources.
- Standard-distribution boundary: Python web/CLI runtime, local data and deterministic tools, expert loops, user settings and updater.
- Credited operating / distribution surfaces: agent_demo.py, multi_agent.py, web_ui.py and its client, local atlas data, settings and supported update.
- Adjacent first-party surfaces excluded from ownership: development tests, design/handoff, maintainer release process; data acquisition scripts inspected for possible adaptation but not agent-owned.
- First-party operating / deployment modes considered: single agent, rule-selected single expert, multi-expert concurrent synthesis, local user settings and update.
- Recursion level: one local Foundry deployment; not game developer or upstream model provider.
- Reviewed revision: 7ed78f24e1454bb1ac35247a80ec5f12ecfd055d
- Observation date: 2026-12-10
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Python loads structured offline game data, exposes deterministic search/ranking/probability/pathfinding functions, and calls compatible chat APIs. Model-selected tool calls return observations until a reply or step limit. Multi mode uses fixed rule routing and parallel domain-specific experts, then a report-only model synthesizer. Browser settings and custom logic affect future calls; updater fetches prepared releases. [agent_demo.py](https://github.com/11wonder/poe2-foundry/blob/7ed78f24e1454bb1ac35247a80ec5f12ecfd055d/agent_demo.py); [multi_agent.py](https://github.com/11wonder/poe2-foundry/blob/7ed78f24e1454bb1ac35247a80ec5f12ecfd055d/multi_agent.py); [web_ui.py](https://github.com/11wonder/poe2-foundry/blob/7ed78f24e1454bb1ac35247a80ec5f12ecfd055d/web_ui.py); [updater.py](https://github.com/11wonder/poe2-foundry/blob/7ed78f24e1454bb1ac35247a80ec5f12ecfd055d/updater.py); [README.md](https://github.com/11wonder/poe2-foundry/blob/7ed78f24e1454bb1ac35247a80ec5f12ecfd055d/README.md).

## Operational model

Model tool-action-observation loops own local query decisions. Gear, skill, passive and mechanism experts produce complementary facts; final synthesizer resolves response conflicts but does not redirect experts. Deterministic limits and routing are support; player chooses mode and settings.

## S1 — Operations

- State: A
- Function: Provide model-directed PoE2 build and mechanics analysis grounded in offline atlas
- Disturbance / variety regulated: Uncertain player queries, numerical data and tool results
- Decisive decision or feedback right: Choose tool calls, arguments, subsequent queries and final domain advice
- Decision owner: Single model or domain expert model
- Supporting / enforcement mechanisms: Local database, deterministic search/ranking/BFS/probability tools, context limits, model API dispatch
- Closure path: The actual /api/chat route enters single-agent run_chat or run_multi_agent; the latter invokes the domain expert model's tool-call loop. Tool outputs are returned as tool messages; the next model call chooses further lookup or completion. The CLI has the equivalent bounded run_agent_turn loop.
- Boundary reachability: Web /api/chat routes to run_chat or run_multi_agent; CLI run_agent_turn and run_expert are actual loops
- Why this is / is not agent-owned: Without model no discretionary investigation or synthesis, only deterministic lookup
- Evidence: [agent_demo.py](https://github.com/11wonder/poe2-foundry/blob/7ed78f24e1454bb1ac35247a80ec5f12ecfd055d/agent_demo.py); [multi_agent.py](https://github.com/11wonder/poe2-foundry/blob/7ed78f24e1454bb1ac35247a80ec5f12ecfd055d/multi_agent.py); [web_ui.py](https://github.com/11wonder/poe2-foundry/blob/7ed78f24e1454bb1ac35247a80ec5f12ecfd055d/web_ui.py); [agent_demo.py:2342-2380](https://github.com/11wonder/poe2-foundry/blob/7ed78f24e1454bb1ac35247a80ec5f12ecfd055d/agent_demo.py#L2342-L2380); [multi_agent.py:205-300](https://github.com/11wonder/poe2-foundry/blob/7ed78f24e1454bb1ac35247a80ec5f12ecfd055d/multi_agent.py#L205-L300); [multi_agent.py:423-486](https://github.com/11wonder/poe2-foundry/blob/7ed78f24e1454bb1ac35247a80ec5f12ecfd055d/multi_agent.py#L423-L486); [web_ui.py:660-708](https://github.com/11wonder/poe2-foundry/blob/7ed78f24e1454bb1ac35247a80ec5f12ecfd055d/web_ui.py#L660-L708)
- Basis: structural
- Confidence: high
- Caveats: Structural evidence, configured API needed.

## S2 — Coordination

- State: —
- Function: No supplied inter-unit coordination feedback loop
- Disturbance / variety regulated: Possible duplicated queries or conflicting advice between gear/skill/mechanism/passive reports
- Decisive decision or feedback right: No evidenced mutual adjustment decision or closure
- Decision owner: Fixed router and tool scopes; final synthesizer chooses answer
- Supporting / enforcement mechanisms: EXPERT_META, local_route_query, forced search_mechanism scope, thread pool, report aggregation
- Closure path: The local keyword router selects fixed domain scopes; each expert independently executes read-only queries. After all futures settle, the model synthesizer consumes report text and produces one response without a tool list or a return/reassignment edge to the expert loops. Conflicts in advice are resolved as part of output production, not as subsequent S1 coordination.
- Why this is / is not agent-owned: Fixed decomposition and output conflict resolution do not feed a coordination decision back to S1 units
- Evidence: [multi_agent.py](https://github.com/11wonder/poe2-foundry/blob/7ed78f24e1454bb1ac35247a80ec5f12ecfd055d/multi_agent.py); [agent_demo.py](https://github.com/11wonder/poe2-foundry/blob/7ed78f24e1454bb1ac35247a80ec5f12ecfd055d/agent_demo.py); [web_ui.py](https://github.com/11wonder/poe2-foundry/blob/7ed78f24e1454bb1ac35247a80ec5f12ecfd055d/web_ui.py); [multi_agent.py:24-47](https://github.com/11wonder/poe2-foundry/blob/7ed78f24e1454bb1ac35247a80ec5f12ecfd055d/multi_agent.py#L24-L47); [multi_agent.py:303-367](https://github.com/11wonder/poe2-foundry/blob/7ed78f24e1454bb1ac35247a80ec5f12ecfd055d/multi_agent.py#L303-L367); [multi_agent.py:370-422](https://github.com/11wonder/poe2-foundry/blob/7ed78f24e1454bb1ac35247a80ec5f12ecfd055d/multi_agent.py#L370-L422); [multi_agent.py:488-551](https://github.com/11wonder/poe2-foundry/blob/7ed78f24e1454bb1ac35247a80ec5f12ecfd055d/multi_agent.py#L488-L551)
- Basis: structural
- Confidence: high
- Caveats: Domain recommendations may conflict; final synthesis is part of answer production.

### Absence scope

- Surfaces inspected: Expert tool scopes, routing and concurrent execution, synthesis and UI result flow
- Plausible first-party paths checked: Shared database access, forced gear/skill scope, cross-report conflict checks, subsequent query
- Why no material first-party path remains: Read-only experts have no evidenced inter-unit interference requiring mutual regulation; final synthesizer does not return corrective assignments or adjust subsequent expert behavior.

## S3 — Inside-and-now control

- State: —
- Function: No supplied whole-harness current commitment or resource regulation
- Disturbance / variety regulated: Request timeouts, max steps, progress, cancellation and configured model selection
- Decisive decision or feedback right: No evidenced whole-current allocation decision
- Decision owner: User selects mode/settings and cancels request; runtime enforces
- Supporting / enforcement mechanisms: Settings loader, local route, per-request progress/cancel, max step limits
- Closure path: The model selects facts/actions only inside one bounded user query. Mode, fast_model, context limits, per-request progress and cancellation are user-configured/request-local. A coordinator prompt consolidates the answer, not shared ongoing commitments. Neither user settings nor one-request cancellation supplies a distinct whole-current management return path.
- Why this is / is not agent-owned: Routing and synthesizing one build is task execution; per-request settings and cancellation alone do not establish whole-system current control
- Evidence: [multi_agent.py](https://github.com/11wonder/poe2-foundry/blob/7ed78f24e1454bb1ac35247a80ec5f12ecfd055d/multi_agent.py); [agent_demo.py](https://github.com/11wonder/poe2-foundry/blob/7ed78f24e1454bb1ac35247a80ec5f12ecfd055d/agent_demo.py); [web_ui.py](https://github.com/11wonder/poe2-foundry/blob/7ed78f24e1454bb1ac35247a80ec5f12ecfd055d/web_ui.py); [web_ui.html](https://github.com/11wonder/poe2-foundry/blob/7ed78f24e1454bb1ac35247a80ec5f12ecfd055d/web_ui.html); [multi_agent.py:423-551](https://github.com/11wonder/poe2-foundry/blob/7ed78f24e1454bb1ac35247a80ec5f12ecfd055d/multi_agent.py#L423-L551); [agent_demo.py:196-255](https://github.com/11wonder/poe2-foundry/blob/7ed78f24e1454bb1ac35247a80ec5f12ecfd055d/agent_demo.py#L196-L255); [web_ui.py:185-260](https://github.com/11wonder/poe2-foundry/blob/7ed78f24e1454bb1ac35247a80ec5f12ecfd055d/web_ui.py#L185-L260); [web_ui.py:660-716](https://github.com/11wonder/poe2-foundry/blob/7ed78f24e1454bb1ac35247a80ec5f12ecfd055d/web_ui.py#L660-L716)
- Basis: structural
- Confidence: high
- Caveats: No qualifying autonomous or parent current-regulation path identified.

### Absence scope

- Surfaces inspected: Single/multi expert execution, progress and cancellation, runtime settings and UI mode/model selection
- Plausible first-party paths checked: Expert selection, fast model, token/step budget, cancel, current UI progress
- Why no material first-party path remains: No whole-system current-commitment view tied to substantive intervention; only request-local execution and preferences.

## S3* — Complementary audit

- State: —
- Function: No independent complementary audit path feeding current control
- Disturbance / variety regulated: Risk of invented values or conflicting model reports
- Decisive decision or feedback right: No separately owned audit of operational claim
- Decision owner: Operational expert and final synthesizer; developer runs data checks
- Supporting / enforcement mechanisms: Tool-first requirement, deterministic lookup, tool trace, synthesis prompt, data_health checks
- Closure path: The synthesizer receives expert report text, not an independent database tool channel; data_health checks the local corpus's integrity and format rather than independently challenging operational or management claims and returning corrective control. Tool-first grounding and normal response synthesis are part of S1.
- Why this is / is not agent-owned: Routine model synthesis consumes expert reports, not independent source observations; data health checks data structure rather than agent claims
- Evidence: [multi_agent.py](https://github.com/11wonder/poe2-foundry/blob/7ed78f24e1454bb1ac35247a80ec5f12ecfd055d/multi_agent.py); [agent_demo.py](https://github.com/11wonder/poe2-foundry/blob/7ed78f24e1454bb1ac35247a80ec5f12ecfd055d/agent_demo.py); [data_health.py](https://github.com/11wonder/poe2-foundry/blob/7ed78f24e1454bb1ac35247a80ec5f12ecfd055d/data_health.py); [README.md](https://github.com/11wonder/poe2-foundry/blob/7ed78f24e1454bb1ac35247a80ec5f12ecfd055d/README.md); [multi_agent.py:370-422](https://github.com/11wonder/poe2-foundry/blob/7ed78f24e1454bb1ac35247a80ec5f12ecfd055d/multi_agent.py#L370-L422); [multi_agent.py:530-551](https://github.com/11wonder/poe2-foundry/blob/7ed78f24e1454bb1ac35247a80ec5f12ecfd055d/multi_agent.py#L530-L551); [agent_demo.py:2164-2197](https://github.com/11wonder/poe2-foundry/blob/7ed78f24e1454bb1ac35247a80ec5f12ecfd055d/agent_demo.py#L2164-L2197); [data_health.py:348-406](https://github.com/11wonder/poe2-foundry/blob/7ed78f24e1454bb1ac35247a80ec5f12ecfd055d/data_health.py#L348-L406)
- Basis: structural
- Confidence: high
- Caveats: Tool traces are ordinary operational evidence.

### Absence scope

- Surfaces inspected: Expert reports/tool traces, synthesizer input, data_health, tests and tool guards
- Plausible first-party paths checked: Cross-report conflict check, raw database access, data integrity test, tool-first rule
- Why no material first-party path remains: Synthesizer receives reports and no independent tool access; data checks are database integrity/development checks, not complementary audit returning to current control.

## S4 — Outside-and-then intelligence

- State: —
- Function: No supplied prospective external adaptation deliberation
- Disturbance / variety regulated: Game seasons/patches, updated data or software, model provider choice
- Decisive decision or feedback right: No evidenced option-generating adaptation judgment
- Decision owner: Operator can select update or manually refresh data and settings
- Supporting / enforcement mechanisms: GitHub release check and installer, scraper scripts, preserved custom logic, runtime settings
- Closure path: The updater discovers a prebuilt GitHub release, then user-triggered apply_update downloads and replaces files while preserving local settings and custom logic; restart activates the supplied release. This is consumption of externally produced adaptation, not model-based external future distinction, option development and return to current capability. User may choose whether to install, but no first-party parent prospective deliberation is provided.
- Why this is / is not agent-owned: Release polling and applying externally prepared update are not a first-party outside-and-then modeling/option loop
- Evidence: [updater.py](https://github.com/11wonder/poe2-foundry/blob/7ed78f24e1454bb1ac35247a80ec5f12ecfd055d/updater.py); [web_ui.py](https://github.com/11wonder/poe2-foundry/blob/7ed78f24e1454bb1ac35247a80ec5f12ecfd055d/web_ui.py); [agent_demo.py](https://github.com/11wonder/poe2-foundry/blob/7ed78f24e1454bb1ac35247a80ec5f12ecfd055d/agent_demo.py); [README.md](https://github.com/11wonder/poe2-foundry/blob/7ed78f24e1454bb1ac35247a80ec5f12ecfd055d/README.md); [data_health.py](https://github.com/11wonder/poe2-foundry/blob/7ed78f24e1454bb1ac35247a80ec5f12ecfd055d/data_health.py); [updater.py:58-111](https://github.com/11wonder/poe2-foundry/blob/7ed78f24e1454bb1ac35247a80ec5f12ecfd055d/updater.py#L58-L111); [updater.py:150-228](https://github.com/11wonder/poe2-foundry/blob/7ed78f24e1454bb1ac35247a80ec5f12ecfd055d/updater.py#L150-L228); [web_ui.py:846-876](https://github.com/11wonder/poe2-foundry/blob/7ed78f24e1454bb1ac35247a80ec5f12ecfd055d/web_ui.py#L846-L876); [agent_demo.py:196-255](https://github.com/11wonder/poe2-foundry/blob/7ed78f24e1454bb1ac35247a80ec5f12ecfd055d/agent_demo.py#L196-L255); [README.md:68-78](https://github.com/11wonder/poe2-foundry/blob/7ed78f24e1454bb1ac35247a80ec5f12ecfd055d/README.md#L68-L78)
- Basis: structural
- Confidence: high
- Caveats: Parent may independently reason about patches; not supplied by harness.

### Absence scope

- Surfaces inspected: Release updater, data refresh instructions, data integrity checker, custom logic and settings
- Plausible first-party paths checked: Season data scrape, latest-release notification, preservation/reference copy of official custom logic, operator update
- Why no material first-party path remains: These refresh data/code or preferences; no shipped future-environment model generating options and returning adaptation decisions through current control.

## S5 — Policy and identity

- State: —
- Function: No supplied identity or ultimate-policy issue resolution
- Disturbance / variety regulated: Domain scope, factual grounding, user custom logic
- Decisive decision or feedback right: No evidenced identity-level issue routed to ultimate authority and returned
- Decision owner: Developer authors domain guardrails, user edits custom logic
- Supporting / enforcement mechanisms: System/expert prompts, logic editor, settings
- Closure path: The user may edit custom_logic and settings; the next expert/single system prompt incorporates the local text. This governs how a particular domain answer is produced. Domain restriction and tool grounding are preauthored constraints; no identity-level matter is referred to an ultimate authority and returned as a governing policy.
- Why this is / is not agent-owned: Configurable domain advice rules and scope constraints do not establish ultimate policy closure
- Evidence: [agent_demo.py](https://github.com/11wonder/poe2-foundry/blob/7ed78f24e1454bb1ac35247a80ec5f12ecfd055d/agent_demo.py); [multi_agent.py](https://github.com/11wonder/poe2-foundry/blob/7ed78f24e1454bb1ac35247a80ec5f12ecfd055d/multi_agent.py); [web_ui.py](https://github.com/11wonder/poe2-foundry/blob/7ed78f24e1454bb1ac35247a80ec5f12ecfd055d/web_ui.py); [README.md](https://github.com/11wonder/poe2-foundry/blob/7ed78f24e1454bb1ac35247a80ec5f12ecfd055d/README.md); [agent_demo.py:2164-2197](https://github.com/11wonder/poe2-foundry/blob/7ed78f24e1454bb1ac35247a80ec5f12ecfd055d/agent_demo.py#L2164-L2197); [agent_demo.py:235-255](https://github.com/11wonder/poe2-foundry/blob/7ed78f24e1454bb1ac35247a80ec5f12ecfd055d/agent_demo.py#L235-L255); [multi_agent.py:52-123](https://github.com/11wonder/poe2-foundry/blob/7ed78f24e1454bb1ac35247a80ec5f12ecfd055d/multi_agent.py#L52-L123); [web_ui.py:893-916](https://github.com/11wonder/poe2-foundry/blob/7ed78f24e1454bb1ac35247a80ec5f12ecfd055d/web_ui.py#L893-L916); [README.md:68-78](https://github.com/11wonder/poe2-foundry/blob/7ed78f24e1454bb1ac35247a80ec5f12ecfd055d/README.md#L68-L78)
- Basis: structural
- Confidence: high
- Caveats: Upstream development governance excluded.

### Absence scope

- Surfaces inspected: System/expert prompts, custom_logic editing and update preservation, settings, contributor guidance
- Plausible first-party paths checked: User domain-rule edits, PoE2-only constraint, provider choice, release governance
- Why no material first-party path remains: No shipped identity/policy dispute-to-authority-to-operation loop; only preauthored constraints and guidance.

## Recursion

Four expert loops are bounded domain work roles, not evidenced recursively viable systems.

## Variety and escalation

Model tool results, context trimming, max steps and cancellation regulate request execution; errors/limits return to player for follow-up.

## Evidence gaps

Same-ref evidence deepening under Index issue #3955 (batch #3942). All six states retained after inspecting actual query routing, scoped expert tool loops, report-only synthesis, request-local limits, data health, release installation and custom logic injection. High confidence concerns bounded structural ownership/absence, not accuracy of game data, live model performance or independent secondary agreement.
