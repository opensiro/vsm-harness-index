---
harness_id: poly-agent-harness
project_name: Poly Agent Harness
repository: https://github.com/renshuomeng/poly-agent-harness
review_ref: b3e7529293f7782e503ccf84dd66227b50b966d7
reviewed_at: 2026-12-24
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

# Poly Agent Harness

## Review boundary

- System in focus: Packaged Python Harness.review and related provider/skill/ledger components.
- Purpose and identity: Produce a textual solution by parallel analysis and bounded critique/revision.
- Relevant environment: Caller, configured OpenAI-compatible and Gemini services, task inputs and local skill files.
- Standard-distribution boundary: First-party harness, providers, local registry, ledger and documented live-use composition.
- Credited operating / distribution surfaces: Harness.review with model-backed author/critic and optional fan-out; CLI mock demo for structural witness.
- Adjacent first-party surfaces excluded from ownership: CI and tests; external model APIs/Pi/Paseo are dependencies, not borrowed organization.
- First-party operating / deployment modes considered: Live library composition, offline mock review/demo and static skills lookup.
- Recursion level: One task workflow with roles, not whole developer organization.
- Reviewed revision: b3e7529293f7782e503ccf84dd66227b50b966d7
- Observation date: 2026-12-24
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Harness coordinates a TaskGroup of optional analysis calls; author receives notes and produces a draft. Critic receives task plus draft, returns exact approval or correction, and the author revises within caller-specified cap. Router handles transient provider errors and fallback. CLI resolves keyword-matched skills via an in-process registry, then records events and exports a report; no model-driven MCP tool calls are wired in that path.

## Operational model

Distinct configured model roles contribute notes, author content and reviewer corrections. Their discretionary text generation is the productive S1 outcome. Routing and gating are deterministic; the review is part of the task's ordinary production loop.

## S1 — Operations

