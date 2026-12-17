---
harness_id: axyharness
project_name: AxyHarness
repository: https://github.com/khanasadi/AxyHarness
review_ref: d662045f3b64f3864c5699ddc82b1b0d7175abf5
reviewed_at: 2026-12-17
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: A
autonomy_s3: P
autonomy_s3_star: ?
autonomy_s4: —
autonomy_s5: —
---
# AxyHarness

## Review boundary

- System in focus: A distributed local workbench run in Agent/Auto and native Swarm mode, including coordinator, workers and operator-facing controls.
- Purpose and identity: Perform model-directed local coding tasks within selected project and tool permissions.
- Relevant environment: User, workspace, configured model endpoints, optional external MCP servers, native Windows/Android bridge.
- Standard-distribution boundary: Shipped TypeScript UI/runtime, local store, file/checkpoint and bridge surfaces; no external provider autonomy imported.
- Credited operating / distribution surfaces: Native model/tool loop, Swarm split/worker join, worker-specific locks, operator current-control UI, read-back/checkpoint paths.
- Adjacent first-party surfaces excluded from ownership: Build/release scripts, mocked provider tests and independently supplied MCP servers/LLM internals do not own organizational functions.
- First-party operating / deployment modes considered: Agent, Auto, Swarm via /agents; Chat, Ask, Plan, Research, Review and custom profiles as restricted variants.
- Recursion level: One workbench task/run with multiple native workers in Swarm; independent sessions are not assumed to be recursive viable organizations.
- Reviewed revision: d662045f3b64f3864c5699ddc82b1b0d7175abf5
- Observation date: 2026-12-17
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

A Run has shared budget counters, per-owner read snapshots and lock mappings; each worker has separate Control and output. Mode controls tool availability. Native actions authorize, execute, checkpoint and return results to a model loop. In Swarm the model first produces a disjoint-file task split, workers run concurrently, and the coordinator receives their reports and may act on failures. The stream exposes live worker state and per-worker controls.

## Operational model

One model owns local action selection; Swarm workers own distinct assigned subtask loops over the shared project. The split and locks reduce file collision. The human can steer, pause or stop whole-run and individual worker activity based on the stream. Coordinator review and file checks are distinguishable from a guaranteed independent audit.

## S1 — Operations

