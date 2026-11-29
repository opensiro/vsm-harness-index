---
harness_id: overseer
project_name: overseer
repository: https://github.com/Ephasme/overseer
review_ref: 595e28c35ade764cc30171e1c3c16396b9a6f9b9
reviewed_at: 2026-11-30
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

# overseer

## Review boundary

- System in focus: Shipped Rust coding agent CLI and core, including native streaming model client, turn loop, conversation and tool registry.
- Purpose and identity: Run coding tasks with a model-driven shell and file-tool loop.
- Relevant environment: OpenAI-compatible inference endpoint, local working directory, shell, files, user configuration and terminal.
- Standard-distribution boundary: Core and CLI are implemented and connected; separate event-store library is inspected for reachable functionality, but server main is empty and web New session button is scaffold. No planned deployment is credited.
- Credited operating / distribution surfaces: Native model client and tool-call assembly, Agent, Conversation, CLI, tool registry, shell and file tools.
- Adjacent first-party surfaces excluded from ownership: Scripted fake model, tests, CI/release, planned server/client capabilities; store library has no CLI integration in this revision. External inference service supplies model output rather than a separate agent harness.
- First-party operating / deployment modes considered: Interactive CLI, core library, store library, server/web scaffolds; configurable compatible model endpoints.
- Recursion level: One native coding agent session; no shipped higher-level multi-agent organization.
- Reviewed revision: 595e28c35ade764cc30171e1c3c16396b9a6f9b9
- Observation date: 2026-11-30.
- Generated Profile version: 0.2.4.
- Generated Methodology version: 0.3.8.
- Current Profile version: 0.2.4.
- Current Methodology version: 0.3.8.

## Repository architecture

