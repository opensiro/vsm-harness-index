---
harness_id: python-agent-harness
project_name: Python Agent Harness
repository: https://github.com/beacoder/python-agent-harness
review_ref: fd001c2dfe200fea6c1e11c4d47e64e24f012334
reviewed_at: 2026-12-06
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: —
autonomy_s3: P
autonomy_s3_star: A
autonomy_s4: A
autonomy_s5: —
---

# Python Agent Harness

## Review boundary

- System in focus: One initialized Python Agent Harness project session and its child tool runs.
- Purpose and identity: Perform terminal-based repository research, review and code changes under the selected operating mode.
- Relevant environment: User instructions, local repository artifacts, configured model endpoints and optional external MCP tools.
- Standard-distribution boundary: Installed Python package, terminal UI, headless and server entry points, native tool registry, prompts and session persistence.
- Credited operating / distribution surfaces: AgentLoop, tool runner, PlanExit, bundled review and initialization commands, top-level context assembly.
- Adjacent first-party surfaces excluded from ownership: Core development CI, benchmarks, custom hook payloads, and external MCP/provider internals.
- First-party operating / deployment modes considered: Interactive build and plan modes, headless JSON and resident serving, built-in init and review.
- Recursion level: One top-level project session with subordinate analysis or coding runs.
- Reviewed revision: fd001c2dfe200fea6c1e11c4d47e64e24f012334
- Observation date: 2026-12-06
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The package routes TUI, headless and resident protocol use to a shared session runtime. AgentLoop drives model requests, native tools and result return. Optional hooks can inspect call events, and subagents use separate message lists over the same session tool surface. [README.md](https://github.com/beacoder/python-agent-harness/blob/fd001c2dfe200fea6c1e11c4d47e64e24f012334/README.md#L38-L51), [python_agent_harness/core/agent.py](https://github.com/beacoder/python-agent-harness/blob/fd001c2dfe200fea6c1e11c4d47e64e24f012334/python_agent_harness/core/agent.py#L417-L461), [python_agent_harness/core/tool_runner.py](https://github.com/beacoder/python-agent-harness/blob/fd001c2dfe200fea6c1e11c4d47e64e24f012334/python_agent_harness/core/tool_runner.py#L81-L115), [python_agent_harness/core/subagent.py](https://github.com/beacoder/python-agent-harness/blob/fd001c2dfe200fea6c1e11c4d47e64e24f012334/python_agent_harness/core/subagent.py#L41-L72)

## Operational model

A top-level model selects repository actions and can ask child models to investigate or change files. The session owns the tool registry, state transitions and user confirmation. Separate operator commands can invoke a project review or prepare instructions for future runs. [python_agent_harness/core/agent.py](https://github.com/beacoder/python-agent-harness/blob/fd001c2dfe200fea6c1e11c4d47e64e24f012334/python_agent_harness/core/agent.py#L666-L706), [python_agent_harness/tools/agent_tool.py](https://github.com/beacoder/python-agent-harness/blob/fd001c2dfe200fea6c1e11c4d47e64e24f012334/python_agent_harness/tools/agent_tool.py#L47-L65), [python_agent_harness/session/session.py](https://github.com/beacoder/python-agent-harness/blob/fd001c2dfe200fea6c1e11c4d47e64e24f012334/python_agent_harness/session/session.py#L644-L684), [python_agent_harness/session/commands.py](https://github.com/beacoder/python-agent-harness/blob/fd001c2dfe200fea6c1e11c4d47e64e24f012334/python_agent_harness/session/commands.py#L110-L128)

## S1 — Operations

- State: A
- Function: Select and execute coding or repository-analysis work.
- Disturbance / variety regulated: Repository contents, observations from tools, and failures in the active task.
- Decisive decision or feedback right: Choose the next tool invocation, correction or answer.
- Decision owner: The configured model in the native top-level or child loop.
- Supporting / enforcement mechanisms: State-machine dispatch, tool registry and result serialization.
- Closure path: Each tool return becomes a model-visible tool message before the next request.
- Boundary reachability: The shipped CLI uses the package agent loop and its tools in ordinary run modes.
- Why this is / is not agent-owned: Replacing the model with the runtime alone removes discretionary task and tool selection.
- Evidence: [README.md](https://github.com/beacoder/python-agent-harness/blob/fd001c2dfe200fea6c1e11c4d47e64e24f012334/README.md#L38-L80), [python_agent_harness/core/agent.py](https://github.com/beacoder/python-agent-harness/blob/fd001c2dfe200fea6c1e11c4d47e64e24f012334/python_agent_harness/core/agent.py#L417-L453), [python_agent_harness/core/agent.py](https://github.com/beacoder/python-agent-harness/blob/fd001c2dfe200fea6c1e11c4d47e64e24f012334/python_agent_harness/core/agent.py#L666-L700), [python_agent_harness/core/tool_runner.py](https://github.com/beacoder/python-agent-harness/blob/fd001c2dfe200fea6c1e11c4d47e64e24f012334/python_agent_harness/core/tool_runner.py#L88-L109)
- Basis: structural
- Confidence: medium
- Caveats: Assessment is structural across documented run modes.

## S2 — Coordination

- State: —
- Function: No supplied inter-unit regulation of competing changes at project-session recursion.
- Disturbance / variety regulated: Separately dispatched children can work in the same project and their actions can interfere.
- Decisive decision or feedback right: No native path that observes cross-child contention and binds a coordination disposition.
- Decision owner: No native coordination owner established.
- Supporting / enforcement mechanisms: Separate messages, shared session tools, invocation advice and parallel tool dispatch.
- Closure path: Child results return as tool output. The native runtime does not reserve changes or feed a conflict disposition back to competing workers.
- Boundary reachability: Checked shared-session children, dispatch guidance, tool execution, and optional hook boundary.
- Why this is / is not agent-owned: The parent can compose a workflow in its prompts. Native evidence supports delegation and separate results.
- Evidence: [python_agent_harness/tools/agent_tool.py](https://github.com/beacoder/python-agent-harness/blob/fd001c2dfe200fea6c1e11c4d47e64e24f012334/python_agent_harness/tools/agent_tool.py#L47-L65), [python_agent_harness/core/subagent.py](https://github.com/beacoder/python-agent-harness/blob/fd001c2dfe200fea6c1e11c4d47e64e24f012334/python_agent_harness/core/subagent.py#L41-L69), [python_agent_harness/core/tool_runner.py](https://github.com/beacoder/python-agent-harness/blob/fd001c2dfe200fea6c1e11c4d47e64e24f012334/python_agent_harness/core/tool_runner.py#L88-L151), [README.md](https://github.com/beacoder/python-agent-harness/blob/fd001c2dfe200fea6c1e11c4d47e64e24f012334/README.md#L176-L192)
- Basis: structural
- Confidence: medium
- Caveats: The bundled guidance distinguishes dependent tasks from independent calls. Generic sequencing does not identify a separate cross-worker regulation loop.

### Absence scope

- Surfaces inspected: Agent tool instructions, child run context and return, shared workspace tools, scheduler, and hook event/configuration surface.
- Plausible first-party paths checked: Checked dispatch ordering, context separation, parent result handling and optional hook composition for concrete child-work interference handling.
- Why no material first-party path remains: The shipped paths serialize synchronous tool calls within a round or run pending children in parallel. Additional contention policy would be supplied by an operator or developer.

## S3 — Inside-and-now control

- State: P
- Function: Control whether the active project session commits its proposed plan to write-capable operation.
- Disturbance / variety regulated: The current plan may still need revisions or operator acceptance before implementation.
- Decisive decision or feedback right: Approve or refuse the transition for the complete current plan.
- Decision owner: The interactive session operator.
- Supporting / enforcement mechanisms: Plan file, plan-only tool restrictions, plan confirmation UI and mode transition.
- Closure path: Acceptance changes the current capability to build mode and queues the approved plan for the acting model. Refusal leaves planning active.
- Boundary reachability: The native TUI supports PlanExit through the session confirmation surface.
- Why this is / is not agent-owned: The model requests the transition. The operator owns the upgrade in current operating commitment.
- Evidence: [python_agent_harness/session/session.py](https://github.com/beacoder/python-agent-harness/blob/fd001c2dfe200fea6c1e11c4d47e64e24f012334/python_agent_harness/session/session.py#L435-L463), [python_agent_harness/session/session.py](https://github.com/beacoder/python-agent-harness/blob/fd001c2dfe200fea6c1e11c4d47e64e24f012334/python_agent_harness/session/session.py#L644-L684), [python_agent_harness/tools/planexit.py](https://github.com/beacoder/python-agent-harness/blob/fd001c2dfe200fea6c1e11c4d47e64e24f012334/python_agent_harness/tools/planexit.py#L14-L45)
- Basis: structural
- Confidence: medium
- Caveats: This positive witness covers the current interactive project session, not a pooled controller over separately hosted sessions.

- Whole-system current view: The persisted plan file represents the active session's repository commitment and is identified in the approval prompt.
- Current-control decision scope: Binding decision over the session-wide plan/build transition and the ability to write outside the plan.

## S3* — Complementary audit

- State: A
- Function: Review actual repository changes through the separately invoked built-in reviewer.
- Disturbance / variety regulated: An ordinary implementation response may omit mistakes, side effects or incompatible changes.
- Decisive decision or feedback right: Choose what changed, inspect the underlying material and decide which findings to report.
- Decision owner: The configured model acting in the bundled review command.
- Supporting / enforcement mechanisms: Separate command prompt, Git diff/file reads and return via the active session controller.
- Closure path: Findings return to the operator and active conversation, where follow-up repair can be requested.
- Boundary reachability: The TUI resolves the built-in review command and invokes it with its own active system prompt.
- Why this is / is not agent-owned: The reviewing actor compares concrete files and diff evidence independently of the producer's self-report.
- Evidence: [python_agent_harness/session/commands.py](https://github.com/beacoder/python-agent-harness/blob/fd001c2dfe200fea6c1e11c4d47e64e24f012334/python_agent_harness/session/commands.py#L121-L128), [python_agent_harness/tui/commands.py](https://github.com/beacoder/python-agent-harness/blob/fd001c2dfe200fea6c1e11c4d47e64e24f012334/python_agent_harness/tui/commands.py#L323-L365), [python_agent_harness/tui/commands.py](https://github.com/beacoder/python-agent-harness/blob/fd001c2dfe200fea6c1e11c4d47e64e24f012334/python_agent_harness/tui/commands.py#L399-L417), [python_agent_harness/prompts/review.md](https://github.com/beacoder/python-agent-harness/blob/fd001c2dfe200fea6c1e11c4d47e64e24f012334/python_agent_harness/prompts/review.md#L9-L39), [python_agent_harness/entry/controller.py](https://github.com/beacoder/python-agent-harness/blob/fd001c2dfe200fea6c1e11c4d47e64e24f012334/python_agent_harness/entry/controller.py#L429-L448)
- Basis: structural
- Confidence: medium
- Caveats: The evidence supports an on-demand review mode. Prior history may be present, and no mandatory repair or merge gate was established.

- Claim being audited: The selected patch matches intended behavior and avoids evidenced regressions.
- Ordinary reporting path: The implementation turn reports its tool use and result through its normal conversation.
- Complementary access path: Review runs a dedicated command, obtains Git state directly and reads contextual files.
- Independence boundary: Functional independence comes from complementary artifact access and distinct review instructions. The same model endpoint can serve both roles.
- Who acts on findings: The operator receives findings and can direct repair. The findings remain available to subsequent acting turns.

## S4 — Outside-and-then intelligence

- State: A
- Function: Derive and persist reusable operating guidance for subsequent sessions in the repository.
- Disturbance / variety regulated: Project architecture, developer practices and verification commands differ from the agent's default repertoire.
- Decisive decision or feedback right: Select verified repository-specific constraints and write the resulting project guidance file.
- Decision owner: The configured model acting in the built-in initialization mode inside the operator-selected project.
- Supporting / enforcement mechanisms: Bundled init prompt and tools, project instruction file and top-level prompt assembly.
- Closure path: Later top-level sessions discover the edited project instructions and include them in the effective prompt.
- Boundary reachability: The shipped initializer dispatches the model with repository inspection and an explicit file-update objective.
- Why this is / is not agent-owned: The human selects the project and may provide focus. The model determines and applies the concrete guidance changes.
- Evidence: [python_agent_harness/session/commands.py](https://github.com/beacoder/python-agent-harness/blob/fd001c2dfe200fea6c1e11c4d47e64e24f012334/python_agent_harness/session/commands.py#L110-L118), [python_agent_harness/prompts/initialize.md](https://github.com/beacoder/python-agent-harness/blob/fd001c2dfe200fea6c1e11c4d47e64e24f012334/python_agent_harness/prompts/initialize.md#L1-L31), [python_agent_harness/prompts/initialize.md](https://github.com/beacoder/python-agent-harness/blob/fd001c2dfe200fea6c1e11c4d47e64e24f012334/python_agent_harness/prompts/initialize.md#L62-L66), [python_agent_harness/prompts/core.py](https://github.com/beacoder/python-agent-harness/blob/fd001c2dfe200fea6c1e11c4d47e64e24f012334/python_agent_harness/prompts/core.py#L431-L466)
- Basis: structural
- Confidence: medium
- Caveats: This mode is explicitly invoked. It does not imply continuous monitoring or autonomous initiation.

- External distinction: Actual project conventions and tooling read from the repository environment.
- Future / prospective distinction: The guidance addresses future coding turns and project sessions.
- Adaptation option generated: A targeted update to AGENTS.md capturing verified commands, workflow and constraints.
- Path back into current capability / S3: The native context loader gives later top-level agents that guidance.

## S5 — Policy and identity

- State: —
- Function: No supplied ultimate-purpose adjudication loop in the selected project session.
- Disturbance / variety regulated: Changes to the deployment's identity or ultimate policy.
- Decisive decision or feedback right: No evidenced mechanism refers an identity question to a legitimate authority and binds its returned decision.
- Decision owner: No first-party owner established.
- Supporting / enforcement mechanisms: Operator-selected personas, project instructions, hooks and plan approval regulate narrower scope.
- Closure path: No return-to-operation path for an identity dispute was found.
- Boundary reachability: Checked interactive role/configuration selection and deployed control surfaces in the declared package.
- Why this is / is not agent-owned: The application applies the selected project and instructions. Foundational authority remains outside the assessed loop.
- Evidence: [README.md](https://github.com/beacoder/python-agent-harness/blob/fd001c2dfe200fea6c1e11c4d47e64e24f012334/README.md#L82-L109), [README.md](https://github.com/beacoder/python-agent-harness/blob/fd001c2dfe200fea6c1e11c4d47e64e24f012334/README.md#L158-L192), [python_agent_harness/session/session.py](https://github.com/beacoder/python-agent-harness/blob/fd001c2dfe200fea6c1e11c4d47e64e24f012334/python_agent_harness/session/session.py#L644-L684), [python_agent_harness/prompts/core.py](https://github.com/beacoder/python-agent-harness/blob/fd001c2dfe200fea6c1e11c4d47e64e24f012334/python_agent_harness/prompts/core.py#L431-L466)
- Basis: structural
- Confidence: medium
- Caveats: Project guidance updates are scoped to operating practice.

### Absence scope

- Surfaces inspected: TUI mode/agent choice, config and hook options, bundled commands and native project context loading.
- Plausible first-party paths checked: Checked plan confirmation and project-instruction generation for escalation and ratification of an ultimate policy decision.
- Why no material first-party path remains: The supplied decision surfaces cover operating modes, tool controls and project instruction loading. No branch handles identity or ultimate policy adjudication.

## Recursion

The top-level session owns its working context and dispatch. Child calls get separate model histories within the same project and return summaries to the parent.

## Variety and escalation

Tool dispatch, read/write restrictions and operator confirmation attenuate execution variety. The deployed surface provides cancellation and refusal behavior for current turns.

## Evidence gaps

The review examined the frozen implementation and bundled prompts. No provider-backed run or custom hook was used.
