---
harness_id: agent-harness-zhifan-li001
project_name: Agent Harness (zhifan-li001)
repository: https://github.com/zhifan-li001/agent-harness
review_ref: ed603d42d0aa48010b1eb12d42ec1d17c73a3e7f
reviewed_at: 2026-12-14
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
# Agent Harness (zhifan-li001)

## Review boundary

- System in focus: One shipped Python Runtime and its session-specific model/tool feedback loop.
- Purpose and identity: Answer user requests using calculation, local task-list operations and a mock knowledge base.
- Relevant environment: User, OpenAI-compatible provider, locally persisted session history/todos, configured environment, tool outcomes.
- Standard-distribution boundary: main.py, Runtime, LLM adapter, tools, context and session persistence; both single-request and interactive CLI.
- Credited operating / distribution surfaces: Runtime.ask, llm.chat/parse_response, context compression, tool registry and Session.
- Adjacent first-party surfaces excluded from ownership: Offline FakeClient tests, developer design notes and external evaluation mentioned in README.
- First-party operating / deployment modes considered: CLI --ask and interactive session, configured OpenAI-compatible model, separate local sessions.
- Recursion level: One operational runtime/session, not the software development project or all independent CLI instances.
- Reviewed revision: ed603d42d0aa48010b1eb12d42ec1d17c73a3e7f
- Observation date: 2026-12-14
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

