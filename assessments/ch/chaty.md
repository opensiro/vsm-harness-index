---
harness_id: chaty
project_name: Chaty
repository: https://github.com/Fangyuan025/Chaty
review_ref: c7600c821aa7f6c84410f83f4615adad8b543f99
reviewed_at: 2026-12-04
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: —
autonomy_s3: P
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---

# Chaty

## Review boundary

- System in focus: One Code-mode session in the installed Chaty desktop application.
- Purpose and identity: Carry out a user's coding task in a chosen workspace with a locally hosted language model.
- Relevant environment: Workspace, operator, local inference engine and optional tool integrations.
- Standard-distribution boundary: Code mode renderer and agent/tool runtime, Tauri dispatch, packaged permission and runtime controls.
- Credited operating / distribution surfaces: Workspace selection, turn loop and result handling, session permissions, plan and changes display, stop and undo, local inference runtime management.
- Adjacent first-party surfaces excluded from ownership: Chat, media and document modes are adjacent tasks. Repository CI, benchmarks, test fixtures and development release decisions are outside session ownership.
- First-party operating / deployment modes considered: Interactive desktop Code mode, including plan, ordinary permission-controlled execution and continued turns. Reviewed optional tools and runtime-pack selection.
- Recursion level: One Code session. Independently stored conversations, helper processes and tool servers are outside this cell's decisive ownership.
- Reviewed revision: c7600c821aa7f6c84410f83f4615adad8b543f99
- Observation date: 2026-12-04
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The React Code workspace starts a native agent turn with session history, workspace, user-selected model and a set of permission callbacks. The loop dispatches typed operations through local tools and Tauri commands, and feeds their results back into the turn. There is also per-turn change tracking and persistent session history. [README.md](https://github.com/Fangyuan025/Chaty/blob/c7600c821aa7f6c84410f83f4615adad8b543f99/README.md#L63-L83); [src/components/CodeMode.tsx](https://github.com/Fangyuan025/Chaty/blob/c7600c821aa7f6c84410f83f4615adad8b543f99/src/components/CodeMode.tsx#L2625-L2691); [src/lib/agentLoop.ts](https://github.com/Fangyuan025/Chaty/blob/c7600c821aa7f6c84410f83f4615adad8b543f99/src/lib/agentLoop.ts#L5929-L5980); [src/lib/agentLoop.ts](https://github.com/Fangyuan025/Chaty/blob/c7600c821aa7f6c84410f83f4615adad8b543f99/src/lib/agentLoop.ts#L6390-L6403)

## Operational model

The model chooses workspace inspection, edits and checks and can change the next action after an observation. The session operator can revise permissions or stop current work from the live session UI. [src/components/CodeMode.tsx](https://github.com/Fangyuan025/Chaty/blob/c7600c821aa7f6c84410f83f4615adad8b543f99/src/components/CodeMode.tsx#L1396-L1419); [src/components/CodeMode.tsx](https://github.com/Fangyuan025/Chaty/blob/c7600c821aa7f6c84410f83f4615adad8b543f99/src/components/CodeMode.tsx#L2190-L2212); [src/lib/agentLoop.ts](https://github.com/Fangyuan025/Chaty/blob/c7600c821aa7f6c84410f83f4615adad8b543f99/src/lib/agentLoop.ts#L5929-L5966); [src/lib/agentLoop.ts](https://github.com/Fangyuan025/Chaty/blob/c7600c821aa7f6c84410f83f4615adad8b543f99/src/lib/agentLoop.ts#L6390-L6403)

## S1 — Operations

- State: A
- Function: Deliver coding work in the selected workspace.
- Disturbance / variety regulated: Task ambiguity, changes in the tree and tool results.
- Decisive decision or feedback right: Choose coding operations and the next step from their results.
- Decision owner: The local language model inside the native Code loop.
- Supporting / enforcement mechanisms: Tool registry and dispatch, Tauri workspace commands, permission rules, iteration limits and operator callbacks.
- Closure path: A chosen call runs or yields a refusal. The turn receives the resulting observation and selects the next action or gives a final response.
- Boundary reachability: Code mode runs the turn with active workspace and model from the ordinary desktop UI.
- Why this is / is not agent-owned: The dispatcher can validate and execute a selected action. Removing model discretion removes the selection and result-dependent continuation.
- Evidence: [src/components/CodeMode.tsx](https://github.com/Fangyuan025/Chaty/blob/c7600c821aa7f6c84410f83f4615adad8b543f99/src/components/CodeMode.tsx#L2625-L2669); [src/lib/agentLoop.ts](https://github.com/Fangyuan025/Chaty/blob/c7600c821aa7f6c84410f83f4615adad8b543f99/src/lib/agentLoop.ts#L4342-L4360); [src/lib/agentLoop.ts](https://github.com/Fangyuan025/Chaty/blob/c7600c821aa7f6c84410f83f4615adad8b543f99/src/lib/agentLoop.ts#L5929-L5980); [src/lib/agentLoop.ts](https://github.com/Fangyuan025/Chaty/blob/c7600c821aa7f6c84410f83f4615adad8b543f99/src/lib/agentLoop.ts#L6390-L6403)
- Basis: structural
- Confidence: medium
- Caveats: Execution authority depends on the selected permission mode and supported model.

## S2 — Coordination

- State: —
- Function: No supplied coordination among distinct autonomous operations units at this session boundary.
- Disturbance / variety regulated: Potential interference from concurrently operating coding agents.
- Decisive decision or feedback right: No supplied inter-unit decision path established.
- Decision owner: No owner evidenced.
- Supporting / enforcement mechanisms: Session grouping, queued input, tool dispatch and background command output.
- Closure path: No distinct inter-unit corrective return established.
- Boundary reachability: No supported inter-unit regulation surfaced.
- Why this is / is not agent-owned: Tools and background shell jobs carry out the decisions of the same session agent.
- Evidence: [README.md](https://github.com/Fangyuan025/Chaty/blob/c7600c821aa7f6c84410f83f4615adad8b543f99/README.md#L63-L73); [src/components/CodeMode.tsx](https://github.com/Fangyuan025/Chaty/blob/c7600c821aa7f6c84410f83f4615adad8b543f99/src/components/CodeMode.tsx#L2406-L2425); [src/lib/agentLoop.ts](https://github.com/Fangyuan025/Chaty/blob/c7600c821aa7f6c84410f83f4615adad8b543f99/src/lib/agentLoop.ts#L4342-L4387); [src/lib/sessionGroups.ts](https://github.com/Fangyuan025/Chaty/blob/c7600c821aa7f6c84410f83f4615adad8b543f99/src/lib/sessionGroups.ts)
- Basis: structural
- Confidence: medium
- Caveats: Session visibility and tool-server integration can support operator coordination outside the assessed loop.

### Absence scope

- Surfaces inspected: Code turn start and queue, workspace tools, background commands and session grouping.
- Plausible first-party paths checked: Multiple conversations, background execution, tool integrations and turn interruption.
- Why no material first-party path remains: These paths archive, queue or execute work for one native decision-maker per session. No separate S1s and no feedback for inter-S1 conflict are wired into the Code session.

## S3 — Inside-and-now control

- State: P
- Function: Supervise and constrain the current Code session from its live state.
- Disturbance / variety regulated: Divergence from operator intent, unwanted continuing work and the changing risk of further edits.
- Decisive decision or feedback right: Set the session-wide permission regime or stop and redirect current execution.
- Decision owner: Session operator with authority over the workspace and ongoing session.
- Supporting / enforcement mechanisms: Live task plan, action/result and diff displays, per-session mode, approval callbacks, cancellation signal and queued input.
- Closure path: A mode change is applied in the session and can re-adjudicate an outstanding call. Stop reaches the running turn. Subsequent user input resumes or redirects with retained history.
- Boundary reachability: The native Code UI presents these controls and passes them to the running loop.
- Why this is / is not agent-owned: The human selects the scope and intervention. Runtime gates and model selection of task actions supply enforcement and S1 respectively.
- Evidence: [README.md](https://github.com/Fangyuan025/Chaty/blob/c7600c821aa7f6c84410f83f4615adad8b543f99/README.md#L63-L70); [src/components/CodeMode.tsx](https://github.com/Fangyuan025/Chaty/blob/c7600c821aa7f6c84410f83f4615adad8b543f99/src/components/CodeMode.tsx#L929-L954); [src/components/CodeMode.tsx](https://github.com/Fangyuan025/Chaty/blob/c7600c821aa7f6c84410f83f4615adad8b543f99/src/components/CodeMode.tsx#L1396-L1419); [src/components/CodeMode.tsx](https://github.com/Fangyuan025/Chaty/blob/c7600c821aa7f6c84410f83f4615adad8b543f99/src/components/CodeMode.tsx#L2190-L2212); [src/components/CodeMode.tsx](https://github.com/Fangyuan025/Chaty/blob/c7600c821aa7f6c84410f83f4615adad8b543f99/src/components/CodeMode.tsx#L2406-L2425); [src/components/CodeMode.tsx](https://github.com/Fangyuan025/Chaty/blob/c7600c821aa7f6c84410f83f4615adad8b543f99/src/components/CodeMode.tsx#L2668-L2691)
- Basis: structural
- Confidence: medium
- Caveats: The parent mode is local to the Code session. A one-tool approval alone does not furnish the whole-session decision.
- Whole-system current view: Current Code session plan, live action/results, pending decisions and changes in the selected workspace.
- Current-control decision scope: Session-wide permission constraints and interruption/redirect of the current work.

## S3* — Complementary audit

- State: —
- Function: No independent complementary audit cycle was supplied for the Code turn.
- Disturbance / variety regulated: A task agent may claim completion despite an unverified change or a failed check.
- Decisive decision or feedback right: No separate audit judgment over underlying workspace or run state demonstrated.
- Decision owner: No independent audit agent or S3*-specific constructor shown.
- Supporting / enforcement mechanisms: The same loop keeps a verification ledger, shows diffs and nudges the model to run checks.
- Closure path: A nudge returns to the original S1 model; the reviewed path does not create an audit verdict with a separate witness.
- Boundary reachability: No independent audit actor in the Code-mode path.
- Why this is / is not agent-owned: Workspace output and run checks contribute to the operating agent's own verification. Developer benchmarking is outside the runtime.
- Evidence: [src/lib/agentLoop.ts](https://github.com/Fangyuan025/Chaty/blob/c7600c821aa7f6c84410f83f4615adad8b543f99/src/lib/agentLoop.ts#L5055-L5108); [src/lib/agentLoop.ts](https://github.com/Fangyuan025/Chaty/blob/c7600c821aa7f6c84410f83f4615adad8b543f99/src/lib/agentLoop.ts#L6125-L6180); [src/components/CodeMode.tsx](https://github.com/Fangyuan025/Chaty/blob/c7600c821aa7f6c84410f83f4615adad8b543f99/src/components/CodeMode.tsx#L2116-L2166); [docs/BENCHMARKS.md](https://github.com/Fangyuan025/Chaty/blob/c7600c821aa7f6c84410f83f4615adad8b543f99/docs/BENCHMARKS.md)
- Basis: structural
- Confidence: medium
- Caveats: Independent human inspection of visible edits can occur externally.

### Absence scope

- Surfaces inspected: Code verification gate, tool results and edit ledger, undo UI and benchmark harness documentation.
- Plausible first-party paths checked: Failed build and functional verification nudges, operator diffs, and the separately developed benchmark runner.
- Why no material first-party path remains: The turn gate reacts to the original execution ledger and hands work back to the same loop. Diff presentation is operator visibility and the benchmark is outside distribution-level Code oversight.

## S4 — Outside-and-then intelligence

- State: —
- Function: No supplied prospective intelligence judgment over future coding capability at this session boundary.
- Disturbance / variety regulated: Changing model/engine availability and information relevant to the task.
- Decisive decision or feedback right: No evidence that a shipped session actor evaluates external change and chooses a prospective capability strategy.
- Decision owner: No decisive S4 owner evidenced.
- Supporting / enforcement mechanisms: Web and workspace tools, compaction, skill loading and a host application runtime-pack manager.
- Closure path: The Code loop uses observations for the active task. Runtime-pack install stages an offered version, then activates it after a start probe.
- Boundary reachability: No session-owned adaptation decision wired from those mechanisms.
- Why this is / is not agent-owned: Fixed compatibility checks and newest-usable-pack selection keep the engine functional. They are not a prospective intelligence judgment by the Code agent.
- Evidence: [README.md](https://github.com/Fangyuan025/Chaty/blob/c7600c821aa7f6c84410f83f4615adad8b543f99/README.md#L127-L152); [README.md](https://github.com/Fangyuan025/Chaty/blob/c7600c821aa7f6c84410f83f4615adad8b543f99/README.md#L154-L188); [src/lib/agentLoop.ts](https://github.com/Fangyuan025/Chaty/blob/c7600c821aa7f6c84410f83f4615adad8b543f99/src/lib/agentLoop.ts#L3155-L3216); [src/lib/agentLoop.ts](https://github.com/Fangyuan025/Chaty/blob/c7600c821aa7f6c84410f83f4615adad8b543f99/src/lib/agentLoop.ts#L3518-L3552); [src-tauri/src/runtimes.rs](https://github.com/Fangyuan025/Chaty/blob/c7600c821aa7f6c84410f83f4615adad8b543f99/src-tauri/src/runtimes.rs#L566-L639); [src-tauri/src/runtimes.rs](https://github.com/Fangyuan025/Chaty/blob/c7600c821aa7f6c84410f83f4615adad8b543f99/src-tauri/src/runtimes.rs#L683-L767)
- Basis: structural
- Confidence: medium
- Caveats: Desktop operators can change engines. This assessment concerns the Code session, with host runtime management treated as environmental support.

### Absence scope

- Surfaces inspected: Code retrieval, skills and compaction paths, and host runtime settings, pack selection, compatibility probe and activation.
- Plausible first-party paths checked: A skill loaded from the host, a new engine pack, automatic latest selection, manual bundled fallback and in-task web observations.
- Why no material first-party path remains: Imports and pack checks give the session capabilities provisioned by the host. The session has no supplied actor that develops future capability options from external developments and returns an authoritative selection into its operating capability.

## S5 — Policy and identity

- State: —
- Function: No supplied settlement of Code-session identity or ultimate policy.
- Disturbance / variety regulated: Possible conflicts about scope, purpose and permitted action.
- Decisive decision or feedback right: No first-party escalation and settlement of an identity or ultimate-policy issue established.
- Decision owner: No supplied S5 owner in the assessed cell.
- Supporting / enforcement mechanisms: System prompt, task input and permission settings.
- Closure path: User answers and policy settings flow into a turn or its constraints without a separate identity/policy dispute path.
- Boundary reachability: No supported S5 closure surfaced.
- Why this is / is not agent-owned: Task clarifications and permission interventions stay at project task or current-control scope.
- Evidence: [src/lib/agentLoop.ts](https://github.com/Fangyuan025/Chaty/blob/c7600c821aa7f6c84410f83f4615adad8b543f99/src/lib/agentLoop.ts#L815-L853); [src/lib/agentLoop.ts](https://github.com/Fangyuan025/Chaty/blob/c7600c821aa7f6c84410f83f4615adad8b543f99/src/lib/agentLoop.ts#L5860-L5879); [src/components/CodeMode.tsx](https://github.com/Fangyuan025/Chaty/blob/c7600c821aa7f6c84410f83f4615adad8b543f99/src/components/CodeMode.tsx#L1396-L1419); [src/components/CodeMode.tsx](https://github.com/Fangyuan025/Chaty/blob/c7600c821aa7f6c84410f83f4615adad8b543f99/src/components/CodeMode.tsx#L2671-L2691)
- Basis: structural
- Confidence: medium
- Caveats: The external operator chooses the task and permission policy for their session.

### Absence scope

- Surfaces inspected: Code system prompt and task input, ask-user callback, mode switches and approval path.
- Plausible first-party paths checked: Task clarification, denied action and changed execution permissions.
- Why no material first-party path remains: These settle a task question or govern present tool use. The Code runtime does not route an identity or ultimate-policy conflict to an owner and apply an adjudicated policy to later operation.

## Recursion

The unit assessed is the selected workspace's Code session. Tool invocations and helper processes do not form recursively viable units inside it. A contributor's separate development workflow is outside this assessment.

## Variety and escalation

The model handles task variety through iterative tool feedback. The native UI alerts the workspace operator for pending permission or clarification, and the operator can interrupt or change session-wide constraints. This is the evidenced control return.

## Evidence gaps

Assessment is static source review at the frozen revision. No desktop build or live model session was run. Conclusions concern the default first-party operating paths at the declared Code-session boundary. Custom skills, independent companion agents and external tool servers may form different systems.
