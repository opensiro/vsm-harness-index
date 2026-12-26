---
harness_id: agent-harness-yv
project_name: Agent Harness (yv)
repository: https://github.com/yv/agent_harness
review_ref: 20c4a2750ef09e1da1d7606646fe5a5ab95a352e
reviewed_at: 2026-12-26
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: —
autonomy_s3: P
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---

# Agent Harness (yv)

## Review boundary

- System in focus: Agent Harness ACP coding session and bundled explorer delegation.
- Purpose and identity: Let a user investigate and change a repository through an orchestrator with typed evidence handoffs.
- Relevant environment: ACP client, local repository, configured provider roles and optional skills/MCP/web capability.
- Standard-distribution boundary: Shipped ACP server and launcher, headless CLI, model/bundle loading, actual graph, explorer, trace and permission middleware.
- Credited operating / distribution surfaces: ACP session with optional linked child display, headless orchestrator and standalone typed explorer.
- Adjacent first-party surfaces excluded from ownership: Evaluation suites, permission trial analysis, trace replay experiments, developer proposals and external package/provider internals.
- First-party operating / deployment modes considered: ACP modes and model selectors, explicit headless permission mode and supported direct explorer invocation.
- Recursion level: One coding session spanning orchestrator plus explorer tasks, within one workspace and its permissions.
- Reviewed revision: 20c4a2750ef09e1da1d7606646fe5a5ab95a352e
- Observation date: 2026-12-26
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The ACP server builds its graph from a session context, assigns a profile across model roles and binds a workspace backend, checkpoint, tool policy and observer. Deep Agents provides the agent framework while the first-party bundle, task contracts and typed explorer implementation select concrete behavior. The orchestrator delegates a self-contained question instead of the full conversation. Explorer prepares source searches, selects read-oriented tools, generates an evidence report, and has citations checked against read spans. The parent receives a bounded handoff and separately stored result. Guard middleware attaches per-turn accounting, a loop guard and context limits. The client can change session-wide models and modes while observing active plan and cost. Headless runs bind launch-time policy, and benchmark/replay utilities remain separately invoked.

