---
harness_id: medha-agent
project_name: Medha Agent
repository: https://github.com/kashyaprajharsh/medha-agent
review_ref: 36684d5ab5ce69b0e70eecda2b452456f0508569
reviewed_at: 2026-12-05
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: C
autonomy_s3: A(P)
autonomy_s3_star: A
autonomy_s4: P
autonomy_s5: —
---

# Medha Agent

## Review boundary

- System in focus: A Medha workspace session and its managed child tree, including packaged extension admission.
- Purpose and identity: Execute and supervise coding tasks with a Rust model/tool kernel and operator-controlled extensions.
- Relevant environment: Local project and Git state, selected provider, operator, configured sandbox and external extension sources.
- Standard-distribution boundary: Installed CLI and shared server runtime, TUI/desktop/editor clients, native agent controls and skill/plugin admission.
- Credited operating / distribution surfaces: Kernel model/tool/observe loop, child pool, patch supervision, guarded external skill install and native plugin controls.
- Adjacent first-party surfaces excluded from ownership: External model internals, package sources, release CI and Terminal-Bench fixtures are adjacent.
- First-party operating / deployment modes considered: Local interactive session, headless run, writer and read-only children, installed extension management.
- Recursion level: One root workspace commitment and its subordinate workers.
- Reviewed revision: 36684d5ab5ce69b0e70eecda2b452456f0508569
- Observation date: 2026-12-05
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The shared Rust runtime binds model dispatch, authorization and durable session state to caller-native frontends. Isolated child kernels report outcomes and patches to a root that can steer execution. Guarded skill and plugin managers feed usable extensions back into sessions. [README.md](https://github.com/kashyaprajharsh/medha-agent/blob/36684d5ab5ce69b0e70eecda2b452456f0508569/README.md#L267-L305), [README.md](https://github.com/kashyaprajharsh/medha-agent/blob/36684d5ab5ce69b0e70eecda2b452456f0508569/README.md#L339-L375), [docs/WHAT_IS_MEDHA.md](https://github.com/kashyaprajharsh/medha-agent/blob/36684d5ab5ce69b0e70eecda2b452456f0508569/docs/WHAT_IS_MEDHA.md#L2012-L2053), [crates/runtime/src/session/instructions.rs](https://github.com/kashyaprajharsh/medha-agent/blob/36684d5ab5ce69b0e70eecda2b452456f0508569/crates/runtime/src/session/instructions.rs#L23-L60)

## Operational model

Root and child models perform task-specific actions. The root can choose additional work or intervention based on child state, while the operator supervises the live tree. Extension decisions and complementary installer judgments have their own owners. [docs/WHAT_IS_MEDHA.md](https://github.com/kashyaprajharsh/medha-agent/blob/36684d5ab5ce69b0e70eecda2b452456f0508569/docs/WHAT_IS_MEDHA.md#L2114-L2144), [README.md](https://github.com/kashyaprajharsh/medha-agent/blob/36684d5ab5ce69b0e70eecda2b452456f0508569/README.md#L179-L189), [crates/tools/src/skills.rs](https://github.com/kashyaprajharsh/medha-agent/blob/36684d5ab5ce69b0e70eecda2b452456f0508569/crates/tools/src/skills.rs#L1068-L1114)

## S1 — Operations

- State: A
- Function: Complete investigation and code tasks as root or child.
- Disturbance / variety regulated: Workspace state, provider replies, task-specific evidence and tool outcomes.
- Decisive decision or feedback right: Select concrete tool actions and continue or finish in response to observations.
- Decision owner: The operating model in the root or child kernel.
- Supporting / enforcement mechanisms: Provider dispatch, narrowed tool registry, sandbox, approvals and state log.
- Closure path: Successful and failed actions are represented in session state and fed into later model requests or the reported result.
- Boundary reachability: Installed interactive and headless modes use the same kernel and share the supported child runtime.
- Why this is / is not agent-owned: The model chooses which actions answer the task. The gate constrains whether they execute.
- Evidence: [README.md](https://github.com/kashyaprajharsh/medha-agent/blob/36684d5ab5ce69b0e70eecda2b452456f0508569/README.md#L339-L375), [crates/kernel/src/session/dispatch.rs](https://github.com/kashyaprajharsh/medha-agent/blob/36684d5ab5ce69b0e70eecda2b452456f0508569/crates/kernel/src/session/dispatch.rs#L1-L58), [docs/WHAT_IS_MEDHA.md](https://github.com/kashyaprajharsh/medha-agent/blob/36684d5ab5ce69b0e70eecda2b452456f0508569/docs/WHAT_IS_MEDHA.md#L2012-L2042)
- Basis: structural
- Confidence: high
- Caveats: Consequential actions can require human approval. Model autonomy concerns the choice of task work within those constraints.

## S2 — Coordination

- State: C
- Function: Coordinate concurrently assigned child writers around shared checkout and capacity interference.
- Disturbance / variety regulated: Independent writers working on the same project can collide on mutable files and compete to occupy the same tree's finite slots.
- Decisive decision or feedback right: Compose separately tasked units through the writer isolation and patch reconciliation path under common capacity limits.
- Decision owner: The delegating root configures assignments within operator-set limits, with separate parent review of apply. The runtime guards allocation and conflicting integration.
- Supporting / enforcement mechanisms: Private per-child worktrees, shared cap, settlement reports and conditional patch apply.
- Closure path: A conflicting patch applies nothing and returns a conflict to the root. Exhausted capacity refuses admission and settlement makes a subsequent launch possible.
- Boundary reachability: The native delegate, wait, and apply tools expose these paths for ordinary child work.
- Why this is / is not agent-owned: The operators' composed isolation and refusal path already attenuates concrete interference. The inspected runtime supplies no automatic semantic negotiation of overlapping changes.
- Evidence: [docs/WHAT_IS_MEDHA.md](https://github.com/kashyaprajharsh/medha-agent/blob/36684d5ab5ce69b0e70eecda2b452456f0508569/docs/WHAT_IS_MEDHA.md#L2020-L2034), [docs/WHAT_IS_MEDHA.md](https://github.com/kashyaprajharsh/medha-agent/blob/36684d5ab5ce69b0e70eecda2b452456f0508569/docs/WHAT_IS_MEDHA.md#L2055-L2076), [docs/WHAT_IS_MEDHA.md](https://github.com/kashyaprajharsh/medha-agent/blob/36684d5ab5ce69b0e70eecda2b452456f0508569/docs/WHAT_IS_MEDHA.md#L2099-L2135), [crates/orchestrator/src/worktree.rs](https://github.com/kashyaprajharsh/medha-agent/blob/36684d5ab5ce69b0e70eecda2b452456f0508569/crates/orchestrator/src/worktree.rs#L1248-L1305)
- Basis: structural
- Confidence: medium
- Caveats: Worktree allocation and patch conflict are the bounded witness. Generic agent messaging does not establish a broader S2.

- Distinct S1 units: Separately generated, model-owned writer sessions doing different parts of one root workspace commitment.
- Inter-S1 disturbance: Concurrent writes may target the same files or contend for the same finite child slots.
- Attenuating coordination relation: Isolate writes per child; detect conflicting returns at the shared apply point; refuse over-cap launches.
- Feedback into subsequent S1 behaviour: Actual patch conflict or slot refusal returns to the controlling root, which can reassign work or wait for settlement and retry.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The relation responds to cross-unit shared-file and execution-capacity conflict and changes admissible subsequent actions.

## S3 — Inside-and-now control

- State: A(P)
- Function: Regulate active commitments across the session and its child tree.
- Disturbance / variety regulated: Children can stall, consume resources, require redirection or produce outcomes that change current priorities.
- Decisive decision or feedback right: Select which live child commitment to steer, stop, resume or replace; authorize the return of a writer patch where applicable.
- Decision owner: Root agent for current child work, and the workspace operator in a separate manual tree-supervision path.
- Supporting / enforcement mechanisms: Owned-child status, token/phase counters, persisted reports, operator panes and cancellation handles.
- Closure path: Control decisions change an owned child's queued work or settle its run. Delivered reports and apply outcomes return to the root.
- Boundary reachability: Installed root tools and TUI control the same owned tree. Native operator controls can stop selected or all children.
- Why this is / is not agent-owned: Removing root judgment removes task-aware intervention choices. In the parent mode the operator selects the active intervention.
- Evidence: [README.md](https://github.com/kashyaprajharsh/medha-agent/blob/36684d5ab5ce69b0e70eecda2b452456f0508569/README.md#L179-L189), [docs/WHAT_IS_MEDHA.md](https://github.com/kashyaprajharsh/medha-agent/blob/36684d5ab5ce69b0e70eecda2b452456f0508569/docs/WHAT_IS_MEDHA.md#L2012-L2046), [docs/WHAT_IS_MEDHA.md](https://github.com/kashyaprajharsh/medha-agent/blob/36684d5ab5ce69b0e70eecda2b452456f0508569/docs/WHAT_IS_MEDHA.md#L2072-L2076), [docs/WHAT_IS_MEDHA.md](https://github.com/kashyaprajharsh/medha-agent/blob/36684d5ab5ce69b0e70eecda2b452456f0508569/docs/WHAT_IS_MEDHA.md#L2114-L2144), [crates/tools/src/agents.rs](https://github.com/kashyaprajharsh/medha-agent/blob/36684d5ab5ce69b0e70eecda2b452456f0508569/crates/tools/src/agents.rs#L1117-L1180)
- Basis: structural
- Confidence: medium
- Caveats: The claim is current workspace control. Human review of patches is not interchangeable with autonomous merge authority.

- Whole-system current view: Owned child states, running phases, counts, completion/patch reports and root workspace status.
- Current-control decision scope: Select or revise current commitments, cancellation targets and continued work across the owned child tree.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Root model | Report or current child state calls for intervention | Root chooses steer, cancel or follow-up. The orchestrator queues or settles the affected work and returns its state. | [docs/WHAT_IS_MEDHA.md](https://github.com/kashyaprajharsh/medha-agent/blob/36684d5ab5ce69b0e70eecda2b452456f0508569/docs/WHAT_IS_MEDHA.md#L2020-L2042), [docs/WHAT_IS_MEDHA.md](https://github.com/kashyaprajharsh/medha-agent/blob/36684d5ab5ce69b0e70eecda2b452456f0508569/docs/WHAT_IS_MEDHA.md#L2119-L2140) |
| Parent (`P`) | Workspace operator | Operator inspects active root and child panes | Operator selects which children to stop and whether the root should continue; the running processes receive those interventions. | [README.md](https://github.com/kashyaprajharsh/medha-agent/blob/36684d5ab5ce69b0e70eecda2b452456f0508569/README.md#L174-L189), [docs/WHAT_IS_MEDHA.md](https://github.com/kashyaprajharsh/medha-agent/blob/36684d5ab5ce69b0e70eecda2b452456f0508569/docs/WHAT_IS_MEDHA.md#L2072-L2076) |

## S3* — Complementary audit

- State: A
- Function: Apply a complementary model judgment to ambiguous external skill admission evidence.
- Disturbance / variety regulated: The ordinary static scan cannot judge whether an observed ambiguous content finding warrants stopping admission.
- Decisive decision or feedback right: Determine if an ambiguous operational-admission finding should be cleared, retained, or blocked.
- Decision owner: A distinct tool-less model call configured as the skill judge.
- Supporting / enforcement mechanisms: Staged package, bounded source-byte evidence, static scanner, verdict parser and guarded installation.
- Closure path: A dangerous verdict aborts the installation. Admissible verdicts affect the recorded disposition, subject to mandatory structural review.
- Boundary reachability: Runtime setup wires the judge into the skill store. The ordinary guarded install escalates ambiguous staged content to it.
- Why this is / is not agent-owned: The judge interprets observed content against the boundary. The scanner and installer provide and enforce evidence and verdicts.
- Evidence: [crates/runtime/src/session/instructions.rs](https://github.com/kashyaprajharsh/medha-agent/blob/36684d5ab5ce69b0e70eecda2b452456f0508569/crates/runtime/src/session/instructions.rs#L23-L60), [crates/runtime/src/skill_judge.rs](https://github.com/kashyaprajharsh/medha-agent/blob/36684d5ab5ce69b0e70eecda2b452456f0508569/crates/runtime/src/skill_judge.rs#L24-L41), [crates/tools/src/judge.rs](https://github.com/kashyaprajharsh/medha-agent/blob/36684d5ab5ce69b0e70eecda2b452456f0508569/crates/tools/src/judge.rs#L26-L54), [crates/tools/src/skills.rs](https://github.com/kashyaprajharsh/medha-agent/blob/36684d5ab5ce69b0e70eecda2b452456f0508569/crates/tools/src/skills.rs#L1068-L1114)
- Basis: structural
- Confidence: medium
- Caveats: The witness is narrow and conditional on ambiguous skill admission with the judge available. It does not claim independent auditing of writer patches or workload benchmark correctness.

- Claim being audited: A staged external skill is appropriate to admit under its actual package contents despite an ambiguous scanner finding.
- Ordinary reporting path: Package declaration and the installer's ordinary static scan and status.
- Complementary access path: The judge receives flagged source content gathered directly from the staged package plus the scanner findings.
- Independence boundary: Its dedicated request carries review instructions and source evidence without the requester’s task dialogue; it decides separately from the scanner and author.
- Who acts on findings: The installer refuses, preserves caution or records clearance subject to structural review.

## S4 — Outside-and-then intelligence

- State: P
- Function: Adopt external extension changes into future workspace capability.
- Disturbance / variety regulated: New upstream packages or revisions can add capability or change requested access.
- Decisive decision or feedback right: Decide whether to adopt a discovered plugin version and enable it after reviewing its proposed access.
- Decision owner: The workspace operator.
- Supporting / enforcement mechanisms: GitHub or marketplace discovery, revision/content pins, update planning, access comparison and activation state.
- Closure path: The operator's selection applies the update and enables the accepted extension; subsequent session operations use its exposed surfaces.
- Boundary reachability: Plugin discovery and activation are shipped workspace features, with update decisions exposed by native resource handlers.
- Why this is / is not agent-owned: The runtime compares and applies. The operator decides whether the new extension should become an operating capability.
- Evidence: [README.md](https://github.com/kashyaprajharsh/medha-agent/blob/36684d5ab5ce69b0e70eecda2b452456f0508569/README.md#L287-L300), [crates/medha-cli/src/application_resources.rs](https://github.com/kashyaprajharsh/medha-agent/blob/36684d5ab5ce69b0e70eecda2b452456f0508569/crates/medha-cli/src/application_resources.rs#L663-L720), [crates/runtime/src/session/instructions.rs](https://github.com/kashyaprajharsh/medha-agent/blob/36684d5ab5ce69b0e70eecda2b452456f0508569/crates/runtime/src/session/instructions.rs#L49-L61), [docs/WHAT_IS_MEDHA.md](https://github.com/kashyaprajharsh/medha-agent/blob/36684d5ab5ce69b0e70eecda2b452456f0508569/docs/WHAT_IS_MEDHA.md#L2833-L2849)
- Basis: structural
- Confidence: medium
- Caveats: Drafting a reusable skill does not autonomously publish it when the save route needs operator approval.

- External distinction: An external plugin catalog or pinned upstream package changes availability or requests new access.
- Future / prospective distinction: The operator assesses use and access for subsequent work, beyond the current tool call.
- Adaptation option generated: A candidate plugin or update plan with a concrete revision and access delta.
- Path back into current capability / S3: The update and approved activation feed the extension inventory consumed during workspace operation.

## S5 — Policy and identity

- State: —
- Function: No supplied adjudication of enduring identity or ultimate mission was established within the workspace session.
- Disturbance / variety regulated: An enduring authority or purpose question can arise independently of a workspace approval or task priority.
- Decisive decision or feedback right: No bounded supported role returns a decision resolving such a question into workspace governance.
- Decision owner: No S5 owner established for the reviewed operating distribution.
- Supporting / enforcement mechanisms: Project/persona instructions, local permission grants, policy configuration and human action review.
- Closure path: Settings and approvals change supported capabilities or running actions within the operator's project.
- Boundary reachability: Configuration and gate paths are first-party. Maintainer policy for this open-source package is outside the task boundary.
- Why this is / is not agent-owned: Workspace trust, tool policy choice and extension adoption do not establish an identity-level adjudication arrangement.
- Evidence: [README.md](https://github.com/kashyaprajharsh/medha-agent/blob/36684d5ab5ce69b0e70eecda2b452456f0508569/README.md#L308-L337), [crates/runtime/src/session/instructions.rs](https://github.com/kashyaprajharsh/medha-agent/blob/36684d5ab5ce69b0e70eecda2b452456f0508569/crates/runtime/src/session/instructions.rs#L23-L58), [crates/medha-cli/src/application_resources.rs](https://github.com/kashyaprajharsh/medha-agent/blob/36684d5ab5ce69b0e70eecda2b452456f0508569/crates/medha-cli/src/application_resources.rs#L530-L558), [docs/WHAT_IS_MEDHA.md](https://github.com/kashyaprajharsh/medha-agent/blob/36684d5ab5ce69b0e70eecda2b452456f0508569/docs/WHAT_IS_MEDHA.md#L2883-L2898)
- Basis: structural
- Confidence: medium
- Caveats: Operators remain responsible for their workspaces. This is a bounded claim about shipped runtime paths.

### Absence scope

- Surfaces inspected: Project and persona instructions, approval and workspace trust handlers, plugin activation and project lock policy.
- Plausible first-party paths checked: Project trust, policy preset, persona selection and escalation from ordinary guarded requests.
- Why no material first-party path remains: These paths configure a task cell, constrain execution, or select new capabilities. They do not route an identity or ultimate-policy issue to a deciding authority with a distinct return path.

## Recursion

The scoped root can own multiple child kernels with narrowed rights. An installer judge is a complementary role at the workspace extension boundary. The OSS maintainers and model provider are outside that cell.

## Variety and escalation

Durable child outcomes, status and worktree conflicts return real execution differences to the root. Approval and trust labels expose situations that require operator intervention.

## Evidence gaps

Pinned static source only. No live model, package install, sandbox or cross-platform runtime test was performed. The S3* witness is conditional and restricted to the guarded installer path.
