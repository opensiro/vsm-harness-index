---
harness_id: clam
project_name: clam
repository: https://github.com/dh1011/clam
review_ref: d19b91eee2654636eac407281c96799f0502263e
reviewed_at: 2026-11-28
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: —
autonomy_s3: —
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---

# clam

## Review boundary

- System in focus: One clam-enhanced terminal and its selected coding-agent request path.
- Purpose and identity: Route natural-language terminal requests to an agent that can investigate and act on the working directory while preserving ordinary shell use.
- Relevant environment: The user's Bash, zsh or PowerShell session, current directory, optional editor terminal and selected inference or coding backend.
- Standard-distribution boundary: Bundled shell hooks, Go CLI, built-in Responses API agent, local tools, session persistence and external CLI adapters.
- Credited operating / distribution surfaces: Local input classification, built-in workspace tools and approval, history, and bundled launch and resume adapters.
- Adjacent first-party surfaces excluded from ownership: Third-party agents' internal runtime decisions, demonstration scripts, tests and repository development governance.
- First-party operating / deployment modes considered: Built-in agent with regular or operator-enabled automatic approval, and alternate external agent selection.
- Recursion level: One selected agent request stream per terminal, with backend-specific continuation records.
- Reviewed revision: d19b91eee2654636eac407281c96799f0502263e
- Observation date: 2026-11-28
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Shell hooks pass relevant prompt lines to the CLI. A local classifier routes requests without an inference call. The built-in path calls a Responses API model, executes allowed local tools and saves the conversation. The external path launches one selected agent process, presents its events and retains its session identifier.

## Operational model

The native model chooses actions and interprets results in the terminal task. In an adapter mode the selected external agent owns its own work loop. The shell classifier and presentation layer route and display requests without acquiring the operating decision.

## S1 — Operations

