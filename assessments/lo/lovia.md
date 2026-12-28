---
harness_id: lovia
project_name: Lovia
repository: https://github.com/cymoo/lovia
review_ref: 6d6714611241c735e5c2da3cd317dd83d3cbc45a
reviewed_at: 2026-12-03
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: —
autonomy_s3: A
autonomy_s3_star: A
autonomy_s4: —
autonomy_s5: —
---

# Lovia

## Review boundary

- System in focus: Bundled lovia web assistant and its delegated task group, with public library construction surfaces considered.
- Purpose and identity: General workspace assistant and agent application framework.
- Relevant environment: User, project workspace, models, external information and configured tools.
- Standard-distribution boundary: Python library and bundled web application.
- Credited operating / distribution surfaces: Default assistant, fresh and forked children, bundled plugins and web task delivery.
- Adjacent first-party surfaces excluded from ownership: Offline developer evaluations, development tests, repository governance.
- First-party operating / deployment modes considered: Library-composed agent, ready-made web assistant, bounded and detached subagents.
- Recursion level: One assistant task group, not all unrelated chats.
- Reviewed revision: 6d6714611241c735e5c2da3cd317dd83d3cbc45a
- Observation date: 2026-12-03
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Runner executes configured agents; web builder installs Todo, Scheduling, Introspection, Goal, optional Memory and default-enabled Subagents. Child model runs receive task prompts and workspace tools. [lovia/runner.py L124-L166](https://github.com/cymoo/lovia/blob/6d6714611241c735e5c2da3cd317dd83d3cbc45a/lovia/runner.py#L124-L166); [lovia/web/builder.py L459-L575](https://github.com/cymoo/lovia/blob/6d6714611241c735e5c2da3cd317dd83d3cbc45a/lovia/web/builder.py#L459-L575).

## Operational model

Parent selects independent tasks, fresh or forked context and child models. Detached child reports wake the parent chat; bounded mode can hold completion to collect outstanding results. Fresh review is specifically distinguished from a fork sharing assumptions.

## S1 — Operations

- State: A
- Function: Execute workspace and information tasks.
- Disturbance / variety regulated: Uncertain task state and external responses.
- Decisive decision or feedback right: Choose tool actions and subsequent model turns.
- Decision owner: Runtime assistant or delegated child.
- Supporting / enforcement mechanisms: Runner, workspace, tools, retry and context policy.
- Closure path: Agent run consumes tool responses and returns task results.
- Boundary reachability: Bundled web assistant and public Runner.
- Why this is / is not agent-owned: Model chooses task actions rather than fixed script.
- Evidence: [lovia/runner.py L124-L166](https://github.com/cymoo/lovia/blob/6d6714611241c735e5c2da3cd317dd83d3cbc45a/lovia/runner.py#L124-L166); [lovia/web/builder.py L520-L575](https://github.com/cymoo/lovia/blob/6d6714611241c735e5c2da3cd317dd83d3cbc45a/lovia/web/builder.py#L520-L575); [lovia/plugins/subagents.py L817-L857](https://github.com/cymoo/lovia/blob/6d6714611241c735e5c2da3cd317dd83d3cbc45a/lovia/plugins/subagents.py#L817-L857).
- Basis: structural
- Confidence: High
- Caveats: No live provider run.

## S2 — Coordination

- State: —
- Function: No distinct conflict attenuation loop for interdependent operating units established.
- Disturbance / variety regulated: Potential concurrent overlapping workspace edits.
- Decisive decision or feedback right: No specific inter-unit conflict resolution right established.
- Decision owner: None established for S2; parent task selection belongs to S3.
- Supporting / enforcement mechanisms: Independent task briefs, concurrency limit, mail and shared workspace.
- Closure path: Parent can redirect work, but no explicit conflict detection and inter-unit coordination feedback.
- Why this is / is not agent-owned: Advice to delegate independent strands avoids coupling rather than implementing a conflict-specific coordination relation.
- Evidence: [lovia/plugins/subagents.py L504-L529](https://github.com/cymoo/lovia/blob/6d6714611241c735e5c2da3cd317dd83d3cbc45a/lovia/plugins/subagents.py#L504-L529); [lovia/plugins/subagents.py L894-L941](https://github.com/cymoo/lovia/blob/6d6714611241c735e5c2da3cd317dd83d3cbc45a/lovia/plugins/subagents.py#L894-L941); [lovia/plugins/subagents.py L986-L1022](https://github.com/cymoo/lovia/blob/6d6714611241c735e5c2da3cd317dd83d3cbc45a/lovia/plugins/subagents.py#L986-L1022).
- Basis: structural
- Confidence: Medium
- Caveats: Developer may implement conflict-specific coordination.

### Absence scope

- Surfaces inspected: Subagents instructions, spawn brief, wait/send/cancel, web builder and workspace mode.
- Plausible first-party paths checked: Independent assignment, shared workspace, scheduling, follow-up, concurrency cap.
- Why no material first-party path remains: Generic supervision and separation of tasks do not expose a distinct feedback relation for inter-S1 conflicts.

## S3 — Inside-and-now control

- State: A
- Function: Control commitments and interventions across the delegated task group.
- Disturbance / variety regulated: Capacity saturation, stalled or incomplete tasks, and misdirected work.
- Decisive decision or feedback right: Select tasks/model, collect reports, redirect and cancel children.
- Decision owner: Parent assistant.
- Supporting / enforcement mechanisms: Registry, concurrency capacity, per-turn running summary and completion feedback.
- Closure path: Parent receives reports, sends constraints or follow-ups, cancels and respawns; children execute revised instructions.
- Boundary reachability: Default web Subagents plugin and library bounded mode.
- Why this is / is not agent-owned: Model selects intervention; registry and cancellation enforce it.
- Evidence: [lovia/web/builder.py L525-L561](https://github.com/cymoo/lovia/blob/6d6714611241c735e5c2da3cd317dd83d3cbc45a/lovia/web/builder.py#L525-L561); [lovia/plugins/subagents.py L1161-L1223](https://github.com/cymoo/lovia/blob/6d6714611241c735e5c2da3cd317dd83d3cbc45a/lovia/plugins/subagents.py#L1161-L1223); [lovia/plugins/subagents.py L1261-L1327](https://github.com/cymoo/lovia/blob/6d6714611241c735e5c2da3cd317dd83d3cbc45a/lovia/plugins/subagents.py#L1261-L1327); [lovia/plugins/subagents.py L1331-L1345](https://github.com/cymoo/lovia/blob/6d6714611241c735e5c2da3cd317dd83d3cbc45a/lovia/plugins/subagents.py#L1331-L1345); [lovia/web/subagents.py L66-L82](https://github.com/cymoo/lovia/blob/6d6714611241c735e5c2da3cd317dd83d3cbc45a/lovia/web/subagents.py#L66-L82).
- Basis: structural
- Confidence: High
- Caveats: User approves sensitive operations, not a separately established group-control mode.
- Whole-system current view: All running children in task registry; reports, timeout and completion status are returned.
- Current-control decision scope: Task allocation, child model, follow-up, cancellation, collection of results.

## S3* — Complementary audit

- State: A
- Function: Independent judgment of work via explicitly supported fresh review/check delegation.
- Disturbance / variety regulated: Shared assumptions and overlooked defects in ordinary task outputs.
- Decisive decision or feedback right: Parent selects independent review; fresh reviewer investigates and judges work rather than inheriting the producing conversation.
- Decision owner: Fresh review agent for judgment, parent for corrective action.
- Supporting / enforcement mechanisms: Fresh context mode, separate child session, workspace tools, report delivery.
- Closure path: Fresh reviewer independently inspects task evidence; report arrives in parent chat, which can act or delegate follow-up.
- Boundary reachability: Built-in default web child and explicit fresh review instructions.
- Why this is / is not agent-owned: The native prompt and schema explicitly distinguish independent judgment from shared-assumption forks; reviewer determines findings.
- Evidence: [lovia/plugins/subagents.py L504-L514](https://github.com/cymoo/lovia/blob/6d6714611241c735e5c2da3cd317dd83d3cbc45a/lovia/plugins/subagents.py#L504-L514); [lovia/plugins/subagents.py L894-L941](https://github.com/cymoo/lovia/blob/6d6714611241c735e5c2da3cd317dd83d3cbc45a/lovia/plugins/subagents.py#L894-L941); [lovia/plugins/subagents.py L817-L878](https://github.com/cymoo/lovia/blob/6d6714611241c735e5c2da3cd317dd83d3cbc45a/lovia/plugins/subagents.py#L817-L878); [lovia/web/builder.py L525-L561](https://github.com/cymoo/lovia/blob/6d6714611241c735e5c2da3cd317dd83d3cbc45a/lovia/web/builder.py#L525-L561); [lovia/web/subagents.py L66-L82](https://github.com/cymoo/lovia/blob/6d6714611241c735e5c2da3cd317dd83d3cbc45a/lovia/web/subagents.py#L66-L82).
- Basis: structural
- Confidence: Medium
- Caveats: Optional agent-selected audit, not mandatory or security-isolated; no independent runtime test.
- Claim being audited: Correctness of work or check requested by parent.
- Ordinary reporting path: Original worker result and parent conversation.
- Complementary access path: Fresh child with workspace tools and independent task brief.
- Independence boundary: Separate conversation; no inherited parent transcript in fresh mode, unlike fork.
- Who acts on findings: Parent assistant can revise work, send follow-up or spawn new task.

## S4 — Outside-and-then intelligence

- State: —
- Function: No distinct prospective organizational capability adaptation loop established.
- Disturbance / variety regulated: Changing future task requirements and capabilities.
- Decisive decision or feedback right: No native prospective adaptation decision beyond retaining facts and user corrections.
- Decision owner: None established for S4.
- Supporting / enforcement mechanisms: Memory notes, archive retrieval, external search, scheduling, settings and introspection.
- Closure path: Notes return as context, but no native future capability option selection and adoption mechanism demonstrated.
- Why this is / is not agent-owned: Remembering stable facts and preferences does not itself establish a future-facing organizational adaptation loop.
- Evidence: [lovia/plugins/memory/plugin.py L557-L589](https://github.com/cymoo/lovia/blob/6d6714611241c735e5c2da3cd317dd83d3cbc45a/lovia/plugins/memory/plugin.py#L557-L589); [lovia/plugins/memory/plugin.py L1013-L1041](https://github.com/cymoo/lovia/blob/6d6714611241c735e5c2da3cd317dd83d3cbc45a/lovia/plugins/memory/plugin.py#L1013-L1041); [lovia/web/introspection.py L1-L12](https://github.com/cymoo/lovia/blob/6d6714611241c735e5c2da3cd317dd83d3cbc45a/lovia/web/introspection.py#L1-L12); [lovia/web/builder.py L498-L524](https://github.com/cymoo/lovia/blob/6d6714611241c735e5c2da3cd317dd83d3cbc45a/lovia/web/builder.py#L498-L524).
- Basis: structural
- Confidence: Medium
- Caveats: Memory can modify future behavior; not credited as S4 without distinct prospective capability decision.

### Absence scope

- Surfaces inspected: Memory tools, archive hook, introspection, scheduling, skills and default builder.
- Plausible first-party paths checked: User corrections to notes, external search, future scheduled tasks, config changes and offline eval.
- Why no material first-party path remains: No native coupling of future environmental assessment to a selected change in operational capability; external composition possible.

## S5 — Policy and identity

- State: —
- Function: No established ultimate-policy adjudication loop.
- Disturbance / variety regulated: Potential conflict over identity and governing policy.
- Decisive decision or feedback right: No distinct identity-level adjudication evidenced.
- Decision owner: None established for S5.
- Supporting / enforcement mechanisms: User-owned goal, approval controls, static permissions and settings.
- Closure path: Goal continuation and approval return to current task, not identity-level policy reconciliation.
- Why this is / is not agent-owned: User task objective and sensitive-action approval are not ultimate organizational policy.
- Evidence: [lovia/web/goal.py L77-L104](https://github.com/cymoo/lovia/blob/6d6714611241c735e5c2da3cd317dd83d3cbc45a/lovia/web/goal.py#L77-L104); [lovia/web/goal.py L137-L171](https://github.com/cymoo/lovia/blob/6d6714611241c735e5c2da3cd317dd83d3cbc45a/lovia/web/goal.py#L137-L171); [lovia/web/approvals.py L75-L114](https://github.com/cymoo/lovia/blob/6d6714611241c735e5c2da3cd317dd83d3cbc45a/lovia/web/approvals.py#L75-L114); [lovia/guardrails.py L202-L227](https://github.com/cymoo/lovia/blob/6d6714611241c735e5c2da3cd317dd83d3cbc45a/lovia/guardrails.py#L202-L227).
- Basis: structural
- Confidence: Medium
- Caveats: External human governance not assessed.

### Absence scope

- Surfaces inspected: Goal plugin, approval registry, guardrails, user config and ask_human.
- Plausible first-party paths checked: Blocked goals, approvals, user instructions and settings.
- Why no material first-party path remains: These resolve task scope and permission, not a demonstrated ultimate-policy conflict and operational return.

## Recursion

Fresh and forked task agents are distinct operational units; default children cannot spawn recursively.

## Variety and escalation

Capacity bounds and parent cancellation attenuate operational overload; goal and permission controls return task-level decisions. Independent fresh reviews address epistemic variety.

## Evidence gaps

Static frozen-source inspection only. No live execution, audit effectiveness, or security claim. Developer eval judge is not credited as runtime audit.
