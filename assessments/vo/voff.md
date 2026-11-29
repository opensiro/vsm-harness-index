---
harness_id: voff
project_name: voff
repository: https://github.com/orhun/voff
review_ref: 412f7bc0686fdbd596f72db3adb2cb9490ee3129
reviewed_at: 2026-11-29
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: A
autonomy_s3: A(P)
autonomy_s3_star: A
autonomy_s4: P
autonomy_s5: —
---

# voff

## Review boundary

- System in focus: The voff CLI's persistent workspace team, including its Team Lead and configured operating agents.
- Purpose and identity: Deliver coding work through scoped actions, delegation and verified integration.
- Relevant environment: Local Git/project workspace, SQLite state and configured inference adapters.
- Standard-distribution boundary: Installed voff binary, TUI, workflow engine and bundled setup and tool contracts.
- Credited operating / distribution surfaces: Default verified TUI workflow, automatic model review, operator intervention and project-derived team setup.
- Adjacent first-party surfaces excluded from ownership: Repository build, release and contributor workflows, provider implementation internals and unrelated repository agents.
- First-party operating / deployment modes considered: Verified team workflow with automatic review, operator-supervised approvals and cancellation, and interactive team re-formation.
- Recursion level: One voff workspace team.
- Reviewed revision: 412f7bc0686fdbd596f72db3adb2cb9490ee3129
- Observation date: 2026-11-29
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The TUI creates a team engine with a persisted lead, roster, tasks and artifacts and enables the verified workflow. Provider responses may dispatch scoped tools, propose work or report completion with evidence. The engine records approvals and execution, schedules ownership-scoped work, and routes failures and completion claims to the reporting chain. Team setup can derive a replacement roster and roles from the workspace.

## Operational model

The lead and worker agents can inspect and change the workspace within their assigned scopes. The implementation units report criterion evidence. A separately assigned integration unit can inspect the combined workspace and produce verification evidence. The reporting lead and authorized local operator can intervene in active work.

## S1 — Operations

