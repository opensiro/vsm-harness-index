---
harness_id: forge-debarshi29
project_name: Forge (debarshi29)
repository: https://github.com/debarshi29/forge
review_ref: 05e355d343fa7dbce81738cb060d88d4a2a362d5
reviewed_at: 2026-11-28
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: A
autonomy_s3: P
autonomy_s3_star: C
autonomy_s4: A(P)
autonomy_s5: —
---

# Forge (debarshi29)

## Review boundary

- System in focus: A local Forge coding session with its supplied optional child, goal, review and durable memory modes.
- Purpose and identity: Implement or inspect workspace changes with a model/tool runtime and with optional parent supervision and goal checks.
- Relevant environment: Terminal workspace, Git and shell, configured model provider, optional tool and CI infrastructure.
- Standard-distribution boundary: Packaged Forge CLI/TUI, model/tool loop, role definitions, shipped slash commands, memory store and recall.
- Credited operating / distribution surfaces: Headless and interactive agent, foreground/background workers, workspace checks, operator task and budget controls, native memory paths.
- Adjacent first-party surfaces excluded from ownership: External provider, externally configured MCP and independent checks as sources of evidence, unrelated projects' CI ownership, repo development plan and tests.
- First-party operating / deployment modes considered: Interactive and print execution, packaged exploration and planning workers, user-managed background tasks, checked goals, review and persistent memory.
- Recursion level: One Forge session and the active job portfolio it controls. Memory spans successive sessions of the installation.
- Reviewed revision: 05e355d343fa7dbce81738cb060d88d4a2a362d5
- Observation date: 2026-11-28
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Forge constructs an Agent with model, tool registry, permissions, hooks and durable-memory recall. Child Agent instances receive fresh conversational context, role-specific tools and shared session permissions. Goal mode surrounds successive turns with caller-configured observations. Durable preferences can be proposed by the model or authored by the operator.

## Operational model

The root and child models choose actions and use their own tool feedback. The root can assign and join read-only branches. The operator can inspect and stop active background commitments or adjust session budgets. A caller can supply an independent outcome test for a checked goal.

## S1 — Operations