- State: A
- Function: Handle a natural-language terminal task through model-directed reads, searches, writes and commands.
- Disturbance / variety regulated: Ambiguous user intents, workspace state, tool errors and effects requiring permission.
- Decisive decision or feedback right: Choose a supported tool, adapt from its result or finish with a response.
- Decision owner: The built-in session model. A selected external backend substitutes its own separate operator.
- Supporting / enforcement mechanisms: Shell hook, local classifier, provider stream, typed tool dispatcher, approval policy and session storage.
- Closure path: Tool results and errors append to model history. The loop continues until no tool call remains or a limit or interrupt ends it.
- Boundary reachability: The standard ask command constructs the built-in Agent and calls its native run loop.
- Why this is / is not agent-owned: The standard binary supplies the full model, action and observation cycle. The user supplies the task and can authorize effects.
- Evidence: [main.go](https://github.com/dh1011/clam/blob/d19b91eee2654636eac407281c96799f0502263e/main.go#L261-L305), [agent.go](https://github.com/dh1011/clam/blob/d19b91eee2654636eac407281c96799f0502263e/agent.go#L320-L346), [agent.go](https://github.com/dh1011/clam/blob/d19b91eee2654636eac407281c96799f0502263e/agent.go#L354-L401), [agent.go](https://github.com/dh1011/clam/blob/d19b91eee2654636eac407281c96799f0502263e/agent.go#L450-L481)
- Basis: structural
- Confidence: high
- Caveats: The built-in path requires a compatible endpoint. External adapters are not required for this S1 witness.

## S2 — Coordination

- State: —
- Function: Coordination across independently operating agents.
- Disturbance / variety regulated: Terminal commands and model requests share one prompt and working directory.
- Decisive decision or feedback right: The input classifier deterministically chooses shell handling or dispatch to one selected agent.
- Decision owner: The shell/CLI executes routing; the model owns its agent task.
- Supporting / enforcement mechanisms: Classifier, shell hooks and alternate backend adapters.
- Closure path: One branch handles each request and its reply returns to the terminal.
- Boundary reachability: Built-in and external modes are available through the same ask command.
- Why this is / is not agent-owned: Shell input classification and alternate selection do not coordinate two simultaneously operating S1 agents.
- Evidence: [README.md](https://github.com/dh1011/clam/blob/d19b91eee2654636eac407281c96799f0502263e/README.md#L71-L88), [main.go](https://github.com/dh1011/clam/blob/d19b91eee2654636eac407281c96799f0502263e/main.go#L55-L88), [main.go](https://github.com/dh1011/clam/blob/d19b91eee2654636eac407281c96799f0502263e/main.go#L288-L305), [backends.go](https://github.com/dh1011/clam/blob/d19b91eee2654636eac407281c96799f0502263e/backends.go#L325-L335)
- Basis: structural
- Confidence: medium
- Caveats: Separate terminals have separate sessions in the reviewed scope.

### Absence scope

- Surfaces inspected: Shell routing, built-in dispatch, optional adapters and per-terminal backend state.
- Plausible first-party paths checked: Looked for overlapping agent commitments and a native conflict-feedback route between them.
- Why no material first-party path remains: Each ask invocation selects one backend. The runtime provides no joint operating relation among backend actors.

## S3 — Inside-and-now control

- State: —
- Function: Current control of task commitments at the terminal boundary.
- Disturbance / variety regulated: A running request can be interrupted, or a tool effect can require the operator's approval.
- Decisive decision or feedback right: Operator can accept or decline one effect, reset history or interrupt the active request.
- Decision owner: Terminal user owns local intervention and the runtime enforces loop limits.
- Supporting / enforcement mechanisms: Context cancellation, approval prompt, session map and turn limit.
- Closure path: Cancellation or denial returns to the active request. Stored state supports resume for the same selected agent.
- Boundary reachability: The user can invoke these controls in the standard terminal path.
- Why this is / is not agent-owned: The visible controls supervise an individual request or effect. They do not allocate or reprioritize commitments from a whole-system operating picture.
- Evidence: [main.go](https://github.com/dh1011/clam/blob/d19b91eee2654636eac407281c96799f0502263e/main.go#L73-L86), [main.go](https://github.com/dh1011/clam/blob/d19b91eee2654636eac407281c96799f0502263e/main.go#L222-L241), [main.go](https://github.com/dh1011/clam/blob/d19b91eee2654636eac407281c96799f0502263e/main.go#L277-L316), [agent.go](https://github.com/dh1011/clam/blob/d19b91eee2654636eac407281c96799f0502263e/agent.go#L372-L401)
- Basis: structural
- Confidence: medium
- Caveats: The adapter does not inherit any internal supervisory function of the selected backend.

### Absence scope

- Surfaces inspected: Approval, interrupt, reset, backend selection and persisted sessions.
- Plausible first-party paths checked: Checked for a parent or agent deciding over active work and resources from cross-agent status.
- Why no material first-party path remains: The controls are invocation-local and backend sessions are alternate. No current-control disposition over an active portfolio is provided.

## S3* — Complementary audit

- State: —
- Function: Independent verification of the agent's operational claims.
- Disturbance / variety regulated: A text answer could misstate a workspace effect.
- Decisive decision or feedback right: The operative model can inspect local state and the user can view its calls. No distinct audit judgment and return is supplied.
- Decision owner: The same model owns investigation and task output in built-in mode.
- Supporting / enforcement mechanisms: Read/search tools, permitted inspection commands and the transcript display.
- Closure path: Read and inspection results return as ordinary function-call output in the same model transcript.
- Boundary reachability: These tools are registered in the built-in Responses API runtime.
- Why this is / is not agent-owned: Direct filesystem evidence exists as ordinary operating feedback. There is no separate reviewer or audit-specific outcome gate.
- Evidence: [agent.go](https://github.com/dh1011/clam/blob/d19b91eee2654636eac407281c96799f0502263e/agent.go#L141-L166), [agent.go](https://github.com/dh1011/clam/blob/d19b91eee2654636eac407281c96799f0502263e/agent.go#L320-L346), [agent.go](https://github.com/dh1011/clam/blob/d19b91eee2654636eac407281c96799f0502263e/agent.go#L371-L399), [backends.go](https://github.com/dh1011/clam/blob/d19b91eee2654636eac407281c96799f0502263e/backends.go#L350-L421)
- Basis: structural
- Confidence: medium
- Caveats: External agent adapters can surface their events, but do not form a complementary audit of built-in work.

### Absence scope

- Surfaces inspected: Built-in tool schema, inspection commands, persisted history and external process output.
- Plausible first-party paths checked: Checked separate reviewer invocation, direct evidence access and returned correction authority.
- Why no material first-party path remains: The normal tool loop consumes its own outputs. External agents run as alternatives, with no supplied audit or corrective relation to the producer.

## S4 — Outside-and-then intelligence

- State: —
- Function: Prospective adaptation of the agent's operating repertoire.
- Disturbance / variety regulated: Model providers and coding tool preferences change over time.
- Decisive decision or feedback right: Operator selects a backend or model by environment setting.
- Decision owner: The terminal operator owns direct selection.
- Supporting / enforcement mechanisms: Backend detection and selection, provider endpoint and session IDs.
- Closure path: The next ask uses the selected backend and its prior session state.
- Boundary reachability: The standard CLI reads the environment and dispatches accordingly.
- Why this is / is not agent-owned: Manual selection is supplied, but the inspected path does not perform external sensing, option assessment and closure into a prospective capability change.
- Evidence: [README.md](https://github.com/dh1011/clam/blob/d19b91eee2654636eac407281c96799f0502263e/README.md#L96-L111), [backends.go](https://github.com/dh1011/clam/blob/d19b91eee2654636eac407281c96799f0502263e/backends.go#L317-L335), [main.go](https://github.com/dh1011/clam/blob/d19b91eee2654636eac407281c96799f0502263e/main.go#L288-L311), [agent.go](https://github.com/dh1011/clam/blob/d19b91eee2654636eac407281c96799f0502263e/agent.go#L354-L369)
- Basis: structural
- Confidence: medium
- Caveats: Installing a different backend allows a user to choose new tooling externally.

### Absence scope

- Surfaces inspected: Native model selection, CLI adapters and terminal-local configuration.
- Plausible first-party paths checked: Checked provider discovery, operator configuration and backend health as possible adaptive paths.
- Why no material first-party path remains: The frontend uses an already selected executable or model. No independent prospective distinction or capability-adoption protocol is provided.

## S5 — Policy and identity

- State: —
- Function: Ultimate authority and policy resolution at the terminal-agent boundary.
- Disturbance / variety regulated: Requested actions may conflict with local approval or workspace constraints.
- Decisive decision or feedback right: Operator can alter the approval mode or decide one proposed effect.
- Decision owner: The operator owns the setting and effect permission. The built-in policy applies it.
- Supporting / enforcement mechanisms: Shell mode controls, path rules and tool policy.
- Closure path: Subsequent tool calls follow the selected mode and individual answers.
- Boundary reachability: The shipped shell integration and native agent connect these controls.
- Why this is / is not agent-owned: This is configuration of effect permission. No supported path takes a system identity or ultimate-policy issue to an authority and returns a binding disposition.
- Evidence: [README.md](https://github.com/dh1011/clam/blob/d19b91eee2654636eac407281c96799f0502263e/README.md#L92-L108), [main.go](https://github.com/dh1011/clam/blob/d19b91eee2654636eac407281c96799f0502263e/main.go#L222-L241), [agent.go](https://github.com/dh1011/clam/blob/d19b91eee2654636eac407281c96799f0502263e/agent.go#L145-L166), [shell/clam.zsh](https://github.com/dh1011/clam/blob/d19b91eee2654636eac407281c96799f0502263e/shell/clam.zsh#L118-L140)
- Basis: structural
- Confidence: medium
- Caveats: External backend permissions are backend-specific.

### Absence scope

- Surfaces inspected: Shell toggles, native permission checks, request approval and external backend selection.
- Plausible first-party paths checked: Checked explicit policy escalation and return under a legitimate parent arrangement.
- Why no material first-party path remains: Every visible decision is an individual grant or direct mode choice. There is no identity-level adjudication path in the declared runtime.

## Recursion

One terminal session may store multiple alternative backend IDs. Each ask uses one selected backend and no active child-agent tree is created by clam.

## Variety and escalation

The local classifier limits accidental routing and the native loop absorbs tool failures as observations. Approval and cancellation return to the current invocation.

## Evidence gaps

Static source review at the frozen revision. No shell hook, third-party agent or external inference was executed.