The CLI constructs the core Client and ToolRegistry, sets a default coding system prompt and optional step cap, instantiates one Agent, and calls run_turn for each input line. Agent::run_turn sends conversation messages plus tool definitions, consumes streamed model output, runs each selected tool through the native registry, records results in the conversation, and repeats until a tool-free answer, step cap, error or cancellation. The four built-in tools implement shell execution and file reading, writing and exact replacement. The separate store crate exposes append/read/session summary methods, but the CLI does not depend on it and the server is an empty main; web is a scaffold. [crates/cli/src/main.rs](https://github.com/Ephasme/overseer/blob/595e28c35ade764cc30171e1c3c16396b9a6f9b9/crates/cli/src/main.rs); [crates/cli/Cargo.toml](https://github.com/Ephasme/overseer/blob/595e28c35ade764cc30171e1c3c16396b9a6f9b9/crates/cli/Cargo.toml); [crates/core/src/agent/mod.rs](https://github.com/Ephasme/overseer/blob/595e28c35ade764cc30171e1c3c16396b9a6f9b9/crates/core/src/agent/mod.rs); [crates/core/src/llm/client.rs](https://github.com/Ephasme/overseer/blob/595e28c35ade764cc30171e1c3c16396b9a6f9b9/crates/core/src/llm/client.rs); [crates/core/src/tools/registry.rs](https://github.com/Ephasme/overseer/blob/595e28c35ade764cc30171e1c3c16396b9a6f9b9/crates/core/src/tools/registry.rs); [crates/store/src/store.rs](https://github.com/Ephasme/overseer/blob/595e28c35ade764cc30171e1c3c16396b9a6f9b9/crates/store/src/store.rs); [crates/server/src/main.rs](https://github.com/Ephasme/overseer/blob/595e28c35ade764cc30171e1c3c16396b9a6f9b9/crates/server/src/main.rs); [web/src/routes/index.tsx](https://github.com/Ephasme/overseer/blob/595e28c35ade764cc30171e1c3c16396b9a6f9b9/web/src/routes/index.tsx).

Provenance caveat: workspace Cargo.toml declares MIT, inherited by member crates; no root license text was present at the pinned source and GitHub's detected license was null. This assessment references public source and does not copy or relicense upstream code. The workspace also declares a git dependency on graven for the store; no successful full workspace build or live provider execution is claimed. [Cargo.toml](https://github.com/Ephasme/overseer/blob/595e28c35ade764cc30171e1c3c16396b9a6f9b9/Cargo.toml); [crates/core/Cargo.toml](https://github.com/Ephasme/overseer/blob/595e28c35ade764cc30171e1c3c16396b9a6f9b9/crates/core/Cargo.toml); [crates/cli/Cargo.toml](https://github.com/Ephasme/overseer/blob/595e28c35ade764cc30171e1c3c16396b9a6f9b9/crates/cli/Cargo.toml); [crates/store/Cargo.toml](https://github.com/Ephasme/overseer/blob/595e28c35ade764cc30171e1c3c16396b9a6f9b9/crates/store/Cargo.toml).

## Operational model

A human enters a coding goal. The native Agent repeatedly chooses model-selected tool actions and receives observations until its turn terminates. User input and static step/tool limits bound the operations, but no separately reachable coordination, current-control, audit, prospective adaptation or ultimate policy function is implemented. Store primitives and planned server functionality are not evidence of such ownership.

## S1 — Operations

- State: A
- Function: Execute coding requests within one interactive session.
- Disturbance / variety regulated: Ambiguous task, changing filesystem and shell observations, model and tool failures.
- Decisive decision or feedback right: Select substantive commands, file reads/edits and completion.
- Decision owner: Model agent instantiated by overseer core and CLI.
- Supporting / enforcement mechanisms: Native streaming client, conversation, tool registry, process and file tools, step cap.
- Closure path: CLI input → model request with conversation and tools → model selects actions → registry executes and records results → subsequent model call receives results until completion/cap/cancellation.
- Why this is / is not agent-owned: First-party code constructs and runs the actual model/tool feedback loop rather than launching a separate external harness. The model decides actions; the user supplies tasks..
- Evidence: [crates/cli/src/main.rs](https://github.com/Ephasme/overseer/blob/595e28c35ade764cc30171e1c3c16396b9a6f9b9/crates/cli/src/main.rs); [crates/core/src/agent/mod.rs](https://github.com/Ephasme/overseer/blob/595e28c35ade764cc30171e1c3c16396b9a6f9b9/crates/core/src/agent/mod.rs); [crates/core/src/agent/conversation.rs](https://github.com/Ephasme/overseer/blob/595e28c35ade764cc30171e1c3c16396b9a6f9b9/crates/core/src/agent/conversation.rs); [crates/core/src/llm/client.rs](https://github.com/Ephasme/overseer/blob/595e28c35ade764cc30171e1c3c16396b9a6f9b9/crates/core/src/llm/client.rs); [crates/core/src/tools/registry.rs](https://github.com/Ephasme/overseer/blob/595e28c35ade764cc30171e1c3c16396b9a6f9b9/crates/core/src/tools/registry.rs).
- Basis: Pinned source inspection.
- Confidence: High.
- Caveats: No live provider execution or full workspace build; only implemented paths at frozen source credited.
- Boundary reachability: The standard CLI creates Client, ToolRegistry and Agent, and calls run_turn directly. Model endpoint credentials are the normal external inference dependency.

## S2 — Coordination

- State: —
- Function: Attenuate concrete interference between distinct operational units.
- Disturbance / variety regulated: Potential overlap in filesystem or process activity.
- Decisive decision or feedback right: No native inter-agent coordination decision.
- Decision owner: Not established.
- Supporting / enforcement mechanisms: Serial tool dispatch, one session directory and optional path confinement.
- Closure path: One agent executes model-selected calls in order; no native multi-S1 interaction feedback loop.
- Why this is / is not agent-owned: Sequential tools are not distinct S1 units and path restrictions are enforcement, not an inter-S1 relation.
- Evidence: [crates/cli/src/main.rs](https://github.com/Ephasme/overseer/blob/595e28c35ade764cc30171e1c3c16396b9a6f9b9/crates/cli/src/main.rs); [crates/core/src/agent/mod.rs](https://github.com/Ephasme/overseer/blob/595e28c35ade764cc30171e1c3c16396b9a6f9b9/crates/core/src/agent/mod.rs); [crates/core/src/tools/registry.rs](https://github.com/Ephasme/overseer/blob/595e28c35ade764cc30171e1c3c16396b9a6f9b9/crates/core/src/tools/registry.rs); [crates/server/src/main.rs](https://github.com/Ephasme/overseer/blob/595e28c35ade764cc30171e1c3c16396b9a6f9b9/crates/server/src/main.rs).
- Basis: Pinned source inspection.
- Confidence: High.
- Caveats: No live provider execution or full workspace build; only implemented paths at frozen source credited.

### Absence scope

- Surfaces inspected: CLI, core agent, tool registry, server scaffold.
- Plausible first-party paths checked: Multiple tool calls, separately instantiated library agents, session event streams.
- Why no material first-party path remains: No first-party organizational composition of distinct operational units.

## S3 — Inside-and-now control

- State: —
- Function: Govern current whole-system commitments and resources.
- Disturbance / variety regulated: Step usage, errors, cancellation and pending tool calls.
- Decisive decision or feedback right: No distinct whole-system allocation or control decision established.
- Decision owner: Local deterministic limits and user configuration.
- Supporting / enforcement mechanisms: Max steps, cancellation token, tool timeouts, session summary store.
- Closure path: Turn ends on no calls, cap, cancellation or error; CLI accepts another user request.
- Why this is / is not agent-owned: These mechanisms bound one operational loop; there is no material separate whole-system current-control actor or parent governance mode.
- Evidence: [crates/core/src/agent/mod.rs](https://github.com/Ephasme/overseer/blob/595e28c35ade764cc30171e1c3c16396b9a6f9b9/crates/core/src/agent/mod.rs); [crates/cli/src/main.rs](https://github.com/Ephasme/overseer/blob/595e28c35ade764cc30171e1c3c16396b9a6f9b9/crates/cli/src/main.rs); [crates/cli/src/config.rs](https://github.com/Ephasme/overseer/blob/595e28c35ade764cc30171e1c3c16396b9a6f9b9/crates/cli/src/config.rs); [crates/store/src/sessions.rs](https://github.com/Ephasme/overseer/blob/595e28c35ade764cc30171e1c3c16396b9a6f9b9/crates/store/src/sessions.rs); [crates/server/src/main.rs](https://github.com/Ephasme/overseer/blob/595e28c35ade764cc30171e1c3c16396b9a6f9b9/crates/server/src/main.rs).
- Basis: Pinned source inspection.
- Confidence: High.
- Caveats: No live provider execution or full workspace build; only implemented paths at frozen source credited.

### Absence scope

- Surfaces inspected: Agent loop, CLI configuration, store summary and server entry.
- Plausible first-party paths checked: Step cap, cancellation, multi-session summary, user input.
- Why no material first-party path remains: Session event storage is not a reachable controller; CLI runs one agent with fixed caps.

## S3* — Audit

- State: —
- Function: Independently challenge ordinary operational reports.
- Disturbance / variety regulated: Incorrect model completion or tool result claims.
- Decisive decision or feedback right: No independent native auditor judgment.
- Decision owner: Not established.
- Supporting / enforcement mechanisms: Agent events, tool results, store event log and session summaries.
- Closure path: Operational results enter the same model conversation; store exposes logged events separately, without a distinct semantic verification and response loop.
- Why this is / is not agent-owned: Logging, raw tool feedback and scripted tests do not establish independently accessed evidence and a corrective audit owner.
- Evidence: [crates/core/src/agent/mod.rs](https://github.com/Ephasme/overseer/blob/595e28c35ade764cc30171e1c3c16396b9a6f9b9/crates/core/src/agent/mod.rs); [crates/core/src/agent/events.rs](https://github.com/Ephasme/overseer/blob/595e28c35ade764cc30171e1c3c16396b9a6f9b9/crates/core/src/agent/events.rs); [crates/store/src/store.rs](https://github.com/Ephasme/overseer/blob/595e28c35ade764cc30171e1c3c16396b9a6f9b9/crates/store/src/store.rs); [crates/store/src/sessions.rs](https://github.com/Ephasme/overseer/blob/595e28c35ade764cc30171e1c3c16396b9a6f9b9/crates/store/src/sessions.rs); [crates/core/tests/agent.rs](https://github.com/Ephasme/overseer/blob/595e28c35ade764cc30171e1c3c16396b9a6f9b9/crates/core/tests/agent.rs).
- Basis: Pinned source inspection.
- Confidence: High.
- Caveats: No live provider execution or full workspace build; only implemented paths at frozen source credited.

### Absence scope

- Surfaces inspected: Event sink, tool results, store readers, fixtures/tests.
- Plausible first-party paths checked: External inspection of logs, independent store stream and self-check using tools.
- Why no material first-party path remains: No shipped independent verifier or finding-to-control closure.

## S4 — Outside-and-then intelligence

- State: —
- Function: Develop prospective options for the harness organization.
- Disturbance / variety regulated: Future environment, capabilities and constraints.
- Decisive decision or feedback right: No native organizational adaptation decision.
- Decision owner: Not established.
- Supporting / enforcement mechanisms: Model configuration, system prompt, ordinary coding tools and development plans.
- Closure path: User configures endpoint/model and tasks; agent acts on current task, no prospective change returned to operational governance.
- Why this is / is not agent-owned: Coding flexibility and a development roadmap are not a reachable organizational S4 loop.
- Evidence: [crates/cli/src/config.rs](https://github.com/Ephasme/overseer/blob/595e28c35ade764cc30171e1c3c16396b9a6f9b9/crates/cli/src/config.rs); [crates/core/src/agent/mod.rs](https://github.com/Ephasme/overseer/blob/595e28c35ade764cc30171e1c3c16396b9a6f9b9/crates/core/src/agent/mod.rs); [crates/core/src/tools/registry.rs](https://github.com/Ephasme/overseer/blob/595e28c35ade764cc30171e1c3c16396b9a6f9b9/crates/core/src/tools/registry.rs); [docs/plans/2026-11-24-overseer-v0.md](https://github.com/Ephasme/overseer/blob/595e28c35ade764cc30171e1c3c16396b9a6f9b9/docs/plans/2026-11-24-overseer-v0.md).
- Basis: Pinned source inspection.
- Confidence: High.
- Caveats: No live provider execution or full workspace build; only implemented paths at frozen source credited.

### Absence scope

- Surfaces inspected: Configuration, tool loop, development plans and server scaffold.
- Plausible first-party paths checked: Agent edits files, model selection, future server plans.
- Why no material first-party path remains: No standard role or feedback channel that develops and adopts prospective organization changes.

## S5 — Policy and identity

- State: —
- Function: Resolve ultimate identity or policy disputes.
- Disturbance / variety regulated: Goal and policy conflicts.
- Decisive decision or feedback right: No material ultimate organizational policy loop at the assessed recursion.
- Decision owner: User supplies task and static configuration; no separate native identity authority.
- Supporting / enforcement mechanisms: Default system prompt, tool settings, step limits and CLI input.
- Closure path: Configuration sets an initial coding role; ordinary tasks are processed; no identity-policy decision and return path.
- Why this is / is not agent-owned: Static identity instructions and task entry do not establish function-specific S5 authority.
- Evidence: [crates/core/src/agent/mod.rs](https://github.com/Ephasme/overseer/blob/595e28c35ade764cc30171e1c3c16396b9a6f9b9/crates/core/src/agent/mod.rs); [crates/cli/src/config.rs](https://github.com/Ephasme/overseer/blob/595e28c35ade764cc30171e1c3c16396b9a6f9b9/crates/cli/src/config.rs); [crates/cli/src/main.rs](https://github.com/Ephasme/overseer/blob/595e28c35ade764cc30171e1c3c16396b9a6f9b9/crates/cli/src/main.rs); [crates/core/src/tools/registry.rs](https://github.com/Ephasme/overseer/blob/595e28c35ade764cc30171e1c3c16396b9a6f9b9/crates/core/src/tools/registry.rs).
- Basis: Pinned source inspection.
- Confidence: High.
- Caveats: No live provider execution or full workspace build; only implemented paths at frozen source credited.

### Absence scope

- Surfaces inspected: Default system prompt, AgentConfig, CLI and tool registry.
- Plausible first-party paths checked: User goal entry, initial prompt, custom library config.
- Why no material first-party path remains: No material ultimate policy-resolution mechanism separate from ordinary task configuration.

## Assessment conclusion

Included: A — — — — —. Native model-driven task operations are reachable through the shipped CLI. Higher organizational functions are not established by tool sequencing, static limits, event storage, external user input or future plans.
