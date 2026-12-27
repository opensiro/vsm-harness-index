---
harness_id: titan-coding-agent
project_name: TITAN Coding Agent
repository: https://github.com/shaurya-afk/TITAN-Coding-Agent-Harness
review_ref: f1c042df3e5d1e45d41096a600f0b53beba1ee78
reviewed_at: 2026-12-27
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

# TITAN Coding Agent

## Review boundary

- System in focus: TITAN terminal coding runtime and its supplied LangGraph graph.
- Purpose and identity: Plan and execute user-directed repository work with controlled tools and a checked completion result.
- Relevant environment: Local project, terminal operator, NVIDIA model endpoint and optional public web search.
- Standard-distribution boundary: Shipped CLI, graph nodes, tool registry, SQLite session/checkpoint paths, permission routing and verification.
- Credited operating / distribution surfaces: Interactive terminal with normal model/tools, approval/resume and post-completion checks. Graph constructor options where specifically wired.
- Adjacent first-party surfaces excluded from ownership: External model/service behavior, developer configuration and test-only model/executor fixtures.
- First-party operating / deployment modes considered: Default CLI graph plus explicit constructor flags for alternate research/check tool wiring, with distinction between them.
- Recursion level: One coding session with one primary model-directed workflow.
- Reviewed revision: f1c042df3e5d1e45d41096a600f0b53beba1ee78
- Observation date: 2026-12-27
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Chat creates the provider and builds a checkpointed graph. The graph compacts and initializes history, analyzes the workspace and invokes the model to produce a structured plan. The main agent call sees plan/state, available tools and verification feedback. It issues calls, updates task steps or signals completion. The policy router directs selected actions through a terminal interrupt and execution returns structured results. Completion dispatches verification over working-tree commands, syntax checks for changed Python files and any supplied verification commands; a failed check routes back within the retry bound. The CLI installs its deep research helper explicitly as an extra tool, while the separate optional registry research pipeline is off in that assembly.

