---
harness_id: hrn-lunateque
project_name: hrn (lunateque)
repository: https://github.com/lunateque/hrn
review_ref: 1b2044d009641dd08b9bf320fa4ee5ad6080c0ad
reviewed_at: 2026-11-28
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: A
autonomy_s3: P
autonomy_s3_star: C
autonomy_s4: —
autonomy_s5: —
---

# hrn (lunateque)

## Review boundary

- System in focus: One hrn root coding session and the child operating agents in its active work tree.
- Purpose and identity: Perform coding jobs with scoped children, session persistence and user-operable control of the live agent tree.
- Relevant environment: Local Git workspace, selected inference providers, terminal or protocol front ends and optional host relay.
- Standard-distribution boundary: The shipped Rust CLI, hrn-harness runtime, registered default-feature tools and the root-scoped child registry.
- Credited operating / distribution surfaces: AgentRuntime, task, wait, agent address scheme, worktree isolation, built-in profiles, advisor, TUI Agent Hub and relevant operator settings.
- Adjacent first-party surfaces excluded from ownership: Repository CI, dev fixtures, the upstream oh-my-pi implementation, external provider internals and unattached user tooling.
- First-party operating / deployment modes considered: Interactive TUI and headless execution, with default modules and the supplied optional worktree and review modes. Relay extends the front-end boundary.
- Recursion level: Root session with nested, independently executing task sessions.
- Reviewed revision: 1b2044d009641dd08b9bf320fa4ee5ad6080c0ad
- Observation date: 2026-11-28
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The CLI wires provider routing, session storage, tools, worktree isolation and the task registry into AgentRuntime. Each turn streams model responses and records tool outcomes in a session DAG. The task tool runs child sessions synchronously or in the background. Child results, including retained patch evidence when enabled, return through the task report or inbox.

## Operational model

The root and any editable task children make distinct workspace decisions. The root can scope several assignments, observe settlement and send follow-up instructions. The interactive operator can see current work across the same tree and intervene through the Agent Hub.

## S1 — Operations

