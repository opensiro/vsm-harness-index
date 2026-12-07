---
harness_id: wippen
project_name: Wippen
repository: https://github.com/Sumire-no-kai/Wippen
review_ref: f6c3dbf21e995c44227e5fea8168416648a4a7a0
reviewed_at: 2026-12-07
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: C
autonomy_s3: —
autonomy_s3_star: —
autonomy_s4: P
autonomy_s5: —
---

# Wippen

## Review boundary

- System in focus: One installed Wippen terminal coding harness with a root session and its managed descendant tree.
- Purpose and identity: Model-driven local coding with replayable tool activity and operator-controlled permissions.
- Relevant environment: Workspace files, model/provider availability, command execution and local operator.
- Standard-distribution boundary: Python CLI/REPL, provider adapters, native tools, child execution, policy, context and log persistence, provider settings.
- Credited operating / distribution surfaces: One-shot and interactive model/tool loops, shared child tree, operator rules and provider settings.
- Adjacent first-party surfaces excluded from ownership: prototype, bench, experiments, development research and CI/tests (tests corroborate source, do not supply runtime owners); external providers and custom MCP/skills.
- First-party operating / deployment modes considered: Interactive and one-shot runs, approved writes, read/write child sessions, provider selection, resume.
- Recursion level: One local coding session tree.
- Reviewed revision: f6c3dbf21e995c44227e5fea8168416648a4a7a0
- Observation date: 2026-12-07
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The CLI instantiates a provider-backed model and native registry. Child sessions have separate model conversations, restricted workspace tools and linked logs; a common ChildTree controls capacity and writes. The REPL manages rules, security history and provider settings. Development evaluation is adjacent. [wippen/cli.py](https://github.com/Sumire-no-kai/Wippen/blob/f6c3dbf21e995c44227e5fea8168416648a4a7a0/wippen/cli.py#L547-L592), [wippen/cli.py](https://github.com/Sumire-no-kai/Wippen/blob/f6c3dbf21e995c44227e5fea8168416648a4a7a0/wippen/cli.py#L738-L746), [wippen/cli.py](https://github.com/Sumire-no-kai/Wippen/blob/f6c3dbf21e995c44227e5fea8168416648a4a7a0/wippen/cli.py#L887-L914), [wippen/core/loop.py](https://github.com/Sumire-no-kai/Wippen/blob/f6c3dbf21e995c44227e5fea8168416648a4a7a0/wippen/core/loop.py#L430-L493), [wippen/repl/features.py](https://github.com/Sumire-no-kai/Wippen/blob/f6c3dbf21e995c44227e5fea8168416648a4a7a0/wippen/repl/features.py#L44-L98), [README.md](https://github.com/Sumire-no-kai/Wippen/blob/f6c3dbf21e995c44227e5fea8168416648a4a7a0/README.md#L26-L30)

## Operational model

Root and child models perform distinct coding/investigation tasks against workspace evidence. Policy, budgets and shared leases limit their execution. Operator supplies permissions and selects provider/model settings. Child results return to the parent as tool output. [wippen/tools/subagents.py](https://github.com/Sumire-no-kai/Wippen/blob/f6c3dbf21e995c44227e5fea8168416648a4a7a0/wippen/tools/subagents.py#L156-L175), [wippen/tools/subagents.py](https://github.com/Sumire-no-kai/Wippen/blob/f6c3dbf21e995c44227e5fea8168416648a4a7a0/wippen/tools/subagents.py#L266-L298), [wippen/tools/child_limits.py](https://github.com/Sumire-no-kai/Wippen/blob/f6c3dbf21e995c44227e5fea8168416648a4a7a0/wippen/tools/child_limits.py#L13-L48), [README.md](https://github.com/Sumire-no-kai/Wippen/blob/f6c3dbf21e995c44227e5fea8168416648a4a7a0/README.md#L65-L82)

## S1 — Operations

- State: A
- Function: Perform a coding task using model-selected reads, edits, commands and child tasks.
- Disturbance / variety regulated: Changing workspace evidence, tool errors and task requirements.
- Decisive decision or feedback right: Choose the next substantive task action and decide when to return a result.
- Decision owner: Configured model session.
- Supporting / enforcement mechanisms: CLI, provider adapters, ToolRegistry, permissions, event log and batch executor.
- Closure path: Tool messages, including failures, are appended to the conversation and sent back to the model until it ends or a limit stops execution.
- Boundary reachability: Shipped one-shot and interactive entry points instantiate the native model loop and registry; --yes can preauthorize eligible writes.
- Why this is / is not agent-owned: The model chooses task actions; the runtime executes and constrains them.
- Evidence: [wippen/cli.py](https://github.com/Sumire-no-kai/Wippen/blob/f6c3dbf21e995c44227e5fea8168416648a4a7a0/wippen/cli.py#L887-L914), [wippen/core/loop.py](https://github.com/Sumire-no-kai/Wippen/blob/f6c3dbf21e995c44227e5fea8168416648a4a7a0/wippen/core/loop.py#L430-L493), [README.md](https://github.com/Sumire-no-kai/Wippen/blob/f6c3dbf21e995c44227e5fea8168416648a4a7a0/README.md#L136-L149), [README.md](https://github.com/Sumire-no-kai/Wippen/blob/f6c3dbf21e995c44227e5fea8168416648a4a7a0/README.md#L244-L247)
- Basis: structural
- Confidence: high
- Caveats: No live provider run performed; operator retains permission decisions.



## S2 — Coordination

- State: C
- Function: Prevent simultaneous workspace writes and descendant slot deadlock across concurrently active model units.
- Disturbance / variety regulated: Write-capable parent/child sessions can contend for shared files and descendants can exhaust the same capacity.
- Decisive decision or feedback right: Apply a specific shared writer exclusion and return the conflict to the affected model unit; it can choose when and how to retry.
- Decision owner: Fixed first-party coordination relation with local agent retry; no dedicated agent-owned whole-tree coordination discretion established.
- Supporting / enforcement mechanisms: Shared ChildTree, WorkspaceWrite wrappers, nonblocking semaphore and lock, tool error conversion.
- Closure path: The denied writer receives an actionable error through its model loop; released leases permit a later retry.
- Boundary reachability: CLI shares one tree with parent and nested child registries, and the built-in writes are wrapped by that tree.
- Why this is / is not agent-owned: The relation is expressly inter-unit conflict attenuation; its admission rule is deterministic rather than an agent-owned coordination decision.
- Evidence: [wippen/tools/child_limits.py](https://github.com/Sumire-no-kai/Wippen/blob/f6c3dbf21e995c44227e5fea8168416648a4a7a0/wippen/tools/child_limits.py#L13-L48), [wippen/tools/child_limits.py](https://github.com/Sumire-no-kai/Wippen/blob/f6c3dbf21e995c44227e5fea8168416648a4a7a0/wippen/tools/child_limits.py#L51-L74), [wippen/tools/builtins.py](https://github.com/Sumire-no-kai/Wippen/blob/f6c3dbf21e995c44227e5fea8168416648a4a7a0/wippen/tools/builtins.py#L131-L149), [wippen/cli.py](https://github.com/Sumire-no-kai/Wippen/blob/f6c3dbf21e995c44227e5fea8168416648a4a7a0/wippen/cli.py#L547-L592), [wippen/core/tool_registry.py](https://github.com/Sumire-no-kai/Wippen/blob/f6c3dbf21e995c44227e5fea8168416648a4a7a0/wippen/core/tool_registry.py#L403-L414), [tests/test_child_execution.py](https://github.com/Sumire-no-kai/Wippen/blob/f6c3dbf21e995c44227e5fea8168416648a4a7a0/tests/test_child_execution.py#L27-L35)
- Basis: structural
- Confidence: medium
- Caveats: Scope is the shared tree and wrapped operations, not unrelated processes or all semantic edit conflicts.

- Distinct S1 units: Main coding session and separately instantiated child sessions with their own tasks, conversations and workspace tools.
- Inter-S1 disturbance: Competing writes to the shared workspace and nested agent capacity contention.
- Attenuating coordination relation: Shared writer lease and descendant semaphore return a conflict instead of permitting overlapping writes or waiting on an occupied descendant slot.
- Feedback into subsequent S1 behaviour: ToolError becomes an error ToolResult; the model can retry after the incumbent finishes.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The gate specifically tests competing live units' occupancy of shared resources.

## S3 — Inside-and-now control

- State: —
- Function: Whole-tree discretionary current regulation not established.
- Disturbance / variety regulated: Competition for current commitments and shared budgets.
- Decisive decision or feedback right: No distinct whole-system current-control decision path found.
- Decision owner: Not established; task decomposition and fixed limits are not whole-system regulation.
- Supporting / enforcement mechanisms: Child budget reservation, cost cap, cancellation, todos and permission prompts.
- Closure path: Fixed constraints close at individual calls; no distinct whole-system control return demonstrated.
- Why this is / is not agent-owned: Budget arithmetic and child admission occur without an agent S3 owner. Ordinary operator permissions do not establish parent S3.
- Evidence: [wippen/tools/subagents.py](https://github.com/Sumire-no-kai/Wippen/blob/f6c3dbf21e995c44227e5fea8168416648a4a7a0/wippen/tools/subagents.py#L121-L154), [wippen/core/loop.py](https://github.com/Sumire-no-kai/Wippen/blob/f6c3dbf21e995c44227e5fea8168416648a4a7a0/wippen/core/loop.py#L163-L176), [wippen/core/loop.py](https://github.com/Sumire-no-kai/Wippen/blob/f6c3dbf21e995c44227e5fea8168416648a4a7a0/wippen/core/loop.py#L449-L481), [wippen/repl/features.py](https://github.com/Sumire-no-kai/Wippen/blob/f6c3dbf21e995c44227e5fea8168416648a4a7a0/wippen/repl/features.py#L44-L82), [README.md](https://github.com/Sumire-no-kai/Wippen/blob/f6c3dbf21e995c44227e5fea8168416648a4a7a0/README.md#L236-L250)
- Basis: structural
- Confidence: medium
- Caveats: Bounded to the shipped coding tree.

### Absence scope

- Surfaces inspected: CLI/session, child budget and cost path, tree limits, todo and REPL controls.
- Plausible first-party paths checked: Shared budgets, child admission, local cancellation and parent task choices, operator permissions and status.
- Why no material first-party path remains: Fixed limits and local S1 controls do not establish a whole-tree view with discretionary regulation of current commitments.

## S3* — Complementary audit

- State: —
- Function: No first-party independent audit judgment and feedback path established.
- Disturbance / variety regulated: A coding session might report successful work incorrectly.
- Decisive decision or feedback right: No audit-specific decision or feedback path supplied.
- Decision owner: Not established.
- Supporting / enforcement mechanisms: Event log, security history viewer, generic child tasks and development benchmarks.
- Closure path: No independent audit finding return is prescribed.
- Why this is / is not agent-owned: Security history displays ordinary logged decisions; generic child execution does not supply an audit-specific independence/closure arrangement.
- Evidence: [wippen/repl/audit.py](https://github.com/Sumire-no-kai/Wippen/blob/f6c3dbf21e995c44227e5fea8168416648a4a7a0/wippen/repl/audit.py#L27-L98), [wippen/repl/audit.py](https://github.com/Sumire-no-kai/Wippen/blob/f6c3dbf21e995c44227e5fea8168416648a4a7a0/wippen/repl/audit.py#L101-L119), [wippen/repl/features.py](https://github.com/Sumire-no-kai/Wippen/blob/f6c3dbf21e995c44227e5fea8168416648a4a7a0/wippen/repl/features.py#L82-L98), [wippen/tools/subagents.py](https://github.com/Sumire-no-kai/Wippen/blob/f6c3dbf21e995c44227e5fea8168416648a4a7a0/wippen/tools/subagents.py#L156-L175), [wippen/tools/subagents.py](https://github.com/Sumire-no-kai/Wippen/blob/f6c3dbf21e995c44227e5fea8168416648a4a7a0/wippen/tools/subagents.py#L266-L298), [README.md](https://github.com/Sumire-no-kai/Wippen/blob/f6c3dbf21e995c44227e5fea8168416648a4a7a0/README.md#L172-L180)
- Basis: structural
- Confidence: medium
- Caveats: A developer could ask a child to review; that is not a shipped audit-specific path.

### Absence scope

- Surfaces inspected: Security log projection, /audit, child execution, custom commands, README and evaluation plan.
- Plausible first-party paths checked: Dedicated audit role, independent access beyond logged outcomes, review-triggered correction, replay/benchmark integration into runtime.
- Why no material first-party path remains: Viewer projects the same reporting logs; child tasks are generic; benchmark/evaluation surfaces are adjacent, without a shipped independent audit owner and return.

## S4 — Outside-and-then intelligence

- State: P
- Function: Select future model capability for the installed coding harness from provider-verified available model options.
- Disturbance / variety regulated: Provider model availability and known context capabilities vary.
- Decisive decision or feedback right: Decide which eligible model becomes the new default and whether to start a new conversation with it.
- Decision owner: Local human operator acting as parent of the installation.
- Supporting / enforcement mechanisms: Provider model query, eligible model filtering and recommendation, selection dialog and relaunch.
- Closure path: Selected settings can be persisted and the REPL exits into a new conversation using that model.
- Boundary reachability: Interactive /settings invokes the shipped edit-settings dialog and returns the selected configuration to CLI relaunch.
- Why this is / is not agent-owned: The operator chooses the prospective capability change; fixed recommendation/filter does not establish autonomous ownership.
- Evidence: [README.md](https://github.com/Sumire-no-kai/Wippen/blob/f6c3dbf21e995c44227e5fea8168416648a4a7a0/README.md#L65-L82), [wippen/repl/provider_dialog.py](https://github.com/Sumire-no-kai/Wippen/blob/f6c3dbf21e995c44227e5fea8168416648a4a7a0/wippen/repl/provider_dialog.py#L188-L276), [wippen/cli.py](https://github.com/Sumire-no-kai/Wippen/blob/f6c3dbf21e995c44227e5fea8168416648a4a7a0/wippen/cli.py#L758-L770), [wippen/cli.py](https://github.com/Sumire-no-kai/Wippen/blob/f6c3dbf21e995c44227e5fea8168416648a4a7a0/wippen/cli.py#L835-L841)
- Basis: structural
- Confidence: medium
- Caveats: Narrow model-choice adaptation only; no autonomous evaluation-driven improvement claimed.

- External distinction: Provider response identifies accessible models and filters those without known context limits.
- Future / prospective distinction: Model choice and default affect later coding conversations rather than selecting a tool for the current task.
- Adaptation option generated: Eligible models including a recommended option, with the choice to persist the default and open a new chat.
- Path back into current capability / S3: Operator saves selection and chooses New chat; CLI returns a relaunch with selected provider and model.

## S5 — Policy and identity

- State: —
- Function: Runtime ultimate-policy closure not established.
- Disturbance / variety regulated: Potential identity-level conflict between operational constraints and future capability.
- Decisive decision or feedback right: No identity-level matter/decision path identified.
- Decision owner: Not established; user supplies standing rules and permissions.
- Supporting / enforcement mechanisms: System prompt, policy restrictions, /rules listing and update, per-tool approval and inherited child rules.
- Closure path: Rules return to model context and enforcement, not a distinct ultimate-policy issue resolution loop.
- Why this is / is not agent-owned: Human rule editing and static purpose do not by themselves establish identity-level closure.
- Evidence: [wippen/repl/rules_commands.py](https://github.com/Sumire-no-kai/Wippen/blob/f6c3dbf21e995c44227e5fea8168416648a4a7a0/wippen/repl/rules_commands.py#L19-L46), [wippen/repl/rules_commands.py](https://github.com/Sumire-no-kai/Wippen/blob/f6c3dbf21e995c44227e5fea8168416648a4a7a0/wippen/repl/rules_commands.py#L77-L88), [wippen/repl/rules_commands.py](https://github.com/Sumire-no-kai/Wippen/blob/f6c3dbf21e995c44227e5fea8168416648a4a7a0/wippen/repl/rules_commands.py#L126-L158), [wippen/cli.py](https://github.com/Sumire-no-kai/Wippen/blob/f6c3dbf21e995c44227e5fea8168416648a4a7a0/wippen/cli.py#L442-L446), [wippen/cli.py](https://github.com/Sumire-no-kai/Wippen/blob/f6c3dbf21e995c44227e5fea8168416648a4a7a0/wippen/cli.py#L551-L567), [README.md](https://github.com/Sumire-no-kai/Wippen/blob/f6c3dbf21e995c44227e5fea8168416648a4a7a0/README.md#L172-L180)
- Basis: structural
- Confidence: medium
- Caveats: User rules materially constrain later runs; no claimed absence of human authority outside this boundary.

### Absence scope

- Surfaces inspected: Rule state and update path, CLI policy and inherited rules, security audit and operator settings.
- Plausible first-party paths checked: Identity-level escalation to legitimate parent, policy conflict adjudication, agent-owned ultimate purpose revision.
- Why no material first-party path remains: Rules and permissions apply operator-chosen instructions/restrictions, not a function-specific path identifying and resolving ultimate-policy issues.

## Recursion

Nested child sessions are operational units, not evidence of full recursive viable systems.

## Variety and escalation

Model-directed tool choice absorbs task-local variety. Workspace leases, policy, context compaction, budgets and cancellation constrain execution; approval prompts and tool errors return exceptional conditions to the operator/model. No separate algedonic organizational channel established.

## Evidence gaps

Static pinned source review only; no live provider run, external benchmark, independent semantic review, or deployment maturity claim. S2 is scoped to the shared tree; S4 is narrowly operator model selection. No generic extension credited.
