---
harness_id: ply
project_name: Ply
repository: https://github.com/theolundqvist/plywake
review_ref: e2af87b0da97845d080d5c206ff1e44a8baf86f1
reviewed_at: 2026-12-15
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: —
autonomy_s3: ?
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---
# Ply

## Review boundary

- System in focus: One first-party self-hosted Ply daemon and its local coding sessions.
- Purpose and identity: Persistent tool-using coding work over host workspaces.
- Relevant environment: Configured model endpoint, host shell/files, operator, external coding harnesses and collaborators.
- Standard-distribution boundary: Rust server, native model runtime, agent CLI, desktop and supported local scheduling/observer surfaces; external model/provider services are environment.
- Credited operating / distribution surfaces: Native daemon, runtime, Bash tool, agent commands, inbox/history, schedules, observer and operator desktop.
- Adjacent first-party surfaces excluded from ownership: Unit/control tests, repository development instructions and deployment tooling as development evidence only; external Paseo/ACP host is not another first-party operational unit.
- First-party operating / deployment modes considered: Native self-hosted model gateway; operator desktop/CLI; nested agents, scheduled prompts, observer and imported-session handoff; ACP external provider integration.
- Recursion level: One deployment, sessions as operational cells; not the source-maintenance organization.
- Reviewed revision: e2af87b0da97845d080d5c206ff1e44a8baf86f1
- Observation date: 2026-12-15
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Ply implements a persistent Rust daemon with SQLite history and per-agent inboxes. Native model requests receive a single Bash tool; agent CLI commands provide nested sessions, notifications, jobs, schedules and workspace control. The daemon serializes a session's current turn and drains steering updates at tool boundaries, while distinct sessions can run concurrently. Operator desktop and CLI expose the same sessions. An independent-process observer labels runtime status from event history and final replies, but is read-only and not an outcome audit. Context trimming and model-effort choices regulate local turns. Live import transfers work from an external Paseo session; it does not place that external agent under the first-party daemon. [README.md](https://github.com/theolundqvist/plywake/blob/e2af87b0da97845d080d5c206ff1e44a8baf86f1/README.md#L13-L24); [README.md](https://github.com/theolundqvist/plywake/blob/e2af87b0da97845d080d5c206ff1e44a8baf86f1/README.md#L55-L72); [README.md](https://github.com/theolundqvist/plywake/blob/e2af87b0da97845d080d5c206ff1e44a8baf86f1/README.md#L99-L123); [src/daemon.rs](https://github.com/theolundqvist/plywake/blob/e2af87b0da97845d080d5c206ff1e44a8baf86f1/src/daemon.rs#L145-L175); [src/runtime.rs](https://github.com/theolundqvist/plywake/blob/e2af87b0da97845d080d5c206ff1e44a8baf86f1/src/runtime.rs#L225-L367); [src/agents.rs](https://github.com/theolundqvist/plywake/blob/e2af87b0da97845d080d5c206ff1e44a8baf86f1/src/agents.rs#L591-L695).

## Operational model

One native coding session absorbs task variety by choosing shell commands, observing results and iterating. Parent sessions may spawn additional autonomous sessions with separate prompts and outputs; notification returns results to the requesting session. This supplies nested operations but not automatically an autonomous metasystem. Deterministic scheduling, host permissions and user interventions are distinct from model discretion.

## S1 — Operations

