---
harness_id: strix
project_name: Strix
repository: https://github.com/usestrix/strix
review_ref: 1435efc26a73d0fcf7f8f2e572c610980716d71d
reviewed_at: 2026-12-27
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: A
autonomy_s3: A(P)
autonomy_s3_star: A
autonomy_s4: —
autonomy_s5: —
---

# Strix

## Review boundary

- System in focus: One local Strix review with a root agent, its working agents and one shared report.
- Purpose and identity: Produce a documented assessment within the scope set by the commissioning user.
- Relevant environment: The material under review, available evidence, inference provider, time and cost limits, and the commissioning user.
- Standard-distribution boundary: The distributed Python client, its local coordinator, terminal interfaces and bundled review instructions. External inference and the remote service behind the cloud client are outside this review.
- Credited operating / distribution surfaces: The runner and agent factory, per-agent sessions, graph and reporting interfaces, shipped coordination and review rules, and the interactive terminal controller.
- Adjacent first-party surfaces excluded from ownership: Repository development instructions, benchmarks, unit-test doubles, release infrastructure and the downstream project accepting a change.
- First-party operating / deployment modes considered: Unattended local execution and operator-directed terminal sessions. The separate review of changes requires a source-backed assignment.
- Recursion level: One assignment as a whole. A delegated unit counts only where it can decide how to resolve a distinct piece of that assignment.
- Reviewed revision: [1435efc26a73d0fcf7f8f2e572c610980716d71d](https://github.com/usestrix/strix/tree/1435efc26a73d0fcf7f8f2e572c610980716d71d).
- Observation date: 2026-12-27
- Generated Profile version: `0.2.4`
- Generated Methodology version: `0.3.8`
- Current Profile version: `0.2.4`
- Current Methodology version: `0.3.8`

## Repository architecture

The runner supplies a root agent with a shared coordinator and a factory for children. Each agent has its own conversation state. The coordinator tracks parentage, liveness and mailboxes. The report and coverage ledger outlive individual turns. The terminal client binds its controls to the coordinator that runs the assignment.

Budget hooks can park work without making a decision about which commitments still matter. The terminal operator and the root can each intervene, with different information and authority.

## Operational model

A child can return a completed assessment, a remaining question or a correction. The root reconciles these returns against all outstanding work. In a source-backed review a second agent can decide whether a proposed change is adequately supported after the underlying report has already been accepted.

## S1 — Operations

- State: A
- Function: Resolve a bounded work item and return an accountable result.
- Disturbance / variety regulated: Evidence changes during a review, and a child can finish with questions still open.
- Decisive decision or feedback right: Choose the next action after an observation and decide what result or unresolved work to return.
- Decision owner: The model-backed worker for its assignment. The root owns the final synthesis.
- Supporting / enforcement mechanisms: The runner schedules turns, persists conversation history and routes completion records.
- Closure path: The next turn receives the resulting session state. A child returns its conclusion to the parent, which can pursue open items.
- Why this is / is not agent-owned: A session and a turn limit cannot decide whether a partial result is sufficient. The agent makes that judgment.
- Boundary reachability: The local runner builds the root, registers its child factory and enters the same execution loop used by delegated agents.
- Evidence: [root construction](https://github.com/usestrix/strix/blob/1435efc26a73d0fcf7f8f2e572c610980716d71d/strix/core/runner.py#L631-L667), [runner entry](https://github.com/usestrix/strix/blob/1435efc26a73d0fcf7f8f2e572c610980716d71d/strix/core/runner.py#L794-L808), [child instantiation](https://github.com/usestrix/strix/blob/1435efc26a73d0fcf7f8f2e572c610980716d71d/strix/core/execution.py#L400-L480), [turn lifecycle](https://github.com/usestrix/strix/blob/1435efc26a73d0fcf7f8f2e572c610980716d71d/strix/core/execution.py#L584-L695), [per-agent session](https://github.com/usestrix/strix/blob/1435efc26a73d0fcf7f8f2e572c610980716d71d/strix/core/sessions.py#L43-L56), [completion contract](https://github.com/usestrix/strix/blob/1435efc26a73d0fcf7f8f2e572c610980716d71d/strix/tools/agents_graph/tools.py#L621-L678).
- Basis: structural
- Confidence: high
- Caveats: Transport errors and budget exhaustion can preempt an agent decision.

## S2 — Coordination

- State: A
- Function: Keep parallel workers from duplicating coverage or reopening settled items.
- Disturbance / variety regulated: Workers share a mutable ledger and can independently take responsibility for the same unresolved item.
- Decisive decision or feedback right: Decide whether an existing worker already covers the work and redirect the overlap.
- Decision owner: The root agent, in consultation with active workers.
- Supporting / enforcement mechanisms: The graph exposes assignments and status. Mailboxes wake recipients and persist messages in their sessions.
- Closure path: A worker receives the revised assignment on its next turn and updates the existing coverage entry.
- Why this is / is not agent-owned: The graph alone makes no decision about whether two assignments mean the same thing.
- Boundary reachability: The factory registers graph controls and the prompt renderer loads coordination instructions for the root.
- Distinct S1 units: Parallel children with separately owned review outputs.
- Inter-S1 disturbance: An existing resolution can appear beside a stale outstanding entry, causing duplicate work.
- Attenuating coordination relation: The root checks the live roster, reconciles existing entries and assigns a single follow-up.
- Feedback into subsequent S1 behaviour: A delivered adjustment enters the recipient session. A terminal recipient can refuse delivery, so the sender receives an explicit failure.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: Both the overlap check and the rule to amend the original entry address this particular collision.
- Evidence: [root binding](https://github.com/usestrix/strix/blob/1435efc26a73d0fcf7f8f2e572c610980716d71d/strix/agents/prompt.py#L53-L67), [graph capabilities](https://github.com/usestrix/strix/blob/1435efc26a73d0fcf7f8f2e572c610980716d71d/strix/agents/factory.py#L751-L755), [shared ledger rule](https://github.com/usestrix/strix/blob/1435efc26a73d0fcf7f8f2e572c610980716d71d/strix/skills/coordination/root_agent.md#L41-L46), [overlap and reassignment](https://github.com/usestrix/strix/blob/1435efc26a73d0fcf7f8f2e572c610980716d71d/strix/skills/coordination/root_agent.md#L82-L101), [delivery semantics](https://github.com/usestrix/strix/blob/1435efc26a73d0fcf7f8f2e572c610980716d71d/strix/tools/agents_graph/tools.py#L171-L196), [mailbox to session](https://github.com/usestrix/strix/blob/1435efc26a73d0fcf7f8f2e572c610980716d71d/strix/core/agents.py#L591-L618), [reachable worker tests](https://github.com/usestrix/strix/blob/1435efc26a73d0fcf7f8f2e572c610980716d71d/tests/test_agent_graph_coordination.py#L63-L124).
- Basis: structural
- Confidence: high
- Caveats: Coordination depends on agent compliance. It does not provide transactional exclusion.

## S3 — Inside-and-now control

- State: A(P)
- Function: Revise the active portfolio of work for one review.
- Disturbance / variety regulated: Some commitments have lost relevance while others still require follow-up under a shared spending limit.
- Decisive decision or feedback right: Continue, redirect or end commitments in light of the whole assignment.
- Decision owner: The root in ordinary autonomous operation. The commissioning operator owns an explicit live intervention in an interactive session.
- Supporting / enforcement mechanisms: The roster, report ledger, shared usage counters and cancellation routines implement the chosen intervention.
- Closure path: The root or operator revises active work. Affected agents are stopped or receive new instructions. The roster then reflects the result.
- Why this is / is not agent-owned: Without the root or operator the budget mechanism can still pause the run, but cannot select which work has become unnecessary.
- Boundary reachability: The local runner exposes the graph to the root. The live terminal controller and the interactive runner share one coordinator.
- Whole-system current view: The root sees the full roster and outstanding coverage. The terminal combines the agent roster, current usage, spending limit and pending decisions.
- Current-control decision scope: The root can retire obsolete assignments and allocate follow-up. The operator can redirect a live worker or stop a subtree to change the remaining workload.
- Evidence: [coverage reconciliation](https://github.com/usestrix/strix/blob/1435efc26a73d0fcf7f8f2e572c610980716d71d/strix/skills/coordination/root_agent.md#L42-L44), [root supervisory rule](https://github.com/usestrix/strix/blob/1435efc26a73d0fcf7f8f2e572c610980716d71d/strix/skills/coordination/root_agent.md#L94-L101), [whole graph](https://github.com/usestrix/strix/blob/1435efc26a73d0fcf7f8f2e572c610980716d71d/strix/tools/agents_graph/tools.py#L119-L160), [stop and notify](https://github.com/usestrix/strix/blob/1435efc26a73d0fcf7f8f2e572c610980716d71d/strix/tools/agents_graph/tools.py#L845-L861), [operator binding](https://github.com/usestrix/strix/blob/1435efc26a73d0fcf7f8f2e572c610980716d71d/strix/interface/tui/runtime.py#L87-L105), [interactive execution](https://github.com/usestrix/strix/blob/1435efc26a73d0fcf7f8f2e572c610980716d71d/strix/interface/tui/runtime.py#L237-L245), [aggregate usage](https://github.com/usestrix/strix/blob/1435efc26a73d0fcf7f8f2e572c610980716d71d/strix/interface/tui/backend/controller.py#L175-L219), [live roster](https://github.com/usestrix/strix/blob/1435efc26a73d0fcf7f8f2e572c610980716d71d/strix/interface/tui/backend/controller.py#L269-L294), [operator intervention](https://github.com/usestrix/strix/blob/1435efc26a73d0fcf7f8f2e572c610980716d71d/strix/interface/tui/backend/controller.py#L458-L504), [completion guard](https://github.com/usestrix/strix/blob/1435efc26a73d0fcf7f8f2e572c610980716d71d/strix/tools/finish/tool.py#L324-L350).
- Basis: structural
- Confidence: medium
- Caveats: The parent mode is limited to intervention over the current assignment using the aggregate view. A single action approval alone would not qualify.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Root agent | Open items and obsolete work in the live plan | Retire a branch or assign follow-up, then reconcile outstanding entries | [root rules](https://github.com/usestrix/strix/blob/1435efc26a73d0fcf7f8f2e572c610980716d71d/strix/skills/coordination/root_agent.md#L82-L101) |
| Parent (`P`) | Commissioning operator | The live roster and shared spending show a commitment needs changing | An instruction enters the chosen session or the coordinator stops its subtree | [terminal controls](https://github.com/usestrix/strix/blob/1435efc26a73d0fcf7f8f2e572c610980716d71d/strix/interface/tui/backend/controller.py#L458-L504) |

## S3* — Complementary audit

- State: A
- Function: Challenge the claim that a particular proposed change is adequately supported before it is attached to an existing report.
- Disturbance / variety regulated: The author may overstate what the proposed change actually covers.
- Decisive decision or feedback right: Approve or withhold the exact change on the evidence, including a reason for the ruling.
- Decision owner: A separate read-only review agent makes the judgment. The author acts on it.
- Supporting / enforcement mechanisms: The review procedure separates histories, identifies the candidate by digest and specifies the return format.
- Closure path: Approval permits attachment of that version. A revision needs another review. Without valid approval the underlying report stands alone.
- Why this is / is not agent-owned: The separate reviewer evaluates a concrete artifact and may veto the author. A required text field cannot make that judgment.
- Boundary reachability: In local source mode the prompt renderer adds the dedicated review procedure. The shipped child factory can omit parent history.
- Claim being audited: The proposed change matches the claim in the already filed report.
- Ordinary reporting path: The producing agent supplies the finding, its proposed change and its own checks.
- Complementary access path: A fresh reviewer reads the source excerpts, callers and exact deliverable, and can reject the author’s interpretation.
- Independence boundary: The reviewer has separate context but only the supplied evidence packet. The reviewer can judge the deliverable. The author still controls which surrounding evidence is supplied.
- Who acts on findings: The producing agent must withhold or revise the attachment in response to the ruling.
- Evidence: [source-mode selection](https://github.com/usestrix/strix/blob/1435efc26a73d0fcf7f8f2e572c610980716d71d/strix/core/runner.py#L501-L502), [review binding](https://github.com/usestrix/strix/blob/1435efc26a73d0fcf7f8f2e572c610980716d71d/strix/agents/prompt.py#L61-L67), [fresh context](https://github.com/usestrix/strix/blob/1435efc26a73d0fcf7f8f2e572c610980716d71d/strix/tools/agents_graph/tools.py#L578-L597), [separate reviewer and decision](https://github.com/usestrix/strix/blob/1435efc26a73d0fcf7f8f2e572c610980716d71d/strix/skills/analysis/fix_verification.md#L271-L313), [attachment rule](https://github.com/usestrix/strix/blob/1435efc26a73d0fcf7f8f2e572c610980716d71d/strix/agents/prompts/system_prompt.jinja#L397-L403), [runtime field check](https://github.com/usestrix/strix/blob/1435efc26a73d0fcf7f8f2e572c610980716d71d/strix/tools/reporting/tool.py#L335-L350).
- Basis: structural
- Confidence: medium
- Caveats: This is a supported protocol for optional attachments. It is not proof of enforcement on every report or an independent review of the entire assessment.

## S4 — Outside-and-then intelligence

- State: —
- Function: Consider future external changes and return adaptation choices to current control.
- Disturbance / variety regulated: New information can invalidate current coverage assumptions. A new software release can also become available.
- Decisive decision or feedback right: Choose a prospective change in the system’s capability from alternatives informed by external change.
- Decision owner: No such owner identified at this recursion.
- Supporting / enforcement mechanisms: The root revises the current working model. The client can notify an operator of a release.
- Closure path: Current evidence adjusts this assignment. The release prompt offers an existing package update before work starts.
- Why this is / is not agent-owned: Neither path develops prospective capability choices for a controller to weigh against live constraints.
- Evidence: [working-model review](https://github.com/usestrix/strix/blob/1435efc26a73d0fcf7f8f2e572c610980716d71d/strix/skills/coordination/root_agent.md#L37-L44), [release decision](https://github.com/usestrix/strix/blob/1435efc26a73d0fcf7f8f2e572c610980716d71d/strix/interface/update_check.py#L238-L264), [current plan and usage](https://github.com/usestrix/strix/blob/1435efc26a73d0fcf7f8f2e572c610980716d71d/strix/interface/tui/backend/controller.py#L175-L219).
- Basis: structural
- Confidence: medium
- Caveats: An independent product team could plan future development outside this boundary.

### Absence scope

- Surfaces inspected: Root guidance, update checks, terminal oversight and the local execution lifecycle.
- Plausible first-party paths checked: A model amendment, an outstanding coverage item and an operator accepting a newer release.
- Why no material first-party path remains: These correct present work or install an existing release. None couples a future environmental assessment to a choice over present capabilities.

## S5 — Policy and identity

- State: —
- Function: Settle a dispute about the review system’s identity or ultimate policy.
- Disturbance / variety regulated: Users can amend task scope and resolve requests during an assignment.
- Decisive decision or feedback right: Decide which governing purpose or policy should prevail when ordinary scope rules are insufficient.
- Decision owner: The user sets the mandate. No distinct ultimate-policy adjudicator is established within the assignment.
- Supporting / enforcement mechanisms: Scope instructions, a user wait state and an approval guard govern individual decisions.
- Closure path: An operator reply resumes work under the supplied mandate. The action guard resolves a pending request.
- Why this is / is not agent-owned: The ability to ask for a decision does not establish discretion over the policy governing the system.
- Evidence: [scope authority](https://github.com/usestrix/strix/blob/1435efc26a73d0fcf7f8f2e572c610980716d71d/strix/agents/prompts/scope.jinja#L1-L16), [user handoff](https://github.com/usestrix/strix/blob/1435efc26a73d0fcf7f8f2e572c610980716d71d/strix/tools/wait_for_user/tool.py#L18-L39), [individual decision](https://github.com/usestrix/strix/blob/1435efc26a73d0fcf7f8f2e572c610980716d71d/strix/core/action_approvals.py#L332-L359), [return channel](https://github.com/usestrix/strix/blob/1435efc26a73d0fcf7f8f2e572c610980716d71d/strix/interface/tui/backend/controller.py#L458-L482).
- Basis: structural
- Confidence: medium
- Caveats: The commissioning organization can hold broader authority outside this software.

### Absence scope

- Surfaces inspected: Scope rendering, interactive handoff, action approvals and terminal instruction delivery.
- Plausible first-party paths checked: A request to change assignment scope, a pending approval and an operator reply.
- Why no material first-party path remains: The available return paths settle work under the existing charter. No identity dispute is routed to a policy authority for a governing resolution.

## Distributed OSS parent arrangement

Maintainers determine what ships. Their development and release decisions do not participate in the live authority chain of an individual review.

## Self-hosted and non-human modes

The unattended root has current-control discretion. Interactive intervention is an alternative ownership path for a particular decision. External hosting may add controls that cannot be inferred from this client.

## Recursion

A worker can own a local output without possessing its own full set of regulatory functions. Neither the child tree nor a separate reviewer proves another viable recursion.

## Variety and escalation

Separate sessions absorb different evidence. The graph exposes overlap, while unresolved work can reach the root. A spending stop or a waiting status by itself shows no exceptional bypass of normal control.

## Evidence gaps

This is a static review of source and first-party instructions. It does not establish how often agents comply, how completely review packets represent the source, or what controls a private service adds.
