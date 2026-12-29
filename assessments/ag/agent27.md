---
harness_id: agent27
project_name: Agent27
repository: https://github.com/viejo27/agent27
review_ref: 71d03731fe725e3c3c5f63ae496562df73804b50
reviewed_at: 2026-12-29
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.10
profile_version: 0.2.4
assessment_procedure_version: 0.3.10
status: excluded-no-agentic-vsm
autonomy_s1: —
autonomy_s2: —
autonomy_s3: —
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---

# Agent27

## Review boundary

- System in focus: Agent27's current Rust terminal application and capture tool.
- Purpose and identity: Render a prototype coding-agent console with simulated conversation, diff, status and approval.
- Relevant environment: Terminal display and keyboard, with synthetic in-memory fixtures.
- Standard-distribution boundary: Distributed binary sources and tracked manifest. No connected runtime is declared at the pin.
- Credited operating / distribution surfaces: TUI demo, keyboard interaction, bilingual display and SVG/text capture.
- Adjacent first-party surfaces excluded from ownership: Rig's library capabilities, untracked visual design artifacts and the proposed future agent runtime.
- First-party operating / deployment modes considered: Normal terminal entry and capture flag across the shipped themes.
- Recursion level: One visual application. The depicted agent and tools are fixture records.
- Reviewed revision: 71d03731fe725e3c3c5f63ae496562df73804b50
- Observation date: 2026-12-29
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.10
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.10

## Repository architecture

