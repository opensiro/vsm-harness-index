---
harness_id: casm
project_name: casm
repository: https://github.com/michaloo/casm
review_ref: 5249830a052bc373e12d9719e14008f4ca72d962
reviewed_at: 2026-12-01
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: —
autonomy_s3: C(P)
autonomy_s3_star: ?
autonomy_s4: —
autonomy_s5: —
---

# casm

## Review boundary

- System in focus: installed casm server with registered project coding agents, clients and optional peers.
- Purpose and identity: host and supervise durable provider coding sessions and their messages across machines.
- Relevant environment: project folders, operator tasks, provider models/limits, peer servers and tool permission requests.
- Standard-distribution boundary: Node server, CLI, web client and supported Claude/Codex/OpenCode/pi adapters; external providers' undocumented capabilities are not borrowed.
- Credited operating / distribution surfaces: provider session launch/resume, injected agent prompt, native CLI/RPC for queues, status, usage, intervention and schedules.
- Adjacent first-party surfaces excluded from ownership: test fixtures, CI/release and repository contributor organization.
- First-party operating / deployment modes considered: self-hosted CLI/web, agent-origin commands, optional peer hosts, provider review and permission modes.
- Recursion level: deployed host/project portfolio, with child coding sessions; peer host independent custody.
- Reviewed revision: 5249830a052bc373e12d9719e14008f4ca72d962
- Observation date: 2026-12-01
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The server persists agent configuration, queues, schedules and provider limits in SQLite while native providers keep transcripts. RPC agent creation starts a configured provider turn; adapters normalize results. The same CLI runs inside an agent with attributed identity and parent link. Host-level prompt teaches spawn, follow-up, steering, permission response, schedules and queue cancellation. Web/CLI expose current states and interventions; peer routing is one-hop. See [packages/server/src/agents.ts](https://github.com/michaloo/casm/blob/5249830a052bc373e12d9719e14008f4ca72d962/packages/server/src/agents.ts), [packages/server/src/methods.ts](https://github.com/michaloo/casm/blob/5249830a052bc373e12d9719e14008f4ca72d962/packages/server/src/methods.ts), [packages/server/src/agent-prompt.ts](https://github.com/michaloo/casm/blob/5249830a052bc373e12d9719e14008f4ca72d962/packages/server/src/agent-prompt.ts), [docs/concepts.md](https://github.com/michaloo/casm/blob/5249830a052bc373e12d9719e14008f4ca72d962/docs/concepts.md).

## Operational model

Provider coding models produce local operational outcomes in project folders. Each agent can start a child and act through shared CLI. Operators can inspect and intervene across current agents; composing a standing agent supervisor requires assigning its portfolio mandate and feedback loop. Queue/resource limit enforcement is deterministic. No workflow or task board is imposed.

## S1 — Operations

- State: A
- Function: Perform repository tasks through configured native coding-agent sessions.
- Disturbance / variety regulated: Changing user tasks, code and tool observations.
- Decisive decision or feedback right: Provider model selects local actions and revises against results.
- Decision owner: Configured coding agent.
- Supporting / enforcement mechanisms: Server provider adapter, session resume, queued input, transcript normalization.
- Closure path: Provider executes turns and returns results through native history and event stream; subsequent messages continue session.
- Boundary reachability: agent.create starts real provider session with prompt; openSession invokes provider.open with native resume ID; no custom developer loop required.
- Why this is / is not agent-owned: Without model there is no discretionary coding work.
- Evidence: [packages/server/src/methods.ts#L206-L230](https://github.com/michaloo/casm/blob/5249830a052bc373e12d9719e14008f4ca72d962/packages/server/src/methods.ts#L206-L230); [packages/server/src/agents.ts#L519-L565](https://github.com/michaloo/casm/blob/5249830a052bc373e12d9719e14008f4ca72d962/packages/server/src/agents.ts#L519-L565); [packages/server/src/agents.ts#L652-L673](https://github.com/michaloo/casm/blob/5249830a052bc373e12d9719e14008f4ca72d962/packages/server/src/agents.ts#L652-L673); [packages/server/src/providers/claude.ts](https://github.com/michaloo/casm/blob/5249830a052bc373e12d9719e14008f4ca72d962/packages/server/src/providers/claude.ts); [docs/concepts.md](https://github.com/michaloo/casm/blob/5249830a052bc373e12d9719e14008f4ca72d962/docs/concepts.md).
- Basis: structural.
- Confidence: medium.
- Caveats: External installed provider and account are prerequisites.

## S2 — Coordination

- State: —
- Function: No supplied conflict-specific inter-S1 coordination loop established.
- Disturbance / variety regulated: Parallel agents share project folders and provider accounts.
- Decisive decision or feedback right: No shipped actor/path for allocating conflicting file scopes or resolving inter-agent work collisions found.
- Decision owner: None established.
- Supporting / enforcement mechanisms: FIFO per agent, steering, attributed messages, shared provider-limit gates, optional cwd.
- Closure path: Not applicable.
- Why this is / is not agent-owned: Queue order protects one agent's input; provider-limit deferral protects a current shared resource. Neither establishes mutual inter-S1 adjustment against a specific operational collision.
- Evidence: [packages/server/src/agents.ts#L519-L565](https://github.com/michaloo/casm/blob/5249830a052bc373e12d9719e14008f4ca72d962/packages/server/src/agents.ts#L519-L565); [packages/server/src/agent-prompt.ts](https://github.com/michaloo/casm/blob/5249830a052bc373e12d9719e14008f4ca72d962/packages/server/src/agent-prompt.ts); [packages/server/src/methods.ts](https://github.com/michaloo/casm/blob/5249830a052bc373e12d9719e14008f4ca72d962/packages/server/src/methods.ts); [docs/concepts.md](https://github.com/michaloo/casm/blob/5249830a052bc373e12d9719e14008f4ca72d962/docs/concepts.md); [README.md](https://github.com/michaloo/casm/blob/5249830a052bc373e12d9719e14008f4ca72d962/README.md).
- Basis: structural.
- Confidence: medium.
- Caveats: Provider-native subagents not assumed to close casm-level coordination.

### Absence scope

- Surfaces inspected: Agent prompt, agent queue/send, project folder model, schedules, provider-limit and peer routing documentation.
- Plausible first-party paths checked: Concurrent children, worktree cwd, FIFO, skip-if-busy, global provider availability and project AGENTS.md CAS.
- Why no material first-party path remains: Casm explicitly supplies no worktree/task-board workflow. Caller must design conflicting work partition; AGENTS.md CAS protects one config-file edit and queue gates do not coordinate distinct operational units.

## S3 — Inside-and-now control

- State: C(P)
- Function: Current portfolio supervision and intervention across registered coding agents.
- Disturbance / variety regulated: Blocked, failed or limited sessions, queued commitments, resource scarcity.
- Decisive decision or feedback right: Select which pending commitment to cancel/steer/retry and which blocked agent to unblock or interrupt.
- Decision owner: Composed supervising agent in constructor mode; legitimate host operator in supported parent mode.
- Supporting / enforcement mechanisms: Agent list, pending.list, provider limits/usage, questions/permissions, interrupt, steer and cancel RPC/CLI.
- Closure path: Supervisor or operator chooses intervention; server alters pending queue, resumes a blocked tool or steers/stops active turn.
- Boundary reachability: Native host prompt and CLI explicitly expose current agent status, pending work, limits, and unblock/cancel controls to agents and operator; no custom transport required.
- Why this is / is not agent-owned: Runtime does not choose which portfolio commitments to prioritize; standing agent supervisor mandate/current regulation loop requires composition, while operator owns native current decisions.
- Whole-system current view: host/project agent roster with status, global pending and blocked list, provider limits and per-agent usage; peer views scoped to selected host.
- Current-control decision scope: pending commitment cancellation/steering, interruption, recovery and permission/question response across current portfolio.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`C`) | Composed supervisor model | Current pending/blocked/limit state | Native control commands change queues or unblock work; developer must supply ongoing mandate | [packages/server/src/agent-prompt.ts](https://github.com/michaloo/casm/blob/5249830a052bc373e12d9719e14008f4ca72d962/packages/server/src/agent-prompt.ts); [packages/server/src/methods.ts](https://github.com/michaloo/casm/blob/5249830a052bc373e12d9719e14008f4ca72d962/packages/server/src/methods.ts) |
| Parent (`P`) | Host operator | Portfolio status and resource/commitment issue | CLI/web intervention changes current operations | [docs/concepts.md](https://github.com/michaloo/casm/blob/5249830a052bc373e12d9719e14008f4ca72d962/docs/concepts.md); [packages/server/src/methods.ts](https://github.com/michaloo/casm/blob/5249830a052bc373e12d9719e14008f4ca72d962/packages/server/src/methods.ts) |
- Evidence: [packages/server/src/agent-prompt.ts](https://github.com/michaloo/casm/blob/5249830a052bc373e12d9719e14008f4ca72d962/packages/server/src/agent-prompt.ts); [packages/server/src/methods.ts#L206-L310](https://github.com/michaloo/casm/blob/5249830a052bc373e12d9719e14008f4ca72d962/packages/server/src/methods.ts#L206-L310); [packages/server/src/agents.ts#L519-L565](https://github.com/michaloo/casm/blob/5249830a052bc373e12d9719e14008f4ca72d962/packages/server/src/agents.ts#L519-L565); [packages/cli/src/main.ts](https://github.com/michaloo/casm/blob/5249830a052bc373e12d9719e14008f4ca72d962/packages/cli/src/main.ts); [docs/concepts.md](https://github.com/michaloo/casm/blob/5249830a052bc373e12d9719e14008f4ca72d962/docs/concepts.md).
- Basis: structural.
- Confidence: medium.
- Caveats: No packaged persistent model supervisor assigned authority over whole host; automatic limit deferral not credited as autonomy.

## S3* — Complementary audit

- State: ?
- Function: Complementary audit candidate via native provider review and separate transcript access; independent claim-to-control path not established.
- Disturbance / variety regulated: Potential inaccurate work/approval reports.
- Decisive decision or feedback right: Unresolved: whether native Codex review mode exposes sufficiently independent evidence and a returned audit decision at the casm boundary.
- Decision owner: Not established.
- Supporting / enforcement mechanisms: Codex review/start, history, normalized review notifications; separate agents can read files.
- Closure path: No demonstrated standard closure from reviewer judgment into producer correction.
- Why this is / is not agent-owned: Auto-approval review concerns permission before action, not audit of achieved outcome. Native review invocation is a shipped plausible path, but provider internals and independent feedback were not established.
- Evidence: [packages/server/src/providers/codex.ts#L1251-L1254](https://github.com/michaloo/casm/blob/5249830a052bc373e12d9719e14008f4ca72d962/packages/server/src/providers/codex.ts#L1251-L1254); [packages/server/src/providers/codex-reviews.ts](https://github.com/michaloo/casm/blob/5249830a052bc373e12d9719e14008f4ca72d962/packages/server/src/providers/codex-reviews.ts); [packages/server/src/methods.ts](https://github.com/michaloo/casm/blob/5249830a052bc373e12d9719e14008f4ca72d962/packages/server/src/methods.ts); [docs/concepts.md](https://github.com/michaloo/casm/blob/5249830a052bc373e12d9719e14008f4ca72d962/docs/concepts.md).
- Basis: structural.
- Confidence: medium.
- Caveats: Use unknown rather than no-path because the explicit provider review mode is materially relevant and unresolved.

## S4 — Outside-and-then intelligence

- State: —
- Function: No distinct outside-and-future adaptation loop established.
- Disturbance / variety regulated: Potential future provider capability or project needs.
- Decisive decision or feedback right: No shipped adaptation judgment and return path found.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Schedules, provider catalog/limits, MCP reconnect and manual config changes.
- Closure path: Not applicable.
- Why this is / is not agent-owned: Schedules trigger work and current failure recovery, not an external prospective option-generation and adoption loop.
- Evidence: [packages/server/src/schedules.ts](https://github.com/michaloo/casm/blob/5249830a052bc373e12d9719e14008f4ca72d962/packages/server/src/schedules.ts); [packages/server/src/agents.ts](https://github.com/michaloo/casm/blob/5249830a052bc373e12d9719e14008f4ca72d962/packages/server/src/agents.ts); [packages/server/src/agent-prompt.ts](https://github.com/michaloo/casm/blob/5249830a052bc373e12d9719e14008f4ca72d962/packages/server/src/agent-prompt.ts); [docs/concepts.md](https://github.com/michaloo/casm/blob/5249830a052bc373e12d9719e14008f4ca72d962/docs/concepts.md); [docs/mcp-controls.md](https://github.com/michaloo/casm/blob/5249830a052bc373e12d9719e14008f4ca72d962/docs/mcp-controls.md).
- Basis: structural.
- Confidence: medium.
- Caveats: A custom scheduled research agent is possible but not first-party S4.

### Absence scope

- Surfaces inspected: Schedule creation and dispatch, model/limit views, provider configuration, MCP controls and native agent prompt.
- Plausible first-party paths checked: Periodic monitoring, limit reset, reconnect, configuration refresh and manual future schedule creation.
- Why no material first-party path remains: These supply generic future task triggers, provider availability recovery and configuration; no specific environment-model-to-adaptation adoption loop is packaged.

## S5 — Policy and identity

- State: —
- Function: No supplied ultimate-policy issue resolution path established.
- Disturbance / variety regulated: Standing rules, permission modes and operator configuration.
- Decisive decision or feedback right: No dedicated proposal/escalation-to-authoritative ultimate-policy return found.
- Decision owner: None established at assessed boundary.
- Supporting / enforcement mechanisms: Host agent prompt edit/reset, project AGENTS.md edit with digest check, provider mode and token controls.
- Closure path: Not applicable.
- Why this is / is not agent-owned: Static or editable rules and generic permission approvals are not an identity decision loop; sender identity is attribution, not authority.
- Evidence: [packages/server/src/agent-prompt.ts](https://github.com/michaloo/casm/blob/5249830a052bc373e12d9719e14008f4ca72d962/packages/server/src/agent-prompt.ts); [packages/server/src/project-details.ts](https://github.com/michaloo/casm/blob/5249830a052bc373e12d9719e14008f4ca72d962/packages/server/src/project-details.ts); [packages/server/src/methods.ts](https://github.com/michaloo/casm/blob/5249830a052bc373e12d9719e14008f4ca72d962/packages/server/src/methods.ts); [docs/concepts.md](https://github.com/michaloo/casm/blob/5249830a052bc373e12d9719e14008f4ca72d962/docs/concepts.md); [docs/message-provenance.md](https://github.com/michaloo/casm/blob/5249830a052bc373e12d9719e14008f4ca72d962/docs/message-provenance.md).
- Basis: structural.
- Confidence: medium.
- Caveats: Operator config controls are real but do not alone establish S5 closure.

### Absence scope

- Surfaces inspected: Host prompt and project rules editor, message provenance, permission/question responses, host settings and CLI.
- Plausible first-party paths checked: Editable standing prompt, rule CAS, tool permissions and owner input.
- Why no material first-party path remains: No function-specific ultimate-policy proposal or disputed standing authority route with returned binding decision identified; prompts can be edited directly and ordinary tool requests are operational.

## Recursion

Provider subagents and full casm child agents are distinct. Child links record provenance across hosts; no full six-function profile inferred for children.

## Variety and escalation

Pending queues, retry and limit resets, question/permission waits, steer and notify absorb current disturbances. No separate algedonic channel asserted.

## Evidence gaps

Static pinned source only, not live provider runs or independent secondary review. Codex native review implementation and its independent artifact-to-correction closure remain unresolved (S3* unknown). No external provider internals treated as casm-owned. Agent supervisor must be composed; no automatic whole-host agent controller claimed.
