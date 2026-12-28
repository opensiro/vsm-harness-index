---
harness_id: agent-harness-xfrr
project_name: Agent Harness (xfrr)
repository: https://github.com/xfrr/agent-harness
review_ref: 0729fae26465b4d7a83d88500d31a55139ce81fe
reviewed_at: 2026-12-28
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

# Agent Harness (xfrr)

## Review boundary

- System in focus: The distributed Agent Harness CLI, generated adapters, optional session features and shipped evaluation tooling.
- Purpose and identity: Compose shared Markdown instructions into external coding-client formats, manage private local preferences and evaluate configuration/capture evidence.
- Relevant environment: A contributor or operator, consumer project files, external coding clients, and an independently operated execution host for trials.
- Standard-distribution boundary: The versioned Node CLI and included rule, adapter, session, memory and evaluation modules.
- Credited operating / distribution surfaces: Composition, check and sync, opt-in native-session hooks and MCP, offline evaluations, live-trial preparation and imported captures.
- Adjacent first-party surfaces excluded from ownership: Externally installed clients, model providers, trusted live-trial broker implementation and private user stores.
- First-party operating / deployment modes considered: Standalone or local checkout CLI, progressive and hybrid native loading, configured trusted host, offline evaluation.
- Recursion level: One distribution of a configuration and evidence toolkit. External client sessions remain separate operational systems.
- Reviewed revision: 0729fae26465b4d7a83d88500d31a55139ce81fe
- Observation date: 2026-12-28
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.10
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.10

## Repository architecture