- State: A
- Function: Model-directed source investigation and coding by root and child sessions.
- Disturbance / variety regulated: Open-ended work, live filesystem changes, tool outcomes and inference interruptions.
- Decisive decision or feedback right: Select tools and edits, react to observations, and settle the assigned task.
- Decision owner: Each active model within its shipped session and task scope.
- Supporting / enforcement mechanisms: LLM router, registered tools, session DAG and permission layer.
- Closure path: Tool results append to the DAG and enter further inference; child results can settle to the parent task report or inbox.
- Boundary reachability: The CLI assembles AgentRuntime and registers native tools including task and wait.
- Why this is / is not agent-owned: The runnable package closes model selection of actions and access to results in both root and child sessions.
- Evidence: [crates/bins/harness/src/wiring.rs](https://github.com/lunateque/hrn/blob/1b2044d009641dd08b9bf320fa4ee5ad6080c0ad/crates/bins/harness/src/wiring.rs#L372-L411), [crates/harness/src/turn.rs](https://github.com/lunateque/hrn/blob/1b2044d009641dd08b9bf320fa4ee5ad6080c0ad/crates/harness/src/turn.rs#L400-L485), [crates/harness/src/subagent.rs](https://github.com/lunateque/hrn/blob/1b2044d009641dd08b9bf320fa4ee5ad6080c0ad/crates/harness/src/subagent.rs#L520-L566)
- Basis: structural
- Confidence: high
- Caveats: Scopes, tool permissions and external provider availability constrain the local loop.

## S2 — Coordination

- State: A
- Function: Conflict attenuation between active agents changing the same repository.
- Disturbance / variety regulated: Parallel child patches can contend for overlapping paths or fail to apply after a root edit.
- Decisive decision or feedback right: Choose how to partition and revise child work and send affected agents a revised scope when changes conflict.
- Decision owner: The root operating agent, using the elected child task scope and subsequent steer.
- Supporting / enforcement mechanisms: Worktree isolation separates writes, checks scope and retains unapplied patches. Registry and inbox deliver child outcomes.
- Closure path: Scope or apply failures appear in the child outcome. Root can steer a later turn or revive a settled worker with corrected scope or integration instructions.
- Boundary reachability: The default CLI wires the isolator and exposes task plus its native agent communication path.
- Why this is / is not agent-owned: No additional coordination actor or tool construction is necessary for the root model to separate work and revise assignments from conflict feedback.
- Evidence: [crates/bins/harness/src/wiring.rs](https://github.com/lunateque/hrn/blob/1b2044d009641dd08b9bf320fa4ee5ad6080c0ad/crates/bins/harness/src/wiring.rs#L372-L411), [crates/bins/harness/src/task_isolation.rs](https://github.com/lunateque/hrn/blob/1b2044d009641dd08b9bf320fa4ee5ad6080c0ad/crates/bins/harness/src/task_isolation.rs#L81-L145), [crates/harness/prompts/tools/task.md](https://github.com/lunateque/hrn/blob/1b2044d009641dd08b9bf320fa4ee5ad6080c0ad/crates/harness/prompts/tools/task.md#L1-L3), [crates/harness/src/agents.rs](https://github.com/lunateque/hrn/blob/1b2044d009641dd08b9bf320fa4ee5ad6080c0ad/crates/harness/src/agents.rs#L3288-L3329), [crates/harness/src/turn.rs](https://github.com/lunateque/hrn/blob/1b2044d009641dd08b9bf320fa4ee5ad6080c0ad/crates/harness/src/turn.rs#L154-L177)
- Basis: structural
- Confidence: medium
- Caveats: This mode requires choosing worktree isolation and exercising the conflict path. Enforcement itself is deterministic.
- Distinct S1 units: Root workspace agent and editable child task agents with separate model turns.
- Inter-S1 disturbance: Concurrent edits over a shared Git base can overlap when child changes return to the root workspace.
- Attenuating coordination relation: The root scopes child work, the isolator returns a structured settlement or retained patch and notes, and the root can narrow or redirect subsequent work.
- Feedback into subsequent S1 behaviour: A root steer enters the affected agent's next step or revives the worker on revised instructions.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The observed return path concerns contention over shared edit effects and supports re-partition, not simply delivery of unrelated subtasks.

## S3 — Inside-and-now control

- State: P
- Function: Current supervision and intervention over the committed work of a running agent tree.
- Disturbance / variety regulated: A live child may become blocked, outlive priority changes or need its assignment cancelled or redirected.
- Decisive decision or feedback right: From the current tree view, select a live commitment to steer, revive or terminate.
- Decision owner: The authorized session operator using Agent Hub.
- Supporting / enforcement mechanisms: Runtime registry, root-scoped activity and status projection, steer injection, and child kill and revival paths.
- Closure path: An intervention queues a child steer, revives a settled assignment or cancels an active child, changing the subsequent commitments in the same tree.
- Boundary reachability: The standard TUI attaches the Agent Hub to the active root session and its descendant registry.
- Why this is / is not agent-owned: The human operator is a separate supervisory owner with live cross-agent visibility. Root model task tools and goal controls support execution and delegation; the review credits the evidenced whole-tree supervisory mode.
- Evidence: [crates/bins/harness/src/chat/hub.rs](https://github.com/lunateque/hrn/blob/1b2044d009641dd08b9bf320fa4ee5ad6080c0ad/crates/bins/harness/src/chat/hub.rs#L113-L176), [crates/bins/harness/src/chat/hub.rs](https://github.com/lunateque/hrn/blob/1b2044d009641dd08b9bf320fa4ee5ad6080c0ad/crates/bins/harness/src/chat/hub.rs#L278-L289), [crates/bins/harness/src/chat/hub.rs](https://github.com/lunateque/hrn/blob/1b2044d009641dd08b9bf320fa4ee5ad6080c0ad/crates/bins/harness/src/chat/hub.rs#L358-L404), [crates/harness/src/turn.rs](https://github.com/lunateque/hrn/blob/1b2044d009641dd08b9bf320fa4ee5ad6080c0ad/crates/harness/src/turn.rs#L154-L177), [crates/harness/src/turn/goal_steps.rs](https://github.com/lunateque/hrn/blob/1b2044d009641dd08b9bf320fa4ee5ad6080c0ad/crates/harness/src/turn/goal_steps.rs#L48-L110)
- Basis: structural
- Confidence: medium
- Caveats: The credited parent is the local session operator, not a remote view-only collaborator.
- Whole-system current view: Agent Hub builds status and activity for the root session and its descendant records, including task and model state.
- Current-control decision scope: Against that live tree, the legitimate operator chooses which existing commitment is interrupted, redirected or revived and the native host applies it.

## S3* — Complementary audit

- State: C
- Function: Complementary inspection of produced code or diffs by a separately instructed reviewing actor.
- Disturbance / variety regulated: A child or the root can report success despite a correctness defect in the actual patch.
- Decisive decision or feedback right: Decide and report file-referenced findings from read-only inspection. A caller composes when those findings are required and how they drive corrective work.
- Decision owner: The named reviewer model judges evidence. The caller or supervisory loop must compose the correction decision and its closure.
- Supporting / enforcement mechanisms: Built-in read-only reviewer and security-reviewer profiles plus isolated task sessions and result delivery.
- Closure path: A direct reviewer result returns through the task mechanism. A caller must bind findings to a correction or acceptance policy.
- Boundary reachability: The shipped task tool can launch the built-in reviewer with a fresh session and the read-only tool view.
- Why this is / is not agent-owned: The direct-access actor and result primitive are audit-specific. The passive post-turn advisor instead consumes the ordinary transcript digest and has no direct tools. The shipped reviewer does not mandate independent corrective closure.
- Evidence: [crates/harness/src/profiles.rs](https://github.com/lunateque/hrn/blob/1b2044d009641dd08b9bf320fa4ee5ad6080c0ad/crates/harness/src/profiles.rs#L112-L129), [crates/harness/src/subagent.rs](https://github.com/lunateque/hrn/blob/1b2044d009641dd08b9bf320fa4ee5ad6080c0ad/crates/harness/src/subagent.rs#L128-L165), [crates/harness/src/subagent.rs](https://github.com/lunateque/hrn/blob/1b2044d009641dd08b9bf320fa4ee5ad6080c0ad/crates/harness/src/subagent.rs#L520-L566), [crates/harness/prompts/tools/task.md](https://github.com/lunateque/hrn/blob/1b2044d009641dd08b9bf320fa4ee5ad6080c0ad/crates/harness/prompts/tools/task.md#L1-L3), [crates/harness/src/advisor.rs](https://github.com/lunateque/hrn/blob/1b2044d009641dd08b9bf320fa4ee5ad6080c0ad/crates/harness/src/advisor.rs#L102-L138)
- Basis: structural
- Confidence: medium
- Caveats: Caller-supplied review scope must expose the target artifact rather than just a summary.
- Claim being audited: The reported correctness or completion of a workspace change.
- Ordinary reporting path: Root transcript and child task settlement summaries.
- Complementary access path: Separate reviewer session may inspect actual code or diff with read-only tools.
- Independence boundary: A separately launched read-only reviewer starts with caller-specified scope and does not share the producer's working transcript or write role.
- Who acts on findings: The caller or a composed controller uses the returned review to request changes or decide acceptance.

## S4 — Outside-and-then intelligence

- State: —
- Function: Prospective adjustment of the session's operating repertoire.
- Disturbance / variety regulated: Model and provider availability, capacity and context limits vary.
- Decisive decision or feedback right: Operator can remap a role or change a preset. Startup discovery populates supported model catalogs.
- Decision owner: Operator owns direct selection; configured clients perform discovery and fallback.
- Supporting / enforcement mechanisms: Role Hub, provider catalog discovery, fallback logic and runtime rebuild.
- Closure path: A selected role or catalog is reflected in later model requests.
- Boundary reachability: Role assignment and provider discovery are wired into the standard CLI.
- Why this is / is not agent-owned: The surfaces supply catalog discovery and operator choices. There is no evidenced prospective capability evaluation and authorized return that ties a future environmental distinction to the new capability.
- Evidence: [crates/bins/harness/src/wiring.rs](https://github.com/lunateque/hrn/blob/1b2044d009641dd08b9bf320fa4ee5ad6080c0ad/crates/bins/harness/src/wiring.rs#L220-L236), [crates/bins/harness/src/chat/roles.rs](https://github.com/lunateque/hrn/blob/1b2044d009641dd08b9bf320fa4ee5ad6080c0ad/crates/bins/harness/src/chat/roles.rs#L96-L129), [crates/harness/src/turn.rs](https://github.com/lunateque/hrn/blob/1b2044d009641dd08b9bf320fa4ee5ad6080c0ad/crates/harness/src/turn.rs#L400-L449)
- Basis: structural
- Confidence: medium
- Caveats: Catalog changes and task-local promotion are operational inputs.

### Absence scope

- Surfaces inspected: Provider catalog discovery and fallback, presets, model roles, goal limits and the runtime rebuild.
- Plausible first-party paths checked: Checked external signal to prospective option generation, judgment and return into capability under native autonomous or parent mode.
- Why no material first-party path remains: Discovery imports available models, while role assignment directly writes an operator choice. Neither closes the prospective adaptation relation.

## S5 — Policy and identity

- State: —
- Function: Ultimate identity and policy resolution for the active operating system.
- Disturbance / variety regulated: Project and operator settings can differ over effective permissions and defaults.
- Decisive decision or feedback right: The operator supplies configuration. Precedence and no-loosen rules settle the effective values mechanically.
- Decision owner: Operator owns local configuration and the runtime enforces precedence.
- Supporting / enforcement mechanisms: Layer sanitation, protected keys, settings bridge and live config reload.
- Closure path: Accepted settings become effective in subsequent tool and inference requests.
- Boundary reachability: The CLI supports layered runtime config and an operator settings path.
- Why this is / is not agent-owned: A policy surface and hierarchy are visible. The reviewed runtime applies existing settings and offers no identity-level issue, escalation and binding return to the active recursion.
- Evidence: [crates/bins/harness/src/config_layers_policy.rs](https://github.com/lunateque/hrn/blob/1b2044d009641dd08b9bf320fa4ee5ad6080c0ad/crates/bins/harness/src/config_layers_policy.rs#L45-L120), [crates/bins/harness/src/config_watch.rs](https://github.com/lunateque/hrn/blob/1b2044d009641dd08b9bf320fa4ee5ad6080c0ad/crates/bins/harness/src/config_watch.rs#L138-L215), [crates/bins/harness/src/chat/roles.rs](https://github.com/lunateque/hrn/blob/1b2044d009641dd08b9bf320fa4ee5ad6080c0ad/crates/bins/harness/src/chat/roles.rs#L98-L124)
- Basis: structural
- Confidence: medium
- Caveats: Maintainer contribution authority concerns the repository, outside the one installed session tree.

### Absence scope

- Surfaces inspected: Layered security policy, operator settings, run approvals and session steering.
- Plausible first-party paths checked: Checked whether a legitimate parent resolves policy or identity conflicts through an explicit return path.
- Why no material first-party path remains: Layer priority and live reload apply settings already chosen. Current agent intervention and individual approvals do not supply identity adjudication.

## Recursion

Children have their own session, model steps and task scope. The root session and descendant tree together are the assessed recursion. External relay clients observe or submit host-authorized controls.

## Variety and escalation

Worktree isolation, path grants, events and cancellation reduce interference and propagate exceptions. TUI supervision can change live descendant commitments.

## Evidence gaps

Based on pinned static source. No LLM, optional relay, real worktree task or provider run was executed.
