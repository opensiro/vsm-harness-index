---
harness_id: custom-agent-harness-shreyasladhe
project_name: Custom Agent Harness (ShreyasLadhe)
repository: https://github.com/ShreyasLadhe/custom-agent-harness
review_ref: 0df7537da2e9d221202826c28e2a9d21a30a9442
reviewed_at: 2027-01-01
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

# Custom Agent Harness (ShreyasLadhe)

## Review boundary

- System in focus: Custom Agent Harness TypeScript terminal coding agent.
- Purpose and identity: Investigate and modify a designated local workspace through model-selected tools and approvals.
- Relevant environment: OpenRouter endpoint, terminal operator and local workspace.
- Standard-distribution boundary: The shipped TypeScript entry, Ink UI, agent loop, API adapter, built-in tools and session storage.
- Credited operating / distribution surfaces: Interactive TUI with configured OpenRouter credentials, read operations and consent-gated effects.
- Adjacent first-party surfaces excluded from ownership: Provider model routing and any application-specific orchestration outside the shipped loop.
- First-party operating / deployment modes considered: Normal terminal launch, persisted conversation, and the directly callable runAgent API.
- Recursion level: One active coding assistant with one conversation and serialized tool calls.
- Reviewed revision: 0df7537da2e9d221202826c28e2a9d21a30a9442
- Observation date: 2027-01-01
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.10
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.10

## Repository architecture

