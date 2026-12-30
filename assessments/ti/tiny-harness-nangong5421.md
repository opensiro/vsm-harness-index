---
harness_id: tiny-harness-nangong5421
project_name: tiny-harness (nangong5421)
repository: https://github.com/nangong5421/tiny-harness
review_ref: 6b9d306693a56c5763cdf553332b7e6ca4780fe5
reviewed_at: 2026-12-30
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.10
profile_version: 0.2.4
assessment_procedure_version: 0.3.10
status: proposed
autonomy_s1: A
autonomy_s2: —
autonomy_s3: —
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---

# tiny-harness (nangong5421)

## Review boundary

- System in focus: The tiny Python agent runtime and its supplied terminal entrypoints.
- Purpose and identity: Run model-directed tasks with user-supplied typed Python tools, context controls and risk approval.
- Relevant environment: OpenAI-compatible endpoint, local tools, terminal operator and optional session files.
- Standard-distribution boundary: Packaged loop, model adapter, plugin hooks, risk policy, logging and CLI/TUI.
- Credited operating / distribution surfaces: Python runtime, one-shot or interactive CLI and supplied tool-file loader, with supported consent modes.
- Adjacent first-party surfaces excluded from ownership: Model-serving infrastructure, third-party tools and arbitrary user-defined hooks beyond their built-in invocation surfaces.
- First-party operating / deployment modes considered: Python embedding, model-configured CLI/TUI with tools, scripted or local-provider verification, and stored chat resume.
- Recursion level: One agent loop per conversation. Individual tool functions and parallel actions serve that loop.
- Reviewed revision: 6b9d306693a56c5763cdf553332b7e6ca4780fe5
- Observation date: 2026-12-30
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.10
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.10

## Repository architecture

