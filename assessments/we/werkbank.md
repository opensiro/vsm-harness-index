---
harness_id: werkbank
project_name: Werkbank
repository: https://github.com/juandroo1/werkbank
review_ref: 3b4bf9b07064a2cff776c8132d8d2593d8b63902
reviewed_at: 2026-12-04
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: —
autonomy_s3: P
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---

# Werkbank

## Review boundary

- System in focus: One native Werkbank coding session.
- Purpose and identity: Terminal or headless agent performs coding tasks in a workspace.
- Relevant environment: User, model provider, workspace, Docker sandbox and tools.
- Standard-distribution boundary: Native .NET CLI, core loop, supported backends and session tools.
- Credited operating / distribution surfaces: Interactive and headless runtime, agent loop, permission gate, session state and sandbox.
- Adjacent first-party surfaces excluded from ownership: Developer workflow, specs, CI, bench and security evaluation plans, tests; external Claude Code is a model backend with its own tools disabled.
- First-party operating / deployment modes considered: Interactive and headless; API, Claude Code model adapter and replay (test-only).
- Recursion level: One session, not a fleet or project maintainers.
- Reviewed revision: 3b4bf9b07064a2cff776c8132d8d2593d8b63902
- Observation date: 2026-12-04
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The runtime creates a model, frozen prompt, sandbox, permission gate and fixed native tools. The loop retains transcript and context; interactive and headless modes share the runtime. No multi-agent scheduler is supplied. [SessionRuntime.cs](https://github.com/juandroo1/werkbank/blob/3b4bf9b07064a2cff776c8132d8d2593d8b63902/src/Werkbank.Cli/SessionRuntime.cs); [SessionTools.cs](https://github.com/juandroo1/werkbank/blob/3b4bf9b07064a2cff776c8132d8d2593d8b63902/src/Werkbank.Cli/SessionTools.cs).

## Operational model

The coding agent chooses file inspection/editing, commands and todo operations; dispatcher and sandbox execute/enforce decisions. Human session supervision is separate from task execution. Developer benchmark plans are not credited as operational owners.

## S1 — Operations

- State: A
- Function: Modify and inspect a coding workspace to satisfy a supplied task.
- Disturbance / variety regulated: Task uncertainty, tool outcomes and command failures.
- Decisive decision or feedback right: Choose tool actions and continue or finish from observations.
- Decision owner: Model acting in native agent loop.
- Supporting / enforcement mechanisms: Tool registry, dispatcher, permissions, Docker sandbox, transcript and iteration/cost limits.
- Closure path: Model selects tools; dispatcher executes them; results enter conversation and next model request; final response terminates run.
- Boundary reachability: Interactive session and headless run instantiate same native runtime and loop.
- Why this is / is not agent-owned: Removing model discretion leaves a dispatcher but no choice of operational actions.
- Evidence: [src/Werkbank.Core/Agent/AgentLoop.cs](https://github.com/juandroo1/werkbank/blob/3b4bf9b07064a2cff776c8132d8d2593d8b63902/src/Werkbank.Core/Agent/AgentLoop.cs#L323-L419); [src/Werkbank.Cli/SessionTools.cs](https://github.com/juandroo1/werkbank/blob/3b4bf9b07064a2cff776c8132d8d2593d8b63902/src/Werkbank.Cli/SessionTools.cs); [src/Werkbank.Cli/SessionRuntime.cs](https://github.com/juandroo1/werkbank/blob/3b4bf9b07064a2cff776c8132d8d2593d8b63902/src/Werkbank.Cli/SessionRuntime.cs)
- Basis: structural
- Confidence: high
- Caveats: No live model or Docker run; headless can carry out allowed tasks.

## S2 — Coordination

- State: —
- Function: No supplied inter-S1 regulation at session boundary.
- Disturbance / variety regulated: No concrete interference between distinct autonomous work units established.
- Decisive decision or feedback right: None established.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Serial tool calls, per-session sandbox and todo list.
- Closure path: Not applicable.
- Boundary reachability: Not applicable.
- Why this is / is not agent-owned: One operating loop; tools and todo items are not autonomous S1 units.
- Evidence: [src/Werkbank.Cli/SessionTools.cs](https://github.com/juandroo1/werkbank/blob/3b4bf9b07064a2cff776c8132d8d2593d8b63902/src/Werkbank.Cli/SessionTools.cs); [src/Werkbank.Core/Agent/AgentLoop.cs](https://github.com/juandroo1/werkbank/blob/3b4bf9b07064a2cff776c8132d8d2593d8b63902/src/Werkbank.Core/Agent/AgentLoop.cs#L323-L419); [src/Werkbank.Cli/SessionRuntime.cs](https://github.com/juandroo1/werkbank/blob/3b4bf9b07064a2cff776c8132d8d2593d8b63902/src/Werkbank.Cli/SessionRuntime.cs)
- Basis: structural
- Confidence: high
- Caveats: Independent sessions can share a host, but no joint coordination system is supplied.

### Absence scope

- Surfaces inspected: Native session tools, agent loop, runtime and documented session modes.
- Plausible first-party paths checked: Parallel sessions, todo list, sandbox isolation and tool sequencing.
- Why no material first-party path remains: These isolate sessions or order operations within one agent; there is no distinct inter-unit conflict feedback or coordination owner.

## S3 — Inside-and-now control

- State: P
- Function: Operator regulates present session as a whole.
- Disturbance / variety regulated: Misaligned work, escalating usage and unsafe or excessive tool commitments.
- Decisive decision or feedback right: Choose session-wide permission mode or interrupt and redirect work using current session view.
- Decision owner: Human session operator acting as parent; headless preset budget does not supply an autonomous S3 owner.
- Supporting / enforcement mechanisms: Terminal observer, cost and todo commands, mode notices, permission gate and cancellation.
- Closure path: Mode change updates live gate and model notice for subsequent operations; interruption ends current run and next user input can redirect session.
- Boundary reachability: Native interactive loop exposes session-wide view and control commands.
- Why this is / is not agent-owned: Mode selection and redirection are human decisions; agent selects task actions within these constraints.
- Evidence: [src/Werkbank.Cli/InteractiveSession.cs](https://github.com/juandroo1/werkbank/blob/3b4bf9b07064a2cff776c8132d8d2593d8b63902/src/Werkbank.Cli/InteractiveSession.cs#L162-L305); [src/Werkbank.Permissions/PermissionGate.cs](https://github.com/juandroo1/werkbank/blob/3b4bf9b07064a2cff776c8132d8d2593d8b63902/src/Werkbank.Permissions/PermissionGate.cs#L94-L192); [src/Werkbank.Core/Agent/AgentLoop.cs](https://github.com/juandroo1/werkbank/blob/3b4bf9b07064a2cff776c8132d8d2593d8b63902/src/Werkbank.Core/Agent/AgentLoop.cs#L323-L419); [src/Werkbank.Cli/Terminal/SessionView.cs](https://github.com/juandroo1/werkbank/blob/3b4bf9b07064a2cff776c8132d8d2593d8b63902/src/Werkbank.Cli/Terminal/SessionView.cs)
- Basis: structural
- Confidence: medium
- Caveats: Session boundary only; no fleet-level control or autonomous resource bargaining; isolated approval alone not credited.
- Whole-system current view: Current session progress, tool calls/results, todo state, cumulative token/cost and run status.
- Current-control decision scope: Session-wide action permissions and intervention in current work, not merely a one-tool approval.

## S3* — Complementary audit

- State: —
- Function: No supplied independent operational audit judgment in the assessed session.
- Disturbance / variety regulated: Potential divergence of agent reports from workspace reality.
- Decisive decision or feedback right: No independent audit decision path established.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Transcript, diffs, sandbox and ordinary command tests.
- Closure path: Not applicable.
- Boundary reachability: Not applicable.
- Why this is / is not agent-owned: Raw diff and logs are visibility/support, not independent agent audit; development benchmark is adjacent.
- Evidence: [src/Werkbank.Cli/SessionRuntime.cs](https://github.com/juandroo1/werkbank/blob/3b4bf9b07064a2cff776c8132d8d2593d8b63902/src/Werkbank.Cli/SessionRuntime.cs); [README.md](https://github.com/juandroo1/werkbank/blob/3b4bf9b07064a2cff776c8132d8d2593d8b63902/README.md); [src/Werkbank.Bench/Program.cs](https://github.com/juandroo1/werkbank/blob/3b4bf9b07064a2cff776c8132d8d2593d8b63902/src/Werkbank.Bench/Program.cs); [specs/001-werkbank/tasks.md](https://github.com/juandroo1/werkbank/blob/3b4bf9b07064a2cff776c8132d8d2593d8b63902/specs/001-werkbank/tasks.md)
- Basis: structural
- Confidence: medium
- Caveats: An operator may inspect artifacts externally; no supplied autonomous audit judgment and feedback path shown.

### Absence scope

- Surfaces inspected: Native session reporting, workspace diff, transcript and benchmark/security development plan.
- Plausible first-party paths checked: Separate test execution, raw git diff, replay backend, planned hidden-test benchmark and security suite.
- Why no material first-party path remains: Routine observations and developer evaluation are not a first-party complementary audit actor/feedback path in the session distribution.

## S4 — Outside-and-then intelligence

- State: —
- Function: No supplied prospective capability adaptation loop.
- Disturbance / variety regulated: Potential future model/tool/environment changes.
- Decisive decision or feedback right: No shipped adaptation judgment and return to current capability identified.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Model/backend settings, prompt construction and context compaction.
- Closure path: Not applicable.
- Boundary reachability: Not applicable.
- Why this is / is not agent-owned: Summarization preserves current work; planned experiments are repository development rather than runtime adaptation.
- Evidence: [src/Werkbank.Core/Agent/AgentLoop.cs](https://github.com/juandroo1/werkbank/blob/3b4bf9b07064a2cff776c8132d8d2593d8b63902/src/Werkbank.Core/Agent/AgentLoop.cs#L441-L510); [README.md](https://github.com/juandroo1/werkbank/blob/3b4bf9b07064a2cff776c8132d8d2593d8b63902/README.md); [specs/001-werkbank/tasks.md](https://github.com/juandroo1/werkbank/blob/3b4bf9b07064a2cff776c8132d8d2593d8b63902/specs/001-werkbank/tasks.md); [src/Werkbank.Cli/SessionRuntime.cs](https://github.com/juandroo1/werkbank/blob/3b4bf9b07064a2cff776c8132d8d2593d8b63902/src/Werkbank.Cli/SessionRuntime.cs)
- Basis: structural
- Confidence: medium
- Caveats: Development measurements may eventually inform project changes, outside session boundary.

### Absence scope

- Surfaces inspected: Agent loop, compaction, system prompt construction, model configuration and bench roadmap.
- Plausible first-party paths checked: Refusal handling, context summarization, model choice, planned ablations and security evaluation.
- Why no material first-party path remains: No external-and-prospective distinctions drive a supported adaptation decision and return to present session capability.

## S5 — Policy and identity

- State: —
- Function: No supplied runtime ultimate-policy closure at this boundary.
- Disturbance / variety regulated: Potential changes to system purpose and ultimate policy.
- Decisive decision or feedback right: No identity-level escalation and returned decision path established.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Frozen prompt, path and permission rules, operator mode and sandbox configuration.
- Closure path: Not applicable.
- Boundary reachability: Not applicable.
- Why this is / is not agent-owned: Mode changes regulate current activity rather than settle ultimate purpose; startup rules bound but do not close identity disputes.
- Evidence: [src/Werkbank.Permissions/PermissionGate.cs](https://github.com/juandroo1/werkbank/blob/3b4bf9b07064a2cff776c8132d8d2593d8b63902/src/Werkbank.Permissions/PermissionGate.cs#L94-L192); [src/Werkbank.Cli/SessionRuntime.cs](https://github.com/juandroo1/werkbank/blob/3b4bf9b07064a2cff776c8132d8d2593d8b63902/src/Werkbank.Cli/SessionRuntime.cs); [README.md](https://github.com/juandroo1/werkbank/blob/3b4bf9b07064a2cff776c8132d8d2593d8b63902/README.md); [src/Werkbank.Cli/InteractiveSession.cs](https://github.com/juandroo1/werkbank/blob/3b4bf9b07064a2cff776c8132d8d2593d8b63902/src/Werkbank.Cli/InteractiveSession.cs#L162-L305)
- Basis: structural
- Confidence: medium
- Caveats: Developer and user define purpose externally; that does not establish a first-party S5 loop.

### Absence scope

- Surfaces inspected: Prompt construction, permission gate/rules, mode changes, configuration and session start/resume.
- Plausible first-party paths checked: Static policy, user approval, live mode switch and maintainer task plan.
- Why no material first-party path remains: These constrain execution or change current permission scope; none supplies a distinct identity/ultimate-policy dispute-to-authority-to-operation loop.

## Recursion

No nested viable work unit is established. Model-backed compaction and tool calls remain supporting mechanisms of one operational loop.

## Variety and escalation

Tool results and errors enter subsequent model requests. Permission denials, approval prompts, resource/context limits and interruption constrain execution; the interactive operator can change current constraints and redirect work.

## Evidence gaps

Static source review at frozen revision; no live provider, sandbox, benchmark or security tests executed. No independent semantic review claimed. Current Skills main is 0.3.9; Index active contract remains 0.3.8.
