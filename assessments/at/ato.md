---
harness_id: ato
project_name: ATO
repository: https://github.com/Aias00/agent-task-orchestrator
review_ref: 08d7cfa33d8400da2c56406cd1f5f3d93c221bc0
reviewed_at: 2026-12-01
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: C
autonomy_s3: C(P)
autonomy_s3_star: A
autonomy_s4: P
autonomy_s5: P
---

# ATO

## Review boundary

- System in focus: One ATO project-facing Go orchestration service, including its parent DAG and team workbench.
- Purpose and identity: Durable, verified coding task delivery under project authority.
- Relevant environment: Git repositories, execution nodes, external coding agent executables, authorized project operators.
- Standard-distribution boundary: Go task runtime, parent orchestration, MCP/CLI controller surfaces, team resource and project authority.
- Credited operating / distribution surfaces: Worker and reviewer adapters, local parent DAG, project workbench, versioned team resources and membership.
- Adjacent first-party surfaces excluded from ownership: Repository maintenance, test fixtures, legacy Python compatibility implementation, external agent internals.
- First-party operating / deployment modes considered: Local execution, agent controller composition, operator control, configured reviewer and project team workflows.
- Recursion level: One project-facing delivery system, not the upstream developer organization.
- Reviewed revision: 08d7cfa33d8400da2c56406cd1f5f3d93c221bc0
- Observation date: 2026-12-01
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The Go runtime delegates a frozen task to a configured coding agent, snapshots the product, runs host checks and optionally dispatches a read-only reviewer. The parent engine integrates dependency products and tracks child commitments; project services persist team revisions. [internal/runtime/executor.go L434-L568](https://github.com/Aias00/agent-task-orchestrator/blob/08d7cfa33d8400da2c56406cd1f5f3d93c221bc0/internal/runtime/executor.go#L434-L568); [internal/parent/engine.go L42-L90](https://github.com/Aias00/agent-task-orchestrator/blob/08d7cfa33d8400da2c56406cd1f5f3d93c221bc0/internal/parent/engine.go#L42-L90); [internal/application/team_resources.go L95-L108](https://github.com/Aias00/agent-task-orchestrator/blob/08d7cfa33d8400da2c56406cd1f5f3d93c221bc0/internal/application/team_resources.go#L95-L108).

## Operational model

Worker agents operating in isolated task worktrees enact software delivery; parent orchestration binds their outputs and review results. External controller clients use the shipped ATO skill and control interface.


## S1 — Operations

- State: A
- Function: Produce coding task outcomes in isolated worktrees.
- Disturbance / variety regulated: Varying task scopes, file contents and tool feedback.
- Decisive decision or feedback right: Choose implementation actions and worker result.
- Decision owner: Configured coding agent process.
- Supporting / enforcement mechanisms: Frozen contract, adapter, worktree and runtime checks.
- Closure path: Worker result and host check feedback drive subsequent implementation attempts.
- Boundary reachability: Native worker adapter is called directly by the Go executor.
- Why this is / is not agent-owned: The configured agent decides implementation, not a fixed task script.
- Evidence: [internal/runtime/worker.go L84-L149](https://github.com/Aias00/agent-task-orchestrator/blob/08d7cfa33d8400da2c56406cd1f5f3d93c221bc0/internal/runtime/worker.go#L84-L149); [internal/runtime/executor.go L459-L525](https://github.com/Aias00/agent-task-orchestrator/blob/08d7cfa33d8400da2c56406cd1f5f3d93c221bc0/internal/runtime/executor.go#L459-L525)
- Basis: source trace
- Confidence: High
- Caveats: Requires installed supported coding agent; no live provider execution.



## S2 — Coordination

- State: C
- Function: Attenuate incompatible changes produced by sibling task units.
- Disturbance / variety regulated: Dependency integration can encounter concrete Git content conflicts.
- Decisive decision or feedback right: Select a valid conflict resolution to permit the affected task to continue.
- Decision owner: Built-in deterministic text resolver or explicitly composed controller resolving a retained conflict.
- Supporting / enforcement mechanisms: Integration manifest, conflict witness, scoped resolution check, dependency rechecks.
- Closure path: Resolved commit replaces the blocked integration manifest and the child returns to pending.
- Boundary reachability: Parent engine enters integration_conflict and ships explicit controller resolve operation.
- Why this is / is not agent-owned: Built-in repair handles unambiguous text only; discretionary settlement requires composition with a controller. No integrated AI conflict owner established.
- Evidence: [internal/parent/engine.go L444-L469](https://github.com/Aias00/agent-task-orchestrator/blob/08d7cfa33d8400da2c56406cd1f5f3d93c221bc0/internal/parent/engine.go#L444-L469); [internal/parent/conflict_repair.go L190-L241](https://github.com/Aias00/agent-task-orchestrator/blob/08d7cfa33d8400da2c56406cd1f5f3d93c221bc0/internal/parent/conflict_repair.go#L190-L241); [internal/parent/control.go L336-L356](https://github.com/Aias00/agent-task-orchestrator/blob/08d7cfa33d8400da2c56406cd1f5f3d93c221bc0/internal/parent/control.go#L336-L356); [skills/ato/references/controller.md L205-L224](https://github.com/Aias00/agent-task-orchestrator/blob/08d7cfa33d8400da2c56406cd1f5f3d93c221bc0/skills/ato/references/controller.md#L205-L224)
- Basis: source trace
- Confidence: Medium
- Caveats: Local automatic text resolution is deterministic; cluster explicit resolve. External repair executable is not assumed to be AI.
- Distinct S1 units: Separate dependency-producing coding workers in the parent DAG.
- Inter-S1 disturbance: Conflicting sibling dependency products during Git integration.
- Attenuating coordination relation: Conflict receipt, bounded repair or explicit resolved commit, checked against frozen dependencies.
- Feedback into subsequent S1 behaviour: Resolved manifest queues the previously blocked child on the integrated input.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The gate specifically detects incompatible edits and requires resolution before the next worker runs.



## S3 — Inside-and-now control

- State: C(P)
- Function: Regulate current parent-task commitments and intervene on child execution.
- Disturbance / variety regulated: Blocked or uncertain child runs, stale dependencies and current delivery obligations.
- Decisive decision or feedback right: Select stop, resume or other scoped intervention after inspecting parent and child facts.
- Decision owner: Composed authorized controller agent or human operator in separate modes.
- Supporting / enforcement mechanisms: Parent status, current run/generation fencing, durable control commands and dependency invalidation.
- Closure path: Selected STOP reaches all children; authorized resume changes current execution; stale descendants are invalidated.
- Boundary reachability: Native parent controls reachable from controller skill and operator CLI.
- Why this is / is not agent-owned: The controller or operator chooses intervention; engine enforces it. The controller skill is shipped, but external model controller composition is required.
- Evidence: [internal/parent/engine.go L42-L90](https://github.com/Aias00/agent-task-orchestrator/blob/08d7cfa33d8400da2c56406cd1f5f3d93c221bc0/internal/parent/engine.go#L42-L90); [internal/parent/control.go L15-L27](https://github.com/Aias00/agent-task-orchestrator/blob/08d7cfa33d8400da2c56406cd1f5f3d93c221bc0/internal/parent/control.go#L15-L27); [internal/parent/control.go L63-L132](https://github.com/Aias00/agent-task-orchestrator/blob/08d7cfa33d8400da2c56406cd1f5f3d93c221bc0/internal/parent/control.go#L63-L132); [internal/application/parent.go L160-L172](https://github.com/Aias00/agent-task-orchestrator/blob/08d7cfa33d8400da2c56406cd1f5f3d93c221bc0/internal/application/parent.go#L160-L172).
- Basis: source trace
- Confidence: Medium
- Caveats: Fixed scheduling and capacity alone are not autonomy.
- Whole-system current view: Parent status, all child states, run evidence, dependencies and final acceptance.
- Current-control decision scope: Current parent and selected child commitments; STOP across active children and fenced resume.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`C`) | Composed controller agent | Current parent/child evidence requires intervention | Controller invokes authorized parent control | [skills/ato/references/controller.md L205-L224](https://github.com/Aias00/agent-task-orchestrator/blob/08d7cfa33d8400da2c56406cd1f5f3d93c221bc0/skills/ato/references/controller.md#L205-L224) |
| Parent (`P`) | Authorized human operator | Need to interrupt or continue current delivery | STOP affects all children; resume applies current fence | [internal/application/parent.go L160-L172](https://github.com/Aias00/agent-task-orchestrator/blob/08d7cfa33d8400da2c56406cd1f5f3d93c221bc0/internal/application/parent.go#L160-L172); [internal/parent/control.go L77-L132](https://github.com/Aias00/agent-task-orchestrator/blob/08d7cfa33d8400da2c56406cd1f5f3d93c221bc0/internal/parent/control.go#L77-L132) |

## S3* — Complementary audit

- State: A
- Function: Independently challenge worker completion and actual source changes.
- Disturbance / variety regulated: Worker success can disagree with product or acceptance evidence.
- Decisive decision or feedback right: Judge actual product approve, request changes or block.
- Decision owner: Separate configured reviewer agent.
- Supporting / enforcement mechanisms: Host snapshots, product diff, independent check receipts, read-only review package and mutation witness.
- Closure path: Request-changes findings become next worker feedback; approval is checked before completion.
- Boundary reachability: Go executor invokes native review adapter when configured.
- Why this is / is not agent-owned: Reviewer makes substantive judgment; deterministic checks bind evidence and enforce return.
- Evidence: [internal/runtime/review.go L160-L225](https://github.com/Aias00/agent-task-orchestrator/blob/08d7cfa33d8400da2c56406cd1f5f3d93c221bc0/internal/runtime/review.go#L160-L225); [internal/runtime/review.go L250-L299](https://github.com/Aias00/agent-task-orchestrator/blob/08d7cfa33d8400da2c56406cd1f5f3d93c221bc0/internal/runtime/review.go#L250-L299); [internal/provider/reviewer.go L55-L110](https://github.com/Aias00/agent-task-orchestrator/blob/08d7cfa33d8400da2c56406cd1f5f3d93c221bc0/internal/provider/reviewer.go#L55-L110); [internal/runtime/executor.go L531-L574](https://github.com/Aias00/agent-task-orchestrator/blob/08d7cfa33d8400da2c56406cd1f5f3d93c221bc0/internal/runtime/executor.go#L531-L574).
- Basis: source trace
- Confidence: High
- Caveats: Configured external reviewer required; no live review run.
- Claim being audited: Worker claimed completed product and compliance.
- Ordinary reporting path: Worker status and summary plus ordinary host checks.
- Complementary access path: Separate reviewer receives directly acquired product diff, worktree and check receipts.
- Independence boundary: Independent reviewer invocation, read-only policy and mutation witness; fresh-only mode available.
- Who acts on findings: Executor sends findings to worker or blocks at review limit.

## S4 — Outside-and-then intelligence

- State: P
- Function: Adapt team capability for later delivery tasks.
- Disturbance / variety regulated: Available execution nodes, provider capabilities and changed team needs.
- Decisive decision or feedback right: Select and revise provider/model/skill resources for future dispatch.
- Decision owner: Human project admin or authorized team manager.
- Supporting / enforcement mechanisms: Node capability preview, validated versioned resources and frozen placement.
- Closure path: Selected resource revision becomes worker/reviewer selection and instructions in later contract.
- Boundary reachability: Native team preview/save gateway and dispatch freeze bind resources.
- Why this is / is not agent-owned: Operator chooses capability configuration; ranking available nodes is deterministic.
- Evidence: [internal/application/team_placement.go L75-L128](https://github.com/Aias00/agent-task-orchestrator/blob/08d7cfa33d8400da2c56406cd1f5f3d93c221bc0/internal/application/team_placement.go#L75-L128); [internal/application/team_placement.go L140-L169](https://github.com/Aias00/agent-task-orchestrator/blob/08d7cfa33d8400da2c56406cd1f5f3d93c221bc0/internal/application/team_placement.go#L140-L169); [internal/application/team_resources.go L41-L108](https://github.com/Aias00/agent-task-orchestrator/blob/08d7cfa33d8400da2c56406cd1f5f3d93c221bc0/internal/application/team_resources.go#L41-L108); [internal/application/team_placement.go L283-L319](https://github.com/Aias00/agent-task-orchestrator/blob/08d7cfa33d8400da2c56406cd1f5f3d93c221bc0/internal/application/team_placement.go#L283-L319).
- Basis: source trace
- Confidence: Medium
- Caveats: Limited to parent-guided capability adaptation.
- External distinction: Execution node readiness and capabilities, external coding agent providers.
- Future / prospective distinction: Model/skill configuration for future tasks.
- Adaptation option generated: Capability-filtered candidate preview and versioned team revisions.
- Path back into current capability / S3: Frozen placement applies chosen provider/model and instructions in later task contracts.

## S5 — Policy and identity

- State: P
- Function: Decide durable project authority and membership boundaries.
- Disturbance / variety regulated: Current issue commitments may conflict with withdrawal of project authority.
- Decisive decision or feedback right: Grant or withdraw project membership and team-wide authority.
- Decision owner: Human project administrator; workspace owner is protected.
- Supporting / enforcement mechanisms: Project role checks, versioned authority settings and transactional workflow updates.
- Closure path: Revocation returns assigned workflows; later dispatch checks latest authority even for old revisions.
- Boundary reachability: Project admin membership mutation and team placement are native Go project surfaces.
- Why this is / is not agent-owned: Human administrator owns project-wide membership and grant changes; runtime applies the consequences.
- Evidence: [internal/application/projects.go L259-L297](https://github.com/Aias00/agent-task-orchestrator/blob/08d7cfa33d8400da2c56406cd1f5f3d93c221bc0/internal/application/projects.go#L259-L297); [internal/application/team_workflow.go L532-L572](https://github.com/Aias00/agent-task-orchestrator/blob/08d7cfa33d8400da2c56406cd1f5f3d93c221bc0/internal/application/team_workflow.go#L532-L572); [internal/application/team_resources.go L53-L105](https://github.com/Aias00/agent-task-orchestrator/blob/08d7cfa33d8400da2c56406cd1f5f3d93c221bc0/internal/application/team_resources.go#L53-L105); [internal/application/team_placement.go L38-L73](https://github.com/Aias00/agent-task-orchestrator/blob/08d7cfa33d8400da2c56406cd1f5f3d93c221bc0/internal/application/team_placement.go#L38-L73).
- Basis: source trace
- Confidence: Medium
- Caveats: Bounded to project authority, not upstream repository governance.
- Identity / ultimate-policy issue: Who may act for the project, including revocation of a member whose current work remains assigned.
- Ultimate authority in each claimed mode: Human project admin under workspace ownership constraints.
- Return-to-operation path: Revoked memberships return assigned workflows with assignee_revoked and later grant checks constrain dispatch.

## Recursion

The parent DAG manages multiple child task operations; no independent viable recursive metasystem is claimed for each child.

## Variety and escalation

Product drift, integration conflicts, unknown execution, human questions and reviewer findings retain distinct durable states.

## Evidence gaps

Static source review of the primary Go runtime. No real provider, node, reviewer or upstream test execution; deployment qualification not asserted. Legacy Python and adjacent CI do not supply credited ownership.
