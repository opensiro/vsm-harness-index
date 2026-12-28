---
harness_id: pitago
project_name: pitago
repository: https://github.com/cavaldos/pitago
review_ref: c8e621096895eef327cf807eade2f68973beaef5
reviewed_at: 2026-11-29
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: excluded-no-agentic-vsm
autonomy_s1: —
autonomy_s2: —
autonomy_s3: —
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---

# pitago

## Review boundary

- System in focus: The shipped pitago frontend, Pi RPC client, and bundled frontend extensions.
- Purpose and identity: Let a terminal user operate and observe a Pi session.
- Relevant environment: A terminal, local session files, an installed Pi binary, and optional extensions and pane hosts.
- Standard-distribution boundary: Pitago TUI, shipped RPC wrappers and pitago-owned UI bridge code.
- Credited operating / distribution surfaces: Pi model reasoning, tools and session backend. External subagent extensions and pane hosts. Test doubles.
- Adjacent first-party surfaces excluded from ownership: Ordinary spawned Pi RPC session, read-only live attach, and optional external subagent management overlay.
- First-party operating / deployment modes considered: The pitago host interface around a Pi session, with ownership credited only to the repo's own interfaces and bundled logic.
- Recursion level: undefined
- Reviewed revision: c8e621096895eef327cf807eade2f68973beaef5
- Observation date: 2026-11-29
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Pitago launches the configured Pi binary in RPC mode and invokes its prompt, steer, abort and tool-related interfaces. It maintains an interface event pump, session display and local preferences. Bundled helpers provide unsend, tree and status reporting around the backend. The optional herd overlay reads subagent reports and offers operator actions, some translated into a prompt for the existing Pi tools.

## Operational model

The user chooses the prompt, backend settings and steering actions. Pi's model and agent loop choose workspace actions and close the coding task. Pitago transports messages and handles interface state. Its own operator features yield no first-party agentic operation, so the repository is classified as excluded-no-agentic-vsm at this boundary.

## S1 — Operations

