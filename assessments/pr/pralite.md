---
harness_id: pralite
project_name: Pralite
repository: https://github.com/Nayerim-AI/pralite
review_ref: e2b2545ffa598faa540c753915211d6e8be04c89
reviewed_at: 2026-12-22
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: A
autonomy_s3: C(P)
autonomy_s3_star: A
autonomy_s4: —
autonomy_s5: P
---
# Pralite

## Review boundary

- System in focus: Native goal-driven worker harness, with its goal-specific S1 task units and parent-facing control interface.
- Purpose and identity: Complete user-delegated goals using dependency-aware beads, bounded agent runs, and result review.
- Relevant environment: Workspace files, tool and model endpoints, user goal criteria, parent operator, time and cost limits.
- Standard-distribution boundary: Bun worker runtime, goal manager, bead store, model/tool loop, shipped worker profiles, gateway and dashboard.
- Credited operating / distribution surfaces: Native planner, workers, reviewer, goal control API and profile enforcement.
- Adjacent first-party surfaces excluded from ownership: Personal/chat assistant, independent workspace delegation, group memory and installation release updates do not automatically own functions of one delegated goal.
- First-party operating / deployment modes considered: Native delegated goal, reviewer profile, parent-operated dashboard/API, alternative worker profiles.
- Recursion level: One goal organization; subordinate bead-specific agent runs are operational units.
- Reviewed revision: e2b2545ffa598faa540c753915211d6e8be04c89
- Observation date: 2026-12-22
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Goals have epic beads with child tasks, linked dependencies, per-run models and persisted handoffs, and an explicit review phase. The goal loop checks current state and budget, chooses eligible work, and returns failed verification to new work. Parent control is exposed through the shipped gateway; worker profiles constrain personas and available tools. The chat assistant can delegate to different workspaces, but that higher-recursion surface is not credited here. Evidence: [README.md:24–58](https://github.com/Nayerim-AI/pralite/blob/e2b2545ffa598faa540c753915211d6e8be04c89/README.md#L24-L58); [README.md:112–145](https://github.com/Nayerim-AI/pralite/blob/e2b2545ffa598faa540c753915211d6e8be04c89/README.md#L112-L145); [src/goals.ts:416–471](https://github.com/Nayerim-AI/pralite/blob/e2b2545ffa598faa540c753915211d6e8be04c89/src/goals.ts#L416-L471); [src/gateway.ts:407–421](https://github.com/Nayerim-AI/pralite/blob/e2b2545ffa598faa540c753915211d6e8be04c89/src/gateway.ts#L407-L421).

## Operational model

A model plans concrete child beads and their dependencies against the goal. Distinct bead runs obtain tools and return closure records/handoffs to later runs. A separate reviewer checks the delivered result and its criteria; the goal is completed only after verdict and optional configured command pass. Parent can view progress, change priorities/budget/profile or intervene; no assumption of a live deployed instance.

## S1 — Operations

- State: A
- Function: Execute bounded goal tasks through native agent runs using workspace and evidence tools.
- Disturbance / variety regulated: Task-specific requirements, tool results/errors, incomplete work and resource limits.
- Decisive decision or feedback right: Choose next tool, arguments, investigation and implementation actions, and bead completion/handoff.
- Decision owner: Worker model in the native operational run.
- Supporting / enforcement mechanisms: Tool filtering, model loop, task context, persisted run, bead and budget state.
- Closure path: Model tool selection, accepted execution, appended result or failure, subsequent model call, verified bead close.
- Boundary reachability: Goal loop selects ready bead and invokes the native worker without an external custom agent loop.
- Why this is / is not agent-owned: Model makes task-specific operational decisions; runtime supplies enforcement and records.
- Evidence: [src/goals.ts:562–600](https://github.com/Nayerim-AI/pralite/blob/e2b2545ffa598faa540c753915211d6e8be04c89/src/goals.ts#L562-L600); [src/agent/loop.ts:339–385](https://github.com/Nayerim-AI/pralite/blob/e2b2545ffa598faa540c753915211d6e8be04c89/src/agent/loop.ts#L339-L385); [src/agent/loop.ts:404–445](https://github.com/Nayerim-AI/pralite/blob/e2b2545ffa598faa540c753915211d6e8be04c89/src/agent/loop.ts#L404-L445); [src/agent/tools.ts:128–161](https://github.com/Nayerim-AI/pralite/blob/e2b2545ffa598faa540c753915211d6e8be04c89/src/agent/tools.ts#L128-L161)
- Basis: structural
- Confidence: high
- Caveats: Runtime trace and endpoint credentials not tested.

## S2 — Coordination

- State: A
- Function: Regulate dependencies and handoff interference between child task runs of one goal.
- Disturbance / variety regulated: Running a consumer before prerequisites, conflicting priorities and loss of context between separate tasks.
- Decisive decision or feedback right: Planner creates dependency relations from goal requirements; workers can update dependencies and supply handoffs.
- Decision owner: Native planner model and permitted bead worker models; scheduler enforces the recorded dependency relation.
- Supporting / enforcement mechanisms: Bead dependency graph, readiness filter, priority ordering, persisted handoff and fresh worker context.
- Closure path: Agent records blockers, ready selection skips blocked children, completion changes eligible set, next worker receives task and handoff.
- Boundary reachability: Native goal planning and run loop; supplied bead creation and dependency tools.
- Why this is / is not agent-owned: The dependency relations are selected by agents, not solely a hard-coded queue.
- Distinct S1 units: Separately identified child beads with their own model-driven runs and distinct deliverables.
- Inter-S1 disturbance: Consumers may start before outputs from another child exist or operate without predecessor context.
- Attenuating coordination relation: Agent-selected blocking edge and persisted predecessor handoff.
- Feedback into subsequent S1 behaviour: Closed prerequisite changes readiness and supplies context to the selected downstream worker.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: A dependency expressed between distinct operational tasks directly prevents premature execution until prerequisite closure, and the handoff informs later work.
- Evidence: [src/goals.ts:547–600](https://github.com/Nayerim-AI/pralite/blob/e2b2545ffa598faa540c753915211d6e8be04c89/src/goals.ts#L547-L600); [src/agent/tools.ts:96–127](https://github.com/Nayerim-AI/pralite/blob/e2b2545ffa598faa540c753915211d6e8be04c89/src/agent/tools.ts#L96-L127); [src/agent/tools.ts:145–172](https://github.com/Nayerim-AI/pralite/blob/e2b2545ffa598faa540c753915211d6e8be04c89/src/agent/tools.ts#L145-L172); [src/beads.ts:299–318](https://github.com/Nayerim-AI/pralite/blob/e2b2545ffa598faa540c753915211d6e8be04c89/src/beads.ts#L299-L318); [src/goals.ts:693–705](https://github.com/Nayerim-AI/pralite/blob/e2b2545ffa598faa540c753915211d6e8be04c89/src/goals.ts#L693-L705); [src/goals.ts:416–471](https://github.com/Nayerim-AI/pralite/blob/e2b2545ffa598faa540c753915211d6e8be04c89/src/goals.ts#L416-L471)
- Basis: structural
- Confidence: high
- Caveats: Sequential goal execution does not establish concurrent multi-agent conflict resolution.

## S3 — Inside-and-now control

- State: C(P)
- Function: Whole-goal current commitment, priority and resource intervention.
- Disturbance / variety regulated: Stalled or misprioritized children, spending, insufficient work capacity, changed current instructions.
- Decisive decision or feedback right: Decide pending task priority and commitments with goal-wide state; parent can additionally change budgets, pause/resume and insert work.
- Decision owner: Parent operator in native supervisory mode; user-composed worker control procedure in base mode.
- Supporting / enforcement mechanisms: Goal brief with all child states, blockers and budget; task mutation tools; dashboard/gateway and persisted goal controls.
- Closure path: Goal-wide current state → parent changes priority/budget/commitment or composed agent alters bead priority → persist → next goal selection or resume acts on updated state.
- Boundary reachability: Existing goal prompt plus bead list/update in permitted worker profile; native gateway exposes current status and actions.
- Why this is / is not agent-owned: No native agent supervisor is established that owns ongoing allocation across all children. A constructor path exists using the supplied goal-wide view and priority mutation; it needs explicit supervisory instructions. Fixed budget extension and scheduler are enforcement alone.
- Whole-system current view: Goal brief lists all child status, priority, dependencies, progress and budget; parent state surface includes goal and run data.
- Current-control decision scope: Goal-wide pending priorities and commitments, spend ceiling, pause/resume, change or insert work; not just tool-local choice.
- Evidence: [src/goals.ts:693–707](https://github.com/Nayerim-AI/pralite/blob/e2b2545ffa598faa540c753915211d6e8be04c89/src/goals.ts#L693-L707); [src/harness.ts:219–253](https://github.com/Nayerim-AI/pralite/blob/e2b2545ffa598faa540c753915211d6e8be04c89/src/harness.ts#L219-L253); [src/gateway.ts:203–214](https://github.com/Nayerim-AI/pralite/blob/e2b2545ffa598faa540c753915211d6e8be04c89/src/gateway.ts#L203-L214); [src/gateway.ts:328–343](https://github.com/Nayerim-AI/pralite/blob/e2b2545ffa598faa540c753915211d6e8be04c89/src/gateway.ts#L328-L343); [src/gateway.ts:407–421](https://github.com/Nayerim-AI/pralite/blob/e2b2545ffa598faa540c753915211d6e8be04c89/src/gateway.ts#L407-L421); [src/goals.ts:344–362](https://github.com/Nayerim-AI/pralite/blob/e2b2545ffa598faa540c753915211d6e8be04c89/src/goals.ts#L344-L362); [src/agent/tools.ts:128–145](https://github.com/Nayerim-AI/pralite/blob/e2b2545ffa598faa540c753915211d6e8be04c89/src/agent/tools.ts#L128-L145); [src/beads.ts:299–318](https://github.com/Nayerim-AI/pralite/blob/e2b2545ffa598faa540c753915211d6e8be04c89/src/beads.ts#L299-L318)
- Basis: structural
- Confidence: medium
- Caveats: Base C is a composition path, not evidence of a default working supervisory agent; parent P covers one goal, not an autonomous multi-workspace portfolio.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`C`) | Explicitly instructed worker acting as current-control constructor | Goal-wide progress and pending priority discrepancy | Use goal-wide brief and bead update, then next ready selection reads priority | [src/goals.ts:693–707](https://github.com/Nayerim-AI/pralite/blob/e2b2545ffa598faa540c753915211d6e8be04c89/src/goals.ts#L693-L707); [src/agent/tools.ts:128–145](https://github.com/Nayerim-AI/pralite/blob/e2b2545ffa598faa540c753915211d6e8be04c89/src/agent/tools.ts#L128-L145); [src/beads.ts:299–318](https://github.com/Nayerim-AI/pralite/blob/e2b2545ffa598faa540c753915211d6e8be04c89/src/beads.ts#L299-L318) |
| Parent (`P`) | Goal-owning operator | Current progress, budget and commitments require intervention | Gateway changes persisted priority, budget or inserts work; goal loop resumes using changed state | [src/harness.ts:219–253](https://github.com/Nayerim-AI/pralite/blob/e2b2545ffa598faa540c753915211d6e8be04c89/src/harness.ts#L219-L253); [src/gateway.ts:328–343](https://github.com/Nayerim-AI/pralite/blob/e2b2545ffa598faa540c753915211d6e8be04c89/src/gateway.ts#L328-L343); [src/gateway.ts:407–421](https://github.com/Nayerim-AI/pralite/blob/e2b2545ffa598faa540c753915211d6e8be04c89/src/gateway.ts#L407-L421); [src/goals.ts:416–471](https://github.com/Nayerim-AI/pralite/blob/e2b2545ffa598faa540c753915211d6e8be04c89/src/goals.ts#L416-L471) |

## S3* — Complementary audit

- State: A
- Function: Check the actual outcome against original goal criteria independently of ordinary worker closure.
- Disturbance / variety regulated: Incorrect success reporting, omitted criteria, defects and failed verification.
- Decisive decision or feedback right: Separate reviewer can reject the claimed result; unmet verdict or failed check returns goal to correction.
- Decision owner: Native reviewer model; optional deterministic check is a separate supporting signal.
- Supporting / enforcement mechanisms: Review run, reviewer tool allowlist, direct workspace and diff access, verdict and correction bead creation.
- Closure path: Child completion claims trigger review; reviewer reads actual deliverable or diff and gives verdict; negative verdict/check adds correction work, positive result closes goal.
- Boundary reachability: Native goal loop invokes evaluate and reviewer profile, not a hypothetical external reviewer.
- Why this is / is not agent-owned: Model decides met/unmet against criteria with access beyond worker summaries and can block final closure.
- Claim being audited: Closed child beads and whether the stated goal criteria are actually met.
- Ordinary reporting path: Child status, close reason and recorded handoff.
- Complementary access path: Separate reviewer model run reads files and git diff; optional configured check runs directly on workspace.
- Independence boundary: Distinct review role/session and default reviewer tools do not permit normal code editing; same provider/weights possible, not external audit independence.
- Who acts on findings: Goal manager creates or schedules corrective child work and repeats evaluation.
- Evidence: [src/goals.ts:604–631](https://github.com/Nayerim-AI/pralite/blob/e2b2545ffa598faa540c753915211d6e8be04c89/src/goals.ts#L604-L631); [src/goals.ts:643–661](https://github.com/Nayerim-AI/pralite/blob/e2b2545ffa598faa540c753915211d6e8be04c89/src/goals.ts#L643-L661); [src/goals.ts:693–705](https://github.com/Nayerim-AI/pralite/blob/e2b2545ffa598faa540c753915211d6e8be04c89/src/goals.ts#L693-L705); [src/profiles.ts:77–85](https://github.com/Nayerim-AI/pralite/blob/e2b2545ffa598faa540c753915211d6e8be04c89/src/profiles.ts#L77-L85); [src/agent/tools.ts:645–670](https://github.com/Nayerim-AI/pralite/blob/e2b2545ffa598faa540c753915211d6e8be04c89/src/agent/tools.ts#L645-L670); [src/goals.ts:416–471](https://github.com/Nayerim-AI/pralite/blob/e2b2545ffa598faa540c753915211d6e8be04c89/src/goals.ts#L416-L471)
- Basis: structural
- Confidence: high
- Caveats: Reviewer profile is configurable; default independent access is structural, not a demonstrated correctness guarantee.

## S4 — Outside-and-then intelligence

- State: —
- Function: No demonstrated prospective adaptation of the whole goal organization.
- Disturbance / variety regulated: External future changes requiring new enduring capability, not just current task correction.
- Decisive decision or feedback right: No specific outside-and-then capability adaptation decision with returned operation established.
- Decision owner: No qualifying native or parent mode demonstrated at the goal boundary.
- Supporting / enforcement mechanisms: Memory, web tools, handoffs, followups, current profile adjustments and release updates.
- Closure path: Current information can guide task work and memory may inform later tasks, but no established prospective capability adaptation loop at this recursion.
- Why this is / is not agent-owned: External research is S1 when it serves goal criteria; action following failed review is current control; external installation updates belong to a different recursion.
- Evidence: [README.md:24–58](https://github.com/Nayerim-AI/pralite/blob/e2b2545ffa598faa540c753915211d6e8be04c89/README.md#L24-L58); [README.md:112–145](https://github.com/Nayerim-AI/pralite/blob/e2b2545ffa598faa540c753915211d6e8be04c89/README.md#L112-L145); [src/goals.ts:604–661](https://github.com/Nayerim-AI/pralite/blob/e2b2545ffa598faa540c753915211d6e8be04c89/src/goals.ts#L604-L661); [src/goals.ts:693–707](https://github.com/Nayerim-AI/pralite/blob/e2b2545ffa598faa540c753915211d6e8be04c89/src/goals.ts#L693-L707); [src/gateway.ts:328–343](https://github.com/Nayerim-AI/pralite/blob/e2b2545ffa598faa540c753915211d6e8be04c89/src/gateway.ts#L328-L343); [src/profiles.ts:87–94](https://github.com/Nayerim-AI/pralite/blob/e2b2545ffa598faa540c753915211d6e8be04c89/src/profiles.ts#L87-L94); [src/agent/tools.ts:645–670](https://github.com/Nayerim-AI/pralite/blob/e2b2545ffa598faa540c753915211d6e8be04c89/src/agent/tools.ts#L645-L670)
- Basis: structural
- Confidence: medium
- Caveats: No inference about prospective use of user-composed memory or larger multi-workspace organization.

### Absence scope

- Surfaces inspected: Goal loop, role profiles, memory and handoff, followups, parent gateway, assistant delegation and installation update surface.
- Plausible first-party paths checked: Researcher web tools, persistent memory, followups, goal review corrections, profile switching and software release update.
- Why no material first-party path remains: These supply task execution, current correction or retention and operator maintenance; no function-specific prospective external sensing, adaptation selection and returned new goal capability is demonstrated in scope.

## S5 — Policy and identity

- State: P
- Function: Parent determination of the permitted operational mandate of a goal's agents (e.g. research-only versus coding).
- Disturbance / variety regulated: Conflict between delegated purpose and permissible tool/action authority.
- Decisive decision or feedback right: Select or replace the goal's worker profile defining its role and tool authority, including whether shell/actions are available.
- Decision owner: Goal-owning parent operator; no autonomous ultimate-policy owner shown.
- Supporting / enforcement mechanisms: Named worker profiles with persona/tool allowlist; parent deployment control interface, recorded goal profile and actual tool filtering.
- Closure path: Parent selects mandate → gateway validates worker profile and persists it on goal → later agent run uses goal profile and filtered tool set → subsequent operations subject to returned mandate.
- Boundary reachability: Native profile endpoint and worker profile resolution in goal prompt and run tool selector; not arbitrary repository edits.
- Why this is / is not agent-owned: Parent retains authority to define delegated role/allowed actions; workers execute within selected policy. Ordinary model selection or budgeting alone would not justify P.
- Identity / ultimate-policy issue: Which class of work the subordinate organization is authorized to perform and with what actual action permissions.
- Ultimate authority in each claimed mode: Parent goal owner chooses/changes binding role profile; worker cannot exercise this gateway policy right through its ordinary profile.
- Return-to-operation path: Goal profile persisted, resolved on subsequent native worker run, tool allowlist limits actual callable actions.
- Evidence: [README.md:112–129](https://github.com/Nayerim-AI/pralite/blob/e2b2545ffa598faa540c753915211d6e8be04c89/README.md#L112-L129); [src/gateway.ts:328–337](https://github.com/Nayerim-AI/pralite/blob/e2b2545ffa598faa540c753915211d6e8be04c89/src/gateway.ts#L328-L337); [src/goals.ts:358–362](https://github.com/Nayerim-AI/pralite/blob/e2b2545ffa598faa540c753915211d6e8be04c89/src/goals.ts#L358-L362); [src/goals.ts:669–690](https://github.com/Nayerim-AI/pralite/blob/e2b2545ffa598faa540c753915211d6e8be04c89/src/goals.ts#L669-L690); [src/profiles.ts:77–101](https://github.com/Nayerim-AI/pralite/blob/e2b2545ffa598faa540c753915211d6e8be04c89/src/profiles.ts#L77-L101); [src/agent/loop.ts:268–274](https://github.com/Nayerim-AI/pralite/blob/e2b2545ffa598faa540c753915211d6e8be04c89/src/agent/loop.ts#L268-L274); [src/agent/loop.ts:293–330](https://github.com/Nayerim-AI/pralite/blob/e2b2545ffa598faa540c753915211d6e8be04c89/src/agent/loop.ts#L293-L330); [src/agent/tools.ts:645–670](https://github.com/Nayerim-AI/pralite/blob/e2b2545ffa598faa540c753915211d6e8be04c89/src/agent/tools.ts#L645-L670)
- Basis: structural
- Confidence: medium
- Caveats: Profile scope is bounded to this goal, configurable and not proof of complete sandbox security or broader organizational governance.

## Recursion

One goal is the focal system; distinct child runs carry out operational work and are related through dependencies. The chat assistant and cross-workspace manager are a higher-level environment, not silently credited as goal metasystem closure.

## Variety and escalation

Bead dependencies attenuate inter-task disturbance; budget and run bounds attenuate resource variety; parent may intervene on current work or constrain delegated authority; review can demand corrective work.

## Evidence gaps

Source-only review of the exact pinned revision, no live model runs, dashboard session, adversarial security test or independent semantic audit. The public repository did not declare a license in the inspected tree/package metadata; this record links evidence and does not redistribute source or assert an OSI license.
