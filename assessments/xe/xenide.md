---
harness_id: xenide
project_name: XENIDE
repository: https://github.com/XNCORP/XENIDE-HARNESS
review_ref: af97450a3c049bfa19279a000c00083ecc16449a
reviewed_at: 2026-12-18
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
# XENIDE

## Review boundary

- System in focus: One desktop XENIDE installation with its shipped IDE agent and chat mode.
- Purpose and identity: Local coding and chat assistance with model-directed workspace tools.
- Relevant environment: User tasks, model endpoints, local OS/workspace, external MCP tools, available skills and operator permissions.
- Standard-distribution boundary: Electron main-process IPC, native AgentEngine/model provider clients, built-in tools, checkpoints, permission/approval system, renderer, history, skills and MCP integration.
- Credited operating / distribution surfaces: IDE agent runTask, optional read-only MCP chat mode, actual native and MCP tool feedback, workspace/history, permission/approval, skills installer and prompt loading.
- Adjacent first-party surfaces excluded from ownership: Release/test infrastructure, contributor governance, external model services and arbitrary external MCP servers' own behavior; supporting OS/package tools.
- First-party operating / deployment modes considered: IDE plan/ask/auto-edit/auto-all modes, chat with configured read-only MCP, trusted or untrusted workspace, global/workspace skill installation.
- Recursion level: One local desktop deployment, with one active IDE AgentEngine; multiple chats are not evidence of coordinated autonomous units.
- Reviewed revision: af97450a3c049bfa19279a000c00083ecc16449a
- Observation date: 2026-12-18
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The Electron IPC agent manager validates active workspace, loads saved session messages, aborts an existing engine before creating the next, then invokes AgentEngine.runTask with progress and approval callbacks. AgentEngine constructs prompt, provider and tool registry; it streams model output, processes tool calls against permission policy, dispatches local or MCP tools, pushes structured results into history and loops until answer or limit. Chat has its own narrower read-only MCP loop. Checkpoints, diff previews, workspace trust, config signing, history and permission modes constrain task execution. A named skill repository can be cloned into workspace/global skill directories and later surfaced in agent prompts.

## Operational model

Operator chooses model, workspace, task and permission mode. Agent decides next tool/arguments using direct feedback; the native runtime applies allowed actions automatically (e.g. auto-edit/auto-all) or asks the user. Plan mode blocks writes. Repeated failure, wall-clock cap, context pruning, cancel and undo are task-local protection mechanisms. Chat MCP only executes configured allowed tools; no separate multi-agent coordination or governance system is supplied.

## S1 — Operations

