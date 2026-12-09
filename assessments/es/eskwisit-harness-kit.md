---
harness_id: eskwisit-harness-kit
project_name: Harness Kit
repository: https://github.com/eskwisit/harness-kit
review_ref: fa81c87786d85e919ad6dc4c500af1e4f62a4e21
reviewed_at: 2026-12-09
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
# Harness Kit

## Review boundary

- System in focus: Installed harness-kit core, superagent, gate and optional notes in a target software repository.
- Purpose and identity: Deliver bounded repository changes through tickets, isolated agents and deterministic proof gates.
- Relevant environment: Target repository, operator request, git state, language/toolchain checks, host model CLI.
- Standard-distribution boundary: Shipped hk commands, worker launchers, worktree/ticket state, gate, roles, bus and optional notes.
- Credited operating / distribution surfaces: Configured Claude or pi hosts, planner, ticket workers, reviewer role, gate and notes plugin; parent ticket commands.
- Adjacent first-party surfaces excluded from ownership: Package developer CI, benchmark tools, test fixtures and arbitrary host extensions.
- First-party operating / deployment modes considered: hk plan/run with Claude or pi, manually added tickets, git or jj, optional notes and separate session bus.
- Recursion level: Target-repository ticket delivery across one run and its persistent ticket board.
- Reviewed revision: fa81c87786d85e919ad6dc4c500af1e4f62a4e21
- Observation date: 2026-12-09
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The hk CLI launches isolated model workers from a ticket board. The model planner supplies role, goal, path globs and dependencies. Runtime serializes overlapping write paths, creates worktrees, retries gate failures, lands proved changes and runs a combined gate. Read-only roles have separate process context and reports with source citations. Optional notes store lessons from corrected gate failures. [packages/superagent/README.md](https://github.com/eskwisit/harness-kit/blob/fa81c87786d85e919ad6dc4c500af1e4f62a4e21/packages/superagent/README.md); [packages/superagent/src/run.ts](https://github.com/eskwisit/harness-kit/blob/fa81c87786d85e919ad6dc4c500af1e4f62a4e21/packages/superagent/src/run.ts); [packages/superagent/src/host.ts](https://github.com/eskwisit/harness-kit/blob/fa81c87786d85e919ad6dc4c500af1e4f62a4e21/packages/superagent/src/host.ts); [packages/superagent/src/store.ts](https://github.com/eskwisit/harness-kit/blob/fa81c87786d85e919ad6dc4c500af1e4f62a4e21/packages/superagent/src/store.ts).

## Operational model

Workers own bounded coding or read-only outcomes. The planner sets ticket scope; the runtime orders ready tickets and enforces proofs. An operator owns current ticket admission and retries through the board. The reviewer produces a separate semantic report but does not automatically veto landing or schedule remediation.

## S1 — Operations

- State: A
- Function: Deliver ticket-scoped code changes or evidence reports.
- Disturbance / variety regulated: Repository changes, failures, tool results and task-specific requirements.
- Decisive decision or feedback right: Select implementation, evidence and corrective action.
- Decision owner: Claude/pi model worker.
- Supporting / enforcement mechanisms: Role/tool constraints, worktree, proof gate, retry and citation check.
- Closure path: Worker acts on ticket; gate or citation result is returned for correction; proved output is landed or report recorded.
- Why this is / is not agent-owned: Model selects the solution; deterministic checks constrain acceptance.
- Evidence: [packages/superagent/src/run.ts](https://github.com/eskwisit/harness-kit/blob/fa81c87786d85e919ad6dc4c500af1e4f62a4e21/packages/superagent/src/run.ts); [packages/superagent/src/host.ts](https://github.com/eskwisit/harness-kit/blob/fa81c87786d85e919ad6dc4c500af1e4f62a4e21/packages/superagent/src/host.ts); [packages/superagent/src/prompt.ts](https://github.com/eskwisit/harness-kit/blob/fa81c87786d85e919ad6dc4c500af1e4f62a4e21/packages/superagent/src/prompt.ts)
- Basis: structural
- Confidence: medium
- Caveats: Static inspection of configured shipped packages; no live provider run.
- Boundary reachability: hk run invokes work and launch with role-specific prompt and tools; retry and landing paths are shipped.

## S2 — Coordination

- State: A
- Function: Prevent incompatible concurrent ticket edits.
- Disturbance / variety regulated: Writers with intersecting file globs can collide when their patches land.
- Decisive decision or feedback right: Choose nonoverlapping ticket paths and dependencies from inspected source.
- Decision owner: Model planner in hk plan; deterministic runtime enforces overlap ordering.
- Supporting / enforcement mechanisms: Path-glob overlap detection, after edges, separate worktrees, combined gate.
- Closure path: Planner selects scopes/dependencies; store adds collision edges for overlapping open writers; run waits for dependencies before launching.
- Why this is / is not agent-owned: Planner owns discretionary scope partition; runtime would still serialize collisions without it but would not produce the same scope partition.
- Evidence: [packages/superagent/src/plan.ts](https://github.com/eskwisit/harness-kit/blob/fa81c87786d85e919ad6dc4c500af1e4f62a4e21/packages/superagent/src/plan.ts); [packages/superagent/src/store.ts](https://github.com/eskwisit/harness-kit/blob/fa81c87786d85e919ad6dc4c500af1e4f62a4e21/packages/superagent/src/store.ts); [packages/superagent/src/run.ts](https://github.com/eskwisit/harness-kit/blob/fa81c87786d85e919ad6dc4c500af1e4f62a4e21/packages/superagent/src/run.ts); [packages/superagent/src/worktree.ts](https://github.com/eskwisit/harness-kit/blob/fa81c87786d85e919ad6dc4c500af1e4f62a4e21/packages/superagent/src/worktree.ts)
- Basis: structural
- Confidence: medium
- Caveats: Static inspection of configured shipped packages; no live provider run.
- Boundary reachability: hk plan explicitly invokes the model with no-shared-files instructions and persists drafts as tickets consumed by hk run.
- Distinct S1 units: Separate writer tickets with individual goals and isolated model processes/worktrees.
- Inter-S1 disturbance: Overlapping write paths create conflicting patches against a shared checkout.
- Attenuating coordination relation: Model planner chooses disjoint file scopes and dependency ordering; overlap function adds serialization for residual clashes.
- Feedback into subsequent S1 behaviour: Tickets carry paths into the worker prompt and after dependencies delay launch; combined gate stops subsequent waves on failure.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The planner specifically chooses partition to avoid shared files, and store detects concrete path overlap rather than simply routing work.

## S3 — Inside-and-now control

- State: P
- Function: Regulate current ticket commitments and capacity across the run.
- Disturbance / variety regulated: Blocked/failed/conflicting tickets, parallel capacity and retry budget.
- Decisive decision or feedback right: Select current admitted tickets, reset failed commitments and choose run-wide capacity and retry limits.
- Decision owner: Operator using hk ticket and hk run.
- Supporting / enforcement mechanisms: Persistent statuses, ticket inspection, ready-wave scheduler, configurable parallel/retries/timeout and proof gate.
- Closure path: Operator reads board and individual proof/report, adds or resets tickets and reruns with selected limits; scheduler consumes returned state.
- Why this is / is not agent-owned: Runtime handles wave scheduling deterministically; planner decomposition alone is not autonomous whole-system regulation.
- Evidence: [packages/superagent/src/commands.ts](https://github.com/eskwisit/harness-kit/blob/fa81c87786d85e919ad6dc4c500af1e4f62a4e21/packages/superagent/src/commands.ts); [packages/superagent/src/run.ts](https://github.com/eskwisit/harness-kit/blob/fa81c87786d85e919ad6dc4c500af1e4f62a4e21/packages/superagent/src/run.ts); [packages/superagent/src/store.ts](https://github.com/eskwisit/harness-kit/blob/fa81c87786d85e919ad6dc4c500af1e4f62a4e21/packages/superagent/src/store.ts)
- Basis: structural
- Confidence: medium
- Caveats: Static inspection of configured shipped packages; no live provider run.
- Boundary reachability: Shipped ticket ls/show/add/reset and run flags expose the current portfolio and returned decisions.
- Whole-system current view: All tickets and status, goal, per-ticket proof/report and failure/conflict note on inspection.
- Current-control decision scope: Current work admission, failed-ticket retry commitment and run-wide concurrency/retry/timeout allocation.

## S3* — Complementary audit

- State: C
- Function: Provide a complementary semantic diff review beyond ordinary gate results.
- Disturbance / variety regulated: Defects not detected by checks or asserted in worker DONE reports.
- Decisive decision or feedback right: Judge uncaught defects from raw diff and source; compose a control response to findings.
- Decision owner: Separate reviewer model judges; closure into corrective tickets is not automatically supplied.
- Supporting / enforcement mechanisms: Planner reviewer-last instruction, fresh reader process, read-only role, citation validation and ticket report.
- Closure path: Reviewer reports defects from source; report is persisted and can be inspected; operator/developer must compose a finding-to-correction path.
- Why this is / is not agent-owned: Semantic review is agentic and complementary, but successful citation validation can mark a defect-containing report done without remediation.
- Evidence: [packages/core/src/roles.ts](https://github.com/eskwisit/harness-kit/blob/fa81c87786d85e919ad6dc4c500af1e4f62a4e21/packages/core/src/roles.ts); [packages/superagent/src/plan.ts](https://github.com/eskwisit/harness-kit/blob/fa81c87786d85e919ad6dc4c500af1e4f62a4e21/packages/superagent/src/plan.ts); [packages/superagent/src/host.ts](https://github.com/eskwisit/harness-kit/blob/fa81c87786d85e919ad6dc4c500af1e4f62a4e21/packages/superagent/src/host.ts); [packages/superagent/src/run.ts](https://github.com/eskwisit/harness-kit/blob/fa81c87786d85e919ad6dc4c500af1e4f62a4e21/packages/superagent/src/run.ts); [packages/superagent/src/citations.ts](https://github.com/eskwisit/harness-kit/blob/fa81c87786d85e919ad6dc4c500af1e4f62a4e21/packages/superagent/src/citations.ts)
- Basis: structural
- Confidence: medium
- Caveats: Static inspection of configured shipped packages; no live provider run.
- Boundary reachability: Shipped planner requests reviewer ticket last; configured reader host launches with fresh context and separate worktree.
- Claim being audited: Correctness of already gated code changes despite worker DONE and passing deterministic checks.
- Ordinary reporting path: Worker completion plus writer proof and combined gate.
- Complementary access path: Reviewer role reads diff/source and is told to report defects that checks cannot find, citing file:line.
- Independence boundary: Separate host process with no saved session; read-only role and no-change proof. Pi bash is not a security sandbox.
- Who acts on findings: Report persists for operator inspection; corrective ticket selection/mandatory review disposition is not wired, so a constructor rather than closed autonomous audit is credited.

## S4 — Outside-and-then intelligence

- State: —
- Function: No distinct external-prospective adaptation function established.
- Disturbance / variety regulated: Recurring local gate failures and repository-specific traps.
- Decisive decision or feedback right: Worker may select a reusable local lesson, but no evidenced external intelligence/option judgment beyond local failure learning.
- Decision owner: Worker and deterministic notes plugin.
- Supporting / enforcement mechanisms: Gate-failure mark, GOTCHA report and path-scoped notes injection.
- Closure path: Corrected gate failure leads to note returned to later workers.
- Why this is / is not agent-owned: This is a real cross-ticket learning loop, but does not establish prospective external modelling and option-to-control conversation.
- Evidence: [packages/superagent/src/prompt.ts](https://github.com/eskwisit/harness-kit/blob/fa81c87786d85e919ad6dc4c500af1e4f62a4e21/packages/superagent/src/prompt.ts); [packages/superagent/src/run.ts](https://github.com/eskwisit/harness-kit/blob/fa81c87786d85e919ad6dc4c500af1e4f62a4e21/packages/superagent/src/run.ts); [packages/notes/src/plugin.ts](https://github.com/eskwisit/harness-kit/blob/fa81c87786d85e919ad6dc4c500af1e4f62a4e21/packages/notes/src/plugin.ts); [packages/notes/src/notes.ts](https://github.com/eskwisit/harness-kit/blob/fa81c87786d85e919ad6dc4c500af1e4f62a4e21/packages/notes/src/notes.ts); [packages/core/src/roles.ts](https://github.com/eskwisit/harness-kit/blob/fa81c87786d85e919ad6dc4c500af1e4f62a4e21/packages/core/src/roles.ts)
- Basis: structural
- Confidence: medium
- Caveats: Static inspection of configured shipped packages; no live provider run.

### Absence scope

- Surfaces inspected: Worker retry, learn hook, notes selection, planner and migrator role.
- Plausible first-party paths checked: GOTCHA cause/fix after gate failure, dependency migration role, manual notes edits.
- Why no material first-party path remains: Learning concerns traps encountered and fixed in current repository work; no separate externally oriented assessment of future changes and adaptation decisions is supplied. Migration role executes assigned tasks, not an external intelligence loop.

## S5 — Policy and identity

- State: —
- Function: No ultimate-policy closure established.
- Disturbance / variety regulated: Role/scope and protected configuration rules.
- Decisive decision or feedback right: No identity-level issue escalation and authoritative decision return.
- Decision owner: Operator authors profile; workers are restricted.
- Supporting / enforcement mechanisms: Profile configuration, role prompts, gate checks and BLOCKED signal.
- Closure path: Task blockers reach ticket board; static policy governs execution.
- Why this is / is not agent-owned: Authored restrictions and task admission/reset are not ultimate policy decisions.
- Evidence: [packages/superagent/src/prompt.ts](https://github.com/eskwisit/harness-kit/blob/fa81c87786d85e919ad6dc4c500af1e4f62a4e21/packages/superagent/src/prompt.ts); [packages/superagent/src/commands.ts](https://github.com/eskwisit/harness-kit/blob/fa81c87786d85e919ad6dc4c500af1e4f62a4e21/packages/superagent/src/commands.ts); [packages/core/src/roles.ts](https://github.com/eskwisit/harness-kit/blob/fa81c87786d85e919ad6dc4c500af1e4f62a4e21/packages/core/src/roles.ts); [harness.json](https://github.com/eskwisit/harness-kit/blob/fa81c87786d85e919ad6dc4c500af1e4f62a4e21/harness.json)
- Basis: structural
- Confidence: medium
- Caveats: Static inspection of configured shipped packages; no live provider run.

### Absence scope

- Surfaces inspected: Role/profile settings, prompt restrictions, ticket commands and gate.
- Plausible first-party paths checked: BLOCKED, profile role edits, protected files and operator decisions.
- Why no material first-party path remains: No shipped identity/ultimate-policy dispute path and returned decision governs future operation; static config and ordinary ticket control are lower-level.

## Recursion

Worker tickets have local discretion and isolated state, but no evidence of recursively complete viable organizations.

## Variety and escalation

Path conflicts are attenuated through scope partition and serialization; proof failures reach workers; blocked tickets and combined gate failures stop progress for operator review. No identity-level escalation loop is established.

## Evidence gaps

Static source assessment; no actual Claude/pi execution or independent semantic review. Notes can alter later behavior but their externally prospective scope is not established; reviewer findings are not automatically fed into correction.

