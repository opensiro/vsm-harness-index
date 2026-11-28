---
harness_id: chiron
project_name: Chiron
repository: https://github.com/qsrahman/chiron
review_ref: dbf764c9e99aa666dcd66f9d8359c068f5b486d4
reviewed_at: 2026-11-28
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

# Chiron

## Review boundary

- System in focus: One Chiron terminal session, optionally equipped with externally configured MCP tools.
- Purpose and identity: Respond to local user requests and, when tools are configured, carry out model-directed tool work across rounds.
- Relevant environment: Local directory, OpenAI Responses-compatible server, optional configured MCP servers and interactive operator.
- Standard-distribution boundary: Go command entry, Bubble Tea interaction, model loop, local session/todo state and MCP host adapter.
- Credited operating / distribution surfaces: First-party model loop, dispatch and returned tool observations, optional native todo tool, session persistence, queue, approval, and operator MCP recovery.
- Adjacent first-party surfaces excluded from ownership: External MCP tool logic and model implementation, development tests and future file/shell/web tools listed in the project plan.
- First-party operating / deployment modes considered: Interactive and one-shot chat, plus supported MCP-backed tool mode. Todo is mounted only when at least one other offered tool is available.
- Recursion level: One terminal session and the set of tool resources feeding subsequent session turns.
- Reviewed revision: dbf764c9e99aa666dcd66f9d8359c068f5b486d4
- Observation date: 2026-11-28
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The CLI starts the model runtime with an empty registry. When configured servers answer, the MCP controller assembles the native registry and adds the first-party todo tool. The model selects calls, the runtime validates and dispatches them, and results enter the next inference round. Interactive users can inspect current dependency availability and reconnect selected configured resources.

## Operational model

Chiron's session owns tool selection and the task-local list. MCP servers execute external actions, and the operator owns approvals as well as the separate resource recovery decision when using the interactive tool mode.

## S1 — Operations