Primary architecture sources: [src/agent_harness/acp/server.py](https://github.com/yv/agent_harness/blob/20c4a2750ef09e1da1d7606646fe5a5ab95a352e/src/agent_harness/acp/server.py) · [src/agent_harness/acp/display.py](https://github.com/yv/agent_harness/blob/20c4a2750ef09e1da1d7606646fe5a5ab95a352e/src/agent_harness/acp/display.py) · [src/agent_harness/runtime/orchestrator.py](https://github.com/yv/agent_harness/blob/20c4a2750ef09e1da1d7606646fe5a5ab95a352e/src/agent_harness/runtime/orchestrator.py) · [src/agent_harness/runtime/subagent.py](https://github.com/yv/agent_harness/blob/20c4a2750ef09e1da1d7606646fe5a5ab95a352e/src/agent_harness/runtime/subagent.py) · [src/agent_harness/subagents/explorer/__init__.py](https://github.com/yv/agent_harness/blob/20c4a2750ef09e1da1d7606646fe5a5ab95a352e/src/agent_harness/subagents/explorer/__init__.py) · [src/agent_harness/headless.py](https://github.com/yv/agent_harness/blob/20c4a2750ef09e1da1d7606646fe5a5ab95a352e/src/agent_harness/headless.py) · [harness/harness.yaml](https://github.com/yv/agent_harness/blob/20c4a2750ef09e1da1d7606646fe5a5ab95a352e/harness/harness.yaml) · [README.md](https://github.com/yv/agent_harness/blob/20c4a2750ef09e1da1d7606646fe5a5ab95a352e/README.md).

## Operational model

Orchestrator model owns code changes and task work; explorer model owns the paths it inspects and the evidence it reports. The operator owns the interactive current session profile and operating mode. Schema and citation filtering enforce traceable handoffs, and deterministic budget stops do not inherit discretionary authority.

## S1 — Operations

- State: A
- Function: Investigate and modify a repository in response to a user task, including delegated read-only exploration.
- Disturbance / variety regulated: Unfamiliar source, competing repair options, tests, permission outcomes and search evidence.
- Decisive decision or feedback right: Choose edits, shell operations and ExplorerTask handoffs, or independently locate and explain evidence within the explorer's assigned scope.
- Decision owner: Orchestrator and explorer model roles instantiated by ModelSet inside the ACP graph or headless entry.
- Supporting / enforcement mechanisms: Bundle loader, typed contracts, workspace and permission tools, budget guard, server checkpoint, retained handoff and event trace.
- Closure path: ACP prompt or headless run enters graph, orchestrator chooses work or typed delegation, explorer calls read-only source tools and submits a report, parent receives validated evidence and acts on it.
- Boundary reachability: HarnessServer._build binds user session cwd, selected models and permissions to build_orchestrator. Headless also constructs and invokes the graph. The typed tool binds run_subagent and its role model.
- Why this is / is not agent-owned: Runtime validates evidence provenance and gates execution; solution, code exploration, query framing and edits depend on model choices.
- Evidence: [bin/harness-acp](https://github.com/yv/agent_harness/blob/20c4a2750ef09e1da1d7606646fe5a5ab95a352e/bin/harness-acp) · [src/agent_harness/acp/server.py#L185-L208](https://github.com/yv/agent_harness/blob/20c4a2750ef09e1da1d7606646fe5a5ab95a352e/src/agent_harness/acp/server.py#L185-L208) · [src/agent_harness/runtime/orchestrator.py#L119-L143](https://github.com/yv/agent_harness/blob/20c4a2750ef09e1da1d7606646fe5a5ab95a352e/src/agent_harness/runtime/orchestrator.py#L119-L143) · [src/agent_harness/runtime/subagent.py](https://github.com/yv/agent_harness/blob/20c4a2750ef09e1da1d7606646fe5a5ab95a352e/src/agent_harness/runtime/subagent.py) · [src/agent_harness/headless.py](https://github.com/yv/agent_harness/blob/20c4a2750ef09e1da1d7606646fe5a5ab95a352e/src/agent_harness/headless.py) · [src/agent_harness/subagents/explorer/__init__.py](https://github.com/yv/agent_harness/blob/20c4a2750ef09e1da1d7606646fe5a5ab95a352e/src/agent_harness/subagents/explorer/__init__.py) · [harness/subagents/explorer/subagent.yaml](https://github.com/yv/agent_harness/blob/20c4a2750ef09e1da1d7606646fe5a5ab95a352e/harness/subagents/explorer/subagent.yaml) · [tests/test_acp_session.py](https://github.com/yv/agent_harness/blob/20c4a2750ef09e1da1d7606646fe5a5ab95a352e/tests/test_acp_session.py)
- Basis: structural
- Confidence: high
- Caveats: Pinned source and shipping boundaries were inspected. Live provider behavior was not exercised.

## S2 — Coordination

- State: —
- Function: Potential regulation of interference among separately productive roles.
- Disturbance / variety regulated: Deferred, incomplete or divergent code exploration can leave the orchestrator with insufficient evidence.
- Decisive decision or feedback right: The parent chooses whether to narrow or redo an investigation. This is correction of delegated work inside one coding operation; no separate designed relation regulates interference among independently acting S1 units.
- Decision owner: Orchestrator owns S1 delegation and final edits. Explorer owns how to investigate its assigned question.
- Supporting / enforcement mechanisms: Typed task/result schemas, fresh child context, local tool result filtering and parent budget charging.
- Closure path: One-way task dispatch to a read-only role, returned report and parent inspection. No cross-unit policy or intervention returns to independently governed units.
- Boundary reachability: Only explorer is installed in the bundle. Independent calls are prompted for independent questions; the explorer cannot edit or see the conversation.
- Why this is / is not agent-owned: Regulating validity of a handoff and assigning questions do not establish an inter-S1 conflict and specific attenuation loop.
- Evidence: [harness/harness.yaml](https://github.com/yv/agent_harness/blob/20c4a2750ef09e1da1d7606646fe5a5ab95a352e/harness/harness.yaml) · [harness/orchestrator/prompt.md](https://github.com/yv/agent_harness/blob/20c4a2750ef09e1da1d7606646fe5a5ab95a352e/harness/orchestrator/prompt.md) · [harness/subagents/explorer/subagent.yaml](https://github.com/yv/agent_harness/blob/20c4a2750ef09e1da1d7606646fe5a5ab95a352e/harness/subagents/explorer/subagent.yaml) · [src/agent_harness/runtime/subagent.py](https://github.com/yv/agent_harness/blob/20c4a2750ef09e1da1d7606646fe5a5ab95a352e/src/agent_harness/runtime/subagent.py) · [src/agent_harness/contracts/__init__.py](https://github.com/yv/agent_harness/blob/20c4a2750ef09e1da1d7606646fe5a5ab95a352e/src/agent_harness/contracts/__init__.py)
- Basis: structural
- Confidence: high
- Caveats: Pinned source and shipping boundaries were inspected. Live provider behavior was not exercised.

### Absence scope

- Surfaces inspected: Bundle roles, dispatched graph, subagent contract, parallel handoff option and parent prompt.
- Plausible first-party paths checked: Checked for conflict handling across separately productive units, beyond response validation or staged interpretation.
- Why no material first-party path remains: Read-only specialists work on assignments and return findings. There is no supplied relation with durable shared conflict rules or returned discretionary coordination.

## S3 — Inside-and-now control

- State: P
- Function: Regulate current session-wide operating resources and constraints across orchestrator and delegated explorer.
- Disturbance / variety regulated: Rising cost, context pressure, incomplete work and the need to change model/capability settings across both roles.
- Decisive decision or feedback right: ACP operator chooses session model profile and permission mode based on the session plan, delegated activity and aggregate cost. Optionally stops the current turn.
- Decision owner: The connected session operator in a client with session controls. The model may decide task details but lacks a profile or mode control tool.
- Supporting / enforcement mechanisms: ACP profile/mode selectors, runtime usage and model selection, live plan, tool status and context display, graph rebuilt from AgentSessionContext.
- Closure path: Active task and delegated usage shown in client, operator selects a different profile or mode, session context is used in graph assembly, later execution uses new role model bindings or permissions.
- Boundary reachability: HarnessServer registers client mode/profile choices, _build consumes context.model and context.mode, and README describes both role bindings changing together. Headless supplies flags at launch and has no corresponding interactive loop.
- Why this is / is not agent-owned: Whole-session role model assignment and permission mode are operator choices. Fixed budget checks and parent-to-child delegation do not own discretionary supervision.
- Evidence: [README.md#L79-L98](https://github.com/yv/agent_harness/blob/20c4a2750ef09e1da1d7606646fe5a5ab95a352e/README.md#L79-L98) · [src/agent_harness/acp/server.py#L149-L208](https://github.com/yv/agent_harness/blob/20c4a2750ef09e1da1d7606646fe5a5ab95a352e/src/agent_harness/acp/server.py#L149-L208) · [src/agent_harness/acp/display.py](https://github.com/yv/agent_harness/blob/20c4a2750ef09e1da1d7606646fe5a5ab95a352e/src/agent_harness/acp/display.py) · [src/agent_harness/models/__init__.py](https://github.com/yv/agent_harness/blob/20c4a2750ef09e1da1d7606646fe5a5ab95a352e/src/agent_harness/models/__init__.py) · [harness/models.yaml](https://github.com/yv/agent_harness/blob/20c4a2750ef09e1da1d7606646fe5a5ab95a352e/harness/models.yaml) · [src/agent_harness/runtime/orchestrator.py](https://github.com/yv/agent_harness/blob/20c4a2750ef09e1da1d7606646fe5a5ab95a352e/src/agent_harness/runtime/orchestrator.py) · [tests/test_acp_session.py](https://github.com/yv/agent_harness/blob/20c4a2750ef09e1da1d7606646fe5a5ab95a352e/tests/test_acp_session.py)
- Basis: structural
- Confidence: medium
- Caveats: Pinned source and shipping boundaries were inspected. Live provider behavior was not exercised.
- Whole-system current view: ACP publishes the orchestrator plan and context, total cost including delegated work and tool activity. A supporting client can present explorer details.
- Current-control decision scope: The operator can change the role model profile for both orchestrator and explorer and alter the session permission mode for subsequent operation. Scope is the current ACP session.

## S3* — Complementary audit

- State: —
- Function: Potential complementary audit of the produced change with independent evidence and corrective return.
- Disturbance / variety regulated: A completion report or cited span may diverge from actual source and behavior.
- Decisive decision or feedback right: Explorer returns evidence for its assigned investigation. The runtime validates that citations were shown. A separate product-audit decision and specific corrective route are not supplied.
- Decision owner: Normal orchestrator and explorer models for code work; deterministic evidence checker, trace recorder and separate benchmark scorer.
- Supporting / enforcement mechanisms: Read-only exploration, recorded spans, typed report checks, repair of invalid output and offline eval.
- Closure path: Agent prompts code exploration and can read citations before editing. Eval/replay scores or reruns investigations without governing normal product delivery.
- Boundary reachability: Explorer kinds provide code-location, explanation, impact and edit-localization. The mode binds these as task input and does not expose a review-specific loop.
- Why this is / is not agent-owned: Checking provenance inside the explorer's own output production does not audit an independently produced operational claim with returned control.
- Evidence: [harness/orchestrator/prompt.md](https://github.com/yv/agent_harness/blob/20c4a2750ef09e1da1d7606646fe5a5ab95a352e/harness/orchestrator/prompt.md) · [src/agent_harness/contracts/__init__.py](https://github.com/yv/agent_harness/blob/20c4a2750ef09e1da1d7606646fe5a5ab95a352e/src/agent_harness/contracts/__init__.py) · [src/agent_harness/runtime/subagent.py](https://github.com/yv/agent_harness/blob/20c4a2750ef09e1da1d7606646fe5a5ab95a352e/src/agent_harness/runtime/subagent.py) · [src/agent_harness/subagents/explorer/__init__.py](https://github.com/yv/agent_harness/blob/20c4a2750ef09e1da1d7606646fe5a5ab95a352e/src/agent_harness/subagents/explorer/__init__.py) · [src/agent_harness/trace/recorder.py](https://github.com/yv/agent_harness/blob/20c4a2750ef09e1da1d7606646fe5a5ab95a352e/src/agent_harness/trace/recorder.py) · [src/agent_harness/eval/suites/loc.py](https://github.com/yv/agent_harness/blob/20c4a2750ef09e1da1d7606646fe5a5ab95a352e/src/agent_harness/eval/suites/loc.py)
- Basis: structural
- Confidence: high
- Caveats: Pinned source and shipping boundaries were inspected. Live provider behavior was not exercised.

### Absence scope

- Surfaces inspected: Read-only explorer, evidence verifier, actual tasks and report repairs, trace permissions/replay and eval.
- Plausible first-party paths checked: Checked direct source access, separate context and whether a role judges product correctness and closes a feedback-to-control path.
- Why no material first-party path remains: The investigator's report is an S1 input, provenance is deterministic and evaluation is separately invoked. No shipped complementary action is established.

## S4 — Outside-and-then intelligence

- State: —
- Function: Potential sensing and selection of future reusable capabilities.
- Disturbance / variety regulated: New tools, provider options, new project environments or repeated task failures.
- Decisive decision or feedback right: No standard mode turns outside evidence into a selected and deployed improvement to future capability.
- Decision owner: Developer chooses bundle changes and tool integrations. Operator selects existing profiles. Agent chooses current work.
- Supporting / enforcement mechanisms: Configurable bundles/model sets, skills and MCP discovery, trace replay and standalone benchmark.
- Closure path: User can load existing skills or change a bundle externally. Replay compares the same task under a chosen implementation without a returned adaptation adoption step.
- Boundary reachability: CLI separately exposes replay and benchmark. Runtime capability discovery only exposes already-configured types.
- Why this is / is not agent-owned: Tool lookup and replay are support. There is no first-party path that develops and adopts new capability based on prospective evidence.
- Evidence: [README.md](https://github.com/yv/agent_harness/blob/20c4a2750ef09e1da1d7606646fe5a5ab95a352e/README.md) · [src/agent_harness/headless.py](https://github.com/yv/agent_harness/blob/20c4a2750ef09e1da1d7606646fe5a5ab95a352e/src/agent_harness/headless.py) · [src/agent_harness/runtime/context.py](https://github.com/yv/agent_harness/blob/20c4a2750ef09e1da1d7606646fe5a5ab95a352e/src/agent_harness/runtime/context.py) · [src/agent_harness/eval/runner.py](https://github.com/yv/agent_harness/blob/20c4a2750ef09e1da1d7606646fe5a5ab95a352e/src/agent_harness/eval/runner.py) · [harness/models.yaml](https://github.com/yv/agent_harness/blob/20c4a2750ef09e1da1d7606646fe5a5ab95a352e/harness/models.yaml) · [proposals/README.md](https://github.com/yv/agent_harness/blob/20c4a2750ef09e1da1d7606646fe5a5ab95a352e/proposals/README.md)
- Basis: structural
- Confidence: high
- Caveats: Pinned source and shipping boundaries were inspected. Live provider behavior was not exercised.

### Absence scope

- Surfaces inspected: Bundle/model setup, skills/MCP discovery, replay, eval, explorer prepasses and contributor proposals.
- Plausible first-party paths checked: Checked whether runtime learns new procedures or evaluates and adopts later capabilities as part of a first-party agent/parent loop.
- Why no material first-party path remains: Components expose current capabilities and measure trials. Selection and implementation of future capability require work outside the declared runtime.

## S5 — Policy and identity

- State: —
- Function: Potential resolution of identity or ultimate-policy matters.
- Disturbance / variety regulated: Conflicting product purpose or governing rules for a workspace.
- Decisive decision or feedback right: None supplied. Permission judgments and mode switches govern current execution constraints.
- Decision owner: User supplies task and session constraints, policies are maintained outside runtime; approvals concern an action or session rule.
- Supporting / enforcement mechanisms: Bundle role prompts, local instructions and permission-mode configuration.
- Closure path: Policy is loaded into graph/tool gates and applied locally. No issue-to-authority ultimate decision returns to govern purpose.
- Boundary reachability: ACP approval and profile hooks are reachable, but lack a shipped ultimate-policy question and authoritative return.
- Why this is / is not agent-owned: Current-control and tool-consent paths do not change the runtime's identity or decide a normative boundary issue.
- Evidence: [README.md](https://github.com/yv/agent_harness/blob/20c4a2750ef09e1da1d7606646fe5a5ab95a352e/README.md) · [harness/orchestrator/prompt.md](https://github.com/yv/agent_harness/blob/20c4a2750ef09e1da1d7606646fe5a5ab95a352e/harness/orchestrator/prompt.md) · [src/agent_harness/runtime/orchestrator.py](https://github.com/yv/agent_harness/blob/20c4a2750ef09e1da1d7606646fe5a5ab95a352e/src/agent_harness/runtime/orchestrator.py) · [src/agent_harness/runtime/permissions.py](https://github.com/yv/agent_harness/blob/20c4a2750ef09e1da1d7606646fe5a5ab95a352e/src/agent_harness/runtime/permissions.py) · [src/agent_harness/runtime/instructions.py](https://github.com/yv/agent_harness/blob/20c4a2750ef09e1da1d7606646fe5a5ab95a352e/src/agent_harness/runtime/instructions.py) · [src/agent_harness/acp/server.py](https://github.com/yv/agent_harness/blob/20c4a2750ef09e1da1d7606646fe5a5ab95a352e/src/agent_harness/acp/server.py)
- Basis: structural
- Confidence: high
- Caveats: Pinned source and shipping boundaries were inspected. Live provider behavior was not exercised.

### Absence scope

- Surfaces inspected: Runtime role instructions, ACP action approvals, local policy rules and mode/selector handling.
- Plausible first-party paths checked: Checked whether refusal or an operator switch opens an identity-level question for legitimate governing authority.
- Why no material first-party path remains: The system accepts operating settings and local tool decisions. No explicit identity-level escalation and policy return exists.

## Recursion

Explorer runs with fresh context and a local budget, but has no separately closed metasystem. Session is the assessed recursion and includes its delegated tasks.

## Variety and escalation

Explorer tactics, typed task fields and retained evidence constrain exploration load. Budget checks, tool policy, cancellation and repeated-call intervention limit variance. Partial or failed exploration is visible to the parent model and can lead to tighter requests. No separate routed algedonic control path is shown.

## Evidence gaps

Primary evidence is the pinned GitHub source and shipped scripted test definitions. Live providers, graphical ACP client behavior, permission enforcement and candidate tests were not run. Parent control applies to ACP clients that expose the supported session controls. Profile switching is supported by the registered model options and graph-building path. The permission boundary is documented functionally, without security certification.
