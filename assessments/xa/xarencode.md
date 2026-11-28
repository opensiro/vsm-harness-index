---
harness_id: xarencode
project_name: XarenCode
repository: https://github.com/adamelhadrii/xarencode
review_ref: 3ace631e90b1580ee903bc0586a9c16fcd688f90
reviewed_at: 2026-11-28
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: —
autonomy_s3: —
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---

# XarenCode

## Review boundary

- System in focus: One XarenCode installation and its model-backed coding session in a local workspace.
- Purpose and identity: Complete terminal coding and workspace tasks through a local inference endpoint and a supplied tool loop.
- Relevant environment: A Python CLI, local files and processes, a llama.cpp server and optional development-server or VM resources.
- Standard-distribution boundary: The packaged xarencode entry point, terminal and print frontends, model client and installed tool registry.
- Credited operating / distribution surfaces: Interactive coding, one-shot print, session resume, workspace/file/shell tools, configured development and VM tools.
- Adjacent first-party surfaces excluded from ownership: Provider internals, optional VM guest behavior, mock server and test suite, and upstream maintainer decisions.
- First-party operating / deployment modes considered: Interactive TUI, print mode and configured tool extensions for development processes and VM lifecycle.
- Recursion level: One local coding session and its current workspace.
- Reviewed revision: 3ace631e90b1580ee903bc0586a9c16fcd688f90
- Observation date: 2026-11-28
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The CLI starts or attaches to the server and runs an Agent against a built-in registry. Session storage records turns and tool outputs. Development servers and named VMs expose local resource operations.