- State: A
- Function: Model-directed tool work and response generation.
- Disturbance / variety regulated: User requests, workspace/environment observations from available tools, and failures.
- Decisive decision or feedback right: Choose a call or response and update the current task plan.
- Decision owner: The Chiron session's model-backed agent.
- Supporting / enforcement mechanisms: First-party registry, call validation, approval, tool adapters and native todo storage.
- Closure path: Function-call outputs and the model-authored open todo list appear in subsequent requests until the model returns an answer.
- Boundary reachability: Both CLI modes create the Agent. Successful MCP tool initialization binds that agent's augmented registry and instructions.
- Why this is / is not agent-owned: The supported host contains the actual decision/dispatch/feedback loop even though external servers provide the workspace tools.
- Evidence: [cmd/chiron/main.go](https://github.com/qsrahman/chiron/blob/dbf764c9e99aa666dcd66f9d8359c068f5b486d4/cmd/chiron/main.go#L139-L184), [cmd/chiron/mcp.go](https://github.com/qsrahman/chiron/blob/dbf764c9e99aa666dcd66f9d8359c068f5b486d4/cmd/chiron/mcp.go#L72-L101), [internal/agent/todo.go](https://github.com/qsrahman/chiron/blob/dbf764c9e99aa666dcd66f9d8359c068f5b486d4/internal/agent/todo.go#L15-L44), [internal/agent/turn.go](https://github.com/qsrahman/chiron/blob/dbf764c9e99aa666dcd66f9d8359c068f5b486d4/internal/agent/turn.go#L66-L123), [internal/agent/respond.go](https://github.com/qsrahman/chiron/blob/dbf764c9e99aa666dcd66f9d8359c068f5b486d4/internal/agent/respond.go#L90-L104), [internal/tools/todo.go](https://github.com/qsrahman/chiron/blob/dbf764c9e99aa666dcd66f9d8359c068f5b486d4/internal/tools/todo.go#L206-L227)
- Basis: Static inspection of pinned first-party implementation.
- Confidence: high
- Caveats: Zero-tool mode is plain chat and has no mounted todo tool.

## S2 — Coordination

- State: —
- Function: Inter-S1 coordination.
- Disturbance / variety regulated: Potential contention between simultaneous calls or asynchronous requests.
- Decisive decision or feedback right: No independent inter-S1 coordination decision identified.
- Decision owner: The session agent owns these calls, while user-input buffering is deterministic.
- Supporting / enforcement mechanisms: Read-only call batches, ordered outputs, serialized writes and FIFO prompts.
- Closure path: All tool outputs return to one model and buffered prompts reenter that session.
- Boundary reachability: The supplied dispatcher and TUI queue are reachable.
- Why this is / is not agent-owned: The scoped unit runs one turn loop, and no independent first-party agent relationship or conflict mechanism is demonstrated.
- Evidence: [internal/agent/calls.go](https://github.com/qsrahman/chiron/blob/dbf764c9e99aa666dcd66f9d8359c068f5b486d4/internal/agent/calls.go#L26-L53), [internal/agent/turn.go](https://github.com/qsrahman/chiron/blob/dbf764c9e99aa666dcd66f9d8359c068f5b486d4/internal/agent/turn.go#L92-L103), [internal/tui/queue.go](https://github.com/qsrahman/chiron/blob/dbf764c9e99aa666dcd66f9d8359c068f5b486d4/internal/tui/queue.go#L22-L59), [cmd/chiron/main.go](https://github.com/qsrahman/chiron/blob/dbf764c9e99aa666dcd66f9d8359c068f5b486d4/cmd/chiron/main.go#L139-L154)
- Basis: Static inspection of pinned first-party implementation.
- Confidence: medium
- Caveats: External tool servers could host actors outside the declared boundary.

### Absence scope

- Surfaces inspected: Call batching, tool registration, todo scheduling and TUI queue.
- Plausible first-party paths checked: Separate agent operations with interference regulation and returned inter-S1 decisions.
- Why no material first-party path remains: Observed parallelism is multiple requests inside one originating turn. Input buffering sequences one agent's turns.

## S3 — Inside-and-now control

- State: P
- Function: Current recovery of tool capacity for the interactive session.
- Disturbance / variety regulated: Lost or failed tool servers reduce the capability available to pending work.
- Decisive decision or feedback right: Inspect current availability across configured servers and decide which resource to restart before continuing work.
- Decision owner: Interactive session operator.
- Supporting / enforcement mechanisms: Aggregate server table, named or failed-server reconnect, waiting-input gate and registry replacement.
- Closure path: The selected server set is restarted, the registry and instructions are rebuilt from live results, and subsequent queued or manually resumed prompts use that choice.
- Boundary reachability: The CLI wires the MCP controller into the TUI; the supplied reconnect and status commands and queue handlers are reachable.
- Why this is / is not agent-owned: The operator owns which resources to restore and when. Automatic reconnection applies a fixed transport recovery rule and has no discretionary system-wide authority.
- Evidence: [cmd/chiron/main.go](https://github.com/qsrahman/chiron/blob/dbf764c9e99aa666dcd66f9d8359c068f5b486d4/cmd/chiron/main.go#L159-L184), [cmd/chiron/mcp.go](https://github.com/qsrahman/chiron/blob/dbf764c9e99aa666dcd66f9d8359c068f5b486d4/cmd/chiron/mcp.go#L52-L101), [cmd/chiron/mcp.go](https://github.com/qsrahman/chiron/blob/dbf764c9e99aa666dcd66f9d8359c068f5b486d4/cmd/chiron/mcp.go#L103-L135), [internal/mcp/hub.go](https://github.com/qsrahman/chiron/blob/dbf764c9e99aa666dcd66f9d8359c068f5b486d4/internal/mcp/hub.go#L123-L157), [internal/tui/commands.go](https://github.com/qsrahman/chiron/blob/dbf764c9e99aa666dcd66f9d8359c068f5b486d4/internal/tui/commands.go#L304-L349), [internal/tui/model.go](https://github.com/qsrahman/chiron/blob/dbf764c9e99aa666dcd66f9d8359c068f5b486d4/internal/tui/model.go#L373-L387), [internal/tui/queue.go](https://github.com/qsrahman/chiron/blob/dbf764c9e99aa666dcd66f9d8359c068f5b486d4/internal/tui/queue.go#L43-L59), [internal/agent/respond.go](https://github.com/qsrahman/chiron/blob/dbf764c9e99aa666dcd66f9d8359c068f5b486d4/internal/agent/respond.go#L90-L104)
- Basis: Static inspection of pinned first-party implementation.
- Confidence: medium
- Caveats: Scope is between-turn resource recovery and return. The operator sees status and offered tool costs, and may only restart configured resources.
- Whole-system current view: The interactive session exposes every configured MCP server's availability, tool counts and costs, the foreground session state and queued prompts.
- Current-control decision scope: The operator can select a named server or the failed set, hold work during reconnect, and return the reconstituted tool capability to current session operation.

## S3* — Complementary audit

- State: —
- Function: Complementary audit.
- Disturbance / variety regulated: An apparent tool or task success can diverge from actual state.
- Decisive decision or feedback right: No independent first-party judge and findings return identified.
- Decision owner: Producing model and operator receive ordinary runtime evidence.
- Supporting / enforcement mechanisms: Tool responses, event cards, saved history and server status.
- Closure path: The ordinary observations inform the same turn. Risk-based approval can allow or deny an intended call.
- Boundary reachability: The supplied session exposes cards and receipts as the usual operational record.
- Why this is / is not agent-owned: No native audit-specific path uses independent primary evidence to challenge completion or inform corrective control.
- Evidence: [internal/agent/calls.go](https://github.com/qsrahman/chiron/blob/dbf764c9e99aa666dcd66f9d8359c068f5b486d4/internal/agent/calls.go#L111-L145), [internal/agent/turn.go](https://github.com/qsrahman/chiron/blob/dbf764c9e99aa666dcd66f9d8359c068f5b486d4/internal/agent/turn.go#L92-L103), [internal/tui/model.go](https://github.com/qsrahman/chiron/blob/dbf764c9e99aa666dcd66f9d8359c068f5b486d4/internal/tui/model.go#L634-L644), [cmd/chiron/mcp.go](https://github.com/qsrahman/chiron/blob/dbf764c9e99aa666dcd66f9d8359c068f5b486d4/cmd/chiron/mcp.go#L117-L135)
- Basis: Static inspection of pinned first-party implementation.
- Confidence: medium
- Caveats: An external MCP server can supply independent verification outside this ownership boundary.

### Absence scope

- Surfaces inspected: File/tool result pipeline, tool UI, control status, session recovery and operator approvals.
- Plausible first-party paths checked: Native independent completion judgment, complementary reconciliation, and alternate evidence reaching control.
- Why no material first-party path remains: Calls and cards describe the producing path and the server status describes runtime availability. The host supplies no separate claim-audit loop.

## S4 — Outside-and-then intelligence

- State: —
- Function: Prospective adaptation.
- Disturbance / variety regulated: Potential changes in available models, tools and future tasks.
- Decisive decision or feedback right: No first-party external distinction-to-adaptation judgment and adoption loop identified.
- Decision owner: The operator can select current model/configuration, and the model can retain task information.
- Supporting / enforcement mechanisms: Model switching, context compaction, workspace instructions and restore of session data.
- Closure path: Operational selection changes the next model or available tools. Compaction and restore preserve current context.
- Boundary reachability: Model and compact handlers are exposed as normal commands.
- Why this is / is not agent-owned: The supplied paths restore current resource availability or carry context forward inside the session. They lack a prospective change decision over durable operating capability.
- Evidence: [internal/tui/commands.go](https://github.com/qsrahman/chiron/blob/dbf764c9e99aa666dcd66f9d8359c068f5b486d4/internal/tui/commands.go#L35-L48), [internal/agent/controls.go](https://github.com/qsrahman/chiron/blob/dbf764c9e99aa666dcd66f9d8359c068f5b486d4/internal/agent/controls.go#L43-L64), [internal/agent/prompt.go](https://github.com/qsrahman/chiron/blob/dbf764c9e99aa666dcd66f9d8359c068f5b486d4/internal/agent/prompt.go#L43-L68), [internal/agent/session.go](https://github.com/qsrahman/chiron/blob/dbf764c9e99aa666dcd66f9d8359c068f5b486d4/internal/agent/session.go#L152-L171)
- Basis: Static inspection of pinned first-party implementation.
- Confidence: medium
- Caveats: A human can modify durable workspace configuration outside the native cognitive loop.

### Absence scope

- Surfaces inspected: Model switching, MCP reconnect, project instruction loading, context compaction and stored todo state.
- Plausible first-party paths checked: Agent or parent prospective capability evaluation and subsequent adoption into later operation.
- Why no material first-party path remains: The source provides current recovery and preselected configuration rather than a prospective capability loop.

## S5 — Policy and identity

- State: —
- Function: Identity and ultimate policy.
- Disturbance / variety regulated: Potential dispute affecting the system's mandate or ultimate authority.
- Decisive decision or feedback right: No shipped adjudication and return at identity level identified.
- Decision owner: Operator governs scoped configuration and per-tool consent.
- Supporting / enforcement mechanisms: Start flags, workspace instruction composition, request approval and session grants.
- Closure path: Scoped instructions/grants affect subsequent calls under the same purpose.
- Boundary reachability: The entry point and approval dispatcher use these documented controls.
- Why this is / is not agent-owned: Permissions and instruction sources apply a mandate selected elsewhere. There is no native path for resolving identity- or authority-level issues.
- Evidence: [cmd/chiron/main.go](https://github.com/qsrahman/chiron/blob/dbf764c9e99aa666dcd66f9d8359c068f5b486d4/cmd/chiron/main.go#L139-L153), [internal/agent/approve.go](https://github.com/qsrahman/chiron/blob/dbf764c9e99aa666dcd66f9d8359c068f5b486d4/internal/agent/approve.go#L19-L41), [internal/agent/prompt.go](https://github.com/qsrahman/chiron/blob/dbf764c9e99aa666dcd66f9d8359c068f5b486d4/internal/agent/prompt.go#L43-L68), [internal/agent/respond.go](https://github.com/qsrahman/chiron/blob/dbf764c9e99aa666dcd66f9d8359c068f5b486d4/internal/agent/respond.go#L90-L104)
- Basis: Static inspection of pinned first-party implementation.
- Confidence: medium
- Caveats: Local operator and project maintainer authority are distinct from an in-session S5 mode.

### Absence scope

- Surfaces inspected: Startup configuration, project instruction loading, approval choices, grants and tool definition generation.
- Plausible first-party paths checked: Identity/ultimate-policy issue intake, adjudication by agent or legitimate parent, and return into future operation.
- Why no material first-party path remains: The operative paths apply direct configuration or reusable execution permissions within the session mandate.

## Recursion

One Chiron operating agent can call several external services. The external tools and their internal behavior are outside the assessed recursion. The session includes its own user prompt queue and tool availability state.

## Variety and escalation

Context fitting, repeated-call detection, action approval and the input queue attenuate disruptions. Operator-led reconnect rebuilds the set of available tools before waiting prompts can run.

## Evidence gaps

Source inspection only. No Go build, model endpoint, third-party tool, approval UI or server reconnect was run. S1 tool execution and S3 recovery claims are conditional on the offered MCP mode.
