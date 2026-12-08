---
harness_id: gewuyou-harness
project_name: Gewuyou Harness
repository: https://github.com/GeWuYou/gewuyou-harness
review_ref: 6cfb991f40c98951272d0a5b4d1283239c49aaf4
reviewed_at: 2026-12-08
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: A
autonomy_s3: A
autonomy_s3_star: A
autonomy_s4: —
autonomy_s5: —
---

# Gewuyou Harness

## Review boundary

- System in focus: Installed product-neutral workflow skills and their Python task tooling in supported agent clients.
- Purpose and identity: Deliver scoped engineering work through repository-native operations with separate workers, lead decisions and verifiable receipts.
- Relevant environment: Native clients, Git and a workspace adapter with one or more member repositories.
- Standard-distribution boundary: Repository-shipped skills, bridges, board and task/queue tooling. Member implementation, validation commands and provider authority remain external.
- Credited operating / distribution surfaces: Direct execution skills, team-lead/worker/reviewer roles and code, task/worktree tools, local delivery queue and native mappings.
- Adjacent first-party surfaces excluded from ownership: Tests, workflow evaluation pilots and the contributor/release process.
- First-party operating / deployment modes considered: Direct and manager modes, supported native client adapters, opt-in delivery queue and bounded missing-owner fallback.
- Recursion level: One lead direction/workspace as a controlled portfolio of member task lanes.
- Reviewed revision: [6cfb991f40c98951272d0a5b4d1283239c49aaf4](https://github.com/GeWuYou/gewuyou-harness/tree/6cfb991f40c98951272d0a5b4d1283239c49aaf4)
- Observation date: 2026-12-08
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Repository-native commands are wrapped by workspace and worktree helpers. A JSON board preserves requirement and task state. Native client mappings supply workers and reviewers, with action rights constrained by the caller and member.

## Operational model

Workers own implementation. The lead resolves intersections, dispatches and steers assignments, corroborates operational returns and requests corrections. The optional queue adds controlled delivery under pre-existing authority.

## S1 — Operations

- State: A
- Function: Implement and verify an assigned software change.
- Disturbance / variety regulated: Changes require choices about source, tests and repair.
- Decisive decision or feedback right: Choose how to implement, validate and report the accepted scope.
- Decision owner: Model worker in the shipped native worker role.
- Supporting / enforcement mechanisms: Worktree lifecycle, role mapping and member command bridge.
- Closure path: The worker uses its leased checkout, runs member-specific validation and supplies change and acceptance evidence to the lead.
- Boundary reachability: The installed team-lead workflow invokes native workers using the shipped role adapter. The direct skill workflow also runs in the native agent.
- Why this is / is not agent-owned: Worker decisions are required to implement the outcome. The CLI supplies context and tool transport.
- Evidence: [.agents/skills/gewuyou-team-lead/references/worker-brief.md](https://github.com/GeWuYou/gewuyou-harness/blob/6cfb991f40c98951272d0a5b4d1283239c49aaf4/.agents/skills/gewuyou-team-lead/references/worker-brief.md), [scripts/agent_adapters.py](https://github.com/GeWuYou/gewuyou-harness/blob/6cfb991f40c98951272d0a5b4d1283239c49aaf4/scripts/agent_adapters.py), [.agents/skills/gewuyou-team-lead/SKILL.md](https://github.com/GeWuYou/gewuyou-harness/blob/6cfb991f40c98951272d0a5b4d1283239c49aaf4/.agents/skills/gewuyou-team-lead/SKILL.md), [docs/agent-adapters.md](https://github.com/GeWuYou/gewuyou-harness/blob/6cfb991f40c98951272d0a5b4d1283239c49aaf4/docs/agent-adapters.md)
- Confidence: Medium
- Caveats: Member-specific build and testing decisions remain the member's responsibility.
- Basis: Static inspection of pinned first-party source and supported runtime wiring.

## S2 — Coordination

- State: A
- Function: Regulate conflicting assignments and shared surfaces between workers.
- Disturbance / variety regulated: Parallel writers can overlap a registry, lockfile or other member path.
- Decisive decision or feedback right: Choose exclusive writable scopes, sequence dependencies and transfer an exclusive writer after confirming the previous worker stopped.
- Decision owner: The installed lead model.
- Supporting / enforcement mechanisms: A board reports overlapping scopes across tasks, rejects premature dependent work and records each writer and lease.
- Closure path: The lead sees `scope_conflicts`, serializes dependent tasks or changes the assignment, and dispatches the next worker through a single writable checkout.
- Boundary reachability: The team-lead skill explicitly directs the model to act on board scope collisions within supported client mappings.
- Why this is / is not agent-owned: The board detects conflicts; the lead decides which task owns the shared surface or must wait.
- Evidence: [.agents/skills/gewuyou-team-lead/SKILL.md](https://github.com/GeWuYou/gewuyou-harness/blob/6cfb991f40c98951272d0a5b4d1283239c49aaf4/.agents/skills/gewuyou-team-lead/SKILL.md), [scripts/board.py](https://github.com/GeWuYou/gewuyou-harness/blob/6cfb991f40c98951272d0a5b4d1283239c49aaf4/scripts/board.py#L197-L274), [scripts/agent_adapters.py](https://github.com/GeWuYou/gewuyou-harness/blob/6cfb991f40c98951272d0a5b4d1283239c49aaf4/scripts/agent_adapters.py), [.agents/skills/gewuyou-team-lead/references/worker-handoff.md](https://github.com/GeWuYou/gewuyou-harness/blob/6cfb991f40c98951272d0a5b4d1283239c49aaf4/.agents/skills/gewuyou-team-lead/references/worker-handoff.md)
- Confidence: Medium
- Caveats: Cross-board overlap is a reported finding. This does not claim atomic cross-process exclusivity from the board alone.
- Basis: Static inspection of pinned first-party source and supported runtime wiring.
- Distinct S1 units: Workers bound to separate task worktrees in one workspace, including tasks in different boards for the same member.
- Inter-S1 disturbance: Independent work can claim overlapping paths or be dispatched before its dependency is ready.
- Attenuating coordination relation: The board exposes scope overlap and the lead assigns one writer, changes scope or adds a dependency. The board enforces dependency order at dispatch.
- Feedback into subsequent S1 behaviour: The lead rewrites the task assignment or waits before dispatch; workers receive the corrected explicit scopes and checkout.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: Conflict evidence changes which operation may run and what it is allowed to write across multiple operational units.

## S3 — Inside-and-now control

- State: A
- Function: Manage current commitments across the lead direction.
- Disturbance / variety regulated: Completion, context pressure and validation failures can require reallocating active work.
- Decisive decision or feedback right: Set concurrency and reassign or redirect blocked tasks while preserving their acceptance criteria.
- Decision owner: The model lead in manager mode.
- Supporting / enforcement mechanisms: Board state, task reports, acceptance receipts, bounded correction budgets and worker context observations.
- Closure path: Scope/status/verification reports return to the lead, which can narrow a task, transfer the lease to a verified successor, correct, block, or dispatch another ready commitment.
- Boundary reachability: The named manager skill and native worker mapping ship with the board and task runtime.
- Why this is / is not agent-owned: The lead owns discretion over continuation and correction. Board limits are deterministic; external authorization remains explicit.
- Evidence: [.agents/skills/gewuyou-team-lead/SKILL.md](https://github.com/GeWuYou/gewuyou-harness/blob/6cfb991f40c98951272d0a5b4d1283239c49aaf4/.agents/skills/gewuyou-team-lead/SKILL.md), [scripts/board.py](https://github.com/GeWuYou/gewuyou-harness/blob/6cfb991f40c98951272d0a5b4d1283239c49aaf4/scripts/board.py), [.agents/skills/gewuyou-team-lead/references/worker-handoff.md](https://github.com/GeWuYou/gewuyou-harness/blob/6cfb991f40c98951272d0a5b4d1283239c49aaf4/.agents/skills/gewuyou-team-lead/references/worker-handoff.md), [scripts/agent_context.py](https://github.com/GeWuYou/gewuyou-harness/blob/6cfb991f40c98951272d0a5b4d1283239c49aaf4/scripts/agent_context.py), [scripts/delivery_queue.py](https://github.com/GeWuYou/gewuyou-harness/blob/6cfb991f40c98951272d0a5b4d1283239c49aaf4/scripts/delivery_queue.py)
- Confidence: Medium
- Caveats: Ordinary user intake and escalated approval alone do not demonstrate a separate complete parent current-control mode.
- Basis: Static inspection of pinned first-party source and supported runtime wiring.
- Whole-system current view: The lead reads one board's requirements, active worker assignments, acceptance, dependencies and blocked/ready states.
- Current-control decision scope: Select task concurrency, repair or transfer current commitments, reorder eligible work and gate delivery against observed evidence.

## S3* — Complementary audit

- State: A
- Function: Corroborate implementation and validation claims by reading the actual task artifact.
- Disturbance / variety regulated: A worker report can misstate scope, implementation ownership or test results.
- Decisive decision or feedback right: Judge whether the pinned checkout and verification evidence support the report and return blocking findings.
- Decision owner: Lead in the separate implementation-review role, or its separately dispatched read-only reviewer.
- Supporting / enforcement mechanisms: Reviewer brief, selected checkout and commit range, path boundaries and actual checks.
- Closure path: Review findings block acceptance and drive worker corrections until re-evaluation or escalation.
- Boundary reachability: The manager skill defines artifact-level verification and registers a read-only reviewer mapping for material diffs.
- Why this is / is not agent-owned: The checked operational claim is decided by an actor other than the implementing worker, who can return findings through the lead.
- Evidence: [.agents/skills/gewuyou-team-lead/SKILL.md](https://github.com/GeWuYou/gewuyou-harness/blob/6cfb991f40c98951272d0a5b4d1283239c49aaf4/.agents/skills/gewuyou-team-lead/SKILL.md), [.agents/skills/gewuyou-team-lead/references/reviewer-brief.md](https://github.com/GeWuYou/gewuyou-harness/blob/6cfb991f40c98951272d0a5b4d1283239c49aaf4/.agents/skills/gewuyou-team-lead/references/reviewer-brief.md), [scripts/agent_adapters.py](https://github.com/GeWuYou/gewuyou-harness/blob/6cfb991f40c98951272d0a5b4d1283239c49aaf4/scripts/agent_adapters.py), [scripts/board.py](https://github.com/GeWuYou/gewuyou-harness/blob/6cfb991f40c98951272d0a5b4d1283239c49aaf4/scripts/board.py)
- Confidence: Medium
- Caveats: The additional reviewer is conditional. The lead's retained implementation must receive independent review.
- Basis: Static inspection of pinned first-party source and supported runtime wiring.
- Claim being audited: The worker's claimed implementation stays in scope and satisfies the stated acceptance.
- Ordinary reporting path: Worker stage/final report and acceptance claims on the board.
- Complementary access path: Inspect changed paths, pinned commit range and source firsthand, and rerun or inspect the actual validation.
- Independence boundary: The worker cannot accept its own work. Material diffs can be inspected by a separately mapped reviewer. When a lead authored prior changes, independent review is required.
- Who acts on findings: The lead reads findings, drives worker correction, and withholds acceptance or escalates after the correction budget.

## S4 — Outside-and-then intelligence

- State: —
- Function: Generate and adopt a future capability change from external evidence.
- Disturbance / variety regulated: Client or workspace shifts can demand different long-run capabilities.
- Decisive decision or feedback right: No shipped qualifying decision path established.
- Decision owner: No in-boundary owner established.
- Supporting / enforcement mechanisms: Evaluation scripts and documentation capture before/after case evidence. Adapter tools register supported clients for current work.
- Closure path: No qualifying return to operation observed.
- Why this is / is not agent-owned: The benchmark and maintenance surfaces do not feed an installed prospective capability decision and deployment loop.
- Evidence: [docs/workflow-evaluation.md](https://github.com/GeWuYou/gewuyou-harness/blob/6cfb991f40c98951272d0a5b4d1283239c49aaf4/docs/workflow-evaluation.md), [scripts/evaluate_workflows.py](https://github.com/GeWuYou/gewuyou-harness/blob/6cfb991f40c98951272d0a5b4d1283239c49aaf4/scripts/evaluate_workflows.py), [docs/skill-authoring.md](https://github.com/GeWuYou/gewuyou-harness/blob/6cfb991f40c98951272d0a5b4d1283239c49aaf4/docs/skill-authoring.md), [.agents/skills/gewuyou-team-lead/SKILL.md](https://github.com/GeWuYou/gewuyou-harness/blob/6cfb991f40c98951272d0a5b4d1283239c49aaf4/.agents/skills/gewuyou-team-lead/SKILL.md)
- Confidence: Medium
- Caveats: This finding is bounded to the installed workflow.
- Basis: Static inspection of pinned first-party source and supported runtime wiring.

### Absence scope

- Surfaces inspected: Workflow evaluation, skill maintenance, adapter mappings, worker continuity and task lifecycle.
- Plausible first-party paths checked: Checked whether measurements trigger a prospective option that is chosen and returned to installed runtime capability.
- Why no material first-party path remains: Workflow evaluation is measurement tooling and worker handoff changes an active commitment. No first-party prospective adoption workflow was established.

## S5 — Policy and identity

- State: —
- Function: Resolve identity and ultimate policy at the assessed recursion.
- Disturbance / variety regulated: Case-specific escalations can reach the limit of delegated authority.
- Decisive decision or feedback right: No shipped qualifying decision path established.
- Decision owner: No in-boundary owner established.
- Supporting / enforcement mechanisms: Task scopes, user-supplied authorization, policy guards, and board decision records.
- Closure path: No qualifying return to operation observed.
- Why this is / is not agent-owned: Escalation and local task authorization address active work. No shipped mechanism settles an ultimate-policy issue and returns a changed governing identity.
- Evidence: [AGENTS.md](https://github.com/GeWuYou/gewuyou-harness/blob/6cfb991f40c98951272d0a5b4d1283239c49aaf4/AGENTS.md), [.agents/skills/gewuyou-team-lead/SKILL.md](https://github.com/GeWuYou/gewuyou-harness/blob/6cfb991f40c98951272d0a5b4d1283239c49aaf4/.agents/skills/gewuyou-team-lead/SKILL.md), [scripts/board.py](https://github.com/GeWuYou/gewuyou-harness/blob/6cfb991f40c98951272d0a5b4d1283239c49aaf4/scripts/board.py), [scripts/delivery_queue.py](https://github.com/GeWuYou/gewuyou-harness/blob/6cfb991f40c98951272d0a5b4d1283239c49aaf4/scripts/delivery_queue.py)
- Confidence: Medium
- Caveats: This finding is bounded to the installed workflow.
- Basis: Static inspection of pinned first-party source and supported runtime wiring.

### Absence scope

- Surfaces inspected: Charter, board decision flow, manager authority, queue admission and policy guard wiring.
- Plausible first-party paths checked: Checked manager limits, user decision fields and lifecycle restrictions.
- Why no material first-party path remains: Authorization is an input, and board decisions resume or block current work. They do not form a policy revision process for the harness.

## Recursion

A member task with an exclusive checkout is an operational lane. The lead regulates one board; cross-board scope reports can inform coordination without conferring authority over other workspaces.

## Variety and escalation

The board gives the lead conflict and readiness information. Correction attempts are bounded, and unresolved acceptance or authorization questions go to the manager.

## Evidence gaps

The documented native workflows and source implementations were inspected. No live subagent, remote CI workflow or external delivery was performed for this assessment.
