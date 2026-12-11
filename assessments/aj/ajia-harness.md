---
harness_id: ajia-harness
project_name: Ajia Harness
repository: https://github.com/TsaiWinky/ajia-harness
review_ref: 7f0ebf37dd94f59e1f7187c677e728fed65dd13f
reviewed_at: 2026-12-11
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: C
autonomy_s3: A(P)
autonomy_s3_star: A
autonomy_s4: —
autonomy_s5: —
---
# Ajia Harness

## Review boundary

- System in focus: The Ajia installation coordinating a set of engineering tasks toward a shared target repository.
- Purpose and identity: Plan, research, implement and integrate sandboxed engineering changes.
- Relevant environment: Antigravity host, operator, local Git repository and official Codex/Claude executors.
- Standard-distribution boundary: Shipped Antigravity coordinator skill and local MCP/daemon, task ledger, worktree manager, verifier, reviewer and Control Tower.
- Credited operating / distribution surfaces: Model-facing coordinator skill; local worker and reviewer bindings; app-authorized merge/rework/continuation.
- Adjacent first-party surfaces excluded from ownership: External CLI internals, target repository governance, provider infrastructure, tests and demonstration assets.
- First-party operating / deployment modes considered: Installed Antigravity plugin with local Codex, default auto-review, coordinator-led rework and authenticated operator approval. Claude write mode is a supported alternate executor.
- Recursion level: One coordinator and its dispatched task portfolio for a target repository.
- Reviewed revision: 7f0ebf37dd94f59e1f7187c677e728fed65dd13f
- Observation date: 2026-12-11
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The Antigravity plugin supplies a coordinator skill and model-facing MCP tools. A localhost daemon persists task records and dispatches unmodified local CLIs in separate Git worktrees. It evaluates build contracts and verification, invokes a read-only reviewer on a specific snapshot, and passes scoped decisions to the coordinator and Control Tower. [README.md:17–23](https://github.com/TsaiWinky/ajia-harness/blob/7f0ebf37dd94f59e1f7187c677e728fed65dd13f/README.md#L17-L23), [README.md:59–80](https://github.com/TsaiWinky/ajia-harness/blob/7f0ebf37dd94f59e1f7187c677e728fed65dd13f/README.md#L59-L80), [skills/ajia-harness/SKILL.md:31–55](https://github.com/TsaiWinky/ajia-harness/blob/7f0ebf37dd94f59e1f7187c677e728fed65dd13f/skills/ajia-harness/SKILL.md#L31-L55), [ajia_harness/task_engine.py:495–566](https://github.com/TsaiWinky/ajia-harness/blob/7f0ebf37dd94f59e1f7187c677e728fed65dd13f/ajia_harness/task_engine.py#L495-L566), [ajia_harness/cli_orchestrator.py:736–759](https://github.com/TsaiWinky/ajia-harness/blob/7f0ebf37dd94f59e1f7187c677e728fed65dd13f/ajia_harness/cli_orchestrator.py#L736-L759)

## Operational model

The coordinator obtains findings as needed, packages a Build Contract and delegates a coding task. A scoped CLI model makes implementation choices and an isolated branch holds its result. The orchestrator routes review, repeated coding or integration, and the dashboard exposes the active portfolio and approval decisions.

## S1 — Operations

- State: A
- Function: Produce repository research and scoped code changes.
- Disturbance / variety regulated: Different codebases, uncertain defects, implementation alternatives and test feedback.
- Decisive decision or feedback right: Choose investigation or editing steps and report the resulting findings or patch.
- Decision owner: Model-backed researchers and coders dispatched by the Ajia coordinator.
- Supporting / enforcement mechanisms: MCP dispatch, isolated worktrees, task records and standard external CLIs.
- Closure path: Worker process emits result and activity. The daemon records candidate changes and returns a report for the coordinator, review or integration.
- Boundary reachability: Shipped skill selects roles and task fields, and the daemon binds the role to a local model process with the required sandbox.
- Why this is / is not agent-owned: The CLI model does the discretionary investigation and implementation while Ajia supplies the concrete job authority and feedback.
- Evidence: [skills/ajia-harness/SKILL.md:31–49](https://github.com/TsaiWinky/ajia-harness/blob/7f0ebf37dd94f59e1f7187c677e728fed65dd13f/skills/ajia-harness/SKILL.md#L31-L49), [ajia_harness/task_engine.py:495–566](https://github.com/TsaiWinky/ajia-harness/blob/7f0ebf37dd94f59e1f7187c677e728fed65dd13f/ajia_harness/task_engine.py#L495-L566), [ajia_harness/worktree_manager.py:156–168](https://github.com/TsaiWinky/ajia-harness/blob/7f0ebf37dd94f59e1f7187c677e728fed65dd13f/ajia_harness/worktree_manager.py#L156-L168), [ajia_harness/cli_orchestrator.py:503–534](https://github.com/TsaiWinky/ajia-harness/blob/7f0ebf37dd94f59e1f7187c677e728fed65dd13f/ajia_harness/cli_orchestrator.py#L503-L534)
- Basis: structural
- Confidence: high
- Caveats: Provider and CLI implementations are external dependencies.

## S2 — Coordination

- State: C
- Function: Control conflicts between independently produced patches when integrating into one Git target.
- Disturbance / variety regulated: Parallel tasks may edit the same tracked files relative to the starting target.
- Decisive decision or feedback right: Choose how to repartition, re-run or revalidate a task after a specific overlapping integration is refused.
- Decision owner: First-party target-merge comparison returns the conflict. Autonomous arbitration and choice of its follow-up must be supplied by the coordinator or operator.
- Supporting / enforcement mechanisms: Per-repository merge lock, distinct worktree snapshots, target-advance path intersection and precision-bound task rework.
- Closure path: The failed integration retains the worktree and escalates the target-conflict reason. Rework or a newly dispatched contract may preserve or repartition patch scope before a fresh review.
- Boundary reachability: The normal auto-merge path calls the repository overlap gate and forwards its reason to the escalation and task rework surfaces.
- Distinct S1 units: Parallel coder tasks with independent worktree patches directed to the same target branch.
- Inter-S1 disturbance: A previous task can advance the shared target and modify a path also changed by the later task.
- Attenuating coordination relation: Compare both path sets under the repository integration lock and refuse the losing merge without overwriting the first result.
- Feedback into subsequent S1 behaviour: The refused task reports the conflict and can be reopened through the rework/dispatch contract. An actor chooses and supplies the remediation.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The gate compares changes from two distinct task baselines at their shared production sink and surfaces a coordination-specific reason.
- Why this is / is not agent-owned: There is a specific first-party conflict return path; no shipped model policy is shown autonomously choosing and validating the partition or integration strategy after this collision.
- Evidence: [ajia_harness/worktree_manager.py:1011–1044](https://github.com/TsaiWinky/ajia-harness/blob/7f0ebf37dd94f59e1f7187c677e728fed65dd13f/ajia_harness/worktree_manager.py#L1011-L1044), [ajia_harness/worktree_manager.py:1050–1074](https://github.com/TsaiWinky/ajia-harness/blob/7f0ebf37dd94f59e1f7187c677e728fed65dd13f/ajia_harness/worktree_manager.py#L1050-L1074), [ajia_harness/cli_orchestrator.py:845–862](https://github.com/TsaiWinky/ajia-harness/blob/7f0ebf37dd94f59e1f7187c677e728fed65dd13f/ajia_harness/cli_orchestrator.py#L845-L862), [skills/ajia-harness/SKILL.md:41–55](https://github.com/TsaiWinky/ajia-harness/blob/7f0ebf37dd94f59e1f7187c677e728fed65dd13f/skills/ajia-harness/SKILL.md#L41-L55)
- Basis: structural
- Confidence: high
- Caveats: Worktree allocation and dependency sequencing alone do not contribute to this grade.

## S3 — Inside-and-now control

- State: A(P)
- Function: Control current commitments and production integration for the scoped engineering portfolio.
- Disturbance / variety regulated: Tasks can diverge from contracts, exceed time, produce failed checks or reach a protected integration decision.
- Decisive decision or feedback right: The coordinator decides which actions to dispatch, resume or rework; the operator makes reserved merge, rejection or review-continuation decisions in the task portfolio.
- Decision owner: Antigravity model acting through the shipped coordinator contract; operator through app-only scoped approval when those integration rights are reserved.
- Supporting / enforcement mechanisms: Task status and decision brief, bounded wait/get/rework, stored approval scope and snapshot validation, model verdict and deterministic policy evaluation.
- Closure path: The current inspection and decision return as a new task, changed worker instruction, continued verification, retained worktree or integrated commit. The resulting status and optional merge notice return to the coordinator and board.
- Boundary reachability: Coordinator work is wired through the distributed skill and MCP; authenticated operator controls reach the dispatcher’s live approval resolver.
- Whole-system current view: List of live/current tasks, task-level verification findings and pending decisions in MCP and the Control Tower for this local task portfolio.
- Current-control decision scope: Dispatch, rework and resumption of scoped commitments; approval, rejection or continuation of a specific contribution entering the shared repo.
- Why this is / is not agent-owned: Model owns discretionary task steering; operator owns reserved integration judgment. Policy predicates and the merge code execute those modes.
- Evidence: [skills/ajia-harness/SKILL.md:29–55](https://github.com/TsaiWinky/ajia-harness/blob/7f0ebf37dd94f59e1f7187c677e728fed65dd13f/skills/ajia-harness/SKILL.md#L29-L55), [ajia_harness/server.py:429–452](https://github.com/TsaiWinky/ajia-harness/blob/7f0ebf37dd94f59e1f7187c677e728fed65dd13f/ajia_harness/server.py#L429-L452), [ajia_harness/server.py:538–572](https://github.com/TsaiWinky/ajia-harness/blob/7f0ebf37dd94f59e1f7187c677e728fed65dd13f/ajia_harness/server.py#L538-L572), [ajia_harness/daemon.py:885–930](https://github.com/TsaiWinky/ajia-harness/blob/7f0ebf37dd94f59e1f7187c677e728fed65dd13f/ajia_harness/daemon.py#L885-L930), [ajia_harness/cli_orchestrator.py:261–295](https://github.com/TsaiWinky/ajia-harness/blob/7f0ebf37dd94f59e1f7187c677e728fed65dd13f/ajia_harness/cli_orchestrator.py#L261-L295), [ajia_harness/cli_orchestrator.py:328–357](https://github.com/TsaiWinky/ajia-harness/blob/7f0ebf37dd94f59e1f7187c677e728fed65dd13f/ajia_harness/cli_orchestrator.py#L328-L357)
- Basis: structural
- Confidence: high
- Caveats: Approval is counted only in the Control Tower’s portfolio control and return loop. No autonomous release governance above this shared target boundary.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Antigravity coordinator model | Worker report, timeout or scoped review finding | Review, dispatch corrected scope or rework in the retained worktree | [skills/ajia-harness/SKILL.md:31–50](https://github.com/TsaiWinky/ajia-harness/blob/7f0ebf37dd94f59e1f7187c677e728fed65dd13f/skills/ajia-harness/SKILL.md#L31-L50), [ajia_harness/task_engine.py:1691–1742](https://github.com/TsaiWinky/ajia-harness/blob/7f0ebf37dd94f59e1f7187c677e728fed65dd13f/ajia_harness/task_engine.py#L1691-L1742) |
| Parent (`P`) | Authenticated Control Tower operator | Pending reserved integration or review decision | Resolve the snapshot-bound gate and affect merge or returned work | [ajia_harness/daemon.py:885–930](https://github.com/TsaiWinky/ajia-harness/blob/7f0ebf37dd94f59e1f7187c677e728fed65dd13f/ajia_harness/daemon.py#L885-L930), [ajia_harness/cli_orchestrator.py:261–295](https://github.com/TsaiWinky/ajia-harness/blob/7f0ebf37dd94f59e1f7187c677e728fed65dd13f/ajia_harness/cli_orchestrator.py#L261-L295), [ajia_harness/cli_orchestrator.py:328–357](https://github.com/TsaiWinky/ajia-harness/blob/7f0ebf37dd94f59e1f7187c677e728fed65dd13f/ajia_harness/cli_orchestrator.py#L328-L357) |

## S3* — Complementary audit

- State: A
- Function: Complementary inspection of the actual coder patch against the production contract.
- Disturbance / variety regulated: Coder reports may omit unauthorized paths, regressions or incomplete changes.
- Decisive decision or feedback right: Select direct diff/file evidence and decide approve, rework, escalate or reject independent of the coder output.
- Decision owner: Separately invoked read-only reviewer model. The dispatcher and authorized operator act on its evidence.
- Supporting / enforcement mechanisms: Worktree diff and snapshot, role sandbox, host checks, structured verdict and bounded rework/merge policy.
- Closure path: The parsed model verdict conditions automatic rework, eligible merge or operator escalation; a rework decision becomes an instruction to the coder.
- Boundary reachability: Default enabled auto-review launches the reviewer as a separate read-only CLI process against the coder worktree; it does not resume the coder thread.
- Claim being audited: A coder patch satisfies the scoped change and does not introduce material issues.
- Ordinary reporting path: Coder final message, activity and verification summaries.
- Complementary access path: Reviewer independently reads the target worktree state and complete diff as needed against the reviewed snapshot.
- Independence boundary: Separate read-only CLI invocation, separate reviewer prompt and direct file evidence. Same provider is possible.
- Who acts on findings: The dispatcher returns rework to the worker or permits eligible merge; escalated decisions go to the operator.
- Why this is / is not agent-owned: The reviewer supplies discretionary judgment beyond deterministic host tests; the dispatcher enforces the result within configured policy.
- Evidence: [ajia_harness/review_policy.py:514–569](https://github.com/TsaiWinky/ajia-harness/blob/7f0ebf37dd94f59e1f7187c677e728fed65dd13f/ajia_harness/review_policy.py#L514-L569), [ajia_harness/review_policy.py:597–639](https://github.com/TsaiWinky/ajia-harness/blob/7f0ebf37dd94f59e1f7187c677e728fed65dd13f/ajia_harness/review_policy.py#L597-L639), [ajia_harness/cli_orchestrator.py:736–759](https://github.com/TsaiWinky/ajia-harness/blob/7f0ebf37dd94f59e1f7187c677e728fed65dd13f/ajia_harness/cli_orchestrator.py#L736-L759), [ajia_harness/cli_orchestrator.py:829–862](https://github.com/TsaiWinky/ajia-harness/blob/7f0ebf37dd94f59e1f7187c677e728fed65dd13f/ajia_harness/cli_orchestrator.py#L829-L862)
- Basis: structural
- Confidence: high
- Caveats: The positive witness is the shipped auto-review path, not a bypassed or manual-only mode.

## S4 — Outside-and-then intelligence

- State: —
- Function: Prospective adjustment of Ajia’s own operational capability was assessed across task, review and configuration surfaces.
- Disturbance / variety regulated: Potential shifts in future requirements, provider behaviour or reusable workflow needs.
- Decisive decision or feedback right: No in-boundary decision route turns prospective external differences into an adopted Ajia capability change.
- Decision owner: Task-specific choices belong to coordinator and workers; static configuration remains user-authored.
- Supporting / enforcement mechanisms: Research role, verification, lifecycle hooks and per-round telemetry.
- Closure path: Research and reviewer feedback change the current target task or its patch. The shipped mechanisms do not select durable changes to the harness’s future operating repertoire.
- Why this is / is not agent-owned: The researcher advises a current build contract; role and hook tuning are general configuration, with no supplied prospective adoption loop.
- Evidence: [skills/ajia-harness/SKILL.md:31–55](https://github.com/TsaiWinky/ajia-harness/blob/7f0ebf37dd94f59e1f7187c677e728fed65dd13f/skills/ajia-harness/SKILL.md#L31-L55), [ajia_harness/review_policy.py:100–129](https://github.com/TsaiWinky/ajia-harness/blob/7f0ebf37dd94f59e1f7187c677e728fed65dd13f/ajia_harness/review_policy.py#L100-L129), [ajia_harness/cli_orchestrator.py:194–217](https://github.com/TsaiWinky/ajia-harness/blob/7f0ebf37dd94f59e1f7187c677e728fed65dd13f/ajia_harness/cli_orchestrator.py#L194-L217), [README.md:99–107](https://github.com/TsaiWinky/ajia-harness/blob/7f0ebf37dd94f59e1f7187c677e728fed65dd13f/README.md#L99-L107)
- Basis: structural
- Confidence: high
- Caveats: The boundary is the released local plugin, not developments made in target repositories or an owner’s custom hooks.

### Absence scope

- Surfaces inspected: Coordinator Plan/Build skill, trusted role configuration, lifecycle hooks, reviewer and per-round records.
- Plausible first-party paths checked: Research-to-dispatch, reviewer-to-rework, developer hook notifications and trusted configuration edits.
- Why no material first-party path remains: The inspected outputs affect current work or record it. No first-party process develops and adopts a durable prospective capability alternative.

## S5 — Policy and identity

- State: —
- Function: Standing governance of who may redefine the harness’s purpose or ultimate authority is assessed at the installation boundary.
- Disturbance / variety regulated: Potential durable conflict over the scope and ownership of the engineering organization.
- Decisive decision or feedback right: No first-party identity or ultimate-policy decision loop was found.
- Decision owner: The app reserves current integration decisions for the operator; configuration is managed externally by the installation owner.
- Supporting / enforcement mechanisms: Trusted per-repository review policy, role configuration, verified snapshot and scope-bound approval.
- Closure path: Current approvals authorize that specific review or merge. Changes to trusted defaults are loaded, but no first-party authority deliberation, delegation-transfer or identity decision process was found.
- Why this is / is not agent-owned: Protected paths and static role defaults enforce the allowed work envelope. The evidenced authority return concerns a current patch, which was assessed under S3.
- Evidence: [ajia_harness/review_policy.py:100–129](https://github.com/TsaiWinky/ajia-harness/blob/7f0ebf37dd94f59e1f7187c677e728fed65dd13f/ajia_harness/review_policy.py#L100-L129), [ajia_harness/review_policy.py:222–245](https://github.com/TsaiWinky/ajia-harness/blob/7f0ebf37dd94f59e1f7187c677e728fed65dd13f/ajia_harness/review_policy.py#L222-L245), [ajia_harness/task_engine.py:1569–1611](https://github.com/TsaiWinky/ajia-harness/blob/7f0ebf37dd94f59e1f7187c677e728fed65dd13f/ajia_harness/task_engine.py#L1569-L1611), [ajia_harness/daemon.py:885–930](https://github.com/TsaiWinky/ajia-harness/blob/7f0ebf37dd94f59e1f7187c677e728fed65dd13f/ajia_harness/daemon.py#L885-L930), [skills/ajia-harness/SKILL.md:51–55](https://github.com/TsaiWinky/ajia-harness/blob/7f0ebf37dd94f59e1f7187c677e728fed65dd13f/skills/ajia-harness/SKILL.md#L51-L55)
- Basis: structural
- Confidence: high
- Caveats: Target repository governance and external organization policy are outside the installed plugin.

### Absence scope

- Surfaces inspected: Trusted policy layers, role configuration, model/app tool visibility, scoped approval and continuation.
- Plausible first-party paths checked: Review-policy override, approval-token authority and current escalation/resolution paths.
- Why no material first-party path remains: Role and policy inputs are bounded defaults. Human authority in the runtime returns to the selected task, with no supplied first-party constitutional or enduring authority-change loop.

## Recursion

Separate coder and researcher sessions operate as scoped production cells. The integrated portfolio has coordination and control at the host/workspace level. No full viable recursion is inferred within each child.

## Variety and escalation

Build contracts and worktree isolation constrain task effects. Drift and conflicts return through explicit escalation or rework. Each change can carry verification and an independent reviewer verdict.

## Evidence gaps

Pinned static source review. No live CLI/provider or Antigravity runs were performed. The exact repeated conflict-recovery choice is deployment-dependent; the fixed merge guard and rework interfaces are source-evidenced.
