---
harness_id: everpeace
project_name: Everpeace
repository: https://github.com/VinceTree/Everpeace
review_ref: 2102c096a6f86d2d02688376b94fd4999a60f1b0
reviewed_at: 2026-11-29
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: A
autonomy_s3: A(P)
autonomy_s3_star: A
autonomy_s4: A(P)
autonomy_s5: P
---

# Everpeace

## Review boundary

- System in focus: One Everpeace workspace coding operation, its optional native team, and the durable context that informs subsequent tasks in that workspace.
- Purpose and identity: Deliver user-authorized code changes under a persistent goal, project policy and host verification.
- Relevant environment: Local project and workspace owner, selected inference provider, installed runtime and project checks.
- Standard-distribution boundary: Shipped terminal CLI, exec and SDK host, optional Team mode, Goal and verification runtimes, and installed learned-memory subsystem.
- Credited operating / distribution surfaces: Native root and member loops, team receipts and isolation, owner inputs, actual workspace and verification evidence, and scoped learned memory.
- Adjacent first-party surfaces excluded from ownership: Upstream client components, provider internals, offline benchmark roles and project release governance.
- First-party operating / deployment modes considered: Single-agent terminal/exec/SDK, opt-in Team, and enabled local learned-memory capture and review.
- Recursion level: Workspace coding cell and its nested task agents, with the workspace user as parent.
- Reviewed revision: 2102c096a6f86d2d02688376b94fd4999a60f1b0
- Observation date: 2026-11-29
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Everpeace runs a ReAct-style coding loop in one root session. Model requests receive a current workspace and permission snapshot. Tools return observations to the loop. The coding runner acquires host verification before settling completion intent. Optional team members have role-bound sessions, isolated edits and integration receipts. Persistent Goals, sessions and learned memory survive individual turns.

## Operational model

The root model decides what to inspect, change and verify. Worker agents execute separately assigned scopes in their workspaces. The root can delegate a read-only reviewer to independently test substantive claims. Host code checks paths, permissions, and completion evidence. Users can change the governing permission envelope and direct changes in current objectives.

## S1 — Operations

