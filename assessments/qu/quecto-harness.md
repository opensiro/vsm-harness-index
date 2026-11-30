---
harness_id: quecto-harness
project_name: Quecto Harness
repository: https://github.com/jesdga95/quecto-harness
review_ref: d42141fa96accbbd748529296a828cf425fcfb82
reviewed_at: 2026-11-30
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: A
autonomy_s3: P
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---

# Quecto Harness

## Review boundary

- System in focus: One local Quecto Harness project session, including directly launched first-party worker sessions.
- Purpose and identity: Model-guided coding and inspection in a configured project folder.
- Relevant environment: Local Go process, embedded browser UI or desktop wrapper, project filesystem, configured model server and operator.
- Standard-distribution boundary: Same Go runtime in local CLI/service or desktop packaging, with bundled execute, plan, permissions and direct worker delegation.
- Credited operating / distribution surfaces: The built-in model/tool loop, plan and execution prompts, approval handshake, project session store, named subagents and return channel.
- Adjacent first-party surfaces excluded from ownership: Development instructions, packaging workflows and test fixtures. Provider internals and user-added MCP servers are outside credited ownership.
- First-party operating / deployment modes considered: Single-agent execution and optional multi-agent plan/execute with a legitimate project operator.
- Recursion level: Project task and its root session plus configured one-level workers. Separate installation sessions are outside this assessment recursion.
- Reviewed revision: d42141fa96accbbd748529296a828cf425fcfb82
- Observation date: 2026-11-30
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

A local binary hosts the evented browser interface, transcript/state, model client and project-scoped tools. An engine runs model turns and tool feedback, persists session state, and can launch a fresh child in the same project. Plan mode builds a structured draft and binds the operator decision to an execute-mode kickoff.

