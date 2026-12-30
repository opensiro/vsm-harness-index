---
harness_id: agent-harness-demo-codezzzsleep
project_name: Agent Harness Demo (codezzzsleep)
repository: https://github.com/codezzzsleep/agent-harness-demo
review_ref: f7657105f3dd178cd5ce11b00749f2e8abf16d40
reviewed_at: 2026-12-30
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.10
profile_version: 0.2.4
assessment_procedure_version: 0.3.10
status: included
autonomy_s1: A
autonomy_s2: —
autonomy_s3: —
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---

# Agent Harness Demo (codezzzsleep)

## Review boundary

- System in focus: The Agent Harness Demo terminal program and local session runtime.
- Purpose and identity: Conduct tool-assisted conversations and persist their history, todos and summaries.
- Relevant environment: Terminal operator, OpenAI-compatible MiniMax endpoint, local session store, and configured search/weather services.
- Standard-distribution boundary: The CLI, bundled model and context adapters, registry, tools and JSON session store.
- Credited operating / distribution surfaces: Terminal chat with fresh, chosen or resumed sessions; bundled tool calling and optional consent-gated search.
- Adjacent first-party surfaces excluded from ownership: Provider internals, test mocks, and external search/weather service internals.
- First-party operating / deployment modes considered: Configured provider through cli.py, persisted or in-memory session API, and local/network tool variants.
- Recursion level: One interactive agent. Saved sessions are discrete histories and a user switches which one runs.
- Reviewed revision: f7657105f3dd178cd5ce11b00749f2e8abf16d40
- Observation date: 2026-12-30
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.10
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.10

## Repository architecture

