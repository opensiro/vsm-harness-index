---
harness_id: ato
project_name: ATO
repository: https://github.com/Aias00/agent-task-orchestrator
review_ref: 44ee7d3ebc858e9e5f286a28fa8de3793e71cbb5
reviewed_at: 2026-12-08
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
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
- First-party operating / deployment modes considered: Local execution, agent controller composition, operator control, configured reviewer and current project team placement.
- Recursion level: One project-facing delivery system, not the upstream developer organization.
- Reviewed revision: 44ee7d3ebc858e9e5f286a28fa8de3793e71cbb5
- Observation date: 2026-12-08
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The Go runtime delegates a frozen task to a configured coding agent, snapshots the product, runs host checks and optionally dispatches a read-only reviewer. The parent engine integrates dependency products and tracks child commitments; project services persist team revisions. [internal/runtime/executor.go](https://github.com/Aias00/agent-task-orchestrator/blob/44ee7d3ebc858e9e5f286a28fa8de3793e71cbb5/internal/runtime/executor.go); [internal/parent/engine.go](https://github.com/Aias00/agent-task-orchestrator/blob/44ee7d3ebc858e9e5f286a28fa8de3793e71cbb5/internal/parent/engine.go); [internal/application/team_resources.go](https://github.com/Aias00/agent-task-orchestrator/blob/44ee7d3ebc858e9e5f286a28fa8de3793e71cbb5/internal/application/team_resources.go).

## Operational model

Worker agents operating in isolated task worktrees enact software delivery; parent orchestration binds their outputs and review results. External controller clients use the shipped MCP controller templates and control interface. Retired LegacyBusiness adapters are excluded from current native behavior.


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
- Evidence: [internal/runtime/worker.go](https://github.com/Aias00/agent-task-orchestrator/blob/44ee7d3ebc858e9e5f286a28fa8de3793e71cbb5/internal/runtime/worker.go); [internal/runtime/executor.go](https://github.com/Aias00/agent-task-orchestrator/blob/44ee7d3ebc858e9e5f286a28fa8de3793e71cbb5/internal/runtime/executor.go).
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
- Evidence: [internal/parent/conflict_repair.go](https://github.com/Aias00/agent-task-orchestrator/blob/44ee7d3ebc858e9e5f286a28fa8de3793e71cbb5/internal/parent/conflict_repair.go); [internal/parent/control.go](https://github.com/Aias00/agent-task-orchestrator/blob/44ee7d3ebc858e9e5f286a28fa8de3793e71cbb5/internal/parent/control.go); [docs/mcp-controller.md](https://github.com/Aias00/agent-task-orchestrator/blob/44ee7d3ebc858e9e5f286a28fa8de3793e71cbb5/docs/mcp-controller.md).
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
- Boundary reachability: Native parent controls reachable from MCP controller and operator CLI.
- Why this is / is not agent-owned: The controller or operator chooses intervention; engine enforces it. The controller templates and operation interface are shipped, but external model controller composition is required.
- Evidence: [internal/application/parent.go](https://github.com/Aias00/agent-task-orchestrator/blob/44ee7d3ebc858e9e5f286a28fa8de3793e71cbb5/internal/application/parent.go); [internal/parent/control.go](https://github.com/Aias00/agent-task-orchestrator/blob/44ee7d3ebc858e9e5f286a28fa8de3793e71cbb5/internal/parent/control.go); [docs/mcp-controller.md](https://github.com/Aias00/agent-task-orchestrator/blob/44ee7d3ebc858e9e5f286a28fa8de3793e71cbb5/docs/mcp-controller.md).
- Basis: source trace
- Confidence: Medium
- Caveats: Fixed scheduling and capacity alone are not autonomy.
- Whole-system current view: Parent status, all child states, run evidence, dependencies and final acceptance.
- Current-control decision scope: Current parent and selected child commitments; STOP across active children and fenced resume.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`C`) | Composed controller agent | Current parent/child evidence requires intervention | Controller invokes authorized parent control | [docs/mcp-controller.md](https://github.com/Aias00/agent-task-orchestrator/blob/44ee7d3ebc858e9e5f286a28fa8de3793e71cbb5/docs/mcp-controller.md) |
| Parent (`P`) | Authorized human operator | Need to interrupt or continue current delivery | STOP affects all children; resume applies current fence | [internal/application/parent.go](https://github.com/Aias00/agent-task-orchestrator/blob/44ee7d3ebc858e9e5f286a28fa8de3793e71cbb5/internal/application/parent.go); [internal/parent/control.go](https://github.com/Aias00/agent-task-orchestrator/blob/44ee7d3ebc858e9e5f286a28fa8de3793e71cbb5/internal/parent/control.go) |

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
- Evidence: [internal/runtime/review.go](https://github.com/Aias00/agent-task-orchestrator/blob/44ee7d3ebc858e9e5f286a28fa8de3793e71cbb5/internal/runtime/review.go); [internal/runtime/executor.go](https://github.com/Aias00/agent-task-orchestrator/blob/44ee7d3ebc858e9e5f286a28fa8de3793e71cbb5/internal/runtime/executor.go).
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
- Evidence: [internal/application/team_resources.go](https://github.com/Aias00/agent-task-orchestrator/blob/44ee7d3ebc858e9e5f286a28fa8de3793e71cbb5/internal/application/team_resources.go); [internal/application/team_placement.go](https://github.com/Aias00/agent-task-orchestrator/blob/44ee7d3ebc858e9e5f286a28fa8de3793e71cbb5/internal/application/team_placement.go); [internal/application/project_dispatch.go](https://github.com/Aias00/agent-task-orchestrator/blob/44ee7d3ebc858e9e5f286a28fa8de3793e71cbb5/internal/application/project_dispatch.go).
- Basis: source trace
- Confidence: Medium
- Caveats: Limited to parent-guided capability adaptation. Human principal required to save a team resource. Selection among authorized revisions is deterministic; external controller can request a revision but its prospective decision loop is not supplied by ATO.
- External distinction: Execution node readiness and capabilities, external coding agent providers.
- Future / prospective distinction: Model/skill configuration for future tasks.
- Adaptation option generated: Capability-filtered candidate preview and versioned team revisions.
- Path back into current capability / S3: Frozen placement applies chosen provider/model and instructions in later task contracts; submission rechecks current grants, resource and node requirements.

## S5 — Policy and identity

- State: P
- Function: Decide durable project authority and membership boundaries.
- Disturbance / variety regulated: Current issue commitments may conflict with withdrawal of project authority.
- Decisive decision or feedback right: Grant or withdraw project membership and team-wide authority.
- Decision owner: Human project administrator; workspace owner is protected.
- Supporting / enforcement mechanisms: Project role checks, versioned authority settings and transactional membership updates and dispatch authorization.
- Closure path: Later dispatch checks current membership, grants, repository and node permissions even for old revisions. Automatic assignee return belongs to the retired LegacyBusiness path, not the current native mode.
- Boundary reachability: Project admin membership mutation and team placement are native Go project surfaces.
- Why this is / is not agent-owned: Human administrator owns project-wide membership and grant changes; runtime applies the consequences.
- Evidence: [internal/application/projects.go](https://github.com/Aias00/agent-task-orchestrator/blob/44ee7d3ebc858e9e5f286a28fa8de3793e71cbb5/internal/application/projects.go); [internal/application/team_resources.go](https://github.com/Aias00/agent-task-orchestrator/blob/44ee7d3ebc858e9e5f286a28fa8de3793e71cbb5/internal/application/team_resources.go); [internal/application/project_dispatch.go](https://github.com/Aias00/agent-task-orchestrator/blob/44ee7d3ebc858e9e5f286a28fa8de3793e71cbb5/internal/application/project_dispatch.go).
- Basis: source trace
- Confidence: Medium
- Caveats: Bounded to project authority, not upstream repository governance.
- Identity / ultimate-policy issue: Who may act for the project, including revocation of a member whose current work remains assigned.
- Ultimate authority in each claimed mode: Human project admin under workspace ownership constraints.
- Return-to-operation path: Current grant checks constrain dispatch after membership or grant revocation; no native automatic workflow-return claim.

## Recursion

The parent DAG manages multiple child task operations; no independent viable recursive metasystem is claimed for each child.

## Variety and escalation

Product drift, integration conflicts, unknown execution, human questions and reviewer findings retain distinct durable states.

## Evidence gaps

Static source review of the primary Go runtime. No real provider, node, reviewer or upstream test execution; deployment qualification not asserted. Legacy Python and adjacent CI do not supply credited ownership.

Historical/new-ref comparison: the prior team resource/placement and controller paths already supported P and C(P); the native dispatch now explicitly rechecks current authority and frozen requirements before submission. The retired workflow-return branch is not credited. [Maintainer response](https://github.com/Aias00/agent-task-orchestrator/issues/1#issuecomment-7434787373) proposes an external controller pilot and narrower revocable grant; neither is implemented evidence of autonomous S4. No grade change. [Historical/current comparison](https://github.com/Aias00/agent-task-orchestrator/compare/08d7cfa33d8400da2c56406cd1f5f3d93c221bc0...44ee7d3ebc858e9e5f286a28fa8de3793e71cbb5). No independent secondary review.
