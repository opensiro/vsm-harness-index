---
harness_id: jas-agent
project_name: jas-agent
repository: https://github.com/jasonli0226/jas-agent
review_ref: 57a525ccc0489c3a669f747607e26dcab0ca4ef7
reviewed_at: 2026-12-03
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: —
autonomy_s3: A(P)
autonomy_s3_star: —
autonomy_s4: P
autonomy_s5: —
---

# jas-agent

## Review boundary

- System in focus: Native jas coding chat and its bounded background task group; profile-backed capability adaptation and headless run mode.
- Purpose and identity: Local coding-agent harness with inspectable operations and reusable profile skills.
- Relevant environment: Owner, project files, provider, external task requirements and configured tools.
- Standard-distribution boundary: Installed Go binary, embedded manual skills, native chat/run/dream and supplied profile/task facilities.
- Credited operating / distribution surfaces: Session executor, chat task manager, owner TUI, skill-creator, profile discovery, dream and scenario checks.
- Adjacent first-party surfaces excluded from ownership: Repository-specific developer PR-review loop, CI, bench, planned learn/spec and removed farm.
- First-party operating / deployment modes considered: Interactive chat with optional approval, background researcher, headless jas run, profile skill authoring and owner-gated dream.
- Recursion level: One chat task group and its profile-backed continuing capability, not independent sessions across a fleet.
- Reviewed revision: 57a525ccc0489c3a669f747607e26dcab0ca4ef7
- Observation date: 2026-12-03
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Go provider/tool loop with JSONL events; chat composes a task manager and optional background research sessions. One-shot run optionally executes configured completion checks. Profiles and embedded skill instructions supply persistent capability context; dreams work on a staged memory copy. [core/session.go](https://github.com/jasonli0226/jas-agent/blob/57a525ccc0489c3a669f747607e26dcab0ca4ef7/core/session.go#L436-L529); [cmd/jas/chat.go](https://github.com/jasonli0226/jas-agent/blob/57a525ccc0489c3a669f747607e26dcab0ca4ef7/cmd/jas/chat.go#L367-L419); [core/loop.go](https://github.com/jasonli0226/jas-agent/blob/57a525ccc0489c3a669f747607e26dcab0ca4ef7/core/loop.go#L71-L134); [cmd/jas/dream_cmd.go](https://github.com/jasonli0226/jas-agent/blob/57a525ccc0489c3a669f747607e26dcab0ca4ef7/cmd/jas/dream_cmd.go#L239-L334); [cmd/jas/context.go](https://github.com/jasonli0226/jas-agent/blob/57a525ccc0489c3a669f747607e26dcab0ca4ef7/cmd/jas/context.go#L195-L230).

## Operational model

Foreground chooses coding actions and can start/inspect/stop background work. User can independently supervise the task group. Profile owner decides persistent skill changes; later sessions discover installed skills. Dream proposals do not change live memory until accepted. [tasks/tools.go](https://github.com/jasonli0226/jas-agent/blob/57a525ccc0489c3a669f747607e26dcab0ca4ef7/tasks/tools.go#L86-L155); [tasks/tools.go](https://github.com/jasonli0226/jas-agent/blob/57a525ccc0489c3a669f747607e26dcab0ca4ef7/tasks/tools.go#L223-L252); [tui/tasks.go](https://github.com/jasonli0226/jas-agent/blob/57a525ccc0489c3a669f747607e26dcab0ca4ef7/tui/tasks.go#L83-L119); [cmd/jas/manual/skill-creator/SKILL.md](https://github.com/jasonli0226/jas-agent/blob/57a525ccc0489c3a669f747607e26dcab0ca4ef7/cmd/jas/manual/skill-creator/SKILL.md#L20-L57); [cmd/jas/dream_apply.go](https://github.com/jasonli0226/jas-agent/blob/57a525ccc0489c3a669f747607e26dcab0ca4ef7/cmd/jas/dream_apply.go#L124-L155).

## S1 — Operations

- State: A
- Function: Execute coding tasks and research
- Disturbance / variety regulated: Changing workspace state and tool observations
- Decisive decision or feedback right: Choose tool calls, task steps and completion
- Decision owner: Native chat/run model
- Supporting / enforcement mechanisms: Executor, events, policy, budget and session loop
- Closure path: Tool results feed next model step; final response returned
- Boundary reachability: Both native chat and jas run construct agent sessions
- Why this is / is not agent-owned: Model chooses actions; Go runtime executes them
- Evidence: [core/session.go](https://github.com/jasonli0226/jas-agent/blob/57a525ccc0489c3a669f747607e26dcab0ca4ef7/core/session.go#L436-L529); [core/loop.go](https://github.com/jasonli0226/jas-agent/blob/57a525ccc0489c3a669f747607e26dcab0ca4ef7/core/loop.go#L71-L134); [cmd/jas/chat.go](https://github.com/jasonli0226/jas-agent/blob/57a525ccc0489c3a669f747607e26dcab0ca4ef7/cmd/jas/chat.go#L367-L419)
- Confidence: high
- Caveats: Static source inspection.
- Basis: structural


## S2 — Coordination

- State: —
- Function: No specific inter-S1 interference regulation established
- Disturbance / variety regulated: Potential interference among foreground work and concurrent research
- Decisive decision or feedback right: No coordination-specific decision path identified
- Decision owner: Not established
- Supporting / enforcement mechanisms: Read-only researchers, task results and manager limits
- Closure path: Not applicable
- Boundary reachability: Not applicable
- Why this is / is not agent-owned: Delegation and state delivery do not demonstrate regulation of a specific inter-S1 conflict
- Evidence: [cmd/jas/research.go](https://github.com/jasonli0226/jas-agent/blob/57a525ccc0489c3a669f747607e26dcab0ca4ef7/cmd/jas/research.go#L29-L70); [tasks/tools.go](https://github.com/jasonli0226/jas-agent/blob/57a525ccc0489c3a669f747607e26dcab0ca4ef7/tasks/tools.go#L86-L155); [tasks/research.go](https://github.com/jasonli0226/jas-agent/blob/57a525ccc0489c3a669f747607e26dcab0ca4ef7/tasks/research.go#L141-L169); [tui/profile.go](https://github.com/jasonli0226/jas-agent/blob/57a525ccc0489c3a669f747607e26dcab0ca4ef7/tui/profile.go#L37-L74)
- Confidence: medium
- Caveats: Read-only roles reduce write overlap; profile change stops tasks as supervisory control, not a peer feedback relation.
- Basis: structural

### Absence scope

- Surfaces inspected: Background task tools, researcher factory and delivery, profile-switch task stopping.
- Plausible first-party paths checked: Read-only delegation, result injection, tool scheduling, approval routing and stop-all.
- Why no material first-party path remains: These constrain access, convey observations and regulate commitments, not a specific witnessed conflict between distinct operational units with coordination feedback.


## S3 — Inside-and-now control

- State: A(P)
- Function: Control the current chat/task-group commitments
- Disturbance / variety regulated: Unnecessary, stalled or competing active background commitments
- Decisive decision or feedback right: Choose which active tasks to retain or stop, or redirect ongoing work
- Decision owner: Main chat model in never-approval mode; session owner in operator mode
- Supporting / enforcement mechanisms: Task status/output, task stop, cancellation, delivery and steering
- Closure path: Cancellation actually stops jobs; final task event/result returns to foreground. Operator steering enters subsequent model input.
- Boundary reachability: Native chat registers task management tools and TUI exposes same manager
- Why this is / is not agent-owned: Foreground model can decide current child commitment disposition without a human approval in never mode; operator independently controls group state through task view and stop
- Evidence: [cmd/jas/chat.go](https://github.com/jasonli0226/jas-agent/blob/57a525ccc0489c3a669f747607e26dcab0ca4ef7/cmd/jas/chat.go#L367-L419); [tasks/tools.go](https://github.com/jasonli0226/jas-agent/blob/57a525ccc0489c3a669f747607e26dcab0ca4ef7/tasks/tools.go#L86-L155); [tasks/tools.go](https://github.com/jasonli0226/jas-agent/blob/57a525ccc0489c3a669f747607e26dcab0ca4ef7/tasks/tools.go#L223-L252); [tasks/research.go](https://github.com/jasonli0226/jas-agent/blob/57a525ccc0489c3a669f747607e26dcab0ca4ef7/tasks/research.go#L141-L169); [tasks/manager.go](https://github.com/jasonli0226/jas-agent/blob/57a525ccc0489c3a669f747607e26dcab0ca4ef7/tasks/manager.go#L380-L414); [tui/tasks.go](https://github.com/jasonli0226/jas-agent/blob/57a525ccc0489c3a669f747607e26dcab0ca4ef7/tui/tasks.go#L83-L119); [core/approve.go](https://github.com/jasonli0226/jas-agent/blob/57a525ccc0489c3a669f747607e26dcab0ca4ef7/core/approve.go#L14-L82); [tui/run.go](https://github.com/jasonli0226/jas-agent/blob/57a525ccc0489c3a669f747607e26dcab0ca4ef7/tui/run.go#L448-L463)
- Confidence: high
- Caveats: Not a fleet supervisor; autonomous mode only where task_stop is ungated.
- Basis: structural
- Whole-system current view: Foreground has its own current task state and task_status/task_output for the entire bounded background group; operator has foreground transcript plus /tasks status and output.
- Current-control decision scope: Decide whether active background commitments should continue; stop jobs and receive finished events; operator additionally steers main or researcher.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Foreground model | Current task-group status/output in chat with never approval | Chooses task_stop; manager cancels and delivers resulting task state | [tasks/tools.go](https://github.com/jasonli0226/jas-agent/blob/57a525ccc0489c3a669f747607e26dcab0ca4ef7/tasks/tools.go#L86-L155); [tasks/tools.go](https://github.com/jasonli0226/jas-agent/blob/57a525ccc0489c3a669f747607e26dcab0ca4ef7/tasks/tools.go#L223-L252); [core/approve.go](https://github.com/jasonli0226/jas-agent/blob/57a525ccc0489c3a669f747607e26dcab0ca4ef7/core/approve.go#L14-L82); [tasks/research.go](https://github.com/jasonli0226/jas-agent/blob/57a525ccc0489c3a669f747607e26dcab0ca4ef7/tasks/research.go#L141-L169); [cmd/jas/chat.go](https://github.com/jasonli0226/jas-agent/blob/57a525ccc0489c3a669f747607e26dcab0ca4ef7/cmd/jas/chat.go#L367-L419) |
| Parent (`P`) | Session owner | Current transcript and /tasks list/output, including running researchers | Owner chooses stop or steering, manager cancels or queues feedback into model | [tui/tasks.go](https://github.com/jasonli0226/jas-agent/blob/57a525ccc0489c3a669f747607e26dcab0ca4ef7/tui/tasks.go#L83-L119); [tasks/manager.go](https://github.com/jasonli0226/jas-agent/blob/57a525ccc0489c3a669f747607e26dcab0ca4ef7/tasks/manager.go#L380-L414); [tui/run.go](https://github.com/jasonli0226/jas-agent/blob/57a525ccc0489c3a669f747607e26dcab0ca4ef7/tui/run.go#L448-L463); [core/session.go](https://github.com/jasonli0226/jas-agent/blob/57a525ccc0489c3a669f747607e26dcab0ca4ef7/core/session.go#L436-L529) |


## S3* — Complementary audit

- State: —
- Function: No qualifying runtime complementary audit path
- Disturbance / variety regulated: Possible divergence between claimed task success and actual work
- Decisive decision or feedback right: No specific independent audit actor/constructor for normal task outcome
- Decision owner: Not established
- Supporting / enforcement mechanisms: JSONL event trail, configured completion checks, separate generic researchers and dream memory reconciliation
- Closure path: Not applicable
- Boundary reachability: Not applicable
- Why this is / is not agent-owned: Ordinary checks return to the same worker; general researcher is not a supplied independent audit role
- Evidence: [cmd/jas/run_check.go](https://github.com/jasonli0226/jas-agent/blob/57a525ccc0489c3a669f747607e26dcab0ca4ef7/cmd/jas/run_check.go#L73-L93); [core/loop.go](https://github.com/jasonli0226/jas-agent/blob/57a525ccc0489c3a669f747607e26dcab0ca4ef7/core/loop.go#L71-L134); [cmd/jas/research.go](https://github.com/jasonli0226/jas-agent/blob/57a525ccc0489c3a669f747607e26dcab0ca4ef7/cmd/jas/research.go#L29-L70); [dream/prompt.go](https://github.com/jasonli0226/jas-agent/blob/57a525ccc0489c3a669f747607e26dcab0ca4ef7/dream/prompt.go#L10-L31); [.agents/skills/pr-review-loop/SKILL.md](https://github.com/jasonli0226/jas-agent/blob/57a525ccc0489c3a669f747607e26dcab0ca4ef7/.agents/skills/pr-review-loop/SKILL.md#L6-L53)
- Confidence: medium
- Caveats: Repository-specific PR reviewer excluded as dogfood. Dream compares stored knowledge with historical event evidence, not an independent current operational audit.
- Basis: structural

### Absence scope

- Surfaces inspected: Normal scenario checks, event trails, task researcher, dream and repository PR-review skill.
- Plausible first-party paths checked: Configured check command after successful answer, fresh generic research, dream comparing prior notes/logs, jas-repo reviewer skill.
- Why no material first-party path remains: Scenario checks are ordinary configured verification and same-worker retry; generic research requires user-defined audit composition; memory correction is not independent current operational evidence; reviewer skill is project-specific development material.


## S4 — Outside-and-then intelligence

- State: P
- Function: Adapt durable skill capability for future owner workflows
- Disturbance / variety regulated: External user requirements, near misses, repeated procedures and real task/workspace differences
- Decisive decision or feedback right: Owner accepts or rejects a proposed reusable skill; agent develops/tests it
- Decision owner: Profile owner as parent
- Supporting / enforcement mechanisms: Embedded skill-creator, fresh-session trigger tests, mandatory approval, skill discovery and prompt catalog
- Closure path: Accepted profile skill written, reloaded and discoverable in subsequent sessions; tests refine description/workflow
- Boundary reachability: Embedded manual installed and discovered as built-in skill; profile writes and future skill discovery native
- Why this is / is not agent-owned: Agent investigates and proposes changes but owner retains decisive approval for persistent profile capability
- Evidence: [cmd/jas/manual/skill-creator/SKILL.md](https://github.com/jasonli0226/jas-agent/blob/57a525ccc0489c3a669f747607e26dcab0ca4ef7/cmd/jas/manual/skill-creator/SKILL.md#L20-L57); [cmd/jas/manual/skill-creator/references/testing.md](https://github.com/jasonli0226/jas-agent/blob/57a525ccc0489c3a669f747607e26dcab0ca4ef7/cmd/jas/manual/skill-creator/references/testing.md#L3-L48); [cmd/jas/manual.go](https://github.com/jasonli0226/jas-agent/blob/57a525ccc0489c3a669f747607e26dcab0ca4ef7/cmd/jas/manual.go#L11-L49); [cmd/jas/setup.go](https://github.com/jasonli0226/jas-agent/blob/57a525ccc0489c3a669f747607e26dcab0ca4ef7/cmd/jas/setup.go#L378-L390); [core/approve.go](https://github.com/jasonli0226/jas-agent/blob/57a525ccc0489c3a669f747607e26dcab0ca4ef7/core/approve.go#L14-L82); [cmd/jas/context.go](https://github.com/jasonli0226/jas-agent/blob/57a525ccc0489c3a669f747607e26dcab0ca4ef7/cmd/jas/context.go#L195-L230); [cmd/jas/dream_cmd.go](https://github.com/jasonli0226/jas-agent/blob/57a525ccc0489c3a669f747607e26dcab0ca4ef7/cmd/jas/dream_cmd.go#L239-L334); [cmd/jas/dream_apply.go](https://github.com/jasonli0226/jas-agent/blob/57a525ccc0489c3a669f747607e26dcab0ca4ef7/cmd/jas/dream_apply.go#L124-L155); [cmd/jas/context.go](https://github.com/jasonli0226/jas-agent/blob/57a525ccc0489c3a669f747607e26dcab0ca4ef7/cmd/jas/context.go#L62-L82)
- Confidence: medium
- Caveats: Credit bounded skill-creator workflow, not planned jas learn or automatic skill promotion. Dream is additional owner-gated memory maintenance, not alone the prospective external witness.
- Basis: structural
- External distinction: Owner supplies concrete real requests the new skill should and should not handle; agent inspects actual project files and workflow conventions.
- Future / prospective distinction: Skill is intended to change performance on future requests, including positive/negative trigger cases and realistic test task.
- Adaptation option generated: Proposed SKILL.md, supporting scripts/references and revised description based on test outcomes.
- Path back into current capability / S3: Profile owner authorizes persistent skill write; discovery/reload exposes catalog entry to subsequent model requests; fresh test sessions and reported failures refine it.


## S5 — Policy and identity

- State: —
- Function: No established ultimate-policy or identity-resolution loop
- Disturbance / variety regulated: Potential identity/ultimate policy conflict
- Decisive decision or feedback right: No function-specific ultimate authority feedback beyond profile selection
- Decision owner: Not established
- Supporting / enforcement mechanisms: Owner profile selection, inherited instructions and policy gates
- Closure path: Not applicable
- Boundary reachability: Not applicable
- Why this is / is not agent-owned: Role/configuration selection and persistent-write approval alone do not establish an identity-level issue resolution loop
- Evidence: [cmd/jas/profile_chat.go](https://github.com/jasonli0226/jas-agent/blob/57a525ccc0489c3a669f747607e26dcab0ca4ef7/cmd/jas/profile_chat.go#L68-L132); [tui/profile.go](https://github.com/jasonli0226/jas-agent/blob/57a525ccc0489c3a669f747607e26dcab0ca4ef7/tui/profile.go#L37-L74); [cmd/jas/context.go](https://github.com/jasonli0226/jas-agent/blob/57a525ccc0489c3a669f747607e26dcab0ca4ef7/cmd/jas/context.go#L195-L230); [core/approve.go](https://github.com/jasonli0226/jas-agent/blob/57a525ccc0489c3a669f747607e26dcab0ca4ef7/core/approve.go#L14-L82); [dream/prompt.go](https://github.com/jasonli0226/jas-agent/blob/57a525ccc0489c3a669f747607e26dcab0ca4ef7/dream/prompt.go#L10-L31)
- Confidence: medium
- Caveats: Profile reload changes governing instructions, but no supplied mechanism resolves an ultimate-policy dispute or S3/S4 conflict as such.
- Basis: structural

### Absence scope

- Surfaces inspected: Profile switching, profile prompt construction, approval and dream prompt.
- Plausible first-party paths checked: Owner changes profile, inherits instructions, changes approval policy, authorizes persistent skills/memory; dream flags potential rule promotion.
- Why no material first-party path remains: These select or update supplied constraints and capabilities. No distinct identity or ultimate-policy issue resolution/return mechanism is supplied; dream explicitly cannot write governing AGENTS.md.

## Recursion

Researcher creates a separate session with a narrow tool registry and no task tools; no complete metasystem recursion inferred. [cmd/jas/research.go](https://github.com/jasonli0226/jas-agent/blob/57a525ccc0489c3a669f747607e26dcab0ca4ef7/cmd/jas/research.go#L29-L70).

## Variety and escalation

Context/token/turn limits, policy gates, task cancellation, status and owner steering constrain execution. Persistent skill/memory writes always ask the owner; no distinct algedonic channel established. [core/session.go](https://github.com/jasonli0226/jas-agent/blob/57a525ccc0489c3a669f747607e26dcab0ca4ef7/core/session.go#L436-L529); [core/approve.go](https://github.com/jasonli0226/jas-agent/blob/57a525ccc0489c3a669f747607e26dcab0ca4ef7/core/approve.go#L14-L82); [tasks/tools.go](https://github.com/jasonli0226/jas-agent/blob/57a525ccc0489c3a669f747607e26dcab0ca4ef7/tasks/tools.go#L223-L252).

## Evidence gaps

Pinned source and embedded instruction inspection only. No live model or provider run, no independent secondary semantic review, no evidence of deployed organization-wide coordination. Planned learn/spec and repository-specific PR review are not credited.