[README.md](https://github.com/jesdga95/quecto-harness/blob/d42141fa96accbbd748529296a828cf425fcfb82/README.md#L39-L88) · [internal/agent/engine.go](https://github.com/jesdga95/quecto-harness/blob/d42141fa96accbbd748529296a828cf425fcfb82/internal/agent/engine.go#L1496-L1534) · [internal/agent/delegate.go](https://github.com/jesdga95/quecto-harness/blob/d42141fa96accbbd748529296a828cf425fcfb82/internal/agent/delegate.go#L399-L441) · [internal/agent/plan.go](https://github.com/jesdga95/quecto-harness/blob/d42141fa96accbbd748529296a828cf425fcfb82/internal/agent/plan.go#L259-L322)

## Operational model

The primary operational unit is the model session that turns a task into observations, edits, tests or a response. In configured delegation mode the launcher and its children can produce distinct parts of the project's work. Model reasoning assigns file scopes in the supplied planner, while the operator can commit or revise the whole proposed execution plan.

## S1 — Operations

- State: A
- Function: Pursue a coding or investigation task through a first-party model/tool loop.
- Disturbance / variety regulated: Incomplete workspace observations, tool results, permission decisions and turn changes.
- Decisive decision or feedback right: Choose inspections, modifications, and additional actions after observing tool results.
- Decision owner: The configured model in a root session or launched child.
- Supporting / enforcement mechanisms: Project-scoped tools, session transcript, write permissions, configured model server and call limits.
- Closure path: Runtime executes the selected actions, records outcomes for subsequent model requests and settles a response when the model finishes.
- Boundary reachability: Execute mode is distributed with the Go runtime, and approved plans are returned directly into this same model loop.
- Why this is / is not agent-owned: The runtime transports outcomes and applies constraints. The model supplies the discretionary work and response.
- Evidence: [README.md](https://github.com/jesdga95/quecto-harness/blob/d42141fa96accbbd748529296a828cf425fcfb82/README.md#L39-L69) · [internal/agent/engine.go](https://github.com/jesdga95/quecto-harness/blob/d42141fa96accbbd748529296a828cf425fcfb82/internal/agent/engine.go#L1496-L1547) · [internal/agent/engine.go](https://github.com/jesdga95/quecto-harness/blob/d42141fa96accbbd748529296a828cf425fcfb82/internal/agent/engine.go#L1570-L1629)
- Basis: structural
- Confidence: high
- Caveats: Ask mode gates some calls. The distribution also supports allowlist/full execution and the model still owns work selection.

## S2 — Coordination

- State: A
- Function: Partition file ownership before concurrent sibling work.
- Disturbance / variety regulated: Configured workers share one project directory and may race or overwrite related edits.
- Decisive decision or feedback right: Assign each modified file and shared interface to one writer and give each worker an independent brief.
- Decision owner: The root planning model in the built-in multi-worker plan mode.
- Supporting / enforcement mechanisms: Planner execution sections, named child slots, plan approval, brief translation, parallel launch and completion delivery.
- Closure path: Approved execution scopes return to the same model as kickoff. Each child receives its selected brief and runs in the project. The launcher receives child results.
- Boundary reachability: Plan mode renders the exclusive-file instruction when worker slots are available, and the built-in execute mode consumes the approved execution entries.
- Why this is / is not agent-owned: The prompt supplies the coordination relation. The model chooses concrete work partitions and briefs while operator approval controls the overall commitment.
- Evidence: [internal/prompts/mode_plan.md](https://github.com/jesdga95/quecto-harness/blob/d42141fa96accbbd748529296a828cf425fcfb82/internal/prompts/mode_plan.md#L16-L35) · [internal/prompts/plan_approved.md](https://github.com/jesdga95/quecto-harness/blob/d42141fa96accbbd748529296a828cf425fcfb82/internal/prompts/plan_approved.md#L1-L6) · [internal/agent/delegate.go](https://github.com/jesdga95/quecto-harness/blob/d42141fa96accbbd748529296a828cf425fcfb82/internal/agent/delegate.go#L399-L441) · [internal/agent/delegate.go](https://github.com/jesdga95/quecto-harness/blob/d42141fa96accbbd748529296a828cf425fcfb82/internal/agent/delegate.go#L517-L549)
- Basis: explicit and structural
- Confidence: moderate
- Caveats: Scopes are carried by briefs. The assessed path does not enforce file ownership with locks, and generic ad hoc delegation does not itself supply this coordination loop.
- Distinct S1 units: Primary model session and configured sibling workers with distinct execution entries and independently performed changes.
- Inter-S1 disturbance: Parallel writes in one project could touch the same files or share ambiguous ownership of modules and interfaces.
- Attenuating coordination relation: The bundled planner instructs the model to give each affected file one writer and explicitly allocate shared interfaces.
- Feedback into subsequent S1 behaviour: The approved plan is injected into execute context and converted to separate child briefs. Subsequent child operations follow those scoped commitments.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The supplied rule is conditional on multiple available slots and explicitly prohibits assigning the same file twice.

## S3 — Inside-and-now control

- State: P
- Function: Supervise the current project-task commitment and scope before execution.
- Disturbance / variety regulated: A proposed implementation may commit the project to an unacceptable plan or worker split.
- Decisive decision or feedback right: Approve the full execution commitment or return a specific revision request before write execution starts.
- Decision owner: The project operator in the bundled plan mode.
- Supporting / enforcement mechanisms: Structured draft validation, approval question, execute-mode switch and seeded to-dos.
- Closure path: Revision text is returned to the planner. Approval switches the same turn, seeds accepted to-dos and makes the accepted plan the execution kickoff.
- Boundary reachability: The supplied plan-mode tools and operator approval card are part of standard distribution.
- Why this is / is not agent-owned: The model proposes allocations and work. The operator decides whether the whole scoped plan enters execution.
- Evidence: [internal/prompts/mode_plan.md](https://github.com/jesdga95/quecto-harness/blob/d42141fa96accbbd748529296a828cf425fcfb82/internal/prompts/mode_plan.md#L16-L36) · [internal/agent/plan.go](https://github.com/jesdga95/quecto-harness/blob/d42141fa96accbbd748529296a828cf425fcfb82/internal/agent/plan.go#L259-L322) · [internal/agent/engine.go](https://github.com/jesdga95/quecto-harness/blob/d42141fa96accbbd748529296a828cf425fcfb82/internal/agent/engine.go#L1622-L1629)
- Basis: structural
- Confidence: moderate
- Caveats: This is supervision at one project-task recursion. Fixed limits and child routing alone establish no additional autonomous whole-task control mode.
- Whole-system current view: The operator gets the plan spanning goal, changes, steps and named execution assignments for the current project task.
- Current-control decision scope: Approve or return revisions on current work scope and allocation, with an immediate gate on changing into execute mode.

## S3* — Complementary audit

- State: —
- Function: No separate complementary audit closure is supplied at the declared task recursion.
- Disturbance / variety regulated: An implementation may differ from the completion reported by its author.
- Decisive decision or feedback right: No separate first-party owner is assigned independent audit judgment with a required corrective return.
- Decision owner: The root planner checks work it commissioned as part of ordinary integration.
- Supporting / enforcement mechanisms: Shared project reads and tests, child reports, final integration instructions and project diff display.
- Closure path: The launcher consumes reports and checks work during execution.
- Boundary reachability: The check instruction and artifacts are present in the approved-plan path.
- Why this is / is not agent-owned: The root's ordinary check remains part of its own operational commitment. Generic tools can also be used to author a separate review arrangement.
- Evidence: [internal/prompts/mode_plan.md](https://github.com/jesdga95/quecto-harness/blob/d42141fa96accbbd748529296a828cf425fcfb82/internal/prompts/mode_plan.md#L21-L28) · [internal/prompts/plan_approved.md](https://github.com/jesdga95/quecto-harness/blob/d42141fa96accbbd748529296a828cf425fcfb82/internal/prompts/plan_approved.md#L1-L6) · [internal/agent/delegate.go](https://github.com/jesdga95/quecto-harness/blob/d42141fa96accbbd748529296a828cf425fcfb82/internal/agent/delegate.go#L517-L549) · [README.md](https://github.com/jesdga95/quecto-harness/blob/d42141fa96accbbd748529296a828cf425fcfb82/README.md#L85-L88)
- Basis: structural
- Confidence: moderate
- Caveats: Review judgment outside the shipped plan workflow is outside this boundary.

### Absence scope

- Surfaces inspected: Plan execution roles, child result reporting, project diff and supplied toolset.
- Plausible first-party paths checked: Complementary independent reviewer or verifier path that challenges an operational claim and returns a disposition.
- Why no material first-party path remains: The approved planner directs its own integrator to check delegated output. The distribution supplies no distinct audit assignment or corrective disposition separate from ordinary execution.

## S4 — Outside-and-then intelligence

- State: —
- Function: No first-party prospective capability-adaptation loop at the declared recursion.
- Disturbance / variety regulated: Changes to models, tools or external project conditions could require future operational changes.
- Decisive decision or feedback right: No supplied loop converts prospective external distinctions into an adopted change of harness capability.
- Decision owner: No evidenced owner for this loop.
- Supporting / enforcement mechanisms: Model/provider settings, web search, compaction and implementation planning.
- Closure path: Search informs current work and configuration changes affect subsequent sessions.
- Boundary reachability: These facilities are reachable through the shipped UI and tools.
- Why this is / is not agent-owned: Project feature planning and choosing a model from settings do not establish that the environment is assessed for future viability and returned as a capability decision.
- Evidence: [README.md](https://github.com/jesdga95/quecto-harness/blob/d42141fa96accbbd748529296a828cf425fcfb82/README.md#L48-L84) · [internal/prompts/mode_plan.md](https://github.com/jesdga95/quecto-harness/blob/d42141fa96accbbd748529296a828cf425fcfb82/internal/prompts/mode_plan.md#L6-L34) · [internal/config/store.go](https://github.com/jesdga95/quecto-harness/blob/d42141fa96accbbd748529296a828cf425fcfb82/internal/config/store.go#L337-L389)
- Basis: structural
- Confidence: moderate
- Caveats: The host model or user might independently propose future changes outside the supplied loop.

### Absence scope

- Surfaces inspected: Agent settings, web search, plan/execute and session carry/compaction.
- Plausible first-party paths checked: External research driving a prospective harness capability alternative and return through operational adoption.
- Why no material first-party path remains: The checked paths serve an assigned task, summarize current evidence or directly edit settings. No material first-party prospective adoption process was found.

## S5 — Policy and identity

- State: —
- Function: No first-party identity or ultimate-policy decision loop at the assessed recursion.
- Disturbance / variety regulated: A conflict over constitutive purpose or governing authority could exceed ordinary project or tool permissions.
- Decisive decision or feedback right: No shipped authority cycle adjudicates a constitutive issue and applies the returned ruling.
- Decision owner: No evidenced owner of a separate identity decision loop.
- Supporting / enforcement mechanisms: Project/agent settings, instructions, allowed tools and per-action permission decisions.
- Closure path: Settings and permission responses affect model prompts and allowed work.
- Boundary reachability: The app exposes configuration and permission cards in the standard runtime.
- Why this is / is not agent-owned: The operator configures and supervises bounded task use. Those paths apply constraints and resolve particular requests.
- Evidence: [README.md](https://github.com/jesdga95/quecto-harness/blob/d42141fa96accbbd748529296a828cf425fcfb82/README.md#L39-L77) · [internal/agent/engine.go](https://github.com/jesdga95/quecto-harness/blob/d42141fa96accbbd748529296a828cf425fcfb82/internal/agent/engine.go#L1985-L2048) · [internal/config/store.go](https://github.com/jesdga95/quecto-harness/blob/d42141fa96accbbd748529296a828cf425fcfb82/internal/config/store.go#L337-L389)
- Basis: structural
- Confidence: moderate
- Caveats: Source repository maintainership is outside the task recursion.

### Absence scope

- Surfaces inspected: Configuration, project instructions, tool permissions and plan approval.
- Plausible first-party paths checked: A policy issue reaching legitimate final authority and returning an authoritative identity rule governing subsequent work.
- Why no material first-party path remains: The inspected paths implement static instructions, ordinary task commitments and per-action authorization.

## Recursion

The configured project task has a root and one-level launched operational sessions. A child inherits project, toolset and launch mode. This does not imply every child contains its own nested metasystem.

## Variety and escalation

Model guidance handles the ordinary work variety. Approved work partitioning limits shared-file interference. Permission prompts, user revision and bounded worker capacity cover distinct disturbances.

## Evidence gaps

Assessment uses source inspection at the pinned revision and test source where applicable. No model-backed run or separate semantic reviewer was used.