The entry CLI constructs OpenAICompatibleModel and AgentSession. The per-turn context preserves a recent tool batch, compacts older history and measures prompt usage. The runtime persists each tool batch and its local todo mutations together. [cli.py](https://github.com/codezzzsleep/agent-harness-demo/blob/f7657105f3dd178cd5ce11b00749f2e8abf16d40/cli.py#L120-L166), [model.py](https://github.com/codezzzsleep/agent-harness-demo/blob/f7657105f3dd178cd5ce11b00749f2e8abf16d40/model.py#L39-L72), [context.py](https://github.com/codezzzsleep/agent-harness-demo/blob/f7657105f3dd178cd5ce11b00749f2e8abf16d40/context.py#L96-L186), [runtime.py](https://github.com/codezzzsleep/agent-harness-demo/blob/f7657105f3dd178cd5ce11b00749f2e8abf16d40/runtime.py#L45-L111), [session.py](https://github.com/codezzzsleep/agent-harness-demo/blob/f7657105f3dd178cd5ce11b00749f2e8abf16d40/session.py#L103-L212).

## Operational model

A model chooses tool names and arguments, receives results against the same call IDs, and picks a subsequent action or final text. Local calculator and todo operations are reachable without user approval. External search asks the operator before sending the query.

## S1 — Operations

- State: A
- Function: Complete model-directed conversational tasks with local tools and consent-gated external search.
- Disturbance / variety regulated: Changing questions, available actions, errors and accumulated conversation.
- Decisive decision or feedback right: Select tools and parameters, interpret results and decide follow-up or completion.
- Decision owner: Configured MiniMax-compatible model in the first-party runtime.
- Supporting / enforcement mechanisms: Registry and typed arguments, history persistence, prompt compaction and per-round cap.
- Closure path: User input → provider call → tool dispatch → matching tool messages → subsequent inference or answer.
- Boundary reachability: The normal CLI directly constructs the real model adapter and AgentSession with bundled tool instances.
- Why this is / is not agent-owned: The first-party runtime applies the model's choices and returns operational observations. The model remains the next-action owner.
- Evidence: [cli.py](https://github.com/codezzzsleep/agent-harness-demo/blob/f7657105f3dd178cd5ce11b00749f2e8abf16d40/cli.py#L135-L166), [model.py](https://github.com/codezzzsleep/agent-harness-demo/blob/f7657105f3dd178cd5ce11b00749f2e8abf16d40/model.py#L39-L72), [runtime.py](https://github.com/codezzzsleep/agent-harness-demo/blob/f7657105f3dd178cd5ce11b00749f2e8abf16d40/runtime.py#L61-L111), [tools/__init__.py](https://github.com/codezzzsleep/agent-harness-demo/blob/f7657105f3dd178cd5ce11b00749f2e8abf16d40/tools/__init__.py), [tools/registry.py](https://github.com/codezzzsleep/agent-harness-demo/blob/f7657105f3dd178cd5ce11b00749f2e8abf16d40/tools/registry.py)
- Basis: structural
- Confidence: high
- Caveats: Search transmission remains separately operator-gated.

## S2 — Coordination

- State: —
- Function: Stabilization between distinct operational units.
- Disturbance / variety regulated: Sessions might compete for shared resources in an external multiprocess use.
- Decisive decision or feedback right: No in-distribution inter-unit coordination choice and feedback route.
- Decision owner: The operator selects a single active session.
- Supporting / enforcement mechanisms: Session switch, isolated history/todos, sequential tool processing.
- Closure path: A switch changes the active history with no feedback across units.
- Boundary reachability: Checked session switching, dispatch and persistence.
- Why this is / is not agent-owned: The shipped state is per session and does not model or resolve inter-S1 interference.
- Evidence: [runtime.py](https://github.com/codezzzsleep/agent-harness-demo/blob/f7657105f3dd178cd5ce11b00749f2e8abf16d40/runtime.py#L45-L111), [cli.py](https://github.com/codezzzsleep/agent-harness-demo/blob/f7657105f3dd178cd5ce11b00749f2e8abf16d40/cli.py#L63-L118), [session.py](https://github.com/codezzzsleep/agent-harness-demo/blob/f7657105f3dd178cd5ce11b00749f2e8abf16d40/session.py#L103-L212)
- Basis: structural
- Confidence: high
- Caveats: Multiple process coordination is external.

### Absence scope

- Surfaces inspected: [runtime.py](https://github.com/codezzzsleep/agent-harness-demo/blob/f7657105f3dd178cd5ce11b00749f2e8abf16d40/runtime.py#L45-L111), [cli.py](https://github.com/codezzzsleep/agent-harness-demo/blob/f7657105f3dd178cd5ce11b00749f2e8abf16d40/cli.py#L63-L118), [session.py](https://github.com/codezzzsleep/agent-harness-demo/blob/f7657105f3dd178cd5ce11b00749f2e8abf16d40/session.py#L103-L212)
- Plausible first-party paths checked: Checked session switching, dispatch and persistence.
- Why no material first-party path remains: The shipped state is per session and does not model or resolve inter-S1 interference.

## S3 — Inside-and-now control

- State: —
- Function: Current control across the deployed whole.
- Disturbance / variety regulated: Usage, priorities and current commitments.
- Decisive decision or feedback right: No decision and returned control over multiple operating units.
- Decision owner: Caller chooses model/budget defaults; runtime enforces one turn's controls.
- Supporting / enforcement mechanisms: Model budget thresholds, CLI session list and per-turn tracing.
- Closure path: Compaction and limit failures affect the current turn only.
- Boundary reachability: Checked session controls, context budgeting and provider options.
- Why this is / is not agent-owned: The path exposes local conversation budget and no whole-system resource or accountability decision.
- Evidence: [cli.py](https://github.com/codezzzsleep/agent-harness-demo/blob/f7657105f3dd178cd5ce11b00749f2e8abf16d40/cli.py#L63-L118), [cli.py](https://github.com/codezzzsleep/agent-harness-demo/blob/f7657105f3dd178cd5ce11b00749f2e8abf16d40/cli.py#L127-L166), [runtime.py](https://github.com/codezzzsleep/agent-harness-demo/blob/f7657105f3dd178cd5ce11b00749f2e8abf16d40/runtime.py#L61-L89), [context.py](https://github.com/codezzzsleep/agent-harness-demo/blob/f7657105f3dd178cd5ce11b00749f2e8abf16d40/context.py#L96-L141)
- Basis: structural
- Confidence: high
- Caveats: Tool authorization is action-level.

### Absence scope

- Surfaces inspected: [cli.py](https://github.com/codezzzsleep/agent-harness-demo/blob/f7657105f3dd178cd5ce11b00749f2e8abf16d40/cli.py#L63-L118), [cli.py](https://github.com/codezzzsleep/agent-harness-demo/blob/f7657105f3dd178cd5ce11b00749f2e8abf16d40/cli.py#L127-L166), [runtime.py](https://github.com/codezzzsleep/agent-harness-demo/blob/f7657105f3dd178cd5ce11b00749f2e8abf16d40/runtime.py#L61-L89), [context.py](https://github.com/codezzzsleep/agent-harness-demo/blob/f7657105f3dd178cd5ce11b00749f2e8abf16d40/context.py#L96-L141)
- Plausible first-party paths checked: Checked session controls, context budgeting and provider options.
- Why no material first-party path remains: The path exposes local conversation budget and no whole-system resource or accountability decision.

## S3* — Complementary audit

- State: —
- Function: Complementary audit of an operational claim.
- Disturbance / variety regulated: A saved history or reply may misrepresent actions.
- Decisive decision or feedback right: No separate audit access and judgment that enters a current-control decision.
- Decision owner: The runtime records normal effects and lets the user inspect them.
- Supporting / enforcement mechanisms: Validations, per-call trace and persisted messages.
- Closure path: An ordinary tool result or diagnostic reaches the chat/trace.
- Boundary reachability: Checked state invariants, trace and offline tests for any alternative audit loop.
- Why this is / is not agent-owned: Saved history is the ordinary reporting source. Test fixtures and callback traces do not constitute an independent operating audit.
- Evidence: [runtime.py](https://github.com/codezzzsleep/agent-harness-demo/blob/f7657105f3dd178cd5ce11b00749f2e8abf16d40/runtime.py#L91-L111), [session.py](https://github.com/codezzzsleep/agent-harness-demo/blob/f7657105f3dd178cd5ce11b00749f2e8abf16d40/session.py#L44-L103), [tests/test_context.py](https://github.com/codezzzsleep/agent-harness-demo/blob/f7657105f3dd178cd5ce11b00749f2e8abf16d40/tests/test_context.py)
- Basis: structural
- Confidence: high
- Caveats: A host can inspect files outside the packaged loop.

### Absence scope

- Surfaces inspected: [runtime.py](https://github.com/codezzzsleep/agent-harness-demo/blob/f7657105f3dd178cd5ce11b00749f2e8abf16d40/runtime.py#L91-L111), [session.py](https://github.com/codezzzsleep/agent-harness-demo/blob/f7657105f3dd178cd5ce11b00749f2e8abf16d40/session.py#L44-L103), [tests/test_context.py](https://github.com/codezzzsleep/agent-harness-demo/blob/f7657105f3dd178cd5ce11b00749f2e8abf16d40/tests/test_context.py)
- Plausible first-party paths checked: Checked state invariants, trace and offline tests for any alternative audit loop.
- Why no material first-party path remains: Saved history is the ordinary reporting source. Test fixtures and callback traces do not constitute an independent operating audit.

## S4 — Outside-and-then intelligence

- State: —
- Function: Prospective external adaptation of the deployed capability.
- Disturbance / variety regulated: Provider limits or external world information can change.
- Decisive decision or feedback right: No external/prospective option decision enters current capabilities.
- Decision owner: The operator configures the endpoint. Model and runtime adapt the current prompt.
- Supporting / enforcement mechanisms: Usage estimates, tool results, persisted summaries and model configuration.
- Closure path: Budget error causes a smaller prompt retry of the same request.
- Boundary reachability: Checked external search wiring, context error recovery and memory.
- Why this is / is not agent-owned: These paths resolve current task information and context size. They do not develop prospective options for operating capability or return an adoption decision.
- Evidence: [tools/search.py](https://github.com/codezzzsleep/agent-harness-demo/blob/f7657105f3dd178cd5ce11b00749f2e8abf16d40/tools/search.py), [context.py](https://github.com/codezzzsleep/agent-harness-demo/blob/f7657105f3dd178cd5ce11b00749f2e8abf16d40/context.py#L96-L186), [runtime.py](https://github.com/codezzzsleep/agent-harness-demo/blob/f7657105f3dd178cd5ce11b00749f2e8abf16d40/runtime.py#L61-L89), [cli.py](https://github.com/codezzzsleep/agent-harness-demo/blob/f7657105f3dd178cd5ce11b00749f2e8abf16d40/cli.py#L127-L166)
- Basis: structural
- Confidence: high
- Caveats: Past conversation facts are available as background.

### Absence scope

- Surfaces inspected: [tools/search.py](https://github.com/codezzzsleep/agent-harness-demo/blob/f7657105f3dd178cd5ce11b00749f2e8abf16d40/tools/search.py), [context.py](https://github.com/codezzzsleep/agent-harness-demo/blob/f7657105f3dd178cd5ce11b00749f2e8abf16d40/context.py#L96-L186), [runtime.py](https://github.com/codezzzsleep/agent-harness-demo/blob/f7657105f3dd178cd5ce11b00749f2e8abf16d40/runtime.py#L61-L89), [cli.py](https://github.com/codezzzsleep/agent-harness-demo/blob/f7657105f3dd178cd5ce11b00749f2e8abf16d40/cli.py#L127-L166)
- Plausible first-party paths checked: Checked external search wiring, context error recovery and memory.
- Why no material first-party path remains: These paths resolve current task information and context size. They do not develop prospective options for operating capability or return an adoption decision.

## S5 — Policy and identity

- State: —
- Function: Ultimate identity and policy decision.
- Disturbance / variety regulated: A tool request may conflict with user consent or a deployment constraint.
- Decisive decision or feedback right: No governing policy decision process and return to operations.
- Decision owner: Operator allows or declines a specific search. Developer sets runtime defaults.
- Supporting / enforcement mechanisms: System prompt, consent callback and registry validators.
- Closure path: Tool result carries the current approval/refusal to the model.
- Boundary reachability: Checked consent callback, tool integration and prompt scope.
- Why this is / is not agent-owned: The shipped path applies a pre-existing permission rule to an action and does not revise the mandate.
- Evidence: [cli.py](https://github.com/codezzzsleep/agent-harness-demo/blob/f7657105f3dd178cd5ce11b00749f2e8abf16d40/cli.py#L120-L125), [runtime.py](https://github.com/codezzzsleep/agent-harness-demo/blob/f7657105f3dd178cd5ce11b00749f2e8abf16d40/runtime.py#L10-L24), [tools/search.py](https://github.com/codezzzsleep/agent-harness-demo/blob/f7657105f3dd178cd5ce11b00749f2e8abf16d40/tools/search.py), [tools/registry.py](https://github.com/codezzzsleep/agent-harness-demo/blob/f7657105f3dd178cd5ce11b00749f2e8abf16d40/tools/registry.py)
- Basis: structural
- Confidence: high
- Caveats: Configuration may be changed externally.

### Absence scope

- Surfaces inspected: [cli.py](https://github.com/codezzzsleep/agent-harness-demo/blob/f7657105f3dd178cd5ce11b00749f2e8abf16d40/cli.py#L120-L125), [runtime.py](https://github.com/codezzzsleep/agent-harness-demo/blob/f7657105f3dd178cd5ce11b00749f2e8abf16d40/runtime.py#L10-L24), [tools/search.py](https://github.com/codezzzsleep/agent-harness-demo/blob/f7657105f3dd178cd5ce11b00749f2e8abf16d40/tools/search.py), [tools/registry.py](https://github.com/codezzzsleep/agent-harness-demo/blob/f7657105f3dd178cd5ce11b00749f2e8abf16d40/tools/registry.py)
- Plausible first-party paths checked: Checked consent callback, tool integration and prompt scope.
- Why no material first-party path remains: The shipped path applies a pre-existing permission rule to an action and does not revise the mandate.

## Recursion

One interactive agent. Saved sessions are discrete histories and a user switches which one runs.

## Variety and escalation

The runtime bounds rounds, validates schemas, feeds normalized tool errors to the model, and may retry only a context-rejected inference. Accepted tool effects are kept while the context is compacted; the prior batch is not replayed.

## Evidence gaps

Five pinned registry and tool tests passed natively. Twenty-four context and session tests passed with a fail-on-instantiation OpenAI import stub because the SDK was unavailable. SDK integration tests and live model calls remain unverified. GitHub SPDX metadata is NOASSERTION.
