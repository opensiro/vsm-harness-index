---
harness_id: mini-coding-agent-go
project_name: Mini Coding Agent Go
repository: https://github.com/aiongo/mini-coding-agent-go
review_ref: 90cdb71e46a93e8a9a30ddf972350db3650a1609
reviewed_at: 2026-11-29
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

# Mini Coding Agent Go

## Review boundary

- System in focus: One native Go CLI coding session and the bounded read-only delegate it can start.
- Purpose and identity: Complete a requested coding or investigation task in the selected workspace.
- Relevant environment: A local filesystem, Git when available, and an Ollama-compatible endpoint.
- Standard-distribution boundary: The shipped Go command, model client, tool dispatcher, workspace context and session state.
- Credited operating / distribution surfaces: Interactive and one-shot CLI modes, approval settings, and nested read-only investigation.
- Adjacent first-party surfaces excluded from ownership: Test doubles and example transcripts. The separate Python upstream and model service supply no credited ownership.
- First-party operating / deployment modes considered: Interactive and one-shot sessions with ask, auto or never tool approval. Read-only child mode.
- Recursion level: The CLI task cell, including child investigation as a subordinate service.
- Reviewed revision: 90cdb71e46a93e8a9a30ddf972350db3650a1609
- Observation date: 2026-11-29
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Both CLI paths call the same model and tool loop. It creates a prompt from the request, a workspace snapshot, memory and recent transcript, dispatches parsed actions, and feeds observations back to the model. It saves session history locally. A delegate starts a child with its own session and bounded step count. The shared model client and workspace remain available in read-only mode. The repository supplies no persistent multi-worker scheduler.

## Operational model

The root agent owns action selection and task completion. The child carries out investigation on request and reports to its caller. The runtime enforces approvals, step ceilings and scope. In ask mode the operator decides individual risky calls.

## S1 — Operations

