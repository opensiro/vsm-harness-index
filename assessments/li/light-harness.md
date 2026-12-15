---
harness_id: light-harness
project_name: Light Harness
repository: https://github.com/xwara881-eng/light-harness
review_ref: 4b4f73e4a1051a0b76be91145818c029f06e0a6a
reviewed_at: 2026-12-15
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
# Light Harness

## Review boundary

- System in focus: One first-party local CLI/TUI deployment and its active agent session.
- Purpose and identity: Local model-assisted coding and research with selectable tool modes.
- Relevant environment: Configured model endpoint, workspace, user and public web sources.
- Standard-distribution boundary: Native CLI/TUI, Agent loop, tools, confirmation rules, session and shell-job support; external provider and web services are environment.
- Credited operating / distribution surfaces: Native model loop, mode-specific tools, tool results and session controls.
- Adjacent first-party surfaces excluded from ownership: Repository development/test surfaces and external model services.
- First-party operating / deployment modes considered: CLI/TUI, minimal/normal/high/chat-plus, local and compatible remote endpoints, confirmation modes, saved sessions and background shell jobs.
- Recursion level: One local deployment, not its source-maintenance organization.
- Reviewed revision: 4b4f73e4a1051a0b76be91145818c029f06e0a6a
- Observation date: 2026-12-15
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The TypeScript CLI/TUI builds an Agent around a configured model provider and mode-specific tool registry. Native or textual tool calls are interpreted, gated and executed, with results appended to history; the loop continues to completion or budget limit. Session restoration replays completed call/result pairs rather than blindly executing an interrupted write. Research modes add source selection and coverage diagnostics. Background shell jobs are managed independently of model sessions. [README.md](https://github.com/xwara881-eng/light-harness/blob/4b4f73e4a1051a0b76be91145818c029f06e0a6a/README.md#L8-L11); [src/agent/loop.ts](https://github.com/xwara881-eng/light-harness/blob/4b4f73e4a1051a0b76be91145818c029f06e0a6a/src/agent/loop.ts#L141-L211); [src/agent/loop.ts](https://github.com/xwara881-eng/light-harness/blob/4b4f73e4a1051a0b76be91145818c029f06e0a6a/src/agent/loop.ts#L350-L380); [src/agent/loop.ts](https://github.com/xwara881-eng/light-harness/blob/4b4f73e4a1051a0b76be91145818c029f06e0a6a/src/agent/loop.ts#L555-L605); [src/ui/jobs.ts](https://github.com/xwara881-eng/light-harness/blob/4b4f73e4a1051a0b76be91145818c029f06e0a6a/src/ui/jobs.ts#L21-L68).

## Operational model

One model-driven session selects actions and responds to results. Modes and permissions constrain the action surface; saved chats are not simultaneous managed S1 units and background shell processes are not supplied autonomous decision actors.

## S1 — Operations

- State: A
- Function: Model-directed local tool work and research.
- Disturbance / variety regulated: User goals, changing files and retrieved source content.
- Decisive decision or feedback right: Choose tool actions and subsequent steps or final response.
- Decision owner: Session model actor.
- Supporting / enforcement mechanisms: Mode tool set, permission gate, step budget and persisted session.
- Closure path: Model tool calls execute, actual results enter history and the model continues or completes.
- Boundary reachability: CLI/TUI construct the native Agent with mode-specific tools; auto permission mode allows execution.
- Why this is / is not agent-owned: Model selects the task actions; deterministic guards constrain them.
- Evidence: [src/agent/loop.ts](https://github.com/xwara881-eng/light-harness/blob/4b4f73e4a1051a0b76be91145818c029f06e0a6a/src/agent/loop.ts#L350-L380); [src/agent/loop.ts](https://github.com/xwara881-eng/light-harness/blob/4b4f73e4a1051a0b76be91145818c029f06e0a6a/src/agent/loop.ts#L455-L470); [src/agent/loop.ts](https://github.com/xwara881-eng/light-harness/blob/4b4f73e4a1051a0b76be91145818c029f06e0a6a/src/agent/loop.ts#L555-L605); [src/ui/tui.ts](https://github.com/xwara881-eng/light-harness/blob/4b4f73e4a1051a0b76be91145818c029f06e0a6a/src/ui/tui.ts#L225-L241); [src/confirm.ts](https://github.com/xwara881-eng/light-harness/blob/4b4f73e4a1051a0b76be91145818c029f06e0a6a/src/confirm.ts#L54-L65)
- Basis: structural
- Confidence: high
- Caveats: No live provider run.

## S2 — Coordination

- State: —
- Function: No supplied regulation of interference among distinct S1 units.
- Disturbance / variety regulated: Potential concurrent shell jobs and saved sessions.
- Decisive decision or feedback right: No cross-unit coordination decision.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Job list/stop, session selection and local tool sequencing.
- Closure path: Jobs execute shell commands outside the model session; no reciprocal coordination return.
- Why this is / is not agent-owned: Neither process concurrency nor stored sessions constitute coordinated S1 commitments.
- Evidence: [src/ui/jobs.ts](https://github.com/xwara881-eng/light-harness/blob/4b4f73e4a1051a0b76be91145818c029f06e0a6a/src/ui/jobs.ts#L21-L68); [src/ui/tui.ts](https://github.com/xwara881-eng/light-harness/blob/4b4f73e4a1051a0b76be91145818c029f06e0a6a/src/ui/tui.ts#L223-L241); [src/agent/loop.ts](https://github.com/xwara881-eng/light-harness/blob/4b4f73e4a1051a0b76be91145818c029f06e0a6a/src/agent/loop.ts#L455-L470)
- Basis: structural
- Confidence: high
- Caveats: External shell commands could invoke other agents; not a supplied S2 path.

### Absence scope

- Surfaces inspected: Job manager, active Agent creation and tool execution.
- Plausible first-party paths checked: Concurrent jobs, saved sessions and serialized tool calls.
- Why no material first-party path remains: Shell jobs are operator-started processes and the active session is one decision loop; no cross-S1 interference resolution.

## S3 — Inside-and-now control

- State: —
- Function: No supplied whole-system current-control function beyond local task regulation.
- Disturbance / variety regulated: Tool costs, permission and execution limits.
- Decisive decision or feedback right: Local action allowance and step budget only.
- Decision owner: Operator settings and deterministic runtime, not whole-system S3.
- Supporting / enforcement mechanisms: Confirmation policy, cancellation, mode and job controls.
- Closure path: Permission result returns to current tool turn; jobs can be stopped individually.
- Why this is / is not agent-owned: No whole-system allocation or commitment arbitration is supplied.
- Evidence: [src/confirm.ts](https://github.com/xwara881-eng/light-harness/blob/4b4f73e4a1051a0b76be91145818c029f06e0a6a/src/confirm.ts#L54-L78); [src/confirm.ts](https://github.com/xwara881-eng/light-harness/blob/4b4f73e4a1051a0b76be91145818c029f06e0a6a/src/confirm.ts#L110-L118); [src/agent/loop.ts](https://github.com/xwara881-eng/light-harness/blob/4b4f73e4a1051a0b76be91145818c029f06e0a6a/src/agent/loop.ts#L555-L605); [src/ui/jobs.ts](https://github.com/xwara881-eng/light-harness/blob/4b4f73e4a1051a0b76be91145818c029f06e0a6a/src/ui/jobs.ts#L33-L68)
- Basis: structural
- Confidence: high
- Caveats: Local human permission is not a function-specific parent S3 loop.

### Absence scope

- Surfaces inspected: Confirmation gate, mode controls, jobs and active loop.
- Plausible first-party paths checked: Tool approval, step budget, job stop and session restoration.
- Why no material first-party path remains: All regulate a local action/session or operator process, not a whole deployment across operational commitments.

## S3* — Complementary audit

- State: —
- Function: Literal citation/source coverage check, not complementary audit of operational claims.
- Disturbance / variety regulated: Unopened source references in research output.
- Decisive decision or feedback right: No independent audit judgment returned to control.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Research check and automated page selection.
- Closure path: Diagnostic is part of the task research loop; no separate audit/control return.
- Why this is / is not agent-owned: Source gathering and literal coverage checks do not establish complementary organizational audit.
- Evidence: [src/agent/research.ts](https://github.com/xwara881-eng/light-harness/blob/4b4f73e4a1051a0b76be91145818c029f06e0a6a/src/agent/research.ts#L101-L120); [src/agent/loop.ts](https://github.com/xwara881-eng/light-harness/blob/4b4f73e4a1051a0b76be91145818c029f06e0a6a/src/agent/loop.ts#L233-L263); [src/agent/loop.ts](https://github.com/xwara881-eng/light-harness/blob/4b4f73e4a1051a0b76be91145818c029f06e0a6a/src/agent/loop.ts#L350-L380)
- Basis: structural
- Confidence: high
- Caveats: Not a claim about correctness of answers.

### Absence scope

- Surfaces inspected: Research checker, page-selection logic and final synthesis.
- Plausible first-party paths checked: Citation matching, page-opening and possible separate verification.
- Why no material first-party path remains: These are ordinary research-task feedback, not a complementary audit channel into current control.

## S4 — Outside-and-then intelligence

- State: —
- Function: Web research supports user tasks; no supplied prospective organizational adaptation loop.
- Disturbance / variety regulated: Requested external information and model comparisons.
- Decisive decision or feedback right: No future capability adaptation decision.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Web modes, research instructions and operator provider selection.
- Closure path: External information returns to task history or response, not an organizational adaptation decision and S3 return.
- Why this is / is not agent-owned: Research about models is not evidence that the harness adapts its own capability.
- Evidence: [src/agent/modes.ts](https://github.com/xwara881-eng/light-harness/blob/4b4f73e4a1051a0b76be91145818c029f06e0a6a/src/agent/modes.ts#L67-L75); [src/agent/loop.ts](https://github.com/xwara881-eng/light-harness/blob/4b4f73e4a1051a0b76be91145818c029f06e0a6a/src/agent/loop.ts#L233-L263); [README.md](https://github.com/xwara881-eng/light-harness/blob/4b4f73e4a1051a0b76be91145818c029f06e0a6a/README.md#L64-L96)
- Basis: structural
- Confidence: high
- Caveats: Operator may manually change providers, not an evidenced S4 closure.

### Absence scope

- Surfaces inspected: Web research modes, model selection, context restoration.
- Plausible first-party paths checked: External source acquisition, model recommendation and provider switching.
- Why no material first-party path remains: Task-scoped research and local configuration lack a prospective capability decision with a return to current control.

## S5 — Policy and identity

- State: —
- Function: No supplied ultimate-policy decision loop.
- Disturbance / variety regulated: Local task permissions and operating mode.
- Decisive decision or feedback right: No qualifying identity-level matter and decision.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Operator confirmation settings and mode prompts.
- Closure path: Settings constrain tools and actions; no identity-policy decision-return loop.
- Why this is / is not agent-owned: Permission configuration is not ultimate policy governance.
- Evidence: [src/confirm.ts](https://github.com/xwara881-eng/light-harness/blob/4b4f73e4a1051a0b76be91145818c029f06e0a6a/src/confirm.ts#L54-L78); [src/confirm.ts](https://github.com/xwara881-eng/light-harness/blob/4b4f73e4a1051a0b76be91145818c029f06e0a6a/src/confirm.ts#L110-L118); [src/agent/modes.ts](https://github.com/xwara881-eng/light-harness/blob/4b4f73e4a1051a0b76be91145818c029f06e0a6a/src/agent/modes.ts#L3-L18); [README.md](https://github.com/xwara881-eng/light-harness/blob/4b4f73e4a1051a0b76be91145818c029f06e0a6a/README.md#L64-L96)
- Basis: structural
- Confidence: high
- Caveats: Static user policy and local modes do not establish S5.

### Absence scope

- Surfaces inspected: Mode definitions, permission rules, operator CLI.
- Plausible first-party paths checked: Permission changes, role prompts and provider selection.
- Why no material first-party path remains: They configure operational conditions; no supplied identity-level governance closure.

## Recursion

The active session is the operational cell; no distinct first-party autonomous child system is supplied by the inspected job manager.

## Variety and escalation

Tool results, user permissions, mode constraints, budgets, cancellation and explicit interruption recovery regulate local task disturbances. No function-specific algedonic loop is established.

## Evidence gaps

Static pinned-source inspection only; no live provider run, independent audit or empirical success claim. External services and arbitrary shell-invoked agents are outside the supplied deployment boundary.
