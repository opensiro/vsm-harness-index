---
harness_id: dosagent
project_name: DOSAGENT
repository: https://github.com/aoresnik/dosagent
review_ref: 55da92210cbe55af42a5c01101244107b98b412b
reviewed_at: 2026-12-20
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

# DOSAGENT

## Review boundary

- System in focus: DOSAGENT executable and first-party shipped C runtime for a single user-directed MS-DOS agent session.
- Purpose and identity: Let a language model perform user-directed DOS tasks through command execution and file tools.
- Relevant environment: User, local DOS machine and files, Anthropic Messages-compatible remote or local model endpoint; network and OS prerequisites.
- Standard-distribution boundary: Repository native C runtime, config, agent loop and tool dispatcher; third-party TLS/network stacks and external inference endpoint are dependencies.
- Credited operating / distribution surfaces: DOS release executable and config, tool loop, operator approval toggle, model/history protocol and platform integration.
- Adjacent first-party surfaces excluded from ownership: Linux POSIX test build, scripted mock API, QEMU testing and release CI as development surfaces only; not separate runtime governance actors.
- First-party operating / deployment modes considered: DOS ordinary confirmation mode and explicit user-authorized confirmation-off mode; compatible remote/local inference routes. POSIX build checked as a test surface only.
- Recursion level: One DOSAGENT session, one model-directed command/file operation loop; no multi-agent recursion.
- Reviewed revision: 55da92210cbe55af42a5c01101244107b98b412b
- Observation date: 2026-12-20
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

