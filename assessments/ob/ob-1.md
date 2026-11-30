---
harness_id: ob-1
project_name: OB-1
repository: https://github.com/Overbrilliant/ob-1
review_ref: e2dace7f56528887342afcc4338324b762c86869
reviewed_at: 2026-11-30
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: A
autonomy_s3: P
autonomy_s3_star: A
autonomy_s4: A
autonomy_s5: —
---

# OB-1

## Review boundary

- System in focus: One installed OB-1 coding workspace with the native terminal frontend, model modes and local memory.
- Purpose and identity: Investigate, modify, test and review a project with a provider-backed terminal agent.
- Relevant environment: Bun/Node package launcher, Git workspace, terminal operator, configured inference service and local project storage.
- Standard-distribution boundary: The npm CLI, Solo/Fusion/deep modes, opt-in write subagents, refute reviewer, rewind checkpoint support and local memory/skill tools.
- Credited operating / distribution surfaces: Native model/tool continuation, declared writer-lane checks, interactive checkpoint control, independent refute review and learning through memory or skill records.
- Adjacent first-party surfaces excluded from ownership: Research notes, benchmark runners, CI and hosted provider internals. Historical multi-mind modes collapsed by the live config are outside the assessed distribution.
- First-party operating / deployment modes considered: Interactive and noninteractive coding, opt-in write workers, reviewed escalated turns, operator rewind and supported memory-learning flags.
- Recursion level: One current project workspace. Delegated contexts belong to its operating task boundary.
- Reviewed revision: e2dace7f56528887342afcc4338324b762c86869
- Observation date: 2026-11-30
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The installed OB-1 CLI routes a common model/tool loop through a TUI or line-oriented frontend. It supports ordinary repository tools, alternate candidate searches, task-scoped subagents, a separate read-only review pass, checkpoint restore and project memory. The shipped tool map and the worker loop matter for the actual reach of the optional write-subagent mode.