The package routes commands to composition, native synchronization, session memory or evaluation. The evaluator can prepare a native/API trial, but actual execution needs an injected lease broker with credentials and independent host controls. [package.json](https://github.com/xfrr/agent-harness/blob/0729fae26465b4d7a83d88500d31a55139ce81fe/package.json), [cli/harness.mjs](https://github.com/xfrr/agent-harness/blob/0729fae26465b4d7a83d88500d31a55139ce81fe/cli/harness.mjs#L33-L72), [evaluations/engine/cli.mjs](https://github.com/xfrr/agent-harness/blob/0729fae26465b4d7a83d88500d31a55139ce81fe/evaluations/engine/cli.mjs#L94-L108), [evaluations/adapters/trials.mjs](https://github.com/xfrr/agent-harness/blob/0729fae26465b4d7a83d88500d31a55139ce81fe/evaluations/adapters/trials.mjs#L101-L146), [docs/sessions.md](https://github.com/xfrr/agent-harness/blob/0729fae26465b4d7a83d88500d31a55139ce81fe/docs/sessions.md).

## Operational model

A human invokes composition or configures hooks. The CLI applies deterministic rules, emits instructions, recalls or consolidates operator-supplied observations, and grades fixture or imported evidence. The external coding client owns its task actions. The shipped eval CLI does not wire a live broker when calling the trial executor.

## S1 — Operations

- State: —
- Function: Model-directed operational action against a task environment.
- Disturbance / variety regulated: Generated client guidance and varied consumer projects.
- Decisive decision or feedback right: No first-party model decision-to-action-to-observation-to-next-action loop was found.
- Decision owner: The external client chooses its own actions; the user and deterministic CLI control composition.
- Supporting / enforcement mechanisms: Source rule selection, native file generation, session hook context, prepared trials and fixture checks.
- Closure path: Composition yields files; live eval needs an external lease broker; neither path returns observations to a bundled operational model.
- Boundary reachability: Checked CLI entry, sync, private hooks, offline runner and the live-trial entrypoint.
- Why this is / is not agent-owned: No shipped actor is authorized/wired to take general operational actions from model decisions and consume tool observations. Candidate assessment is excluded-no-agentic-vsm.
- Evidence: [cli/harness.mjs](https://github.com/xfrr/agent-harness/blob/0729fae26465b4d7a83d88500d31a55139ce81fe/cli/harness.mjs#L33-L72), [cli/native.mjs](https://github.com/xfrr/agent-harness/blob/0729fae26465b4d7a83d88500d31a55139ce81fe/cli/native.mjs#L127-L188), [cli/session.mjs](https://github.com/xfrr/agent-harness/blob/0729fae26465b4d7a83d88500d31a55139ce81fe/cli/session.mjs#L72-L104), [evaluations/engine/cli.mjs](https://github.com/xfrr/agent-harness/blob/0729fae26465b4d7a83d88500d31a55139ce81fe/evaluations/engine/cli.mjs#L94-L109), [evaluations/adapters/trials.mjs](https://github.com/xfrr/agent-harness/blob/0729fae26465b4d7a83d88500d31a55139ce81fe/evaluations/adapters/trials.mjs#L101-L146)
- Basis: structural
- Confidence: high
- Caveats: Installed coding clients can act autonomously in their own boundary.

### Absence scope

- Surfaces inspected: [cli/harness.mjs](https://github.com/xfrr/agent-harness/blob/0729fae26465b4d7a83d88500d31a55139ce81fe/cli/harness.mjs#L33-L72), [cli/native.mjs](https://github.com/xfrr/agent-harness/blob/0729fae26465b4d7a83d88500d31a55139ce81fe/cli/native.mjs#L127-L188), [cli/session.mjs](https://github.com/xfrr/agent-harness/blob/0729fae26465b4d7a83d88500d31a55139ce81fe/cli/session.mjs#L72-L104), [evaluations/engine/cli.mjs](https://github.com/xfrr/agent-harness/blob/0729fae26465b4d7a83d88500d31a55139ce81fe/evaluations/engine/cli.mjs#L94-L109), [evaluations/adapters/trials.mjs](https://github.com/xfrr/agent-harness/blob/0729fae26465b4d7a83d88500d31a55139ce81fe/evaluations/adapters/trials.mjs#L101-L146)
- Plausible first-party paths checked: Checked CLI entry, sync, private hooks, offline runner and the live-trial entrypoint.
- Why no material first-party path remains: No shipped actor is authorized/wired to take general operational actions from model decisions and consume tool observations. Candidate assessment is excluded-no-agentic-vsm.

## S2 — Coordination

- State: —
- Function: Stabilization between distinct operational units.
- Disturbance / variety regulated: Potential inconsistent instructions or interference among external sessions.
- Decisive decision or feedback right: No inter-client feedback that adjusts operational behavior in response to in-boundary interference.
- Decision owner: Compiler resolves rule precedence; session store enforces deterministic scoping.
- Supporting / enforcement mechanisms: Shared rules, per-agent output formats, project locks and distinct session observations.
- Closure path: Generated instructions become static client inputs; memory consolidation concerns scoped preferences.
- Boundary reachability: Checked cross-client adapters, conflict commands and session stage/end.
- Why this is / is not agent-owned: Common guidance and state isolation do not implement agent-mediated or constructor inter-S1 adjustment with feedback between units.
- Evidence: [cli/README.md](https://github.com/xfrr/agent-harness/blob/0729fae26465b4d7a83d88500d31a55139ce81fe/cli/README.md#L17-L38), [adapters/session.mjs](https://github.com/xfrr/agent-harness/blob/0729fae26465b4d7a83d88500d31a55139ce81fe/adapters/session.mjs), [cli/session.mjs](https://github.com/xfrr/agent-harness/blob/0729fae26465b4d7a83d88500d31a55139ce81fe/cli/session.mjs#L72-L104), [docs/sessions.md](https://github.com/xfrr/agent-harness/blob/0729fae26465b4d7a83d88500d31a55139ce81fe/docs/sessions.md#L94-L124)
- Basis: structural
- Confidence: high
- Caveats: No integrated S1 coding unit is present in the assessed toolkit.

### Absence scope

- Surfaces inspected: [cli/README.md](https://github.com/xfrr/agent-harness/blob/0729fae26465b4d7a83d88500d31a55139ce81fe/cli/README.md#L17-L38), [adapters/session.mjs](https://github.com/xfrr/agent-harness/blob/0729fae26465b4d7a83d88500d31a55139ce81fe/adapters/session.mjs), [cli/session.mjs](https://github.com/xfrr/agent-harness/blob/0729fae26465b4d7a83d88500d31a55139ce81fe/cli/session.mjs#L72-L104), [docs/sessions.md](https://github.com/xfrr/agent-harness/blob/0729fae26465b4d7a83d88500d31a55139ce81fe/docs/sessions.md#L94-L124)
- Plausible first-party paths checked: Checked cross-client adapters, conflict commands and session stage/end.
- Why no material first-party path remains: Common guidance and state isolation do not implement agent-mediated or constructor inter-S1 adjustment with feedback between units.

## S3 — Inside-and-now control

- State: —
- Function: Control of current whole-system operations.
- Disturbance / variety regulated: Potential competing client workloads or bad generated output.
- Decisive decision or feedback right: No aggregate workload/resource decision sent back into local S1 operations.
- Decision owner: An operator invokes check/doctor; the CLI reconciles generated files deterministically.
- Supporting / enforcement mechanisms: Validation, synchronization, project record and evaluation reports.
- Closure path: Write/check results change generated artifacts or inform the operator.
- Boundary reachability: Checked native check/repair, project surface and evaluation dispatch.
- Why this is / is not agent-owned: These paths validate configurations and cases; absent a wired control actor/path over ongoing agent operations.
- Evidence: [cli/harness.mjs](https://github.com/xfrr/agent-harness/blob/0729fae26465b4d7a83d88500d31a55139ce81fe/cli/harness.mjs#L35-L72), [cli/native.mjs](https://github.com/xfrr/agent-harness/blob/0729fae26465b4d7a83d88500d31a55139ce81fe/cli/native.mjs#L127-L188), [evaluations/engine/cli.mjs](https://github.com/xfrr/agent-harness/blob/0729fae26465b4d7a83d88500d31a55139ce81fe/evaluations/engine/cli.mjs)
- Basis: structural
- Confidence: high
- Caveats: The external client's own statistics and permissions were not borrowed.

### Absence scope

- Surfaces inspected: [cli/harness.mjs](https://github.com/xfrr/agent-harness/blob/0729fae26465b4d7a83d88500d31a55139ce81fe/cli/harness.mjs#L35-L72), [cli/native.mjs](https://github.com/xfrr/agent-harness/blob/0729fae26465b4d7a83d88500d31a55139ce81fe/cli/native.mjs#L127-L188), [evaluations/engine/cli.mjs](https://github.com/xfrr/agent-harness/blob/0729fae26465b4d7a83d88500d31a55139ce81fe/evaluations/engine/cli.mjs)
- Plausible first-party paths checked: Checked native check/repair, project surface and evaluation dispatch.
- Why no material first-party path remains: These paths validate configurations and cases; absent a wired control actor/path over ongoing agent operations.

## S3* — Complementary audit

- State: —
- Function: Complementary audit of ongoing agent operations.
- Disturbance / variety regulated: Potential mismatch between rendered guidance and client behavior.
- Decisive decision or feedback right: No complementary audit route with a feedback right into a shipped operating controller.
- Decision owner: Fixture assertions and human/externally supplied observers.
- Supporting / enforcement mechanisms: Offline test engine, native capture import, rubric and comparison commands.
- Closure path: Reports terminate in screens/files or external review; no return into an operating controller was found.
- Boundary reachability: Checked executable fixtures, native capture/trial and semantic-review routes.
- Why this is / is not agent-owned: The evaluation package is real but local trials are fixture or external evidence, with no complementary control closure over a deployed first-party operational loop.
- Evidence: [evaluations/engine/runner.mjs](https://github.com/xfrr/agent-harness/blob/0729fae26465b4d7a83d88500d31a55139ce81fe/evaluations/engine/runner.mjs), [evaluations/engine/cli.mjs](https://github.com/xfrr/agent-harness/blob/0729fae26465b4d7a83d88500d31a55139ce81fe/evaluations/engine/cli.mjs#L77-L108), [evaluations/adapters/collect.mjs](https://github.com/xfrr/agent-harness/blob/0729fae26465b4d7a83d88500d31a55139ce81fe/evaluations/adapters/collect.mjs), [evaluations/README.md](https://github.com/xfrr/agent-harness/blob/0729fae26465b4d7a83d88500d31a55139ce81fe/evaluations/README.md)
- Basis: structural
- Confidence: high
- Caveats: An organization may separately adopt the evaluator as an audit component.

### Absence scope

- Surfaces inspected: [evaluations/engine/runner.mjs](https://github.com/xfrr/agent-harness/blob/0729fae26465b4d7a83d88500d31a55139ce81fe/evaluations/engine/runner.mjs), [evaluations/engine/cli.mjs](https://github.com/xfrr/agent-harness/blob/0729fae26465b4d7a83d88500d31a55139ce81fe/evaluations/engine/cli.mjs#L77-L108), [evaluations/adapters/collect.mjs](https://github.com/xfrr/agent-harness/blob/0729fae26465b4d7a83d88500d31a55139ce81fe/evaluations/adapters/collect.mjs), [evaluations/README.md](https://github.com/xfrr/agent-harness/blob/0729fae26465b4d7a83d88500d31a55139ce81fe/evaluations/README.md)
- Plausible first-party paths checked: Checked executable fixtures, native capture/trial and semantic-review routes.
- Why no material first-party path remains: The evaluation package is real but local trials are fixture or external evidence, with no complementary control closure over a deployed first-party operational loop.

## S4 — Outside-and-then intelligence

- State: —
- Function: External/prospective intelligence that adapts capability.
- Disturbance / variety regulated: Changing client options and recurring user preferences.
- Decisive decision or feedback right: No shipped path from future-oriented external analysis to revised operational capability.
- Decision owner: Host/operator decides when to supply observations or adopt evaluations; the runtime applies promotion rules.
- Supporting / enforcement mechanisms: Capability probe, capture comparison, preference activation and recalled context.
- Closure path: User corrections can affect later context; probe output informs an operator. Neither feeds a shipped prospective option and current capability decision.
- Boundary reachability: Checked preference staging/recall, executable comparison, client probe and trial results.
- Why this is / is not agent-owned: Rules apply supplied preferences and evaluate artifacts, with no closed external/prospective adaptation process for an in-boundary harness.
- Evidence: [docs/memory.md](https://github.com/xfrr/agent-harness/blob/0729fae26465b4d7a83d88500d31a55139ce81fe/docs/memory.md#L85-L118), [docs/sessions.md](https://github.com/xfrr/agent-harness/blob/0729fae26465b4d7a83d88500d31a55139ce81fe/docs/sessions.md#L94-L124), [cli/session.mjs](https://github.com/xfrr/agent-harness/blob/0729fae26465b4d7a83d88500d31a55139ce81fe/cli/session.mjs#L72-L104), [evaluations/engine/cli.mjs](https://github.com/xfrr/agent-harness/blob/0729fae26465b4d7a83d88500d31a55139ce81fe/evaluations/engine/cli.mjs#L65-L109)
- Basis: structural
- Confidence: high
- Caveats: The deterministic memory return is reachable, but is a preference mechanism.

### Absence scope

- Surfaces inspected: [docs/memory.md](https://github.com/xfrr/agent-harness/blob/0729fae26465b4d7a83d88500d31a55139ce81fe/docs/memory.md#L85-L118), [docs/sessions.md](https://github.com/xfrr/agent-harness/blob/0729fae26465b4d7a83d88500d31a55139ce81fe/docs/sessions.md#L94-L124), [cli/session.mjs](https://github.com/xfrr/agent-harness/blob/0729fae26465b4d7a83d88500d31a55139ce81fe/cli/session.mjs#L72-L104), [evaluations/engine/cli.mjs](https://github.com/xfrr/agent-harness/blob/0729fae26465b4d7a83d88500d31a55139ce81fe/evaluations/engine/cli.mjs#L65-L109)
- Plausible first-party paths checked: Checked preference staging/recall, executable comparison, client probe and trial results.
- Why no material first-party path remains: Rules apply supplied preferences and evaluate artifacts, with no closed external/prospective adaptation process for an in-boundary harness.

## S5 — Policy and identity

- State: —
- Function: Ultimate identity and policy decision affecting operations.
- Disturbance / variety regulated: A project may change precedence or sharing policy.
- Decisive decision or feedback right: No ultimate-policy issue and governing decision return pathway in deployed operations.
- Decision owner: Maintainers and users choose policy files and private-scope configuration.
- Supporting / enforcement mechanisms: Compiler precedence, privacy boundaries, explicit activation.
- Closure path: File changes influence later compilation; no operative dispute/referral and return was found.
- Boundary reachability: Checked configuration, handling of conflicts and session scope selection.
- Why this is / is not agent-owned: The system realizes admin-authored preferences and policy artifacts without a first-party agent or bounded parent-governed ultimate-policy process.
- Evidence: [cli/README.md](https://github.com/xfrr/agent-harness/blob/0729fae26465b4d7a83d88500d31a55139ce81fe/cli/README.md#L17-L63), [cli/harness.mjs](https://github.com/xfrr/agent-harness/blob/0729fae26465b4d7a83d88500d31a55139ce81fe/cli/harness.mjs), [cli/session.mjs](https://github.com/xfrr/agent-harness/blob/0729fae26465b4d7a83d88500d31a55139ce81fe/cli/session.mjs), [docs/memory.md](https://github.com/xfrr/agent-harness/blob/0729fae26465b4d7a83d88500d31a55139ce81fe/docs/memory.md)
- Basis: structural
- Confidence: high
- Caveats: Repository governance is outside the distribution's operational boundary.

### Absence scope

- Surfaces inspected: [cli/README.md](https://github.com/xfrr/agent-harness/blob/0729fae26465b4d7a83d88500d31a55139ce81fe/cli/README.md#L17-L63), [cli/harness.mjs](https://github.com/xfrr/agent-harness/blob/0729fae26465b4d7a83d88500d31a55139ce81fe/cli/harness.mjs), [cli/session.mjs](https://github.com/xfrr/agent-harness/blob/0729fae26465b4d7a83d88500d31a55139ce81fe/cli/session.mjs), [docs/memory.md](https://github.com/xfrr/agent-harness/blob/0729fae26465b4d7a83d88500d31a55139ce81fe/docs/memory.md)
- Plausible first-party paths checked: Checked configuration, handling of conflicts and session scope selection.
- Why no material first-party path remains: The system realizes admin-authored preferences and policy artifacts without a first-party agent or bounded parent-governed ultimate-policy process.

## Recursion

One distribution of a configuration and evidence toolkit. External client sessions remain separate operational systems.

## Variety and escalation

Conflicts stop composition, input/permission checks guard the private store, and isolated tests supply deterministic findings. These measures govern a compiler and evidence pipeline at this boundary.

## Evidence gaps

Three pinned Node module syntax checks passed locally. The upstream exact-head push CI completed successfully ([run 52161718906](https://github.com/xfrr/agent-harness/actions/runs/52161718906)). No native client inference or private store was accessed. GitHub license metadata reported NOASSERTION.
