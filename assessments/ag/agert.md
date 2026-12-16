---
harness_id: agert
project_name: AgeRT
repository: https://github.com/wanghao9610/AgeRT
review_ref: ca082f088bbbb4edbec64485d23b8e7bda43cb0b
reviewed_at: 2026-12-16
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
# AgeRT

## Review boundary

- System in focus: A configured AgeRT agent runtime deployment, root sessions and native child sessions.
- Purpose and identity: Model-directed task execution with pluggable tools and context.
- Relevant environment: User, model endpoint, workspace, optional MCP servers.
- Standard-distribution boundary: Python package, first-party recipes, CLI/web/SDK/MCP entry points and built-in plugins.
- Credited operating / distribution surfaces: ReAct and plan loops, session tool execution, subagents, permissions, memory, replay, lifecycle hooks and slash commands.
- Adjacent first-party surfaces excluded from ownership: STAR is explicitly a separate optional repository-development workflow, not required to run AgeRT ([README.md](https://github.com/wanghao9610/AgeRT/blob/ca082f088bbbb4edbec64485d23b8e7bda43cb0b/README.md#L123-L148)).
- First-party operating / deployment modes considered: CLI, web, SDK, MCP, local or hosted model, built-in optional plugins.
- Recursion level: Root task session, with fresh delegated child sessions; separate deployments are not assumed to be one viable system.
- Reviewed revision: ca082f088bbbb4edbec64485d23b8e7bda43cb0b
- Observation date: 2026-12-16
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

A stateless Agent specification constructs per-run mutable sessions. A model selects calls, which are executed sequentially and appended as tool results. The optional plan loop prepends a tool-free model step. Recipes install native shell/file/sandbox and child delegation plugins. Memory contributes recalled text; trace replay restores history rather than adjudicating performance. [docs/mds/agert-project/architecture.md](https://github.com/wanghao9610/AgeRT/blob/ca082f088bbbb4edbec64485d23b8e7bda43cb0b/docs/mds/agert-project/architecture.md#L30-L86); [code/recipes/api/deepseek-v4.1-flash/cli.json](https://github.com/wanghao9610/AgeRT/blob/ca082f088bbbb4edbec64485d23b8e7bda43cb0b/code/recipes/api/deepseek-v4.1-flash/cli.json#L12-L43); [docs/mds/agert-project/plugins-and-extension.md](https://github.com/wanghao9610/AgeRT/blob/ca082f088bbbb4edbec64485d23b8e7bda43cb0b/docs/mds/agert-project/plugins-and-extension.md#L38-L69).

## Operational model

Root and child sessions can perform model-mediated tasks. A task call awaits a fresh child and returns its answer or stop/error; usage is rolled up. This is hierarchical task delegation, not an evidenced coordination or current-control organ for an organization of distinct operational units. User permissions gate tool actions and configured hooks enforce bounds.

## S1 — Operations

- State: A
- Function: Perform user tasks through model-selected actions.
- Disturbance / variety regulated: Tool errors, workspace and request state.
- Decisive decision or feedback right: Choose tool calls and response or continued work.
- Decision owner: Model in root or child session.
- Supporting / enforcement mechanisms: ReAct, context compiler, tool registry and permission guard.
- Closure path: Generate, dispatch tool, record result, repeat until no calls.
- Boundary reachability: The documented CLI recipe enables the native loop and tool plugins without custom composition.
- Why this is / is not agent-owned: Model selects the action; runtime dispatches it.
- Evidence: [code/agert/core/session/base.py](https://github.com/wanghao9610/AgeRT/blob/ca082f088bbbb4edbec64485d23b8e7bda43cb0b/code/agert/core/session/base.py#L185-L267); [code/agert/core/loop/react.py](https://github.com/wanghao9610/AgeRT/blob/ca082f088bbbb4edbec64485d23b8e7bda43cb0b/code/agert/core/loop/react.py#L16-L32); [code/recipes/api/deepseek-v4.1-flash/cli.json](https://github.com/wanghao9610/AgeRT/blob/ca082f088bbbb4edbec64485d23b8e7bda43cb0b/code/recipes/api/deepseek-v4.1-flash/cli.json#L12-L43)
- Basis: structural
- Confidence: high
- Caveats: Source inspection, no provider execution; bounded to shipped runtime modes.

## S2 — Coordination

- State: —
- Function: No established inter-unit coordination function.
- Disturbance / variety regulated: Potential interference among independent sessions.
- Decisive decision or feedback right: No distinct inter-S1 conflict-resolution decision evidenced.
- Decision owner: Not established.
- Supporting / enforcement mechanisms: Sequential tool dispatch, depth bound, per-session resources.
- Closure path: Child result returns to caller; no inter-unit conflict feedback.
- Why this is / is not agent-owned: Delegation and isolation alone do not regulate interference among peer S1 units.
- Evidence: [code/agert/plugins/subagent/plugin.py](https://github.com/wanghao9610/AgeRT/blob/ca082f088bbbb4edbec64485d23b8e7bda43cb0b/code/agert/plugins/subagent/plugin.py#L48-L89); [code/agert/plugins/subagent/session.py](https://github.com/wanghao9610/AgeRT/blob/ca082f088bbbb4edbec64485d23b8e7bda43cb0b/code/agert/plugins/subagent/session.py#L24-L48); [code/agert/core/session/base.py](https://github.com/wanghao9610/AgeRT/blob/ca082f088bbbb4edbec64485d23b8e7bda43cb0b/code/agert/core/session/base.py#L229-L233); [docs/mds/agert-project/plugins-and-extension.md](https://github.com/wanghao9610/AgeRT/blob/ca082f088bbbb4edbec64485d23b8e7bda43cb0b/docs/mds/agert-project/plugins-and-extension.md#L38-L53)
- Basis: structural
- Confidence: high
- Caveats: Source inspection, no provider execution; bounded to shipped runtime modes.

### Absence scope

- Surfaces inspected: Native child dispatch, sandbox and session orchestration.
- Plausible first-party paths checked: Child result propagation, shared media, token rollup and sequential execution.
- Why no material first-party path remains: The shipped child protocol supplies a prompt and result, not a conflict arbitration or negotiated dependency path.

## S3 — Inside-and-now control

- State: —
- Function: No established organizational current-control function.
- Disturbance / variety regulated: Task budget, permissions and model choice.
- Decisive decision or feedback right: No whole-current commitment or resource intervention across distinct operational units.
- Decision owner: Not established.
- Supporting / enforcement mechanisms: Session hooks, permission settings and status commands.
- Closure path: Settings gate subsequent calls within a session; no system-wide feedback decision evidenced.
- Why this is / is not agent-owned: Task-level control and human tool approval do not constitute a distinct organizational S3.
- Evidence: [docs/mds/agert-project/architecture.md](https://github.com/wanghao9610/AgeRT/blob/ca082f088bbbb4edbec64485d23b8e7bda43cb0b/docs/mds/agert-project/architecture.md#L59-L63); [docs/mds/agert-project/architecture.md](https://github.com/wanghao9610/AgeRT/blob/ca082f088bbbb4edbec64485d23b8e7bda43cb0b/docs/mds/agert-project/architecture.md#L88-L100); [docs/mds/agert-project/plugins-and-extension.md](https://github.com/wanghao9610/AgeRT/blob/ca082f088bbbb4edbec64485d23b8e7bda43cb0b/docs/mds/agert-project/plugins-and-extension.md#L75-L112); [code/agert/plugins/cli/guard.py](https://github.com/wanghao9610/AgeRT/blob/ca082f088bbbb4edbec64485d23b8e7bda43cb0b/code/agert/plugins/cli/guard.py#L50-L76); [code/agert/plugins/subagent/session.py](https://github.com/wanghao9610/AgeRT/blob/ca082f088bbbb4edbec64485d23b8e7bda43cb0b/code/agert/plugins/subagent/session.py#L35-L48)
- Basis: structural
- Confidence: high
- Caveats: Source inspection, no provider execution; bounded to shipped runtime modes.

### Absence scope

- Surfaces inspected: Session state, child usage, hooks, status and permission commands.
- Plausible first-party paths checked: Budget enforcement, user model switching, permission approval and child stop.
- Why no material first-party path remains: All observed controls are per-session or per-action; no aggregate operational allocation owner and closure.

## S3* — Complementary audit

- State: —
- Function: No independent audit channel with an accountable findings owner.
- Disturbance / variety regulated: Task correctness and trace visibility.
- Decisive decision or feedback right: No independent audit judgment or corrective authority evidenced.
- Decision owner: Not established.
- Supporting / enforcement mechanisms: Tool results, trace export, replay and model instruction to check work.
- Closure path: Ordinary execution reports enter model context; replay rehydrates the same execution history.
- Why this is / is not agent-owned: Self-check and trace observability are not complementary audit.
- Evidence: [code/recipes/api/deepseek-v4.1-flash/cli.json](https://github.com/wanghao9610/AgeRT/blob/ca082f088bbbb4edbec64485d23b8e7bda43cb0b/code/recipes/api/deepseek-v4.1-flash/cli.json#L40-L43); [code/agert/core/session/base.py](https://github.com/wanghao9610/AgeRT/blob/ca082f088bbbb4edbec64485d23b8e7bda43cb0b/code/agert/core/session/base.py#L235-L267); [code/agert/plugins/replay/plugin.py](https://github.com/wanghao9610/AgeRT/blob/ca082f088bbbb4edbec64485d23b8e7bda43cb0b/code/agert/plugins/replay/plugin.py#L20-L54); [docs/mds/agert-project/plugins-and-extension.md](https://github.com/wanghao9610/AgeRT/blob/ca082f088bbbb4edbec64485d23b8e7bda43cb0b/docs/mds/agert-project/plugins-and-extension.md#L75-L92)
- Basis: structural
- Confidence: high
- Caveats: Source inspection, no provider execution; bounded to shipped runtime modes.

### Absence scope

- Surfaces inspected: Recipe instructions, tool-result recording, trace and replay, subagent dispatch.
- Plausible first-party paths checked: Self-check, fresh child prompt, user diff and trace restoration.
- Why no material first-party path remains: No shipped independent verifier with complementary observation and findings routed to current control; generic task delegation could be composed externally.

## S4 — Outside-and-then intelligence

- State: —
- Function: No prospective organizational adaptation loop.
- Disturbance / variety regulated: Changing user task context and available tools/models.
- Decisive decision or feedback right: No established choice of future organizational capability informed by an external distinction.
- Decision owner: Not established.
- Supporting / enforcement mechanisms: Memory, retrieval, model selector and plugin extension.
- Closure path: Recall injects relevant notes; configured model changes affect future calls.
- Why this is / is not agent-owned: Task memory and configuration affordances are not a first-party strategic adaptation loop.
- Evidence: [code/agert/plugins/memory/plugin.py](https://github.com/wanghao9610/AgeRT/blob/ca082f088bbbb4edbec64485d23b8e7bda43cb0b/code/agert/plugins/memory/plugin.py#L46-L82); [docs/mds/agert-project/plugins-and-extension.md](https://github.com/wanghao9610/AgeRT/blob/ca082f088bbbb4edbec64485d23b8e7bda43cb0b/docs/mds/agert-project/plugins-and-extension.md#L55-L69); [docs/mds/agert-project/plugins-and-extension.md](https://github.com/wanghao9610/AgeRT/blob/ca082f088bbbb4edbec64485d23b8e7bda43cb0b/docs/mds/agert-project/plugins-and-extension.md#L94-L118)
- Basis: structural
- Confidence: high
- Caveats: Source inspection, no provider execution; bounded to shipped runtime modes.

### Absence scope

- Surfaces inspected: Memory and search plugins, model and planning commands, extension registry.
- Plausible first-party paths checked: Remember/recall, configuration changes, plan-before-act and custom plugin construction.
- Why no material first-party path remains: None closes external sensing through a prospective organizational choice and implementation feedback.

## S5 — Policy and identity

- State: —
- Function: No established ultimate identity/policy decision loop.
- Disturbance / variety regulated: User task scope and tool permissions.
- Decisive decision or feedback right: No explicit arbitration of organizational identity or ultimate policy.
- Decision owner: Not established.
- Supporting / enforcement mechanisms: Configured system prompt, CLI permissions and approval.
- Closure path: Guard permits or stops a tool call; operator may change permission settings.
- Why this is / is not agent-owned: Task authorization is not an evidenced system-level identity decision loop.
- Evidence: [code/recipes/api/deepseek-v4.1-flash/cli.json](https://github.com/wanghao9610/AgeRT/blob/ca082f088bbbb4edbec64485d23b8e7bda43cb0b/code/recipes/api/deepseek-v4.1-flash/cli.json#L40-L43); [code/agert/plugins/cli/guard.py](https://github.com/wanghao9610/AgeRT/blob/ca082f088bbbb4edbec64485d23b8e7bda43cb0b/code/agert/plugins/cli/guard.py#L50-L76); [docs/mds/agert-project/plugins-and-extension.md](https://github.com/wanghao9610/AgeRT/blob/ca082f088bbbb4edbec64485d23b8e7bda43cb0b/docs/mds/agert-project/plugins-and-extension.md#L103-L118)
- Basis: structural
- Confidence: high
- Caveats: Source inspection, no provider execution; bounded to shipped runtime modes.

### Absence scope

- Surfaces inspected: Recipe system prompt, tool guard, permissions and configurable plugins.
- Plausible first-party paths checked: Human authorization, fixed prompt and operator configuration.
- Why no material first-party path remains: The shipped paths authorize execution or choose configuration, without an identity-level policy owner and closure.

## Recursion

Child sessions instantiate the same agent spec with isolated state, return an answer and aggregate usage. This supports recursive operations but does not by itself establish recursively complete viable systems.

## Variety and escalation

Tools surface structured error results; model can react. Depth limits and permissions bound actions. A refusal cancels the run. No broader organizational escalation path was established in the assessed distribution.

## Evidence gaps

Static source evidence only. No live model or external MCP service was exercised. Custom plugins, separately enabled STAR development workflow and externally authored organization designs are not credited to the native runtime.
