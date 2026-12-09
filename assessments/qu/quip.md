---
harness_id: quip
project_name: Quip
repository: https://github.com/sam0x17/quip
review_ref: cd7836bd86682e0f22f34fcb8a4f1ac69ebe5c4e
reviewed_at: 2026-12-09
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: A
autonomy_s3: A(P)
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---
# Quip

## Review boundary

- System in focus: Daemon-owned coding goal with root agent and delegated child agents.
- Purpose and identity: Local durable coding/chat execution and persistent goal completion.
- Relevant environment: User, repository/worktrees, model backend, tools and MCP.
- Standard-distribution boundary: Shipped Rust CLI, runtime, agent, store and native tools; external model execution is a dependency.
- Credited operating / distribution surfaces: Native daemon, persistent goals and coordinated agent tools, including isolated Git worktree mode.
- Adjacent first-party surfaces excluded from ownership: Development plans, CI, backend qualification and repository maintenance.
- First-party operating / deployment modes considered: Normal daemon chat/goal with optional children, default isolated worktree or research/shared child mode; explicit operator goal controls.
- Recursion level: Root goal and its direct delegated operational children; not global upstream maintenance.
- Reviewed revision: cd7836bd86682e0f22f34fcb8a4f1ac69ebe5c4e
- Observation date: 2026-12-09
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The daemon owns sessions and inference; model generations and tool results are journaled. Model-visible coordinated tools spawn, inspect, message, redirect, follow up, interrupt, wait for and integrate child agents. Native worktree operations validate exact commits and reject divergence with actionable feedback. A persistent goal controller tracks attempts, criteria revisions, retries and completion reports against native receipts and file versions. [README.md](https://github.com/sam0x17/quip/blob/cd7836bd86682e0f22f34fcb8a4f1ac69ebe5c4e/README.md); [crates/quip-agent/src/executor/coordinated.rs](https://github.com/sam0x17/quip/blob/cd7836bd86682e0f22f34fcb8a4f1ac69ebe5c4e/crates/quip-agent/src/executor/coordinated.rs); [crates/quip-runtime/src/execution/agents.rs](https://github.com/sam0x17/quip/blob/cd7836bd86682e0f22f34fcb8a4f1ac69ebe5c4e/crates/quip-runtime/src/execution/agents.rs); [crates/quip-runtime/src/execution/goals.rs](https://github.com/sam0x17/quip/blob/cd7836bd86682e0f22f34fcb8a4f1ac69ebe5c4e/crates/quip-runtime/src/execution/goals.rs).

## Operational model

Root and delegated coding workers select tool calls against their own objectives. The root can regulate delegated commitments and coordinate isolated child changes. The user can govern the root goal through explicit revisioned edit, pause, cancel and resume paths.

## S1 — Operations

- State: A
- Function: Carry out local coding/research work.
- Disturbance / variety regulated: Workspace changes, model/tool responses and task errors.
- Decisive decision or feedback right: Choose tool actions and subsequent work.
- Decision owner: Root or delegated model.
- Supporting / enforcement mechanisms: Native executor, tools, persistence and permission ceilings.
- Closure path: Model receives tool outcomes and iterates; child results return to parent.
- Boundary reachability: Normal daemon chat/goal and agent_spawn tools.
- Why this is / is not agent-owned: Model makes task decisions rather than runtime selecting all actions.
- Evidence: [crates/quip-agent/src/executor/model.rs](https://github.com/sam0x17/quip/blob/cd7836bd86682e0f22f34fcb8a4f1ac69ebe5c4e/crates/quip-agent/src/executor/model.rs); [crates/quip-agent/src/executor/coordinated.rs](https://github.com/sam0x17/quip/blob/cd7836bd86682e0f22f34fcb8a4f1ac69ebe5c4e/crates/quip-agent/src/executor/coordinated.rs); [crates/quip-runtime/src/execution/agents.rs](https://github.com/sam0x17/quip/blob/cd7836bd86682e0f22f34fcb8a4f1ac69ebe5c4e/crates/quip-runtime/src/execution/agents.rs); [README.md](https://github.com/sam0x17/quip/blob/cd7836bd86682e0f22f34fcb8a4f1ac69ebe5c4e/README.md)
- Basis: structural
- Confidence: high
- Caveats: No live model invocation.

## S2 — Coordination

- State: A
- Function: Attenuate incompatible changes by concurrently delegated coding units.
- Disturbance / variety regulated: Children may produce diverged Git histories against the same parent checkout.
- Decisive decision or feedback right: Decide isolation, integration order, and corrective follow-up after divergence.
- Decision owner: Parent model and delegated child model.
- Supporting / enforcement mechanisms: Worktree default, recorded commits, exact-branch checks, durable mailbox, git_integrate and agent_follow_up.
- Closure path: Integration returns diverged status and instruction to resolve in child worktree and retry; parent can send correction/follow-up, child resolves and returns updated result.
- Boundary reachability: Shipped model tools and native Git implementation; worktree mode.
- Why this is / is not agent-owned: Runtime detects and refuses conflict; agents decide resolution rather than deterministic merger deciding changes.
- Evidence: [crates/quip-agent/src/executor/coordinated.rs](https://github.com/sam0x17/quip/blob/cd7836bd86682e0f22f34fcb8a4f1ac69ebe5c4e/crates/quip-agent/src/executor/coordinated.rs); [crates/quip-runtime/src/execution/agents.rs](https://github.com/sam0x17/quip/blob/cd7836bd86682e0f22f34fcb8a4f1ac69ebe5c4e/crates/quip-runtime/src/execution/agents.rs); [crates/quip-runtime/src/execution/agents/workspace.rs](https://github.com/sam0x17/quip/blob/cd7836bd86682e0f22f34fcb8a4f1ac69ebe5c4e/crates/quip-runtime/src/execution/agents/workspace.rs); [crates/quip-tools/src/native/git.rs](https://github.com/sam0x17/quip/blob/cd7836bd86682e0f22f34fcb8a4f1ac69ebe5c4e/crates/quip-tools/src/native/git.rs)
- Basis: structural
- Confidence: high
- Caveats: No claim of a successful live multi-agent reconciliation; shared-workspace mode has weaker isolation.

- Distinct S1 units: Independently executing coding child sessions.
- Inter-S1 disturbance: Divergent child and parent integration histories caused by independently committed changes.
- Attenuating coordination relation: Isolate edits in worktrees, check recorded source/target, reject non-fast-forward and return explicit resolution path to parent/child.
- Feedback into subsequent S1 behaviour: Parent can redirect or follow up with child; child reconciles against current branch, reports updated commit; integration can be retried.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: Native Git explicitly detects and returns the particular cross-worker divergence, not just status or generic messaging.

## S3 — Inside-and-now control

- State: A(P)
- Function: Regulate active goal's operational commitments and child work.
- Disturbance / variety regulated: Incomplete objectives, child blockers, changing scope and available execution resources.
- Decisive decision or feedback right: Choose child objectives and permissions, follow-up, interruption, integration; parent user can revise or halt root goal.
- Decision owner: Root model in delegated work; legitimate user for explicit root-goal control.
- Supporting / enforcement mechanisms: Child list/result, agent_spawn, agent_interrupt, agent_follow_up; goal revision, queue and controller.
- Closure path: Child state/results return to root; selected redirect/interruption changes work; user edits criteria or pauses/resumes and controller applies them to subsequent attempts.
- Boundary reachability: Native coordinated tools and persistent goal commands.
- Why this is / is not agent-owned: Model chooses operational commitments; deterministic controller enforces criteria/leases; user separately exercises direct goal-level control.
- Evidence: [crates/quip-agent/src/executor/coordinated.rs](https://github.com/sam0x17/quip/blob/cd7836bd86682e0f22f34fcb8a4f1ac69ebe5c4e/crates/quip-agent/src/executor/coordinated.rs); [crates/quip-runtime/src/execution/agents.rs](https://github.com/sam0x17/quip/blob/cd7836bd86682e0f22f34fcb8a4f1ac69ebe5c4e/crates/quip-runtime/src/execution/agents.rs); [crates/quip-runtime/src/execution/goals.rs](https://github.com/sam0x17/quip/blob/cd7836bd86682e0f22f34fcb8a4f1ac69ebe5c4e/crates/quip-runtime/src/execution/goals.rs); [crates/quip-runtime/src/execution/goals/control.rs](https://github.com/sam0x17/quip/blob/cd7836bd86682e0f22f34fcb8a4f1ac69ebe5c4e/crates/quip-runtime/src/execution/goals/control.rs); [crates/quip-agent/src/goals/controller.rs](https://github.com/sam0x17/quip/blob/cd7836bd86682e0f22f34fcb8a4f1ac69ebe5c4e/crates/quip-agent/src/goals/controller.rs)
- Basis: structural
- Confidence: high
- Caveats: Scope is root goal, not daemon-wide resource management; parent mode is not merely individual tool approval.

- Whole-system current view: Root objective and criteria, direct children, states, results, unresolved dependencies and active goal status.
- Current-control decision scope: Allocate and redirect child objectives, pause workers, integrate results and revise or stop whole root goal.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Root model | Current child status or outcome | Model follow-up/interrupt/integrate changes current commitments | [crates/quip-agent/src/executor/coordinated.rs](https://github.com/sam0x17/quip/blob/cd7836bd86682e0f22f34fcb8a4f1ac69ebe5c4e/crates/quip-agent/src/executor/coordinated.rs); [crates/quip-runtime/src/execution/agents.rs](https://github.com/sam0x17/quip/blob/cd7836bd86682e0f22f34fcb8a4f1ac69ebe5c4e/crates/quip-runtime/src/execution/agents.rs) |
| Parent (`P`) | User | Root goal scope/current state | Revisioned edit, pause/cancel/resume applied by goal controller | [crates/quip-runtime/src/execution/goals/control.rs](https://github.com/sam0x17/quip/blob/cd7836bd86682e0f22f34fcb8a4f1ac69ebe5c4e/crates/quip-runtime/src/execution/goals/control.rs); [crates/quip-agent/src/goals/controller.rs](https://github.com/sam0x17/quip/blob/cd7836bd86682e0f22f34fcb8a4f1ac69ebe5c4e/crates/quip-agent/src/goals/controller.rs) |

## S3* — Complementary audit

- State: —
- Function: No independent agent audit of current-control claims established.
- Disturbance / variety regulated: Stale artifact receipts and unsupported completion claims are checked.
- Decisive decision or feedback right: No independent complementary audit judgment owner.
- Decision owner: Acting agent supplies assessment; deterministic controller checks receipts.
- Supporting / enforcement mechanisms: File-version verification, required successful check receipts, completion report evaluation.
- Closure path: Reject invalid completion and continue same goal.
- Why this is / is not agent-owned: Receipt and freshness checks are routine completion gates, not an independently owned audit of S3 claims.
- Evidence: [crates/quip-runtime/src/execution/goals/evidence.rs](https://github.com/sam0x17/quip/blob/cd7836bd86682e0f22f34fcb8a4f1ac69ebe5c4e/crates/quip-runtime/src/execution/goals/evidence.rs); [crates/quip-agent/src/goals/controller.rs](https://github.com/sam0x17/quip/blob/cd7836bd86682e0f22f34fcb8a4f1ac69ebe5c4e/crates/quip-agent/src/goals/controller.rs); [crates/quip-runtime/src/execution/goals.rs](https://github.com/sam0x17/quip/blob/cd7836bd86682e0f22f34fcb8a4f1ac69ebe5c4e/crates/quip-runtime/src/execution/goals.rs); [crates/quip-agent/src/executor/coordinated.rs](https://github.com/sam0x17/quip/blob/cd7836bd86682e0f22f34fcb8a4f1ac69ebe5c4e/crates/quip-agent/src/executor/coordinated.rs)
- Basis: structural
- Confidence: medium
- Caveats: Generic research child can be instructed to review, but no dedicated independent audit-return path established.

### Absence scope

- Surfaces inspected: Goal evidence evaluation, controller, child spawn research mode and completion instructions.
- Plausible first-party paths checked: Artifact reinspection, receipt validation, optional reviewer via generic child delegation.
- Why no material first-party path remains: Controller validates the same operational report and checks, without distinct audit judgment or function-specific audit constructor; generic child review is not sufficient.

## S4 — Outside-and-then intelligence

- State: —
- Function: No harness-level prospective capability governance established.
- Disturbance / variety regulated: Model/backend availability and context pressure are handled during execution.
- Decisive decision or feedback right: No externally oriented prospective capability decision and return path.
- Decision owner: No established S4 actor.
- Supporting / enforcement mechanisms: Context compaction, skill loading, configured backends, update checks.
- Closure path: Execution continues with selected tools/context or installed update.
- Why this is / is not agent-owned: Context compression and deterministic update installation are not prospective agent-owned adaptation.
- Evidence: [README.md](https://github.com/sam0x17/quip/blob/cd7836bd86682e0f22f34fcb8a4f1ac69ebe5c4e/README.md); [crates/quip-agent/src/executor/model.rs](https://github.com/sam0x17/quip/blob/cd7836bd86682e0f22f34fcb8a4f1ac69ebe5c4e/crates/quip-agent/src/executor/model.rs); [crates/quip-cli/src/source_update.rs](https://github.com/sam0x17/quip/blob/cd7836bd86682e0f22f34fcb8a4f1ac69ebe5c4e/crates/quip-cli/src/source_update.rs); [crates/quip-agent/src/executor/skills.rs](https://github.com/sam0x17/quip/blob/cd7836bd86682e0f22f34fcb8a4f1ac69ebe5c4e/crates/quip-agent/src/executor/skills.rs)
- Basis: structural
- Confidence: medium
- Caveats: Developer backend feasibility work is outside operating boundary.

### Absence scope

- Surfaces inspected: README/setup modes, model/context execution, skills loading, source update controls.
- Plausible first-party paths checked: Automatic source updates, skill loading, compaction, backend selection.
- Why no material first-party path remains: These execute predetermined changes or current-task selection; no prospective capability proposal, decision and return into operational control.

## S5 — Policy and identity

- State: —
- Function: No ultimate-purpose or identity-policy adjudication loop established.
- Disturbance / variety regulated: Current goal and permission constraints.
- Decisive decision or feedback right: No separate ultimate-policy decision-return path.
- Decision owner: User sets goals and permissions; no distinct policy governance closure.
- Supporting / enforcement mechanisms: Permission ceilings, system prompt settings, goal owner authorization.
- Closure path: Settings and current goal revision constrain execution.
- Why this is / is not agent-owned: Root task and permissions are current commitments or supplied constraints, not identity governance.
- Evidence: [README.md](https://github.com/sam0x17/quip/blob/cd7836bd86682e0f22f34fcb8a4f1ac69ebe5c4e/README.md); [crates/quip-runtime/src/execution/agents.rs](https://github.com/sam0x17/quip/blob/cd7836bd86682e0f22f34fcb8a4f1ac69ebe5c4e/crates/quip-runtime/src/execution/agents.rs); [crates/quip-agent/src/goals/controller.rs](https://github.com/sam0x17/quip/blob/cd7836bd86682e0f22f34fcb8a4f1ac69ebe5c4e/crates/quip-agent/src/goals/controller.rs); [crates/quip-runtime/src/execution/goals/control.rs](https://github.com/sam0x17/quip/blob/cd7836bd86682e0f22f34fcb8a4f1ac69ebe5c4e/crates/quip-runtime/src/execution/goals/control.rs)
- Basis: structural
- Confidence: high
- Caveats: No claim concerning external human governance.

### Absence scope

- Surfaces inspected: Agent spawn permission intersection, goal authorization, user settings and system context.
- Plausible first-party paths checked: Parent delegation limits, root-goal revision, system prompt and permission changes.
- Why no material first-party path remains: No first-party identity-level issue adjudication distinct from task control and returned as ultimate policy.

## Recursion

Root and child sessions can recursively delegate under configured depth and fan-out ceilings. Positive ownership claims are limited to the current goal and its operational children.

## Variety and escalation

Durable mail, waits and tool receipts return disturbances; uncertain effects block completion. Native Git divergence returns explicit corrective feedback. Parent model can redirect or pause children, and the user can revise root-goal commitments.

## Evidence gaps

Static pinned-source assessment, not live local/GPU qualification or an independent replication. S3* does not credit ordinary deterministic completion evidence validation as an independent audit actor.