- State: A
- Function: Produce requested code, analysis and workspace task outcomes.
- Disturbance / variety regulated: User/task variation, local files, command/tool failure and model responses.
- Decisive decision or feedback right: Choose next model tool/action and its arguments, completion or further attempt.
- Decision owner: Configured model via native AgentEngine; optional chat model selects read-only MCP calls.
- Supporting / enforcement mechanisms: Built-in workspace/command tools, MCP adapter, permission checks, context history and checkpoint.
- Closure path: IPC runTask → streamChat → model tool calls → policy/approval and executeTool/MCP → tool messages → next model turn or final response.
- Why this is / is not agent-owned: Removing the model leaves deterministic tool availability, permission checks and dispatch with no discretionary coding action sequence.
- Evidence: [electron/agent/agentEngine.ts#L1965-L1998](https://github.com/XNCORP/XENIDE-HARNESS/blob/af97450a3c049bfa19279a000c00083ecc16449a/electron/agent/agentEngine.ts#L1965-L1998); [electron/agent/agentEngine.ts#L2029-L2058](https://github.com/XNCORP/XENIDE-HARNESS/blob/af97450a3c049bfa19279a000c00083ecc16449a/electron/agent/agentEngine.ts#L2029-L2058); [electron/agent/agentEngine.ts#L2115-L2170](https://github.com/XNCORP/XENIDE-HARNESS/blob/af97450a3c049bfa19279a000c00083ecc16449a/electron/agent/agentEngine.ts#L2115-L2170); [electron/agent/agentEngine.ts#L2176-L2210](https://github.com/XNCORP/XENIDE-HARNESS/blob/af97450a3c049bfa19279a000c00083ecc16449a/electron/agent/agentEngine.ts#L2176-L2210); [electron/ipc/agent.ts#L142-L177](https://github.com/XNCORP/XENIDE-HARNESS/blob/af97450a3c049bfa19279a000c00083ecc16449a/electron/ipc/agent.ts#L142-L177); [electron/ipc/agent.ts#L196-L239](https://github.com/XNCORP/XENIDE-HARNESS/blob/af97450a3c049bfa19279a000c00083ecc16449a/electron/ipc/agent.ts#L196-L239); [electron/ipc/chat.ts#L229-L291](https://github.com/XNCORP/XENIDE-HARNESS/blob/af97450a3c049bfa19279a000c00083ecc16449a/electron/ipc/chat.ts#L229-L291); [README.md#L25-L31](https://github.com/XNCORP/XENIDE-HARNESS/blob/af97450a3c049bfa19279a000c00083ecc16449a/README.md#L25-L31); [README.md#L81-L90](https://github.com/XNCORP/XENIDE-HARNESS/blob/af97450a3c049bfa19279a000c00083ecc16449a/README.md#L81-L90)
- Basis: structural
- Confidence: high
- Caveats: Local OS permission boundary, not a general OS sandbox; no claim that all models follow guidance.
- Boundary reachability: IDE task IPC constructs the real engine and calls runTask; standard auto-edit/auto-all modes allow qualifying actions without per-call approval; chat MCP is narrower.

## S2 — Coordination

- State: —
- Function: Stabilize interference among distinct S1 units.
- Disturbance / variety regulated: Potential conflicting workspace edits, overlapping tool calls and sessions.
- Decisive decision or feedback right: No shipped S2-specific intervention/feedback among distinct interacting operations.
- Decision owner: IPC aborts prior engine and sequential dispatcher processes chosen calls; operator selects workspace.
- Supporting / enforcement mechanisms: Single current IDE engine, workspace validation, per-workspace histories, sequential tools.
- Closure path: New task aborts prior engine; tool calls execute in order and return to same model.
- Why this is / is not agent-owned: Singleton and fixed separation are real safety mechanisms but do not establish an inter-S1 interference/adjustment loop.
- Evidence: [electron/ipc/agent.ts#L142-L177](https://github.com/XNCORP/XENIDE-HARNESS/blob/af97450a3c049bfa19279a000c00083ecc16449a/electron/ipc/agent.ts#L142-L177); [electron/ipc/agent.ts#L196-L239](https://github.com/XNCORP/XENIDE-HARNESS/blob/af97450a3c049bfa19279a000c00083ecc16449a/electron/ipc/agent.ts#L196-L239); [electron/agent/agentEngine.ts#L2056-L2067](https://github.com/XNCORP/XENIDE-HARNESS/blob/af97450a3c049bfa19279a000c00083ecc16449a/electron/agent/agentEngine.ts#L2056-L2067); [electron/agent/agentEngine.ts#L2176-L2210](https://github.com/XNCORP/XENIDE-HARNESS/blob/af97450a3c049bfa19279a000c00083ecc16449a/electron/agent/agentEngine.ts#L2176-L2210); [electron/ipc/chat.ts#L250-L291](https://github.com/XNCORP/XENIDE-HARNESS/blob/af97450a3c049bfa19279a000c00083ecc16449a/electron/ipc/chat.ts#L250-L291)
- Basis: structural
- Confidence: high
- Caveats: Chat and IDE both operate but no coordinating relation between distinct autonomous work commitments evidenced.

### Absence scope

- Surfaces inspected: IDE IPC task lifecycle, sequential tools, chat IPC, sessions and workspace boundary.
- Plausible first-party paths checked: Overlapping IDE tasks, tool calls, separate chat mode, stored workspace context.
- Why no material first-party path remains: Prior engine is aborted rather than jointly regulated; no conflict-specific feedback into multiple independent S1 units.

## S3 — Inside-and-now control

- State: —
- Function: Regulate whole-system present operations and commitments.
- Disturbance / variety regulated: Task time/turn limits, repeated errors, file damage, permission risks.
- Decisive decision or feedback right: No distinct discretionary whole-system allocation/control owner.
- Decision owner: Same task model chooses actions; deterministic caps stop; operator approves individual actions or aborts/undoes.
- Supporting / enforcement mechanisms: Turn/time/failure caps, permissions, checkpoint undo, todo and diff displays.
- Closure path: Fixed limits and tool permission requests constrain one task; user can restore a checkpoint rather than govern aggregate project commitments.
- Why this is / is not agent-owned: Runtime enforcement and task-level goal/todo planning do not supply a differentiated whole-current regulation loop.
- Evidence: [electron/agent/agentEngine.ts#L1965-L1998](https://github.com/XNCORP/XENIDE-HARNESS/blob/af97450a3c049bfa19279a000c00083ecc16449a/electron/agent/agentEngine.ts#L1965-L1998); [electron/agent/agentEngine.ts#L2029-L2058](https://github.com/XNCORP/XENIDE-HARNESS/blob/af97450a3c049bfa19279a000c00083ecc16449a/electron/agent/agentEngine.ts#L2029-L2058); [electron/agent/agentEngine.ts#L2115-L2170](https://github.com/XNCORP/XENIDE-HARNESS/blob/af97450a3c049bfa19279a000c00083ecc16449a/electron/agent/agentEngine.ts#L2115-L2170); [electron/agent/agentEngine.ts#L2176-L2210](https://github.com/XNCORP/XENIDE-HARNESS/blob/af97450a3c049bfa19279a000c00083ecc16449a/electron/agent/agentEngine.ts#L2176-L2210); [electron/ipc/agent.ts#L142-L177](https://github.com/XNCORP/XENIDE-HARNESS/blob/af97450a3c049bfa19279a000c00083ecc16449a/electron/ipc/agent.ts#L142-L177); [electron/ipc/agent.ts#L196-L239](https://github.com/XNCORP/XENIDE-HARNESS/blob/af97450a3c049bfa19279a000c00083ecc16449a/electron/ipc/agent.ts#L196-L239); [electron/ipc/agent.ts#L269-L286](https://github.com/XNCORP/XENIDE-HARNESS/blob/af97450a3c049bfa19279a000c00083ecc16449a/electron/ipc/agent.ts#L269-L286); [electron/agent/agentEngine.ts#L1716-L1730](https://github.com/XNCORP/XENIDE-HARNESS/blob/af97450a3c049bfa19279a000c00083ecc16449a/electron/agent/agentEngine.ts#L1716-L1730)
- Basis: structural
- Confidence: high
- Caveats: Operator has genuine intervention and rollback; ordinary task controls do not establish S3=P.

### Absence scope

- Surfaces inspected: AgentEngine caps/errors/history, approval/abort/undo IPC, todo and checkpoint.
- Plausible first-party paths checked: Task stop, edit approval, repeated-failure signals and operator rollback.
- Why no material first-party path remains: No aggregate commitment/resource tradeoff route with discretionary authority and returned decision across operations.

## S3* — Complementary audit

- State: —
- Function: Independently audit operational claims beyond ordinary production verification.
- Disturbance / variety regulated: Misreported changes, tests or unsafe actions.
- Decisive decision or feedback right: No separate claim-specific complementary review judgment/return.
- Decision owner: Same task agent prompted to test; user can inspect diffs; policy checker verifies permissions and argument integrity.
- Supporting / enforcement mechanisms: Diff preview, checkpoint, project instructions, argument hash, logs and tool results.
- Closure path: Same model executes tests and consumes results; user approves specific proposed action; hashes enforce approved arguments.
- Why this is / is not agent-owned: Raw artifacts and security checks are real but do not constitute independent audit of S1 claims with feedback to a current-control owner.
- Evidence: [electron/agent/agentEngine.ts#L1862-L1872](https://github.com/XNCORP/XENIDE-HARNESS/blob/af97450a3c049bfa19279a000c00083ecc16449a/electron/agent/agentEngine.ts#L1862-L1872); [electron/agent/agentEngine.ts#L2115-L2153](https://github.com/XNCORP/XENIDE-HARNESS/blob/af97450a3c049bfa19279a000c00083ecc16449a/electron/agent/agentEngine.ts#L2115-L2153); [electron/agent/agentEngine.ts#L2176-L2185](https://github.com/XNCORP/XENIDE-HARNESS/blob/af97450a3c049bfa19279a000c00083ecc16449a/electron/agent/agentEngine.ts#L2176-L2185); [electron/ipc/agent.ts#L231-L239](https://github.com/XNCORP/XENIDE-HARNESS/blob/af97450a3c049bfa19279a000c00083ecc16449a/electron/ipc/agent.ts#L231-L239); [README.md#L142-L149](https://github.com/XNCORP/XENIDE-HARNESS/blob/af97450a3c049bfa19279a000c00083ecc16449a/README.md#L142-L149)
- Basis: structural
- Confidence: high
- Caveats: No claim that human diff review is invalid; it is not a shipped complementary agentic audit mode.

### Absence scope

- Surfaces inspected: Agent test instruction, approval preview/hash, checkpoint/diffs, chat and IDE result/history.
- Plausible first-party paths checked: Raw tool proof, command policy, config trust, user review and same-model repair.
- Why no material first-party path remains: No independently invoked audit judgment with alternative information and organizational corrective return; ordinary QA/security enforcement only.

## S4 — Outside-and-then intelligence

- State: —
- Function: Prospective adaptation of future deployment capability.
- Disturbance / variety regulated: New external skills and MCP tools, model options and future tasks.
- Decisive decision or feedback right: Installation of supplied skill URL and selected scope, not a documented prospective external capability-options decision.
- Decision owner: User selects URL or asks agent to install; parent approves specific install; installer deterministically copies packages.
- Supporting / enforcement mechanisms: Web fetch, Git URL validation, skill clone and listing, scope/trust and later prompt injection.
- Closure path: Named URL → permission approval or Settings install → clone/copy to durable skill folder → subsequent tasks list and optionally inject content.
- Why this is / is not agent-owned: This is a concrete capability acquisition and return mechanism, but default flow accepts a chosen URL, without a shipped externally prospective scanning/comparison/choice loop; generic web fetch and tool choice do not establish one.
- Evidence: [electron/agent/agentEngine.ts#L1745-L1759](https://github.com/XNCORP/XENIDE-HARNESS/blob/af97450a3c049bfa19279a000c00083ecc16449a/electron/agent/agentEngine.ts#L1745-L1759); [electron/agent/agentEngine.ts#L1862-L1872](https://github.com/XNCORP/XENIDE-HARNESS/blob/af97450a3c049bfa19279a000c00083ecc16449a/electron/agent/agentEngine.ts#L1862-L1872); [electron/agent/agentEngine.ts#L1882-L1905](https://github.com/XNCORP/XENIDE-HARNESS/blob/af97450a3c049bfa19279a000c00083ecc16449a/electron/agent/agentEngine.ts#L1882-L1905); [electron/services/skillManager.ts#L230-L305](https://github.com/XNCORP/XENIDE-HARNESS/blob/af97450a3c049bfa19279a000c00083ecc16449a/electron/services/skillManager.ts#L230-L305); [src/components/settings/tabs/SkillsTab.tsx#L49-L98](https://github.com/XNCORP/XENIDE-HARNESS/blob/af97450a3c049bfa19279a000c00083ecc16449a/src/components/settings/tabs/SkillsTab.tsx#L49-L98); [electron/agent/permissionPolicy.ts#L782-L787](https://github.com/XNCORP/XENIDE-HARNESS/blob/af97450a3c049bfa19279a000c00083ecc16449a/electron/agent/permissionPolicy.ts#L782-L787); [README.md#L100-L120](https://github.com/XNCORP/XENIDE-HARNESS/blob/af97450a3c049bfa19279a000c00083ecc16449a/README.md#L100-L120); [README.md#L27-L31](https://github.com/XNCORP/XENIDE-HARNESS/blob/af97450a3c049bfa19279a000c00083ecc16449a/README.md#L27-L31)
- Basis: structural
- Confidence: high
- Caveats: Skill changes can persist and be loaded later; prospective environmental options and evaluation are not shown in the shipped installation path.

### Absence scope

- Surfaces inspected: Skill tool/system prompt, installer, Settings input, later skill discovery and prompt loading, model/MCP configuration.
- Plausible first-party paths checked: User-provided GitHub URL, scope choice, approval, web tool, installed-skill listings and subsequent use.
- Why no material first-party path remains: No first-party prospective adaptation reasoning/option development route tied to current capability; install path consumes an already-selected repository.

## S5 — Policy and identity

- State: —
- Function: Resolve ultimate organizational policy and identity.
- Disturbance / variety regulated: Risk, access and trust decisions.
- Decisive decision or feedback right: No ultimate-purpose dispute/decision mechanism; user sets operating permissions and workspace trust.
- Decision owner: User/operator, author-defined permission rules and fixed runtime policy.
- Supporting / enforcement mechanisms: Config signing, trust, approval and permission modes, prompt instructions.
- Closure path: Operator selects mode/trust/approval → native policy gates subsequent tool execution.
- Why this is / is not agent-owned: Operating permission choice and explicit per-tool consent do not in themselves establish ultimate-policy resolution with authoritative feedback.
- Evidence: [README.md#L71-L96](https://github.com/XNCORP/XENIDE-HARNESS/blob/af97450a3c049bfa19279a000c00083ecc16449a/README.md#L71-L96); [electron/ipc/agent.ts#L196-L228](https://github.com/XNCORP/XENIDE-HARNESS/blob/af97450a3c049bfa19279a000c00083ecc16449a/electron/ipc/agent.ts#L196-L228); [electron/agent/permissionPolicy.ts#L782-L804](https://github.com/XNCORP/XENIDE-HARNESS/blob/af97450a3c049bfa19279a000c00083ecc16449a/electron/agent/permissionPolicy.ts#L782-L804); [electron/agent/agentEngine.ts#L1811-L1829](https://github.com/XNCORP/XENIDE-HARNESS/blob/af97450a3c049bfa19279a000c00083ecc16449a/electron/agent/agentEngine.ts#L1811-L1829)
- Basis: structural
- Confidence: high
- Caveats: Configuration and trust effects are real; no broader identity decision is claimed.

### Absence scope

- Surfaces inspected: Permission mode and rules, workspace trust, project prompt, approval and config signature.
- Plausible first-party paths checked: Durable mode/trust selection, per-action refusal/allow, project rules.
- Why no material first-party path remains: No dedicated identity-level competing policy route to legitimate ultimate authority and returned binding purpose beyond operation security.

## Recursion

One desktop deployment and model-led coding operation. External MCP endpoints and separately opened chats do not establish nested viable organizations inside the distribution.

## Variety and escalation

Context pruning, fixed limits, permissions, tool errors, checkpoints and undo attenuate task variation; users may reject tools or cancel. No differentiated algedonic channel to parent governance is established.

## Evidence gaps

Exact-revision static source inspection only. No Windows binary, model/provider, MCP or skill-install execution test. Third-party MCP behavior excluded; absence judgments bounded to shipped modes, not possible custom integrations.