- State: A
- Function: Perform coding tasks using model-selected file and optional MCP actions.
- Disturbance / variety regulated: Workspace contents, tool errors, changing task state.
- Decisive decision or feedback right: Select tool operations, corrective steps and final answer.
- Decision owner: Native root or worker model.
- Supporting / enforcement mechanisms: Provider adapter, modes, tool dispatcher, authorization, read-back and loop bounds.
- Closure path: Model action → execute → result message → next action or answer.
- Why this is / is not agent-owned: Model owns discretionary task actions; deterministic host enforces authorization and dispatch.
- Boundary reachability: The documented Agent/Auto and /agents routes invoke loop directly with native file tools.
- Evidence: [README.md](https://github.com/khanasadi/AxyHarness/blob/d662045f3b64f3864c5699ddc82b1b0d7175abf5/README.md#L11-L20); [src/runtime.ts](https://github.com/khanasadi/AxyHarness/blob/d662045f3b64f3864c5699ddc82b1b0d7175abf5/src/runtime.ts#L77-L95); [src/runtime.ts](https://github.com/khanasadi/AxyHarness/blob/d662045f3b64f3864c5699ddc82b1b0d7175abf5/src/runtime.ts#L105-L119); [src/runtime.test.ts](https://github.com/khanasadi/AxyHarness/blob/d662045f3b64f3864c5699ddc82b1b0d7175abf5/src/runtime.test.ts#L18-L31)
- Basis: structural
- Confidence: high
- Caveats: Static source and mocked test inspection; no live provider or device run.

## S2 — Coordination

- State: A
- Function: Coordinate distinct concurrent S1 workers sharing one project.
- Disturbance / variety regulated: Overlapping edits and stale snapshots would cause interfering writes.
- Decisive decision or feedback right: Coordinator assigns disjoint file ownership/tasks before parallel execution; workers receive their assignments.
- Decision owner: Coordinator model owns task partition; deterministic lock/read-before-write checks enforce interference constraints.
- Supporting / enforcement mechanisms: Validated task array, per-worker owner identities, run.locks, global writing set, prior-file snapshot and read-back.
- Closure path: Assigned work scopes feed separate worker loops; overlapping or stale writes return errors into the offending model's subsequent tool loop; reports feed coordinator.
- Why this is / is not agent-owned: Removing coordinator loses discretionary split; host alone does not choose which worker owns which assignment.
- Boundary reachability: Swarm /agents count>1 invokes model split and concurrent native worker loops with common run locks.
- Distinct S1 units: Worker model/tool loops carrying separate task assignments.
- Inter-S1 disturbance: Contending edits/deletes to the same project file and stale reads.
- Attenuating coordination relation: Coordinator's disjoint partition plus runtime exclusion and expected-read check.
- Feedback into subsequent S1 behaviour: Rejected conflicting write returns a structured error to worker; coordinator receives outcomes after join.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The split explicitly requests disjoint ownership and the same shared workspace file path is protected across owners.
- Evidence: [src/runtime.ts](https://github.com/khanasadi/AxyHarness/blob/d662045f3b64f3864c5699ddc82b1b0d7175abf5/src/runtime.ts#L30-L43); [src/runtime.ts](https://github.com/khanasadi/AxyHarness/blob/d662045f3b64f3864c5699ddc82b1b0d7175abf5/src/runtime.ts#L65-L74); [src/runtime.ts](https://github.com/khanasadi/AxyHarness/blob/d662045f3b64f3864c5699ddc82b1b0d7175abf5/src/runtime.ts#L93-L94); [src/runtime.ts](https://github.com/khanasadi/AxyHarness/blob/d662045f3b64f3864c5699ddc82b1b0d7175abf5/src/runtime.ts#L115-L119); [src/runtime.test.ts](https://github.com/khanasadi/AxyHarness/blob/d662045f3b64f3864c5699ddc82b1b0d7175abf5/src/runtime.test.ts#L22-L31)
- Basis: structural
- Confidence: high
- Caveats: The JSON split is not semantically validated for disjointness; runtime locks mitigate collisions, not a proof of universal conflict freedom.

## S3 — Inside-and-now control

- State: P
- Function: Current supervision of active Swarm commitments and intervention across workers.
- Disturbance / variety regulated: Worker progress/failure, conflicting priorities, need for redirection or cessation.
- Decisive decision or feedback right: Inspect all workers and choose whole-run or per-worker pause, steering, or cancellation.
- Decision owner: Legitimate local operator who initiates and supervises the project task.
- Supporting / enforcement mechanisms: Live task/worker view, Control.feedback, ready/pause, cancel and run shared counters.
- Closure path: Operator decision enters worker/control queue or abort/pause; loop consumes feedback before next model step and gates execution, changing current work.
- Why this is / is not agent-owned: Human owns cross-worker intervention; the host enforces it. The model's initial split and final synthesis are not a separate demonstrated autonomous whole-current control loop.
- Boundary reachability: Native Swarm stream shows tasks, status, logs and individual worker controls while running, with top-level run controls in Composer.
- Whole-system current view: Task checklist and all worker status/results/logs, with individual controls in one session.
- Current-control decision scope: Pause/stop/redirect selected current workers or whole run; steering becomes next-step task instruction.
- Evidence: [src/Stream.tsx](https://github.com/khanasadi/AxyHarness/blob/d662045f3b64f3864c5699ddc82b1b0d7175abf5/src/Stream.tsx#L15-L23); [src/Composer.tsx](https://github.com/khanasadi/AxyHarness/blob/d662045f3b64f3864c5699ddc82b1b0d7175abf5/src/Composer.tsx#L35-L37); [src/runtime.ts](https://github.com/khanasadi/AxyHarness/blob/d662045f3b64f3864c5699ddc82b1b0d7175abf5/src/runtime.ts#L32-L43); [src/runtime.ts](https://github.com/khanasadi/AxyHarness/blob/d662045f3b64f3864c5699ddc82b1b0d7175abf5/src/runtime.ts#L81-L94); [src/runtime.ts](https://github.com/khanasadi/AxyHarness/blob/d662045f3b64f3864c5699ddc82b1b0d7175abf5/src/runtime.ts#L115-L119)
- Basis: structural
- Confidence: high
- Caveats: Parent mode only; native model coordinator performs split and terminal verification, but no running cross-worker autonomous intervention controller is established.

## S3* — Complementary audit

- State: ?
- Function: Potential complementary corrective audit after workers finish.
- Disturbance / variety regulated: Worker claims may differ from actual project contents.
- Decisive decision or feedback right: Whether coordinator's instruction to verify independently checks actual evidence and makes a substantive corrective audit judgment rather than synthesis or ordinary self-check.
- Decision owner: Unresolved: coordinator might own a separate direct verification decision, but source doesn't require direct evidence or distinct audit disposition.
- Supporting / enforcement mechanisms: Read-capable coordinator, checkpoint history, worker reports and post-join verification prompt.
- Closure path: Coordinator gets results and may call tools to address failures; actual independent fact-check path is not enforced or exposed as explicit audit finding.
- Why this is / is not agent-owned: Native read-back verifies its own writes, and generic Review mode is not itself independent. The built-in result verification path is plausible but insufficiently specified.
- Evidence: [src/runtime.ts](https://github.com/khanasadi/AxyHarness/blob/d662045f3b64f3864c5699ddc82b1b0d7175abf5/src/runtime.ts#L65-L74); [src/runtime.ts](https://github.com/khanasadi/AxyHarness/blob/d662045f3b64f3864c5699ddc82b1b0d7175abf5/src/runtime.ts#L77-L95); [src/runtime.ts](https://github.com/khanasadi/AxyHarness/blob/d662045f3b64f3864c5699ddc82b1b0d7175abf5/src/runtime.ts#L115-L119); [src/Workspace.tsx](https://github.com/khanasadi/AxyHarness/blob/d662045f3b64f3864c5699ddc82b1b0d7175abf5/src/Workspace.tsx#L356-L375); [src/runtime.test.ts](https://github.com/khanasadi/AxyHarness/blob/d662045f3b64f3864c5699ddc82b1b0d7175abf5/src/runtime.test.ts#L25-L31)
- Basis: structural
- Confidence: medium
- Caveats: Mocked join test checks text aggregation, not independent review of workspace evidence and corrective action. No runtime execution.

## S4 — Outside-and-then intelligence

- State: —
- Function: No established prospective organizational adaptation loop.
- Disturbance / variety regulated: Changing prompts, project memory, available tools and providers.
- Decisive decision or feedback right: No outside-and-future-informed selection of capability transformation.
- Decision owner: Not established; manually configured skills/model/notes.
- Supporting / enforcement mechanisms: Session summaries, memory, skills, providers and settings.
- Closure path: Selected configuration and compacted context enter later requests; no prospective adaptation decision loop.
- Why this is / is not agent-owned: Context management and manual settings are operating aids, not an S4-specific feedback relation.
- Evidence: [src/runtime.ts](https://github.com/khanasadi/AxyHarness/blob/d662045f3b64f3864c5699ddc82b1b0d7175abf5/src/runtime.ts#L44-L46); [src/runtime.ts](https://github.com/khanasadi/AxyHarness/blob/d662045f3b64f3864c5699ddc82b1b0d7175abf5/src/runtime.ts#L76-L85); [src/runtime.ts](https://github.com/khanasadi/AxyHarness/blob/d662045f3b64f3864c5699ddc82b1b0d7175abf5/src/runtime.ts#L97-L102); [src/Settings.tsx](https://github.com/khanasadi/AxyHarness/blob/d662045f3b64f3864c5699ddc82b1b0d7175abf5/src/Settings.tsx#L17-L19); [src/store.ts](https://github.com/khanasadi/AxyHarness/blob/d662045f3b64f3864c5699ddc82b1b0d7175abf5/src/store.ts#L35-L37)
- Basis: structural
- Confidence: high
- Caveats: Parent setting changes alone are not returned S4 decisions.

### Absence scope

- Surfaces inspected: Runtime compaction and context assembly, memory/skill/profile/provider settings.
- Plausible first-party paths checked: Memory recall, model selection, user-managed skill changes, session retry and summarization.
- Why no material first-party path remains: No native path produces a future-facing option from external change and adopts it into current organizational capability.

## S5 — Policy and identity

- State: —
- Function: No established identity or ultimate-policy decision-return loop.
- Disturbance / variety regulated: Task scope and permissions for file/MCP actions.
- Decisive decision or feedback right: No organizational identity arbitration or legitimate ultimate-policy issue disposition.
- Decision owner: Not established; operator sets configuration, permissions and instructions.
- Supporting / enforcement mechanisms: Permission map, protected paths, approvals, project and profile instructions.
- Closure path: Approval permits/denies one action or session class; instructions condition model requests.
- Why this is / is not agent-owned: Task authorization and configuration do not show identity-level policy closure.
- Evidence: [src/runtime.ts](https://github.com/khanasadi/AxyHarness/blob/d662045f3b64f3864c5699ddc82b1b0d7175abf5/src/runtime.ts#L7-L22); [src/runtime.ts](https://github.com/khanasadi/AxyHarness/blob/d662045f3b64f3864c5699ddc82b1b0d7175abf5/src/runtime.ts#L28-L30); [src/runtime.ts](https://github.com/khanasadi/AxyHarness/blob/d662045f3b64f3864c5699ddc82b1b0d7175abf5/src/runtime.ts#L97-L102); [src/Settings.tsx](https://github.com/khanasadi/AxyHarness/blob/d662045f3b64f3864c5699ddc82b1b0d7175abf5/src/Settings.tsx#L17-L19); [src/store.ts](https://github.com/khanasadi/AxyHarness/blob/d662045f3b64f3864c5699ddc82b1b0d7175abf5/src/store.ts#L35-L37)
- Basis: structural
- Confidence: high
- Caveats: No inference of S5 from user ownership of ordinary task permissions.

### Absence scope

- Surfaces inspected: Permission checks, user approvals, profile/memory settings, instruction assembly.
- Plausible first-party paths checked: One-time/session approval, static protected paths, user editing global/project instructions.
- Why no material first-party path remains: The shipped controls select operating constraints but do not route an identity/ultimate-policy issue to a legitimate deciding authority and return that disposition.

## Recursion

Workers instantiate the same loop under separate Control objects and assignments. This is delegated operation, not evidence that each worker constitutes a recursively complete viable system.

## Variety and escalation

Rejected tool actions and conflicting edits return model-visible errors. Retry, pause, steering, abort and aggregate limits bound current work. Parent steering is specific to the current run.

## Evidence gaps

Pinned static source and mocked tests only. No live model, external MCP server, Windows or Android device exercise. The README explicitly notes mocked providers and untested ARM64/Android hardware. Coordinator's materially independent corrective review remains unresolved.