- State: A
- Function: Coding, analysis and delegated investigation.
- Disturbance / variety regulated: Task requests, changing workspace state and tool observations.
- Decisive decision or feedback right: Choose task action, tools, and whether more work is required.
- Decision owner: Session model and independently instantiated child models within their assigned tasks.
- Supporting / enforcement mechanisms: Provider adapters, built-in tooling, role filters and permission checks.
- Closure path: Selected calls execute through the registry; outcomes return before a subsequent model decision.
- Boundary reachability: CLI creates the Agent and built-in tools; registered task dispatch creates child instances.
- Why this is / is not agent-owned: The runtime implements the path, while the model determines the actual operation.
- Evidence: [src/cli.ts](https://github.com/debarshi29/forge/blob/05e355d343fa7dbce81738cb060d88d4a2a362d5/src/cli.ts#L180-L203), [src/agent/loop.ts](https://github.com/debarshi29/forge/blob/05e355d343fa7dbce81738cb060d88d4a2a362d5/src/agent/loop.ts#L211-L249), [src/agent/loop.ts](https://github.com/debarshi29/forge/blob/05e355d343fa7dbce81738cb060d88d4a2a362d5/src/agent/loop.ts#L604-L639), [src/agent/loop.ts](https://github.com/debarshi29/forge/blob/05e355d343fa7dbce81738cb060d88d4a2a362d5/src/agent/loop.ts#L646-L670)
- Basis: Static inspection of pinned first-party implementation.
- Confidence: high
- Caveats: Permissions can require operator action for particular tools.

## S2 — Coordination

- State: A
- Function: Coordinate parallel workspace exploration and planning with foreground work.
- Disturbance / variety regulated: Independent agents share a workspace and simultaneous writes could interfere. Results must return before dependent decisions.
- Decisive decision or feedback right: Partition investigations and choose a read-only agent profile and synchronous or asynchronous return.
- Decision owner: Main model coordinating independent child agents.
- Supporting / enforcement mechanisms: Role-filtered workspace access, child contexts, ordered tool returns and background notifications.
- Closure path: The model assigns separated read-only investigations. Their reports are returned directly or injected, supporting the next coding action.
- Boundary reachability: Native task tool is installed with the child dispatcher and parallel execution for compatible calls.
- Why this is / is not agent-owned: Model-selected task and role relations attenuate workspace mutation between exploring or planning agents and the producing unit.
- Evidence: [src/cli.ts](https://github.com/debarshi29/forge/blob/05e355d343fa7dbce81738cb060d88d4a2a362d5/src/cli.ts#L180-L198), [src/tools/task.ts](https://github.com/debarshi29/forge/blob/05e355d343fa7dbce81738cb060d88d4a2a362d5/src/tools/task.ts#L10-L38), [src/agent/subagents.ts](https://github.com/debarshi29/forge/blob/05e355d343fa7dbce81738cb060d88d4a2a362d5/src/agent/subagents.ts#L24-L53), [src/agent/subagents.ts](https://github.com/debarshi29/forge/blob/05e355d343fa7dbce81738cb060d88d4a2a362d5/src/agent/subagents.ts#L105-L120), [src/agent/loop.ts](https://github.com/debarshi29/forge/blob/05e355d343fa7dbce81738cb060d88d4a2a362d5/src/agent/loop.ts#L220-L249), [src/agent/loop.ts](https://github.com/debarshi29/forge/blob/05e355d343fa7dbce81738cb060d88d4a2a362d5/src/agent/loop.ts#L256-L273), [src/agent/loop.ts](https://github.com/debarshi29/forge/blob/05e355d343fa7dbce81738cb060d88d4a2a362d5/src/agent/loop.ts#L523-L526), [src/agent/loop.ts](https://github.com/debarshi29/forge/blob/05e355d343fa7dbce81738cb060d88d4a2a362d5/src/agent/loop.ts#L693-L731)
- Basis: Static inspection of pinned first-party implementation.
- Confidence: medium
- Caveats: Concurrent general workers share writable scope. No general branch arbitration or snapshot isolation is claimed.
- Distinct S1 units: Foreground coding agent and independent exploration or planning child agents.
- Inter-S1 disturbance: Independent task execution can contend on a shared workspace and deliver results out of order.
- Attenuating coordination relation: The model assigns protected read-only workspace roles and chooses how each report joins the main conversation.
- Feedback into subsequent S1 behaviour: Foreground task returns or background notes provide observations for the next model decision.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: Role-specific tool enforcement limits which independent operations can mutate project state while model-selected joins return related observations.

## S3 — Inside-and-now control

- State: P
- Function: Current control of the session workload and resources.
- Disturbance / variety regulated: Live background commitments consume attention and capacity; budget exhaustion can constrain active work.
- Decisive decision or feedback right: Inspect session workload and usage, decide whether to abort a live job or change the session resource limit.
- Decision owner: Interactive session operator.
- Supporting / enforcement mechanisms: Full background job list, targeted abort, aggregate usage and budget command.
- Closure path: Chosen intervention changes a job's execution or the next request admission; job terminal state returns to the foreground model.
- Boundary reachability: The packaged command set exposes /agents and /budget; stopBackground and budget checks are wired into the executing Agent.
- Why this is / is not agent-owned: The model can start jobs. The operator has the distinct current portfolio view and discretion to stop work or revise session resource bounds.
- Evidence: [src/commands/index.ts](https://github.com/debarshi29/forge/blob/05e355d343fa7dbce81738cb060d88d4a2a362d5/src/commands/index.ts#L511-L547), [src/commands/index.ts](https://github.com/debarshi29/forge/blob/05e355d343fa7dbce81738cb060d88d4a2a362d5/src/commands/index.ts#L560-L580), [src/agent/loop.ts](https://github.com/debarshi29/forge/blob/05e355d343fa7dbce81738cb060d88d4a2a362d5/src/agent/loop.ts#L176-L193), [src/agent/loop.ts](https://github.com/debarshi29/forge/blob/05e355d343fa7dbce81738cb060d88d4a2a362d5/src/agent/loop.ts#L256-L273), [src/agent/loop.ts](https://github.com/debarshi29/forge/blob/05e355d343fa7dbce81738cb060d88d4a2a362d5/src/agent/loop.ts#L568-L574), [src/agent/loop.ts](https://github.com/debarshi29/forge/blob/05e355d343fa7dbce81738cb060d88d4a2a362d5/src/agent/loop.ts#L857-L875)
- Basis: Static inspection of pinned first-party implementation.
- Confidence: medium
- Caveats: The finding concerns session-wide resources and active background commitments in the interactive surface.
- Whole-system current view: Operator-visible foreground activity, complete session background portfolio, and session token/cost usage against limits.
- Current-control decision scope: Abort a selected running commitment or impose, remove or revise a session-wide resource limit with a binding return.

## S3* — Complementary audit

- State: C
- Function: Complementary checking of a model-produced result when a checked goal binds an independent criterion.
- Disturbance / variety regulated: A model report may claim success while the artifact or external test outcome fails.
- Decisive decision or feedback right: Select an independent verification command or direct artifact review configured outside the producing reply.
- Decision owner: Caller configures the complementary criterion. Independent check or evaluator supplies verdict, while Forge runs and returns it.
- Supporting / enforcement mechanisms: Checked goal execution, separate check output and explicit return into another producing round. Dedicated review can obtain actual Git diffs.
- Closure path: After a turn the goal runner obtains an independent result. Success closes the goal, and failure output becomes the next repair prompt.
- Boundary reachability: Native CLI flag and slash-command goal paths pass checks into runGoal. The review route directly obtains primary code diffs.
- Why this is / is not agent-owned: The built-in protocol carries independent evidence and affects work when composed accordingly. Goal commands and reviewer context alone cannot guarantee independent judgment.
- Evidence: [src/cli.ts](https://github.com/debarshi29/forge/blob/05e355d343fa7dbce81738cb060d88d4a2a362d5/src/cli.ts#L263-L280), [src/agent/goal.ts](https://github.com/debarshi29/forge/blob/05e355d343fa7dbce81738cb060d88d4a2a362d5/src/agent/goal.ts#L64-L99), [src/commands/git.ts](https://github.com/debarshi29/forge/blob/05e355d343fa7dbce81738cb060d88d4a2a362d5/src/commands/git.ts#L109-L142), [src/commands/git.ts](https://github.com/debarshi29/forge/blob/05e355d343fa7dbce81738cb060d88d4a2a362d5/src/commands/git.ts#L149-L164), [src/commands/index.ts](https://github.com/debarshi29/forge/blob/05e355d343fa7dbce81738cb060d88d4a2a362d5/src/commands/index.ts#L373-L397)
- Basis: Static inspection of pinned first-party implementation.
- Confidence: medium
- Caveats: Checks controlled by the producer, same-session self-review and automatic post-edit diagnostics are insufficient alone. The assessment does not assume exact-head alignment for optional CI failure log lookup.
- Claim being audited: The goal has been achieved in the current workspace or corresponding external result.
- Ordinary reporting path: Producing agent's normal turn and final claim.
- Complementary access path: Caller-selected check runs against actual artifacts or collects external CI check state, separately from the producing reply. Review commands obtain Git or PR diffs.
- Independence boundary: Compose checks/evidence beyond the producer's unilateral control. Separate review invocation can investigate diffs, with human disposition.
- Who acts on findings: The goal runner returns failures to the model and defers closure; review findings can be used by the operator.

## S4 — Outside-and-then intelligence

- State: A(P)
- Function: Prospective adaptation of how later coding sessions operate.
- Disturbance / variety regulated: User/environment corrections and project setup facts can invalidate a previously useful way of working.
- Decisive decision or feedback right: Decide whether a distinction should become lasting guidance and select the correction, fact or preference and its scope.
- Decision owner: Base mode: the model. Parent mode: the session operator via first-party remember and forget commands.
- Supporting / enforcement mechanisms: Typed durable memory, edit/save tools and later recall into prompt context.
- Closure path: Stored preferences/corrections and relevant facts become reminders on subsequent prompts, shaping later model task decisions.
- Boundary reachability: CLI mounts the native memory tool when auto-memory is enabled and mounts recall plus explicit operator commands.
- Why this is / is not agent-owned: The model selects a reusable response to external feedback in the base mode. The operator can independently decide the content and scope of future guidance in the parent mode.
- Evidence: [src/cli.ts](https://github.com/debarshi29/forge/blob/05e355d343fa7dbce81738cb060d88d4a2a362d5/src/cli.ts#L180-L197), [src/config/index.ts](https://github.com/debarshi29/forge/blob/05e355d343fa7dbce81738cb060d88d4a2a362d5/src/config/index.ts#L240-L250), [src/tools/memory.ts](https://github.com/debarshi29/forge/blob/05e355d343fa7dbce81738cb060d88d4a2a362d5/src/tools/memory.ts#L5-L48), [src/agent/memories.ts](https://github.com/debarshi29/forge/blob/05e355d343fa7dbce81738cb060d88d4a2a362d5/src/agent/memories.ts#L132-L146), [src/agent/memories.ts](https://github.com/debarshi29/forge/blob/05e355d343fa7dbce81738cb060d88d4a2a362d5/src/agent/memories.ts#L240-L274), [src/agent/loop.ts](https://github.com/debarshi29/forge/blob/05e355d343fa7dbce81738cb060d88d4a2a362d5/src/agent/loop.ts#L538-L553), [src/commands/memory.ts](https://github.com/debarshi29/forge/blob/05e355d343fa7dbce81738cb060d88d4a2a362d5/src/commands/memory.ts#L22-L44), [src/commands/memory.ts](https://github.com/debarshi29/forge/blob/05e355d343fa7dbce81738cb060d88d4a2a362d5/src/commands/memory.ts#L62-L73)
- Basis: Static inspection of pinned first-party implementation.
- Confidence: medium
- Caveats: This is reusable behavioral guidance, with no claim of retrained models or evidence that every reminder changes a later decision.
- External distinction: User corrections or standing preferences about tooling/practice, and facts about the surrounding project setup.
- Future / prospective distinction: One-off task context versus guidance reusable across future prompts and sessions.
- Adaptation option generated: Add, update or retire a scoped preference, correction or contextual fact to change how future work is approached.
- Path back into current capability / S3: Recalled standing guidance becomes an instruction-bearing reminder before the main session's next inference.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Model-backed session agent | New lasting user correction or environment fact | Choose memory content, type and scope, save it, and return it through subsequent recall | Memory tool and main loop recall above |
| Parent (`P`) | Interactive operator | Operator identifies a standing practice to change for later work | Write or delete a scoped memory through the supplied command. Later runtime recall reads the operator's decision | First-party remember/forget commands and recall above |

## S5 — Policy and identity

- State: —
- Function: Ultimate identity and policy adjudication.
- Disturbance / variety regulated: Potential conflict over the installation's operative mission or legitimate ultimate authority.
- Decisive decision or feedback right: No identity-level issue-to-decision return identified.
- Decision owner: Operator authors permissions and can approve individual plans or tools.
- Supporting / enforcement mechanisms: Rules, plan approvals, hook configuration and standing resource settings.
- Closure path: Configured authorization and remembered practices constrain future operations within the coding-agent purpose.
- Boundary reachability: Permissions and plan decisions are wired into the standard entry points.
- Why this is / is not agent-owned: The declared paths govern task or session permissions and reusable practices within the current mandate.
- Evidence: [src/agent/loop.ts](https://github.com/debarshi29/forge/blob/05e355d343fa7dbce81738cb060d88d4a2a362d5/src/agent/loop.ts#L155-L167), [src/permissions/index.ts](https://github.com/debarshi29/forge/blob/05e355d343fa7dbce81738cb060d88d4a2a362d5/src/permissions/index.ts#L118-L169), [src/permissions/index.ts](https://github.com/debarshi29/forge/blob/05e355d343fa7dbce81738cb060d88d4a2a362d5/src/permissions/index.ts#L183-L201), [src/commands/index.ts](https://github.com/debarshi29/forge/blob/05e355d343fa7dbce81738cb060d88d4a2a362d5/src/commands/index.ts#L592-L608)
- Basis: Static inspection of pinned first-party implementation.
- Confidence: medium
- Caveats: Operator and maintainer authority over project governance exists outside the assessed runtime.

### Absence scope

- Surfaces inspected: Permission mode, persisted allow rules, plan acceptance, hook composition and operator controls.
- Plausible first-party paths checked: Native handling of governing policy conflict and return of an ultimate identity/purpose adjudication under agent or parent ownership.
- Why no material first-party path remains: Plan and permission decisions are scoped to particular operations and protective rules. The shipped session lacks a governing identity-level adjudication path.

## Recursion

The parent session oversees independently modeled child operations and background commands. Children lack nested task spawning. Memory is scoped to a project or user and can be recalled by later independent sessions.

## Variety and escalation

Role-filtered tools attenuate shared workspace mutation during investigation. Approvals, checkpoints, budgets and live job control constrain work. Checked goals receive failure output and can retry within a finite bound.

## Evidence gaps

Static inspection only. No live model, CI, shell command, reviewer or memory behavior was executed. The assessment credits S2 for the read-only investigation arrangement, S3 for the session's interactive parent closure and S3* for suitably independent configured checks.
