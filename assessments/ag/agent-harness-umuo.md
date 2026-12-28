---
harness_id: agent-harness-umuo
project_name: Agent Harness (umuo)
repository: https://github.com/umuo/agent-harness
review_ref: 75fdbfc936753fb54b3d43b4f7ac512cdb0bb045
reviewed_at: 2026-12-28
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.10
profile_version: 0.2.4
assessment_procedure_version: 0.3.10
status: included
autonomy_s1: A
autonomy_s2: C
autonomy_s3: —
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---

# Agent Harness (umuo)

## Review boundary

- System in focus: The distributed Python harness package and its supported local agent runtime.
- Purpose and identity: Run model-guided conversation and configured tools, including typed results, streaming and retry behavior.
- Relevant environment: A configured OpenAI-compatible provider, operator or embedding app, and registered local tools.
- Standard-distribution boundary: The wheel-packaged loop/provider/registry/retry modules and supported CLI examples exercising that runtime.
- Credited operating / distribution surfaces: Real configured provider or scripted offline test mode, streaming and non-streaming paths, optional explicitly shared rate limiter.
- Adjacent first-party surfaces excluded from ownership: Provider internals, tests and documentation generators, external application orchestration, and later roadmap stages.
- First-party operating / deployment modes considered: Interactive streaming example, tool example, retry demos, distinct agents with a shared retry object, and the same public Python APIs for an embedding app.
- Recursion level: One harness assembly consisting of configured Agent instances, each with a separate run and local request/observation state. A shared limiter can couple instances inside one process.
- Reviewed revision: 75fdbfc936753fb54b3d43b4f7ac512cdb0bb045
- Observation date: 2026-12-28
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.10
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.10

## Repository architecture