[package.json](https://github.com/Overbrilliant/ob-1/blob/e2dace7f56528887342afcc4338324b762c86869/package.json#L34-L50) · [src/index.ts](https://github.com/Overbrilliant/ob-1/blob/e2dace7f56528887342afcc4338324b762c86869/src/index.ts#L311-L340) · [src/index.ts](https://github.com/Overbrilliant/ob-1/blob/e2dace7f56528887342afcc4338324b762c86869/src/index.ts#L449-L476) · [src/agent/loop.ts](https://github.com/Overbrilliant/ob-1/blob/e2dace7f56528887342afcc4338324b762c86869/src/agent/loop.ts#L550-L621) · [src/index.ts](https://github.com/Overbrilliant/ob-1/blob/e2dace7f56528887342afcc4338324b762c86869/src/index.ts#L1898-L1916) · [src/index.ts](https://github.com/Overbrilliant/ob-1/blob/e2dace7f56528887342afcc4338324b762c86869/src/index.ts#L1279-L1352)

## Operational model

One root model performs coding tasks, can delegate bounded work to separate model contexts, and returns outcomes from actual tools. Independently generated Fusion candidates are reviewed or judged inside the coding workflow. The operator owns workspace mode and rollback choices.

## S1 — Operations

- State: A
- Function: Produce coding work or a repository investigation in an installed workspace.
- Disturbance / variety regulated: Unknown code state, check failures, tool errors and changing context.
- Decisive decision or feedback right: Select tools and follow-up actions from environmental results until returning an outcome.
- Decision owner: The native OB-1 coding model, with the packaged workspace tool loop.
- Supporting / enforcement mechanisms: Terminal adapter, provider call, workspace tools, permission configuration, history and verification.
- Closure path: Tool outputs and failures enter the model history and change subsequent operations. Completed work returns to the terminal or CLI caller.
- Boundary reachability: The installed CLI supplies the session's tool registry to runTurn. First-party act and autopilot paths permit model-selected work at the workspace boundary.
- Why this is / is not agent-owned: Model output selects the tools and determines how it responds. The loop implements execution and validation.
- Evidence: [package.json](https://github.com/Overbrilliant/ob-1/blob/e2dace7f56528887342afcc4338324b762c86869/package.json#L34-L50) · [src/index.ts](https://github.com/Overbrilliant/ob-1/blob/e2dace7f56528887342afcc4338324b762c86869/src/index.ts#L449-L476) · [src/agent/loop.ts](https://github.com/Overbrilliant/ob-1/blob/e2dace7f56528887342afcc4338324b762c86869/src/agent/loop.ts#L618-L728) · [src/agent/loop.ts](https://github.com/Overbrilliant/ob-1/blob/e2dace7f56528887342afcc4338324b762c86869/src/agent/loop.ts#L1022-L1055)
- Basis: structural
- Confidence: high
- Caveats: Source inspection at the pinned revision.

## S2 — Coordination

- State: A
- Function: Regulate declared file-lane conflicts between separately tasked write subagents before they are dispatched.
- Disturbance / variety regulated: Independently assigned changes may claim the same destination file or imply conflicting worker commitments.
- Decisive decision or feedback right: Choose the worker lanes and revise the assignments or fold the overlapping work into the root task after a refusal.
- Decision owner: The root coding model composing and resubmitting the opted-in write-subagent task.
- Supporting / enforcement mechanisms: Worktree allocation, declared overlap guard, merge-result checks and explicit conflict names.
- Closure path: Overlapping assignments are rejected before workers start. The root tool result names the conflicting paths and asks for disjoint reassignment or a root edit, which the next model turn can choose.
- Boundary reachability: The installed CLI supplies the opt-in write-subagent flag and the model loop offers and dispatches the corresponding tool.
- Why this is / is not agent-owned: The root model owns the actual lane assignment and its correction. The runtime identifies a collision and blocks the proposed lane allocation.
- Evidence: [src/index.ts](https://github.com/Overbrilliant/ob-1/blob/e2dace7f56528887342afcc4338324b762c86869/src/index.ts#L449-L476) · [src/agent/loop.ts](https://github.com/Overbrilliant/ob-1/blob/e2dace7f56528887342afcc4338324b762c86869/src/agent/loop.ts#L217-L234) · [src/agent/loop.ts](https://github.com/Overbrilliant/ob-1/blob/e2dace7f56528887342afcc4338324b762c86869/src/agent/loop.ts#L643-L653) · [src/agent/loop.ts](https://github.com/Overbrilliant/ob-1/blob/e2dace7f56528887342afcc4338324b762c86869/src/agent/loop.ts#L865-L875) · [src/multimind/subagents-write.ts](https://github.com/Overbrilliant/ob-1/blob/e2dace7f56528887342afcc4338324b762c86869/src/multimind/subagents-write.ts#L78-L106) · [src/multimind/runtime.ts](https://github.com/Overbrilliant/ob-1/blob/e2dace7f56528887342afcc4338324b762c86869/src/multimind/runtime.ts#L119-L137) · [src/agent/tools.ts](https://github.com/Overbrilliant/ob-1/blob/e2dace7f56528887342afcc4338324b762c86869/src/agent/tools.ts#L418-L433)
- Basis: structural
- Confidence: moderate
- Caveats: Credit is limited to declared-scope admission. The worker receives a changed cwd alongside the inherited tool map. The stock write tool closes over its registration cfg, so the reviewed source does not establish trustworthy worktree isolation or complete enforcement of actual touched lanes in this mode. No mutation in that mode was run.
- Distinct S1 units: Separate write-worker contexts with different tasks produce file changes for the common root workspace.
- Inter-S1 disturbance: Declared overlapping file ownership would allow independently chosen changes to target the same file.
- Attenuating coordination relation: The runtime refuses that assignment before spawning and returns the specific scopes for a model-led reallocation.
- Feedback into subsequent S1 behaviour: The root model can change the lanes and resubmit the task, or retain responsibility for the overlapping work.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The shipped check directly addresses conflicting file claims between separately assigned writers and returns the information needed to revise their scopes.

## S3 — Inside-and-now control

- State: P
- Function: Control and reverse the current coding commitment at the whole-workspace level.
- Disturbance / variety regulated: The current workspace or conversation may contain an unwanted completed operation or branch of work.
- Decisive decision or feedback right: Choose the checkpoint and which part of the live workspace/session state to restore, or keep the current commitment.
- Decision owner: The legitimate project operator using the supplied rewind flow.
- Supporting / enforcement mechanisms: Checkpoint history, change-count preview, confirmation, shadow repository, workspace restore and conversation rewind.
- Closure path: The chosen code and/or conversation state is restored and used by later turns. A declined restore leaves operation unchanged.
- Boundary reachability: The packaged terminal command routes to rewindCmd when checkpointing is enabled and Git support exists.
- Why this is / is not agent-owned: The operator sees the checkpoints and chooses the whole-workspace intervention. Restore machinery carries it out.
- Evidence: [src/index.ts](https://github.com/Overbrilliant/ob-1/blob/e2dace7f56528887342afcc4338324b762c86869/src/index.ts#L1279-L1352) · [src/index.ts](https://github.com/Overbrilliant/ob-1/blob/e2dace7f56528887342afcc4338324b762c86869/src/index.ts#L1531-L1551) · [src/index.ts](https://github.com/Overbrilliant/ob-1/blob/e2dace7f56528887342afcc4338324b762c86869/src/index.ts#L786-L805)
- Basis: structural
- Confidence: moderate
- Caveats: Credit is limited to the configured checkpoint mode. The goal marker, budget limits and deterministic escalation alone do not supply a separate agent-owned whole-workspace control judgment.
- Whole-system current view: The operator sees recorded workspace checkpoints and the estimated current changed-file count for a selected restore. The picker distinguishes current and prior sessions.
- Current-control decision scope: Restore code, conversation or both where eligible, affecting the state from which all ensuing project actions proceed.

## S3* — Complementary audit

- State: A
- Function: Use an independent refute reviewer to challenge the correctness of a current project change.
- Disturbance / variety regulated: An author or escalated candidate may report a working change while the actual diff contains a bug.
- Decisive decision or feedback right: Determine which correctness findings survive a separate adversarial pass over actual artifacts.
- Decision owner: A fresh read-only reviewer model run, with model diversity when available.
- Supporting / enforcement mechanisms: Direct Git diff collection, read-only tool filter, structured finding parser and operator-gated correction branch.
- Closure path: Findings are shown to the operator and, when approved, enter one corrective root turn. An unparsed result is surfaced as unresolved rather than clearing the workspace.
- Boundary reachability: The installed /review command and supported automatic review of a changed escalated apply both call the supplied reviewer.
- Why this is / is not agent-owned: The reviewer owns its evidentiary judgments. The user separately owns whether to start the corrective turn.
- Evidence: [src/index.ts](https://github.com/Overbrilliant/ob-1/blob/e2dace7f56528887342afcc4338324b762c86869/src/index.ts#L1898-L1917) · [src/index.ts](https://github.com/Overbrilliant/ob-1/blob/e2dace7f56528887342afcc4338324b762c86869/src/index.ts#L1927-L1953) · [src/index.ts](https://github.com/Overbrilliant/ob-1/blob/e2dace7f56528887342afcc4338324b762c86869/src/index.ts#L1957-L1974) · [src/index.ts](https://github.com/Overbrilliant/ob-1/blob/e2dace7f56528887342afcc4338324b762c86869/src/index.ts#L1988-L2019) · [src/multimind/reviewer.ts](https://github.com/Overbrilliant/ob-1/blob/e2dace7f56528887342afcc4338324b762c86869/src/multimind/reviewer.ts#L126-L159)
- Basis: structural
- Confidence: moderate
- Caveats: The evaluator is read-only and bounded by its diff and model budget. The corrective act requires interactive approval, and the accuracy of review was not measured.
- Claim being audited: The author or escalated apply has produced a correct workspace change.
- Ordinary reporting path: The coding model's result and its own tool or verification feedback.
- Complementary access path: The auditor gets a live Git diff or the most recent commit and can inspect referenced files in a separate context.
- Independence boundary: The reviewer has its own run and read-only tool map, and selects a different model when the configured ensemble allows it.
- Who acts on findings: The operator can authorize a corrective root turn that receives the reviewer findings verbatim.

## S4 — Outside-and-then intelligence

- State: A
- Function: Adapt future project operation by selecting durable knowledge and creating reusable procedural guidance from observed work.
- Disturbance / variety regulated: Project practices, tool outcomes and user corrections can make older reusable guidance obsolete.
- Decisive decision or feedback right: Choose the durable lessons to add, revise or consolidate and generate a reusable skill when a verified approach generalizes.
- Decision owner: The model-backed local memory evaluator and operational agent in the supported learning modes.
- Supporting / enforcement mechanisms: Memory facts and embeddings, opt-in evolution/reflect flags, SQLite persistence, skill tooling and prompt retrieval.
- Closure path: Model policy changes facts via ADD/UPDATE/DELETE/NOOP or stores a derived reflection. Subsequent turns retrieve these facts and learned skill descriptions as operating guidance.
- Boundary reachability: The CLI constructs the optional memory brain and exposes memory and skill tools to the normal agent. The normal run retrieves relevant memories for the system prompt.
- Why this is / is not agent-owned: Model-mediated judgments choose and synthesize retained guidance. The database and tool registry transport it into later work.
- Evidence: [src/index.ts](https://github.com/Overbrilliant/ob-1/blob/e2dace7f56528887342afcc4338324b762c86869/src/index.ts#L144-L164) · [src/memory/store.ts](https://github.com/Overbrilliant/ob-1/blob/e2dace7f56528887342afcc4338324b762c86869/src/memory/store.ts#L228-L292) · [src/memory/store.ts](https://github.com/Overbrilliant/ob-1/blob/e2dace7f56528887342afcc4338324b762c86869/src/memory/store.ts#L319-L361) · [src/memory/evolve.ts](https://github.com/Overbrilliant/ob-1/blob/e2dace7f56528887342afcc4338324b762c86869/src/memory/evolve.ts#L110-L132) · [src/agent/tools.ts](https://github.com/Overbrilliant/ob-1/blob/e2dace7f56528887342afcc4338324b762c86869/src/agent/tools.ts#L920-L962) · [src/agent/loop.ts](https://github.com/Overbrilliant/ob-1/blob/e2dace7f56528887342afcc4338324b762c86869/src/agent/loop.ts#L265-L287) · [src/agent/loop.ts](https://github.com/Overbrilliant/ob-1/blob/e2dace7f56528887342afcc4338324b762c86869/src/agent/loop.ts#L591-L598)
- Basis: structural
- Confidence: moderate
- Caveats: Evolution and reflection are opt-in and need the configured inference/embedding support. The finding concerns durable repertoire changes, not model weights or external release decisions.
- External distinction: Observed project changes, tool behavior and user corrections supply durable evidence about the workspace environment.
- Future / prospective distinction: Project memories and learned procedures are selected for later tasks, with explicit consolidation of conflicting or obsolete guidance.
- Adaptation option generated: Add, reconcile, delete or generalize operating knowledge and store reusable procedures.
- Path back into current capability / S3: The project store persists the revised knowledge and the normal run retrieves it and exposes learned skills in the system prompt.

## S5 — Policy and identity

- State: —
- Function: No identity or ultimate-policy adjudication loop is supplied.
- Disturbance / variety regulated: A requested task or capability grant may conflict with the installed workspace's constraints.
- Decisive decision or feedback right: No function-specific decisive path was established.
- Decision owner: No evidenced decision owner at this boundary.
- Supporting / enforcement mechanisms: Workspace policy rules, per-tool grants, operator trust, execution mode and project instructions.
- Closure path: The supplied authority changes tool access and current work constraints. An exceptional identity-level issue is not routed to a legitimate decision owner with a new governing mission returned to operation.
- Boundary reachability: The cited code is part of the assessed source distribution.
- Why this is / is not agent-owned: The supplied authority changes tool access and current work constraints. An exceptional identity-level issue is not routed to a legitimate decision owner with a new governing mission returned to operation.
- Evidence: [src/index.ts](https://github.com/Overbrilliant/ob-1/blob/e2dace7f56528887342afcc4338324b762c86869/src/index.ts#L786-L805) · [src/agent/loop.ts](https://github.com/Overbrilliant/ob-1/blob/e2dace7f56528887342afcc4338324b762c86869/src/agent/loop.ts#L265-L288) · [src/agent/loop.ts](https://github.com/Overbrilliant/ob-1/blob/e2dace7f56528887342afcc4338324b762c86869/src/agent/loop.ts#L932-L978) · [src/agent/approval-tokens.ts](https://github.com/Overbrilliant/ob-1/blob/e2dace7f56528887342afcc4338324b762c86869/src/agent/approval-tokens.ts#L20-L51)
- Basis: structural
- Confidence: moderate
- Caveats: Source inspection at the pinned revision.

### Absence scope

- Surfaces inspected: Runtime mode, tool policy and grants, project prompt and skill registry.
- Plausible first-party paths checked: Escalation and authoritative return for a change to the ultimate purpose or policy at the project recursion.
- Why no material first-party path remains: The supplied authority changes tool access and current work constraints. An exceptional identity-level issue is not routed to a legitimate decision owner with a new governing mission returned to operation.

## Distributed OSS parent arrangement

The operator has whole-workspace rollback authority and chooses whether reviewer evidence launches correction. Independent OSS maintainers and provider policies sit outside the assessed installed workspace.

## Self-hosted and non-human modes

The terminal client supports configured local or hosted inference endpoints. Opt-in mode and permission prerequisites apply to write subagents, checkpoints and learning. No backend governance is imported into the assessment.

## Recursion

Separate model contexts serve bounded tasks inside one project, with the root session and workspace as the governing boundary. Worker spawning alone establishes no complete recursive instance.

## Variety and escalation

Worktree lane checks attenuate planned write interference. Read-only review and independent inference contexts expand available evidence. Checkpointing changes the current workspace response when the operator chooses a restore.

## Evidence gaps

Source-only assessment. No provider call, live reviewer, isolated-write test or checkpoint restore was run. The inherited tool-map limitation prevents any stronger claim about actual isolation in the write-subagent mode.