main.py loads a named Session and a configured OpenAI client, constructs Runtime and passes each request to ask. Runtime appends user input, optionally compacts prior messages, calls the model with tool schemas, parses final/tool decisions, dispatches validated calls and appends tool outcomes for the next turn. The built-in tools calculate, manipulate session-local todos and retrieve from a fixed mock policy corpus. Session writes history to JSON; Runtime writes JSONL traces. Context management preserves tool-call pairs and can summarize old history using a separate model call with deterministic fallback. Repeat calls, max steps, output clipping and provider retry enforce preset limits. Tests exercise fake-model feedback, isolation, compression, guards and persistence. [main.py](https://github.com/zhifan-li001/agent-harness/blob/ed603d42d0aa48010b1eb12d42ec1d17c73a3e7f/main.py); [runtime.py](https://github.com/zhifan-li001/agent-harness/blob/ed603d42d0aa48010b1eb12d42ec1d17c73a3e7f/runtime.py); [llm.py](https://github.com/zhifan-li001/agent-harness/blob/ed603d42d0aa48010b1eb12d42ec1d17c73a3e7f/llm.py); [tools.py](https://github.com/zhifan-li001/agent-harness/blob/ed603d42d0aa48010b1eb12d42ec1d17c73a3e7f/tools.py); [context.py](https://github.com/zhifan-li001/agent-harness/blob/ed603d42d0aa48010b1eb12d42ec1d17c73a3e7f/context.py); [session.py](https://github.com/zhifan-li001/agent-harness/blob/ed603d42d0aa48010b1eb12d42ec1d17c73a3e7f/session.py); [test_cases.py](https://github.com/zhifan-li001/agent-harness/blob/ed603d42d0aa48010b1eb12d42ec1d17c73a3e7f/test_cases.py); [README.md](https://github.com/zhifan-li001/agent-harness/blob/ed603d42d0aa48010b1eb12d42ec1d17c73a3e7f/README.md)

## Operational model

One model-backed S1 operates within the session; tool functions are instruments, not autonomous S1 units. The summarizer is a local context maintenance call, not a separately accountable operational unit. CLI users submit work and manage session files; they do not have a shipped whole-system regulatory or policy-return interface.

## S1 — Operations

- State: A
- Function: Transform requests into tool-mediated answers and persisted todo updates.
- Disturbance / variety regulated: Uncertain user intent, calculation, lookup, malformed or failed tool calls and context limits.
- Decisive decision or feedback right: Choose tool, arguments and next action after observed results, or return an answer.
- Decision owner: The configured model-backed agent.
- Supporting / enforcement mechanisms: Runtime.ask, llm.parse_response, tool_schemas, call_tool, Session.append, repetition and step caps.
- Closure path: Runtime appends assistant calls and tool messages, then builds messages for the next model call; final text is persisted and returned to CLI.
- Boundary reachability: main.py instantiates Runtime with Session.load and llm.make_client and calls ask for single or interactive inputs; no downstream agent loop construction is required.
- Why this is / is not agent-owned: Removing model discretion leaves execution/guards but no selection of tool or next answer.
- Evidence: [main.py](https://github.com/zhifan-li001/agent-harness/blob/ed603d42d0aa48010b1eb12d42ec1d17c73a3e7f/main.py); [runtime.py](https://github.com/zhifan-li001/agent-harness/blob/ed603d42d0aa48010b1eb12d42ec1d17c73a3e7f/runtime.py); [llm.py](https://github.com/zhifan-li001/agent-harness/blob/ed603d42d0aa48010b1eb12d42ec1d17c73a3e7f/llm.py); [tools.py](https://github.com/zhifan-li001/agent-harness/blob/ed603d42d0aa48010b1eb12d42ec1d17c73a3e7f/tools.py); [session.py](https://github.com/zhifan-li001/agent-harness/blob/ed603d42d0aa48010b1eb12d42ec1d17c73a3e7f/session.py); [test_cases.py](https://github.com/zhifan-li001/agent-harness/blob/ed603d42d0aa48010b1eb12d42ec1d17c73a3e7f/test_cases.py)
- Basis: structural
- Confidence: high
- Caveats: Source-visible feedback loop and fake-model tests; no live provider execution. Search corpus is mock.

## S2 — Coordination

- State: —
- Function: No inter-S1 coordination established.
- Disturbance / variety regulated: Potential cross-session interference, not a shipped interaction between operational units.
- Decisive decision or feedback right: No function-specific organizational decision path established.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Session-specific history/todo paths; tool dispatch and serial handling of multiple calls.
- Closure path: Results return to the same S1; sessions do not coordinate.
- Why this is / is not agent-owned: Session isolation and message pairing are mechanical and supply no interference-resolution decision between distinct S1 units.
- Evidence: [runtime.py](https://github.com/zhifan-li001/agent-harness/blob/ed603d42d0aa48010b1eb12d42ec1d17c73a3e7f/runtime.py); [session.py](https://github.com/zhifan-li001/agent-harness/blob/ed603d42d0aa48010b1eb12d42ec1d17c73a3e7f/session.py); [tools.py](https://github.com/zhifan-li001/agent-harness/blob/ed603d42d0aa48010b1eb12d42ec1d17c73a3e7f/tools.py); [main.py](https://github.com/zhifan-li001/agent-harness/blob/ed603d42d0aa48010b1eb12d42ec1d17c73a3e7f/main.py); [test_cases.py](https://github.com/zhifan-li001/agent-harness/blob/ed603d42d0aa48010b1eb12d42ec1d17c73a3e7f/test_cases.py)
- Basis: structural
- Confidence: high
- Caveats: Pinned source inspection; no live provider run or secondary audit.

### Absence scope

- Surfaces inspected: CLI modes, Session.load/save, todo storage, Runtime.ask, isolation and multiple-call tests.
- Plausible first-party paths checked: Named sessions, concurrent tool calls, shared tool registry and context summarizer.
- Why no material first-party path remains: Each runtime has one task agent; no mutual peer adjustment, shared-work arbitration or feedback to distinct S1 units.

## S3 — Inside-and-now control

- State: —
- Function: No organizational current-control function beyond local task regulation.
- Disturbance / variety regulated: Potential token/step overruns, duplicate calls and provider errors.
- Decisive decision or feedback right: No function-specific organizational decision path established.
- Decision owner: None established.
- Supporting / enforcement mechanisms: MAX_STEPS, REPEAT_LIMIT, output_budget, llm retries, trace and CLI session management.
- Closure path: Guards deterministically cap or halt the same task and return status; no controller reallocates whole-system commitments.
- Why this is / is not agent-owned: Fixed constraints and local recovery belong to enforcement and S1; CLI list/delete and task entry do not establish discretionary current-control return.
- Evidence: [runtime.py](https://github.com/zhifan-li001/agent-harness/blob/ed603d42d0aa48010b1eb12d42ec1d17c73a3e7f/runtime.py); [context.py](https://github.com/zhifan-li001/agent-harness/blob/ed603d42d0aa48010b1eb12d42ec1d17c73a3e7f/context.py); [llm.py](https://github.com/zhifan-li001/agent-harness/blob/ed603d42d0aa48010b1eb12d42ec1d17c73a3e7f/llm.py); [main.py](https://github.com/zhifan-li001/agent-harness/blob/ed603d42d0aa48010b1eb12d42ec1d17c73a3e7f/main.py); [session.py](https://github.com/zhifan-li001/agent-harness/blob/ed603d42d0aa48010b1eb12d42ec1d17c73a3e7f/session.py)
- Basis: structural
- Confidence: high
- Caveats: Pinned source inspection; no live provider run or secondary audit.

### Absence scope

- Surfaces inspected: Runtime loop and trace, context budgets, provider retry, CLI list/delete and session storage.
- Plausible first-party paths checked: Trace-based supervision, stop limits, context budgets, user session management and parent intervention.
- Why no material first-party path remains: No whole-system view and function-specific current-control decision path over resources, commitments or interventions; no distinct parent loop.

## S3* — Complementary audit

- State: —
- Function: No complementary audit within the assessed task runtime.
- Disturbance / variety regulated: Potential divergence between reported answer and actual tool work.
- Decisive decision or feedback right: No function-specific organizational decision path established.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Trace logging, tool validation, message-pair repair, offline fake-client tests.
- Closure path: Validation outcomes feed routine execution; tests and after-the-fact trace inspection are outside the runtime's organizational audit return.
- Why this is / is not agent-owned: No independent claim-relative evaluator with direct evidence access and corrective return; ordinary tool error feedback is S1.
- Evidence: [runtime.py](https://github.com/zhifan-li001/agent-harness/blob/ed603d42d0aa48010b1eb12d42ec1d17c73a3e7f/runtime.py); [context.py](https://github.com/zhifan-li001/agent-harness/blob/ed603d42d0aa48010b1eb12d42ec1d17c73a3e7f/context.py); [tools.py](https://github.com/zhifan-li001/agent-harness/blob/ed603d42d0aa48010b1eb12d42ec1d17c73a3e7f/tools.py); [test_cases.py](https://github.com/zhifan-li001/agent-harness/blob/ed603d42d0aa48010b1eb12d42ec1d17c73a3e7f/test_cases.py); [README.md](https://github.com/zhifan-li001/agent-harness/blob/ed603d42d0aa48010b1eb12d42ec1d17c73a3e7f/README.md)
- Basis: structural
- Confidence: high
- Caveats: Pinned source inspection; no live provider run or secondary audit.

### Absence scope

- Surfaces inspected: Trace writer, history/pair repair, tool validators, fake-model tests and CLI output.
- Plausible first-party paths checked: Trace replay by humans, test oracle, calculator checks and local error correction.
- Why no material first-party path remains: No shipped audit actor/constructor independently interrogates an operational claim and returns findings to a control owner; tests are adjacent.

## S4 — Outside-and-then intelligence

- State: —
- Function: No outside-and-then organizational adaptation function.
- Disturbance / variety regulated: Potential changing user demands, provider environment and task corpus.
- Decisive decision or feedback right: No function-specific organizational decision path established.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Context summarization, fixed mock search corpus, provider configuration, developer design notes.
- Closure path: Summarization changes current conversation representation; search results inform answers. Neither generates prospective organizational adaptation options returned into present capabilities.
- Why this is / is not agent-owned: The context compressor is S1 memory support, not an external/future intelligence owner. Configuration or developer plans are not an operational adaptation loop.
- Evidence: [context.py](https://github.com/zhifan-li001/agent-harness/blob/ed603d42d0aa48010b1eb12d42ec1d17c73a3e7f/context.py); [tools.py](https://github.com/zhifan-li001/agent-harness/blob/ed603d42d0aa48010b1eb12d42ec1d17c73a3e7f/tools.py); [llm.py](https://github.com/zhifan-li001/agent-harness/blob/ed603d42d0aa48010b1eb12d42ec1d17c73a3e7f/llm.py); [README.md](https://github.com/zhifan-li001/agent-harness/blob/ed603d42d0aa48010b1eb12d42ec1d17c73a3e7f/README.md); [runtime.py](https://github.com/zhifan-li001/agent-harness/blob/ed603d42d0aa48010b1eb12d42ec1d17c73a3e7f/runtime.py)
- Basis: structural
- Confidence: high
- Caveats: Pinned source inspection; no live provider run or secondary audit.

### Absence scope

- Surfaces inspected: Compression and summary prompt, mock search, provider settings, design tradeoffs and runtime flow.
- Plausible first-party paths checked: Memory compaction, knowledge retrieval, provider replacement and README future improvements.
- Why no material first-party path remains: No first-party external/future sensing-to-capability decision and return path or legitimate parent adaptation mode.

## S5 — Policy and identity

- State: —
- Function: No ultimate-policy decision/return function.
- Disturbance / variety regulated: Potential disputes over fundamental identity or policy of the task assistant.
- Decisive decision or feedback right: No function-specific organizational decision path established.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Static SYSTEM_PROMPT, environment/provider settings, CLI task requests and session persistence.
- Closure path: The system prompt is inserted when needed; user tasks and model replies use that instruction. No policy issue is routed for an authoritative decision and returned as governance.
- Why this is / is not agent-owned: A fixed policy and configurable model are not an agent or parent owning identity-level policy decisions.
- Evidence: [runtime.py](https://github.com/zhifan-li001/agent-harness/blob/ed603d42d0aa48010b1eb12d42ec1d17c73a3e7f/runtime.py); [main.py](https://github.com/zhifan-li001/agent-harness/blob/ed603d42d0aa48010b1eb12d42ec1d17c73a3e7f/main.py); [context.py](https://github.com/zhifan-li001/agent-harness/blob/ed603d42d0aa48010b1eb12d42ec1d17c73a3e7f/context.py); [llm.py](https://github.com/zhifan-li001/agent-harness/blob/ed603d42d0aa48010b1eb12d42ec1d17c73a3e7f/llm.py); [session.py](https://github.com/zhifan-li001/agent-harness/blob/ed603d42d0aa48010b1eb12d42ec1d17c73a3e7f/session.py); [README.md](https://github.com/zhifan-li001/agent-harness/blob/ed603d42d0aa48010b1eb12d42ec1d17c73a3e7f/README.md)
- Basis: structural
- Confidence: high
- Caveats: Pinned source inspection; no live provider run or secondary audit.

### Absence scope

- Surfaces inspected: System prompt installation, history rebuild preserving prompt, CLI inputs, model settings and developer design notes.
- Plausible first-party paths checked: System instruction, user task updates, provider selection, history deletion and possible human edits.
- Why no material first-party path remains: No shipped policy issue escalation, ultimate authority decision and governing return; editing code is outside distribution's operative function.

## Recursion

One session runtime is the chosen recursion. Calculator, retrieval and todo handlers have no autonomous decision loops. Separate named sessions do not constitute a coordinated higher recursion.

## Variety and escalation

Tool schemas, argument checks, session isolation, step/repeat guards, token budgeting, retries and final status reduce local variety. Errors and limit exhaustion return to the same agent or user; no dedicated algedonic organizational return path is established.

## Evidence gaps

Static pinned source and test inspection only; no live provider execution or independent secondary review. The README reports offline test results; this assessment does not assert a rerun. No verified upstream license grant (NOASSERTION); no code redistributed.
