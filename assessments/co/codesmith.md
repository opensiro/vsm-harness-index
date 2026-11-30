---
harness_id: codesmith
project_name: CodeSmith
repository: https://github.com/camilesing/CodeSmith
review_ref: 95d409df404800b20816eb4143d0652536e32cc0
reviewed_at: 2026-11-30
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: A
autonomy_s3: A(P)
autonomy_s3_star: A
autonomy_s4: A
autonomy_s5: —
---

# CodeSmith

## Review boundary

- System in focus: One CodeSmith coding workspace and its reachable first-party model sessions, child roles, project-skill store and coordinator.
- Purpose and identity: Execute coding tasks, manage bounded delegated workspace commitments and maintain project-specific operating know-how.
- Relevant environment: Repository workspace, local runtime, configured inference service, installed project tooling, operator and optional GitHub notifications.
- Standard-distribution boundary: Installed CodeSmith CLI/REPL and packaged runtime crates, named bundled workflows and feature-gated coordinator and team modes.
- Credited operating / distribution surfaces: Root and child model/tool loops, packaged batch and project-skill workflows, plan approval, ticket coordinator, and fresh-context read-only reviewer role.
- Adjacent first-party surfaces excluded from ownership: Legacy review-pipeline documents, repo CI, Model Lab roadmap, arbitrary runtime extensions and external model/provider internals.
- First-party operating / deployment modes considered: Default and configurable interactive modes, built-in batch workflow, feature-gated interactive coordinator, and shipped project skill workflows.
- Recursion level: One coding workspace with a parent/root runtime and delegated operational sessions. Assess adaptation at its project-level skill boundary.
- Reviewed revision: 95d409df404800b20816eb4143d0652536e32cc0
- Observation date: 2026-11-30
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The CLI hosts an async model/tool engine, a typed tool registry, session and workspace state, and background child execution. The optional coordinator projects current worker commitments as durable tickets and can return guidance or revoke a mandate. Named bundled workflows expose multi-unit dispatch, review, and project skill generation without custom developer assembly.

