---
harness_id: coding-agent-harness-ismailcelik
project_name: Coding Agent Harness (ismailcelik)
repository: https://github.com/ismailcelik-tr/coding-agent-harness
review_ref: 056d60a6ca277c5252f7607e0c7e3f6766b7128d
reviewed_at: 2026-12-29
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

# Coding Agent Harness (ismailcelik)

## Review boundary

- System in focus: The TypeScript coding/browser harness and local frontends.
- Purpose and identity: Complete coding or browser tasks with bounded model tool actions and human permission gates.
- Relevant environment: Local project, browser, operator and an Anthropic-compatible model server.
- Standard-distribution boundary: First-party CLI, browser and coding registries, local web server, model loop and phase runner.
- Credited operating / distribution surfaces: Terminal coding, terminal browsing and local web coding.
- Adjacent first-party surfaces excluded from ownership: Provider internals, Playwright internals and development-only fixtures.
- First-party operating / deployment modes considered: Coding/browser domain selection plus optional model-selected sequential phases, with common runtime.
- Recursion level: One lead per conversation; phase agents have isolated messages but share the operation's domain and authorization frontend.
- Reviewed revision: 056d60a6ca277c5252f7607e0c7e3f6766b7128d
- Observation date: 2026-12-29
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.10
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.10

## Repository architecture

