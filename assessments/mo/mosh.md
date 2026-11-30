---
harness_id: mosh
project_name: mosh
repository: https://github.com/robertguss/mosh
review_ref: 3a97127e862dd1682137c0212163ad650a0d8eb3
reviewed_at: 2026-11-30
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: A
autonomy_s3: P
autonomy_s3_star: C
autonomy_s4: P
autonomy_s5: —
---

# mosh

## Review boundary

- System in focus: The Mosh Mo daemon, shipped Rust CLI/TUI, and their session, world, delegation and extension runtime.
- Purpose and identity: Carry out coding work in a local repository with model tool calls, controlled changes and persistent evidence.
- Relevant environment: Local project and tools, configured model providers, Mo/Arvo/MoDB dependencies and locally supplied extension modules.
- Standard-distribution boundary: Daemon sessions and inbox, model loop, built-in tools, first-party child sessions and world projections, and extension registration and use.
- Credited operating / distribution surfaces: Shipped daemon, Rust clients, world tools, restricted child roles, approval path and extension client/host.
- Adjacent first-party surfaces excluded from ownership: Repository benchmark scripts, build/release CI, demonstration integrations, dependency APIs outside shipped routes and external model services.
- First-party operating / deployment modes considered: Interactive and one-shot native sessions, isolated delegation, branch speculation and operator-managed extension activation.
- Recursion level: The root coding session and the child work and capabilities it governs.
- Reviewed revision: 3a97127e862dd1682137c0212163ad650a0d8eb3
- Observation date: 2026-11-30
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Mosh rehydrates session state into a model loop and stores tool results before the next step. A model can delegate scoped work to child sessions, request world leases and receive scoped diff and cost records. The CLI can compare parallel worlds and land one. Extension proposals are checked and recorded before an operator can activate them for subsequent model tool calls. [src/main.mo#L40][src-1] · [src/daemon/worker.mo#L37][src-2] · [src/runner/loop.mo#L1545][src-3] · [src/runner/loop.mo#L1013][src-4] · [src/runner/tools.mo#L183][src-5] · [src/worlds/projection.mo#L265][src-6] · [tui/src/lib.rs#L256][src-7] · [src/extensions/host.mo#L243][src-8] · [src/runner/tools.mo#L1636][src-9]

## Operational model

The root and child model sessions determine substantive actions. Isolation, leases, spend caps, compiler checks and approval checkpoints enforce constraints. The local operator can take over live commitments and approve capability changes in the shipped interface.

## S1 — Operations

- State: A
- Function: Achieve a scoped repository change or coding answer through model-directed work.
- Disturbance / variety regulated: Changing workspace evidence, task uncertainty, and success or failure of edits and checks.
- Decisive decision or feedback right: Choose actions and tasks for scoped children, consume observations, and decide when to return a result.
- Decision owner: The model agent in the native daemon loop.
- Supporting / enforcement mechanisms: Provider client, tool registry, persistent MoDB session state, inbox and sandbox.
- Closure path: The loop records returned model/tool messages and rehydrates them for later iterations until a result or pause.
- Why this is / is not agent-owned: Deterministic recon and guards constrain observations and effects. They do not choose the substantive coding actions.
- Evidence: [src/main.mo#L40][src-1] · [src/daemon/worker.mo#L37][src-2] · [src/runner/loop.mo#L1332][src-10] · [src/runner/loop.mo#L1545][src-3] · [src/runner/loop.mo#L1713][src-11] · [src/runner/loop.mo#L1860][src-12]
- Basis: Structural, from the pinned first-party source.
- Confidence: High for the bounded source claim.
- Caveats: Source inspection. Live provider behavior was outside this review.
- Boundary reachability: The shipped session run and drain routes call the model loop after creating or rehydrating the configured session.

## S2 — Coordination

- State: A
- Function: Regulate collisions among model sessions that can modify the same source repository.
- Disturbance / variety regulated: An implementation child and the main agent or a separate speculative branch may touch overlapping files from different states.
- Decisive decision or feedback right: Choose isolated delegation and path scope, use the returned changed-file evidence, and decide whether to land, revise or drop a conflicting world.
- Decision owner: The root model agent in the tool-driven delegation/world mode.
- Supporting / enforcement mechanisms: Scoped child workspaces, file claims, diffs, baseline hashes and land/drop transaction state.
- Closure path: World conflict or diff evidence returns to the model as tool output; updated workspace/recon state affects later root or child actions.
- Why this is / is not agent-owned: The source tools enforce path claims and drift checks. The model makes isolation, delegation and reconciliation decisions within that path.
- Evidence: [src/runner/tools.mo#L183][src-5] · [src/runner/tools.mo#L644][src-13] · [src/runner/delegate.mo#L131][src-14] · [src/runner/loop.mo#L839][src-15] · [src/runner/loop.mo#L1013][src-4] · [src/worlds/projection.mo#L265][src-6] · [src/worlds/projection.mo#L709][src-16]
- Basis: Structural, from the pinned first-party source.
- Confidence: High for the bounded source claim.
- Caveats: Source inspection. Live provider behavior was outside this review.
- Boundary reachability: Both delegate and world tools are in the shipped schema and routed by the native model loop.
- Distinct S1 units: Root coding session and implementation child model sessions operating on their own bounded tasks.
- Inter-S1 disturbance: Overlapping modifications can make one unit's baseline stale or overwrite another unit's work at landing.
- Attenuating coordination relation: The root delegates in separate worlds, allocates path claims and controls integration from observed diffs and conflicts.
- Feedback into subsequent S1 behaviour: Child diff summaries and source-drift or lease results return in the tool channel, informing the next assignment or edit/landing decision.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: Tracked file scope, isolated writes and changed-baseline detection address interference between editing units.

## S3 — Inside-and-now control

- State: P
- Function: Control current session commitments and decide which experimental workspace may replace current working state.
- Disturbance / variety regulated: Parallel branch outputs contend for the same main workspace, and an active tool or turn may exceed the operator's intended scope.
- Decisive decision or feedback right: Select a branch to land, stop or steer in-flight work, or authorize a pending action under current session constraints.
- Decision owner: The trusted local operator in the bundled interactive mode.
- Supporting / enforcement mechanisms: Live session and world views, tracked verification/diff/cost records, persistent inbox, and resumed approvals.
- Closure path: The operator's world selection lands its changes and drops siblings. A run-bound approval or steer returns into the current model loop and governs subsequent operations.
- Why this is / is not agent-owned: Human branch selection and live intervention exercise this control. The CLI's optional first-passing rule and model request for a child cap are bounded execution or local delegation decisions.
- Evidence: [src/daemon/server.mo#L1287][src-17] · [src/daemon/server.mo#L1386][src-18] · [src/worlds/speculate.mo#L297][src-19] · [src/daemon/worker.mo#L273][src-20] · [src/runner/loop.mo#L1569][src-21] · [src/runner/loop.mo#L1917][src-22] · [tui/src/app.rs][src-23]
- Basis: Structural, from the pinned first-party source.
- Confidence: High for the bounded source claim.
- Caveats: This grade describes the operator-driven standard mode and its decision return. It makes no access-control assurance about the daemon deployment.
- Boundary reachability: Bundled TUI and local API routes show actual ongoing work and route qualified decisions to world landing or resume.
- Whole-system current view: At root-session level the operator can inspect live session activity, cost and pending approvals together with branch status, verification and diffs.
- Current-control decision scope: Select one current implementation commitment for the shared workspace, or interrupt/steer current operations using that state.

## S3* — Complementary audit

- State: C
- Function: Construct a complementary check of a model's implementation claim using original repository/tool evidence.
- Disturbance / variety regulated: A producing agent can finish with an inaccurate claim about code or checks.
- Decisive decision or feedback right: Compose a concrete claim-to-review brief and disposition around the shipped restricted verifier and evidence paths.
- Decision owner: The calling model or operator composes the audit; a separate verifier session supplies the configured judgment when used.
- Supporting / enforcement mechanisms: Dedicated verify-role tool allowlist, separate child prompt/history, native repository checks, and delegation result records.
- Closure path: The verifier derives check evidence independently and returns its output into the producer's tool context. The caller supplies the claim, action threshold and correction decision.
- Why this is / is not agent-owned: The standard distribution supplies concrete verify-specific permissions, a separate inference loop and a result channel. It leaves the actual audit assignment and corrective disposition to the caller.
- Evidence: [src/runner/tools.mo#L209][src-24] · [src/runner/delegate.mo#L68][src-25] · [src/runner/loop.mo#L839][src-15] · [src/runner/loop.mo#L957][src-26] · [src/runner/loop.mo#L1013][src-4] · [src/runner/loop.mo#L1140][src-27] · [src/daemon/worker.mo#L326][src-28]
- Basis: Structural, from the pinned first-party source.
- Confidence: High for the bounded source claim.
- Caveats: The branch verification flag follows a deterministic check script and can lack a configured check. It does not establish an agent-owned routine audit by itself.
- Boundary reachability: The shipped delegate schema permits verify, dispatches a separate allowed-tool session, and records its returned result for the calling model.
- Claim being audited: A chosen implementation or verification assertion from a producing turn.
- Ordinary reporting path: The root or worker agent's normal response and tool transcript.
- Complementary access path: Fresh verifier session with direct repository inspection and check tools. A branch worker also supplies a separate compiler/check readback.
- Independence boundary: The verify role has its own session/prompt and restricted tools rather than the producer's editable context. Provider or underlying workspace may be shared.
- Who acts on findings: The model/owner that commissioned the verification receives results and decides the correction or continuation.

## S4 — Outside-and-then intelligence

- State: P
- Function: Select a new operating capability for future task/tool needs from a concrete extension proposal.
- Disturbance / variety regulated: Local project and toolchain requirements can outgrow the supplied tool set or change the risk and capability of an available module.
- Decisive decision or feedback right: Approve or withhold a specific validated module under the installed capability envelope, including after module change.
- Decision owner: The trusted operator invoking activation in the supported local CLI/API mode.
- Supporting / enforcement mechanisms: Capability/export inspection, compiler and test checks, hash-bound pending registration, approval record, and confined execution.
- Closure path: Approval records the extension as active; subsequent tool invocations can run the registered module. Changed source invalidates the previous hash-bound result and demands a new decision.
- Why this is / is not agent-owned: The model may propose and preflight a capability. The operator retains the decision that returns the new capability to the agent loop.
- Evidence: [src/runner/tools.mo#L221][src-29] · [src/runner/tools.mo#L1705][src-30] · [src/runner/tools.mo#L1744][src-31] · [src/extensions/host.mo#L91][src-32] · [src/extensions/host.mo#L173][src-33] · [src/extensions/host.mo#L244][src-34] · [src/extensions/host.mo#L377][src-35] · [src/daemon/server.mo#L1520][src-36]
- Basis: Structural, from the pinned first-party source.
- Confidence: High for the bounded source claim.
- Caveats: This grade concerns the supported operator-driven activation path. The pinned API carries caller-supplied approval fields, so authenticated admin isolation is outside the evidence claim.
- Boundary reachability: The model-facing ext propose/run tools and operator activation command use the same host record and dispatch checks.
- External distinction: Capability and risk differences in workspace-supplied modules and their toolchain checks relative to the installed operating tool set.
- Future / prospective distinction: A proposed verified extension changes the set of actions expected to be available during later turns or tasks.
- Adaptation option generated: A concrete candidate module with reported exports, capability diff, check results and risk.
- Path back into current capability / S3: The local parent accepts the candidate; the approved ID and hash become executable through the same agent tool interface.

## S5 — Policy and identity

- State: —
- Function: Resolve ultimate identity or policy at the root installation boundary.
- Disturbance / variety regulated: Conflicting operating mandate or replacement of governing constraints.
- Decisive decision or feedback right: No qualifying function-specific decision is shipped in the reviewed mode.
- Decision owner: No qualifying decision owner identified at this boundary.
- Supporting / enforcement mechanisms: Permission rules, static hard invariants, case approvals and an optional extension-host parameter for a policy proposal.
- Closure path: Tool calls observe the loaded rules. Activation returns a specific capability within that envelope.
- Why this is / is not agent-owned: The built-in proposals for extensions do not activate a different ultimate policy. The broader invariant constructor is not supplied by the normal routes.
- Evidence: [src/security/policy.mo#L185][src-37] · [src/security/policy.mo#L379][src-38] · [src/extensions/host.mo#L173][src-33] · [src/runner/tools.mo#L1705][src-30] · [src/daemon/server.mo#L1511][src-39] · [src/runner/loop.mo#L643][src-40]
- Basis: Structural, from the pinned first-party source.
- Confidence: High for the bounded source claim.
- Caveats: Source inspection. Live provider behavior was outside this review.

### Absence scope

- Surfaces inspected: Workspace policy evaluation, standard approval/extension inputs, and loaded governance instructions.
- Plausible first-party paths checked: Hard rule conflicts, scoped approval, extension-invariant proposals, and instructions discovered across touched paths.
- Why no material first-party path remains: The normal tool and daemon proposal entry points pass no dynamic invariant policy proposal. Configuration and discovered instructions are used as inputs without a shipped governing identity decision and return.

## Distributed OSS parent arrangement

The assessed parent is the local operator. Project governance, installed tool providers and other operator instances are outside the session recursion.

## Self-hosted and non-human modes

The included daemon/clients supply model and owner controls. This review credits these local interfaces in the documented trusted deployment.

## Recursion

A root session can create scoped operating model sessions, with restricted tools and bounded budget. Speculative worlds provide separate effect boundaries.

## Variety and escalation

Recognized conflicts, budget limits, approval pauses and drift report through the session. Operator decisions can land/dismiss a commitment or return through the approval path.

## Evidence gaps

The exact pinned implementation was reviewed without running provider, daemon or sandbox integrations. The audit grade concerns the constructor path and its declared restrictions.

[src-1]: https://github.com/robertguss/mosh/blob/3a97127e862dd1682137c0212163ad650a0d8eb3/src/main.mo#L40
[src-2]: https://github.com/robertguss/mosh/blob/3a97127e862dd1682137c0212163ad650a0d8eb3/src/daemon/worker.mo#L37
[src-3]: https://github.com/robertguss/mosh/blob/3a97127e862dd1682137c0212163ad650a0d8eb3/src/runner/loop.mo#L1545
[src-4]: https://github.com/robertguss/mosh/blob/3a97127e862dd1682137c0212163ad650a0d8eb3/src/runner/loop.mo#L1013
[src-5]: https://github.com/robertguss/mosh/blob/3a97127e862dd1682137c0212163ad650a0d8eb3/src/runner/tools.mo#L183
[src-6]: https://github.com/robertguss/mosh/blob/3a97127e862dd1682137c0212163ad650a0d8eb3/src/worlds/projection.mo#L265
[src-7]: https://github.com/robertguss/mosh/blob/3a97127e862dd1682137c0212163ad650a0d8eb3/tui/src/lib.rs#L256
[src-8]: https://github.com/robertguss/mosh/blob/3a97127e862dd1682137c0212163ad650a0d8eb3/src/extensions/host.mo#L243
[src-9]: https://github.com/robertguss/mosh/blob/3a97127e862dd1682137c0212163ad650a0d8eb3/src/runner/tools.mo#L1636
[src-10]: https://github.com/robertguss/mosh/blob/3a97127e862dd1682137c0212163ad650a0d8eb3/src/runner/loop.mo#L1332
[src-11]: https://github.com/robertguss/mosh/blob/3a97127e862dd1682137c0212163ad650a0d8eb3/src/runner/loop.mo#L1713
[src-12]: https://github.com/robertguss/mosh/blob/3a97127e862dd1682137c0212163ad650a0d8eb3/src/runner/loop.mo#L1860
[src-13]: https://github.com/robertguss/mosh/blob/3a97127e862dd1682137c0212163ad650a0d8eb3/src/runner/tools.mo#L644
[src-14]: https://github.com/robertguss/mosh/blob/3a97127e862dd1682137c0212163ad650a0d8eb3/src/runner/delegate.mo#L131
[src-15]: https://github.com/robertguss/mosh/blob/3a97127e862dd1682137c0212163ad650a0d8eb3/src/runner/loop.mo#L839
[src-16]: https://github.com/robertguss/mosh/blob/3a97127e862dd1682137c0212163ad650a0d8eb3/src/worlds/projection.mo#L709
[src-17]: https://github.com/robertguss/mosh/blob/3a97127e862dd1682137c0212163ad650a0d8eb3/src/daemon/server.mo#L1287
[src-18]: https://github.com/robertguss/mosh/blob/3a97127e862dd1682137c0212163ad650a0d8eb3/src/daemon/server.mo#L1386
[src-19]: https://github.com/robertguss/mosh/blob/3a97127e862dd1682137c0212163ad650a0d8eb3/src/worlds/speculate.mo#L297
[src-20]: https://github.com/robertguss/mosh/blob/3a97127e862dd1682137c0212163ad650a0d8eb3/src/daemon/worker.mo#L273
[src-21]: https://github.com/robertguss/mosh/blob/3a97127e862dd1682137c0212163ad650a0d8eb3/src/runner/loop.mo#L1569
[src-22]: https://github.com/robertguss/mosh/blob/3a97127e862dd1682137c0212163ad650a0d8eb3/src/runner/loop.mo#L1917
[src-23]: https://github.com/robertguss/mosh/blob/3a97127e862dd1682137c0212163ad650a0d8eb3/tui/src/app.rs
[src-24]: https://github.com/robertguss/mosh/blob/3a97127e862dd1682137c0212163ad650a0d8eb3/src/runner/tools.mo#L209
[src-25]: https://github.com/robertguss/mosh/blob/3a97127e862dd1682137c0212163ad650a0d8eb3/src/runner/delegate.mo#L68
[src-26]: https://github.com/robertguss/mosh/blob/3a97127e862dd1682137c0212163ad650a0d8eb3/src/runner/loop.mo#L957
[src-27]: https://github.com/robertguss/mosh/blob/3a97127e862dd1682137c0212163ad650a0d8eb3/src/runner/loop.mo#L1140
[src-28]: https://github.com/robertguss/mosh/blob/3a97127e862dd1682137c0212163ad650a0d8eb3/src/daemon/worker.mo#L326
[src-29]: https://github.com/robertguss/mosh/blob/3a97127e862dd1682137c0212163ad650a0d8eb3/src/runner/tools.mo#L221
[src-30]: https://github.com/robertguss/mosh/blob/3a97127e862dd1682137c0212163ad650a0d8eb3/src/runner/tools.mo#L1705
[src-31]: https://github.com/robertguss/mosh/blob/3a97127e862dd1682137c0212163ad650a0d8eb3/src/runner/tools.mo#L1744
[src-32]: https://github.com/robertguss/mosh/blob/3a97127e862dd1682137c0212163ad650a0d8eb3/src/extensions/host.mo#L91
[src-33]: https://github.com/robertguss/mosh/blob/3a97127e862dd1682137c0212163ad650a0d8eb3/src/extensions/host.mo#L173
[src-34]: https://github.com/robertguss/mosh/blob/3a97127e862dd1682137c0212163ad650a0d8eb3/src/extensions/host.mo#L244
[src-35]: https://github.com/robertguss/mosh/blob/3a97127e862dd1682137c0212163ad650a0d8eb3/src/extensions/host.mo#L377
[src-36]: https://github.com/robertguss/mosh/blob/3a97127e862dd1682137c0212163ad650a0d8eb3/src/daemon/server.mo#L1520
[src-37]: https://github.com/robertguss/mosh/blob/3a97127e862dd1682137c0212163ad650a0d8eb3/src/security/policy.mo#L185
[src-38]: https://github.com/robertguss/mosh/blob/3a97127e862dd1682137c0212163ad650a0d8eb3/src/security/policy.mo#L379
[src-39]: https://github.com/robertguss/mosh/blob/3a97127e862dd1682137c0212163ad650a0d8eb3/src/daemon/server.mo#L1511
[src-40]: https://github.com/robertguss/mosh/blob/3a97127e862dd1682137c0212163ad650a0d8eb3/src/runner/loop.mo#L643