[docs/HARNESS.md](https://github.com/camilesing/CodeSmith/blob/95d409df404800b20816eb4143d0652536e32cc0/docs/HARNESS.md#L160-L195) · [crates/agent-runtime/src/engine/turn/batches.rs](https://github.com/camilesing/CodeSmith/blob/95d409df404800b20816eb4143d0652536e32cc0/crates/agent-runtime/src/engine/turn/batches.rs#L298-L339) · [crates/agent-runtime/src/engine/child_turn.rs](https://github.com/camilesing/CodeSmith/blob/95d409df404800b20816eb4143d0652536e32cc0/crates/agent-runtime/src/engine/child_turn.rs#L181-L238) · [docs/SUBAGENTS.md](https://github.com/camilesing/CodeSmith/blob/95d409df404800b20816eb4143d0652536e32cc0/docs/SUBAGENTS.md#L73-L118) · [crates/cli/src/coordinator/tools.rs](https://github.com/camilesing/CodeSmith/blob/95d409df404800b20816eb4143d0652536e32cc0/crates/cli/src/coordinator/tools.rs#L415-L498) · [crates/cli/src/bundled_skills.rs](https://github.com/camilesing/CodeSmith/blob/95d409df404800b20816eb4143d0652536e32cc0/crates/cli/src/bundled_skills.rs#L153-L173) · [crates/cli/src/bundled_skills.rs](https://github.com/camilesing/CodeSmith/blob/95d409df404800b20816eb4143d0652536e32cc0/crates/cli/src/bundled_skills.rs#L251-L279)

## Operational model

A model session or delegated worker acts on an identifiable workspace outcome. Batch work partitions the current change, coordinator tickets carry mandates and worker reports, and a separately instantiated review role can inspect the actual changed artifacts before corrective work is selected.

## S1 — Operations

- State: A
- Function: Perform coding and investigation in the CodeSmith workspace.
- Disturbance / variety regulated: Uncertain code state, diagnostics, tool errors and changes in current workspace task.
- Decisive decision or feedback right: Choose inspections, modifications and checks, and revise actions in light of results.
- Decision owner: The model in the installed root or delegated execution session.
- Supporting / enforcement mechanisms: Async runtime, typed dispatcher, permission/sandbox enforcement, saved history, diagnostic events and child tool registries.
- Closure path: Tool results and relevant diagnostic events enter model context for the next reasoning step. Operational output or child completion returns to the caller.
- Boundary reachability: The binary and built-in child turn executor ship the model/tools/feedback loop, including supported alternate roles.
- Why this is / is not agent-owned: Runtime constraints and scheduling bound the work. The model chooses the next discretionary operation.
- Evidence: [docs/HARNESS.md](https://github.com/camilesing/CodeSmith/blob/95d409df404800b20816eb4143d0652536e32cc0/docs/HARNESS.md#L160-L195) · [crates/agent-runtime/src/engine/turn/batches.rs](https://github.com/camilesing/CodeSmith/blob/95d409df404800b20816eb4143d0652536e32cc0/crates/agent-runtime/src/engine/turn/batches.rs#L298-L339) · [crates/agent-runtime/src/engine/child_turn.rs](https://github.com/camilesing/CodeSmith/blob/95d409df404800b20816eb4143d0652536e32cc0/crates/agent-runtime/src/engine/child_turn.rs#L181-L238)
- Basis: structural
- Confidence: high
- Caveats: Provider internals and CI agents are external to this operational boundary.

## S2 — Coordination

- State: A
- Function: Prevent destructive interference across workers applying parts of one workspace change.
- Disturbance / variety regulated: Concurrent workers can edit the same file or depend on another unfinished unit's changes.
- Decisive decision or feedback right: Assign exclusive file scopes and decide to isolate or serialize overlapping work.
- Decision owner: The root model in the bundled batch workflow.
- Supporting / enforcement mechanisms: Packaged workflow prompt, worker dispatch and results, worktrees and ordinary tool enforcement.
- Closure path: Chosen ownership and sequencing are written into each worker brief. The root collects the separate results and checks the combined tree.
- Boundary reachability: The interactive batch command activates the bundled workflow and exposes first-party background dispatch/collection.
- Why this is / is not agent-owned: The model reasons about actual file overlap and chooses partition, isolation or serialization. The operator's broader plan approval does not choose the per-file coordination response.
- Evidence: [crates/cli/src/bundled_skills.rs](https://github.com/camilesing/CodeSmith/blob/95d409df404800b20816eb4143d0652536e32cc0/crates/cli/src/bundled_skills.rs#L126-L151) · [crates/cli/src/interactive/commands/skills_cmds.rs](https://github.com/camilesing/CodeSmith/blob/95d409df404800b20816eb4143d0652536e32cc0/crates/cli/src/interactive/commands/skills_cmds.rs#L396-L409) · [docs/HARNESS.md](https://github.com/camilesing/CodeSmith/blob/95d409df404800b20816eb4143d0652536e32cc0/docs/HARNESS.md#L172-L195)
- Basis: explicit and structural
- Confidence: high
- Caveats: Evidence is the shipped batch path. It does not imply a universal cross-session workspace lock.
- Distinct S1 units: Separate coding workers launched for independently checkable units of one planned change.
- Inter-S1 disturbance: Simultaneous writes can conflict in shared files. Another unit's unfinished changes can make a worker's build depend on timing.
- Attenuating coordination relation: The packaged workflow demands named file ownership and no shared-file simultaneous writes, directing model-selected worktree isolation or serialization.
- Feedback into subsequent S1 behaviour: Workers receive file-scoped briefs and the root collects results, lands the combination and runs its agreed verification.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The supplied workflow names the actual file collision hazard and different treatments selected for overlapping work.

## S3 — Inside-and-now control

- State: A(P)
- Function: Regulate current workspace commitments and worker mandates in two supported modes.
- Disturbance / variety regulated: Current tickets can block, go obsolete, exceed scope or settle without usable delivery. A proposed whole-task plan may require different constraints before launch.
- Decisive decision or feedback right: Coordinator chooses dispatch, redirect and withdrawal from the live ticket state. In the separate approved-plan mode the operator controls commitment of the whole plan to write execution.
- Decision owner: The coordinator model in experimental Router/Worker mode, or the legitimate project operator in the built-in planning mode.
- Supporting / enforcement mechanisms: Ticket board and detailed reports, scoped worker execution and mandate guard, approval-driven mode and implementation kickoff.
- Closure path: Coordinator messages alter the worker assignment or closure withdraws subsequent tool access. An approved plan returns to a writable mode and immediately starts the accepted implementation.
- Boundary reachability: Both modes are reachable in the installed REPL. Coordinator requires the shipped feature flag. The operator branch uses the shipped plan transition.
- Why this is / is not agent-owned: The coordinator chooses its disposition from current evidence. In plan mode the actual whole-task commitment requires the operator's decision.
- Evidence: [docs/SUBAGENTS.md](https://github.com/camilesing/CodeSmith/blob/95d409df404800b20816eb4143d0652536e32cc0/docs/SUBAGENTS.md#L73-L118) · [crates/cli/src/coordinator/tools.rs](https://github.com/camilesing/CodeSmith/blob/95d409df404800b20816eb4143d0652536e32cc0/crates/cli/src/coordinator/tools.rs#L415-L498) · [crates/agent-runtime/src/subagent.rs](https://github.com/camilesing/CodeSmith/blob/95d409df404800b20816eb4143d0652536e32cc0/crates/agent-runtime/src/subagent.rs#L418-L425) · [docs/HARNESS.md](https://github.com/camilesing/CodeSmith/blob/95d409df404800b20816eb4143d0652536e32cc0/docs/HARNESS.md#L112-L130) · [crates/cli/src/interactive/mod.rs](https://github.com/camilesing/CodeSmith/blob/95d409df404800b20816eb4143d0652536e32cc0/crates/cli/src/interactive/mod.rs#L385-L419) · [crates/cli/src/bundled_skills.rs](https://github.com/camilesing/CodeSmith/blob/95d409df404800b20816eb4143d0652536e32cc0/crates/cli/src/bundled_skills.rs#L126-L151)
- Basis: structural
- Confidence: high
- Caveats: The two modes are alternatives. Capacity thresholds and timeout machinery provide enforcement.
- Whole-system current view: Coordinator sees the active ticket board and full worker reports, scopes and attention. The operator receives the current whole-task plan with its intended changes before release to implementation.
- Current-control decision scope: Select or withdraw worker commitments and return guidance across the active workspace board. Separately release an approved current workspace plan to write execution.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Coordinator model | Active ticket states, worker reports, stale or blocked commitments | Coordinator sends corrective instructions or ends the ticket, which denies further tool calls and can cancel the worker. | [docs/SUBAGENTS.md](https://github.com/camilesing/CodeSmith/blob/95d409df404800b20816eb4143d0652536e32cc0/docs/SUBAGENTS.md#L73-L118) · [crates/cli/src/coordinator/tools.rs](https://github.com/camilesing/CodeSmith/blob/95d409df404800b20816eb4143d0652536e32cc0/crates/cli/src/coordinator/tools.rs#L415-L498) · [crates/agent-runtime/src/subagent.rs](https://github.com/camilesing/CodeSmith/blob/95d409df404800b20816eb4143d0652536e32cc0/crates/agent-runtime/src/subagent.rs#L418-L425) |
| Parent (`P`) | Project operator | First-party plan containing current task scope ready for approval | Operator choice controls restoration of a writable mode and the supplied kickoff drives implementation of the approved plan. | [docs/HARNESS.md](https://github.com/camilesing/CodeSmith/blob/95d409df404800b20816eb4143d0652536e32cc0/docs/HARNESS.md#L112-L130) · [crates/cli/src/interactive/mod.rs](https://github.com/camilesing/CodeSmith/blob/95d409df404800b20816eb4143d0652536e32cc0/crates/cli/src/interactive/mod.rs#L385-L419) · [crates/cli/src/bundled_skills.rs](https://github.com/camilesing/CodeSmith/blob/95d409df404800b20816eb4143d0652536e32cc0/crates/cli/src/bundled_skills.rs#L126-L151) |

## S3* — Complementary audit

- State: A
- Function: Challenge an implementer's reported workspace result through fresh direct inspection.
- Disturbance / variety regulated: A worker's completion report can omit a material code or test issue.
- Decisive decision or feedback right: Inspect the changed artifacts and choose an evidence-backed severity and corrective finding independent of the writing role.
- Decision owner: The model instantiated in CodeSmith's separate built-in read-only review role.
- Supporting / enforcement mechanisms: Fresh child context, path-level read access, role prompt, structured evidence output, completion injection and optional corrective implementer dispatch.
- Closure path: Findings return to the root through the child output. The root can dispatch an implementer for a fix when the review identifies a material issue.
- Boundary reachability: The stock registry can launch the review role with its own tool context and the launcher consumes the reported findings.
- Why this is / is not agent-owned: The reviewer model makes the judgment. The ordinary completion report, deterministic claim replay and orchestration transport have other functions.
- Evidence: [docs/SUBAGENTS.md](https://github.com/camilesing/CodeSmith/blob/95d409df404800b20816eb4143d0652536e32cc0/docs/SUBAGENTS.md#L164-L189) · [docs/HARNESS.md](https://github.com/camilesing/CodeSmith/blob/95d409df404800b20816eb4143d0652536e32cc0/docs/HARNESS.md#L172-L195) · [crates/agent-runtime/src/subagent.rs](https://github.com/camilesing/CodeSmith/blob/95d409df404800b20816eb4143d0652536e32cc0/crates/agent-runtime/src/subagent.rs#L383-L389) · [docs/SUBAGENTS.md](https://github.com/camilesing/CodeSmith/blob/95d409df404800b20816eb4143d0652536e32cc0/docs/SUBAGENTS.md#L318-L339) · [crates/agent-runtime/src/engine/result_verifier.rs](https://github.com/camilesing/CodeSmith/blob/95d409df404800b20816eb4143d0652536e32cc0/crates/agent-runtime/src/engine/result_verifier.rs#L1-L47)
- Basis: explicit and structural
- Confidence: high
- Caveats: Credit relies on the separate review of artifacts with corrective return. Replay of a producer-selected command alone does not support the claimed independence.
- Claim being audited: The originating worker's claim that an already-written change has satisfied the task and is ready.
- Ordinary reporting path: Completion summary, changes and risks produced by the work session.
- Complementary access path: The separate reviewer reads the actual diff/files and nearby code or tests and orders findings by severity with source locations.
- Independence boundary: The credited witness uses a fresh child role which has its own context and no edit rights. It independently examines a change written by another operational unit.
- Who acts on findings: The root sees reviewer evidence and can dispatch corrective implementation when the finding calls for a fix.

## S4 — Outside-and-then intelligence

- State: A
- Function: Adapt future project operating capability to the actual build, launch and observation environment.
- Disturbance / variety regulated: The generic run and verification workflows may use assumptions that fail in a project's real toolchain, setup or execution environment.
- Decisive decision or feedback right: Investigate and test project-specific options, then choose and write the working recipes for future run and verification tasks.
- Decision owner: The operating model after the packaged run-skill-generator workflow is invoked.
- Supporting / enforcement mechanisms: Project manifests and build/test output as evidence, built-in skills and local exact-name skill precedence.
- Closure path: Model-selected working commands are written as project skills. Subsequent runs and verifications invoke the discovered project overrides in place of generic workflows.
- Boundary reachability: The bundled command dispatches the first-party workflow and the registry discovers project skills before merging the bundled defaults.
- Why this is / is not agent-owned: The operator initiates the adaptation task. The model develops and selects the evidenced recipes and writes their future operating form.
- Evidence: [crates/cli/src/bundled_skills.rs](https://github.com/camilesing/CodeSmith/blob/95d409df404800b20816eb4143d0652536e32cc0/crates/cli/src/bundled_skills.rs#L153-L173) · [crates/cli/src/bundled_skills.rs](https://github.com/camilesing/CodeSmith/blob/95d409df404800b20816eb4143d0652536e32cc0/crates/cli/src/bundled_skills.rs#L251-L279) · [crates/cli/src/interactive/commands/skills_cmds.rs](https://github.com/camilesing/CodeSmith/blob/95d409df404800b20816eb4143d0652536e32cc0/crates/cli/src/interactive/commands/skills_cmds.rs#L25-L43) · [crates/cli/src/interactive/commands/skills_cmds.rs](https://github.com/camilesing/CodeSmith/blob/95d409df404800b20816eb4143d0652536e32cc0/crates/cli/src/interactive/commands/skills_cmds.rs#L196-L230) · [docs/CLI.md](https://github.com/camilesing/CodeSmith/blob/95d409df404800b20816eb4143d0652536e32cc0/docs/CLI.md#L120-L141)
- Basis: explicit and structural
- Confidence: moderate
- Caveats: Credit is scoped to adaptation of project execution and verification. Generic memory, current issue triage and version checks alone do not establish it.
- External distinction: The host project's build system, actual running entrypoint, environment requirements and observable results are external to CodeSmith's generic workflows.
- Future / prospective distinction: Which commands and conditions will make future run and verification tasks succeed in this project.
- Adaptation option generated: Validated project-specific operating recipes which override the two generic workflows.
- Path back into current capability / S3: The resulting project skills are persisted under the configured project root and selected by exact name for subsequent run/verify activation.

## S5 — Policy and identity

- State: —
- Function: No separate authority process resolves identity or ultimate-policy questions at the assessed workspace boundary.
- Disturbance / variety regulated: A conflict over the harness's constitutive authority is materially different from competing context or current permission requests.
- Decisive decision or feedback right: The reviewed mechanisms apply a fixed declared authority hierarchy and configurable operational rules without supplying decisive identity-level adjudication.
- Decision owner: No evidenced owner for this function within the assessed shipped mode.
- Supporting / enforcement mechanisms: Bundled constitution, instruction precedence, plan/tool approval, runtime mod policy and operator settings.
- Closure path: The constitution establishes a prior hierarchy. Supported settings and extensions change delegated capabilities or runtime tunables. No shipped distinct process was evidenced to alter constitutive authority through returned adjudication.
- Boundary reachability: The cited runtime and configuration surfaces are shipped.
- Why this is / is not agent-owned: The scope checks trace the material alternatives at the declared recursion.
- Evidence: [docs/HARNESS.md](https://github.com/camilesing/CodeSmith/blob/95d409df404800b20816eb4143d0652536e32cc0/docs/HARNESS.md#L18-L37) · [crates/agent/src/policy.rs](https://github.com/camilesing/CodeSmith/blob/95d409df404800b20816eb4143d0652536e32cc0/crates/agent/src/policy.rs#L1-L32) · [crates/prompts/src/runtime.rs](https://github.com/camilesing/CodeSmith/blob/95d409df404800b20816eb4143d0652536e32cc0/crates/prompts/src/runtime.rs#L258-L286) · [crates/cli/src/bundled_skills.rs](https://github.com/camilesing/CodeSmith/blob/95d409df404800b20816eb4143d0652536e32cc0/crates/cli/src/bundled_skills.rs#L175-L194) · [crates/cli/src/bundled_skills.rs](https://github.com/camilesing/CodeSmith/blob/95d409df404800b20816eb4143d0652536e32cc0/crates/cli/src/bundled_skills.rs#L214-L229)
- Basis: structural
- Confidence: moderate
- Caveats: The finding is bounded to the reviewed source and declared distribution.

### Absence scope

- Surfaces inspected: Constitution and prompt assembly, mod policy registration, operator config workflow and explicit extension consent.
- Plausible first-party paths checked: A constitutive purpose or ultimate-policy dispute reaching a legitimate final authority, with a returned and applied ruling.
- Why no material first-party path remains: The constitution establishes a prior hierarchy. Supported settings and extensions change delegated capabilities or runtime tunables. No shipped distinct process was evidenced to alter constitutive authority through returned adjudication.

## Recursion

The root coding session and each substantive worker have distinguishable outcomes. The coordinator can control whole-workspace worker commitments. Read-only roles are evaluated for their specialized judgments rather than counted as equivalent writing units.

## Variety and escalation

The runtime channels reports, model actions and tool outcomes. The batch workflow regulates shared-file interference through negotiated scope and isolation. Coordinator tickets make exceptional worker blockers available to the parent for disposition.

## Evidence gaps

Assessment is based on pinned source and operating documentation. No model-backed trial, coordinator session replay, project-skill creation runtime test or independent secondary review was performed.
