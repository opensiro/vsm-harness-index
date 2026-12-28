---
harness_id: meridian-agent
project_name: Meridian Agent
repository: https://github.com/AimenSayoud/meridian-agent
review_ref: 993c5f8fdcd14fd54dc2443db6ec2f9794eca6ea
reviewed_at: 2026-12-08
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: excluded-no-agentic-vsm
autonomy_s1: —
autonomy_s2: —
autonomy_s3: —
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---

# Meridian Agent

## Review boundary

- System in focus: The shipped Meridian scientific QA graph and its public CLI/API deployments.
- Purpose and identity: Answer Earth-observation questions with cited retrieval results.
- Relevant environment: Technical queries, corpus, STAC and publications data, configured provider and operator-selected retrieval modes.
- Standard-distribution boundary: Python package CLI, FastAPI, state graph and shipped MCP tools; optional provider class counted only where source wiring supports it.
- Credited operating / distribution surfaces: `meridian ask`, `/api/chat`, `/api/chat/stream`, shipped tool dispatch, citation validation and optional Python client injection.
- Adjacent first-party surfaces excluded from ownership: Golden-case evaluation, MLflow and generated showcase reports; consumer-composed external MCP agents.
- First-party operating / deployment modes considered: Default deterministic graph and explicit Python `llm=` injection of the shipped optional synthesizer.
- Recursion level: One scientific QA request in one deployment.
- Reviewed revision: 993c5f8fdcd14fd54dc2443db6ec2f9794eca6ea
- Observation date: 2026-12-08
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The CLI and HTTP endpoints call `run_agent`, which compiles a finite graph. The input guard can end the graph. Otherwise the router picks tools, a fixed dispatch runs them, synthesis consumes results and the citation validator either releases or replaces the answer. The default graph constructs a deterministic client. The shipped optional remote client inherits the same deterministic router and replaces only synthesis. [meridian/graph.py](https://github.com/AimenSayoud/meridian-agent/blob/993c5f8fdcd14fd54dc2443db6ec2f9794eca6ea/meridian/graph.py#L34-L226), [meridian/cli.py](https://github.com/AimenSayoud/meridian-agent/blob/993c5f8fdcd14fd54dc2443db6ec2f9794eca6ea/meridian/cli.py), [api/main.py](https://github.com/AimenSayoud/meridian-agent/blob/993c5f8fdcd14fd54dc2443db6ec2f9794eca6ea/api/main.py#L47-L84), [meridian/llm.py](https://github.com/AimenSayoud/meridian-agent/blob/993c5f8fdcd14fd54dc2443db6ec2f9794eca6ea/meridian/llm.py#L26-L155)

## Operational model

Canonical disposition: exclude from the agentic VSM corpus. The shipped query paths execute a deterministic research workflow. The optional provider can phrase an answer using selected evidence but cannot choose or repeat an environmental action through the shipped graph. Custom implementations of the injection protocol would be downstream composition.

## S1 — Operations

- State: —
- Function: Produce an evidence-backed scientific answer through a fixed retrieval and synthesis pipeline.
- Disturbance / variety regulated: Question topic, available corpus records and missing citations.
- Decisive decision or feedback right: Operationally decisive tool choice and whether to take further actions after observations.
- Decision owner: Hard-coded query rules choose tools. The optional model chooses prose for a single synthesis step.
- Supporting / enforcement mechanisms: StateGraph, deterministic dispatch, retriever, optional chat endpoint and citation validation.
- Closure path: Graph flows from tool execution through one synthesis to citation validation and termination. Citation failure substitutes a response.
- Boundary reachability: CLI/API omit explicit injection; injected shipped provider inherits deterministic selection.
- Why this is / is not agent-owned: The optional model cannot choose environmental actions, and replacing it with the deterministic synthesizer leaves tool selection and control flow intact.
- Evidence: [meridian/graph.py](https://github.com/AimenSayoud/meridian-agent/blob/993c5f8fdcd14fd54dc2443db6ec2f9794eca6ea/meridian/graph.py#L70-L226), [meridian/llm.py](https://github.com/AimenSayoud/meridian-agent/blob/993c5f8fdcd14fd54dc2443db6ec2f9794eca6ea/meridian/llm.py), [meridian/cli.py](https://github.com/AimenSayoud/meridian-agent/blob/993c5f8fdcd14fd54dc2443db6ec2f9794eca6ea/meridian/cli.py), [api/main.py](https://github.com/AimenSayoud/meridian-agent/blob/993c5f8fdcd14fd54dc2443db6ec2f9794eca6ea/api/main.py#L47-L78)
- Basis: structural
- Confidence: high
- Caveats: The optional completion can alter the wording of the operational output.

### Absence scope

- Surfaces inspected: CLI, HTTP/SSE, Python graph builder, tool client protocol and shipped implementations.
- Plausible first-party paths checked: Configured live provider, Python injection, direct MCP server and post-verification retry.
- Why no material first-party path remains: The live client inherits tool selection; the graph ends after validation. MCP exposes tools to an externally supplied actor.

## S2 — Coordination

- State: —
- Function: No inter-unit coordination for the shipped request pipeline.
- Disturbance / variety regulated: Potential contention among research operations.
- Decisive decision or feedback right: No corrective decision among separate S1 units.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Per-request state and ordered retrieval dispatch.
- Closure path: Results are collected for synthesis within the same request.
- Boundary reachability: Graph and MCP tool host inspected.
- Why this is / is not agent-owned: Tool calls are pipeline stages.
- Evidence: [meridian/graph.py](https://github.com/AimenSayoud/meridian-agent/blob/993c5f8fdcd14fd54dc2443db6ec2f9794eca6ea/meridian/graph.py#L86-L206), [mcp_server/server.py](https://github.com/AimenSayoud/meridian-agent/blob/993c5f8fdcd14fd54dc2443db6ec2f9794eca6ea/mcp_server/server.py#L241-L260)
- Basis: structural
- Confidence: high
- Caveats: External MCP consumers can assemble their own workflows.

### Absence scope

- Surfaces inspected: Graph edges, dispatch loop and MCP registrations.
- Plausible first-party paths checked: Router and retrieval as separate S1 units; cross-request signal or arbitration.
- Why no material first-party path remains: No separate first-party operational units or interference-feedback channel in these paths.

## S3 — Inside-and-now control

- State: —
- Function: No whole-deployment current-control decision loop.
- Disturbance / variety regulated: Changing workloads, poor retrieval and operational constraints.
- Decisive decision or feedback right: No system-wide commitment or resource judgment.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Request status/trace, retrieval mode and step gate.
- Closure path: Request inputs configure only one run; health reports static service data.
- Boundary reachability: CLI/API, config and graph reviewed.
- Why this is / is not agent-owned: Fixed output gates and route caps are deterministic enforcement.
- Evidence: [api/main.py](https://github.com/AimenSayoud/meridian-agent/blob/993c5f8fdcd14fd54dc2443db6ec2f9794eca6ea/api/main.py), [meridian/config.py](https://github.com/AimenSayoud/meridian-agent/blob/993c5f8fdcd14fd54dc2443db6ec2f9794eca6ea/meridian/config.py), [meridian/graph.py](https://github.com/AimenSayoud/meridian-agent/blob/993c5f8fdcd14fd54dc2443db6ec2f9794eca6ea/meridian/graph.py#L187-L226)
- Basis: structural
- Confidence: high
- Caveats: Service configuration depends on deployment operator choices.

### Absence scope

- Surfaces inspected: Runtime config, health/chat APIs, trace and step routing.
- Plausible first-party paths checked: Operator use of trace, global resource reallocation, priority and retry controls.
- Why no material first-party path remains: The shipped controls configure request scope or static deployment settings without a whole-system view/decision return.

## S3* — Complementary audit

- State: —
- Function: No qualifying complementary independent audit of actual served work.
- Disturbance / variety regulated: Ungrounded citations or test retrieval regressions.
- Decisive decision or feedback right: Citation ID membership and offline metric thresholds.
- Decision owner: Deterministic validator and adjacent evaluator.
- Supporting / enforcement mechanisms: Retrieved-ID set, golden test cases and report export.
- Closure path: Citation failure substitutes a response; eval result is reported separately.
- Boundary reachability: Shipped graph and eval CLI reviewed.
- Why this is / is not agent-owned: The verifier sees artifacts of the same request, and offline comparisons do not revise served work.
- Evidence: [meridian/graph.py](https://github.com/AimenSayoud/meridian-agent/blob/993c5f8fdcd14fd54dc2443db6ec2f9794eca6ea/meridian/graph.py#L157-L206), [meridian/guardrails.py](https://github.com/AimenSayoud/meridian-agent/blob/993c5f8fdcd14fd54dc2443db6ec2f9794eca6ea/meridian/guardrails.py#L67-L107), [evals/run_eval.py](https://github.com/AimenSayoud/meridian-agent/blob/993c5f8fdcd14fd54dc2443db6ec2f9794eca6ea/evals/run_eval.py)
- Basis: structural
- Confidence: high
- Caveats: The offline suite evaluates groundedness and retrieval on its chosen cases.

### Absence scope

- Surfaces inspected: Citation verifier, HTTP traces and A/B evaluation CLI.
- Plausible first-party paths checked: Separate audit actor with primary evidence, follow-up to actual served requests, eval-driven remediation.
- Why no material first-party path remains: The output check is a routine graph stage and the golden suite records experiment results outside live correction.

## S4 — Outside-and-then intelligence

- State: —
- Function: No runtime adaptation of future research capability.
- Disturbance / variety regulated: Changing corpus, tool responses and retriever performance.
- Decisive decision or feedback right: No packaged judgment about adopting prospective capability changes.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Retrieval-mode selector and offline A/B report.
- Closure path: A request selects one mode; eval writes an artifact without deploying a new mode.
- Boundary reachability: Graph, eval CLI and eval API checked.
- Why this is / is not agent-owned: Developer-set modes and user-selected request options govern use of existing capabilities.
- Evidence: [meridian/retrieval.py](https://github.com/AimenSayoud/meridian-agent/blob/993c5f8fdcd14fd54dc2443db6ec2f9794eca6ea/meridian/retrieval.py), [evals/run_eval.py](https://github.com/AimenSayoud/meridian-agent/blob/993c5f8fdcd14fd54dc2443db6ec2f9794eca6ea/evals/run_eval.py#L121-L179), [api/main.py](https://github.com/AimenSayoud/meridian-agent/blob/993c5f8fdcd14fd54dc2443db6ec2f9794eca6ea/api/main.py#L81-L86)
- Basis: structural
- Confidence: medium
- Caveats: Maintainers can manually use evaluation reports.

### Absence scope

- Surfaces inspected: Retriever, graph inputs, eval comparison and export.
- Plausible first-party paths checked: Promotion based on a comparison, changing external corpora and returning a selected adaptation.
- Why no material first-party path remains: The comparison produces a static report, and retrieval tools serve current queries.

## S5 — Policy and identity

- State: —
- Function: No ultimate policy decision channel.
- Disturbance / variety regulated: Requests outside configured scientific scope.
- Decisive decision or feedback right: Whether to execute the programmed check is determined by code.
- Decision owner: Static developer policy.
- Supporting / enforcement mechanisms: Input guardrails and synthesis instructions.
- Closure path: An input rejection closes the request; no authoritative policy return path follows.
- Boundary reachability: Guard, graph and runtime settings inspected.
- Why this is / is not agent-owned: The guard applies a predefined boundary.
- Evidence: [meridian/guardrails.py](https://github.com/AimenSayoud/meridian-agent/blob/993c5f8fdcd14fd54dc2443db6ec2f9794eca6ea/meridian/guardrails.py#L39-L65), [meridian/graph.py](https://github.com/AimenSayoud/meridian-agent/blob/993c5f8fdcd14fd54dc2443db6ec2f9794eca6ea/meridian/graph.py#L43-L68), [meridian/config.py](https://github.com/AimenSayoud/meridian-agent/blob/993c5f8fdcd14fd54dc2443db6ec2f9794eca6ea/meridian/config.py)
- Basis: structural
- Confidence: high
- Caveats: Scope restrictions are still operational constraints.

### Absence scope

- Surfaces inspected: Input gate, policy wording, endpoints and config.
- Plausible first-party paths checked: Scope exception flow, human adjudication and policy-update feedback.
- Why no material first-party path remains: Rejected input ends the graph and no first-party policy adjudication return path is present.

## Recursion

One fixed request workflow executes several tools. No nested operational organizations are established.

## Variety and escalation

Rule-driven dispatch, retrieval variants and citation gates absorb predefined request variety. Rejected requests return an explanation.

## Evidence gaps

Pinned source review. No live completion, external tool calls or Python client supplied by a downstream consumer.

## TLDR

Meridian Agent runs a fixed scientific QA graph with deterministic tool selection and citation checks. Its optional language model can synthesize retrieved evidence. Tool selection and graph transitions remain deterministic.