- State: A
- Function: Generate and iteratively improve task-specific deliverables.
- Disturbance / variety regulated: Different tasks, analytical perspectives, draft deficiencies and feedback.
- Decisive decision or feedback right: Models generate notes, author solution/revision, critic discretionary correction or approval.
- Decision owner: Configured author/critic and analysis model roles.
- Supporting / enforcement mechanisms: Harness.review/fan_out, provider Router, skills match, Ledger, bounded review rounds.
- Closure path: Role notes → author draft → critic judgment → revised draft or APPROVED/bounded outcome returned.
- Boundary reachability: README live-provider example calls Harness.review with Gemini/OpenAI Router and roles; providers implement real completion; test_workflow witnesses fan-in and revisions.
- Why this is / is not agent-owned: Models determine the content and corrections; runtime only runs fixed workflow and exact verdict gate.
- Evidence: [src/poly_agent_harness/orchestrator.py](https://github.com/renshuomeng/poly-agent-harness/blob/b3e7529293f7782e503ccf84dd66227b50b966d7/src/poly_agent_harness/orchestrator.py); [src/poly_agent_harness/providers.py](https://github.com/renshuomeng/poly-agent-harness/blob/b3e7529293f7782e503ccf84dd66227b50b966d7/src/poly_agent_harness/providers.py); [README.md](https://github.com/renshuomeng/poly-agent-harness/blob/b3e7529293f7782e503ccf84dd66227b50b966d7/README.md); [tests/test_workflow.py](https://github.com/renshuomeng/poly-agent-harness/blob/b3e7529293f7782e503ccf84dd66227b50b966d7/tests/test_workflow.py)
- Basis: structural
- Confidence: high
- Caveats: Pinned source and tests inspected; no live provider call claimed.

## S2 — Coordination

- State: —
- Function: Attenuate inter-S1 interference.
- Disturbance / variety regulated: Parallel analysts may disagree, but no concrete interference between owned operations is identified.
- Decisive decision or feedback right: Author synthesizes notes into its own deliverable, not regulation of analysts' subsequent behavior.
- Decision owner: Author decides draft; TaskGroup joins fixed role calls.
- Supporting / enforcement mechanisms: Fan_out, roles mapping, Ledger parent edges.
- Closure path: All notes delivered to draft once. No returned coordination decision to analyst peers.
- Why this is / is not agent-owned: Independent role calls and fan-in are a decomposition/aggregation workflow, not an S2-specific conflict attenuation relation.
- Evidence: [src/poly_agent_harness/orchestrator.py](https://github.com/renshuomeng/poly-agent-harness/blob/b3e7529293f7782e503ccf84dd66227b50b966d7/src/poly_agent_harness/orchestrator.py); [src/poly_agent_harness/ledger.py](https://github.com/renshuomeng/poly-agent-harness/blob/b3e7529293f7782e503ccf84dd66227b50b966d7/src/poly_agent_harness/ledger.py); [tests/test_workflow.py](https://github.com/renshuomeng/poly-agent-harness/blob/b3e7529293f7782e503ccf84dd66227b50b966d7/tests/test_workflow.py)
- Basis: structural
- Confidence: high
- Caveats: Pinned source and tests inspected; no live provider call claimed.

### Absence scope

- Surfaces inspected: Role dispatch, join, notes merging, ledger dependency links and parallel tests.
- Plausible first-party paths checked: Checked author reconciliation and critic feedback for distinct S1 interference and mutual adjustment. No peer interference or regulatory feedback to analysis units is supplied.
- Why no material first-party path remains: Independent role calls and fan-in are a decomposition/aggregation workflow, not an S2-specific conflict attenuation relation.

## S3 — Current control

- State: —
- Function: Whole-system present control.
- Disturbance / variety regulated: Provider failure, task quality, iterations and resource consumption.
- Decisive decision or feedback right: Router retries/fallbacks and max_rounds fixed by caller; critic decides quality of one draft.
- Decision owner: Deterministic orchestration and caller configuration.
- Supporting / enforcement mechanisms: Provider Router, ledger cost/latency, outcome approved flag.
- Closure path: Retry or fallback on provider failure; revise or return bounded outcome. No whole-system current commitments adjusted.
- Why this is / is not agent-owned: Model quality judgment is inside one task. Metrics and thresholds cannot choose aggregate allocation or priorities.
- Evidence: [src/poly_agent_harness/providers.py](https://github.com/renshuomeng/poly-agent-harness/blob/b3e7529293f7782e503ccf84dd66227b50b966d7/src/poly_agent_harness/providers.py); [src/poly_agent_harness/orchestrator.py](https://github.com/renshuomeng/poly-agent-harness/blob/b3e7529293f7782e503ccf84dd66227b50b966d7/src/poly_agent_harness/orchestrator.py); [src/poly_agent_harness/ledger.py](https://github.com/renshuomeng/poly-agent-harness/blob/b3e7529293f7782e503ccf84dd66227b50b966d7/src/poly_agent_harness/ledger.py); [src/poly_agent_harness/cli.py](https://github.com/renshuomeng/poly-agent-harness/blob/b3e7529293f7782e503ccf84dd66227b50b966d7/src/poly_agent_harness/cli.py)
- Basis: structural
- Confidence: high
- Caveats: Pinned source and tests inspected; no live provider call claimed.

### Absence scope

- Surfaces inspected: Provider routing, ledger and bounded review outcome/CLI.
- Plausible first-party paths checked: Checked provider health switching, caller limits, critic and ledger for aggregate current control and parent return. These operate statically inside a task.
- Why no material first-party path remains: Model quality judgment is inside one task. Metrics and thresholds cannot choose aggregate allocation or priorities.

## S3* — Complementary audit

- State: —
- Function: Complementary independent audit rather than ordinary production verification.
- Disturbance / variety regulated: Errors/missing evidence in author draft; possible independent operational reality claim.
- Decisive decision or feedback right: Critic can judge draft quality but receives the draft and task, not independent access to operation.
- Decision owner: Critic owns routine review; author revises.
- Supporting / enforcement mechanisms: Exact APPROVED string, reviewer feedback prompt, review loop, skills and ledger.
- Closure path: Critic feedback is reinjected before next draft; approval stops the normal pipeline.
- Why this is / is not agent-owned: A separate model/persona is not independently sourced S3*. The ordinary author/critic path is product QA; no complementary access against a management reporting channel or separate control return.
- Evidence: [src/poly_agent_harness/orchestrator.py](https://github.com/renshuomeng/poly-agent-harness/blob/b3e7529293f7782e503ccf84dd66227b50b966d7/src/poly_agent_harness/orchestrator.py); [src/poly_agent_harness/cli.py](https://github.com/renshuomeng/poly-agent-harness/blob/b3e7529293f7782e503ccf84dd66227b50b966d7/src/poly_agent_harness/cli.py); [skills/code-review-loop/SKILL.md](https://github.com/renshuomeng/poly-agent-harness/blob/b3e7529293f7782e503ccf84dd66227b50b966d7/skills/code-review-loop/SKILL.md); [skills/paper-experiment-audit/SKILL.md](https://github.com/renshuomeng/poly-agent-harness/blob/b3e7529293f7782e503ccf84dd66227b50b966d7/skills/paper-experiment-audit/SKILL.md); [tests/test_workflow.py](https://github.com/renshuomeng/poly-agent-harness/blob/b3e7529293f7782e503ccf84dd66227b50b966d7/tests/test_workflow.py)
- Basis: structural
- Confidence: high
- Caveats: Pinned source and tests inspected; no live provider call claimed.

### Absence scope

- Surfaces inspected: Critic prompt inputs, revision loop, workflow tests, tool registry and packaged skill texts.
- Plausible first-party paths checked: Checked whether criticism or skill audit performs independent evidence retrieval or complementary claim verification. Registry resolves skill text; critic gets task and draft only, no independent inspection path.
- Why no material first-party path remains: A separate model/persona is not independently sourced S3*. The ordinary author/critic path is product QA; no complementary access against a management reporting channel or separate control return.

## S4 — Intelligence

- State: —
- Function: Prospective external adaptation of the harness.
- Disturbance / variety regulated: Changes in model APIs, future workflows and evaluation practices.
- Decisive decision or feedback right: No option development and adoption loop for harness capability.
- Decision owner: Caller selects models, skills and config.
- Supporting / enforcement mechanisms: Provider retry/fallback, keyword Skill matching, static skill Markdown.
- Closure path: Matched skill augments immediate task; fallback recovers current call; no durable prospective capability update.
- Why this is / is not agent-owned: Changing provider for a failed call and injecting static instructions are present-task support, not outside-and-then intelligence.
- Evidence: [src/poly_agent_harness/providers.py](https://github.com/renshuomeng/poly-agent-harness/blob/b3e7529293f7782e503ccf84dd66227b50b966d7/src/poly_agent_harness/providers.py); [src/poly_agent_harness/skill_registry.py](https://github.com/renshuomeng/poly-agent-harness/blob/b3e7529293f7782e503ccf84dd66227b50b966d7/src/poly_agent_harness/skill_registry.py); [src/poly_agent_harness/cli.py](https://github.com/renshuomeng/poly-agent-harness/blob/b3e7529293f7782e503ccf84dd66227b50b966d7/src/poly_agent_harness/cli.py); [README.md](https://github.com/renshuomeng/poly-agent-harness/blob/b3e7529293f7782e503ccf84dd66227b50b966d7/README.md)
- Basis: structural
- Confidence: high
- Caveats: Pinned source and tests inspected; no live provider call claimed.

### Absence scope

- Surfaces inspected: Provider fallback, skill registry and demo/live modes.
- Plausible first-party paths checked: Checked model switching, loaded instructions and ledger as adaptive feedback, including caller modes. No future environmental analysis with returned option adoption.
- Why no material first-party path remains: Changing provider for a failed call and injecting static instructions are present-task support, not outside-and-then intelligence.

## S5 — Policy

- State: —
- Function: Identity/ultimate-policy closure.
- Disturbance / variety regulated: Potential purpose or ultimate-permission conflict.
- Decisive decision or feedback right: No policy matter intake and binding authoritative returned decision.
- Decision owner: Caller selects static allow_write, skills and workflow.
- Supporting / enforcement mechanisms: Registry write denial, provider config, workflow bounds.
- Closure path: Preconfigured permissions and prompts enforced for each task.
- Why this is / is not agent-owned: Tool gates and prompts express externally configured constraints; no identity-tension decision process is supplied.
- Evidence: [src/poly_agent_harness/mcp_adapter.py](https://github.com/renshuomeng/poly-agent-harness/blob/b3e7529293f7782e503ccf84dd66227b50b966d7/src/poly_agent_harness/mcp_adapter.py); [src/poly_agent_harness/orchestrator.py](https://github.com/renshuomeng/poly-agent-harness/blob/b3e7529293f7782e503ccf84dd66227b50b966d7/src/poly_agent_harness/orchestrator.py); [src/poly_agent_harness/cli.py](https://github.com/renshuomeng/poly-agent-harness/blob/b3e7529293f7782e503ccf84dd66227b50b966d7/src/poly_agent_harness/cli.py); [README.md](https://github.com/renshuomeng/poly-agent-harness/blob/b3e7529293f7782e503ccf84dd66227b50b966d7/README.md)
- Basis: structural
- Confidence: high
- Caveats: Pinned source and tests inspected; no live provider call claimed.

### Absence scope

- Surfaces inspected: Registry write gate, static role/skill prompts, CLI and construction examples.
- Plausible first-party paths checked: Checked permission/approval controls, critic approval and caller configuration for legitimate parent policy return. All concern technical/task-level choices.
- Why no material first-party path remains: Tool gates and prompts express externally configured constraints; no identity-tension decision process is supplied.

## Recursion

Roles exchange task messages; no nested viable organization shown.

## Variety and escalation

Retry, fallback, fixed bounded review and strict approval text limit task variety. Failure/UNAPPROVED returns to caller; no organizational escalation path evidenced.

## Evidence gaps

Source and tests inspected; no real API invocation or independent review performed. The shipped CLI uses mock providers; documented live library composition wires real providers. Skills naming does not establish function-specific ownership.