The CLI or session route binds a domain to the same lead loop, including a phase tool. Tool responses and events feed the conversation and persistent transcript. The coding domain supplies project context and a local registry. [harness.ts](https://github.com/ismailcelik-tr/coding-agent-harness/blob/056d60a6ca277c5252f7607e0c7e3f6766b7128d/harness.ts), [agent.ts](https://github.com/ismailcelik-tr/coding-agent-harness/blob/056d60a6ca277c5252f7607e0c7e3f6766b7128d/agent.ts), [phases.ts](https://github.com/ismailcelik-tr/coding-agent-harness/blob/056d60a6ca277c5252f7607e0c7e3f6766b7128d/phases.ts), [coding.ts](https://github.com/ismailcelik-tr/coding-agent-harness/blob/056d60a6ca277c5252f7607e0c7e3f6766b7128d/coding.ts#L191-L216), [session.ts](https://github.com/ismailcelik-tr/coding-agent-harness/blob/056d60a6ca277c5252f7607e0c7e3f6766b7128d/session.ts).

## Operational model

A model streams a response and tool calls through the shipped loop. The permission gate holds sensitive actions for the operator. A lead can invoke a phase with an empty message history and receives its short note as a tool result.

## S1 — Operations

- State: A
- Function: Complete model-directed coding and browser requests.
- Disturbance / variety regulated: Task variety, project and page information, and failed actions.
- Decisive decision or feedback right: Choose tools and phase calls and decide subsequent actions or answer.
- Decision owner: The configured model invoked through runAgent.
- Supporting / enforcement mechanisms: First-party registries, streamed provider results, gate callbacks, budget and transcripts.
- Closure path: Tool use → runTools and gating → tool results in conversation → next model call.
- Boundary reachability: CLI coding/browser and web coding bind that loop directly. The safe read path operates without a human decision at each step.
- Why this is / is not agent-owned: Provider returns choices consumed by the first-party runtime, which feeds actual observations into subsequent turns.
- Evidence: [harness.ts](https://github.com/ismailcelik-tr/coding-agent-harness/blob/056d60a6ca277c5252f7607e0c7e3f6766b7128d/harness.ts), [agent.ts](https://github.com/ismailcelik-tr/coding-agent-harness/blob/056d60a6ca277c5252f7607e0c7e3f6766b7128d/agent.ts#L41-L125), [phases.ts](https://github.com/ismailcelik-tr/coding-agent-harness/blob/056d60a6ca277c5252f7607e0c7e3f6766b7128d/phases.ts), [session.ts](https://github.com/ismailcelik-tr/coding-agent-harness/blob/056d60a6ca277c5252f7607e0c7e3f6766b7128d/session.ts#L79-L111), [coding.ts](https://github.com/ismailcelik-tr/coding-agent-harness/blob/056d60a6ca277c5252f7607e0c7e3f6766b7128d/coding.ts#L105-L191), [browser.ts](https://github.com/ismailcelik-tr/coding-agent-harness/blob/056d60a6ca277c5252f7607e0c7e3f6766b7128d/browser.ts#L81-L156)
- Basis: structural
- Confidence: high
- Caveats: Writes, shell, and browser input actions can require permission.

## S2 — Coordination

- State: —
- Function: Stabilization between operational units.
- Disturbance / variety regulated: Potential conflicts between tasks in a shared project or browser.
- Decisive decision or feedback right: No distinct inter-unit adjustment based on a specific interaction disturbance was found.
- Decision owner: The lead selects phase brief and next sequencing.
- Supporting / enforcement mechanisms: Fresh per-phase conversations, shared gate, serial calls and short returned notes.
- Closure path: The lead reads notes and may retry its task phase.
- Boundary reachability: Checked run_phase, independent web sessions and shared tool registries.
- Why this is / is not agent-owned: The path delegates and sequences task parts, without a separate relation that observes and attenuates interference among units.
- Evidence: [phases.ts](https://github.com/ismailcelik-tr/coding-agent-harness/blob/056d60a6ca277c5252f7607e0c7e3f6766b7128d/phases.ts), [phases.test.ts](https://github.com/ismailcelik-tr/coding-agent-harness/blob/056d60a6ca277c5252f7607e0c7e3f6766b7128d/phases.test.ts), [agent.ts](https://github.com/ismailcelik-tr/coding-agent-harness/blob/056d60a6ca277c5252f7607e0c7e3f6766b7128d/agent.ts#L108-L125), [session.ts](https://github.com/ismailcelik-tr/coding-agent-harness/blob/056d60a6ca277c5252f7607e0c7e3f6766b7128d/session.ts)
- Basis: structural
- Confidence: high
- Caveats: A new context for a worker is separation of conversation, not separate workspace ownership.

### Absence scope

- Surfaces inspected: [phases.ts](https://github.com/ismailcelik-tr/coding-agent-harness/blob/056d60a6ca277c5252f7607e0c7e3f6766b7128d/phases.ts), [phases.test.ts](https://github.com/ismailcelik-tr/coding-agent-harness/blob/056d60a6ca277c5252f7607e0c7e3f6766b7128d/phases.test.ts), [agent.ts](https://github.com/ismailcelik-tr/coding-agent-harness/blob/056d60a6ca277c5252f7607e0c7e3f6766b7128d/agent.ts#L108-L125), [session.ts](https://github.com/ismailcelik-tr/coding-agent-harness/blob/056d60a6ca277c5252f7607e0c7e3f6766b7128d/session.ts)
- Plausible first-party paths checked: Checked run_phase, independent web sessions and shared tool registries.
- Why no material first-party path remains: The path delegates and sequences task parts, without a separate relation that observes and attenuates interference among units.

## S3 — Inside-and-now control

- State: —
- Function: Current control across the deployed whole.
- Disturbance / variety regulated: Concurrent work and resource contention.
- Decisive decision or feedback right: No system-wide resource and accountability decision/return established.
- Decision owner: The lead plans one user task; operator controls individual tool authorizations.
- Supporting / enforcement mechanisms: Per-run budgets, session running state, local HTTP dispatch.
- Closure path: Per-session or phase events affect that task and its subsequent turn.
- Boundary reachability: Checked run limits, lead notes and session/server control surface.
- Why this is / is not agent-owned: There is no aggregate obligation or resource arbitration loop across running tasks in the shipped modes.
- Evidence: [guardrails.ts](https://github.com/ismailcelik-tr/coding-agent-harness/blob/056d60a6ca277c5252f7607e0c7e3f6766b7128d/guardrails.ts#L33-L63), [agent.ts](https://github.com/ismailcelik-tr/coding-agent-harness/blob/056d60a6ca277c5252f7607e0c7e3f6766b7128d/agent.ts#L41-L125), [phases.ts](https://github.com/ismailcelik-tr/coding-agent-harness/blob/056d60a6ca277c5252f7607e0c7e3f6766b7128d/phases.ts), [server.ts](https://github.com/ismailcelik-tr/coding-agent-harness/blob/056d60a6ca277c5252f7607e0c7e3f6766b7128d/server.ts#L67-L101), [session.ts](https://github.com/ismailcelik-tr/coding-agent-harness/blob/056d60a6ca277c5252f7607e0c7e3f6766b7128d/session.ts#L79-L111)
- Basis: structural
- Confidence: high
- Caveats: Budget enforcement has no discretionary whole-system owner here.

### Absence scope

- Surfaces inspected: [guardrails.ts](https://github.com/ismailcelik-tr/coding-agent-harness/blob/056d60a6ca277c5252f7607e0c7e3f6766b7128d/guardrails.ts#L33-L63), [agent.ts](https://github.com/ismailcelik-tr/coding-agent-harness/blob/056d60a6ca277c5252f7607e0c7e3f6766b7128d/agent.ts#L41-L125), [phases.ts](https://github.com/ismailcelik-tr/coding-agent-harness/blob/056d60a6ca277c5252f7607e0c7e3f6766b7128d/phases.ts), [server.ts](https://github.com/ismailcelik-tr/coding-agent-harness/blob/056d60a6ca277c5252f7607e0c7e3f6766b7128d/server.ts#L67-L101), [session.ts](https://github.com/ismailcelik-tr/coding-agent-harness/blob/056d60a6ca277c5252f7607e0c7e3f6766b7128d/session.ts#L79-L111)
- Plausible first-party paths checked: Checked run limits, lead notes and session/server control surface.
- Why no material first-party path remains: There is no aggregate obligation or resource arbitration loop across running tasks in the shipped modes.

## S3* — Complementary audit

- State: —
- Function: Complementary audit of an operational claim.
- Disturbance / variety regulated: A task completion report may diverge from actual changes.
- Decisive decision or feedback right: No separate independent reviewer and alternate control feedback path is bound.
- Decision owner: Phase model reports the result of its assigned work; operator sees ordinary trace.
- Supporting / enforcement mechanisms: Phase notes and append-only transcript.
- Closure path: The lead receives a phase's ordinary report and may retry.
- Boundary reachability: Checked phase isolation, events and transcript for complementary access and role separation.
- Why this is / is not agent-owned: The phase does the work it reports on, and no separate reviewer judgment is wired into control.
- Evidence: [phases.ts](https://github.com/ismailcelik-tr/coding-agent-harness/blob/056d60a6ca277c5252f7607e0c7e3f6766b7128d/phases.ts), [phases.test.ts](https://github.com/ismailcelik-tr/coding-agent-harness/blob/056d60a6ca277c5252f7607e0c7e3f6766b7128d/phases.test.ts), [events.ts](https://github.com/ismailcelik-tr/coding-agent-harness/blob/056d60a6ca277c5252f7607e0c7e3f6766b7128d/events.ts), [transcript.ts](https://github.com/ismailcelik-tr/coding-agent-harness/blob/056d60a6ca277c5252f7607e0c7e3f6766b7128d/transcript.ts)
- Basis: structural
- Confidence: high
- Caveats: History isolation alone supplies no independent audit role.

### Absence scope

- Surfaces inspected: [phases.ts](https://github.com/ismailcelik-tr/coding-agent-harness/blob/056d60a6ca277c5252f7607e0c7e3f6766b7128d/phases.ts), [phases.test.ts](https://github.com/ismailcelik-tr/coding-agent-harness/blob/056d60a6ca277c5252f7607e0c7e3f6766b7128d/phases.test.ts), [events.ts](https://github.com/ismailcelik-tr/coding-agent-harness/blob/056d60a6ca277c5252f7607e0c7e3f6766b7128d/events.ts), [transcript.ts](https://github.com/ismailcelik-tr/coding-agent-harness/blob/056d60a6ca277c5252f7607e0c7e3f6766b7128d/transcript.ts)
- Plausible first-party paths checked: Checked phase isolation, events and transcript for complementary access and role separation.
- Why no material first-party path remains: The phase does the work it reports on, and no separate reviewer judgment is wired into control.

## S4 — Outside-and-then intelligence

- State: —
- Function: External/prospective capability adaptation.
- Disturbance / variety regulated: Changing provider, tool or environment conditions.
- Decisive decision or feedback right: No path creates future-oriented capability options and forwards them into current control.
- Decision owner: Developer selects provider and tools; model applies them within task.
- Supporting / enforcement mechanisms: Browser reads, coding context and compaction.
- Closure path: New information affects the current model exchange only.
- Boundary reachability: Checked the domain routers, browser actions and context compaction.
- Why this is / is not agent-owned: Retrieved material and summarized context support the present objective without a governed capability adaptation loop.
- Evidence: [harness.ts](https://github.com/ismailcelik-tr/coding-agent-harness/blob/056d60a6ca277c5252f7607e0c7e3f6766b7128d/harness.ts), [browser.ts](https://github.com/ismailcelik-tr/coding-agent-harness/blob/056d60a6ca277c5252f7607e0c7e3f6766b7128d/browser.ts#L81-L146), [coding.ts](https://github.com/ismailcelik-tr/coding-agent-harness/blob/056d60a6ca277c5252f7607e0c7e3f6766b7128d/coding.ts#L191-L216), [agent.ts](https://github.com/ismailcelik-tr/coding-agent-harness/blob/056d60a6ca277c5252f7607e0c7e3f6766b7128d/agent.ts#L41-L76), [context.ts](https://github.com/ismailcelik-tr/coding-agent-harness/blob/056d60a6ca277c5252f7607e0c7e3f6766b7128d/context.ts)
- Basis: structural
- Confidence: high
- Caveats: Browsing could be used for external research as a task.

### Absence scope

- Surfaces inspected: [harness.ts](https://github.com/ismailcelik-tr/coding-agent-harness/blob/056d60a6ca277c5252f7607e0c7e3f6766b7128d/harness.ts), [browser.ts](https://github.com/ismailcelik-tr/coding-agent-harness/blob/056d60a6ca277c5252f7607e0c7e3f6766b7128d/browser.ts#L81-L146), [coding.ts](https://github.com/ismailcelik-tr/coding-agent-harness/blob/056d60a6ca277c5252f7607e0c7e3f6766b7128d/coding.ts#L191-L216), [agent.ts](https://github.com/ismailcelik-tr/coding-agent-harness/blob/056d60a6ca277c5252f7607e0c7e3f6766b7128d/agent.ts#L41-L76), [context.ts](https://github.com/ismailcelik-tr/coding-agent-harness/blob/056d60a6ca277c5252f7607e0c7e3f6766b7128d/context.ts)
- Plausible first-party paths checked: Checked the domain routers, browser actions and context compaction.
- Why no material first-party path remains: Retrieved material and summarized context support the present objective without a governed capability adaptation loop.

## S5 — Policy and identity

- State: —
- Function: Ultimate identity and policy decision.
- Disturbance / variety regulated: Tension between project instructions and supplied authority.
- Decisive decision or feedback right: No supported organizational policy settlement and subsequent governing change.
- Decision owner: Operator can approve one call; developer sets prompt and guardrail.
- Supporting / enforcement mechanisms: User permission callback, project context and fixed limits.
- Closure path: Approval decides one action and feeds its result back.
- Boundary reachability: Checked guardrails and app/session authorization architecture.
- Why this is / is not agent-owned: The authorized tool choice enacts current policy and provides no mechanism to decide a new policy for the harness.
- Evidence: [guardrails.ts](https://github.com/ismailcelik-tr/coding-agent-harness/blob/056d60a6ca277c5252f7607e0c7e3f6766b7128d/guardrails.ts), [harness.ts](https://github.com/ismailcelik-tr/coding-agent-harness/blob/056d60a6ca277c5252f7607e0c7e3f6766b7128d/harness.ts), [session.ts](https://github.com/ismailcelik-tr/coding-agent-harness/blob/056d60a6ca277c5252f7607e0c7e3f6766b7128d/session.ts#L69-L111), [coding.ts](https://github.com/ismailcelik-tr/coding-agent-harness/blob/056d60a6ca277c5252f7607e0c7e3f6766b7128d/coding.ts#L193-L216)
- Basis: structural
- Confidence: high
- Caveats: Project instructions are read as operating input.

### Absence scope

- Surfaces inspected: [guardrails.ts](https://github.com/ismailcelik-tr/coding-agent-harness/blob/056d60a6ca277c5252f7607e0c7e3f6766b7128d/guardrails.ts), [harness.ts](https://github.com/ismailcelik-tr/coding-agent-harness/blob/056d60a6ca277c5252f7607e0c7e3f6766b7128d/harness.ts), [session.ts](https://github.com/ismailcelik-tr/coding-agent-harness/blob/056d60a6ca277c5252f7607e0c7e3f6766b7128d/session.ts#L69-L111), [coding.ts](https://github.com/ismailcelik-tr/coding-agent-harness/blob/056d60a6ca277c5252f7607e0c7e3f6766b7128d/coding.ts#L193-L216)
- Plausible first-party paths checked: Checked guardrails and app/session authorization architecture.
- Why no material first-party path remains: The authorized tool choice enacts current policy and provides no mechanism to decide a new policy for the harness.

## Recursion

One lead per conversation; phase agents have isolated messages but share the operation's domain and authorization frontend.

## Variety and escalation

The loop limits steps and usage, compresses prior context, and returns tool errors to the model. A phase can be retried from its returned note. Permission responses reopen the originating gated action.

## Evidence gaps

Seven pinned offline tests covering context and transcript passed on Node 24. The full SDK/Playwright suite, live provider, browser session and live phase inference were outside this verification.