The entry binds the same runAgent used in the testable API to the bundled OpenRouter client and tool registry. Ink forwards approval decisions and progress. Completed message arrays are written to the session store. [src/index.ts](https://github.com/ShreyasLadhe/custom-agent-harness/blob/0df7537da2e9d221202826c28e2a9d21a30a9442/src/index.ts), [src/tui/index.tsx](https://github.com/ShreyasLadhe/custom-agent-harness/blob/0df7537da2e9d221202826c28e2a9d21a30a9442/src/tui/index.tsx), [src/agent.ts](https://github.com/ShreyasLadhe/custom-agent-harness/blob/0df7537da2e9d221202826c28e2a9d21a30a9442/src/agent.ts), [src/openrouter.ts](https://github.com/ShreyasLadhe/custom-agent-harness/blob/0df7537da2e9d221202826c28e2a9d21a30a9442/src/openrouter.ts), [src/session.ts](https://github.com/ShreyasLadhe/custom-agent-harness/blob/0df7537da2e9d221202826c28e2a9d21a30a9442/src/session.ts).

## Operational model

The model selects tools from schemas, receives call-ID-matched JSON results and can select another action. Workspace writes and the command tool consult the approval callback. The terminal runs the next user interaction with the saved conversation.

## S1 — Operations

- State: A
- Function: Complete model-directed coding requests within a local workspace.
- Disturbance / variety regulated: Varied user goals, repository state and refused/failed actions.
- Decisive decision or feedback right: Choose next tools, their arguments and a terminal reply after observing results.
- Decision owner: Configured OpenRouter model in the first-party runAgent loop.
- Supporting / enforcement mechanisms: Registry dispatch, JSON validation, approval callback and saved messages.
- Closure path: User input → provider → tool dispatch → tool messages → new provider choice or final answer.
- Boundary reachability: The normal package start wires model, tool registry and UI to the same loop. Read tools operate without per-call approval.
- Why this is / is not agent-owned: The provider model chooses actions while the runtime performs them and returns results. The human holds authority for the gated effects.
- Evidence: [src/agent.ts](https://github.com/ShreyasLadhe/custom-agent-harness/blob/0df7537da2e9d221202826c28e2a9d21a30a9442/src/agent.ts#L11-L94), [src/index.ts](https://github.com/ShreyasLadhe/custom-agent-harness/blob/0df7537da2e9d221202826c28e2a9d21a30a9442/src/index.ts#L11-L34), [src/openrouter.ts](https://github.com/ShreyasLadhe/custom-agent-harness/blob/0df7537da2e9d221202826c28e2a9d21a30a9442/src/openrouter.ts#L8-L52), [src/tools.ts](https://github.com/ShreyasLadhe/custom-agent-harness/blob/0df7537da2e9d221202826c28e2a9d21a30a9442/src/tools.ts#L227-L252), [src/tui/index.tsx](https://github.com/ShreyasLadhe/custom-agent-harness/blob/0df7537da2e9d221202826c28e2a9d21a30a9442/src/tui/index.tsx#L43-L109)
- Basis: structural
- Confidence: high
- Caveats: Autonomy is credited within the configured workspace and permission boundary.

## S2 — Coordination

- State: —
- Function: Stabilization between distinct operational units.
- Disturbance / variety regulated: Multiple requested actions may involve the same project files.
- Decisive decision or feedback right: No shipped inter-unit coordination relation.
- Decision owner: One model selects actions and a loop iterates them.
- Supporting / enforcement mechanisms: Serial tool dispatch and one session store.
- Closure path: Results return to the same conversation.
- Boundary reachability: Checked tool loop, UI and source-described extension points.
- Why this is / is not agent-owned: There is one operational owner in the supplied workflow. Sequential actions are not coordination among independent units.
- Evidence: [src/agent.ts](https://github.com/ShreyasLadhe/custom-agent-harness/blob/0df7537da2e9d221202826c28e2a9d21a30a9442/src/agent.ts#L11-L94), [src/tui/index.tsx](https://github.com/ShreyasLadhe/custom-agent-harness/blob/0df7537da2e9d221202826c28e2a9d21a30a9442/src/tui/index.tsx), [src/session.ts](https://github.com/ShreyasLadhe/custom-agent-harness/blob/0df7537da2e9d221202826c28e2a9d21a30a9442/src/session.ts), [README.md](https://github.com/ShreyasLadhe/custom-agent-harness/blob/0df7537da2e9d221202826c28e2a9d21a30a9442/README.md#L128-L153)
- Basis: structural
- Confidence: high
- Caveats: Subagent delegation is described as future work.

### Absence scope

- Surfaces inspected: [src/agent.ts](https://github.com/ShreyasLadhe/custom-agent-harness/blob/0df7537da2e9d221202826c28e2a9d21a30a9442/src/agent.ts#L11-L94), [src/tui/index.tsx](https://github.com/ShreyasLadhe/custom-agent-harness/blob/0df7537da2e9d221202826c28e2a9d21a30a9442/src/tui/index.tsx), [src/session.ts](https://github.com/ShreyasLadhe/custom-agent-harness/blob/0df7537da2e9d221202826c28e2a9d21a30a9442/src/session.ts), [README.md](https://github.com/ShreyasLadhe/custom-agent-harness/blob/0df7537da2e9d221202826c28e2a9d21a30a9442/README.md#L128-L153)
- Plausible first-party paths checked: Checked tool loop, UI and source-described extension points.
- Why no material first-party path remains: There is one operational owner in the supplied workflow. Sequential actions are not coordination among independent units.

## S3 — Inside-and-now control

- State: —
- Function: Current control across all operating units.
- Disturbance / variety regulated: Tasks may contend for resources or priority in a broader deployment.
- Decisive decision or feedback right: No current-discretion and returned whole-system control path.
- Decision owner: Human authorizes particular calls; no supervisory resource allocator is supplied.
- Supporting / enforcement mechanisms: UI waiting state, session and per-call approval.
- Closure path: Operator's answer affects one effect, subsequent messages remain in the originating conversation.
- Boundary reachability: Checked run loop limits, session/UI and mutation/command authority.
- Why this is / is not agent-owned: The system supplies task-local authorization with no aggregate current evidence or cross-operation priority/resource decision loop.
- Evidence: [src/agent.ts](https://github.com/ShreyasLadhe/custom-agent-harness/blob/0df7537da2e9d221202826c28e2a9d21a30a9442/src/agent.ts#L62-L94), [src/tui/index.tsx](https://github.com/ShreyasLadhe/custom-agent-harness/blob/0df7537da2e9d221202826c28e2a9d21a30a9442/src/tui/index.tsx#L43-L109), [src/session.ts](https://github.com/ShreyasLadhe/custom-agent-harness/blob/0df7537da2e9d221202826c28e2a9d21a30a9442/src/session.ts), [src/tools.ts](https://github.com/ShreyasLadhe/custom-agent-harness/blob/0df7537da2e9d221202826c28e2a9d21a30a9442/src/tools.ts#L224-L354)
- Basis: structural
- Confidence: high
- Caveats: Many copies can be operated externally.

### Absence scope

- Surfaces inspected: [src/agent.ts](https://github.com/ShreyasLadhe/custom-agent-harness/blob/0df7537da2e9d221202826c28e2a9d21a30a9442/src/agent.ts#L62-L94), [src/tui/index.tsx](https://github.com/ShreyasLadhe/custom-agent-harness/blob/0df7537da2e9d221202826c28e2a9d21a30a9442/src/tui/index.tsx#L43-L109), [src/session.ts](https://github.com/ShreyasLadhe/custom-agent-harness/blob/0df7537da2e9d221202826c28e2a9d21a30a9442/src/session.ts), [src/tools.ts](https://github.com/ShreyasLadhe/custom-agent-harness/blob/0df7537da2e9d221202826c28e2a9d21a30a9442/src/tools.ts#L224-L354)
- Plausible first-party paths checked: Checked run loop limits, session/UI and mutation/command authority.
- Why no material first-party path remains: The system supplies task-local authorization with no aggregate current evidence or cross-operation priority/resource decision loop.

## S3* — Complementary audit

- State: —
- Function: Complementary audit of an operational claim.
- Disturbance / variety regulated: A model might claim an edit or check without evidence.
- Decisive decision or feedback right: No independent reviewer judgment using alternate evidence and returning to control.
- Decision owner: Runtime produces ordinary results and the user may inspect them.
- Supporting / enforcement mechanisms: Tool receipt emitted to the UI and kept in the transcript.
- Closure path: The results feed the producing agent and user.
- Boundary reachability: Checked emit, session store, and built-in tools for an alternate audit or review loop.
- Why this is / is not agent-owned: The presented output is the ordinary task trace, without a separate operating audit actor or an audit-to-control channel.
- Evidence: [src/agent.ts](https://github.com/ShreyasLadhe/custom-agent-harness/blob/0df7537da2e9d221202826c28e2a9d21a30a9442/src/agent.ts#L11-L60), [src/session.ts](https://github.com/ShreyasLadhe/custom-agent-harness/blob/0df7537da2e9d221202826c28e2a9d21a30a9442/src/session.ts), [src/tools.ts](https://github.com/ShreyasLadhe/custom-agent-harness/blob/0df7537da2e9d221202826c28e2a9d21a30a9442/src/tools.ts#L346-L354)
- Basis: structural
- Confidence: high
- Caveats: Manual inspection is outside the runtime boundary.

### Absence scope

- Surfaces inspected: [src/agent.ts](https://github.com/ShreyasLadhe/custom-agent-harness/blob/0df7537da2e9d221202826c28e2a9d21a30a9442/src/agent.ts#L11-L60), [src/session.ts](https://github.com/ShreyasLadhe/custom-agent-harness/blob/0df7537da2e9d221202826c28e2a9d21a30a9442/src/session.ts), [src/tools.ts](https://github.com/ShreyasLadhe/custom-agent-harness/blob/0df7537da2e9d221202826c28e2a9d21a30a9442/src/tools.ts#L346-L354)
- Plausible first-party paths checked: Checked emit, session store, and built-in tools for an alternate audit or review loop.
- Why no material first-party path remains: The presented output is the ordinary task trace, without a separate operating audit actor or an audit-to-control channel.

## S4 — Outside-and-then intelligence

- State: —
- Function: Prospective external adaptation of the harness.
- Disturbance / variety regulated: Model or workspace conditions can change.
- Decisive decision or feedback right: No prospective capability option generation and return decision.
- Decision owner: Developer configures the endpoint/model; model answers current tasks.
- Supporting / enforcement mechanisms: Recorded dialogue and model configuration.
- Closure path: Later turns may use saved evidence, with the same execution model.
- Boundary reachability: Checked provider interface, persistent history and workspace inspection.
- Why this is / is not agent-owned: Stored history supplies operating context, without a shipped mechanism to decide future capability and adopt the result.
- Evidence: [src/openrouter.ts](https://github.com/ShreyasLadhe/custom-agent-harness/blob/0df7537da2e9d221202826c28e2a9d21a30a9442/src/openrouter.ts), [src/session.ts](https://github.com/ShreyasLadhe/custom-agent-harness/blob/0df7537da2e9d221202826c28e2a9d21a30a9442/src/session.ts), [src/index.ts](https://github.com/ShreyasLadhe/custom-agent-harness/blob/0df7537da2e9d221202826c28e2a9d21a30a9442/src/index.ts)
- Basis: structural
- Confidence: high
- Caveats: Editing model configuration is an external change.

### Absence scope

- Surfaces inspected: [src/openrouter.ts](https://github.com/ShreyasLadhe/custom-agent-harness/blob/0df7537da2e9d221202826c28e2a9d21a30a9442/src/openrouter.ts), [src/session.ts](https://github.com/ShreyasLadhe/custom-agent-harness/blob/0df7537da2e9d221202826c28e2a9d21a30a9442/src/session.ts), [src/index.ts](https://github.com/ShreyasLadhe/custom-agent-harness/blob/0df7537da2e9d221202826c28e2a9d21a30a9442/src/index.ts)
- Plausible first-party paths checked: Checked provider interface, persistent history and workspace inspection.
- Why no material first-party path remains: Stored history supplies operating context, without a shipped mechanism to decide future capability and adopt the result.

## S5 — Policy and identity

- State: —
- Function: Ultimate identity and policy decision of the assistant.
- Disturbance / variety regulated: A requested write or command may conflict with the current authorization.
- Decisive decision or feedback right: No operative issue referral, policy settlement and return.
- Decision owner: Developer defines the runtime mandate and user allows or refuses a call.
- Supporting / enforcement mechanisms: Fixed prompt, approval hooks and tool definitions.
- Closure path: Consent or rejection changes an operation under the same policy.
- Boundary reachability: Checked prompt, approved effects and the UI approval handler.
- Why this is / is not agent-owned: A per-action answer does not modify the governing mandate or return a new policy to operations.
- Evidence: [src/agent.ts](https://github.com/ShreyasLadhe/custom-agent-harness/blob/0df7537da2e9d221202826c28e2a9d21a30a9442/src/agent.ts#L54-L74), [src/tui/index.tsx](https://github.com/ShreyasLadhe/custom-agent-harness/blob/0df7537da2e9d221202826c28e2a9d21a30a9442/src/tui/index.tsx#L54-L100), [src/tools.ts](https://github.com/ShreyasLadhe/custom-agent-harness/blob/0df7537da2e9d221202826c28e2a9d21a30a9442/src/tools.ts#L227-L346)
- Basis: structural
- Confidence: high
- Caveats: Proposed policy extensions in README are future work.

### Absence scope

- Surfaces inspected: [src/agent.ts](https://github.com/ShreyasLadhe/custom-agent-harness/blob/0df7537da2e9d221202826c28e2a9d21a30a9442/src/agent.ts#L54-L74), [src/tui/index.tsx](https://github.com/ShreyasLadhe/custom-agent-harness/blob/0df7537da2e9d221202826c28e2a9d21a30a9442/src/tui/index.tsx#L54-L100), [src/tools.ts](https://github.com/ShreyasLadhe/custom-agent-harness/blob/0df7537da2e9d221202826c28e2a9d21a30a9442/src/tools.ts#L227-L346)
- Plausible first-party paths checked: Checked prompt, approved effects and the UI approval handler.
- Why no material first-party path remains: A per-action answer does not modify the governing mandate or return a new policy to operations.

## Recursion

One active coding assistant with one conversation and serialized tool calls.

## Variety and escalation

Structured tool errors and denied results enter the assistant history. The UI distinguishes an approval answer from a new turn. The loop ends when the provider stops returning tool calls; the pinned runAgent implementation has no explicit turn budget.

## Evidence gaps

Pinned Node replay substituted the provider request with a scripted response. It confirmed declared tool/result feedback, refusal of a normal workspace edit and round-trip persistence. Full Ink UI and live OpenRouter were outside execution. GitHub SPDX metadata is NOASSERTION; package.json declares ISC.
