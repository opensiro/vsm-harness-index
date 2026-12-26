---
harness_id: nano-harness-willyii
project_name: nano-harness (willyii)
repository: https://github.com/willyii/nano-harness
review_ref: 2d56e9527d57687141227fb2701481bd6cbb32ea
reviewed_at: 2026-12-26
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

# nano-harness (willyii)

## Review boundary

- System in focus: nano-harness v0.2 Go CLI and its single-run agent loop with local tool and session facilities.
- Purpose and identity: Execute user prompts with model-selected local tools and retain usable conversation state.
- Relevant environment: Local working directory, Gemini API, SQLite or JSONL state, terminal operator.
- Standard-distribution boundary: Packaged CLI, provider adapter, runner, registry, trace, stores and compaction.
- Credited operating / distribution surfaces: Prompt execution with optional tools, tracing, legacy JSONL or SQLite resume and explicit/automatic compaction.
- Adjacent first-party surfaces excluded from ownership: RFC authoring and future service endpoints, repository agent instructions and standalone test fixtures.
- First-party operating / deployment modes considered: Direct runs with tools or without tools, persisted/ephemeral runs, manual and in-loop compaction.
- Recursion level: One local task conversation with session infrastructure.
- Reviewed revision: 2d56e9527d57687141227fb2701481bd6cbb32ea
- Observation date: 2026-12-26
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The CLI instantiates Gemini, builds the local tool registry and creates a Runner, optionally attaching persistence, tracing and an AutoCompactor. Runner generates messages with tool definitions, executes model-proposed calls and returns tool results in the following history. SQLite preserves raw turns and separate compaction records. Legacy JSONL uses trace history reconstruction. Context projection may prune tool output, call a structured summarizer, or fall back to bounded context truncation. Session administration and manual compaction live in a separate CLI command. HTTP and in-process service plans remain RFCs at this pin.

