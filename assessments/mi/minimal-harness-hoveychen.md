---
harness_id: minimal-harness-hoveychen
project_name: Minimal Harness (hoveychen)
repository: https://github.com/hoveychen/minimal-harness
review_ref: 675245600a70c1bf9eca846dad4087d8bb652d15
reviewed_at: 2026-12-15
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: —
autonomy_s3: ?
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---
# Minimal Harness (hoveychen)

## Review boundary

- System in focus: A selected first-party minimal-harness executable deployment, including its native child agents where supported.
- Purpose and identity: Headless model-directed coding with compatible request formats.
- Relevant environment: User, workspace, model provider, host application and external MCP servers.
- Standard-distribution boundary: Four alternative native Rust executables, common core, supported exec/stdio/MCP modes; not the upstream original agents or external host organization.
- Credited operating / distribution surfaces: DSH and agy child loops, native model tool loops, goal/plan state and session protocols.
- Adjacent first-party surfaces excluded from ownership: Upstream request captures, mock parity tests and build/CI machinery as development evidence only.
- First-party operating / deployment modes considered: DSH, Codex, agy and Gemini executables; DSH/Codex/agy stdio and MCP; child delegation in DSH/agy, direct human goal/plan mode in DSH.
- Recursion level: One selected deployment and its child tree, not all alternative executables as one organization.
- Reviewed revision: 675245600a70c1bf9eca846dad4087d8bb652d15
- Observation date: 2026-12-15
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The repository supplies four headless executables reproducing compatible upstream request forms, not upstream organizational ownership. DSH and agy implement native asynchronous child agents and settlement messaging; Codex uses code-mode tools and Gemini supplies a simpler exec mode. DSH adds goal rounds, plan review and skill discovery. The documented MCP/stdio entrypoints allow external hosts to call a native executable; the host's own control is outside the credited boundary. [README.md](https://github.com/hoveychen/minimal-harness/blob/675245600a70c1bf9eca846dad4087d8bb652d15/README.md#L3-L32); [README.md](https://github.com/hoveychen/minimal-harness/blob/675245600a70c1bf9eca846dad4087d8bb652d15/README.md#L109-L153); [crates/mh-harness-dsh/src/agent.rs](https://github.com/hoveychen/minimal-harness/blob/675245600a70c1bf9eca846dad4087d8bb652d15/crates/mh-harness-dsh/src/agent.rs#L398-L490); [crates/mh-harness-agy/src/sub.rs](https://github.com/hoveychen/minimal-harness/blob/675245600a70c1bf9eca846dad4087d8bb652d15/crates/mh-harness-agy/src/sub.rs#L232-L265); [crates/mh-harness-dsh/src/goal.rs](https://github.com/hoveychen/minimal-harness/blob/675245600a70c1bf9eca846dad4087d8bb652d15/crates/mh-harness-dsh/src/goal.rs#L1-L9).

## Operational model

A selected model directs tool use and iterates on results. DSH/agy can launch distinct child loops and receive their outputs. Goal state, child depth/cap, plan reviews and cancellation constrain a run. Native delegation is not automatically independent organizational metasystem ownership.

## S1 — Operations