Entry points and registry are documented in [pyproject.toml](https://github.com/adamelhadrii/xarencode/blob/3ace631e90b1580ee903bc0586a9c16fcd688f90/pyproject.toml#L29-L33), [src/xarencode/cli.py](https://github.com/adamelhadrii/xarencode/blob/3ace631e90b1580ee903bc0586a9c16fcd688f90/src/xarencode/cli.py#L85-L148), [src/xarencode/tools/__init__.py](https://github.com/adamelhadrii/xarencode/blob/3ace631e90b1580ee903bc0586a9c16fcd688f90/src/xarencode/tools/__init__.py#L76-L82).

## Operational model

The model selects operations and decides when to answer while the runtime dispatches tools and returns their results. The operator can reject or authorize gated actions and can interrupt a turn. Those rights apply at the current session and tool boundary.

## S1 — Operations

- State: A
- Function: Model-driven coding and workspace operation.
- Disturbance / variety regulated: Task instructions, workspace state and tool results.
- Decisive decision or feedback right: Select which supplied tool to call and choose the next action or response.
- Decision owner: Model-backed session agent.
- Supporting / enforcement mechanisms: First-party tool registry, frontend approval and turn limits.
- Closure path: A selected tool is dispatched and its result enters history for the next model call, or the model returns a final response.
- Boundary reachability: Print and interactive modes instantiate the first-party Agent and registry.
- Why this is / is not agent-owned: The operator gates restricted execution while the session agent owns ordinary tool selection and response.
- Evidence: [src/xarencode/cli.py](https://github.com/adamelhadrii/xarencode/blob/3ace631e90b1580ee903bc0586a9c16fcd688f90/src/xarencode/cli.py#L85-L111), [src/xarencode/ui.py](https://github.com/adamelhadrii/xarencode/blob/3ace631e90b1580ee903bc0586a9c16fcd688f90/src/xarencode/ui.py#L618-L648), [src/xarencode/agent.py](https://github.com/adamelhadrii/xarencode/blob/3ace631e90b1580ee903bc0586a9c16fcd688f90/src/xarencode/agent.py#L119-L155), [src/xarencode/agent.py](https://github.com/adamelhadrii/xarencode/blob/3ace631e90b1580ee903bc0586a9c16fcd688f90/src/xarencode/agent.py#L297-L340), [src/xarencode/tools/__init__.py](https://github.com/adamelhadrii/xarencode/blob/3ace631e90b1580ee903bc0586a9c16fcd688f90/src/xarencode/tools/__init__.py#L76-L82)
- Basis: Static inspection of pinned first-party implementation.
- Confidence: high
- Caveats: Ownership is bounded by permissions and provider availability.

## S2 — Coordination

- State: —
- Function: Inter-operation coordination at session level.
- Disturbance / variety regulated: Potential interaction between calls or local services.
- Decisive decision or feedback right: No material inter-S1 coordination decision identified.
- Decision owner: No first-party inter-S1 actor identified.
- Supporting / enforcement mechanisms: Serial call dispatch and resource lifecycle tools.
- Closure path: Tool results return to one coding agent.
- Boundary reachability: The shipped agent loop dispatches one registry from one session.
- Why this is / is not agent-owned: Tool calls and local service lifecycles serve the same operating unit.
- Evidence: [src/xarencode/agent.py](https://github.com/adamelhadrii/xarencode/blob/3ace631e90b1580ee903bc0586a9c16fcd688f90/src/xarencode/agent.py#L119-L159), [src/xarencode/tools/__init__.py](https://github.com/adamelhadrii/xarencode/blob/3ace631e90b1580ee903bc0586a9c16fcd688f90/src/xarencode/tools/__init__.py#L76-L82), [src/xarencode/tools/devserver.py](https://github.com/adamelhadrii/xarencode/blob/3ace631e90b1580ee903bc0586a9c16fcd688f90/src/xarencode/tools/devserver.py#L205-L233), [src/xarencode/tools/vm.py](https://github.com/adamelhadrii/xarencode/blob/3ace631e90b1580ee903bc0586a9c16fcd688f90/src/xarencode/tools/vm.py#L198-L228)
- Basis: Static inspection of pinned first-party implementation.
- Confidence: medium
- Caveats: No inference about independent external VM occupants.

### Absence scope

- Surfaces inspected: Agent turns, registry, development-server and VM dispatch.
- Plausible first-party paths checked: Concurrent independent workers, cross-session arbitration and service coordination as separate S1.
- Why no material first-party path remains: The paths manage tool actions or subordinate resources within one operation.

## S3 — Inside-and-now control

- State: —
- Function: Current whole-system control.
- Disturbance / variety regulated: Candidate intervention over active commitments, capacity or priorities.
- Decisive decision or feedback right: No supplied whole-system allocation or accountability decision identified.
- Decision owner: Operator owns local permissions, pause and server actions.
- Supporting / enforcement mechanisms: Action approvals, interrupts and server management.
- Closure path: Approval or restart affects the active action/session.
- Boundary reachability: Interactive commands and tool approvals are present in the supported CLI.
- Why this is / is not agent-owned: These controls lack a whole-system current commitment and resource view and a returned supervisory decision at the assessed recursion.
- Evidence: [src/xarencode/agent.py](https://github.com/adamelhadrii/xarencode/blob/3ace631e90b1580ee903bc0586a9c16fcd688f90/src/xarencode/agent.py#L102-L109), [src/xarencode/agent.py](https://github.com/adamelhadrii/xarencode/blob/3ace631e90b1580ee903bc0586a9c16fcd688f90/src/xarencode/agent.py#L303-L340), [src/xarencode/commands.py](https://github.com/adamelhadrii/xarencode/blob/3ace631e90b1580ee903bc0586a9c16fcd688f90/src/xarencode/commands.py#L158-L177), [src/xarencode/commands.py](https://github.com/adamelhadrii/xarencode/blob/3ace631e90b1580ee903bc0586a9c16fcd688f90/src/xarencode/commands.py#L212-L234)
- Basis: Static inspection of pinned first-party implementation.
- Confidence: medium
- Caveats: The scoped human execution gate is operationally significant.

### Absence scope

- Surfaces inspected: Agent interrupts, tool permissions and server management CLI.
- Plausible first-party paths checked: Agent-owned allocation and operator current-control mode with joined commitments and resources.
- Why no material first-party path remains: Observed controls affect single actions, permission switches or one serving process.

## S3* — Complementary audit

- State: —
- Function: Complementary verification of operating claims.
- Disturbance / variety regulated: Potential discrepancy between agent reports and workspace outcomes.
- Decisive decision or feedback right: No shipped independent finding-and-return path identified.
- Decision owner: No complementary audit agent identified.
- Supporting / enforcement mechanisms: Tool output and saved message/export records.
- Closure path: Results and diagnostics return through the session or operator UI.
- Boundary reachability: Session resume and tools expose normal operational evidence.
- Why this is / is not agent-owned: The same operating session consumes those results, and export supplies no shipped complement that inspects or acts on findings.
- Evidence: [src/xarencode/agent.py](https://github.com/adamelhadrii/xarencode/blob/3ace631e90b1580ee903bc0586a9c16fcd688f90/src/xarencode/agent.py#L272-L284), [src/xarencode/agent.py](https://github.com/adamelhadrii/xarencode/blob/3ace631e90b1580ee903bc0586a9c16fcd688f90/src/xarencode/agent.py#L332-L346), [src/xarencode/commands.py](https://github.com/adamelhadrii/xarencode/blob/3ace631e90b1580ee903bc0586a9c16fcd688f90/src/xarencode/commands.py#L124-L140), [src/xarencode/sessions.py](https://github.com/adamelhadrii/xarencode/blob/3ace631e90b1580ee903bc0586a9c16fcd688f90/src/xarencode/sessions.py#L159-L178)
- Basis: Static inspection of pinned first-party implementation.
- Confidence: medium
- Caveats: A model could run tests as part of its own task.

### Absence scope

- Surfaces inspected: Tool feedback, session recording/replay and transcript exports.
- Plausible first-party paths checked: Independent workspace inspection, completion challenge and return to operation.
- Why no material first-party path remains: The reviewed interfaces report or replay the originating operational state.

## S4 — Outside-and-then intelligence

- State: —
- Function: Prospective adaptation.
- Disturbance / variety regulated: Potential changes in inference environment and future coding capability.
- Decisive decision or feedback right: No supplied prospective judgment and adoption decision identified.
- Decision owner: Operator can select a configured model or request context compaction.
- Supporting / enforcement mechanisms: Model configuration, restart and context fitting/summary.
- Closure path: Changes apply prescribed settings or compress existing conversation.
- Boundary reachability: Commands and configuration expose operator-directed service and context operations.
- Why this is / is not agent-owned: They do not connect environmental anticipation to the selection and adoption of a new capability.
- Evidence: [src/xarencode/commands.py](https://github.com/adamelhadrii/xarencode/blob/3ace631e90b1580ee903bc0586a9c16fcd688f90/src/xarencode/commands.py#L95-L106), [src/xarencode/commands.py](https://github.com/adamelhadrii/xarencode/blob/3ace631e90b1580ee903bc0586a9c16fcd688f90/src/xarencode/commands.py#L151-L177), [src/xarencode/agent.py](https://github.com/adamelhadrii/xarencode/blob/3ace631e90b1580ee903bc0586a9c16fcd688f90/src/xarencode/agent.py#L218-L235), [src/xarencode/server.py](https://github.com/adamelhadrii/xarencode/blob/3ace631e90b1580ee903bc0586a9c16fcd688f90/src/xarencode/server.py#L295-L306)
- Basis: Static inspection of pinned first-party implementation.
- Confidence: medium
- Caveats: An operator can independently plan model replacement.

### Absence scope

- Surfaces inspected: Model pull and swap, server controls and context compaction.
- Plausible first-party paths checked: External model evaluation, future capability selection and adoption or parent return.
- Why no material first-party path remains: The paths implement direct installation/configuration and current-context maintenance.

## S5 — Policy and identity

- State: —
- Function: Identity and ultimate policy.
- Disturbance / variety regulated: Potential conflicts over the governing mandate or identity of the installation.
- Decisive decision or feedback right: No first-party identity-level adjudication path identified.
- Decision owner: Operator chooses local invocation settings and preferences.
- Supporting / enforcement mechanisms: Defaults, configuration, session-local approvals, persona and safety enforcement.
- Closure path: Set values govern later execution within their configured scope.
- Boundary reachability: Starter and interactive commands read or alter scoped settings.
- Why this is / is not agent-owned: Settings and per-tool authority do not supply a governing policy issue, legitimate adjudicator and return loop.
- Evidence: [src/xarencode/cli.py](https://github.com/adamelhadrii/xarencode/blob/3ace631e90b1580ee903bc0586a9c16fcd688f90/src/xarencode/cli.py#L114-L138), [src/xarencode/commands.py](https://github.com/adamelhadrii/xarencode/blob/3ace631e90b1580ee903bc0586a9c16fcd688f90/src/xarencode/commands.py#L212-L234), [src/xarencode/config.py](https://github.com/adamelhadrii/xarencode/blob/3ace631e90b1580ee903bc0586a9c16fcd688f90/src/xarencode/config.py#L193-L210), [src/xarencode/agent.py](https://github.com/adamelhadrii/xarencode/blob/3ace631e90b1580ee903bc0586a9c16fcd688f90/src/xarencode/agent.py#L303-L331)
- Basis: Static inspection of pinned first-party implementation.
- Confidence: medium
- Caveats: Repository licensing and maintainer governance are outside the runtime boundary.

### Absence scope

- Surfaces inspected: Startup config loading, persona, permission reset, session policy toggle and tool gate.
- Plausible first-party paths checked: Contested identity/policy decision and adoption, including an explicit parent mode.
- Why no material first-party path remains: The shipped paths enforce fixed defaults or direct operator selections without identity-level adjudication.

## Recursion

The coding agent is the operating unit. The tool registry, local model process, shell tasks, development servers and VM backends support that unit.

## Variety and escalation

Step limits, context trimming and tool approval contain task execution. Tool errors feed the model during a turn, while interrupts, repeated failures and hard blocks can terminate it.

## Evidence gaps

Static inspection only. No model, subprocess, approval UI or VM behavior was executed. The conclusions apply to the pinned shipped session modes.