- State: A
- Function: Autonomous coding and shell-based work.
- Disturbance / variety regulated: Changing task requirements and actual command results.
- Decisive decision or feedback right: Select shell actions, interpret outcomes, decide continuation or completion.
- Decision owner: Native model actor.
- Supporting / enforcement mechanisms: Bash schema, daemon, tool executor, history and inbox.
- Closure path: Inference receives history, model calls execute, results are collected, updates drained and loop continues until final answer with no pending work.
- Boundary reachability: The documented native server runs this runtime with its Bash tool and agent CLI.
- Why this is / is not agent-owned: Without the model the same discretionary shell actions are not selected.
- Evidence: [src/runtime.rs](https://github.com/theolundqvist/plywake/blob/e2af87b0da97845d080d5c206ff1e44a8baf86f1/src/runtime.rs#L217-L355); [src/runtime.rs](https://github.com/theolundqvist/plywake/blob/e2af87b0da97845d080d5c206ff1e44a8baf86f1/src/runtime.rs#L350-L367); [src/runtime/prompt.rs](https://github.com/theolundqvist/plywake/blob/e2af87b0da97845d080d5c206ff1e44a8baf86f1/src/runtime/prompt.rs#L11-L13); [README.md](https://github.com/theolundqvist/plywake/blob/e2af87b0da97845d080d5c206ff1e44a8baf86f1/README.md#L113-L123)
- Basis: structural
- Confidence: high
- Caveats: No live model or success claim.

## S2 — Coordination

- State: —
- Function: Multiple sessions can communicate; no shipped function-specific inter-S1 conflict-resolution relation established.
- Disturbance / variety regulated: Potential shared work and inter-agent messages; same-session ordering and DB contention are runtime integrity concerns.
- Decisive decision or feedback right: No first-party decisive cross-unit conflict regulation demonstrated.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Spawn, send, watch, wait, subscriptions and transactional session dispatch.
- Closure path: No demonstrated coordination decision about conflicting commitments returning to both units.
- Why this is / is not agent-owned: These channels transmit delegation and feedback, not a supplied decision specifically resolving interference among distinct S1 units.
- Evidence: [src/agents.rs](https://github.com/theolundqvist/plywake/blob/e2af87b0da97845d080d5c206ff1e44a8baf86f1/src/agents.rs#L591-L657); [src/daemon.rs](https://github.com/theolundqvist/plywake/blob/e2af87b0da97845d080d5c206ff1e44a8baf86f1/src/daemon.rs#L107-L175); [src/runtime.rs](https://github.com/theolundqvist/plywake/blob/e2af87b0da97845d080d5c206ff1e44a8baf86f1/src/runtime.rs#L350-L367); [README.md](https://github.com/theolundqvist/plywake/blob/e2af87b0da97845d080d5c206ff1e44a8baf86f1/README.md#L99-L101); [tests/control.rs](https://github.com/theolundqvist/plywake/blob/e2af87b0da97845d080d5c206ff1e44a8baf86f1/tests/control.rs)
- Basis: structural
- Confidence: high
- Caveats: Live Paseo handoff addresses external source/destination sessions; original external harness is not another first-party Ply S1 unit.

### Absence scope

- Surfaces inspected: Agent commands, daemon inbox/dispatch/subscriptions, runtime drain, live import docs and control tests.
- Plausible first-party paths checked: Completion notification, queued steering, session serialization, shared panes and external handoff.
- Why no material first-party path remains: Messaging, same-session integrity, presentation or cross-boundary transfer, not a first-party cross-S1 interference decision and return.

## S3 — Inside-and-now control

- State: ?
- Function: Potential multi-session supervision; whole-system current-control ownership unresolved.
- Disturbance / variety regulated: Competing commitments and provider capacity may require choices across the deployment.
- Decisive decision or feedback right: Potential choice to change model/effort, stop a session or reschedule from current deployment view.
- Decision owner: Actors with commands can choose local interventions; evidence does not establish a legitimate whole-system discretionary controller in a defined supervisory mode.
- Supporting / enforcement mechanisms: Session tree/list/show, stop/resume/model commands, usage monitor and scheduler.
- Closure path: Commands alter target session or next request; relation to whole-deployment prioritization and authority remains unestablished.
- Why this is / is not agent-owned: Commands enforce selected local actions; access to all sessions alone does not demonstrate S3.
- Evidence: [src/agents.rs](https://github.com/theolundqvist/plywake/blob/e2af87b0da97845d080d5c206ff1e44a8baf86f1/src/agents.rs#L470-L507); [src/agents.rs](https://github.com/theolundqvist/plywake/blob/e2af87b0da97845d080d5c206ff1e44a8baf86f1/src/agents.rs#L659-L695); [src/schedule.rs](https://github.com/theolundqvist/plywake/blob/e2af87b0da97845d080d5c206ff1e44a8baf86f1/src/schedule.rs#L106-L151); [README.md](https://github.com/theolundqvist/plywake/blob/e2af87b0da97845d080d5c206ff1e44a8baf86f1/README.md#L105-L109); [src/quota.rs](https://github.com/theolundqvist/plywake/blob/e2af87b0da97845d080d5c206ff1e44a8baf86f1/src/quota.rs)
- Basis: unknown
- Confidence: medium
- Caveats: Concrete operator/parent-agent path; need evidence of whole-system resource/commitment scope and returned supervisory judgment.

## S3* — Complementary audit

- State: —
- Function: Observer classifies session status; no supplied complementary audit of operational output claims closed into current control.
- Disturbance / variety regulated: Visibility of waits, runtime errors and final-reply status.
- Decisive decision or feedback right: No qualifying independent audit decision or finding-return path demonstrated.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Read-only states observer, logs, event history and optional Jev classifier.
- Closure path: Observer emits status labels without scheduling, stopping or waking agents.
- Why this is / is not agent-owned: Jev sees a final reply, not independently verified task output. Raw event reads support status, not a supplied independent control audit loop.
- Evidence: [src/states.rs](https://github.com/theolundqvist/plywake/blob/e2af87b0da97845d080d5c206ff1e44a8baf86f1/src/states.rs#L1-L5); [src/states.rs](https://github.com/theolundqvist/plywake/blob/e2af87b0da97845d080d5c206ff1e44a8baf86f1/src/states.rs#L23-L83); [src/states.rs](https://github.com/theolundqvist/plywake/blob/e2af87b0da97845d080d5c206ff1e44a8baf86f1/src/states.rs#L145-L235); [README.md](https://github.com/theolundqvist/plywake/blob/e2af87b0da97845d080d5c206ff1e44a8baf86f1/README.md#L64-L72); [docs/session-state.md](https://github.com/theolundqvist/plywake/blob/e2af87b0da97845d080d5c206ff1e44a8baf86f1/docs/session-state.md)
- Basis: structural
- Confidence: high
- Caveats: Generic spawned reviewer does not establish complementary organizational audit.

### Absence scope

- Surfaces inspected: Observer, event/transcript handling, agent spawn/logs/watch and evaluation notes.
- Plausible first-party paths checked: Status classification from reply, raw foreground command traces, ordinary delegated review and log inspection.
- Why no material first-party path remains: Classifier re-labels status, never regulates operations; no supplied independent task-claim verification path with findings returned to control.

## S4 — Outside-and-then intelligence

- State: —
- Function: No supplied external/future-oriented adaptation loop.
- Disturbance / variety regulated: Context length, model selection, provider capacity and scheduled prompts are operational changes.
- Decisive decision or feedback right: No decisive future environmental adaptation judgment established.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Context compaction, auto effort, scheduled tasks, provider retry and external integration.
- Closure path: Local settings and summaries change context for ongoing work, not future capability through an S4 loop.
- Why this is / is not agent-owned: Per-turn effort selection and context maintenance are task/runtime regulation, not prospective organizational adaptation.
- Evidence: [src/runtime.rs](https://github.com/theolundqvist/plywake/blob/e2af87b0da97845d080d5c206ff1e44a8baf86f1/src/runtime.rs#L262-L317); [src/runtime.rs](https://github.com/theolundqvist/plywake/blob/e2af87b0da97845d080d5c206ff1e44a8baf86f1/src/runtime.rs#L370-L394); [src/schedule.rs](https://github.com/theolundqvist/plywake/blob/e2af87b0da97845d080d5c206ff1e44a8baf86f1/src/schedule.rs#L129-L151); [README.md](https://github.com/theolundqvist/plywake/blob/e2af87b0da97845d080d5c206ff1e44a8baf86f1/README.md#L54-L62)
- Basis: structural
- Confidence: high
- Caveats: Generic scheduler does not supply an S4-specific path.

### Absence scope

- Surfaces inspected: Runtime context/auto effort, provider handling, automation commands and README.
- Plausible first-party paths checked: Prospective capability change from context summaries, model changes, cron, provider usage and imported history.
- Why no material first-party path remains: Current tasks, context preservation and user-selected triggers; no shipped environmental/prospective assessment and adaptation return path.

## S5 — Policy and identity

- State: —
- Function: No supplied identity or ultimate-policy decision loop.
- Disturbance / variety regulated: Configured operational constraints and workspace goals.
- Decisive decision or feedback right: No qualifying identity-level matter and ultimate-policy decision established.
- Decision owner: None established.
- Supporting / enforcement mechanisms: System prompt, local AGENTS instructions, skills, operator settings and server permissions.
- Closure path: Instructions shape task execution; no explicit identity-policy question/decision/return loop.
- Why this is / is not agent-owned: Static configuration or local user control is not evidence of a closed S5.
- Evidence: [src/runtime/prompt.rs](https://github.com/theolundqvist/plywake/blob/e2af87b0da97845d080d5c206ff1e44a8baf86f1/src/runtime/prompt.rs#L63-L110); [README.md](https://github.com/theolundqvist/plywake/blob/e2af87b0da97845d080d5c206ff1e44a8baf86f1/README.md#L113-L125); [src/agents.rs](https://github.com/theolundqvist/plywake/blob/e2af87b0da97845d080d5c206ff1e44a8baf86f1/src/agents.rs#L683-L695)
- Basis: structural
- Confidence: high
- Caveats: Local operator authority is real; no function-specific S5 parent governance established.

### Absence scope

- Surfaces inspected: Runtime prompt assembly, local instructions/skills, operator/server configuration, agent model commands.
- Plausible first-party paths checked: Identity-setting prompt, host configuration, local approval/steering and repository development instructions.
- Why no material first-party path remains: Setup/operation constraints rather than a shipped ultimate-policy issue, legitimate decision and return loop.

## Recursion

Parent and child coding sessions may each run their own operational loop. The deployment is the system-in-focus; parent task delegation and external imported sessions do not themselves prove metasystem closure.

## Variety and escalation

Queued/steered messages, shell feedback, provider retry and operator stop/resume handle local disturbances. A session can report blockers to its requester. No separately evidenced algedonic organizational decision loop asserted.

## Evidence gaps

S3 remains unknown because a function-specific whole-deployment current-control authority and return path are not established for the plausible operator/parent-agent mode. No live provider runs or empirical outcome verification were performed. Public source was inspected at the pinned revision; repository license is unverified, and no upstream code is redistributed.