- State: A
- Function: Investigate or modify the user's workspace and return an answer.
- Disturbance / variety regulated: Different requests, workspace state, malformed model responses and tool errors.
- Decisive decision or feedback right: Choose the next action or final answer using current request and observed effects.
- Decision owner: The model in the root CLI session.
- Supporting / enforcement mechanisms: Prompt assembly, parser, tool dispatcher, workspace guard and persisted history.
- Closure path: The model chooses a tool. Its response or failure enters the next prompt. The model can continue, change course or return the final answer.
- Boundary reachability: One-shot and interactive paths instantiate the native session and call Ask with the bundled tools.
- Why this is / is not agent-owned: The dispatcher executes selected actions. The model chooses and revises them, including in the shipped auto mode.
- Evidence: [cli.go](https://github.com/aiongo/mini-coding-agent-go/blob/90cdb71e46a93e8a9a30ddf972350db3650a1609/cli.go#L148-L218), [mini_agent.go](https://github.com/aiongo/mini-coding-agent-go/blob/90cdb71e46a93e8a9a30ddf972350db3650a1609/mini_agent.go#L224-L341), [mini_agent.go](https://github.com/aiongo/mini-coding-agent-go/blob/90cdb71e46a93e8a9a30ddf972350db3650a1609/mini_agent.go#L541-L580), [tools.go](https://github.com/aiongo/mini-coding-agent-go/blob/90cdb71e46a93e8a9a30ddf972350db3650a1609/tools.go#L635-L658).
- Basis: structural
- Confidence: high
- Caveats: Ask mode can require user approval before mutating tools. A model-backed run was not executed.

## S2 — Coordination

- State: —
- Function: Attenuation of interference between operational units.
- Disturbance / variety regulated: Potential interference across root and delegated work.
- Decisive decision or feedback right: No evidenced inter-unit coordination loop.
- Decision owner: None evidenced at this recursion.
- Supporting / enforcement mechanisms: Synchronous child invocation, separate child session, and read-only scope.
- Closure path: Child report feeds its caller's next tool turn.
- Why this is / is not agent-owned: The root chooses delegation as a task operation. The shipped parent and child do not hold competing operational commitments that require a coordination decision.
- Evidence: [tools.go](https://github.com/aiongo/mini-coding-agent-go/blob/90cdb71e46a93e8a9a30ddf972350db3650a1609/tools.go#L398-L438), [mini_agent.go](https://github.com/aiongo/mini-coding-agent-go/blob/90cdb71e46a93e8a9a30ddf972350db3650a1609/mini_agent.go#L281-L337).
- Basis: structural
- Confidence: high
- Caveats: Nested delegation is bounded by depth.

### Absence scope

- Surfaces inspected: Native Ask loop, delegate registration, child launch and return.
- Plausible first-party paths checked: Shared workspace, nested child invocation and child report.
- Why no material first-party path remains: A call waits for the read-only child and returns one result. The code supplies no independently running peer assignments or inter-unit feedback over contention.

## S3 — Inside-and-now control

- State: —
- Function: Current control of the task cell as a whole.
- Disturbance / variety regulated: Tool risk, finite steps and delegated investigation cost.
- Decisive decision or feedback right: No separate whole-cell intervention over current commitments was established.
- Decision owner: Runtime for fixed limits, operator for an individual risky call, model for operational action selection.
- Supporting / enforcement mechanisms: Step and depth ceilings, approval policy, child budget and bounded parsing retries.
- Closure path: A denial or error becomes a tool observation. Step exhaustion ends the request.
- Why this is / is not agent-owned: The model chooses its immediate action and investigation scope. It receives no separate whole-cell resource or commitment control surface. The approval prompt presents one proposed tool call.
- Evidence: [mini_agent.go](https://github.com/aiongo/mini-coding-agent-go/blob/90cdb71e46a93e8a9a30ddf972350db3650a1609/mini_agent.go#L281-L341), [tools.go](https://github.com/aiongo/mini-coding-agent-go/blob/90cdb71e46a93e8a9a30ddf972350db3650a1609/tools.go#L398-L438), [tools.go](https://github.com/aiongo/mini-coding-agent-go/blob/90cdb71e46a93e8a9a30ddf972350db3650a1609/tools.go#L605-L658).
- Basis: structural
- Confidence: medium
- Caveats: This judgment treats a synchronous investigation as subordinate to the coding operation.

### Absence scope

- Surfaces inspected: CLI modes, session loop, delegate lifecycle and permission dispatch.
- Plausible first-party paths checked: Child step allocation, operator approval, fixed cap and cancellation.
- Why no material first-party path remains: Allocation configures one requested operation, while approval and limits enforce a local action or stop. There is no aggregate current-control view coupled to intervention.

## S3* — Complementary audit

- State: —
- Function: Independent direct check of an operational claim.
- Disturbance / variety regulated: Potential divergence between reported work and workspace evidence.
- Decisive decision or feedback right: No first-party audit-specific decision loop was identified.
- Decision owner: The root agent chooses generic work delegated for investigation.
- Supporting / enforcement mechanisms: Read-only child, separate child transcript, shared files and bounded parent-history input.
- Closure path: The child's text returns as an ordinary tool result.
- Why this is / is not agent-owned: The delegate exposes investigation by task string. The runtime supplies no claim under audit or audit-specific finding disposition.
- Evidence: [mini_agent.go](https://github.com/aiongo/mini-coding-agent-go/blob/90cdb71e46a93e8a9a30ddf972350db3650a1609/mini_agent.go#L263-L279), [tools.go](https://github.com/aiongo/mini-coding-agent-go/blob/90cdb71e46a93e8a9a30ddf972350db3650a1609/tools.go#L398-L438), [mini_agent.go](https://github.com/aiongo/mini-coding-agent-go/blob/90cdb71e46a93e8a9a30ddf972350db3650a1609/mini_agent.go#L301-L319).
- Basis: structural
- Confidence: medium
- Caveats: A user could ask the agent to commission an independent check. The shipped generic delegation path alone does not establish one.

### Absence scope

- Surfaces inspected: Tool schema, child seed context and history, tool results and final response handling.
- Plausible first-party paths checked: Read-only investigation, source reread and persisted transcript.
- Why no material first-party path remains: No shipped audit-specific route binds an operational report to direct evidence, protects the relevant independence or disposes of findings.

## S4 — Outside-and-then intelligence

- State: —
- Function: Prospective adaptation of harness capability.
- Disturbance / variety regulated: Potential shifts in future work or operating environment.
- Decisive decision or feedback right: No prospective capability adaptation loop was identified.
- Decision owner: The operator selects startup settings. The model reacts within a task.
- Supporting / enforcement mechanisms: Current repository context, rolling memory and session resume.
- Closure path: Current observations enter subsequent model prompts.
- Why this is / is not agent-owned: The context serves the active task and provides no mechanism for validating and adopting an option against prospective external change.
- Evidence: [workspace_context.go](https://github.com/aiongo/mini-coding-agent-go/blob/90cdb71e46a93e8a9a30ddf972350db3650a1609/workspace_context.go#L30-L60), [mini_agent.go](https://github.com/aiongo/mini-coding-agent-go/blob/90cdb71e46a93e8a9a30ddf972350db3650a1609/mini_agent.go#L453-L580), [cli.go](https://github.com/aiongo/mini-coding-agent-go/blob/90cdb71e46a93e8a9a30ddf972350db3650a1609/cli.go#L48-L111).
- Basis: structural
- Confidence: high
- Caveats: Project changes requested of the coding agent belong to its operational task.

### Absence scope

- Surfaces inspected: Workspace snapshot, prompt building, session persistence and startup settings.
- Plausible first-party paths checked: Task memory, environment context, resumed sessions and operator-selected model.
- Why no material first-party path remains: These surfaces restore or configure current activity. They do not connect outside-and-then judgment to adopted capability.

## S5 — Policy and identity

- State: —
- Function: Ultimate policy and identity regulation.
- Disturbance / variety regulated: Potential competing priorities or changes to the task cell's identity.
- Decisive decision or feedback right: No runtime path for governing an identity or ultimate-policy issue was identified.
- Decision owner: User selects a task and startup approval setting. Code supplies the fixed role and tool rules.
- Supporting / enforcement mechanisms: Prefix rules, CLI flags and tool approval checks.
- Closure path: Settings constrain current tool execution.
- Why this is / is not agent-owned: The model operates within the supplied identity. Startup permission selection and individual tool consent concern the immediate activity.
- Evidence: [mini_agent.go](https://github.com/aiongo/mini-coding-agent-go/blob/90cdb71e46a93e8a9a30ddf972350db3650a1609/mini_agent.go#L161-L217), [cli.go](https://github.com/aiongo/mini-coding-agent-go/blob/90cdb71e46a93e8a9a30ddf972350db3650a1609/cli.go#L74-L89), [tools.go](https://github.com/aiongo/mini-coding-agent-go/blob/90cdb71e46a93e8a9a30ddf972350db3650a1609/tools.go#L605-L653).
- Basis: structural
- Confidence: medium
- Caveats: Repository maintainers can release different code outside the running task cell.

### Absence scope

- Surfaces inspected: Startup options, prefix, dispatcher and child mode construction.
- Plausible first-party paths checked: Operator approval setting, interactive decisions, project instructions and child policy.
- Why no material first-party path remains: Each path supplies startup policy, task context or action-level enforcement without a shipped mechanism for settling an identity-level issue and returning the decision into operation.

## Recursion

The root task cell can instantiate a fresh bounded investigation cell. It shares the workspace and model client, and receives the child result synchronously.

## Variety and escalation

Parsing notices, action-denial messages and tool failures feed the model's next decision. Step limits close the request. Risky actions can reach the operator under ask approval.

## Evidence gaps

This is a source assessment. Provider-specific behavior and task performance require runtime observations.
