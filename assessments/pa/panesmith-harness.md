---
harness_id: panesmith-harness
project_name: Panesmith Harness
repository: https://github.com/astaldo-dev/harness
review_ref: 6df8ce4c084404ee91370f5e69ef42c116fa05ec
reviewed_at: 2026-12-08
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: —
autonomy_s3: A(P)
autonomy_s3_star: A
autonomy_s4: —
autonomy_s5: —
---

# Panesmith Harness

## Review boundary

- System in focus: Panesmith's installed task workflow, including its first-party CLI, panels and registered model roles.
- Purpose and identity: Deliver specified software changes through implementation, verification and owner acceptance.
- Relevant environment: Panesmith host, a configured Claude Code adapter, Git repositories, and an owner.
- Standard-distribution boundary: Repository-shipped Python workflow, role definitions and Panesmith apps. The desktop host, model implementation and supplier governance are external.
- Credited operating / distribution surfaces: CLI, task store, task phase handlers, Claude adapter wiring, panel, and lead/worker/reviewer roles.
- Adjacent first-party surfaces excluded from ownership: Tests and app bundle tooling, and governance of the hosting desktop product.
- First-party operating / deployment modes considered: Installed Claude-backed background-task mode and the normal attached lead mode. The manual/no-autostart path supplies no additional ownership.
- Recursion level: One installed portfolio of lead and task lanes.
- Reviewed revision: [6df8ce4c084404ee91370f5e69ef42c116fa05ec](https://github.com/astaldo-dev/harness/tree/6df8ce4c084404ee91370f5e69ef42c116fa05ec)
- Observation date: 2026-12-08
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The task state machine persists the spec, current phase, review feedback, iteration, worktree and role sessions. The installed adapter starts model actors in the lead terminal or cleanly launched task sessions. The owner sees the task portfolio and flags in the panel and can return a task to active work.

## Operational model

A lead scopes work with the owner. Worker sessions implement and hand over changes, independent reviewer sessions inspect the artifact against the spec, and corrective decisions return to a new worker iteration. The owner decides completion and can send accepted work back for further changes.

## S1 — Operations

- State: A
- Function: Implement a scoped change in the assigned worktree.
- Disturbance / variety regulated: Variation in the codebase, tests and task requirements.
- Decisive decision or feedback right: Choose implementation and evidence of task completion before delivery.
- Decision owner: Worker model in the task session.
- Supporting / enforcement mechanisms: The CLI creates one worktree and launches the registered worker with the task spec and iteration.
- Closure path: The worker inspects, changes, tests and commits the task branch, then advances it to delivery.
- Boundary reachability: A working-phase transition calls the installed worker adapter using the pinned task context.
- Why this is / is not agent-owned: The worker chooses the implementation and checks under the supplied spec. The owner retains ultimate acceptance.
- Evidence: [roles/worker.md](https://github.com/astaldo-dev/harness/blob/6df8ce4c084404ee91370f5e69ef42c116fa05ec/roles/worker.md), [harness/tasks.py](https://github.com/astaldo-dev/harness/blob/6df8ce4c084404ee91370f5e69ef42c116fa05ec/harness/tasks.py#L91-L162), [harness/background.py](https://github.com/astaldo-dev/harness/blob/6df8ce4c084404ee91370f5e69ef42c116fa05ec/harness/background.py#L31-L54), [harness/agents.py](https://github.com/astaldo-dev/harness/blob/6df8ce4c084404ee91370f5e69ef42c116fa05ec/harness/agents.py#L105-L139)
- Confidence: Medium
- Caveats: Static evidence covers the shipped Claude-backed mode with task autostart.
- Basis: Static inspection of pinned first-party source and supported runtime wiring.

## S2 — Coordination

- State: —
- Function: Attenuate interference among worker lanes.
- Disturbance / variety regulated: Different tasks can affect overlapping product contracts.
- Decisive decision or feedback right: No shipped function-specific judgment located.
- Decision owner: No in-boundary owner established.
- Supporting / enforcement mechanisms: Worktree separation, session tracking and file locks.
- Closure path: No function-specific return loop found.
- Why this is / is not agent-owned: Isolation and common phase sequencing prevent local state races without a feedback relation that reconciles conflicts between workers.
- Evidence: [harness/tasks.py](https://github.com/astaldo-dev/harness/blob/6df8ce4c084404ee91370f5e69ef42c116fa05ec/harness/tasks.py#L54-L71), [harness/store.py](https://github.com/astaldo-dev/harness/blob/6df8ce4c084404ee91370f5e69ef42c116fa05ec/harness/store.py), [roles/lead.md](https://github.com/astaldo-dev/harness/blob/6df8ce4c084404ee91370f5e69ef42c116fa05ec/roles/lead.md)
- Confidence: Medium
- Caveats: An owner may still coordinate tasks manually outside the installed workflow.
- Basis: Static inspection of pinned first-party source and supported runtime wiring.

### Absence scope

- Surfaces inspected: Worktree creation, store/lock, lead planning, reviewer loop and Git panels.
- Plausible first-party paths checked: Checked deterministic branch/worktree separation and whether lead status or review reconciles peer changes.
- Why no material first-party path remains: Planning creates lanes and review concerns one branch/spec. No shipped inter-worker clash detection and behaviour-changing reconciliation was found.

## S3 — Inside-and-now control

- State: A(P)
- Function: Steer active task commitments across an installed lead portfolio.
- Disturbance / variety regulated: Blocked work, unanswered questions and choices to continue or end reviewed work.
- Decisive decision or feedback right: Resolve a blocked task with an answer and restart the worker, or settle the intervention through the owner.
- Decision owner: Lead model for bounded recovery; owner for acceptance and renewed commitment.
- Supporting / enforcement mechanisms: The task store records flagged work. CLI phase transitions and panel actions persist and apply returned decisions.
- Closure path: The lead reads portfolio status, resolves ordinary task flags and relaunches `working` with an answer. The owner can choose another iteration from the panel; its note becomes input to the relaunched worker.
- Boundary reachability: Both role-based recovery and the owner panel are installed paths. A working transition calls the current adapter after persisting the note.
- Why this is / is not agent-owned: The autonomous lead controls ordinary recovery. The owner controls whether reviewed work is closed or assigned another active iteration.
- Evidence: [roles/lead.md](https://github.com/astaldo-dev/harness/blob/6df8ce4c084404ee91370f5e69ef42c116fa05ec/roles/lead.md), [harness/tasks.py](https://github.com/astaldo-dev/harness/blob/6df8ce4c084404ee91370f5e69ef42c116fa05ec/harness/tasks.py#L136-L162), [src/panel/main.py](https://github.com/astaldo-dev/harness/blob/6df8ce4c084404ee91370f5e69ef42c116fa05ec/src/panel/main.py#L209-L238), [harness/store.py](https://github.com/astaldo-dev/harness/blob/6df8ce4c084404ee91370f5e69ef42c116fa05ec/harness/store.py#L590-L625)
- Confidence: Medium
- Caveats: The current-control claim is scoped to task commitments in this installation.
- Basis: Static inspection of pinned first-party source and supported runtime wiring.
- Whole-system current view: The lead reads task portfolio status; the parent sees the panel across accepted and active task phases.
- Current-control decision scope: Clear blockers and reissue work with a new instruction, or end/renew commitments after independent review.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Lead model | A task flags a blocker the lead may resolve | The answer is persisted and the worker starts another turn | Lead role and phase handler |
| Parent (`P`) | Workspace owner | Portfolio panel shows reviewed work awaiting disposition | The owner closes it or starts another worker iteration with a specific instruction | Panel action and phase handler |

## S3* — Complementary audit

- State: A
- Function: Check the worker's delivered artifact against the agreed spec through a separate model session.
- Disturbance / variety regulated: Incomplete, incorrect or unsubstantiated worker completion claims.
- Decisive decision or feedback right: Select what evidence to inspect and whether to reject or approve the artifact.
- Decision owner: Reviewer model in a separate task session.
- Supporting / enforcement mechanisms: The role is installed with edits disabled and receives a base/branch comparison, spec and task identity.
- Closure path: Delivery starts a reviewer. Its check can return findings to an automatically restarted worker. An approval records findings for the owner.
- Boundary reachability: The delivery phase starts the reviewer separately from the worker through the normal adapter.
- Why this is / is not agent-owned: The reviewer judges the evidence and can directly cause another iteration. The worker cannot provide its own review just by signalling delivery.
- Evidence: [roles/reviewer.md](https://github.com/astaldo-dev/harness/blob/6df8ce4c084404ee91370f5e69ef42c116fa05ec/roles/reviewer.md), [harness/tasks.py](https://github.com/astaldo-dev/harness/blob/6df8ce4c084404ee91370f5e69ef42c116fa05ec/harness/tasks.py#L91-L162), [harness/background.py](https://github.com/astaldo-dev/harness/blob/6df8ce4c084404ee91370f5e69ef42c116fa05ec/harness/background.py#L31-L54), [harness/agents.py](https://github.com/astaldo-dev/harness/blob/6df8ce4c084404ee91370f5e69ef42c116fa05ec/harness/agents.py#L55-L97)
- Confidence: Medium
- Caveats: The reviewer reads the same worktree; session and role separation are visible, and no stronger operating-system read-only guarantee is inferred.
- Basis: Static inspection of pinned first-party source and supported runtime wiring.
- Claim being audited: The changed task branch satisfies its frozen spec.
- Ordinary reporting path: Worker signals `delivery` from its implementation session.
- Complementary access path: Review session reads the spec and base-to-branch diff, and can request evidence from the actual checkout.
- Independence boundary: Distinct spawned role and session, without the worker's ordinary implementation context; installed role disables editing tools.
- Who acts on findings: A reviewer rejection launches the worker with its findings. Reviewer approval goes to the owner.

## S4 — Outside-and-then intelligence

- State: —
- Function: Adapt future harness capabilities to external change.
- Disturbance / variety regulated: New constraints can affect later tasks.
- Decisive decision or feedback right: No shipped function-specific judgment located.
- Decision owner: No in-boundary owner established.
- Supporting / enforcement mechanisms: Owner notes, spec editing and task reopen.
- Closure path: No function-specific return loop found.
- Why this is / is not agent-owned: Changing the work to do and repeating delivery address current tasks. There is no prospective capability decision and adoption workflow.
- Evidence: [roles/lead.md](https://github.com/astaldo-dev/harness/blob/6df8ce4c084404ee91370f5e69ef42c116fa05ec/roles/lead.md), [harness/tasks.py](https://github.com/astaldo-dev/harness/blob/6df8ce4c084404ee91370f5e69ef42c116fa05ec/harness/tasks.py#L164-L209), [src/notes/main.py](https://github.com/astaldo-dev/harness/blob/6df8ce4c084404ee91370f5e69ef42c116fa05ec/src/notes/main.py)
- Confidence: Medium
- Caveats: An owner can manually change the installed roles.
- Basis: Static inspection of pinned first-party source and supported runtime wiring.

### Absence scope

- Surfaces inspected: Lead planning, notes, iteration/reopen and configurable role files.
- Plausible first-party paths checked: Checked whether owner notes or iteration outcomes automatically lead to a capability proposal and deployment.
- Why no material first-party path remains: The workflow routes notes into task work, and configurable roles supply static instructions without a returned adaptation decision.

## S5 — Policy and identity

- State: —
- Function: Decide ultimate identity and policy exceptions.
- Disturbance / variety regulated: The assigned roles can face authority conflicts or unanticipated demands.
- Decisive decision or feedback right: No shipped function-specific judgment located.
- Decision owner: No in-boundary owner established.
- Supporting / enforcement mechanisms: Owner-only acceptance, role templates and installed host settings.
- Closure path: No function-specific return loop found.
- Why this is / is not agent-owned: Task acceptance and configured role permissions are existing boundaries; no ultimate-policy dispute and returned identity decision is wired.
- Evidence: [roles/lead.md](https://github.com/astaldo-dev/harness/blob/6df8ce4c084404ee91370f5e69ef42c116fa05ec/roles/lead.md), [harness/cli.py](https://github.com/astaldo-dev/harness/blob/6df8ce4c084404ee91370f5e69ef42c116fa05ec/harness/cli.py#L286-L332), [harness/agents.py](https://github.com/astaldo-dev/harness/blob/6df8ce4c084404ee91370f5e69ef42c116fa05ec/harness/agents.py#L55-L97)
- Confidence: Medium
- Caveats: Owner authority over host settings is outside this workflow.
- Basis: Static inspection of pinned first-party source and supported runtime wiring.

### Absence scope

- Surfaces inspected: Owner/lead controls, task authority checks and installation of role instructions.
- Plausible first-party paths checked: Checked owner closure/reopen, access for role modifications and escalation questions.
- Why no material first-party path remains: A task flag requests guidance for current delivery. The shipped workflow has no process for resolving and returning ultimate-policy changes.

## Recursion

Each worktree hosts one scoped operational worker lane. The lead and panel look across lanes, while reviewers inspect individual deliveries.

## Variety and escalation

Worktrees contain implementation changes. Task flags pass unanswered questions to the lead and owner. Review objections become worker iteration input.

## Evidence gaps

The pinned source shows wiring and return paths. No live Claude Code or Panesmith session was executed.