Primary architecture sources: [cmd/nano-harness/main.go](https://github.com/willyii/nano-harness/blob/2d56e9527d57687141227fb2701481bd6cbb32ea/cmd/nano-harness/main.go) · [cmd/nano-harness/sessions.go](https://github.com/willyii/nano-harness/blob/2d56e9527d57687141227fb2701481bd6cbb32ea/cmd/nano-harness/sessions.go) · [internal/loop/loop.go](https://github.com/willyii/nano-harness/blob/2d56e9527d57687141227fb2701481bd6cbb32ea/internal/loop/loop.go) · [internal/provider/gemini/gemini.go](https://github.com/willyii/nano-harness/blob/2d56e9527d57687141227fb2701481bd6cbb32ea/internal/provider/gemini/gemini.go) · [internal/compact/auto.go](https://github.com/willyii/nano-harness/blob/2d56e9527d57687141227fb2701481bd6cbb32ea/internal/compact/auto.go) · [internal/compact/summarize.go](https://github.com/willyii/nano-harness/blob/2d56e9527d57687141227fb2701481bd6cbb32ea/internal/compact/summarize.go) · [internal/store/sqlite/sqlite.go](https://github.com/willyii/nano-harness/blob/2d56e9527d57687141227fb2701481bd6cbb32ea/internal/store/sqlite/sqlite.go) · [rfcs/README.md](https://github.com/willyii/nano-harness/blob/2d56e9527d57687141227fb2701481bd6cbb32ea/rfcs/README.md).

## Operational model

A single task model owns what actions to perform. Tool executors, model adapters and stores transport decisions and feedback. A separate summarization request may preserve user goals and context but does not govern another independent S1 unit.

## S1 — Operations

- State: A
- Function: Complete a prompt-driven local task using model-selected actions and return the resulting message.
- Disturbance / variety regulated: Variable file state, shell outcomes, history length and provider errors.
- Decisive decision or feedback right: Choose which available tools and arguments advance the task, consume their outcomes and decide when to finish.
- Decision owner: Gemini-backed model in the packaged Runner.
- Supporting / enforcement mechanisms: Provider conversion, local registry, serial or optional parallel execution, session history and bounded steps.
- Closure path: CLI builds the registry and Runner, Generate yields tool calls, Runner executes and appends tool results, then the model revises its actions or returns a final reply.
- Boundary reachability: Main constructs the real Gemini client, loads context/store and executes the runner. No-tools mode is separately supported.
- Why this is / is not agent-owned: A registry and loop alone do not choose a search, command or reply. The model chooses their substance from task and feedback.
- Evidence: [cmd/nano-harness/main.go](https://github.com/willyii/nano-harness/blob/2d56e9527d57687141227fb2701481bd6cbb32ea/cmd/nano-harness/main.go) · [internal/loop/loop.go](https://github.com/willyii/nano-harness/blob/2d56e9527d57687141227fb2701481bd6cbb32ea/internal/loop/loop.go) · [internal/provider/gemini/gemini.go](https://github.com/willyii/nano-harness/blob/2d56e9527d57687141227fb2701481bd6cbb32ea/internal/provider/gemini/gemini.go) · [internal/tool/tool.go](https://github.com/willyii/nano-harness/blob/2d56e9527d57687141227fb2701481bd6cbb32ea/internal/tool/tool.go) · [internal/tool/bash.go](https://github.com/willyii/nano-harness/blob/2d56e9527d57687141227fb2701481bd6cbb32ea/internal/tool/bash.go) · [internal/loop/loop_test.go](https://github.com/willyii/nano-harness/blob/2d56e9527d57687141227fb2701481bd6cbb32ea/internal/loop/loop_test.go)
- Basis: structural
- Confidence: high
- Caveats: Pinned source and shipping boundaries were inspected. Live provider behavior was not exercised.

## S2 — Coordination

- State: —
- Function: Potential coordination among separate productive units.
- Disturbance / variety regulated: Parallel execution of calls and concurrent invocations can coexist within the process.
- Decisive decision or feedback right: No configured agent arbitrates actual interference between autonomous units.
- Decision owner: One task model per Runner invocation. The compactor assists that conversation.
- Supporting / enforcement mechanisms: ParallelTools, event mutex, registry and immutable Runner options.
- Closure path: Concurrent tool results join in order and return to one conversation.
- Boundary reachability: Runner can be used from concurrent goroutines but no multi-agent control group is instantiated by the CLI.
- Why this is / is not agent-owned: Tool concurrency and same-session summarization are support activities without an inter-unit behavioral return.
- Evidence: [cmd/nano-harness/main.go](https://github.com/willyii/nano-harness/blob/2d56e9527d57687141227fb2701481bd6cbb32ea/cmd/nano-harness/main.go) · [internal/loop/loop.go](https://github.com/willyii/nano-harness/blob/2d56e9527d57687141227fb2701481bd6cbb32ea/internal/loop/loop.go) · [internal/compact/auto.go](https://github.com/willyii/nano-harness/blob/2d56e9527d57687141227fb2701481bd6cbb32ea/internal/compact/auto.go) · [rfcs/README.md](https://github.com/willyii/nano-harness/blob/2d56e9527d57687141227fb2701481bd6cbb32ea/rfcs/README.md)
- Basis: structural
- Confidence: high
- Caveats: Pinned source and shipping boundaries were inspected. Live provider behavior was not exercised.

### Absence scope

- Surfaces inspected: Native CLI, Runner parallel tool path, compactor call and service RFC status.
- Plausible first-party paths checked: Traced whether multiple invocations or the summarizer represent independently coordinated productive units.
- Why no material first-party path remains: No supported interference-specific relation or corrective handoff. Scheduled service proposals are outside shipped mode.

## S3 — Inside-and-now control

- State: —
- Function: Potential inside-and-now resource or commitment management of the harness as a whole.
- Disturbance / variety regulated: Context limit, max steps, retained histories and database lifecycle.
- Decisive decision or feedback right: No returned governing judgment over active commitments. Operator sets limits and invokes session commands.
- Decision owner: Operator owns CLI settings and local session management. AutoCompactor applies a configured threshold.
- Supporting / enforcement mechanisms: Session list/show/delete/import/export/compact, runtime options, SQLite run state and guards.
- Closure path: Compaction changes message projection and recorded checkpoint. A session selection starts or resumes one task.
- Boundary reachability: CLI owns one run at a time and provides administrative subcommands without current multi-run intervention.
- Why this is / is not agent-owned: Threshold-based context reduction and local stored-session maintenance do not determine organizational priorities or commitments.
- Evidence: [cmd/nano-harness/main.go](https://github.com/willyii/nano-harness/blob/2d56e9527d57687141227fb2701481bd6cbb32ea/cmd/nano-harness/main.go) · [cmd/nano-harness/sessions.go](https://github.com/willyii/nano-harness/blob/2d56e9527d57687141227fb2701481bd6cbb32ea/cmd/nano-harness/sessions.go) · [internal/loop/loop.go](https://github.com/willyii/nano-harness/blob/2d56e9527d57687141227fb2701481bd6cbb32ea/internal/loop/loop.go) · [internal/compact/auto.go](https://github.com/willyii/nano-harness/blob/2d56e9527d57687141227fb2701481bd6cbb32ea/internal/compact/auto.go) · [internal/store/sqlite/sqlite.go](https://github.com/willyii/nano-harness/blob/2d56e9527d57687141227fb2701481bd6cbb32ea/internal/store/sqlite/sqlite.go)
- Basis: structural
- Confidence: high
- Caveats: Pinned source and shipping boundaries were inspected. Live provider behavior was not exercised.

### Absence scope

- Surfaces inspected: CLI run/session commands, run writer, configuration and automatic compaction.
- Plausible first-party paths checked: Checked session management, configurable caps, compactor strategy and cancellation as candidate whole-current mechanisms.
- Why no material first-party path remains: These change historical data or bound one invocation. No live whole-system decision owner, observation-and-return control path or specific constructor is present.

## S3* — Complementary audit

- State: —
- Function: Potential complementary audit of outcomes with corrective feedback.
- Disturbance / variety regulated: A claimed completion can diverge from actual tool results or history.
- Decisive decision or feedback right: Trace records events. No separate supplied judge consumes direct observations and returns corrective findings.
- Decision owner: Trace writer and operator-visible session tools.
- Supporting / enforcement mechanisms: JSONL event stream with request/response/action details, history reader and database export.
- Closure path: Events can be inspected or imported as history. No typed audit judgment/action loop runs alongside invocation.
- Boundary reachability: Event hook in main writes trace and session messages. LoadHistory reconstructs history for resume.
- Why this is / is not agent-owned: Telemetry and stored transcripts provide evidence inputs but do not enact complementary judgment and correction.
- Evidence: [cmd/nano-harness/main.go](https://github.com/willyii/nano-harness/blob/2d56e9527d57687141227fb2701481bd6cbb32ea/cmd/nano-harness/main.go) · [cmd/nano-harness/sessions.go](https://github.com/willyii/nano-harness/blob/2d56e9527d57687141227fb2701481bd6cbb32ea/cmd/nano-harness/sessions.go) · [internal/trace/trace.go](https://github.com/willyii/nano-harness/blob/2d56e9527d57687141227fb2701481bd6cbb32ea/internal/trace/trace.go) · [internal/trace/load.go](https://github.com/willyii/nano-harness/blob/2d56e9527d57687141227fb2701481bd6cbb32ea/internal/trace/load.go) · [internal/loop/loop.go](https://github.com/willyii/nano-harness/blob/2d56e9527d57687141227fb2701481bd6cbb32ea/internal/loop/loop.go)
- Basis: structural
- Confidence: high
- Caveats: Pinned source and shipping boundaries were inspected. Live provider behavior was not exercised.

### Absence scope

- Surfaces inspected: Run events, JSONL writer and reader, CLI session show/export and loop callbacks.
- Plausible first-party paths checked: Checked alternative access to real tool evidence, whether summaries judge operation and whether audit findings return into control.
- Why no material first-party path remains: Source shows deterministic persistence and context projection with no independent audit verdict and response mechanism.

## S4 — Outside-and-then intelligence

- State: —
- Function: Potential prospective adaptation of the harness's future capabilities.
- Disturbance / variety regulated: Future provider/tool requirements and recurrent context pressure.
- Decisive decision or feedback right: No shipped operator or model assesses future changes and adopts new operation capability from that evidence.
- Decision owner: Summarizer chooses retained information for the conversation. Maintainers own RFC work outside runtime.
- Supporting / enforcement mechanisms: Tool-output pruning, structured summary and checkpoint, CLI options and an RFC lifecycle.
- Closure path: Compaction projection becomes next request context. Later capabilities change only through development or external configuration.
- Boundary reachability: Compaction is wired before and during normal runs. Branching/HTTP plans are documented separately.
- Why this is / is not agent-owned: Summarizing conversation state changes information available to S1, without closing prospective capability selection.
- Evidence: [internal/compact/auto.go](https://github.com/willyii/nano-harness/blob/2d56e9527d57687141227fb2701481bd6cbb32ea/internal/compact/auto.go) · [internal/compact/summarize.go](https://github.com/willyii/nano-harness/blob/2d56e9527d57687141227fb2701481bd6cbb32ea/internal/compact/summarize.go) · [cmd/nano-harness/main.go](https://github.com/willyii/nano-harness/blob/2d56e9527d57687141227fb2701481bd6cbb32ea/cmd/nano-harness/main.go) · [rfcs/README.md](https://github.com/willyii/nano-harness/blob/2d56e9527d57687141227fb2701481bd6cbb32ea/rfcs/README.md) · [README.md](https://github.com/willyii/nano-harness/blob/2d56e9527d57687141227fb2701481bd6cbb32ea/README.md)
- Basis: structural
- Confidence: high
- Caveats: Pinned source and shipping boundaries were inspected. Live provider behavior was not exercised.

### Absence scope

- Surfaces inspected: In-loop and explicit session compaction, provider config, contributor RFC skills and RFC index.
- Plausible first-party paths checked: Checked for usage feedback leading to durable changes in future capabilities and supported adaptation/adoption options.
- Why no material first-party path remains: The runtime rewrites context projections only. RFC workflow is adjacent development and remains outside the assessed mode.

## S5 — Policy and identity

- State: —
- Function: Potential authoritative policy or identity resolution and return.
- Disturbance / variety regulated: Future conflict about operating purpose or binding policy.
- Decisive decision or feedback right: No supplied pathway surfaces, resolves and applies an ultimate-policy matter.
- Decision owner: Caller supplies settings and prompt. Maintainers set repository policy outside a run.
- Supporting / enforcement mechanisms: System prompt in Runner options, configuration and repository guidelines.
- Closure path: Prompt constrains requests, with no identity/policy decision-and-return route.
- Boundary reachability: CLI and generic provider configuration expose initial policy inputs but no policy adjudication surface.
- Why this is / is not agent-owned: Editing settings or input is not a higher-level purpose determination in the observed operating boundary.
- Evidence: [cmd/nano-harness/main.go](https://github.com/willyii/nano-harness/blob/2d56e9527d57687141227fb2701481bd6cbb32ea/cmd/nano-harness/main.go) · [internal/config/config.go](https://github.com/willyii/nano-harness/blob/2d56e9527d57687141227fb2701481bd6cbb32ea/internal/config/config.go) · [internal/loop/loop.go](https://github.com/willyii/nano-harness/blob/2d56e9527d57687141227fb2701481bd6cbb32ea/internal/loop/loop.go) · [AGENTS.md](https://github.com/willyii/nano-harness/blob/2d56e9527d57687141227fb2701481bd6cbb32ea/AGENTS.md) · [rfcs/README.md](https://github.com/willyii/nano-harness/blob/2d56e9527d57687141227fb2701481bd6cbb32ea/rfcs/README.md)
- Basis: structural
- Confidence: high
- Caveats: Pinned source and shipping boundaries were inspected. Live provider behavior was not exercised.

### Absence scope

- Surfaces inspected: Prompt and CLI options, local registry, maintainer instructions and RFC workflow.
- Plausible first-party paths checked: Checked whether guards or initial configuration include a governing issue/authority/return pathway.
- Why no material first-party path remains: Their effect is fixed execution configuration or external development. No first-party ultimate-policy feedback process is shown.

## Recursion

Separate sessions do not themselves form accounted-for viable subsystems. This assessment is confined to the CLI runtime and one productive conversation.

## Variety and escalation

Configured limits and local tool bounds constrain operation. The model consumes results and tool errors. Compaction retains useful task state under context pressure and event logs expose stop reasons for an operator. No independent escalation decision channel was observed.

## Evidence gaps

Pinned source and the shipped test definitions support reachability, including mocked-provider coverage. No candidate Go test or live Gemini call was run. GitHub did not classify the license metadata, so this assessment uses descriptions and permalinks. Future service RFCs do not establish active capabilities.