- State: A
- Function: Deliver coding and workspace changes under the supported workflow.
- Disturbance / variety regulated: Uncertain project state, tool errors and feedback on acceptance.
- Decisive decision or feedback right: Choose inspecting, editing, testing and completion actions within the assigned scope.
- Decision owner: The model-driven lead or assigned implementation agent.
- Supporting / enforcement mechanisms: Provider adapters, approved local tools, task state and artifact handling.
- Closure path: The engine returns action evidence or denial to the model. The agent proposes completion with criterion evidence and is prompted to address rejected findings.
- Boundary reachability: The CLI configures the shipped verified engine and its provider/tool routes.
- Why this is / is not agent-owned: Model decisions close the observation-to-action path within the packaged team.
- Evidence: [crates/voff/src/tui.rs](https://github.com/orhun/voff/blob/412f7bc0686fdbd596f72db3adb2cb9490ee3129/crates/voff/src/tui.rs#L2534-L2550), [crates/voff-engine/src/lib.rs](https://github.com/orhun/voff/blob/412f7bc0686fdbd596f72db3adb2cb9490ee3129/crates/voff-engine/src/lib.rs#L1364-L1457), [crates/voff-engine/src/lib.rs](https://github.com/orhun/voff/blob/412f7bc0686fdbd596f72db3adb2cb9490ee3129/crates/voff-engine/src/lib.rs#L1860-L1944).
- Basis: structural
- Confidence: high
- Caveats: Provider responses and allowed tools are required for the selected task.

## S2 — Coordination

- State: A
- Function: Prevent conflicting inter-agent work on the shared workspace.
- Disturbance / variety regulated: Parallel implementation plans can assign overlapping write scopes or consume shared interface outputs prematurely.
- Decisive decision or feedback right: Choose the partition, owned paths and dependencies for concurrently active workers.
- Decision owner: Team Lead or delegated coordinating agent.
- Supporting / enforcement mechanisms: Ownership validator, path enforcement, concurrency limit and task dependencies.
- Closure path: The engine rejects overlapping proposals and returns feedback. Valid plans run scoped workers and hold the integration task until dependencies finish.
- Boundary reachability: The verified mode exposes the plan contract and wires scheduler and scoped tools.
- Why this is / is not agent-owned: The coordinator selects the substantive scopes and dependency arrangement. The engine enforces their compatibility.
- Evidence: [crates/voff-engine/src/integrated.rs](https://github.com/orhun/voff/blob/412f7bc0686fdbd596f72db3adb2cb9490ee3129/crates/voff-engine/src/integrated.rs#L705-L797), [crates/voff-engine/src/integrated.rs](https://github.com/orhun/voff/blob/412f7bc0686fdbd596f72db3adb2cb9490ee3129/crates/voff-engine/src/integrated.rs#L932-L995), [crates/voff-engine/src/lib.rs](https://github.com/orhun/voff/blob/412f7bc0686fdbd596f72db3adb2cb9490ee3129/crates/voff-engine/src/lib.rs#L3043-L3096), [ARCHITECTURE.md](https://github.com/orhun/voff/blob/412f7bc0686fdbd596f72db3adb2cb9490ee3129/ARCHITECTURE.md#L27-L34).
- Basis: structural
- Confidence: high
- Caveats: The claim concerns planned and detected workspace interference at one team boundary.
- Distinct S1 units: Peer implementation agents operating on bounded workstreams.
- Inter-S1 disturbance: Parallel edit scopes can overlap and combined results can conflict at their shared contract.
- Attenuating coordination relation: The lead defines disjoint paths, dependencies and an integration boundary. The engine prevents conflicting parallel scope.
- Feedback into subsequent S1 behaviour: Invalid plans return scope errors. Valid assignments determine which files and when each worker can change them.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The path directly prevents an identified shared-workspace collision between operational agents.

## S3 — Inside-and-now control

- State: A(P)
- Function: Regulate current work, commitment and execution across the workspace team.
- Disturbance / variety regulated: Blocked workers, rejected proposals and obsolete or unverified commitments.
- Decisive decision or feedback right: Approve completion, authorize a repair or change the active owner and scope. The operator can approve or deny pending activity and cancel current work.
- Decision owner: Reporting lead model in automatic review. Workspace operator in the explicit supervised path.
- Supporting / enforcement mechanisms: Task and artifact registry, recovery owner bounds and TUI action dispatch.
- Closure path: A verdict determines continuation or recovery assignment. An operator intervention changes the pending action or task state enforced by the engine.
- Boundary reachability: The TUI enables automatic review and verified workflow, and exposes current-task intervention.
- Why this is / is not agent-owned: The reporting model makes bounded discretionary recovery decisions. In the supervised path the operator decides from the team task and action view.
- Evidence: [crates/voff-engine/src/coordination.rs](https://github.com/orhun/voff/blob/412f7bc0686fdbd596f72db3adb2cb9490ee3129/crates/voff-engine/src/coordination.rs#L425-L451), [crates/voff-engine/src/coordination.rs](https://github.com/orhun/voff/blob/412f7bc0686fdbd596f72db3adb2cb9490ee3129/crates/voff-engine/src/coordination.rs#L557-L621), [crates/voff/src/tui.rs](https://github.com/orhun/voff/blob/412f7bc0686fdbd596f72db3adb2cb9490ee3129/crates/voff/src/tui.rs#L3100-L3136), [crates/voff-engine/src/lib.rs](https://github.com/orhun/voff/blob/412f7bc0686fdbd596f72db3adb2cb9490ee3129/crates/voff-engine/src/lib.rs#L3206-L3255).
- Basis: structural
- Confidence: high
- Caveats: Review cannot extend hard runtime grants.
- Whole-system current view: Session task graph and authoritative child states, pending approvals, current owners, artifact evidence and TUI task display.
- Current-control decision scope: Continue, deny, repair, reassign or cancel active work inside the current team contract.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Reporting lead agent | A task becomes blocked or fails | A structured recovery verdict changes the running assignment or permits continued work. | [crates/voff-engine/src/coordination.rs](https://github.com/orhun/voff/blob/412f7bc0686fdbd596f72db3adb2cb9490ee3129/crates/voff-engine/src/coordination.rs#L425-L451), [crates/voff-engine/src/coordination.rs](https://github.com/orhun/voff/blob/412f7bc0686fdbd596f72db3adb2cb9490ee3129/crates/voff-engine/src/coordination.rs#L557-L621) |
| Parent (`P`) | Local workspace operator | Visible pending action or live task requires intervention | The TUI returns approval/denial or cancellation to the engine and current work changes. | [crates/voff/src/tui.rs](https://github.com/orhun/voff/blob/412f7bc0686fdbd596f72db3adb2cb9490ee3129/crates/voff/src/tui.rs#L3100-L3136), [crates/voff-engine/src/lib.rs](https://github.com/orhun/voff/blob/412f7bc0686fdbd596f72db3adb2cb9490ee3129/crates/voff-engine/src/lib.rs#L3206-L3255) |

## S3* — Complementary audit

- State: A
- Function: Audit whether separately reported implementation work satisfies the shared contract in the combined workspace.
- Disturbance / variety regulated: Worker completion reports and their artifacts can miss a defect or use observations invalidated by later edits.
- Decisive decision or feedback right: Inspect combined changes, run verification and assess whether the resulting evidence supports the completion criteria.
- Decision owner: A distinct integration agent in the supported multi-workstream mode, with the reporting lead consuming its findings.
- Supporting / enforcement mechanisms: Integration dependencies, direct workspace tools, runtime process records, artifact IDs and completion validation.
- Closure path: The verifier inspects the actual workspace after implementation, produces current evidence, and the acceptance gate and lead consume it before allowing overall completion.
- Boundary reachability: The verified CLI mode can supply a distinct qualified integration owner with workspace and verification tools.
- Why this is / is not agent-owned: The agent selects and interprets direct verification. Runtime validators preserve traceability and reject stale or failed evidence.
- Evidence: [crates/voff-engine/src/integrated.rs](https://github.com/orhun/voff/blob/412f7bc0686fdbd596f72db3adb2cb9490ee3129/crates/voff-engine/src/integrated.rs#L952-L996), [crates/voff-engine/src/integrated.rs](https://github.com/orhun/voff/blob/412f7bc0686fdbd596f72db3adb2cb9490ee3129/crates/voff-engine/src/integrated.rs#L1327-L1351), [crates/voff-engine/src/integrated.rs](https://github.com/orhun/voff/blob/412f7bc0686fdbd596f72db3adb2cb9490ee3129/crates/voff-engine/src/integrated.rs#L1535-L1590), [crates/voff-engine/src/coordination.rs](https://github.com/orhun/voff/blob/412f7bc0686fdbd596f72db3adb2cb9490ee3129/crates/voff-engine/src/coordination.rs#L213-L245), [crates/voff-engine/src/coordination.rs](https://github.com/orhun/voff/blob/412f7bc0686fdbd596f72db3adb2cb9490ee3129/crates/voff-engine/src/coordination.rs#L917-L926).
- Basis: structural
- Confidence: medium
- Caveats: The claim is scoped to a distinct verifier mode and does not extend to self-verification or an isolated pre-action approval.
- Claim being audited: Completed implementation work satisfies the shared acceptance criteria and integrates correctly.
- Ordinary reporting path: Implementation agents submit task completion and per-criterion artifact references.
- Complementary access path: The integration agent inspects the combined workspace and runs current tests after implementation dependencies finish.
- Independence boundary: The claimed mode uses a separate integration owner and its own observation turn rather than an implementer's completion narrative.
- Who acts on findings: The reporting lead consumes verifier evidence when accepting completion or sending work for repair.

## S4 — Outside-and-then intelligence

- State: P
- Function: Adapt the workspace team's capabilities to anticipated work based on external project structure.
- Disturbance / variety regulated: A changed repository, technology mix or planned outcome can require other skills and ownership boundaries.
- Decisive decision or feedback right: Select whether a project-informed prospective team design becomes the operating team.
- Decision owner: Workspace owner through the interactive setup confirmation path.
- Supporting / enforcement mechanisms: Workspace scanning, model-based role and reporting design, provider configuration and persistence.
- Closure path: The operator accepts the proposed formation in the TUI. The program saves it and restarts the team using those roles and reporting paths.
- Boundary reachability: The supported setup flow can rebuild the team for an existing project and retains task history.
- Why this is / is not agent-owned: The model proposes an evidenced team design. The operator owns acceptance of the new capability configuration.
- Evidence: [crates/voff-prompts/src/setup.rs](https://github.com/orhun/voff/blob/412f7bc0686fdbd596f72db3adb2cb9490ee3129/crates/voff-prompts/src/setup.rs#L3-L15), [crates/voff/src/main.rs](https://github.com/orhun/voff/blob/412f7bc0686fdbd596f72db3adb2cb9490ee3129/crates/voff/src/main.rs#L1034-L1064), [crates/voff/src/tui.rs](https://github.com/orhun/voff/blob/412f7bc0686fdbd596f72db3adb2cb9490ee3129/crates/voff/src/tui.rs#L2855-L2868), [crates/voff/src/main.rs](https://github.com/orhun/voff/blob/412f7bc0686fdbd596f72db3adb2cb9490ee3129/crates/voff/src/main.rs#L872-L906), [README.md](https://github.com/orhun/voff/blob/412f7bc0686fdbd596f72db3adb2cb9490ee3129/README.md#L81-L85).
- Basis: structural
- Confidence: medium
- Caveats: This is the interactive re-formation mode. No autonomous installation of the model's proposed roster was established.
- External distinction: Evidence from the user's project structure, languages and anticipated task requirements.
- Future / prospective distinction: Design the roster and reporting capabilities for subsequent project work.
- Adaptation option generated: A project-specific candidate team with specialists, assigned scope and a reporting tree.
- Path back into current capability / S3: Operator accepts the proposal, the roster is persisted, and the session recreates its running team from the selected configuration.

## S5 — Policy and identity

- State: —
- Function: Arbitrate standing workspace-team identity or ultimate policy.
- Disturbance / variety regulated: A disagreement about legitimate authority or mission at the workspace-team recursion.
- Decisive decision or feedback right: Resolve the dispute and establish a binding ultimate decision.
- Decision owner: No function-specific owner established.
- Supporting / enforcement mechanisms: Configured hierarchy, tool permissions and a team setup editor.
- Closure path: Halts, scopes and configured roles constrain ordinary operations.
- Boundary reachability: Setup and current control are reachable through the standard CLI.
- Why this is / is not agent-owned: The team configures roles and capabilities. The reviewed runtime paths do not address conflicts over ultimate purpose or legitimacy.
- Evidence: [config/example.toml](https://github.com/orhun/voff/blob/412f7bc0686fdbd596f72db3adb2cb9490ee3129/config/example.toml), [crates/voff-prompts/src/setup.rs](https://github.com/orhun/voff/blob/412f7bc0686fdbd596f72db3adb2cb9490ee3129/crates/voff-prompts/src/setup.rs#L3-L15), [crates/voff-engine/src/coordination.rs](https://github.com/orhun/voff/blob/412f7bc0686fdbd596f72db3adb2cb9490ee3129/crates/voff-engine/src/coordination.rs#L557-L621), [crates/voff/src/main.rs](https://github.com/orhun/voff/blob/412f7bc0686fdbd596f72db3adb2cb9490ee3129/crates/voff/src/main.rs#L872-L906).
- Basis: structural
- Confidence: medium
- Caveats: Static source review.

### Absence scope

- Surfaces inspected: Configuration, team re-formation, lead authority and recovery controls.
- Plausible first-party paths checked: Whether these inputs provide independent arbitration of ultimate policy or identity.
- Why no material first-party path remains: Re-formation selects prospective operating capabilities and reporting structure. The lead operates under fixed constraints and no separate ultimate policy loop was found.

## Distributed OSS parent arrangement

Operator ownership is scoped to the local workspace arrangement, including current intervention and installing a proposed team design. Repository maintainers are outside that runtime arrangement.

## Self-hosted and non-human modes

Automatic review and supervised work share the verified engine. Interactive setup can update the team configuration retained by the workspace.

## Recursion

Roles and delegated teams are nested within the assessed workspace recursion. Their presence alone does not establish a separately viable recursion.

## Variety and escalation

Scoped concurrency, evidence checks and bounded reassignment address conflicting changes, failed checks and blocked tasks. The operator sees and can interrupt pending work.

## Evidence gaps

Static source and test inspection only. No live model-backed coordination, verification or re-formation was executed.
