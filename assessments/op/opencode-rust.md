---
harness_id: opencode-rust
project_name: OpenCode Rust
repository: https://github.com/vakandi/opencode-rust
review_ref: f42f20151f8eccefe4d2ea92f55955b7ee9e3ff1
reviewed_at: 2026-12-06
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

# OpenCode Rust

## Review boundary

- System in focus: One OpenCode Rust workspace session and native child sessions.
- Purpose and identity: Complete coding tasks through the Rust CLI, TUI or HTTP server.
- Relevant environment: Developer, workspace and Git, configured model endpoints, MCP and optional TS plugins.
- Standard-distribution boundary: The Rust engine and first-party client/server surfaces, built-in tools and plugin bridge.
- Credited operating / distribution surfaces: Session prompting, tool execution, child sessions, plan/build tool paths, persistence and configurable permissions.
- Adjacent first-party surfaces excluded from ownership: External provider internals, independently installed omo/team plugins, release engineering and source tests.
- First-party operating / deployment modes considered: Local CLI and attached server turns, TUI, built-in build/plan and subagent roles, and the optional plugin interface checked for constructor evidence.
- Recursion level: One declared project session and its built-in child sessions.
- Reviewed revision: f42f20151f8eccefe4d2ea92f55955b7ee9e3ff1
- Observation date: 2026-12-06
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The Rust CLI and server route prompts into the session loop. The engine executes model tool calls, records outcomes, supports nested sessions and offers a separate bridge for configured plugins. [README.md](https://github.com/vakandi/opencode-rust/blob/f42f20151f8eccefe4d2ea92f55955b7ee9e3ff1/README.md#L169-L225), [crates/opencode-cli/src/run_session.rs](https://github.com/vakandi/opencode-rust/blob/f42f20151f8eccefe4d2ea92f55955b7ee9e3ff1/crates/opencode-cli/src/run_session.rs#L102-L128), [crates/opencode-session/src/prompt.rs](https://github.com/vakandi/opencode-rust/blob/f42f20151f8eccefe4d2ea92f55955b7ee9e3ff1/crates/opencode-session/src/prompt.rs#L1348-L1406)

## Operational model

A coding model decides actions in the workspace. Native task delegation creates or resumes a child whose answer returns as a tool result. The host enforces requested permissions and exposes stop and mode controls. [crates/opencode-tool/src/task.rs](https://github.com/vakandi/opencode-rust/blob/f42f20151f8eccefe4d2ea92f55955b7ee9e3ff1/crates/opencode-tool/src/task.rs#L74-L149), [crates/opencode-agent/src/agent.rs](https://github.com/vakandi/opencode-rust/blob/f42f20151f8eccefe4d2ea92f55955b7ee9e3ff1/crates/opencode-agent/src/agent.rs#L202-L299), [crates/opencode-server/src/routes.rs](https://github.com/vakandi/opencode-rust/blob/f42f20151f8eccefe4d2ea92f55955b7ee9e3ff1/crates/opencode-server/src/routes.rs#L1945-L1965)

## S1 — Operations

- State: A
- Function: Carry out a requested workspace coding task.
- Disturbance / variety regulated: Changing task requirements and observed workspace/tool results.
- Decisive decision or feedback right: Select tool, edit and test actions and continue or finish in response to results.
- Decision owner: Configured model operating through the native build or child session.
- Supporting / enforcement mechanisms: Rust session loop, registry, permission rules, snapshots and storage.
- Closure path: Tool calls are executed in the project directory and their outcome is consumed by the continuing turn.
- Boundary reachability: Built-in build role and CLI/server use the packaged prompt-and-tool path.
- Why this is / is not agent-owned: Model decisions drive work even with deterministic execution and approval enforcement.
- Evidence: [crates/opencode-agent/src/agent.rs](https://github.com/vakandi/opencode-rust/blob/f42f20151f8eccefe4d2ea92f55955b7ee9e3ff1/crates/opencode-agent/src/agent.rs#L202-L250), [crates/opencode-cli/src/run_session.rs](https://github.com/vakandi/opencode-rust/blob/f42f20151f8eccefe4d2ea92f55955b7ee9e3ff1/crates/opencode-cli/src/run_session.rs#L102-L128), [crates/opencode-session/src/prompt.rs](https://github.com/vakandi/opencode-rust/blob/f42f20151f8eccefe4d2ea92f55955b7ee9e3ff1/crates/opencode-session/src/prompt.rs#L1348-L1399)
- Basis: structural
- Confidence: medium
- Caveats: Provider availability is a prerequisite.

## S2 — Coordination

- State: —
- Function: No supplied specific coordination loop over native interacting work units established.
- Disturbance / variety regulated: Plausible interference is overlapping work or edits on a shared project.
- Decisive decision or feedback right: The supplied parent can choose delegation and follow-up, with no first-party conflict allocation decision path evidenced.
- Decision owner: Parent model dispatches; child models decide assigned work.
- Supporting / enforcement mechanisms: Task calls, returned child IDs, worktree endpoints and optional external-plugin waiting.
- Closure path: Returned results enable subsequent task steering under the caller’s discretion.
- Boundary reachability: Tasks are built in; worktree and external background interfaces have separate entry paths.
- Why this is / is not agent-owned: A parent/child call provides task execution and result handoff.
- Evidence: [crates/opencode-tool/src/task.rs](https://github.com/vakandi/opencode-rust/blob/f42f20151f8eccefe4d2ea92f55955b7ee9e3ff1/crates/opencode-tool/src/task.rs#L74-L150), [crates/opencode-server/src/routes.rs](https://github.com/vakandi/opencode-rust/blob/f42f20151f8eccefe4d2ea92f55955b7ee9e3ff1/crates/opencode-server/src/routes.rs#L4337-L4363), [crates/opencode-cli/src/main.rs](https://github.com/vakandi/opencode-rust/blob/f42f20151f8eccefe4d2ea92f55955b7ee9e3ff1/crates/opencode-cli/src/main.rs#L1482-L1562)
- Basis: structural
- Confidence: medium
- Caveats: The README describes plugin-provided team operation.

### Absence scope

- Surfaces inspected: Native tasks and pending subtasks, worktree API, session status and background drain.
- Plausible first-party paths checked: Conflict feedback across native children and potential worktree/agent binding, and omo-specific team messaging.
- Why no material first-party path remains: Worktree endpoints create checkouts independently of task delegation. Background draining observes third-party work; the core does not supply a conflict-specific coordination loop.

## S3 — Inside-and-now control

- State: —
- Function: No supplied whole-current commitment control loop established.
- Disturbance / variety regulated: Busy sessions, pending subtasks, task plans and approval interruptions.
- Decisive decision or feedback right: User chooses specific mode transitions and can terminate or change permissions.
- Decision owner: Operator for explicit approvals; model for local task planning.
- Supporting / enforcement mechanisms: Plan/build transition, abort, session status and drain policies.
- Closure path: Approved mode changes govern subsequent action; cancellation interrupts the current operation.
- Boundary reachability: The installed tool and server expose these controls directly.
- Why this is / is not agent-owned: A mode transition supplies a task-local workflow gate. Whole-current discretionary allocation and review are absent from this path.
- Evidence: [crates/opencode-tool/src/plan.rs](https://github.com/vakandi/opencode-rust/blob/f42f20151f8eccefe4d2ea92f55955b7ee9e3ff1/crates/opencode-tool/src/plan.rs#L82-L147), [crates/opencode-session/src/prompt.rs](https://github.com/vakandi/opencode-rust/blob/f42f20151f8eccefe4d2ea92f55955b7ee9e3ff1/crates/opencode-session/src/prompt.rs#L766-L810), [crates/opencode-server/src/routes.rs](https://github.com/vakandi/opencode-rust/blob/f42f20151f8eccefe4d2ea92f55955b7ee9e3ff1/crates/opencode-server/src/routes.rs#L1945-L1965), [crates/opencode-cli/src/main.rs](https://github.com/vakandi/opencode-rust/blob/f42f20151f8eccefe4d2ea92f55955b7ee9e3ff1/crates/opencode-cli/src/main.rs#L1482-L1562)
- Basis: structural
- Confidence: medium
- Caveats: A custom operator process could compose the APIs.

### Absence scope

- Surfaces inspected: Session busy, cancel and drain, plan switching, permissions, and worktree management.
- Plausible first-party paths checked: Checked for a shared current workload view with reprioritization and a plan gate evaluating current resource commitments.
- Why no material first-party path remains: The installed paths act on a session, plan or prompt. No integrated commitment or resource intervention and return path is supplied.

## S3* — Complementary audit

- State: —
- Function: No supplied complementary audit of operational output with corrective return established.
- Disturbance / variety regulated: A child or producer could report completion that the workspace fails to substantiate.
- Decisive decision or feedback right: No standard independent verdict or corrective obligation is bound to the returned result.
- Decision owner: Native task caller and producer own ordinary follow-up.
- Supporting / enforcement mechanisms: Child context, read-only exploration role and session snapshots.
- Closure path: A caller consumes child text. A configured custom audit would need its own evidence binding and closure.
- Boundary reachability: The task API and role registry are shipped and general-purpose.
- Why this is / is not agent-owned: The native explore role can inspect files. A claim-relative audit path must still be supplied externally.
- Evidence: [crates/opencode-agent/src/agent.rs](https://github.com/vakandi/opencode-rust/blob/f42f20151f8eccefe4d2ea92f55955b7ee9e3ff1/crates/opencode-agent/src/agent.rs#L252-L299), [crates/opencode-tool/src/task.rs](https://github.com/vakandi/opencode-rust/blob/f42f20151f8eccefe4d2ea92f55955b7ee9e3ff1/crates/opencode-tool/src/task.rs#L36-L69), [crates/opencode-tool/src/task.rs](https://github.com/vakandi/opencode-rust/blob/f42f20151f8eccefe4d2ea92f55955b7ee9e3ff1/crates/opencode-tool/src/task.rs#L99-L149), [README.md](https://github.com/vakandi/opencode-rust/blob/f42f20151f8eccefe4d2ea92f55955b7ee9e3ff1/README.md#L208-L237)
- Basis: structural
- Confidence: medium
- Caveats: No external reviewer plugin receives ownership credit.

### Absence scope

- Surfaces inspected: Built-in roles, child result metadata, snapshot surface and plugin bridge.
- Plausible first-party paths checked: Checked for a native review role triggered with the actual produced patch and a verdict-to-control return.
- Why no material first-party path remains: The built-in role and task APIs lack audit-specific claim, evidence and correction binding.

## S4 — Outside-and-then intelligence

- State: —
- Function: No supplied prospective adaptation of operating capability established.
- Disturbance / variety regulated: Context growth, provider/tool changes and future coding needs.
- Decisive decision or feedback right: No first-party actor evaluates and adopts sustained capability options.
- Decision owner: Operator controls configuration; models plan their assigned task.
- Supporting / enforcement mechanisms: Compaction, plugins, model configuration and plan agents.
- Closure path: Compaction preserves usable working context. Plugins and models use supplied settings.
- Boundary reachability: Built-in compaction and configuration apply in ordinary operation.
- Why this is / is not agent-owned: Task planning and session persistence continue current work.
- Evidence: [crates/opencode-session/src/prompt.rs](https://github.com/vakandi/opencode-rust/blob/f42f20151f8eccefe4d2ea92f55955b7ee9e3ff1/crates/opencode-session/src/prompt.rs#L3311-L3370), [crates/opencode-agent/src/agent.rs](https://github.com/vakandi/opencode-rust/blob/f42f20151f8eccefe4d2ea92f55955b7ee9e3ff1/crates/opencode-agent/src/agent.rs#L230-L249), [README.md](https://github.com/vakandi/opencode-rust/blob/f42f20151f8eccefe4d2ea92f55955b7ee9e3ff1/README.md#L208-L236), [README.md](https://github.com/vakandi/opencode-rust/blob/f42f20151f8eccefe4d2ea92f55955b7ee9e3ff1/README.md#L260-L276)
- Basis: structural
- Confidence: medium
- Caveats: Plugins can supply additional behavior if separately installed.

### Absence scope

- Surfaces inspected: Compaction, plan/build, config and model/plugin loading.
- Plausible first-party paths checked: Checked for prospective environmental sensing linked to adoption of changed tooling or operating modes.
- Why no material first-party path remains: These are supplied mechanisms for context management and operator configuration. The reviewed engine lacks a closed prospective capability-adoption loop.

## S5 — Policy and identity

- State: —
- Function: No supplied ultimate-purpose or identity-policy adjudication established.
- Disturbance / variety regulated: Possible conflicts between enduring project purpose and runtime rules.
- Decisive decision or feedback right: Local actors can grant or constrain particular sessions and tools.
- Decision owner: Operator configures local authority and responds to permissions.
- Supporting / enforcement mechanisms: Rulesets, config precedence, hooks and session permission endpoints.
- Closure path: Settings govern later tool requests.
- Boundary reachability: Permissions and configuration are installed runtime surfaces.
- Why this is / is not agent-owned: Enforcement and scoped approvals operate under declared rules.
- Evidence: [crates/opencode-server/src/routes.rs](https://github.com/vakandi/opencode-rust/blob/f42f20151f8eccefe4d2ea92f55955b7ee9e3ff1/crates/opencode-server/src/routes.rs#L700-L720), [crates/opencode-server/src/routes.rs](https://github.com/vakandi/opencode-rust/blob/f42f20151f8eccefe4d2ea92f55955b7ee9e3ff1/crates/opencode-server/src/routes.rs#L3365-L3431), [crates/opencode-agent/src/agent.rs](https://github.com/vakandi/opencode-rust/blob/f42f20151f8eccefe4d2ea92f55955b7ee9e3ff1/crates/opencode-agent/src/agent.rs#L110-L142), [README.md](https://github.com/vakandi/opencode-rust/blob/f42f20151f8eccefe4d2ea92f55955b7ee9e3ff1/README.md#L156-L166)
- Basis: structural
- Confidence: medium
- Caveats: Institutional and upstream governance are external.

### Absence scope

- Surfaces inspected: Agent configuration, session permissions, permission requests and plugin config priority.
- Plausible first-party paths checked: Checked for ultimate-policy dispute escalation, adjudication and binding policy return.
- Why no material first-party path remains: The engine resolves configuration precedence and access requests within declared roles without a supplied ultimate-policy process.

## Recursion

Native child sessions are below the declared project-session boundary. Third-party plugin-managed teams can use the engine but their decision ownership is outside the core assessment.

## Variety and escalation

Tool results, child answers, permission denials, cancellation, plan approval and session state shape subsequent turns.

## Evidence gaps

Pinned source only. No provider-backed session or optional third-party plugin was executed.
