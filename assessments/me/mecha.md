---
harness_id: mecha
project_name: Mecha
repository: https://github.com/ljchang/mecha
review_ref: d1db21a6a787ad871fb0c87bbf8468ddebd0707d
reviewed_at: 2026-12-03
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: —
autonomy_s3: P
autonomy_s3_star: A
autonomy_s4: A(P)
autonomy_s5: P
---

# Mecha

## Review boundary

- System in focus: One personal assistant installation, its operational runs, task board and learning stores.
- Purpose and identity: Local-first assistant with owner context, controlled permissions and learning from corrections.
- Relevant environment: Owner, correspondents, tasks, workspace, models and tools.
- Standard-distribution boundary: mecha-core and mecha-cli, built-in web/task surfaces and shipped learning commands; optional shipped hook scripts distinguished from default activation.
- Credited operating / distribution surfaces: Interactive and unattended agent, delegated task board, reflect/learn/validate/proposals, owner charter.
- Adjacent first-party surfaces excluded from ownership: External factory/graph implementations beyond their calls, development-only benchmarks and design documents.
- First-party operating / deployment modes considered: CLI, web owner control, automatic and proposal-gated learning.
- Recursion level: One installation and its task group.
- Reviewed revision: d1db21a6a787ad871fb0c87bbf8468ddebd0707d
- Observation date: 2026-12-03
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Rust core runs model/tool conversations under permissions; CLI constructs runtime and installs learned rules and owner charter. Web board combines persistent task state with recorded runs. Separate learning commands mine corrections, propose rules, replay and record comparisons, then commit live rules. [mecha-core/src/agent.rs L3388-L3412](https://github.com/ljchang/mecha/blob/d1db21a6a787ad871fb0c87bbf8468ddebd0707d/mecha-core/src/agent.rs#L3388-L3412); [mecha-cli/src/setup.rs L887-L909](https://github.com/ljchang/mecha/blob/d1db21a6a787ad871fb0c87bbf8468ddebd0707d/mecha-cli/src/setup.rs#L887-L909); [mecha-cli/src/commands/serve/board.rs L38-L78](https://github.com/ljchang/mecha/blob/d1db21a6a787ad871fb0c87bbf8468ddebd0707d/mecha-cli/src/commands/serve/board.rs#L38-L78).

## Operational model

Model chooses tools for user tasks; subordinate calls run fresh conversations and inherit cancellation and taint. Owners can delegate, inspect, steer and stop task runs. Learning can be explicitly invoked or hooked to session end; accepted rules enter later prompts. Standing purpose remains owner-authored.

## S1 — Operations

- State: A
- Function: Perform personal assistant and workspace tasks.
- Disturbance / variety regulated: Uncertain task state, external input and tool outcomes.
- Decisive decision or feedback right: Choose model-generated actions and further turns.
- Decision owner: Runtime assistant model or fresh subagent.
- Supporting / enforcement mechanisms: Agent run loop, permissions, tool registry and isolated conversation.
- Closure path: Model actions return tool results into conversation; further turns and final outcome follow.
- Boundary reachability: Standard CLI/web agent built by setup.
- Why this is / is not agent-owned: Model determines work within permitted actions.
- Evidence: [mecha-core/src/agent.rs L3388-L3412](https://github.com/ljchang/mecha/blob/d1db21a6a787ad871fb0c87bbf8468ddebd0707d/mecha-core/src/agent.rs#L3388-L3412); [mecha-core/src/agent.rs L3664-L3686](https://github.com/ljchang/mecha/blob/d1db21a6a787ad871fb0c87bbf8468ddebd0707d/mecha-core/src/agent.rs#L3664-L3686); [mecha-core/src/agent.rs L4373-L4454](https://github.com/ljchang/mecha/blob/d1db21a6a787ad871fb0c87bbf8468ddebd0707d/mecha-core/src/agent.rs#L4373-L4454); [mecha-cli/src/setup.rs L965-L979](https://github.com/ljchang/mecha/blob/d1db21a6a787ad871fb0c87bbf8468ddebd0707d/mecha-cli/src/setup.rs#L965-L979).
- Basis: structural
- Confidence: High
- Caveats: No live provider run.

## S2 — Coordination

- State: —
- Function: No distinct conflict attenuation relation between operating units established.
- Disturbance / variety regulated: Possible parallel task or workspace overlap.
- Decisive decision or feedback right: No native inter-unit coordination judgment identified.
- Decision owner: None established for S2.
- Supporting / enforcement mechanisms: Task board, message exchange, separate run contexts and subagent calls.
- Closure path: Messages and task assignments reach runs, but no specific inter-unit conflict response loop established.
- Why this is / is not agent-owned: Generic messaging and isolation are not conflict-specific feedback.
- Evidence: [mecha-core/src/subagent.rs L302-L357](https://github.com/ljchang/mecha/blob/d1db21a6a787ad871fb0c87bbf8468ddebd0707d/mecha-core/src/subagent.rs#L302-L357); [mecha-core/src/subagent.rs L390-L409](https://github.com/ljchang/mecha/blob/d1db21a6a787ad871fb0c87bbf8468ddebd0707d/mecha-core/src/subagent.rs#L390-L409); [mecha-cli/src/commands/serve/board.rs L347-L397](https://github.com/ljchang/mecha/blob/d1db21a6a787ad871fb0c87bbf8468ddebd0707d/mecha-cli/src/commands/serve/board.rs#L347-L397).
- Basis: structural
- Confidence: Medium
- Caveats: Owner can manually coordinate tasks; generic composition possible.

### Absence scope

- Surfaces inspected: Fresh subagent, messages CLI, task board and delegated task control.
- Plausible first-party paths checked: Cross-session messaging, task ownership, per-run workspace and parent cancellation.
- Why no material first-party path remains: Inspected mechanisms handle individual task isolation, handoff and owner supervision rather than a specific conflict-regulation relation between S1 units.

## S3 — Inside-and-now control

- State: P
- Function: Regulate commitments of the assistant's delegated task portfolio.
- Disturbance / variety regulated: Stalled tasks, work requiring changed scope, and competing backlog commitments.
- Decisive decision or feedback right: Owner chooses delegation, order, steering and stop after reading actual task/run state.
- Decision owner: Owner at parent recursion.
- Supporting / enforcement mechanisms: Board joins tasks to recorded session outcomes; detached work, stop sentinel and steering queue; backlog survey.
- Closure path: Owner observes task state and directs/steers/stops selected run; resulting session state returns to board.
- Boundary reachability: Built-in web board and tasks CLI.
- Why this is / is not agent-owned: Owner selects portfolio intervention. Fresh child calls, budget handling and measurements do not establish an autonomous whole-portfolio controller.
- Evidence: [mecha-cli/src/commands/serve/board.rs L38-L86](https://github.com/ljchang/mecha/blob/d1db21a6a787ad871fb0c87bbf8468ddebd0707d/mecha-cli/src/commands/serve/board.rs#L38-L86); [mecha-cli/src/commands/serve/board.rs L347-L397](https://github.com/ljchang/mecha/blob/d1db21a6a787ad871fb0c87bbf8468ddebd0707d/mecha-cli/src/commands/serve/board.rs#L347-L397); [mecha-cli/src/commands/serve/board.rs L477-L499](https://github.com/ljchang/mecha/blob/d1db21a6a787ad871fb0c87bbf8468ddebd0707d/mecha-cli/src/commands/serve/board.rs#L477-L499); [mecha-cli/src/commands/serve/board.rs L594-L625](https://github.com/ljchang/mecha/blob/d1db21a6a787ad871fb0c87bbf8468ddebd0707d/mecha-cli/src/commands/serve/board.rs#L594-L625); [mecha-cli/src/commands/serve/board.rs L1102-L1120](https://github.com/ljchang/mecha/blob/d1db21a6a787ad871fb0c87bbf8468ddebd0707d/mecha-cli/src/commands/serve/board.rs#L1102-L1120).
- Basis: structural
- Confidence: High
- Caveats: Owner control of task portfolio, not merely individual tool approval. Stop is cooperative, not immediate process kill.
- Whole-system current view: Board includes all task statuses including closed, and attached run outcomes; homeostat samples backlog.
- Current-control decision scope: Delegate, prioritize, steer and stop portfolio work.

## S3* — Complementary audit

- State: A
- Function: Independently assess actual behavior and learned-rule effects by counterfactual replay and judge-graded continuation.
- Disturbance / variety regulated: Unsupported claims that learned rules improve behavior; hidden regressions and repeat denied actions.
- Decisive decision or feedback right: Independent model judge grades followup answers; structural probe measures steer/denial traces; findings feed rule retention or retirement.
- Decision owner: Separate judge model invocation for followups, with fixed trace graders for other probes; subsequent learner and rule disposition consume findings.
- Supporting / enforcement mechanisms: Recorded transcripts, baseline/treatment replay, held-out reflections, exact-rule validation ledger and regression attribution.
- Closure path: Validation ledger feeds rule tallies and retirement; changed live rules are injected into later operational runs.
- Boundary reachability: Shipped validate command and learn gate, including optional distinct judge provider/model.
- Why this is / is not agent-owned: Judge independently evaluates replay answers rather than trusting producing run; model judgment is substantive in followup mode.
- Evidence: [mecha-cli/src/commands/validate.rs L1-L65](https://github.com/ljchang/mecha/blob/d1db21a6a787ad871fb0c87bbf8468ddebd0707d/mecha-cli/src/commands/validate.rs#L1-L65); [mecha-cli/src/commands/validate.rs L388-L418](https://github.com/ljchang/mecha/blob/d1db21a6a787ad871fb0c87bbf8468ddebd0707d/mecha-cli/src/commands/validate.rs#L388-L418); [mecha-cli/src/commands/validate.rs L636-L644](https://github.com/ljchang/mecha/blob/d1db21a6a787ad871fb0c87bbf8468ddebd0707d/mecha-cli/src/commands/validate.rs#L636-L644); [mecha-cli/src/commands/validate.rs L792-L808](https://github.com/ljchang/mecha/blob/d1db21a6a787ad871fb0c87bbf8468ddebd0707d/mecha-cli/src/commands/validate.rs#L792-L808); [mecha-cli/src/probe.rs L1134-L1210](https://github.com/ljchang/mecha/blob/d1db21a6a787ad871fb0c87bbf8468ddebd0707d/mecha-cli/src/probe.rs#L1134-L1210); [scripts/learn-live.sh L88-L97](https://github.com/ljchang/mecha/blob/d1db21a6a787ad871fb0c87bbf8468ddebd0707d/scripts/learn-live.sh#L88-L97).
- Basis: structural
- Confidence: Medium
- Caveats: Audit concerns learning/behavior, not every task output. Judge defaults to model under test unless separately configured; independence is separate replay/judgment context, not guaranteed different weights. Structural task audit alone is not autonomous judgment.
- Claim being audited: Learned rules improve or at least do not regress operational behavior.
- Ordinary reporting path: Original run answer/tool trace and learner candidate.
- Complementary access path: Independently reconstruct recorded input, replay baseline/treatment and judge followup outputs.
- Independence boundary: Separate replay arms and judge call, recorded evidence and optionally distinct provider.
- Who acts on findings: Rule learner and retirement/disposition commands; owner can review pending proposals.

## S4 — Outside-and-then intelligence

- State: A(P)
- Function: Adapt future assistant behavior to recurring owner corrections and changing situations.
- Disturbance / variety regulated: User interventions, repeated denied actions, corrective followups and measured regressions.
- Decisive decision or feedback right: Reflector/learner generates scoped rule candidates; autonomous mode applies or refuses under replay gate, parent mode leaves pending candidate for owner accept/reject.
- Decision owner: Learning agent with mechanical measured gate; owner in proposal mode.
- Supporting / enforcement mechanisms: Reflection store, learner, situation matching, counterfactual replay, atomic rule commit and subsequent prompt loading.
- Closure path: Corrective observations become reflections, model-generated rules, measured candidate and committed live rules; next runtime setup reads rules into system prompt.
- Boundary reachability: Shipped reflect, learn --auto, learn --propose and proposals commands; optional session-end hook.
- Why this is / is not agent-owned: Model synthesizes prospective capability changes; automatic mode does not require approval for each change. Proposal mode has explicit separate owner decision.
- Evidence: [mecha-cli/src/commands/reflect.rs L1-L12](https://github.com/ljchang/mecha/blob/d1db21a6a787ad871fb0c87bbf8468ddebd0707d/mecha-cli/src/commands/reflect.rs#L1-L12); [mecha-cli/src/commands/learn.rs L620-L661](https://github.com/ljchang/mecha/blob/d1db21a6a787ad871fb0c87bbf8468ddebd0707d/mecha-cli/src/commands/learn.rs#L620-L661); [mecha-cli/src/commands/learn.rs L118-L146](https://github.com/ljchang/mecha/blob/d1db21a6a787ad871fb0c87bbf8468ddebd0707d/mecha-cli/src/commands/learn.rs#L118-L146); [mecha-cli/src/commands/learn.rs L866-L959](https://github.com/ljchang/mecha/blob/d1db21a6a787ad871fb0c87bbf8468ddebd0707d/mecha-cli/src/commands/learn.rs#L866-L959); [mecha-cli/src/commands/proposals.rs L199-L257](https://github.com/ljchang/mecha/blob/d1db21a6a787ad871fb0c87bbf8468ddebd0707d/mecha-cli/src/commands/proposals.rs#L199-L257); [mecha-cli/src/setup.rs L887-L909](https://github.com/ljchang/mecha/blob/d1db21a6a787ad871fb0c87bbf8468ddebd0707d/mecha-cli/src/setup.rs#L887-L909); [scripts/learn-live.sh L75-L97](https://github.com/ljchang/mecha/blob/d1db21a6a787ad871fb0c87bbf8468ddebd0707d/scripts/learn-live.sh#L75-L97).
- Basis: structural
- Confidence: High
- Caveats: Auto mode may apply ungradeable candidates on probation, not measured success. Hook activation not assumed. No live effectiveness test.
- External distinction: Owner correction, denial or followup in actual environment, scoped to operating situation.
- Future / prospective distinction: Repeated class of future tasks needs changed behavior beyond one corrected turn.
- Adaptation option generated: Model-synthesized persistent scoped rules, including narrowing or retirement.
- Path back into current capability / S3: Rule commit and next setup load change operational system prompt.

### Mode matrix

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Learner plus automatic gate | Reflections and replay outcome | Auto commit or refusal; live rules on later runs | [mecha-cli/src/commands/learn.rs L118-L146](https://github.com/ljchang/mecha/blob/d1db21a6a787ad871fb0c87bbf8468ddebd0707d/mecha-cli/src/commands/learn.rs#L118-L146); [mecha-cli/src/commands/learn.rs L927-L959](https://github.com/ljchang/mecha/blob/d1db21a6a787ad871fb0c87bbf8468ddebd0707d/mecha-cli/src/commands/learn.rs#L927-L959) |
| Parent (`P`) | Owner | Measured pending candidate | Owner accept/reject; accepted rules committed and loaded | [mecha-cli/src/commands/proposals.rs L199-L257](https://github.com/ljchang/mecha/blob/d1db21a6a787ad871fb0c87bbf8468ddebd0707d/mecha-cli/src/commands/proposals.rs#L199-L257); [mecha-cli/src/setup.rs L887-L909](https://github.com/ljchang/mecha/blob/d1db21a6a787ad871fb0c87bbf8468ddebd0707d/mecha-cli/src/setup.rs#L887-L909) |

## S5 — Policy and identity

- State: P
- Function: Maintain and adjudicate the assistant's standing purpose and ranked value priorities.
- Disturbance / variety regulated: Conflicting standing priorities and uncertain goal interpretation.
- Decisive decision or feedback right: Owner sets and re-ranks charter priorities; model cannot author them. Higher line wins conflicts and uncertain goal can be referred to owner.
- Decision owner: Owner at parent recursion.
- Supporting / enforcement mechanisms: Global owner-only charter, validated editor, prompt renderer with lexicographic conflict policy, goal reference in plan/review.
- Closure path: Owner changes authoritative charter, next run loads it; assistant resolves priority conflicts by rank and asks when unsure, and cites goal in task plan.
- Boundary reachability: Shipped charter edit and standard prompt setup.
- Why this is / is not agent-owned: Owner holds ultimate authority; model interpretation and learned rules operate below charter.
- Evidence: [mecha-core/src/charter.rs L1-L69](https://github.com/ljchang/mecha/blob/d1db21a6a787ad871fb0c87bbf8468ddebd0707d/mecha-core/src/charter.rs#L1-L69); [mecha-core/src/charter.rs L827-L866](https://github.com/ljchang/mecha/blob/d1db21a6a787ad871fb0c87bbf8468ddebd0707d/mecha-core/src/charter.rs#L827-L866); [mecha-cli/src/commands/charter.rs L72-L106](https://github.com/ljchang/mecha/blob/d1db21a6a787ad871fb0c87bbf8468ddebd0707d/mecha-cli/src/commands/charter.rs#L72-L106); [mecha-cli/src/setup.rs L1851-L1918](https://github.com/ljchang/mecha/blob/d1db21a6a787ad871fb0c87bbf8468ddebd0707d/mecha-cli/src/setup.rs#L1851-L1918).
- Basis: structural
- Confidence: Medium
- Caveats: Optional charter, not claimed enforced against all model misbehavior; malformed legacy charter can be skipped. No autonomous charter authorship.
- Identity / ultimate-policy issue: Standing priorities defining what the assistant is for and which wins a value conflict, distinct from task authorization.
- Ultimate authority in each claimed mode: Owner alone authors and reorders priorities.
- Return-to-operation path: Validated edited charter is rendered into next system prompt; goal citations and owner clarification govern plans.

## Recursion

Individual fresh subagents are subordinate operating units; portfolio control and charter/learning authority assessed at installation level.

## Variety and escalation

Tool permissions and persistent taint limit operational exposure. Board interventions return current workload decisions; separate replay and learning alter later behavior within owner-authored priorities.

## Evidence gaps

Static frozen-source inspection only; no live provider, replay, security or learning effectiveness run. Optional hook not assumed enabled. S3* limited to behavior validation; S5 based on explicit charter hierarchy and owner revision path rather than arbitrary config or approval. No independent second semantic review claimed.