- State: —
- Function: Execute and close a coding operation.
- Disturbance / variety regulated: Different user requests, tool responses and interactive session states.
- Decisive decision or feedback right: Submit or steer a prompt. Workspace-action selection belongs to Pi.
- Decision owner: User for dispatch and external Pi model for task decisions.
- Supporting / enforcement mechanisms: Process spawn, RPC and terminal state.
- Closure path: Pi runs and reports through RPC. The UI renders the result.
- Why this is / is not agent-owned: The shipped client forwards user input and displays events around an externally supplied decision loop.
- Evidence: [src/main.go](https://github.com/cavaldos/pitago/blob/c8e621096895eef327cf807eade2f68973beaef5/src/main.go#L88-L148), [src/pirpc/client.go](https://github.com/cavaldos/pitago/blob/c8e621096895eef327cf807eade2f68973beaef5/src/pirpc/client.go#L100-L155), [src/pirpc/client.go](https://github.com/cavaldos/pitago/blob/c8e621096895eef327cf807eade2f68973beaef5/src/pirpc/client.go#L593-L618).
- Basis: structural
- Confidence: high
- Caveats: Source inspection at the frozen revision.

### Absence scope

- Surfaces inspected: Composition root, command client, plan and shipped extension wiring.
- Plausible first-party paths checked: Native task loop, command/prompt extensions and bundled helpers.
- Why no material first-party path remains: The standard runtime requires a Pi backend. The bundled helpers change presentation or session controls.

## S2 — Coordination

- State: —
- Function: Regulate interference between accountable operating agents.
- Disturbance / variety regulated: Possible conflicts among external Pi workers.
- Decisive decision or feedback right: No supplied inter-unit regulation in the credited frontend.
- Decision owner: Optional external worker tools and operator.
- Supporting / enforcement mechanisms: Team widgets, status rows and validated per-row controls.
- Closure path: The interface displays reports and passes selected actions.
- Why this is / is not agent-owned: A human chooses steering. Worker coordination and resource decisions lie in whatever Pi extension the operator has installed.
- Evidence: [src/app/subagents.go](https://github.com/cavaldos/pitago/blob/c8e621096895eef327cf807eade2f68973beaef5/src/app/subagents.go#L17-L76), [src/app/dialog_subagents.go](https://github.com/cavaldos/pitago/blob/c8e621096895eef327cf807eade2f68973beaef5/src/app/dialog_subagents.go#L514-L640).
- Basis: structural
- Confidence: high
- Caveats: Source inspection at the frozen revision.

### Absence scope

- Surfaces inspected: Team widget ingestion, herd actions and RPC dispatch.
- Plausible first-party paths checked: Worker steering, waiting, dedupe and status views.
- Why no material first-party path remains: Display and targeted user actions supply no first-party coordination loop between separately accountable pitago S1 units.

## S3 — Inside-and-now control

- State: —
- Function: Whole-system current control.
- Disturbance / variety regulated: Busy turns, queue changes and subordinate session status.
- Decisive decision or feedback right: No credited whole-system commitment decision. Operator can intervene on a displayed turn or row.
- Decision owner: User for manual actions. The transport enforces request boundaries.
- Supporting / enforcement mechanisms: Abort, steer, queue clearing and herd actions.
- Closure path: Pi applies the selected RPC command or interprets the forwarded instruction.
- Why this is / is not agent-owned: The frontend acts on interaction and worker selection. Optional external tools retain effective agent decisions.
- Evidence: [src/pirpc/client.go](https://github.com/cavaldos/pitago/blob/c8e621096895eef327cf807eade2f68973beaef5/src/pirpc/client.go#L593-L618), [src/app/dialog_subagents.go](https://github.com/cavaldos/pitago/blob/c8e621096895eef327cf807eade2f68973beaef5/src/app/dialog_subagents.go#L514-L640).
- Basis: structural
- Confidence: high
- Caveats: Source inspection at the frozen revision.

### Absence scope

- Surfaces inspected: Queue and abort controls, herd list and outgoing RPC.
- Plausible first-party paths checked: Live monitoring, prompt rollback and selected worker intervention.
- Why no material first-party path remains: Each operator action controls a turn or externally managed worker. No first-party operational aggregate closes a whole-cell commitment decision.

## S3* — Complementary audit

- State: —
- Function: Complementary direct audit of an agent claim.
- Disturbance / variety regulated: Potential mismatch between a worker report and the workspace.
- Decisive decision or feedback right: No shipped claim-to-independent-judgment path.
- Decision owner: No first-party audit actor identified.
- Supporting / enforcement mechanisms: Read-only session attach, tool trace display and per-action receipt checks.
- Closure path: Readback confirms local UI/RPC action effects.
- Why this is / is not agent-owned: Session inspection exposes data to the operator. The shipped readback verifies transport state and supplies no complementary operational judgment loop.
- Evidence: [src/live/install.go](https://github.com/cavaldos/pitago/blob/c8e621096895eef327cf807eade2f68973beaef5/src/live/install.go#L53-L73), [src/pirpc/unsend.go](https://github.com/cavaldos/pitago/blob/c8e621096895eef327cf807eade2f68973beaef5/src/pirpc/unsend.go#L72-L97), [src/app/subagents.go](https://github.com/cavaldos/pitago/blob/c8e621096895eef327cf807eade2f68973beaef5/src/app/subagents.go#L17-L76).
- Basis: structural
- Confidence: high
- Caveats: Source inspection at the frozen revision.

### Absence scope

- Surfaces inspected: Live bridge, transcript reports and unsend verification.
- Plausible first-party paths checked: Read-only session observation, report readback and optional subagents.
- Why no material first-party path remains: These expose session events or verify a UI command. The credited system supplies no agentic audit of a substantive operational claim.

## S4 — Outside-and-then intelligence

- State: —
- Function: Prospective adaptation of capabilities.
- Disturbance / variety regulated: Provider changes and shifting future work.
- Decisive decision or feedback right: No prospective capability decision inside the frontend.
- Decision owner: User chooses providers and extensions.
- Supporting / enforcement mechanisms: Quota display, model selection and software update infrastructure.
- Closure path: An operator selection changes the active model or installed integration.
- Why this is / is not agent-owned: Configuration and deterministic updates provide inputs and executors. No shipped actor considers future conditions and adopts a capability option.
- Evidence: [src/app/recent.go](https://github.com/cavaldos/pitago/blob/c8e621096895eef327cf807eade2f68973beaef5/src/app/recent.go#L126-L159), [README.md](https://github.com/cavaldos/pitago/blob/c8e621096895eef327cf807eade2f68973beaef5/README.md#L81-L104), [resources/doc/ARCHITECTURE.md](https://github.com/cavaldos/pitago/blob/c8e621096895eef327cf807eade2f68973beaef5/resources/doc/ARCHITECTURE.md#L10-L38).
- Basis: structural
- Confidence: high
- Caveats: Source inspection at the frozen revision.

### Absence scope

- Surfaces inspected: Settings and model selection, extension controls and update layer.
- Plausible first-party paths checked: Provider/quota feedback, plugin selection and software release update.
- Why no material first-party path remains: No shipped decision and return path connects external prospective evidence to an adopted capability change.

## S5 — Policy and identity

- State: —
- Function: Identity or ultimate-policy regulation.
- Disturbance / variety regulated: Possible changes to operating scope or purpose.
- Decisive decision or feedback right: No identity-level decision path at the credited runtime boundary.
- Decision owner: The operator configures the frontend and backend. Source maintainers govern releases.
- Supporting / enforcement mechanisms: Settings, extension toggles and RPC parameters.
- Closure path: Configuration controls the selected front-end session.
- Why this is / is not agent-owned: Operators choose settings and immediate actions. The source supplies no first-party identity-judgment and return loop.
- Evidence: [src/main.go](https://github.com/cavaldos/pitago/blob/c8e621096895eef327cf807eade2f68973beaef5/src/main.go#L88-L116), [README.md](https://github.com/cavaldos/pitago/blob/c8e621096895eef327cf807eade2f68973beaef5/README.md#L81-L104).
- Basis: structural
- Confidence: high
- Caveats: Source inspection at the frozen revision.

### Absence scope

- Surfaces inspected: Startup options, settings, provider selection and extension UI.
- Plausible first-party paths checked: Backend configuration, local governance and parent identity decision.
- Why no material first-party path remains: Configuration establishes operating inputs. No shipped pathway adjudicates a policy or identity issue and returns a decision to the runtime.

## Recursion

One pitago host with a subordinate external Pi process. Optional subagent sessions are surfaced through external extensions.

## Variety and escalation

The RPC layer handles timeouts and busy-state errors, and the user can intervene through the terminal. The backend decides effects beyond the transport.

## Evidence gaps

No provider-backed task run or external extension was used as evidence of pitago ownership. A combined Pi-plus-extension deployment would require its own declared boundary.
