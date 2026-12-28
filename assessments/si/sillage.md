---
harness_id: sillage
project_name: Sillage
repository: https://github.com/MarlBurroW/sillage
review_ref: 9be520a35be61cae3e0c5bfa1573d1d6cac9f8c9
reviewed_at: 2026-12-04
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: C
autonomy_s3: P
autonomy_s3_star: C
autonomy_s4: P
autonomy_s5: —
---

# Sillage

## Review boundary

- System in focus: A Sillage project workspace with linked coding-agent sessions and the project's optional automation and worktree tools.
- Purpose and identity: Deliver project work through provider CLI sessions, collaborate on worktrees and manage project capability.
- Relevant environment: Project operator, Git worktrees and base branch, supported locally installed CLI agents, providers and optional schedulers.
- Standard-distribution boundary: Desktop or self-hosted Server with common first-party session, Git/worktree, decisions and project configuration surfaces.
- Credited operating / distribution surfaces: Native agent integration and live controls, project board/worktree management, configured automation, user decisions and end-user benchmarks/settings.
- Adjacent first-party surfaces excluded from ownership: Development fixtures and release process excluded. Vendor agent internals and GitHub governance remain dependencies outside Sillage's own ownership.
- First-party operating / deployment modes considered: Project sessions, autonomous scheduled/board cells, cross-session delegation and handoff, direct worktree evidence and built-in model comparisons.
- Recursion level: Project/workspace recursion for supervision and configured maintenance. One CLI-backed task session can be an operational cell.
- Reviewed revision: 9be520a35be61cae3e0c5bfa1573d1d6cac9f8c9
- Observation date: 2026-12-04
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Sillage starts native coding CLIs through adapters, provides a shared event journal and gives separate sessions explicit working directories and worktrees. It has first-party Git status/readback, activity view, worktree tools and project defaults. Server also provides long-lived automation and decision delivery. [README.md](https://github.com/MarlBurroW/sillage/blob/9be520a35be61cae3e0c5bfa1573d1d6cac9f8c9/README.md#L41-L61); [README.md](https://github.com/MarlBurroW/sillage/blob/9be520a35be61cae3e0c5bfa1573d1d6cac9f8c9/README.md#L81-L96); [docs/features.md](https://github.com/MarlBurroW/sillage/blob/9be520a35be61cae3e0c5bfa1573d1d6cac9f8c9/docs/features.md#L51-L88); [apps/server/src/sessions/agent-requests-launch.ts](https://github.com/MarlBurroW/sillage/blob/9be520a35be61cae3e0c5bfa1573d1d6cac9f8c9/apps/server/src/sessions/agent-requests-launch.ts#L34-L111)

## Operational model

The linked CLI agents decide task actions. The project operator can supervise live commitments, and a distinct maintenance/verification session can be composed to assess other worktrees from direct Git state. [README.md](https://github.com/MarlBurroW/sillage/blob/9be520a35be61cae3e0c5bfa1573d1d6cac9f8c9/README.md#L114-L129); [apps/server/src/sessions/session-manager.ts](https://github.com/MarlBurroW/sillage/blob/9be520a35be61cae3e0c5bfa1573d1d6cac9f8c9/apps/server/src/sessions/session-manager.ts#L554-L596); [apps/server/src/sessions/agent-requests-worktrees.ts](https://github.com/MarlBurroW/sillage/blob/9be520a35be61cae3e0c5bfa1573d1d6cac9f8c9/apps/server/src/sessions/agent-requests-worktrees.ts#L98-L145); [apps/server/src/sessions/agent-requests-worktrees.ts](https://github.com/MarlBurroW/sillage/blob/9be520a35be61cae3e0c5bfa1573d1d6cac9f8c9/apps/server/src/sessions/agent-requests-worktrees.ts#L151-L205)

## S1 — Operations

- State: A
- Function: Carry out project tasks through a native linked coding agent.
- Disturbance / variety regulated: Task uncertainty, workspace changes and command feedback.
- Decisive decision or feedback right: Choose workspace and tool actions and continue from observations.
- Decision owner: Active CLI-backed agent in a Sillage-managed session.
- Supporting / enforcement mechanisms: Sillage adapter, workspace and approval plumbing, transcript and worktree binding.
- Closure path: The requested session starts with the task and working location. Native model/tool results flow through the adapter into the continuing session and Sillage's journal.
- Boundary reachability: Desktop and Server have supported provider adapters and documented sign-in. Delegated task sessions are also a first-party path.
- Why this is / is not agent-owned: Removing the agent leaves event and workspace transport without an actor that chooses the operational work.
- Evidence: [README.md](https://github.com/MarlBurroW/sillage/blob/9be520a35be61cae3e0c5bfa1573d1d6cac9f8c9/README.md#L41-L61); [docs/features.md](https://github.com/MarlBurroW/sillage/blob/9be520a35be61cae3e0c5bfa1573d1d6cac9f8c9/docs/features.md#L51-L68); [apps/server/src/agents/registry.ts](https://github.com/MarlBurroW/sillage/blob/9be520a35be61cae3e0c5bfa1573d1d6cac9f8c9/apps/server/src/agents/registry.ts#L39-L66); [apps/server/src/sessions/agent-requests-launch.ts](https://github.com/MarlBurroW/sillage/blob/9be520a35be61cae3e0c5bfa1573d1d6cac9f8c9/apps/server/src/sessions/agent-requests-launch.ts#L34-L111)
- Basis: structural
- Confidence: medium
- Caveats: The autonomous owner is the participating agent. Sillage owns the adapter and session infrastructure.

## S2 — Coordination

- State: C
- Function: Compose coordination between implementation and worktree maintenance agents over a shared workspace.
- Disturbance / variety regulated: One unit wants to remove a worktree while a distinct coding unit still uses its directory.
- Decisive decision or feedback right: Select whether to wait, defer, or request interruption from fresh shared worktree/session evidence.
- Decision owner: Composed maintenance agent, with a binding refusal when another session is active.
- Supporting / enforcement mechanisms: Live worktree-to-session mapping, busy-session gate and first-party session wait/interrupt and cleanup paths.
- Closure path: The gate refuses the destructive operation, names running or awaiting-input sessions and directs the caller to wait or interrupt. The composed maintenance unit returns after updated observations and decides whether cleanup can proceed.
- Boundary reachability: Agent worktree tools and distinct launched sessions are supported at project scope. The configuration must give maintenance a separate task and eligible tools.
- Why this is / is not agent-owned: The guard enforces occupancy. A composed maintenance actor must own the choice to defer or resume; no default coordinator is installed for all worktrees.
- Evidence: [apps/server/src/sessions/agent-requests-worktrees.ts](https://github.com/MarlBurroW/sillage/blob/9be520a35be61cae3e0c5bfa1573d1d6cac9f8c9/apps/server/src/sessions/agent-requests-worktrees.ts#L98-L145); [apps/server/src/sessions/agent-requests-worktrees.ts](https://github.com/MarlBurroW/sillage/blob/9be520a35be61cae3e0c5bfa1573d1d6cac9f8c9/apps/server/src/sessions/agent-requests-worktrees.ts#L151-L205); [apps/server/src/sessions/agent-requests-launch.ts](https://github.com/MarlBurroW/sillage/blob/9be520a35be61cae3e0c5bfa1573d1d6cac9f8c9/apps/server/src/sessions/agent-requests-launch.ts#L34-L111); [docs/features.md](https://github.com/MarlBurroW/sillage/blob/9be520a35be61cae3e0c5bfa1573d1d6cac9f8c9/docs/features.md#L105-L126)
- Basis: structural
- Confidence: medium
- Caveats: Claim is scoped to an enabled worktree-maintenance composition, not all concurrent task edits.
- Distinct S1 units: One coding session delivering work in a named tree and a different task session performing project worktree maintenance.
- Inter-S1 disturbance: Removing the directory would break the live coding session's current workspace and destroy or displace its working state.
- Attenuating coordination relation: Fresh project state maps the tree to live sessions, and the cleanup tool refuses while another active session inhabits it.
- Feedback into subsequent S1 behaviour: The maintenance caller receives the named occupancy/refusal, waits or changes its plan, then rechecks fresh state before resuming maintenance.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The gate singles out the conflicting destructive operation against a live unit's workspace and returns the condition needed to resume only when the conflict subsides.

## S3 — Inside-and-now control

- State: P
- Function: Control current project commitments across active managed sessions.
- Disturbance / variety regulated: Concurrent work can be blocked, drifting, too costly or in need of reprioritization.
- Decisive decision or feedback right: Choose which current session to steer, stop or continue after inspecting its current work.
- Decision owner: Project operator using the workbench.
- Supporting / enforcement mechanisms: Activity wall, live journal, turn diffs, worktree status, budget visibility, and steer and stop requests.
- Closure path: The selected message is delivered to the active CLI turn, or an interruption changes the session's active status and subsequent actions. Decisions on unattended work can resume the same session through persisted delivery.
- Boundary reachability: Activity, turn details and control actions are part of installed Desktop/Server. Server decision delivery is available for configured sources.
- Why this is / is not agent-owned: Human discretion selects the intervention across sessions. Adapter cancellation and the decision service transmit it.
- Evidence: [docs/features.md](https://github.com/MarlBurroW/sillage/blob/9be520a35be61cae3e0c5bfa1573d1d6cac9f8c9/docs/features.md#L51-L88); [README.md](https://github.com/MarlBurroW/sillage/blob/9be520a35be61cae3e0c5bfa1573d1d6cac9f8c9/README.md#L81-L96); [apps/server/src/sessions/session-manager.ts](https://github.com/MarlBurroW/sillage/blob/9be520a35be61cae3e0c5bfa1573d1d6cac9f8c9/apps/server/src/sessions/session-manager.ts#L554-L596); [apps/server/src/decisions/service.ts](https://github.com/MarlBurroW/sillage/blob/9be520a35be61cae3e0c5bfa1573d1d6cac9f8c9/apps/server/src/decisions/service.ts#L327-L359)
- Basis: structural
- Confidence: medium
- Caveats: The parent need not supervise every call. Project-local supervision is distinct from provider and release governance.
- Whole-system current view: Project sessions and cross-session active/waiting state, worktrees, actual turn records and changed files.
- Current-control decision scope: Current work across managed project sessions, including targeted interruption, continuation and steering.

## S3* — Complementary audit

- State: C
- Function: Compose independent verification of delivery before relying on another session's completion.
- Disturbance / variety regulated: A producer can report merged work while commits or files remain outside the base.
- Decisive decision or feedback right: Interpret fresh delivery evidence and decide whether to retain a worktree for correction or permit its retirement.
- Decision owner: A separately tasked maintenance/verification agent with project-scoped worktree tools.
- Supporting / enforcement mechanisms: First-party content-based Git assessment, exact-head/target check, session lookup and guarded cleanup.
- Closure path: The verifier reads actual worktree/base evidence and can report or retain unresolved work. A separate cleanup call rechecks the evidence and refuses unmerged work under its ordinary path.
- Boundary reachability: A distinct worktree verifier can be composed through managed sessions and the specific worktree assessment and cleanup tools.
- Why this is / is not agent-owned: Git computes facts independently from the producer. A distinct verifying actor and a task requiring a returned delivery finding must be composed.
- Evidence: [apps/server/src/sessions/agent-requests-launch.ts](https://github.com/MarlBurroW/sillage/blob/9be520a35be61cae3e0c5bfa1573d1d6cac9f8c9/apps/server/src/sessions/agent-requests-launch.ts#L34-L111); [apps/server/src/sessions/agent-requests-worktrees.ts](https://github.com/MarlBurroW/sillage/blob/9be520a35be61cae3e0c5bfa1573d1d6cac9f8c9/apps/server/src/sessions/agent-requests-worktrees.ts#L98-L145); [apps/server/src/worktrees/status-service.ts](https://github.com/MarlBurroW/sillage/blob/9be520a35be61cae3e0c5bfa1573d1d6cac9f8c9/apps/server/src/worktrees/status-service.ts#L216-L265); [apps/server/src/sessions/agent-requests-worktrees.ts](https://github.com/MarlBurroW/sillage/blob/9be520a35be61cae3e0c5bfa1573d1d6cac9f8c9/apps/server/src/sessions/agent-requests-worktrees.ts#L151-L205); [apps/server/src/worktrees/assess.ts](https://github.com/MarlBurroW/sillage/blob/9be520a35be61cae3e0c5bfa1573d1d6cac9f8c9/apps/server/src/worktrees/assess.ts#L1-L13)
- Basis: structural
- Confidence: medium
- Caveats: This covers delivery and residual-work claims. No claim of independent functional correctness or automatic review of every implementation.
- Claim being audited: A producing session's linked worktree has delivered all its branch/worktree changes into the intended base.
- Ordinary reporting path: Producer conversation, session/card status and reported PR result.
- Complementary access path: Fresh Git comparison of base and actual worktree content, uncommitted leftovers and exact head/target PR linkage.
- Independence boundary: A separately tasked Sillage session can inspect another worktree through fresh Git-derived facts rather than adopting the producer's transcript verdict.
- Who acts on findings: The verification/maintenance agent reports incomplete delivery or retains the tree, and only takes the normal retirement action after verification.

## S4 — Outside-and-then intelligence

- State: P
- Function: Evaluate externally available model/CLI variants for future project work and adopt a selected configuration.
- Disturbance / variety regulated: New externally released models and different cost, time and pass-rate profiles.
- Decisive decision or feedback right: Choose which evaluated variant becomes a project default for upcoming work.
- Decision owner: Project operator with authority to select and save the future agent configuration.
- Supporting / enforcement mechanisms: Matched-input benchmark variants, optional verifier script and operator rating, comparison view and persisted project presets.
- Closure path: Operator compares results, then saves the selected model/effort in project defaults. Subsequent project drafts instantiate the stored configuration.
- Boundary reachability: End-user benchmark and project settings are both supported distribution features. A new model can be evaluated against the earlier lineup on the same input.
- Why this is / is not agent-owned: The benchmark computes observations, and runtime defaults take effect in subsequent work. The comparative judgment and transfer to the project default are human-owned.
- Evidence: [docs/features.md](https://github.com/MarlBurroW/sillage/blob/9be520a35be61cae3e0c5bfa1573d1d6cac9f8c9/docs/features.md#L266-L294); [apps/server/src/benchmarks/runner.ts](https://github.com/MarlBurroW/sillage/blob/9be520a35be61cae3e0c5bfa1573d1d6cac9f8c9/apps/server/src/benchmarks/runner.ts#L943-L976); [apps/web/src/routes/ProjectPage.tsx](https://github.com/MarlBurroW/sillage/blob/9be520a35be61cae3e0c5bfa1573d1d6cac9f8c9/apps/web/src/routes/ProjectPage.tsx#L300-L318); [apps/server/src/http/routes/projects.ts](https://github.com/MarlBurroW/sillage/blob/9be520a35be61cae3e0c5bfa1573d1d6cac9f8c9/apps/server/src/http/routes/projects.ts#L334-L349); [apps/web/src/routes/DraftConversationPage.tsx](https://github.com/MarlBurroW/sillage/blob/9be520a35be61cae3e0c5bfa1573d1d6cac9f8c9/apps/web/src/routes/DraftConversationPage.tsx#L205-L226); [apps/web/src/lib/card-launch.ts](https://github.com/MarlBurroW/sillage/blob/9be520a35be61cae3e0c5bfa1573d1d6cac9f8c9/apps/web/src/lib/card-launch.ts#L26-L39)
- Basis: structural
- Confidence: medium
- Caveats: The operator performs the return through first-party settings. The benchmark does not infer a winner or automatically change the project.
- External distinction: A new provider model, CLI or available effort setting differs from what the project currently runs.
- Future / prospective distinction: Expected reliability and cost on future tasks, estimated via stable repeated inputs and checks.
- Adaptation option generated: A concrete alternative provider/model or effort configuration measured on the same input as current alternatives.
- Path back into current capability / S3: The owner selects the evaluated option as a project preset. New project drafts then start with that saved configuration.

## S5 — Policy and identity

- State: —
- Function: No supplied adjudication of ultimate policy or identity established at this workspace boundary.
- Disturbance / variety regulated: Potential disputes about the workspace's enduring purpose or operating mandate.
- Decisive decision or feedback right: No shipped path evidenced from an identity/policy dispute to an authoritative binding resolution across sessions.
- Decision owner: No evidenced S5 owner in scope.
- Supporting / enforcement mechanisms: Shared instructions, project tool configuration and durable human decisions for unattended tasks.
- Closure path: An answer reaches the requesting session. Project instructions can be edited separately and supplied into future contexts.
- Boundary reachability: The shipped decision route is scoped to an enabled task or board source and returns a message.
- Why this is / is not agent-owned: The user sets policies externally. A generic question and a permissions/configuration surface do not by themselves establish adjudication of an ultimate policy dispute.
- Evidence: [README.md](https://github.com/MarlBurroW/sillage/blob/9be520a35be61cae3e0c5bfa1573d1d6cac9f8c9/README.md#L147-L168); [apps/server/src/decisions/service.ts](https://github.com/MarlBurroW/sillage/blob/9be520a35be61cae3e0c5bfa1573d1d6cac9f8c9/apps/server/src/decisions/service.ts#L88-L148); [apps/server/src/decisions/service.ts](https://github.com/MarlBurroW/sillage/blob/9be520a35be61cae3e0c5bfa1573d1d6cac9f8c9/apps/server/src/decisions/service.ts#L327-L359); [apps/server/src/sessions/runner-context.ts](https://github.com/MarlBurroW/sillage/blob/9be520a35be61cae3e0c5bfa1573d1d6cac9f8c9/apps/server/src/sessions/runner-context.ts#L252-L282)
- Basis: structural
- Confidence: medium
- Caveats: A project can define its own governance convention; this assessment uses shipped application behavior.

### Absence scope

- Surfaces inspected: Decision-source checks and return, shared workspace instructions and project tool settings.
- Plausible first-party paths checked: Autonomous task question, user-approved future choices and shared rule settings.
- Why no material first-party path remains: The resulting decision message is task-scoped. No first-party mechanism links a matter of ultimate policy to a decision binding future project operation.

## Recursion

Managed CLI sessions can work independently. This assessment credits optional project-scoped coordination and complementary verification only when distinct operating and maintenance roles are composed.

## Variety and escalation

A waiting task or permission appears in Activity. Eligible unattended sources can request durable operator decisions that are returned to the originating conversation. Operators can directly steer or interrupt live work.

## Evidence gaps

Static source inspection only. No signed-in CLI, comparative benchmark or remote workbench was executed. The audit claim is about delivery status and retained changes, not implementation quality.