- State: A
- Function: Model-directed coding with filesystem/shell tool feedback.
- Disturbance / variety regulated: Task objectives and actual workspace results.
- Decisive decision or feedback right: Choose actions, read results and continue or finish.
- Decision owner: Native model actor.
- Supporting / enforcement mechanisms: Agent loops, provider, tools, history and cancellation.
- Closure path: DSH model calls execute and tool output enters history; children have native agent turns too.
- Boundary reachability: Documented exec mode, plus stdio/MCP for supported executables; the DSH implementation alone establishes reachability.
- Why this is / is not agent-owned: Model chooses actions; runtime executes and bounds them.
- Evidence: [README.md](https://github.com/hoveychen/minimal-harness/blob/675245600a70c1bf9eca846dad4087d8bb652d15/README.md#L19-L32); [crates/mh-harness-dsh/src/agent.rs](https://github.com/hoveychen/minimal-harness/blob/675245600a70c1bf9eca846dad4087d8bb652d15/crates/mh-harness-dsh/src/agent.rs#L398-L426); [crates/mh-harness-dsh/src/agent.rs](https://github.com/hoveychen/minimal-harness/blob/675245600a70c1bf9eca846dad4087d8bb652d15/crates/mh-harness-dsh/src/agent.rs#L470-L495); [crates/mh-harness-agy/src/sub.rs](https://github.com/hoveychen/minimal-harness/blob/675245600a70c1bf9eca846dad4087d8bb652d15/crates/mh-harness-agy/src/sub.rs#L173-L205)
- Basis: structural
- Confidence: high
- Caveats: No live provider run; four executables are alternative modes, not a simultaneous four-unit organization.

## S2 — Coordination

- State: —
- Function: Delegation and messages across child agents without a supplied specific cross-S1 interference regulation decision.
- Disturbance / variety regulated: Potential shared workspace conflict and competing execution.
- Decisive decision or feedback right: No qualifying decision returning coordinated commitments to distinct units.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Parent/child messaging, completion notification, tool barriers, depth and child limits.
- Closure path: Child output returns to parent; messages can wake child, but no supplied interference-specific mutual coordination.
- Why this is / is not agent-owned: Generic delegation and same-agent call ordering do not establish S2.
- Evidence: [crates/mh-harness-dsh/src/subagent.rs](https://github.com/hoveychen/minimal-harness/blob/675245600a70c1bf9eca846dad4087d8bb652d15/crates/mh-harness-dsh/src/subagent.rs#L280-L350); [crates/mh-harness-dsh/src/subagent.rs](https://github.com/hoveychen/minimal-harness/blob/675245600a70c1bf9eca846dad4087d8bb652d15/crates/mh-harness-dsh/src/subagent.rs#L145-L193); [crates/mh-harness-dsh/src/agent.rs](https://github.com/hoveychen/minimal-harness/blob/675245600a70c1bf9eca846dad4087d8bb652d15/crates/mh-harness-dsh/src/agent.rs#L493-L566); [crates/mh-harness-agy/src/sub.rs](https://github.com/hoveychen/minimal-harness/blob/675245600a70c1bf9eca846dad4087d8bb652d15/crates/mh-harness-agy/src/sub.rs#L232-L265)
- Basis: structural
- Confidence: high
- Caveats: Children can share a workspace; no evidenced durable shared commitment or conflict-resolution protocol.

### Absence scope

- Surfaces inspected: DSH and agy subagent creation, messages, completion, concurrency-safe tool pool and workspace selection.
- Plausible first-party paths checked: Shared working directory, child capacity, task ordering and parent messaging.
- Why no material first-party path remains: They provide local integrity and delegation; no supplied cross-unit conflict decision/return.

## S3 — Inside-and-now control

- State: ?
- Function: Potential root supervision of live child operations; system-level decision scope unresolved.
- Disturbance / variety regulated: Running child commitments, caps and failed or completed work.
- Decisive decision or feedback right: Choose child interruption, further delegation and root goal completion; potential whole-tree regulation.
- Decision owner: Root model can list and interrupt descendants; human sets task goals; whole-system control scope not established.
- Supporting / enforcement mechanisms: Child status, interrupt/kill, goal rounds and plan review.
- Closure path: Child settlement enters parent inbox; interrupt changes execution; root goal completion ends a run.
- Why this is / is not agent-owned: The command rights are real, but task decomposition and local goal oversight do not alone establish whole-system current-control function.
- Evidence: [crates/mh-harness-dsh/src/subagent.rs](https://github.com/hoveychen/minimal-harness/blob/675245600a70c1bf9eca846dad4087d8bb652d15/crates/mh-harness-dsh/src/subagent.rs#L386-L412); [crates/mh-harness-dsh/src/subagent.rs](https://github.com/hoveychen/minimal-harness/blob/675245600a70c1bf9eca846dad4087d8bb652d15/crates/mh-harness-dsh/src/subagent.rs#L145-L193); [crates/mh-harness-dsh/src/goal.rs](https://github.com/hoveychen/minimal-harness/blob/675245600a70c1bf9eca846dad4087d8bb652d15/crates/mh-harness-dsh/src/goal.rs#L1-L9); [crates/mh-harness-agy/src/sub.rs](https://github.com/hoveychen/minimal-harness/blob/675245600a70c1bf9eca846dad4087d8bb652d15/crates/mh-harness-agy/src/sub.rs#L300-L339); [crates/mh-harness-dsh/src/plan.rs](https://github.com/hoveychen/minimal-harness/blob/675245600a70c1bf9eca846dad4087d8bb652d15/crates/mh-harness-dsh/src/plan.rs#L118-L161)
- Basis: unknown
- Confidence: medium
- Caveats: Concrete candidate control path; unresolved distinction between root task supervision and system-level resource/commitment arbitration.

## S3* — Complementary audit

- State: —
- Function: No supplied complementary operational audit loop.
- Disturbance / variety regulated: Task completion claims and model/tool errors.
- Decisive decision or feedback right: No independent audit finding returned to current control.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Goal verification instruction, child output, human task-plan review and mock tests.
- Closure path: Root checks its own task; plan review concerns proposed work rather than complementary audit of operational output.
- Why this is / is not agent-owned: Generic child review is not an independently specified audit function.
- Evidence: [crates/mh-harness-dsh/src/goal.rs](https://github.com/hoveychen/minimal-harness/blob/675245600a70c1bf9eca846dad4087d8bb652d15/crates/mh-harness-dsh/src/goal.rs#L68-L84); [crates/mh-harness-dsh/src/subagent.rs](https://github.com/hoveychen/minimal-harness/blob/675245600a70c1bf9eca846dad4087d8bb652d15/crates/mh-harness-dsh/src/subagent.rs#L196-L220); [crates/mh-harness-dsh/src/plan.rs](https://github.com/hoveychen/minimal-harness/blob/675245600a70c1bf9eca846dad4087d8bb652d15/crates/mh-harness-dsh/src/plan.rs#L118-L161); [README.md](https://github.com/hoveychen/minimal-harness/blob/675245600a70c1bf9eca846dad4087d8bb652d15/README.md#L13-L15)
- Basis: structural
- Confidence: high
- Caveats: Mock parity tests are development surfaces, not runtime audit.

### Absence scope

- Surfaces inspected: Goal completion prompt, child settlement, plan approval and upstream parity tests.
- Plausible first-party paths checked: Task verification, delegated review, approval and test evidence.
- Why no material first-party path remains: Task-level reporting and development tests do not supply complementary audit/control return.

## S4 — Outside-and-then intelligence

- State: —
- Function: No supplied future-oriented organizational adaptation function.
- Disturbance / variety regulated: Changing task context, skills catalog and helper needs.
- Decisive decision or feedback right: No prospective capability adaptation decision from external environmental distinction.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Skill rescan, context compaction, agy subagent type definition and provider selection.
- Closure path: Skills and new child types become available in task execution, without an evidenced S4 environmental assessment/decision return.
- Why this is / is not agent-owned: Runtime task composition is not future-system adaptation.
- Evidence: [crates/mh-harness-dsh/src/skill.rs](https://github.com/hoveychen/minimal-harness/blob/675245600a70c1bf9eca846dad4087d8bb652d15/crates/mh-harness-dsh/src/skill.rs#L1-L14); [crates/mh-harness-agy/src/sub.rs](https://github.com/hoveychen/minimal-harness/blob/675245600a70c1bf9eca846dad4087d8bb652d15/crates/mh-harness-agy/src/sub.rs#L288-L298); [crates/mh-harness-dsh/src/agent.rs](https://github.com/hoveychen/minimal-harness/blob/675245600a70c1bf9eca846dad4087d8bb652d15/crates/mh-harness-dsh/src/agent.rs#L398-L418); [README.md](https://github.com/hoveychen/minimal-harness/blob/675245600a70c1bf9eca846dad4087d8bb652d15/README.md#L29-L36)
- Basis: structural
- Confidence: high
- Caveats: Agent can define a helper, but no supplied prospective organizational loop.

### Absence scope

- Surfaces inspected: Skill discovery, child type definition, model/provider settings and context compaction.
- Plausible first-party paths checked: Dynamic tool/skill projection and task helper creation.
- Why no material first-party path remains: These change local task capabilities, not an evidenced future-oriented organizational adaptation decision and S3 return.

## S5 — Policy and identity

- State: —
- Function: No supplied identity or ultimate-policy decision loop.
- Disturbance / variety regulated: Task goals, plan constraints and role definitions.
- Decisive decision or feedback right: No ultimate-policy decision; human goal changes are task-scoped.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Direct-human goal authorization, plan-review gate and configuration.
- Closure path: Approved plan changes next task step; edited goal changes current task objective.
- Why this is / is not agent-owned: Human authority over task goals is not a demonstrated identity-level governance loop.
- Evidence: [crates/mh-harness-dsh/src/goal.rs](https://github.com/hoveychen/minimal-harness/blob/675245600a70c1bf9eca846dad4087d8bb652d15/crates/mh-harness-dsh/src/goal.rs#L251-L303); [crates/mh-harness-dsh/src/plan.rs](https://github.com/hoveychen/minimal-harness/blob/675245600a70c1bf9eca846dad4087d8bb652d15/crates/mh-harness-dsh/src/plan.rs#L118-L161); [crates/mh-harness-agy/src/sub.rs](https://github.com/hoveychen/minimal-harness/blob/675245600a70c1bf9eca846dad4087d8bb652d15/crates/mh-harness-agy/src/sub.rs#L288-L298); [README.md](https://github.com/hoveychen/minimal-harness/blob/675245600a70c1bf9eca846dad4087d8bb652d15/README.md#L109-L115)
- Basis: structural
- Confidence: high
- Caveats: Full-access operation is a deployment constraint, not an S5 decision-return loop.

### Absence scope

- Surfaces inspected: Goal authorization, plan review, helper definitions and documented deployment permissions.
- Plausible first-party paths checked: Human editing of goals, plan approval and role selection.
- Why no material first-party path remains: Task-level authority and configuration, not supplied ultimate-policy matter and closure.

## Recursion

DSH and agy children run distinct native turns; parent/child relation does not credit external host ownership. Alternative executables are separate selectable modes.

## Variety and escalation

Tool feedback, child settlements, interruption, capacity limits, goal blocked/complete states and human plan review manage local task disturbances. No separate algedonic organizational loop established.

## Evidence gaps

S3 remains unknown: root model has concrete child-list/interrupt controls and goal oversight, but evidence does not establish a function-specific whole-system current-control commitment arbitration beyond a run. No live provider execution or independent audit; upstream parity claims are not independently validated here. No ownership imported from upstream implementations.