- State: A
- Function: Complete an authorized coding task in the selected workspace.
- Disturbance / variety regulated: Different project structure, tool feedback, check failures and user guidance.
- Decisive decision or feedback right: Select implementation, verification and follow-up actions until the task reaches a supported outcome.
- Decision owner: Root coding agent and, for scoped delegations, the assigned coding worker.
- Supporting / enforcement mechanisms: Native tool loop, project snapshot, command/check execution, session history and Goal workflow.
- Closure path: Results and failures change the next model decision. Host verification determines whether model completion intent can settle.
- Why this is / is not agent-owned: The operational choices are made in the model/tool loop. Deterministic host checks enforce what can count as verified.
- Boundary reachability: The shipped production runtime supplies the coding agent in terminal, exec and SDK, with native member execution when Team is enabled.
- Evidence: [README.md](https://github.com/VinceTree/Everpeace/blob/2102c096a6f86d2d02688376b94fd4999a60f1b0/README.md#L17-L21), [src/agent/agent-loop.ts](https://github.com/VinceTree/Everpeace/blob/2102c096a6f86d2d02688376b94fd4999a60f1b0/src/agent/agent-loop.ts#L207-L255), [src/workflow/task-runner.ts](https://github.com/VinceTree/Everpeace/blob/2102c096a6f86d2d02688376b94fd4999a60f1b0/src/workflow/task-runner.ts#L173-L215), [src/runtime/production.ts](https://github.com/VinceTree/Everpeace/blob/2102c096a6f86d2d02688376b94fd4999a60f1b0/src/runtime/production.ts#L295-L322).
- Basis: structural
- Confidence: high
- Caveats: Some effects require user approval under the selected permission profile.

## S2 — Coordination

- State: A
- Function: Keep independently scoped worker commitments from interfering with each other.
- Disturbance / variety regulated: Overlapping paths, unmet dependencies and intervening root or user edits.
- Decisive decision or feedback right: Choose disjoint worker assignments and dependencies, then deliberately resolve, re-scope or discard competing deliveries.
- Decision owner: The root coding agent in Team mode.
- Supporting / enforcement mechanisms: Per-worker workspaces, overlap and dependency scheduling, version checks, serial integration and receipts.
- Closure path: Current worker results and conflict returns feed the root. It can order independent work differently, ask for revisions, cancel or integrate.
- Why this is / is not agent-owned: The model defines scopes/dependencies and decides what to do when evidence conflicts. The runtime enforces isolation and integration preconditions.
- Boundary reachability: The production Team option exposes typed member and integration tools to the root model.
- Distinct S1 units: Separate coding workers owning assigned file scopes, alongside the root coding agent.
- Inter-S1 disturbance: A partial delivery, changed prerequisite or overlapping modification can invalidate another worker's task or the root workspace.
- Attenuating coordination relation: Assign scopes and dependencies, admit disjoint work, and resolve conflicts before integrating a result.
- Feedback into subsequent S1 behaviour: Member states, receipts and version conflicts change integration decisions and subsequent worker assignments.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: Coordination explicitly regulates file contention and invalid dependency evidence across operational units.
- Evidence: [docs/architecture/TEAMS.md](https://github.com/VinceTree/Everpeace/blob/2102c096a6f86d2d02688376b94fd4999a60f1b0/docs/architecture/TEAMS.md#L7-L25), [src/team/tools.ts](https://github.com/VinceTree/Everpeace/blob/2102c096a6f86d2d02688376b94fd4999a60f1b0/src/team/tools.ts#L3-L10), [src/team/runtime.ts](https://github.com/VinceTree/Everpeace/blob/2102c096a6f86d2d02688376b94fd4999a60f1b0/src/team/runtime.ts#L193-L225), [src/team/runtime.ts](https://github.com/VinceTree/Everpeace/blob/2102c096a6f86d2d02688376b94fd4999a60f1b0/src/team/runtime.ts#L239-L300).
- Basis: structural
- Confidence: high
- Caveats: Only the opt-in Team mode establishes this path.

## S3 — Inside-and-now control

- State: A(P)
- Function: Maintain current task-level commitments and acceptance across root and delegated work.
- Disturbance / variety regulated: Stalled, obsolete, conflicting or incompletely verified commitments and changed goals.
- Decisive decision or feedback right: Allocate and cancel team commitments, choose eligible integration, control continuation, or return changed priorities to the user-governed mode.
- Decision owner: Root agent within the task mandate. The workspace user can pause or redirect the whole active task.
- Supporting / enforcement mechanisms: Team-wide status and retained evidence, persisted Goal, cancellation, stale-integration guards and host verification.
- Closure path: Root interventions update member commitments and trigger verification. New user guidance invalidates prior work and affects subsequent root and team decisions.
- Why this is / is not agent-owned: The root uses the shared view to choose concrete current actions. The user can overrule the current objective or pause the active Goal.
- Boundary reachability: The same production root exposing Goal state and verification also owns the Team tools. Interactive user guidance returns through the live turn.
- Whole-system current view: Original Goal, workspace/check evidence and observed state of all member assignments, including blocked or stale integrations.
- Current-control decision scope: Assign, steer, cancel, integrate, withhold completion or resume under changed user direction.
- Evidence: [src/team/runtime.ts](https://github.com/VinceTree/Everpeace/blob/2102c096a6f86d2d02688376b94fd4999a60f1b0/src/team/runtime.ts#L239-L300), [src/team/runtime.ts](https://github.com/VinceTree/Everpeace/blob/2102c096a6f86d2d02688376b94fd4999a60f1b0/src/team/runtime.ts#L310-L345), [src/goal/runtime.ts](https://github.com/VinceTree/Everpeace/blob/2102c096a6f86d2d02688376b94fd4999a60f1b0/src/goal/runtime.ts#L104-L181), [src/agent/react-agent.ts](https://github.com/VinceTree/Everpeace/blob/2102c096a6f86d2d02688376b94fd4999a60f1b0/src/agent/react-agent.ts#L2378-L2393), [src/workflow/task-runner.ts](https://github.com/VinceTree/Everpeace/blob/2102c096a6f86d2d02688376b94fd4999a60f1b0/src/workflow/task-runner.ts#L173-L215).
- Basis: structural
- Confidence: high
- Caveats: Comparing a single tool action with its local approval would be a narrower boundary.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Root coding agent | Current team state, unresolved conflicts or incomplete verification | Assign, cancel or reconcile work and feed the changed state and root verification into further action | Team runtime and coding task runner |
| Parent (`P`) | Workspace user | Active Goal requires pausing or different current guidance | Updated guidance enters the model turn and makes stale worker commitments ineligible for integration | Goal runtime and team guidance invalidation |

## S3* — Complementary audit

- State: A
- Function: Obtain direct, independent examination of a worker or root delivery claim.
- Disturbance / variety regulated: A producing agent can report that a change is correct before the underlying workspace supports it.
- Decisive decision or feedback right: Commission a separate reviewer to judge a concrete claim at the current workspace, then act on the findings.
- Decision owner: Read-only reviewer agent and the root agent that requests and dispositions the result.
- Supporting / enforcement mechanisms: Native reviewer role, separate session and model binding, workspace reads, bounded status/result tools and host verification.
- Closure path: The root reads the reviewer result, chooses changes or rechecks and submits the resulting root workspace to host verification.
- Why this is / is not agent-owned: The model in the read-only role supplies a judgment from primary workspace evidence. The root's self-check and host tests are separate mechanisms.
- Boundary reachability: The supported Team option registers the reviewer role and expressly prompts the root to commission independent review when appropriate.
- Claim being audited: Whether an operational delivery meets the root task's concrete acceptance claim in the workspace.
- Ordinary reporting path: The working agent's summary, member report and verification evidence returned to the root.
- Complementary access path: A separately launched read-only reviewer can inspect actual source and workspace changes under a specific review assignment.
- Independence boundary: Separate agent session, role-bound read-only permissions and distinct workspace observations. The root can supply scope and claim without sharing the worker's live context.
- Who acts on findings: The root can change or reject the delivery and run host verification after the correction.
- Evidence: [src/agent/react-agent.ts](https://github.com/VinceTree/Everpeace/blob/2102c096a6f86d2d02688376b94fd4999a60f1b0/src/agent/react-agent.ts#L2246-L2257), [src/team/tools.ts](https://github.com/VinceTree/Everpeace/blob/2102c096a6f86d2d02688376b94fd4999a60f1b0/src/team/tools.ts#L3-L10), [src/team/runtime.ts](https://github.com/VinceTree/Everpeace/blob/2102c096a6f86d2d02688376b94fd4999a60f1b0/src/team/runtime.ts#L205-L228), [src/team/runtime.ts](https://github.com/VinceTree/Everpeace/blob/2102c096a6f86d2d02688376b94fd4999a60f1b0/src/team/runtime.ts#L248-L264), [src/runtime/production.ts](https://github.com/VinceTree/Everpeace/blob/2102c096a6f86d2d02688376b94fd4999a60f1b0/src/runtime/production.ts#L245-L259), [src/runtime/production.ts](https://github.com/VinceTree/Everpeace/blob/2102c096a6f86d2d02688376b94fd4999a60f1b0/src/runtime/production.ts#L294-L322).
- Basis: structural
- Confidence: high
- Caveats: The audit is agent-commissioned in the optional native Team mode. A separate model vendor and automatic review on every task are unnecessary.

## S4 — Outside-and-then intelligence

- State: A(P)
- Function: Adapt future coding behavior to durable characteristics of the project's operating environment.
- Disturbance / variety regulated: Project conventions, repeatable verification methods, user corrections and lasting operating constraints differ across workspaces and over time.
- Decisive decision or feedback right: Choose transferable procedures with applicability conditions and adopt them into future context, or decide how a disputed candidate should be resolved.
- Decision owner: The shipped extractor model for non-conflicting lessons. The workspace user for scoped candidate review or correction.
- Supporting / enforcement mechanisms: Verified outcome eligibility, provenance, epoch checks, conflict routing, durable scoped entries and contextual recall.
- Closure path: An accepted lesson with an applicability condition is stored in active memory. A subsequent matching coding request loads the changed instructions.
- Why this is / is not agent-owned: The extractor chooses which observed external conventions become reusable procedures. Disputed candidates have a different parent-controlled route.
- Boundary reachability: The production agent creates the shipped learned-memory runtime unless disabled, and the CLI exposes candidate review.
- External distinction: Observed project procedures and user corrections are evidence from the task environment outside the harness.
- Future / prospective distinction: The extractor must produce durable reuse conditions for later tasks, excluding transient task details.
- Adaptation option generated: A concrete reusable procedure or constraint and the project/user scope and conditions under which it changes action selection.
- Path back into current capability / S3: Approved or non-conflicting lessons become active entries selected for a later root agent request.
- Evidence: [src/memory/learned-memory.ts](https://github.com/VinceTree/Everpeace/blob/2102c096a6f86d2d02688376b94fd4999a60f1b0/src/memory/learned-memory.ts#L844-L874), [src/memory/learned-memory.ts](https://github.com/VinceTree/Everpeace/blob/2102c096a6f86d2d02688376b94fd4999a60f1b0/src/memory/learned-memory.ts#L930-L932), [src/memory/learned-memory.ts](https://github.com/VinceTree/Everpeace/blob/2102c096a6f86d2d02688376b94fd4999a60f1b0/src/memory/learned-memory.ts#L951-L1019), [src/memory/learned-memory.ts](https://github.com/VinceTree/Everpeace/blob/2102c096a6f86d2d02688376b94fd4999a60f1b0/src/memory/learned-memory.ts#L1198-L1233), [src/agent/react-agent.ts](https://github.com/VinceTree/Everpeace/blob/2102c096a6f86d2d02688376b94fd4999a60f1b0/src/agent/react-agent.ts#L981-L1004), [src/agent/react-agent.ts](https://github.com/VinceTree/Everpeace/blob/2102c096a6f86d2d02688376b94fd4999a60f1b0/src/agent/react-agent.ts#L2358-L2374), [src/cli/commands/memory.ts](https://github.com/VinceTree/Everpeace/blob/2102c096a6f86d2d02688376b94fd4999a60f1b0/src/cli/commands/memory.ts#L10-L19).
- Basis: structural
- Confidence: high
- Caveats: This is bounded policy/context adaptation. It supplies no evidence that the harness revises arbitrary code or tools.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Memory extractor model | Eligible verified turn exposes a reusable environmental constraint or procedure | Valid non-conflicting lesson is adopted and can enter a subsequent matching request | Learned-memory extraction, staging and root recall |
| Parent (`P`) | Workspace user | Candidate conflict or correction requires operator choice | Accepted or corrected candidate becomes an active scoped lesson under the same later recall path | CLI candidate review and revision-bound persistence |

## S5 — Policy and identity

- State: P
- Function: Govern the workspace cell's ultimate authorization envelope.
- Disturbance / variety regulated: A desired operation can conflict with an owner's intended scope, workspace policy or mode.
- Decisive decision or feedback right: Choose persistent user/project permission policy and authorize the transition from read-only plan to execution.
- Decision owner: Workspace user or legitimate host operator.
- Supporting / enforcement mechanisms: Persistent permission policy, protected execution approval, changed-policy revision guards and native capability masks.
- Closure path: The returned authorization sets the installed policy consumed by subsequent capabilities, commands and integration checks.
- Why this is / is not agent-owned: Agent instructions forbid expansion of the policy. The host and production agent apply the superior user decision.
- Boundary reachability: The shipped terminal dependencies persist user/project policy and the production runtime reads it during tool and write operations.
- Identity / ultimate-policy issue: Whether the workspace runs as read-only exploration or may mutate local state and under which persistent permission limits.
- Ultimate authority in each claimed mode: The workspace owner controls and persists the envelope. The model has no authority to extend it.
- Return-to-operation path: Runtime prompt and host enforcement observe the new saved mode, including on later commands and integration.
- Evidence: [src/permissions/policy.ts](https://github.com/VinceTree/Everpeace/blob/2102c096a6f86d2d02688376b94fd4999a60f1b0/src/permissions/policy.ts#L109-L177), [src/tui/app/dependencies.ts](https://github.com/VinceTree/Everpeace/blob/2102c096a6f86d2d02688376b94fd4999a60f1b0/src/tui/app/dependencies.ts#L453-L466), [src/plan/runtime.ts](https://github.com/VinceTree/Everpeace/blob/2102c096a6f86d2d02688376b94fd4999a60f1b0/src/plan/runtime.ts#L94-L97), [src/agent/react-agent.ts](https://github.com/VinceTree/Everpeace/blob/2102c096a6f86d2d02688376b94fd4999a60f1b0/src/agent/react-agent.ts#L469-L475), [src/runtime/production.ts](https://github.com/VinceTree/Everpeace/blob/2102c096a6f86d2d02688376b94fd4999a60f1b0/src/runtime/production.ts#L593-L620).
- Basis: structural
- Confidence: high
- Caveats: A single tool confirmation by itself would only authorize that one effect.

## Recursion

The root owns the entire task. Optional nested workers and reviewer cells cannot redefine the root Goal or delegate further. Parent decisions apply at the originating workspace boundary.

## Variety and escalation

Blocked, pending, stale and unverified effects remain explicit. Team results and audit evidence return into root decisions. Policy-limited effects and conflicts can reach the workspace user.

## Evidence gaps

Assessment of shipped source and reachable modes. No provider-backed task or memory-adoption run was executed.