The package ships Agent definitions, request state and result models, an OpenAI-compatible provider, typed tool registry and retry stream. The build configuration packages the actual first-party implementation. [pyproject.toml](https://github.com/umuo/agent-harness/blob/75fdbfc936753fb54b3d43b4f7ac512cdb0bb045/pyproject.toml), [src/harness/loop.py](https://github.com/umuo/agent-harness/blob/75fdbfc936753fb54b3d43b4f7ac512cdb0bb045/src/harness/loop.py), [src/harness/providers/openai_compat.py](https://github.com/umuo/agent-harness/blob/75fdbfc936753fb54b3d43b4f7ac512cdb0bb045/src/harness/providers/openai_compat.py), [src/harness/tools/registry.py](https://github.com/umuo/agent-harness/blob/75fdbfc936753fb54b3d43b4f7ac512cdb0bb045/src/harness/tools/registry.py), [src/harness/retry.py](https://github.com/umuo/agent-harness/blob/75fdbfc936753fb54b3d43b4f7ac512cdb0bb045/src/harness/retry.py).

## Operational model

A model chooses calls and may use their successful or error results to revise subsequent requests. Streaming and non-streaming reach the same loop. In a separate optional composition, agents share rate-limit state so a quota rejection in one run delays requests in another.

## S1 — Operations

- State: A
- Function: Conduct a tool-enabled conversation and produce a terminal result.
- Disturbance / variety regulated: User objectives, available actions and tool success/failure.
- Decisive decision or feedback right: Choose tool actions and arguments, use their results to retry, revise or answer.
- Decision owner: The configured model using the shipped Agent loop.
- Supporting / enforcement mechanisms: Runtime provider binding, typed registry, streaming/non-streaming parsing and per-run budgets.
- Closure path: Agent input → model request including tools → model choice → registry invocation → ToolResult appended to run state → subsequent model request.
- Boundary reachability: The supported interactive example binds a real model to shipped tools via the wheel-packaged loop; only provider selection and tools are supplied at setup.
- Why this is / is not agent-owned: The first-party runtime already provides action and observation closure. An embedding developer need not implement new loop authority.
- Evidence: [examples/s04_chat.py](https://github.com/umuo/agent-harness/blob/75fdbfc936753fb54b3d43b4f7ac512cdb0bb045/examples/s04_chat.py#L138-L180), [examples/s03_tools.py](https://github.com/umuo/agent-harness/blob/75fdbfc936753fb54b3d43b4f7ac512cdb0bb045/examples/s03_tools.py#L78-L128), [src/harness/loop.py](https://github.com/umuo/agent-harness/blob/75fdbfc936753fb54b3d43b4f7ac512cdb0bb045/src/harness/loop.py#L134-L179), [src/harness/loop.py](https://github.com/umuo/agent-harness/blob/75fdbfc936753fb54b3d43b4f7ac512cdb0bb045/src/harness/loop.py#L204-L348), [src/harness/tools/registry.py](https://github.com/umuo/agent-harness/blob/75fdbfc936753fb54b3d43b4f7ac512cdb0bb045/src/harness/tools/registry.py#L106-L181), [src/harness/providers/openai_compat.py](https://github.com/umuo/agent-harness/blob/75fdbfc936753fb54b3d43b4f7ac512cdb0bb045/src/harness/providers/openai_compat.py#L313-L401)
- Basis: structural
- Confidence: high
- Caveats: Offline scripted provider replays expected actions and corroborates mechanics; autonomous choice is grounded in the live provider wiring.

## S2 — Coordination

- State: C
- Function: Stabilize incompatible concurrent demand on a shared provider quota.
- Disturbance / variety regulated: Distinct live-configurable Agents can keep sending requests after one sees provider rate limiting.
- Decisive decision or feedback right: Select the shared provider/agent group and coordination policy; within it, provider feedback deterministically advances the shared cooldown.
- Decision owner: Embedding developer binds the Agents to a common Retryer or rate-limit state. Runtime owns timing enforcement; no autonomous coordination judgment is shipped.
- Supporting / enforcement mechanisms: Retry-After classification, monotonic cooldown and optional semaphore with a second wait after slot acquisition.
- Closure path: A rate-limit outcome in A advances shared cooldown; B waits on its next acquire, then dispatches when capacity is available.
- Boundary reachability: The shipped retry object is accepted by Agent in the same supported runtime. The example runs two separate agents concurrently and the wired test observes the delay.
- Why this is / is not agent-owned: This is a concrete disturbance-specific feedback relation. Construction is needed to select the participating S1 units and share quota authority.
- Evidence: [src/harness/retry.py](https://github.com/umuo/agent-harness/blob/75fdbfc936753fb54b3d43b4f7ac512cdb0bb045/src/harness/retry.py#L125-L214), [src/harness/retry.py](https://github.com/umuo/agent-harness/blob/75fdbfc936753fb54b3d43b4f7ac512cdb0bb045/src/harness/retry.py#L235-L311), [src/harness/loop.py](https://github.com/umuo/agent-harness/blob/75fdbfc936753fb54b3d43b4f7ac512cdb0bb045/src/harness/loop.py#L68-L95), [src/harness/loop.py](https://github.com/umuo/agent-harness/blob/75fdbfc936753fb54b3d43b4f7ac512cdb0bb045/src/harness/loop.py#L134-L166), [examples/s05_retry.py](https://github.com/umuo/agent-harness/blob/75fdbfc936753fb54b3d43b4f7ac512cdb0bb045/examples/s05_retry.py#L122-L143), [tests/test_retry.py](https://github.com/umuo/agent-harness/blob/75fdbfc936753fb54b3d43b4f7ac512cdb0bb045/tests/test_retry.py#L515-L565)
- Basis: structural
- Confidence: high
- Caveats: Default Agent instances have independent retry state. This is shared admission timing, with no autonomous arbitration of task priorities.

- Distinct S1 units: A and B have separate Agent/provider/run instances and objectives, sharing the retry object at composition.
- Inter-S1 disturbance: competing submissions through the same quota can continue overloading it after one run receives a 429.
- Attenuating coordination relation: documented shared Retryer / RateLimitState records the disturbance and restrains sibling dispatch via shared cooldown and optional concurrent slots.
- Feedback into subsequent S1 behaviour: B observes cooldown through request acquisition and delays its next provider call, as the bundled demonstration and pinned assertion illustrate.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: state advances specifically on rate-limit feedback from one operation and changes when another operation can send a request.

## S3 — Inside-and-now control

- State: —
- Function: Whole-system current control across operations.
- Disturbance / variety regulated: Competition for resources and current assignment/priority decisions among live agents.
- Decisive decision or feedback right: No current whole-system resource or accountability decision path identified.
- Decision owner: Embedding developer sets limits; runtime deterministically enforces them.
- Supporting / enforcement mechanisms: Per-run max turns and shared provider cooldown/semaphore.
- Closure path: Timing feedback changes when requests happen; no overall priority, commitment or resource reallocation choice was found.
- Boundary reachability: Checked shared retry policy, current accounting/events, loop limits and package inputs.
- Why this is / is not agent-owned: Provider throttle coordinates specific interference but exposes neither a whole-system current view nor a decisive shared resource tradeoff right.
- Evidence: [src/harness/loop.py](https://github.com/umuo/agent-harness/blob/75fdbfc936753fb54b3d43b4f7ac512cdb0bb045/src/harness/loop.py#L68-L126), [src/harness/loop.py](https://github.com/umuo/agent-harness/blob/75fdbfc936753fb54b3d43b4f7ac512cdb0bb045/src/harness/loop.py#L204-L348), [src/harness/retry.py](https://github.com/umuo/agent-harness/blob/75fdbfc936753fb54b3d43b4f7ac512cdb0bb045/src/harness/retry.py#L125-L214), [src/harness/events.py](https://github.com/umuo/agent-harness/blob/75fdbfc936753fb54b3d43b4f7ac512cdb0bb045/src/harness/events.py)
- Basis: structural
- Confidence: high
- Caveats: An embedding application could implement its own controller.

### Absence scope

- Surfaces inspected: [src/harness/loop.py](https://github.com/umuo/agent-harness/blob/75fdbfc936753fb54b3d43b4f7ac512cdb0bb045/src/harness/loop.py#L68-L126), [src/harness/loop.py](https://github.com/umuo/agent-harness/blob/75fdbfc936753fb54b3d43b4f7ac512cdb0bb045/src/harness/loop.py#L204-L348), [src/harness/retry.py](https://github.com/umuo/agent-harness/blob/75fdbfc936753fb54b3d43b4f7ac512cdb0bb045/src/harness/retry.py#L125-L214), [src/harness/events.py](https://github.com/umuo/agent-harness/blob/75fdbfc936753fb54b3d43b4f7ac512cdb0bb045/src/harness/events.py)
- Plausible first-party paths checked: Checked shared retry policy, current accounting/events, loop limits and package inputs.
- Why no material first-party path remains: Provider throttle coordinates specific interference but exposes neither a whole-system current view nor a decisive shared resource tradeoff right.

## S3* — Complementary audit

- State: —
- Function: Complementary audit of runtime claims.
- Disturbance / variety regulated: Trace may miss independent confirmation of tool results or operational effects.
- Decisive decision or feedback right: No alternate evidence path with independent reviewer judgment and control return in the package.
- Decision owner: Tool registry and event consumer trace ordinary operation.
- Supporting / enforcement mechanisms: Typed tool result, routine events, and offline development fixtures.
- Closure path: Events report answers and tool results to the caller; fixture assertions run outside the deployed loop.
- Boundary reachability: Checked the event stream, tool registry and provider tests for independent sampling and feedback.
- Why this is / is not agent-owned: Ordinary execution events and development tests are reachable evidence surfaces without an operative alternative audit cycle.
- Evidence: [src/harness/events.py](https://github.com/umuo/agent-harness/blob/75fdbfc936753fb54b3d43b4f7ac512cdb0bb045/src/harness/events.py), [src/harness/loop.py](https://github.com/umuo/agent-harness/blob/75fdbfc936753fb54b3d43b4f7ac512cdb0bb045/src/harness/loop.py#L256-L348), [src/harness/tools/registry.py](https://github.com/umuo/agent-harness/blob/75fdbfc936753fb54b3d43b4f7ac512cdb0bb045/src/harness/tools/registry.py#L106-L181), [tests/test_retry.py](https://github.com/umuo/agent-harness/blob/75fdbfc936753fb54b3d43b4f7ac512cdb0bb045/tests/test_retry.py)
- Basis: structural
- Confidence: high
- Caveats: Evidence can be independently evaluated by a separate host, excluded at this boundary.

### Absence scope

- Surfaces inspected: [src/harness/events.py](https://github.com/umuo/agent-harness/blob/75fdbfc936753fb54b3d43b4f7ac512cdb0bb045/src/harness/events.py), [src/harness/loop.py](https://github.com/umuo/agent-harness/blob/75fdbfc936753fb54b3d43b4f7ac512cdb0bb045/src/harness/loop.py#L256-L348), [src/harness/tools/registry.py](https://github.com/umuo/agent-harness/blob/75fdbfc936753fb54b3d43b4f7ac512cdb0bb045/src/harness/tools/registry.py#L106-L181), [tests/test_retry.py](https://github.com/umuo/agent-harness/blob/75fdbfc936753fb54b3d43b4f7ac512cdb0bb045/tests/test_retry.py)
- Plausible first-party paths checked: Checked the event stream, tool registry and provider tests for independent sampling and feedback.
- Why no material first-party path remains: Ordinary execution events and development tests are reachable evidence surfaces without an operative alternative audit cycle.

## S4 — Outside-and-then intelligence

- State: —
- Function: Outside-and-then adaptation of harness capability.
- Disturbance / variety regulated: Provider conditions and external needs may change.
- Decisive decision or feedback right: No prospective capability option/assessment and return cycle identified.
- Decision owner: Caller chooses model/provider and retry configuration.
- Supporting / enforcement mechanisms: Provider errors, retry classification, runtime usage and event stream.
- Closure path: Transient signals affect current timing and terminal behavior.
- Boundary reachability: Checked provider setup, rate-limit and retry branches, and runtime output.
- Why this is / is not agent-owned: Retry changes current dispatch and failure handling, without building external/future distinctions and options that enter whole-system current control.
- Evidence: [src/harness/providers/openai_compat.py](https://github.com/umuo/agent-harness/blob/75fdbfc936753fb54b3d43b4f7ac512cdb0bb045/src/harness/providers/openai_compat.py#L313-L401), [src/harness/retry.py](https://github.com/umuo/agent-harness/blob/75fdbfc936753fb54b3d43b4f7ac512cdb0bb045/src/harness/retry.py#L219-L319), [src/harness/loop.py](https://github.com/umuo/agent-harness/blob/75fdbfc936753fb54b3d43b4f7ac512cdb0bb045/src/harness/loop.py#L204-L348)
- Basis: structural
- Confidence: high
- Caveats: The retry convenience path does not learn runtime policy.

### Absence scope

- Surfaces inspected: [src/harness/providers/openai_compat.py](https://github.com/umuo/agent-harness/blob/75fdbfc936753fb54b3d43b4f7ac512cdb0bb045/src/harness/providers/openai_compat.py#L313-L401), [src/harness/retry.py](https://github.com/umuo/agent-harness/blob/75fdbfc936753fb54b3d43b4f7ac512cdb0bb045/src/harness/retry.py#L219-L319), [src/harness/loop.py](https://github.com/umuo/agent-harness/blob/75fdbfc936753fb54b3d43b4f7ac512cdb0bb045/src/harness/loop.py#L204-L348)
- Plausible first-party paths checked: Checked provider setup, rate-limit and retry branches, and runtime output.
- Why no material first-party path remains: Retry changes current dispatch and failure handling, without building external/future distinctions and options that enter whole-system current control.

## S5 — Policy and identity

- State: —
- Function: Ultimate identity and policy decision of an agent assembly.
- Disturbance / variety regulated: A request may conflict with registered tools, limits or a caller's mandate.
- Decisive decision or feedback right: No identity/policy dispute and returned governing decision in the shipped package.
- Decision owner: Developer and callers supply configuration and inputs.
- Supporting / enforcement mechanisms: Agent/tool configuration, type validation and run limits.
- Closure path: Configuration is read at construction; a call failure is handled in the current request.
- Boundary reachability: Checked Agent constructor, call/execute gates and the single-run CLI.
- Why this is / is not agent-owned: Host configuration provides rules; no operative path carries an ultimate-policy matter to a legitimate authority and changes future behavior.
- Evidence: [src/harness/loop.py](https://github.com/umuo/agent-harness/blob/75fdbfc936753fb54b3d43b4f7ac512cdb0bb045/src/harness/loop.py#L68-L95), [src/harness/loop.py](https://github.com/umuo/agent-harness/blob/75fdbfc936753fb54b3d43b4f7ac512cdb0bb045/src/harness/loop.py#L134-L179), [examples/s04_chat.py](https://github.com/umuo/agent-harness/blob/75fdbfc936753fb54b3d43b4f7ac512cdb0bb045/examples/s04_chat.py#L138-L185), [src/harness/tools/registry.py](https://github.com/umuo/agent-harness/blob/75fdbfc936753fb54b3d43b4f7ac512cdb0bb045/src/harness/tools/registry.py#L106-L181)
- Basis: structural
- Confidence: high
- Caveats: The permission handling TODO is not a shipped policy mode.

### Absence scope

- Surfaces inspected: [src/harness/loop.py](https://github.com/umuo/agent-harness/blob/75fdbfc936753fb54b3d43b4f7ac512cdb0bb045/src/harness/loop.py#L68-L95), [src/harness/loop.py](https://github.com/umuo/agent-harness/blob/75fdbfc936753fb54b3d43b4f7ac512cdb0bb045/src/harness/loop.py#L134-L179), [examples/s04_chat.py](https://github.com/umuo/agent-harness/blob/75fdbfc936753fb54b3d43b4f7ac512cdb0bb045/examples/s04_chat.py#L138-L185), [src/harness/tools/registry.py](https://github.com/umuo/agent-harness/blob/75fdbfc936753fb54b3d43b4f7ac512cdb0bb045/src/harness/tools/registry.py#L106-L181)
- Plausible first-party paths checked: Checked Agent constructor, call/execute gates and the single-run CLI.
- Why no material first-party path remains: Host configuration provides rules; no operative path carries an ultimate-policy matter to a legitimate authority and changes future behavior.

## Recursion

One harness assembly consisting of configured Agent instances, each with a separate run and local request/observation state. A shared limiter can couple instances inside one process.

## Variety and escalation

Max turns, argument validation, runtime retry policy, provider error classification and configurable shared cooldown attenuate operational variety. The model receives tool errors and may adjust. A shared semaphore is enforcement, and the shared rate limit path is specifically an inter-run coordination constructor.

## Evidence gaps

Pinned offline tool and retry demos ran successfully under the available Python 3.12.3, httpx 0.28.1 and Pydantic 2.13.5. The full pytest run under declared-dependency versions could not be exercised in that environment: pytest and the pip bootstrap were absent. Reviewed the pinned sibling-agent test source and did not call a live provider. GitHub license metadata reported NOASSERTION.
