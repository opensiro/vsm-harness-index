---
harness_id: miyu
project_name: Miyu
repository: https://github.com/miyu-agent/miyu
review_ref: 2e179f368faf15898acf7ae29bc8e356aa6b988c
reviewed_at: 2026-11-29
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: —
autonomy_s3: A(P)
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---

# Miyu

## Review boundary

- System in focus: One standard Miyu core workspace session, its local agent, and the sessions or scheduled turns it directly owns.
- Purpose and identity: Carry out user work with a persistent, tool-capable local assistant across terminal and web heads.
- Relevant environment: Local core and workspace, operator, configured inference providers and installed standard packages.
- Standard-distribution boundary: Bundled Rust core, session kernel, endpoint, standard tools and persona packages reached by the native terminal/web distribution.
- Credited operating / distribution surfaces: Built-in agent/tool turn, goal and loop control, child sessions and messages, plus persona and memory endpoints.
- Adjacent first-party surfaces excluded from ownership: Separately installed external plugins and venues, development harness, benchmark cases and OSS release governance.
- First-party operating / deployment modes considered: Local primary and child sessions, interactive or unattended turns, configured dynamic loops, and stock persona/memory surfaces.
- Recursion level: A controlling local workspace session with its child jobs and long-running goal. Other independent user sessions are outside its ownership.
- Reviewed revision: 2e179f368faf15898acf7ae29bc8e356aa6b988c
- Observation date: 2026-11-29
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Miyu separates session kernel and effect execution. The core creates sessions with a configured model and tool shelf. An actor dispatches tool calls and feeds completion into the session. Child sessions have their own turns, and scheduling can wake a session. A goal ledger encodes current commitments and the controls available to the running actor or operator.

## Operational model

The session model chooses calls, consumes tool results and may establish or end a long-running goal. A user can change or pause the goal at the same recursion. The core mediates tool permissions, session turns, scheduled wakeups and durable logs.

## S1 — Operations