main.c owns REPL, configuration, system instructions, confirmation and agent_turn. api.c constructs model requests, parses SSE or JSON responses and maintains conversation history. tools.c defines schemas and dispatches local commands and file/screen tools. Platform and networking layers support DOS, with documented POSIX development build; model selection and TLS transport do not constitute independent operational units. [src/main.c](https://github.com/aoresnik/dosagent/blob/55da92210cbe55af42a5c01101244107b98b412b/src/main.c); [src/api.c](https://github.com/aoresnik/dosagent/blob/55da92210cbe55af42a5c01101244107b98b412b/src/api.c); [src/tools.c](https://github.com/aoresnik/dosagent/blob/55da92210cbe55af42a5c01101244107b98b412b/src/tools.c); [src/platform.c](https://github.com/aoresnik/dosagent/blob/55da92210cbe55af42a5c01101244107b98b412b/src/platform.c); [src/net.c](https://github.com/aoresnik/dosagent/blob/55da92210cbe55af42a5c01101244107b98b412b/src/net.c); [DOSAGENT.CFG.example](https://github.com/aoresnik/dosagent/blob/55da92210cbe55af42a5c01101244107b98b412b/DOSAGENT.CFG.example); [DEVELOPMENT.md](https://github.com/aoresnik/dosagent/blob/55da92210cbe55af42a5c01101244107b98b412b/DEVELOPMENT.md)

## Operational model

A user request enters conv_add_user_text, then agent_turn repeatedly sends the conversation and tool schemas to the selected model. Parsed tool calls execute locally and add_tool_result returns output or errors in history; the loop asks the model again until it no longer requests tools (or interrupts/refuses/errors). By default only commands and file writes/edits require approval; read/list/screen calls do not. The documented config or session toggle can switch confirmation off.

## S1 — Operations

- State: A
- Function: User-directed DOS operational tasks through model-chosen command execution, file changes and inspection.
- Disturbance / variety regulated: Unstructured goals, machine state, command outputs, file errors and intermediate failures.
- Decisive decision or feedback right: Model selects tool calls and arguments, receives results, and selects subsequent action until completion. User can veto state-changing calls in default mode; standard confirm=0 mode does not request these approvals.
- Decision owner: Model in first-party agent_turn; external user supplies goal and selects the approval setting.
- Supporting / enforcement mechanisms: main.c iterates api_send, dispatches valid tool_use via tool_run and appends tool_result, repeats after tool calls or pause_turn; tools.c declares and dispatches native commands/read/write/edit/list/screen; cfg.confirm applies only run_command/write_file/edit_file.
- Closure path: User request -> model request with tools -> chosen local call -> dispatch/output/error or denial reason -> conversation history -> subsequent model decision, until no further tool call or explicit stop.
- Boundary reachability: Shipped DOS executable; config confirm=0, /confirm toggle and Always option are real first-party paths, not hypothetical custom composition.
- Why this is / is not agent-owned: Model owns discretionary tool selection and sequence. Default approval is an operator veto over some actions, not manual construction of each action; explicit confirmation-off mode establishes complete model-driven action loop without repeated human passage.
- Evidence: [src/main.c](https://github.com/aoresnik/dosagent/blob/55da92210cbe55af42a5c01101244107b98b412b/src/main.c); [src/api.c](https://github.com/aoresnik/dosagent/blob/55da92210cbe55af42a5c01101244107b98b412b/src/api.c); [src/tools.c](https://github.com/aoresnik/dosagent/blob/55da92210cbe55af42a5c01101244107b98b412b/src/tools.c); [DOSAGENT.CFG.example](https://github.com/aoresnik/dosagent/blob/55da92210cbe55af42a5c01101244107b98b412b/DOSAGENT.CFG.example); [README.md](https://github.com/aoresnik/dosagent/blob/55da92210cbe55af42a5c01101244107b98b412b/README.md)
- Basis: structural
- Confidence: high
- Caveats: DOS has no sandbox or command timeout; disabling confirmation is a product capability, not a safety recommendation. No live real-machine or provider execution performed.

## S2 — Coordination

- State: —
- Function: No material inter-S1 coordination function established.
- Disturbance / variety regulated: Potential interference among independent operating units is not structurally evidenced in the single-session model loop.
- Decisive decision or feedback right: No specific coordination decision right over distinct S1 units.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Sequential tool calls, command parser restrictions and shared current directory regulate one task execution path.
- Closure path: Tool result loops to the same model; no inter-unit coordination feedback established.
- Why this is / is not agent-owned: DOS is single-tasking and the executable supplies one agent loop; multiple tools, requests, network transport and command processes are not independently controlled S1 units.
- Evidence: [src/main.c](https://github.com/aoresnik/dosagent/blob/55da92210cbe55af42a5c01101244107b98b412b/src/main.c); [src/tools.c](https://github.com/aoresnik/dosagent/blob/55da92210cbe55af42a5c01101244107b98b412b/src/tools.c); [src/api.c](https://github.com/aoresnik/dosagent/blob/55da92210cbe55af42a5c01101244107b98b412b/src/api.c); [DEVELOPMENT.md](https://github.com/aoresnik/dosagent/blob/55da92210cbe55af42a5c01101244107b98b412b/DEVELOPMENT.md); [README.md](https://github.com/aoresnik/dosagent/blob/55da92210cbe55af42a5c01101244107b98b412b/README.md)
- Basis: structural
- Confidence: high
- Caveats: Static source witness; no live provider execution.

### Absence scope

- Surfaces inspected: src/main.c, src/tools.c, src/api.c, DEVELOPMENT.md, README.md
- Plausible first-party paths checked: Main REPL, agent_turn tool iteration, command invocation, persistent current directory and platform test build.
- Why no material first-party path remains: The supplied paths execute a single model-directed task loop. No distinct agent units with interference attenuation and cross-unit feedback are exposed.

## S3 — Inside-and-now control

- State: —
- Function: No established whole-system inside-and-now organizational control path beyond supervision of a single task.
- Disturbance / variety regulated: Potential current commitments, resource allocation, prioritization and independent operational unit problems.
- Decisive decision or feedback right: Only local task execution, model setting and user approve/interrupt controls evidenced.
- Decision owner: User and model for ordinary operations; no separate qualifying S3 owner.
- Supporting / enforcement mechanisms: Usage output, /clear, /model, /effort and /confirm configure or display one conversation; tool outputs return ordinary task feedback.
- Closure path: Local operation can be interrupted, retried or configured, but no whole-system current-control view and returned portfolio intervention established.
- Why this is / is not agent-owned: Approvals and token/output settings are task controls, not S3 allocation or regulation on behalf of a distinct organizational whole.
- Evidence: [src/main.c](https://github.com/aoresnik/dosagent/blob/55da92210cbe55af42a5c01101244107b98b412b/src/main.c); [DOSAGENT.CFG.example](https://github.com/aoresnik/dosagent/blob/55da92210cbe55af42a5c01101244107b98b412b/DOSAGENT.CFG.example); [src/tools.c](https://github.com/aoresnik/dosagent/blob/55da92210cbe55af42a5c01101244107b98b412b/src/tools.c); [src/api.c](https://github.com/aoresnik/dosagent/blob/55da92210cbe55af42a5c01101244107b98b412b/src/api.c)
- Basis: structural
- Confidence: high
- Caveats: Static source witness; no live provider execution.

### Absence scope

- Surfaces inspected: src/main.c, DOSAGENT.CFG.example, src/tools.c, src/api.c
- Plausible first-party paths checked: Single-agent loop, per-call approval, model and effort settings, usage reporting, interruption, command-output limits.
- Why no material first-party path remains: No first-party whole-system current control relation with shared commitments, current portfolio view, and decisive organizational intervention is supplied.

## S3* — Complementary audit

- State: —
- Function: No complementary independent S3 audit function established.
- Disturbance / variety regulated: Potential inaccurate operational claim or file/command result.
- Decisive decision or feedback right: No distinct claim-relative independent audit authority or return path.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Read-back, command exit code, optional screen capture and printed command descriptions are ordinary operational feedback; mock server and QEMU are development validation.
- Closure path: Tool output returns to the producing model or operator; no complementary S3 claim inspection and control return loop.
- Why this is / is not agent-owned: Tool verification by the same model or generic user approval is not independent audit; test infrastructure does not operate as a shipped audit actor.
- Evidence: [src/main.c](https://github.com/aoresnik/dosagent/blob/55da92210cbe55af42a5c01101244107b98b412b/src/main.c); [src/tools.c](https://github.com/aoresnik/dosagent/blob/55da92210cbe55af42a5c01101244107b98b412b/src/tools.c); [test/mock_server.py](https://github.com/aoresnik/dosagent/blob/55da92210cbe55af42a5c01101244107b98b412b/test/mock_server.py); [DEVELOPMENT.md](https://github.com/aoresnik/dosagent/blob/55da92210cbe55af42a5c01101244107b98b412b/DEVELOPMENT.md); [.github/workflows/build.yml](https://github.com/aoresnik/dosagent/blob/55da92210cbe55af42a5c01101244107b98b412b/.github/workflows/build.yml)
- Basis: structural
- Confidence: high
- Caveats: Static source witness; no live provider execution.

### Absence scope

- Surfaces inspected: src/main.c, src/tools.c, test/mock_server.py, DEVELOPMENT.md, .github/workflows/build.yml
- Plausible first-party paths checked: Tool execution and output, command description/approval, mock API and QEMU/release testing.
- Why no material first-party path remains: No independent operational evidence channel with an identifiable S3 audit judgment and response into current control at the reviewed boundary.

## S4 — Outside-and-then intelligence

- State: —
- Function: No prospective external intelligence/adaptation path established for DOSAGENT itself.
- Disturbance / variety regulated: Possible future changes to model provider, networking or DOS environment.
- Decisive decision or feedback right: No shipped right to generate and decide viability adaptation options.
- Decision owner: External user/developer.
- Supporting / enforcement mechanisms: System prompt machine facts, manual model/effort settings and network/TLS configuration enable current tasks; changelog/release processes are development evidence.
- Closure path: Operator-selected changes may alter task execution, but no external-and-future sensing -> adaptation option -> change of present system control loop is provided.
- Why this is / is not agent-owned: Reading system state, repairing code in a user task and changing provider config are operational activities or external administration, not automatic S4.
- Evidence: [src/main.c](https://github.com/aoresnik/dosagent/blob/55da92210cbe55af42a5c01101244107b98b412b/src/main.c); [DOSAGENT.CFG.example](https://github.com/aoresnik/dosagent/blob/55da92210cbe55af42a5c01101244107b98b412b/DOSAGENT.CFG.example); [src/net.c](https://github.com/aoresnik/dosagent/blob/55da92210cbe55af42a5c01101244107b98b412b/src/net.c); [DEVELOPMENT.md](https://github.com/aoresnik/dosagent/blob/55da92210cbe55af42a5c01101244107b98b412b/DEVELOPMENT.md); [CHANGELOG.md](https://github.com/aoresnik/dosagent/blob/55da92210cbe55af42a5c01101244107b98b412b/CHANGELOG.md)
- Basis: structural
- Confidence: high
- Caveats: Static source witness; no live provider execution.

### Absence scope

- Surfaces inspected: src/main.c, DOSAGENT.CFG.example, src/net.c, DEVELOPMENT.md, CHANGELOG.md
- Plausible first-party paths checked: Machine description and AGENTS.TXT, config/model route, network transport, changelog/release process.
- Why no material first-party path remains: These paths describe current environment, run user tasks or implement human development; no material first-party future-oriented system adaptation closure demonstrated.

## S5 — Policy and identity

- State: —
- Function: No ultimate identity/policy organizational closure established.
- Disturbance / variety regulated: Potential conflicts over overarching system purpose or policy.
- Decisive decision or feedback right: Operator supplies instructions and confirmation configuration; no source-defined ultimate-policy judgment process.
- Decision owner: External human configuration, not a demonstrated parent-governed S5 function.
- Supporting / enforcement mechanisms: build_system_prompt loads machine instructions and AGENTS.TXT; /clear reloads user notes; configuration/toggle sets confirmation.
- Closure path: External instructions and policies are applied to later task calls, but no identity/ultimate-policy issue arbitration path is shown.
- Why this is / is not agent-owned: A static system prompt, local instruction override and permission changes do not demonstrate ultimate identity decision closure.
- Evidence: [src/main.c](https://github.com/aoresnik/dosagent/blob/55da92210cbe55af42a5c01101244107b98b412b/src/main.c); [DOSAGENT.CFG.example](https://github.com/aoresnik/dosagent/blob/55da92210cbe55af42a5c01101244107b98b412b/DOSAGENT.CFG.example); [README.md](https://github.com/aoresnik/dosagent/blob/55da92210cbe55af42a5c01101244107b98b412b/README.md); [DEVELOPMENT.md](https://github.com/aoresnik/dosagent/blob/55da92210cbe55af42a5c01101244107b98b412b/DEVELOPMENT.md)
- Basis: structural
- Confidence: high
- Caveats: Static source witness; no live provider execution.

### Absence scope

- Surfaces inspected: src/main.c, DOSAGENT.CFG.example, README.md, DEVELOPMENT.md
- Plausible first-party paths checked: System prompt, AGENTS.TXT precedence/reload, confirmation switch, model and settings.
- Why no material first-party path remains: No first-party path that identifies a genuine ultimate-policy conflict, routes it to a legitimate decision owner and applies that decision as organizational policy; normal instruction/approval mechanisms remain operational.

## Distributed OSS parent arrangement

The Apache-2.0 release and public contributor/release workflow do not on their own establish agent or distributed parent governance at the single-session runtime boundary.

## Self-hosted and non-human modes

Two shipped approval configurations: confirm=1 (default) — model selects actions, human may veto commands and file changes; read/list/screen calls proceed directly. confirm=0 (explicit operator selection) — model selects and dispatches all supported valid calls without per-call approval, and results re-enter its loop. Both use the same agent_turn. External remote or local compatible endpoint is required. POSIX host build is development-only.

## Recursion

One model-directed task loop without shipped delegating child agents or recursive organizational closure.

## Variety and escalation

Native tool schemas, model-result loop, command syntax check, output limits, operator confirmation and interruption constrain operational variety. DOS has no protected sandbox or timeout and ordinary approval is not higher-tier organizational policy.

## Evidence gaps

Pinned static source evidence, including documented native packaging and test fixtures. No actual DOS VM, hardware, provider or shell execution was performed; no independent assessment review claimed.