Primary architecture sources: [src/titan/agent/cli.py](https://github.com/shaurya-afk/TITAN-Coding-Agent-Harness/blob/f1c042df3e5d1e45d41096a600f0b53beba1ee78/src/titan/agent/cli.py) · [src/titan/agent/graph.py](https://github.com/shaurya-afk/TITAN-Coding-Agent-Harness/blob/f1c042df3e5d1e45d41096a600f0b53beba1ee78/src/titan/agent/graph.py) · [src/titan/agent/nodes.py](https://github.com/shaurya-afk/TITAN-Coding-Agent-Harness/blob/f1c042df3e5d1e45d41096a600f0b53beba1ee78/src/titan/agent/nodes.py) · [src/titan/agent/routing.py](https://github.com/shaurya-afk/TITAN-Coding-Agent-Harness/blob/f1c042df3e5d1e45d41096a600f0b53beba1ee78/src/titan/agent/routing.py) · [src/titan/agent/policy.py](https://github.com/shaurya-afk/TITAN-Coding-Agent-Harness/blob/f1c042df3e5d1e45d41096a600f0b53beba1ee78/src/titan/agent/policy.py) · [src/titan/agent/sessions.py](https://github.com/shaurya-afk/TITAN-Coding-Agent-Harness/blob/f1c042df3e5d1e45d41096a600f0b53beba1ee78/src/titan/agent/sessions.py) · [src/titan/tools/deep_research.py](https://github.com/shaurya-afk/TITAN-Coding-Agent-Harness/blob/f1c042df3e5d1e45d41096a600f0b53beba1ee78/src/titan/tools/deep_research.py).

## Operational model

The model selects the plan, tools, edits and responses to failures. The same runtime model supplies prompting for auxiliary planning and research tasks. Graph edges transport decisions and policy guards constrain their execution. Operator interrupts approve particular requested actions or commands.

## S1 — Operations

- State: A
- Function: Transform a user request into repo work and a terminal outcome, with code changes and checks where required.
- Disturbance / variety regulated: Different project layouts, requirements, existing code, tool failures and check results.
- Decisive decision or feedback right: The model formulates a plan, selects actions, updates progress and decides how to respond to tool or verifier feedback.
- Decision owner: The provider model built by normal Chat and bound to runtime tools in LangGraph.
- Supporting / enforcement mechanisms: CLI, graph state, checkpoint, tool policy, bounded tool executor and verifier.
- Closure path: Chat invokes graph; planner/model chooses actions; tool and approval paths return outcomes; completion triggers checks and failures re-enter the model subject to retries.
- Boundary reachability: The CLI calls build_agent_graph with the initialized chat model and executor. Graph binds the tool and agent nodes and returns tool results to the agent.
- Why this is / is not agent-owned: A fixed graph skeleton cannot choose investigation, edits or recovery on its own. Model output selects operative actions.
- Evidence: [src/titan/agent/cli.py#L47-L84](https://github.com/shaurya-afk/TITAN-Coding-Agent-Harness/blob/f1c042df3e5d1e45d41096a600f0b53beba1ee78/src/titan/agent/cli.py#L47-L84) · [src/titan/agent/graph.py#L92-L146](https://github.com/shaurya-afk/TITAN-Coding-Agent-Harness/blob/f1c042df3e5d1e45d41096a600f0b53beba1ee78/src/titan/agent/graph.py#L92-L146) · [src/titan/agent/nodes.py#L437-L550](https://github.com/shaurya-afk/TITAN-Coding-Agent-Harness/blob/f1c042df3e5d1e45d41096a600f0b53beba1ee78/src/titan/agent/nodes.py#L437-L550) · [src/titan/agent/routing.py](https://github.com/shaurya-afk/TITAN-Coding-Agent-Harness/blob/f1c042df3e5d1e45d41096a600f0b53beba1ee78/src/titan/agent/routing.py) · [src/titan/tools/registry.py](https://github.com/shaurya-afk/TITAN-Coding-Agent-Harness/blob/f1c042df3e5d1e45d41096a600f0b53beba1ee78/src/titan/tools/registry.py) · [src/tests/agent_test.py](https://github.com/shaurya-afk/TITAN-Coding-Agent-Harness/blob/f1c042df3e5d1e45d41096a600f0b53beba1ee78/src/tests/agent_test.py)
- Basis: structural
- Confidence: high
- Caveats: Pinned source inspection; live provider execution was not performed.

## S2 — Coordination

- State: —
- Function: Potential regulation of interference among distinct productive roles.
- Disturbance / variety regulated: Planning, agent actions and researched subtopics can produce differing judgments within a task.
- Decisive decision or feedback right: No independent S1 units interact through a disturbance-specific coordination decision.
- Decision owner: One primary coding model. Planning and research calls give it bounded task inputs.
- Supporting / enforcement mechanisms: Graph node orchestration, typed plan, shared state and research aggregation.
- Closure path: Plan and research findings inform the same task executor. No feedback loop among separately governed operating units is wired.
- Boundary reachability: The graph binds one model runtime to its stages and CLI research helper.
- Why this is / is not agent-owned: Serial phases and synthesis of research requests structure a single operation. They do not adjudicate interference between distinct autonomous units.
- Evidence: [src/titan/agent/graph.py](https://github.com/shaurya-afk/TITAN-Coding-Agent-Harness/blob/f1c042df3e5d1e45d41096a600f0b53beba1ee78/src/titan/agent/graph.py) · [src/titan/agent/nodes.py](https://github.com/shaurya-afk/TITAN-Coding-Agent-Harness/blob/f1c042df3e5d1e45d41096a600f0b53beba1ee78/src/titan/agent/nodes.py) · [src/titan/agent/cli.py](https://github.com/shaurya-afk/TITAN-Coding-Agent-Harness/blob/f1c042df3e5d1e45d41096a600f0b53beba1ee78/src/titan/agent/cli.py) · [src/titan/tools/deep_research.py](https://github.com/shaurya-afk/TITAN-Coding-Agent-Harness/blob/f1c042df3e5d1e45d41096a600f0b53beba1ee78/src/titan/tools/deep_research.py)
- Basis: structural
- Confidence: high
- Caveats: Pinned source inspection; live provider execution was not performed.

### Absence scope

- Surfaces inspected: Graph role bindings, planner, task research and tool loop.
- Plausible first-party paths checked: Checked for interference among independently operating agents, rather than a pipeline that enriches one task.
- Why no material first-party path remains: The stages are subordinate to one productive graph and no specific inter-unit relation is supplied.

## S3 — Inside-and-now control

- State: —
- Function: Potential whole-current intervention over resource allocation and commitments.
- Disturbance / variety regulated: Current project progress, retry limits, approved or denied actions and terminal interruption.
- Decisive decision or feedback right: Model changes steps within its own task, and the human consents to specific effects. No whole-system current-control judgment loop is supplied.
- Decision owner: The operator owns local consent, and fixed configuration owns turn/check bounds.
- Supporting / enforcement mechanisms: Plan status, approval interrupt, checkpointer, session list/resume and usage constraints.
- Closure path: Returned approval affects specified calls and resume continues one checkpoint. The task plan changes operational tactics.
- Boundary reachability: CLI exposes an approval prompt and local sessions, without an active portfolio or current commitment controller.
- Why this is / is not agent-owned: Tool-level permission or revising one agent's plan is an operational action within the boundary.
- Evidence: [src/titan/agent/cli.py](https://github.com/shaurya-afk/TITAN-Coding-Agent-Harness/blob/f1c042df3e5d1e45d41096a600f0b53beba1ee78/src/titan/agent/cli.py) · [src/titan/agent/nodes.py](https://github.com/shaurya-afk/TITAN-Coding-Agent-Harness/blob/f1c042df3e5d1e45d41096a600f0b53beba1ee78/src/titan/agent/nodes.py) · [src/titan/agent/policy.py](https://github.com/shaurya-afk/TITAN-Coding-Agent-Harness/blob/f1c042df3e5d1e45d41096a600f0b53beba1ee78/src/titan/agent/policy.py) · [src/titan/agent/routing.py](https://github.com/shaurya-afk/TITAN-Coding-Agent-Harness/blob/f1c042df3e5d1e45d41096a600f0b53beba1ee78/src/titan/agent/routing.py) · [src/titan/agent/sessions.py](https://github.com/shaurya-afk/TITAN-Coding-Agent-Harness/blob/f1c042df3e5d1e45d41096a600f0b53beba1ee78/src/titan/agent/sessions.py)
- Basis: structural
- Confidence: high
- Caveats: Pinned source inspection; live provider execution was not performed.

### Absence scope

- Surfaces inspected: Operator prompts, plan controls, resume, budgets and recovery checks.
- Plausible first-party paths checked: Checked whether consent is bound to whole-current activity view and resource/priority changes, rather than one action or replay.
- Why no material first-party path remains: The graph handles local actions and one active task. No supported authority/decision/return path for organizational current control remains.

## S3* — Complementary audit

- State: —
- Function: Potential complementary audit of the produced change with an autonomous judgment and corrective return.
- Disturbance / variety regulated: Model success claims can conflict with source syntax and command outputs.
- Decisive decision or feedback right: A distinct verification node mechanically checks selected artifacts and returns failures. No independently judging agent or audit-specific autonomous constructor is shipped.
- Decision owner: Deterministic verifier plus the same model that produced the change.
- Supporting / enforcement mechanisms: Changed Python file set, Git status/diff stats, configured check commands and bounded retry.
- Closure path: Actual check results enter verification state and failures are passed to the producing model, while successful checks route to final.
- Boundary reachability: Verification node is reachable on the model completion signal. Config accepts commands as routine checks and does not bind an independent evaluator.
- Why this is / is not agent-owned: The verification node supplies direct evidence and bounded corrective QA. Its fixed criteria and same-agent return provide no autonomous audit owner.
- Evidence: [src/titan/agent/graph.py](https://github.com/shaurya-afk/TITAN-Coding-Agent-Harness/blob/f1c042df3e5d1e45d41096a600f0b53beba1ee78/src/titan/agent/graph.py) · [src/titan/agent/nodes.py#L795-L919](https://github.com/shaurya-afk/TITAN-Coding-Agent-Harness/blob/f1c042df3e5d1e45d41096a600f0b53beba1ee78/src/titan/agent/nodes.py#L795-L919) · [src/titan/agent/routing.py#L88-L99](https://github.com/shaurya-afk/TITAN-Coding-Agent-Harness/blob/f1c042df3e5d1e45d41096a600f0b53beba1ee78/src/titan/agent/routing.py#L88-L99) · [src/titan/agent/prompts.py](https://github.com/shaurya-afk/TITAN-Coding-Agent-Harness/blob/f1c042df3e5d1e45d41096a600f0b53beba1ee78/src/titan/agent/prompts.py) · [src/tests/agent_test.py](https://github.com/shaurya-afk/TITAN-Coding-Agent-Harness/blob/f1c042df3e5d1e45d41096a600f0b53beba1ee78/src/tests/agent_test.py)
- Basis: structural
- Confidence: high
- Caveats: Pinned source inspection; live provider execution was not performed.

### Absence scope

- Surfaces inspected: Post-completion verification, command configuration, artifact inspection, retry and final formatting.
- Plausible first-party paths checked: Checked actual tool execution and whether the verifier owns an independent evidence judgment or supplies an audit-specific binding.
- Why no material first-party path remains: Rule-based check results flow to the producing model. Commands are configurable, but no first-party structurally separate auditor, authority or function-specific autonomous composition is provided.

## S4 — Outside-and-then intelligence

- State: —
- Function: Potential sensing and selection of future reusable operating capability.
- Disturbance / variety regulated: External technical changes, new tools and repeated project failures.
- Decisive decision or feedback right: Model can seek evidence or design alternatives for the current request. No supported prospective organizational adaptation judgment returns into future capability.
- Decision owner: Coding model chooses current tool/research behavior; operator configures runtime externally.
- Supporting / enforcement mechanisms: Web research helper, optional separate research storage, plan state and history compaction.
- Closure path: Research brief feeds the current agent; cached/persisted context can assist later calls. No role adopts new tools, thesis or operating capability from this evidence.
- Boundary reachability: CLI explicitly adds deep research and disables alternate registry research by default. Both are task information paths.
- Why this is / is not agent-owned: Current-task design research and memory retention support S1; durable capability adaptation needs an additional decision and adoption relationship.
- Evidence: [src/titan/agent/cli.py](https://github.com/shaurya-afk/TITAN-Coding-Agent-Harness/blob/f1c042df3e5d1e45d41096a600f0b53beba1ee78/src/titan/agent/cli.py) · [src/titan/agent/graph.py](https://github.com/shaurya-afk/TITAN-Coding-Agent-Harness/blob/f1c042df3e5d1e45d41096a600f0b53beba1ee78/src/titan/agent/graph.py) · [src/titan/agent/nodes.py](https://github.com/shaurya-afk/TITAN-Coding-Agent-Harness/blob/f1c042df3e5d1e45d41096a600f0b53beba1ee78/src/titan/agent/nodes.py) · [src/titan/tools/deep_research.py](https://github.com/shaurya-afk/TITAN-Coding-Agent-Harness/blob/f1c042df3e5d1e45d41096a600f0b53beba1ee78/src/titan/tools/deep_research.py) · [src/titan/tools/research/research_topic.py](https://github.com/shaurya-afk/TITAN-Coding-Agent-Harness/blob/f1c042df3e5d1e45d41096a600f0b53beba1ee78/src/titan/tools/research/research_topic.py) · [src/titan/tools/research/vector_store.py](https://github.com/shaurya-afk/TITAN-Coding-Agent-Harness/blob/f1c042df3e5d1e45d41096a600f0b53beba1ee78/src/titan/tools/research/vector_store.py)
- Basis: structural
- Confidence: high
- Caveats: Pinned source inspection; live provider execution was not performed.

### Absence scope

- Surfaces inspected: CLI research helper, alternate research pipeline and store, history compaction and tool configuration.
- Plausible first-party paths checked: Checked external sensing for a prospective decision, option selection and adoption into future runtime capability.
- Why no material first-party path remains: Research services answer current problems or retain source material. No shipped organization-level adaptation loop consumes it.

## S5 — Policy and identity

- State: —
- Function: Potential resolution of identity-level policy disputes and changed governance.
- Disturbance / variety regulated: A requested action may conflict with approved operational boundaries.
- Decisive decision or feedback right: The user accepts or declines requested calls. The graph does not return an ultimate policy decision about identity or governance.
- Decision owner: Project/user inputs and code-defined policy shape actions; operator decides specific permissions.
- Supporting / enforcement mechanisms: Loaded project notes, system prompt, decision interrupt and plan controls.
- Closure path: Prompt/constraints inform existing task operation, and action approval affects pending tool work.
- Boundary reachability: The core loads local notes; the CLI decision path is bound to tool interruption.
- Why this is / is not agent-owned: Accepting a call or providing a prompt is not a governing identity resolution.
- Evidence: [src/titan/agent/core.py](https://github.com/shaurya-afk/TITAN-Coding-Agent-Harness/blob/f1c042df3e5d1e45d41096a600f0b53beba1ee78/src/titan/agent/core.py) · [src/titan/agent/prompts.py](https://github.com/shaurya-afk/TITAN-Coding-Agent-Harness/blob/f1c042df3e5d1e45d41096a600f0b53beba1ee78/src/titan/agent/prompts.py) · [src/titan/agent/policy.py](https://github.com/shaurya-afk/TITAN-Coding-Agent-Harness/blob/f1c042df3e5d1e45d41096a600f0b53beba1ee78/src/titan/agent/policy.py) · [src/titan/agent/nodes.py](https://github.com/shaurya-afk/TITAN-Coding-Agent-Harness/blob/f1c042df3e5d1e45d41096a600f0b53beba1ee78/src/titan/agent/nodes.py) · [src/titan/agent/cli.py](https://github.com/shaurya-afk/TITAN-Coding-Agent-Harness/blob/f1c042df3e5d1e45d41096a600f0b53beba1ee78/src/titan/agent/cli.py)
- Basis: structural
- Confidence: high
- Caveats: Pinned source inspection; live provider execution was not performed.

### Absence scope

- Surfaces inspected: System and project guidance, permission router, approval node and terminal controls.
- Plausible first-party paths checked: Checked whether policy conflict reaches an ultimate authority and produces an authoritative change fed back into the governance surface.
- Why no material first-party path remains: Local support rules and action decisions operate within supplied purpose. No separate identity-level decision flow is present.

## Recursion

Planner, agent and verifier are graph stages of one operating cell. The auxiliary research tool does not instantiate a recursively governed organization.

## Variety and escalation

Project inspection and model-selected tools address open-ended work. Permission gating, check commands, turn caps and retries constrain it. Human interrupts surface local decisions and unresolved failures; no separate autonomous escalation channel was identified.

## Evidence gaps

Evidence comes from the immutable source, native CLI and library wiring, and shipped test definitions. The candidate's dependencies, NVIDIA provider, Windows/Linux executor and candidate test suite were not run. Verification checks are bounded to the observed command paths. Robustness and isolation guarantees were not evaluated.