- State: A
- Function: Perform a requested task through a model-selected sequence of workspace tools.
- Disturbance / variety regulated: Changing files, task ambiguity and failed tool actions.
- Decisive decision or feedback right: Select a registered tool and interpret the returned observation or finish the turn.
- Decision owner: The local session model. A child session owns action selection within its assigned job.
- Supporting / enforcement mechanisms: Rust session kernel and actor, standard tool registry, permission snapshots and event log.
- Closure path: The actor dispatches effects and turns tool completions into kernel inputs consumed by the continuing session.
- Boundary reachability: The shipped core creates a session with configured model, tools and ledger. Child tasks use the native spawner.
- Why this is / is not agent-owned: The session has a supplied model-to-tool-to-feedback action loop.
- Evidence: [crates/miyu-session/src/open.rs](https://github.com/miyu-agent/miyu/blob/2e179f368faf15898acf7ae29bc8e356aa6b988c/crates/miyu-session/src/open.rs#L158-L179), [crates/miyu-session/src/open.rs](https://github.com/miyu-agent/miyu/blob/2e179f368faf15898acf7ae29bc8e356aa6b988c/crates/miyu-session/src/open.rs#L235-L271), [crates/miyu-session/src/actor/run.rs](https://github.com/miyu-agent/miyu/blob/2e179f368faf15898acf7ae29bc8e356aa6b988c/crates/miyu-session/src/actor/run.rs#L14-L56), [crates/miyu-session/src/tools/back.rs](https://github.com/miyu-agent/miyu/blob/2e179f368faf15898acf7ae29bc8e356aa6b988c/crates/miyu-session/src/tools/back.rs#L81-L132), [crates/miyu-session/src/agents/spawner.rs](https://github.com/miyu-agent/miyu/blob/2e179f368faf15898acf7ae29bc8e356aa6b988c/crates/miyu-session/src/agents/spawner.rs#L95-L134)
- Basis: structural
- Confidence: high
- Caveats: A usable model and appropriate permissions are required.

## S2 — Coordination

- State: —
- Function: Attenuate interference across distinct operating child sessions.
- Disturbance / variety regulated: A parent and its children exchange messages while a recipient may already be running a turn.
- Decisive decision or feedback right: A sender selects the target and content. The kernel queues or starts the recipient's turn.
- Decision owner: Sender and recipient own task decisions. Kernel code governs turn delivery.
- Supporting / enforcement mechanisms: Child lineage, message/wake envelopes and busy-session schedule holding.
- Closure path: Messages reach the recipient's session and schedules resume when the target can accept a turn.
- Boundary reachability: The standard subagent, messaging and schedule packages supply these paths.
- Why this is / is not agent-owned: The current evidence supports delivery, recipient-local turn serialization and parent–child task direction.
- Evidence: [crates/miyu-basesystem/src/subagent.rs](https://github.com/miyu-agent/miyu/blob/2e179f368faf15898acf7ae29bc8e356aa6b988c/crates/miyu-basesystem/src/subagent.rs#L122-L185), [crates/miyu-basesystem/src/send_message.rs](https://github.com/miyu-agent/miyu/blob/2e179f368faf15898acf7ae29bc8e356aa6b988c/crates/miyu-basesystem/src/send_message.rs#L132-L210), [crates/miyu-endpoint/src/schedules/fire.rs](https://github.com/miyu-agent/miyu/blob/2e179f368faf15898acf7ae29bc8e356aa6b988c/crates/miyu-endpoint/src/schedules/fire.rs#L53-L70), [crates/miyu-kernel/src/session/messages.rs](https://github.com/miyu-agent/miyu/blob/2e179f368faf15898acf7ae29bc8e356aa6b988c/crates/miyu-kernel/src/session/messages.rs#L88-L123)
- Basis: structural
- Confidence: medium
- Caveats: Each session can hold an autonomous job.

### Absence scope

- Surfaces inspected: Subagent spawn and reports, sibling/parent messages, kernel delivery, busy-session schedule waiting and advisor claim handling.
- Plausible first-party paths checked: A first-party path that detects a shared-resource or commitment conflict between independently acting work units and feeds an adjustment back to those units.
- Why no material first-party path remains: The available locks and busy checks protect recipient turns or individual service calls. Message delivery and parent delegation leave shared-work conflict resolution to task-specific conventions.

## S3 — Inside-and-now control

- State: A(P)
- Function: Regulate the active long-running commitment of the local primary session.
- Disturbance / variety regulated: A multi-round goal can be attained, blocked, changed or interrupted while the session can continue to allocate new rounds.
- Decisive decision or feedback right: Own the goal's admission and terminal declaration in the agent path, or pause, revise and reauthorize it through the operator path.
- Decision owner: The session model in goal-tool mode. The local operator in the separate command mode.
- Supporting / enforcement mechanisms: Goal commands, journaled states, blocked-round guard, actor continuation and pending-turn checks.
- Closure path: Goal state persists. The actor opens another operating round only under the active running state. Ending or pausing the goal suppresses further rounds.
- Boundary reachability: The standard local goal package exposes the model tool and the user command. Core and actor apply their decisions.
- Why this is / is not agent-owned: The model has authority to establish or end a continuing commitment. The human controls the adjacent authorized pause/edit/resume path.
- Evidence: [resources/software/goal/tools/goal.json](https://github.com/miyu-agent/miyu/blob/2e179f368faf15898acf7ae29bc8e356aa6b988c/resources/software/goal/tools/goal.json#L1-L27), [crates/miyu-session/src/tools/goals.rs](https://github.com/miyu-agent/miyu/blob/2e179f368faf15898acf7ae29bc8e356aa6b988c/crates/miyu-session/src/tools/goals.rs#L37-L72), [crates/miyu-session/src/actor/goal/asked.rs](https://github.com/miyu-agent/miyu/blob/2e179f368faf15898acf7ae29bc8e356aa6b988c/crates/miyu-session/src/actor/goal/asked.rs#L20-L74), [crates/miyu-session/src/actor/goal.rs](https://github.com/miyu-agent/miyu/blob/2e179f368faf15898acf7ae29bc8e356aa6b988c/crates/miyu-session/src/actor/goal.rs#L169-L219), [crates/miyu-endpoint/src/commands/goal.rs](https://github.com/miyu-agent/miyu/blob/2e179f368faf15898acf7ae29bc8e356aa6b988c/crates/miyu-endpoint/src/commands/goal.rs#L110-L177), [crates/miyu-kernel/src/session/goal.rs](https://github.com/miyu-agent/miyu/blob/2e179f368faf15898acf7ae29bc8e356aa6b988c/crates/miyu-kernel/src/session/goal.rs#L16-L65)
- Basis: structural
- Confidence: medium
- Caveats: The witness is current control over one session's long-running commitment and future execution rounds.
- Whole-system current view: The session goal state, round index and limit, blockage, actor vacancy, pending messages and ongoing commands at this recursion.
- Current-control decision scope: Set, maintain or end the active session commitment. Operator mode can also pause, revise and reauthorize the work.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Primary session model | Current work and goal status, completion or blockage | The goal tool writes a state accepted by the kernel. The actor changes whether it will start further rounds | [Tool and actor](https://github.com/miyu-agent/miyu/blob/2e179f368faf15898acf7ae29bc8e356aa6b988c/crates/miyu-session/src/actor/goal/asked.rs#L20-L74) |
| Parent (`P`) | Local operator | Goal status shown by the session, a block, a changed commitment or a restart | The command changes goal state or policy for allowed rounds, then the actor runs or withholds future rounds accordingly | [Operator path](https://github.com/miyu-agent/miyu/blob/2e179f368faf15898acf7ae29bc8e356aa6b988c/crates/miyu-endpoint/src/commands/goal.rs#L110-L177) |

## S3* — Complementary audit

- State: —
- Function: Verify an operation claim through complementary evidence access.
- Disturbance / variety regulated: A job may report success, or the main agent may request a second opinion.
- Decisive decision or feedback right: The advisor accepts a caller-written question. The separate child-job path gives back normal operational results.
- Decision owner: The first session chooses the question. A separate model answers from that question.
- Supporting / enforcement mechanisms: Advisor session, child job machinery, event and report logs, development tests.
- Closure path: Advice or child output is returned to the main session for the current task.
- Boundary reachability: The advisor and subagent are standard tool paths.
- Why this is / is not agent-owned: Advisor isolation offers a second reasoning actor. Access remains bounded to supplied question text.
- Evidence: [crates/miyu-basesystem/src/advisor.rs](https://github.com/miyu-agent/miyu/blob/2e179f368faf15898acf7ae29bc8e356aa6b988c/crates/miyu-basesystem/src/advisor.rs#L65-L95), [crates/miyu-session/src/agents/spawner.rs](https://github.com/miyu-agent/miyu/blob/2e179f368faf15898acf7ae29bc8e356aa6b988c/crates/miyu-session/src/agents/spawner.rs#L156-L190), [internal/blueprint/tools/advisor.md](https://github.com/miyu-agent/miyu/blob/2e179f368faf15898acf7ae29bc8e356aa6b988c/internal/blueprint/tools/advisor.md#L48-L65), [internal/blueprint/tools/advisor.md](https://github.com/miyu-agent/miyu/blob/2e179f368faf15898acf7ae29bc8e356aa6b988c/internal/blueprint/tools/advisor.md#L82-L88), [crates/miyu-basesystem/src/subagent.rs](https://github.com/miyu-agent/miyu/blob/2e179f368faf15898acf7ae29bc8e356aa6b988c/crates/miyu-basesystem/src/subagent.rs#L122-L186)
- Basis: structural
- Confidence: medium
- Caveats: A user can compose ordinary child tools into a task-specific check.

### Absence scope

- Surfaces inspected: Advisor configuration, child result paths, read-only child lifecycle, completion reports and development audit tests.
- Plausible first-party paths checked: A standard operation that independently reads original artifacts and sends a dedicated audit finding to an actor empowered to act on it.
- Why no material first-party path remains: The advisor receives caller-selected content and a bare tool-less snapshot. Generic child jobs and logs supply normal task execution and reporting surfaces.

## S4 — Outside-and-then intelligence

- State: —
- Function: Develop prospective adaptations to external changes in the session's operating environment.
- Disturbance / variety regulated: User conventions, evidence and context change across sessions.
- Decisive decision or feedback right: Store, revise or merge remembered material and optionally choose a subsequent loop wake.
- Decision owner: The active model and memory consolidation path operate under their supplied rules. The owner manages persona and memory inputs.
- Supporting / enforcement mechanisms: Persona memory, dream endpoint, recalls and goal/schedule ports.
- Closure path: Revised memories become later retrieval inputs. Schedule choices trigger further turns.
- Boundary reachability: Standard packages make memory and schedules reachable within the session.
- Why this is / is not agent-owned: The supplied paths preserve and reintroduce context and pace active work.
- Evidence: [crates/miyu-endpoint/src/memory/dream.rs](https://github.com/miyu-agent/miyu/blob/2e179f368faf15898acf7ae29bc8e356aa6b988c/crates/miyu-endpoint/src/memory/dream.rs#L19-L53), [crates/miyu-endpoint/src/memory/write.rs](https://github.com/miyu-agent/miyu/blob/2e179f368faf15898acf7ae29bc8e356aa6b988c/crates/miyu-endpoint/src/memory/write.rs#L18-L68), [crates/miyu-endpoint/src/schedules/port.rs](https://github.com/miyu-agent/miyu/blob/2e179f368faf15898acf7ae29bc8e356aa6b988c/crates/miyu-endpoint/src/schedules/port.rs#L45-L100), [internal/blueprint/memory.md](https://github.com/miyu-agent/miyu/blob/2e179f368faf15898acf7ae29bc8e356aa6b988c/internal/blueprint/memory.md#L137-L154)
- Basis: structural
- Confidence: medium
- Caveats: A task can ask the model to investigate a prospective topic.

### Absence scope

- Surfaces inspected: Memory extraction, consolidation, owner memory writes, dynamic loop, goals and persona refresh.
- Plausible first-party paths checked: A dedicated loop that investigates an external future, develops competing capability options and returns a chosen option to current regulation.
- Why no material first-party path remains: The inspected loops consolidate available context, reload supplied configuration and schedule work within the existing capability envelope.

## S5 — Policy and identity

- State: —
- Function: Close ultimate policy and identity decisions for the session organization.
- Disturbance / variety regulated: Persona, tools and permissions can change between turns.
- Decisive decision or feedback right: Load selected persona, preset and tool configuration into the next turn's policy.
- Decision owner: The operator owns source configuration and the core applies changes to the session.
- Supporting / enforcement mechanisms: Persona watcher, tool shelf, staged policy and activation at a turn boundary.
- Closure path: A changed snapshot is adopted by the session and supplies the next turn's permissions and tools.
- Boundary reachability: Persona refresh is wired into the shipped session actor.
- Why this is / is not agent-owned: The code supplies policy enactment and persona configuration.
- Evidence: [crates/miyu-session/src/actor/persona.rs](https://github.com/miyu-agent/miyu/blob/2e179f368faf15898acf7ae29bc8e356aa6b988c/crates/miyu-session/src/actor/persona.rs#L98-L166), [crates/miyu-kernel/src/session/policy.rs](https://github.com/miyu-agent/miyu/blob/2e179f368faf15898acf7ae29bc8e356aa6b988c/crates/miyu-kernel/src/session/policy.rs#L280-L323), [internal/blueprint/memory.md](https://github.com/miyu-agent/miyu/blob/2e179f368faf15898acf7ae29bc8e356aa6b988c/internal/blueprint/memory.md#L59-L68)
- Basis: structural
- Confidence: medium
- Caveats: The session goal changes its current obligation within the configured identity boundary.

### Absence scope

- Surfaces inspected: Persona/preset refresh, permission snapshot, goal state and package selection.
- Plausible first-party paths checked: A supplied pathway for an identity-level issue to reach a legitimate deciding actor and return as an authoritative resolution informed by current control and adaptation.
- Why no material first-party path remains: The observed authority paths apply operator-selected configurations and local goal changes within the supplied core.

## Recursion

Child jobs are distinct sessions with lineage. Advisor calls use a separate bare session. Continuation rounds remain within the original goal-owning session.

## Variety and escalation

Model/tool feedback, child results, and user input return into the parent turn or subsequent turns. A goal can become blocked, and operator resume reopens its round loop after inspection or restart.

## Evidence gaps

Static evidence from the frozen source. No provider, web front end or external bridge was run. Attribution is limited to the stated local session scope and its standard packages.
