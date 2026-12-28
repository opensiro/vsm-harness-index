---
harness_id: agenttape
project_name: AgentTape
repository: https://github.com/waqas-rashid1/agent-tape
review_ref: 0aac7de24873551e94f2deed6143947276b332a3
reviewed_at: 2026-12-25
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

# AgentTape

## Review boundary

- System in focus: First-party AgentTape core and CLI at v0.2.0 source branch.
- Purpose and identity: Record and replay external orchestration's I/O and verify failure reproducibility.
- Relevant environment: Caller-controlled agent modules, Node.js, local sealed tapes, CI and external model/tool implementations.
- Standard-distribution boundary: Core Session and wrappers, tape I/O and trace diff, CLI runner/worker, shipped demos and scaffolding.
- Credited operating / distribution surfaces: record/replay/verify/diff, init/doctor, integrity and partial live model replay.
- Adjacent first-party surfaces excluded from ownership: External agent module and provider implementation, external CI's correction policy, repository development.
- First-party operating / deployment modes considered: SDK in-process, CLI subprocess, full/partial/live/counterfactual modes, file integrity/scrub.
- Recursion level: One deterministic evidence utility, not the caller's agent organization.
- Reviewed revision: 0aac7de24873551e94f2deed6143947276b332a3
- Observation date: 2026-12-25
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Session.wrap validates names/input, sequences calls, and either executes a caller callback (live or partial LLM mode) or returns a cloned recorded outcome. Session.run invokes external orchestration; the CLI worker dynamically imports the caller's module and requires run(session). Verification reruns an external baseline with frozen I/O and tests caller's candidate against failure and bounds; CLI uses isolated processes and deadlines. Tapes have integrity/seal and optional scrub; no provider-specific adapter or native agent decision loop is included. [README.md](https://github.com/waqas-rashid1/agent-tape/blob/0aac7de24873551e94f2deed6143947276b332a3/README.md); [packages/core/src/index.ts](https://github.com/waqas-rashid1/agent-tape/blob/0aac7de24873551e94f2deed6143947276b332a3/packages/core/src/index.ts); [packages/cli/src/worker.ts](https://github.com/waqas-rashid1/agent-tape/blob/0aac7de24873551e94f2deed6143947276b332a3/packages/cli/src/worker.ts); [packages/cli/src/index.ts](https://github.com/waqas-rashid1/agent-tape/blob/0aac7de24873551e94f2deed6143947276b332a3/packages/cli/src/index.ts); [docs/api.md](https://github.com/waqas-rashid1/agent-tape/blob/0aac7de24873551e94f2deed6143947276b332a3/docs/api.md); [docs/upgrade-0.2.md](https://github.com/waqas-rashid1/agent-tape/blob/0aac7de24873551e94f2deed6143947276b332a3/docs/upgrade-0.2.md)

## Operational model

Actual transformation is external-run I/O into reproducible evidence/verdict. Model and tool selection and task work remain in caller code. The package is a useful replay/verification component, but not a first-party agent-operating system. Proposed disposition: excluded-no-agentic-vsm, with all six states absent at this declared tool boundary.

## S1 — Operations

- State: —
- Function: Agentic execution of a substantive task; AgentTape's actual purpose is recording and reproducibility.
- Disturbance / variety regulated: Unreliable or changing model/tool I/O.
- Decisive decision or feedback right: No first-party model-directed task loop: Session.run calls caller-supplied orchestration.
- Decision owner: Caller implements orchestration and wrapped model/tool ports; deterministic tape engine mediates calls.
- Supporting / enforcement mechanisms: Session.wrap/run, worker module import, explicit wrappers.
- Closure path: External run(session) invokes wrappers; live calls delegated to supplied implementation, other modes replay stored values. Result is a tape/verdict, not a packaged agent's task closure.
- Why this is / is not agent-owned: Single-call fake-model demo, partial live model replay and generic wrappers do not supply a native model-action-feedback actor.
- Evidence: [packages/core/src/index.ts](https://github.com/waqas-rashid1/agent-tape/blob/0aac7de24873551e94f2deed6143947276b332a3/packages/core/src/index.ts); [packages/cli/src/worker.ts](https://github.com/waqas-rashid1/agent-tape/blob/0aac7de24873551e94f2deed6143947276b332a3/packages/cli/src/worker.ts); [README.md](https://github.com/waqas-rashid1/agent-tape/blob/0aac7de24873551e94f2deed6143947276b332a3/README.md); [docs/api.md](https://github.com/waqas-rashid1/agent-tape/blob/0aac7de24873551e94f2deed6143947276b332a3/docs/api.md)
- Basis: structural
- Confidence: high
- Caveats: Pinned source inspection only; no live provider call, CI integration run or independent audit claimed.

### Absence scope

- Surfaces inspected: Session.run, wrap/wrapLlm, worker.run module import, fake-model and partial examples.
- Plausible first-party paths checked: Live recording, partial live model callback, shipped demos, provider adapters and return path to model.
- Why no material first-party path remains: Removing external run(session) and callbacks leaves a deterministic boundary library with no task-solving agent.

## S2 — Coordination

- State: —
- Function: Regulate interference between distinct S1 units.
- Disturbance / variety regulated: Concurrent boundary requests and divergence from recorded order.
- Decisive decision or feedback right: Reject concurrent/unawaited or mismatched calls according to fixed contract.
- Decision owner: Session state machine, no coordinating agent.
- Supporting / enforcement mechanisms: pending counter, cursor, matching and TapeBoundaryError.
- Closure path: Violation recorded/returned, not a coordination judgment among separate productive S1s.
- Why this is / is not agent-owned: One externally supplied orchestration and deterministic sequentiality do not establish inter-agent interference resolution.
- Evidence: [packages/core/src/index.ts](https://github.com/waqas-rashid1/agent-tape/blob/0aac7de24873551e94f2deed6143947276b332a3/packages/core/src/index.ts); [docs/api.md](https://github.com/waqas-rashid1/agent-tape/blob/0aac7de24873551e94f2deed6143947276b332a3/docs/api.md); [docs/upgrade-0.2.md](https://github.com/waqas-rashid1/agent-tape/blob/0aac7de24873551e94f2deed6143947276b332a3/docs/upgrade-0.2.md)
- Basis: structural
- Confidence: high
- Caveats: Pinned source inspection only; no live provider call, CI integration run or independent audit claimed.

### Absence scope

- Surfaces inspected: Pending/activeCallName, serial wrapper, CLI isolation, modes.
- Plausible first-party paths checked: Tested concurrent rejection and boundary ordering as possible inter-S1 feedback.
- Why no material first-party path remains: They constrain tape fidelity; no first-party operational-agent units or their coordination loop.

## S3 — Current control

- State: —
- Function: Whole-current control of commitments/resources.
- Disturbance / variety regulated: Run deadline, invocation count and boundary violations.
- Decisive decision or feedback right: Apply fixed timeout, call ceilings, verdict rules.
- Decision owner: Caller chooses deadline and mode; runtime enforces.
- Supporting / enforcement mechanisms: CLI execute, Session cursor/MAX_CALLS, verify.
- Closure path: Stop, mismatch diagnostic, final verdict to caller.
- Why this is / is not agent-owned: No whole-organization current view or parent decision returned to active operational capability; CLI options are invocation configuration.
- Evidence: [packages/core/src/index.ts](https://github.com/waqas-rashid1/agent-tape/blob/0aac7de24873551e94f2deed6143947276b332a3/packages/core/src/index.ts); [packages/cli/src/index.ts](https://github.com/waqas-rashid1/agent-tape/blob/0aac7de24873551e94f2deed6143947276b332a3/packages/cli/src/index.ts); [packages/cli/src/runner.ts](https://github.com/waqas-rashid1/agent-tape/blob/0aac7de24873551e94f2deed6143947276b332a3/packages/cli/src/runner.ts); [docs/api.md](https://github.com/waqas-rashid1/agent-tape/blob/0aac7de24873551e94f2deed6143947276b332a3/docs/api.md)
- Basis: structural
- Confidence: high
- Caveats: Pinned source inspection only; no live provider call, CI integration run or independent audit claimed.

### Absence scope

- Surfaces inspected: Runner deadline, Session ceilings, CLI verify, diagnostics.
- Plausible first-party paths checked: Checked user rerun, mismatch suggestion and verdict as possible supervisory allocation/commitment.
- Why no material first-party path remains: No packaged agent organization or first-party management decision-and-return.

## S3* — Complementary audit

- State: —
- Function: Independent organizational evidence adjudication and corrective return; tape utility produces reproducibility evidence.
- Disturbance / variety regulated: Failure fingerprints, divergence, corrupt or unrecorded I/O.
- Decisive decision or feedback right: Deterministically compare baseline/candidate run traces and report verdict.
- Decision owner: Code judgeBaseline/judgeCandidate; human/external CI supplies candidate.
- Supporting / enforcement mechanisms: Sealed tapes, replay/traceDiff, worker separation, strict matching and integrity validation.
- Closure path: Baseline reproduce → candidate replay → verdict; no actor-native corrective action from a finding.
- Why this is / is not agent-owned: Technically useful verification and independent processes do not themselves create agentic organizational audit; no supplied corrective judgment owner/return path.
- Evidence: [packages/core/src/index.ts](https://github.com/waqas-rashid1/agent-tape/blob/0aac7de24873551e94f2deed6143947276b332a3/packages/core/src/index.ts); [packages/cli/src/index.ts](https://github.com/waqas-rashid1/agent-tape/blob/0aac7de24873551e94f2deed6143947276b332a3/packages/cli/src/index.ts); [packages/cli/src/worker.ts](https://github.com/waqas-rashid1/agent-tape/blob/0aac7de24873551e94f2deed6143947276b332a3/packages/cli/src/worker.ts); [packages/core/src/io.ts](https://github.com/waqas-rashid1/agent-tape/blob/0aac7de24873551e94f2deed6143947276b332a3/packages/core/src/io.ts); [docs/upgrade-0.2.md](https://github.com/waqas-rashid1/agent-tape/blob/0aac7de24873551e94f2deed6143947276b332a3/docs/upgrade-0.2.md)
- Basis: structural
- Confidence: high
- Caveats: Pinned source inspection only; no live provider call, CI integration run or independent audit claimed.

### Absence scope

- Surfaces inspected: judgeBaseline/judgeCandidate, full/partial modes, traceDiff and integrity seals.
- Plausible first-party paths checked: Checked isolated replay, changed candidate comparison and CI report for complementary agent authority and corrective return.
- Why no material first-party path remains: Deterministic evidence tool, external caller selects and implements correction; no in-boundary S3* agent or organization.

## S4 — Intelligence

- State: —
- Function: Prospective external sensing and durable capability adaptation.
- Disturbance / variety regulated: Changed behavior/prompt or tool assumptions.
- Decisive decision or feedback right: No prospective adaptation owner; caller supplies candidate/override.
- Decision owner: External developer, fixed tape logic.
- Supporting / enforcement mechanisms: Partial replay, counterfactual overrides, diagnostics.
- Closure path: Compare alternative outcomes, return report; no first-party future capability adoption.
- Why this is / is not agent-owned: Experiment instrumentation does not generate/decide external future options or adopt them itself.
- Evidence: [packages/core/src/index.ts](https://github.com/waqas-rashid1/agent-tape/blob/0aac7de24873551e94f2deed6143947276b332a3/packages/core/src/index.ts); [packages/cli/src/index.ts](https://github.com/waqas-rashid1/agent-tape/blob/0aac7de24873551e94f2deed6143947276b332a3/packages/cli/src/index.ts); [README.md](https://github.com/waqas-rashid1/agent-tape/blob/0aac7de24873551e94f2deed6143947276b332a3/README.md); [docs/upgrade-0.2.md](https://github.com/waqas-rashid1/agent-tape/blob/0aac7de24873551e94f2deed6143947276b332a3/docs/upgrade-0.2.md)
- Basis: structural
- Confidence: high
- Caveats: Pinned source inspection only; no live provider call, CI integration run or independent audit claimed.

### Absence scope

- Surfaces inspected: Counterfactual/partial replay, traceDiff, init/doctor and SDK API.
- Plausible first-party paths checked: Checked prompt experiments, candidate module and override scenarios.
- Why no material first-party path remains: They evaluate caller-chosen changes within recorded context; no sensing, prospective decision and adoption loop.

## S5 — Policy

- State: —
- Function: Resolve ultimate identity or governing policy at declared boundary.
- Disturbance / variety regulated: Potential fidelity/safety choices for replay and redaction.
- Decisive decision or feedback right: Fixed integrity/matching/redaction rules and user-selected options.
- Decision owner: Developer configures invocation, deterministic runtime enforces.
- Supporting / enforcement mechanisms: strict/structural profiles, mode flags, scrub/verify rules.
- Closure path: Requested policy governs one command, no identity/policy dispute raised to legitimate authority and returned.
- Why this is / is not agent-owned: Selecting a mode or configuring evidence privacy is not an authoritative organizational policy-resolution loop.
- Evidence: [packages/core/src/index.ts](https://github.com/waqas-rashid1/agent-tape/blob/0aac7de24873551e94f2deed6143947276b332a3/packages/core/src/index.ts); [packages/cli/src/index.ts](https://github.com/waqas-rashid1/agent-tape/blob/0aac7de24873551e94f2deed6143947276b332a3/packages/cli/src/index.ts); [packages/core/src/scrub.ts](https://github.com/waqas-rashid1/agent-tape/blob/0aac7de24873551e94f2deed6143947276b332a3/packages/core/src/scrub.ts); [docs/upgrade-0.2.md](https://github.com/waqas-rashid1/agent-tape/blob/0aac7de24873551e94f2deed6143947276b332a3/docs/upgrade-0.2.md)
- Basis: structural
- Confidence: high
- Caveats: Pinned source inspection only; no live provider call, CI integration run or independent audit claimed.

### Absence scope

- Surfaces inspected: CLI mode/matching settings, SDK constructor, integrity and scrub.
- Plausible first-party paths checked: Checked mode selection and redact policies as agent/parent ultimate-policy closure.
- Why no material first-party path remains: No agentic authority or returned policy-decision mechanism in tool boundary.

## Recursion

Subprocess isolation and wrapper nesting are not organizational recursion.

## Variety and escalation

Tape matching, integrity and boundary errors constrain replay; explicit verdicts and diagnostics help the caller, but no first-party organizational escalation path is supplied.

## Evidence gaps

Source-defined SDK/CLI behavior and documented examples inspected; no live models or external caller integrations executed. Exclusion is boundary-specific, not a claim that AgentTape cannot support a broader agent harness.