The entrypoint instantiates App::demo both in the live terminal loop and in the capture path. Widget rendering projects synthetic activity and string metadata. The manifest declares a model framework dependency but the tracked binary has no provider module. [Cargo.toml](https://github.com/viejo27/agent27/blob/71d03731fe725e3c3c5f63ae496562df73804b50/Cargo.toml), [src/main.rs](https://github.com/viejo27/agent27/blob/71d03731fe725e3c3c5f63ae496562df73804b50/src/main.rs#L14-L79), [src/main.rs](https://github.com/viejo27/agent27/blob/71d03731fe725e3c3c5f63ae496562df73804b50/src/main.rs#L86-L127), [src/app.rs](https://github.com/viejo27/agent27/blob/71d03731fe725e3c3c5f63ae496562df73804b50/src/app.rs#L121-L201).

## Operational model

Keyboard input is echoed into a fixture transcript plus a localized acknowledgment. Approve/reject updates pending display states. Capture serializes terminal buffers. None of these paths dispatch operational model calls or tool actions.

## S1 — Operations

- State: —
- Function: Model-directed coding operations.
- Disturbance / variety regulated: Task requests, repository state and tool observations.
- Decisive decision or feedback right: No supported provider choice, tool dispatch or subsequent reasoning path is connected.
- Decision owner: Terminal user and deterministic App methods govern displayed fixture state.
- Supporting / enforcement mechanisms: Keyboard event matcher, synthetic turns, and visual widgets.
- Closure path: Enter appends a user string and a localized acknowledgment. Approval changes states in memory.
- Boundary reachability: Traced the sole recorded binary startup, submit/approve handlers and capture mode.
- Why this is / is not agent-owned: No branch turns input into a model request or tool invocation. Rig appears as a dependency for future wiring only.
- Evidence: [Cargo.toml](https://github.com/viejo27/agent27/blob/71d03731fe725e3c3c5f63ae496562df73804b50/Cargo.toml), [README.md](https://github.com/viejo27/agent27/blob/71d03731fe725e3c3c5f63ae496562df73804b50/README.md#L1-L7), [src/main.rs](https://github.com/viejo27/agent27/blob/71d03731fe725e3c3c5f63ae496562df73804b50/src/main.rs#L24-L52), [src/main.rs](https://github.com/viejo27/agent27/blob/71d03731fe725e3c3c5f63ae496562df73804b50/src/main.rs#L86-L127), [src/app.rs](https://github.com/viejo27/agent27/blob/71d03731fe725e3c3c5f63ae496562df73804b50/src/app.rs#L121-L201)
- Basis: structural
- Confidence: high
- Caveats: Disposition concerns the frozen source, with the intended runtime documented by upstream.

### Absence scope

- Surfaces inspected: [Cargo.toml](https://github.com/viejo27/agent27/blob/71d03731fe725e3c3c5f63ae496562df73804b50/Cargo.toml), [README.md](https://github.com/viejo27/agent27/blob/71d03731fe725e3c3c5f63ae496562df73804b50/README.md#L1-L7), [src/main.rs](https://github.com/viejo27/agent27/blob/71d03731fe725e3c3c5f63ae496562df73804b50/src/main.rs#L24-L52), [src/main.rs](https://github.com/viejo27/agent27/blob/71d03731fe725e3c3c5f63ae496562df73804b50/src/main.rs#L86-L127), [src/app.rs](https://github.com/viejo27/agent27/blob/71d03731fe725e3c3c5f63ae496562df73804b50/src/app.rs#L121-L201)
- Plausible first-party paths checked: Traced the sole recorded binary startup, submit/approve handlers and capture mode.
- Why no material first-party path remains: No branch turns input into a model request or tool invocation. Rig appears as a dependency for future wiring only.

## S2 — Coordination

- State: —
- Function: Stabilization between operational units.
- Disturbance / variety regulated: Potential requests could contend if separate tools were running.
- Decisive decision or feedback right: No operating units or coordination decisions are instantiated.
- Decision owner: The user switches graphical focus; app aggregates fixture events.
- Supporting / enforcement mechanisms: Panel focus and counts per displayed tool.
- Closure path: A key changes rendering or fixture state.
- Boundary reachability: Checked the event loop, focus and aggregation and terminal widgets.
- Why this is / is not agent-owned: UI aggregation does not observe interference or regulate concurrent S1 units.
- Evidence: [src/main.rs](https://github.com/viejo27/agent27/blob/71d03731fe725e3c3c5f63ae496562df73804b50/src/main.rs#L97-L122), [src/app.rs](https://github.com/viejo27/agent27/blob/71d03731fe725e3c3c5f63ae496562df73804b50/src/app.rs#L202-L215), [src/widgets.rs](https://github.com/viejo27/agent27/blob/71d03731fe725e3c3c5f63ae496562df73804b50/src/widgets.rs#L104-L132)
- Basis: structural
- Confidence: high
- Caveats: App focus is a rendering parameter.

### Absence scope

- Surfaces inspected: [src/main.rs](https://github.com/viejo27/agent27/blob/71d03731fe725e3c3c5f63ae496562df73804b50/src/main.rs#L97-L122), [src/app.rs](https://github.com/viejo27/agent27/blob/71d03731fe725e3c3c5f63ae496562df73804b50/src/app.rs#L202-L215), [src/widgets.rs](https://github.com/viejo27/agent27/blob/71d03731fe725e3c3c5f63ae496562df73804b50/src/widgets.rs#L104-L132)
- Plausible first-party paths checked: Checked the event loop, focus and aggregation and terminal widgets.
- Why no material first-party path remains: UI aggregation does not observe interference or regulate concurrent S1 units.

## S3 — Inside-and-now control

- State: —
- Function: Current control of running operations.
- Disturbance / variety regulated: Displayed pending approval or high activity could represent operational contention.
- Decisive decision or feedback right: No current resource or accountability decision over any deployed agent operations.
- Decision owner: A human controls simulated approve/reject.
- Supporting / enforcement mechanisms: Fixture diff, pending counter and status pane.
- Closure path: The handler rewrites status and detail only.
- Boundary reachability: Checked the approval keyboard route and displayed fields back to App::demo.
- Why this is / is not agent-owned: Synthetic fields do not measure a current operating whole, and the approval return produces no execution.
- Evidence: [src/main.rs](https://github.com/viejo27/agent27/blob/71d03731fe725e3c3c5f63ae496562df73804b50/src/main.rs#L102-L117), [src/app.rs](https://github.com/viejo27/agent27/blob/71d03731fe725e3c3c5f63ae496562df73804b50/src/app.rs#L121-L190)
- Basis: structural
- Confidence: high
- Caveats: This is an implemented UI interaction.

### Absence scope

- Surfaces inspected: [src/main.rs](https://github.com/viejo27/agent27/blob/71d03731fe725e3c3c5f63ae496562df73804b50/src/main.rs#L102-L117), [src/app.rs](https://github.com/viejo27/agent27/blob/71d03731fe725e3c3c5f63ae496562df73804b50/src/app.rs#L121-L190)
- Plausible first-party paths checked: Checked the approval keyboard route and displayed fields back to App::demo.
- Why no material first-party path remains: Synthetic fields do not measure a current operating whole, and the approval return produces no execution.

## S3* — Complementary audit

- State: —
- Function: Complementary audit of an operational claim.
- Disturbance / variety regulated: Displayed diff, token and validation claims might need independent confirmation.
- Decisive decision or feedback right: No underlying operations or independent feedback path is available to audit.
- Decision owner: Capture renders the same App state; the user can inspect that layout.
- Supporting / enforcement mechanisms: Visual screenshot and SVG/text export.
- Closure path: Capture writes representations of the fixture terminal buffer.
- Boundary reachability: Checked capture entry, data fixture and serializers.
- Why this is / is not agent-owned: Capture is a presentation test from the ordinary display state, without complementary runtime observation or control return.
- Evidence: [src/main.rs](https://github.com/viejo27/agent27/blob/71d03731fe725e3c3c5f63ae496562df73804b50/src/main.rs#L55-L79), [src/capture.rs](https://github.com/viejo27/agent27/blob/71d03731fe725e3c3c5f63ae496562df73804b50/src/capture.rs#L41-L104), [src/app.rs](https://github.com/viejo27/agent27/blob/71d03731fe725e3c3c5f63ae496562df73804b50/src/app.rs#L123-L171)
- Basis: structural
- Confidence: high
- Caveats: There is genuine visual verification, outside VSM audit scope.

### Absence scope

- Surfaces inspected: [src/main.rs](https://github.com/viejo27/agent27/blob/71d03731fe725e3c3c5f63ae496562df73804b50/src/main.rs#L55-L79), [src/capture.rs](https://github.com/viejo27/agent27/blob/71d03731fe725e3c3c5f63ae496562df73804b50/src/capture.rs#L41-L104), [src/app.rs](https://github.com/viejo27/agent27/blob/71d03731fe725e3c3c5f63ae496562df73804b50/src/app.rs#L123-L171)
- Plausible first-party paths checked: Checked capture entry, data fixture and serializers.
- Why no material first-party path remains: Capture is a presentation test from the ordinary display state, without complementary runtime observation or control return.

## S4 — Outside-and-then intelligence

- State: —
- Function: Future adaptation of the operative capability.
- Disturbance / variety regulated: Terminal size, language or color support may vary.
- Decisive decision or feedback right: No external/prospective option decision entering capability control.
- Decision owner: User flags and deterministic environment detection set a palette.
- Supporting / enforcement mechanisms: Language/depth parsing and presentation variants.
- Closure path: Color and viewport choices trigger a redraw.
- Boundary reachability: Checked startup settings, capture variants and prototype scope.
- Why this is / is not agent-owned: Responsive rendering and planned provider work supply no deployed adaptation loop.
- Evidence: [src/main.rs](https://github.com/viejo27/agent27/blob/71d03731fe725e3c3c5f63ae496562df73804b50/src/main.rs#L24-L79), [src/theme.rs](https://github.com/viejo27/agent27/blob/71d03731fe725e3c3c5f63ae496562df73804b50/src/theme.rs), [README.md](https://github.com/viejo27/agent27/blob/71d03731fe725e3c3c5f63ae496562df73804b50/README.md#L61-L67)
- Basis: structural
- Confidence: high
- Caveats: The documented roadmap is adjacent maintenance planning.

### Absence scope

- Surfaces inspected: [src/main.rs](https://github.com/viejo27/agent27/blob/71d03731fe725e3c3c5f63ae496562df73804b50/src/main.rs#L24-L79), [src/theme.rs](https://github.com/viejo27/agent27/blob/71d03731fe725e3c3c5f63ae496562df73804b50/src/theme.rs), [README.md](https://github.com/viejo27/agent27/blob/71d03731fe725e3c3c5f63ae496562df73804b50/README.md#L61-L67)
- Plausible first-party paths checked: Checked startup settings, capture variants and prototype scope.
- Why no material first-party path remains: Responsive rendering and planned provider work supply no deployed adaptation loop.

## S5 — Policy and identity

- State: —
- Function: Ultimate identity and policy decision of the application.
- Disturbance / variety regulated: Action approval may be interpreted as changing the mandate.
- Decisive decision or feedback right: No runtime policy settlement and return path.
- Decision owner: Developer authored fixed fixtures and user controls one displayed choice.
- Supporting / enforcement mechanisms: Demo state transitions and visual style.
- Closure path: Approve/reject changes status and does not apply a real operational rule.
- Boundary reachability: Checked command-line flags, mock approval, and product scope.
- Why this is / is not agent-owned: Policy wiring is listed as future work. The current UI does not receive or return governance decisions.
- Evidence: [src/main.rs](https://github.com/viejo27/agent27/blob/71d03731fe725e3c3c5f63ae496562df73804b50/src/main.rs#L24-L52), [src/app.rs](https://github.com/viejo27/agent27/blob/71d03731fe725e3c3c5f63ae496562df73804b50/src/app.rs#L174-L201), [README.md](https://github.com/viejo27/agent27/blob/71d03731fe725e3c3c5f63ae496562df73804b50/README.md#L61-L67)
- Basis: structural
- Confidence: high
- Caveats: No authority is borrowed from the agent displayed by the fixture.

### Absence scope

- Surfaces inspected: [src/main.rs](https://github.com/viejo27/agent27/blob/71d03731fe725e3c3c5f63ae496562df73804b50/src/main.rs#L24-L52), [src/app.rs](https://github.com/viejo27/agent27/blob/71d03731fe725e3c3c5f63ae496562df73804b50/src/app.rs#L174-L201), [README.md](https://github.com/viejo27/agent27/blob/71d03731fe725e3c3c5f63ae496562df73804b50/README.md#L61-L67)
- Plausible first-party paths checked: Checked command-line flags, mock approval, and product scope.
- Why no material first-party path remains: Policy wiring is listed as future work. The current UI does not receive or return governance decisions.

## Recursion

One visual application. The depicted agent and tools are fixture records.

## Variety and escalation

The event loop limits interactions to rendering and editing the input field. Display state responds to y/n on the mock approval; capture renders the same fixture in different view sizes.

## Evidence gaps

Pinned source and complete tracked manifest were inspected. Native cargo check could not run because cargo was unavailable. No candidate CI run was present for the exact push revision. GitHub SPDX metadata is NOASSERTION.