The entry CLI loads tools and configures model and logging, then drives the same first-party run function as the Python API. The loop prepares schemas, invokes the model, dispatches validated calls and returns tool messages to history. [pyproject.toml](https://github.com/nangong5421/tiny-harness/blob/6b9d306693a56c5763cdf553332b7e6ca4780fe5/pyproject.toml), [tiny/__main__.py](https://github.com/nangong5421/tiny-harness/blob/6b9d306693a56c5763cdf553332b7e6ca4780fe5/tiny/__main__.py#L359-L466), [tiny/core.py](https://github.com/nangong5421/tiny-harness/blob/6b9d306693a56c5763cdf553332b7e6ca4780fe5/tiny/core.py#L34-L110), [tiny/models.py](https://github.com/nangong5421/tiny-harness/blob/6b9d306693a56c5763cdf553332b7e6ca4780fe5/tiny/models.py#L92-L150), [tiny/chats.py](https://github.com/nangong5421/tiny-harness/blob/6b9d306693a56c5763cdf553332b7e6ca4780fe5/tiny/chats.py).

## Operational model

A model chooses tool names and arguments, receives corresponding success/error results and makes the next move. Loaded functions need no new loop implementation. The runtime can request per-call consent and apply context/output controls.

## S1 — Operations

- State: A
- Function: Complete model-directed tasks with configured functions.
- Disturbance / variety regulated: Varied tasks, tool results and errors.
- Decisive decision or feedback right: Choose tool actions and arguments, interpret observations and decide subsequent actions or answer.
- Decision owner: The configured model using the shipped Python agent loop.
- Supporting / enforcement mechanisms: Schema generation, dispatch, risk gates, context plugins and streaming model adapter.
- Closure path: Task → model tool request → scoped function invocation → matching history message → next model request.
- Boundary reachability: The supported CLI/TUI and Python API bind a real compatible provider into the first-party loop, and need only configuration/tools supplied.
- Why this is / is not agent-owned: The shipped loop already implements action/observation closure. Developer-supplied function definitions do not move next-action discretion out of the model.
- Evidence: [tiny/core.py](https://github.com/nangong5421/tiny-harness/blob/6b9d306693a56c5763cdf553332b7e6ca4780fe5/tiny/core.py#L34-L110), [tiny/core.py](https://github.com/nangong5421/tiny-harness/blob/6b9d306693a56c5763cdf553332b7e6ca4780fe5/tiny/core.py#L120-L203), [tiny/__main__.py](https://github.com/nangong5421/tiny-harness/blob/6b9d306693a56c5763cdf553332b7e6ca4780fe5/tiny/__main__.py#L359-L466), [tiny/models.py](https://github.com/nangong5421/tiny-harness/blob/6b9d306693a56c5763cdf553332b7e6ca4780fe5/tiny/models.py#L92-L150), [tests/test_core.py](https://github.com/nangong5421/tiny-harness/blob/6b9d306693a56c5763cdf553332b7e6ca4780fe5/tests/test_core.py#L19-L24)
- Basis: structural
- Confidence: high
- Caveats: Tools marked for review can require operator consent.

## S2 — Coordination

- State: —
- Function: Stabilization between operational units.
- Disturbance / variety regulated: Multiple tool actions can contend during a model turn.
- Decisive decision or feedback right: No coordination relationship between distinct operating actors.
- Decision owner: One model selects tools; the runtime executes concurrency rules.
- Supporting / enforcement mechanisms: Safe-call parallelism, serial handling of other calls and ordered results.
- Closure path: All results return to one history.
- Boundary reachability: Checked run_calls, tool role and session selection for cross-unit responsibility.
- Why this is / is not agent-owned: Tool calls are local actions of one S1 unit. Scheduling their execution does not supply inter-unit adaptive coordination.
- Evidence: [tiny/core.py](https://github.com/nangong5421/tiny-harness/blob/6b9d306693a56c5763cdf553332b7e6ca4780fe5/tiny/core.py#L34-L110), [tiny/core.py](https://github.com/nangong5421/tiny-harness/blob/6b9d306693a56c5763cdf553332b7e6ca4780fe5/tiny/core.py#L120-L203), [tiny/__main__.py](https://github.com/nangong5421/tiny-harness/blob/6b9d306693a56c5763cdf553332b7e6ca4780fe5/tiny/__main__.py#L391-L466)
- Basis: structural
- Confidence: high
- Caveats: Independent embedded agents require external coordination.

### Absence scope

- Surfaces inspected: [tiny/core.py](https://github.com/nangong5421/tiny-harness/blob/6b9d306693a56c5763cdf553332b7e6ca4780fe5/tiny/core.py#L34-L110), [tiny/core.py](https://github.com/nangong5421/tiny-harness/blob/6b9d306693a56c5763cdf553332b7e6ca4780fe5/tiny/core.py#L120-L203), [tiny/__main__.py](https://github.com/nangong5421/tiny-harness/blob/6b9d306693a56c5763cdf553332b7e6ca4780fe5/tiny/__main__.py#L391-L466)
- Plausible first-party paths checked: Checked run_calls, tool role and session selection for cross-unit responsibility.
- Why no material first-party path remains: Tool calls are local actions of one S1 unit. Scheduling their execution does not supply inter-unit adaptive coordination.

## S3 — Inside-and-now control

- State: —
- Function: Current control across an operational whole.
- Disturbance / variety regulated: Current resource or workload competition.
- Decisive decision or feedback right: No ongoing whole-system current decision path.
- Decision owner: Caller configures limits and operator controls its own interaction.
- Supporting / enforcement mechanisms: Fixed steps, context estimates, per-call approval and interrupt.
- Closure path: These controls alter one turn's eligibility or outcome.
- Boundary reachability: Checked launch settings, inbox, plugin limits and chat controls.
- Why this is / is not agent-owned: Runtime enforces preselected budgets on a single loop without aggregate organizational discretion.
- Evidence: [tiny/core.py](https://github.com/nangong5421/tiny-harness/blob/6b9d306693a56c5763cdf553332b7e6ca4780fe5/tiny/core.py#L34-L110), [tiny/plugins.py](https://github.com/nangong5421/tiny-harness/blob/6b9d306693a56c5763cdf553332b7e6ca4780fe5/tiny/plugins.py#L78-L173), [tiny/__main__.py](https://github.com/nangong5421/tiny-harness/blob/6b9d306693a56c5763cdf553332b7e6ca4780fe5/tiny/__main__.py#L390-L460)
- Basis: structural
- Confidence: high
- Caveats: Operator input may redirect ordinary operations.

### Absence scope

- Surfaces inspected: [tiny/core.py](https://github.com/nangong5421/tiny-harness/blob/6b9d306693a56c5763cdf553332b7e6ca4780fe5/tiny/core.py#L34-L110), [tiny/plugins.py](https://github.com/nangong5421/tiny-harness/blob/6b9d306693a56c5763cdf553332b7e6ca4780fe5/tiny/plugins.py#L78-L173), [tiny/__main__.py](https://github.com/nangong5421/tiny-harness/blob/6b9d306693a56c5763cdf553332b7e6ca4780fe5/tiny/__main__.py#L390-L460)
- Plausible first-party paths checked: Checked launch settings, inbox, plugin limits and chat controls.
- Why no material first-party path remains: Runtime enforces preselected budgets on a single loop without aggregate organizational discretion.

## S3* — Complementary audit

- State: —
- Function: Complementary audit of an operational claim.
- Disturbance / variety regulated: An answer can overstate tool completion.
- Decisive decision or feedback right: No independent evidence or reviewer role linked to a current-control decision.
- Decision owner: The runtime logs normal dialogue and allows an embedding caller to install callbacks.
- Supporting / enforcement mechanisms: Chat JSONL, finish hook and tool trace example.
- Closure path: A supplied check may send a message back, but no first-party alternative evidence owner is configured.
- Boundary reachability: Checked existing plug-ins, sample logging, and finish hook execution.
- Why this is / is not agent-owned: Tracing records the ordinary path. Generic before_finish callbacks leave the audit function and owner to application composition.
- Evidence: [tiny/chats.py](https://github.com/nangong5421/tiny-harness/blob/6b9d306693a56c5763cdf553332b7e6ca4780fe5/tiny/chats.py), [tiny/core.py](https://github.com/nangong5421/tiny-harness/blob/6b9d306693a56c5763cdf553332b7e6ca4780fe5/tiny/core.py#L90-L110), [tiny/plugins.py](https://github.com/nangong5421/tiny-harness/blob/6b9d306693a56c5763cdf553332b7e6ca4780fe5/tiny/plugins.py), [README.md](https://github.com/nangong5421/tiny-harness/blob/6b9d306693a56c5763cdf553332b7e6ca4780fe5/README.md#L92-L107)
- Basis: structural
- Confidence: high
- Caveats: The built-in evidence supports downstream debugging.

### Absence scope

- Surfaces inspected: [tiny/chats.py](https://github.com/nangong5421/tiny-harness/blob/6b9d306693a56c5763cdf553332b7e6ca4780fe5/tiny/chats.py), [tiny/core.py](https://github.com/nangong5421/tiny-harness/blob/6b9d306693a56c5763cdf553332b7e6ca4780fe5/tiny/core.py#L90-L110), [tiny/plugins.py](https://github.com/nangong5421/tiny-harness/blob/6b9d306693a56c5763cdf553332b7e6ca4780fe5/tiny/plugins.py), [README.md](https://github.com/nangong5421/tiny-harness/blob/6b9d306693a56c5763cdf553332b7e6ca4780fe5/README.md#L92-L107)
- Plausible first-party paths checked: Checked existing plug-ins, sample logging, and finish hook execution.
- Why no material first-party path remains: Tracing records the ordinary path. Generic before_finish callbacks leave the audit function and owner to application composition.

## S4 — Outside-and-then intelligence

- State: —
- Function: Outside-and-then intelligence of the runtime.
- Disturbance / variety regulated: Provider context capacity and task context can change.
- Decisive decision or feedback right: No prospective capability option/choice entering current control.
- Decision owner: Caller selects a provider; deterministic context code handles request fit.
- Supporting / enforcement mechanisms: Tool result clipping, context estimates and provider usage.
- Closure path: Feedback updates the next prompt size within the task.
- Boundary reachability: Checked adaptive context limits and provider options.
- Why this is / is not agent-owned: Prompt fit estimates current available context for the active run. They do not model future external developments or return an adoption choice.
- Evidence: [tiny/plugins.py](https://github.com/nangong5421/tiny-harness/blob/6b9d306693a56c5763cdf553332b7e6ca4780fe5/tiny/plugins.py#L78-L173), [tiny/models.py](https://github.com/nangong5421/tiny-harness/blob/6b9d306693a56c5763cdf553332b7e6ca4780fe5/tiny/models.py#L92-L150), [tiny/__main__.py](https://github.com/nangong5421/tiny-harness/blob/6b9d306693a56c5763cdf553332b7e6ca4780fe5/tiny/__main__.py#L390-L430)
- Basis: structural
- Confidence: high
- Caveats: External callers can select a different deployment configuration.

### Absence scope

- Surfaces inspected: [tiny/plugins.py](https://github.com/nangong5421/tiny-harness/blob/6b9d306693a56c5763cdf553332b7e6ca4780fe5/tiny/plugins.py#L78-L173), [tiny/models.py](https://github.com/nangong5421/tiny-harness/blob/6b9d306693a56c5763cdf553332b7e6ca4780fe5/tiny/models.py#L92-L150), [tiny/__main__.py](https://github.com/nangong5421/tiny-harness/blob/6b9d306693a56c5763cdf553332b7e6ca4780fe5/tiny/__main__.py#L390-L430)
- Plausible first-party paths checked: Checked adaptive context limits and provider options.
- Why no material first-party path remains: Prompt fit estimates current available context for the active run. They do not model future external developments or return an adoption choice.

## S5 — Policy and identity

- State: —
- Function: Ultimate identity and policy decision of the runtime.
- Disturbance / variety regulated: A model action can conflict with the configured consent policy.
- Decisive decision or feedback right: No first-party organizational issue referral and returned policy change.
- Decision owner: Caller selects approval mode at launch and operator approves individual actions.
- Supporting / enforcement mechanisms: Risk decorators, approval hooks and mode selection.
- Closure path: Consent/denial returns to the current tool call and conversation.
- Boundary reachability: Checked mode initialization, input/approval processing and supported plugins.
- Why this is / is not agent-owned: Fixed launch policy and per-action consent define the current permission envelope. There is no operating route to resolve an ultimate policy dispute and change the mandate.
- Evidence: [tiny/risk.py](https://github.com/nangong5421/tiny-harness/blob/6b9d306693a56c5763cdf553332b7e6ca4780fe5/tiny/risk.py), [tiny/plugins.py](https://github.com/nangong5421/tiny-harness/blob/6b9d306693a56c5763cdf553332b7e6ca4780fe5/tiny/plugins.py#L17-L50), [tiny/__main__.py](https://github.com/nangong5421/tiny-harness/blob/6b9d306693a56c5763cdf553332b7e6ca4780fe5/tiny/__main__.py#L117-L154), [tiny/__main__.py](https://github.com/nangong5421/tiny-harness/blob/6b9d306693a56c5763cdf553332b7e6ca4780fe5/tiny/__main__.py#L391-L435)
- Basis: structural
- Confidence: high
- Caveats: The explicit full-auto prompt is launch-time authorization.

### Absence scope

- Surfaces inspected: [tiny/risk.py](https://github.com/nangong5421/tiny-harness/blob/6b9d306693a56c5763cdf553332b7e6ca4780fe5/tiny/risk.py), [tiny/plugins.py](https://github.com/nangong5421/tiny-harness/blob/6b9d306693a56c5763cdf553332b7e6ca4780fe5/tiny/plugins.py#L17-L50), [tiny/__main__.py](https://github.com/nangong5421/tiny-harness/blob/6b9d306693a56c5763cdf553332b7e6ca4780fe5/tiny/__main__.py#L117-L154), [tiny/__main__.py](https://github.com/nangong5421/tiny-harness/blob/6b9d306693a56c5763cdf553332b7e6ca4780fe5/tiny/__main__.py#L391-L435)
- Plausible first-party paths checked: Checked mode initialization, input/approval processing and supported plugins.
- Why no material first-party path remains: Fixed launch policy and per-action consent define the current permission envelope. There is no operating route to resolve an ultimate policy dispute and change the mandate.

## Recursion

One agent loop per conversation. Individual tool functions and parallel actions serve that loop.

## Variety and escalation

Parallel-safe calls may execute together; other tools are sequenced. Risk annotations bind configured permissions, and denied or failed calls are rendered as tool results. The loop stops at completion, configured limits, interruption or error.

## Evidence gaps

Eight pinned candidate test functions passed directly offline, covering results/errors, interrupted-model state, finish-hook feedback, history integrity, refusal, context, output bounds and loopback OpenAI-compatible exchange. Full pytest/TUI matrix and a live model were not executed.
