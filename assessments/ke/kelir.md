---
harness_id: kelir
project_name: kelir
repository: https://github.com/adhikasp/kelir
review_ref: 678662989001d8529419ef04e699bec5c821a142
reviewed_at: 2026-11-29
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: —
autonomy_s3: A(P)
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---

# kelir

## Review boundary

- System in focus: Installed Rust kelir binary, including a root session and its native child-session tree.
- Purpose and identity: Thin model-directed coding harness with durable sessions and minimal native tools.
- Relevant environment: Workspace, external provider, user, shell commands, configured skills and gates, provider capacity.
- Standard-distribution boundary: CLI/TUI, headless and channel modes, built-in session control, children, gates and background jobs. User scripts and external MCP bridges are external compositions.
- Credited operating / distribution surfaces: Native model/tool loop, child registry, owner-only IPC and live steering, session logs and built-in gate runner.
- Adjacent first-party surfaces excluded from ownership: Repository self-development reviews, retrospectives, CI/tests and sample gate scripts are not installed autonomous organizational actors.
- First-party operating / deployment modes considered: Interactive and headless root sessions, foreground/background children, brief, operator steering, gates and channel mode.
- Recursion level: Root task/session tree.
- Reviewed revision: 678662989001d8529419ef04e699bec5c821a142
- Observation date: 2026-11-29
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The binary drives model requests, executes shell/edit/compact calls, and appends tool outcomes to the session log. The root session keeps an atomically capped registry of descendants, each with a separate log and model context. Foreground results return through stdout; background settlement wakes the parent. Native CLI commands permit inspection and descendant termination from model-issued shell calls or the owning terminal. Gates can intercept selected lifecycle events; nothing is enabled by default and failures allow progress. [README.md](https://github.com/adhikasp/kelir/blob/678662989001d8529419ef04e699bec5c821a142/README.md#L29-L114); [src/core/session/turnloop.rs](https://github.com/adhikasp/kelir/blob/678662989001d8529419ef04e699bec5c821a142/src/core/session/turnloop.rs#L156-L260); [docs/reference/children.md](https://github.com/adhikasp/kelir/blob/678662989001d8529419ef04e699bec5c821a142/docs/reference/children.md); [docs/reference/gates.md](https://github.com/adhikasp/kelir/blob/678662989001d8529419ef04e699bec5c821a142/docs/reference/gates.md).

## Operational model

Model-directed sessions implement tasks. Root and child agents may perform distinct subtasks; the root retains aggregate visibility and authority over its descendants. Distinguish model selection of interventions from the deterministic registry's cap enforcement. A brief is a side question on a copied context, not necessarily an independent audit.

## S1 — Operations

- State: A
- Function: Carry out workspace tasks using the model-directed session loop.
- Disturbance / variety regulated: Unknown source, tool errors and changing task state.
- Decisive decision or feedback right: Select shell/edit/compact actions and next response based on returned observations.
- Decision owner: Session model.
- Supporting / enforcement mechanisms: Native turn/tool loop, process runner, durable event log and resume.
- Closure path: Model tool call → execution → logged result → next model request until completion.
- Why this is / is not agent-owned: The model owns task actions; the binary executes and preserves their consequences.
- Evidence: [src/core/session/turnloop.rs](https://github.com/adhikasp/kelir/blob/678662989001d8529419ef04e699bec5c821a142/src/core/session/turnloop.rs#L156-L260); [src/core/session/toolloop.rs](https://github.com/adhikasp/kelir/blob/678662989001d8529419ef04e699bec5c821a142/src/core/session/toolloop.rs#L9-L353); [README.md](https://github.com/adhikasp/kelir/blob/678662989001d8529419ef04e699bec5c821a142/README.md#L29-L61)
- Basis: Pinned source inspection.
- Confidence: High.
- Caveats: No live provider call.
- Boundary reachability: The installed binary drives these actions in normal interactive or headless operation; no developer-supplied loop.


## S2 — Coordination

- State: —
- Function: Regulate disturbances between autonomous operating units.
- Disturbance / variety regulated: Concurrent child sessions can contend for slots or workspace, but a first-party agent-owned coordination relation is not established.
- Decisive decision or feedback right: No distinct agent coordination decision identified.
- Decision owner: Not established.
- Supporting / enforcement mechanisms: Root registry caps, provider governor, shared filesystem and process groups.
- Closure path: Admission refusal and slot release enforce configured limits; no qualifying inter-S1 adjustment closure.
- Why this is / is not agent-owned: The fixed concurrency caps do not convey ownership of inter-agent coordination; task delegation is not S2.
- Evidence: [src/features/children/mod.rs](https://github.com/adhikasp/kelir/blob/678662989001d8529419ef04e699bec5c821a142/src/features/children/mod.rs#L170-L264); [docs/reference/children.md](https://github.com/adhikasp/kelir/blob/678662989001d8529419ef04e699bec5c821a142/docs/reference/children.md); [src/provider/governor.rs](https://github.com/adhikasp/kelir/blob/678662989001d8529419ef04e699bec5c821a142/src/provider/governor.rs)
- Basis: Pinned source inspection.
- Confidence: Moderate.
- Caveats: The model can be prompted to coordinate through shell; that does not supply a native coordination constructor.


### Absence scope

- Surfaces inspected: Child CLI, root registry, provider governor, background jobs and IPC.
- Plausible first-party paths checked: Concurrent slot admission, common workspace, descendant tree and steering.
- Why no material first-party path remains: No specific agent decision seam for resolving inter-unit interference beyond generic task delegation and deterministic admission.


## S3 — Inside-and-now control

- State: A(P)
- Function: Regulate current commitments and interventions across the root task's descendant sessions.
- Disturbance / variety regulated: Child work no longer useful, competing commitments, failure or completion and scarce live-child slots.
- Decisive decision or feedback right: Inspect the current descendant portfolio, allocate work by launching a child, and terminate or redirect an unwanted commitment.
- Decision owner: Base: root model agent. Parent: workspace operator with owner token and terminal commands.
- Supporting / enforcement mechanisms: Root registry, child caps, process-group termination, logs, owner IPC and boundary scheduler.
- Closure path: Root sees child task/state and outcomes; it issues start/kill commands; registry updates actual child processes and capacity, and settled results return to parent. Operator can view tree and terminate a descendant or steer root, changing subsequent execution.
- Why this is / is not agent-owned: Root model chooses which descendant work continues or is stopped; the registry merely enforces scope and liveness. The human can exercise a separately reachable supervisory mode.
- Evidence: [docs/reference/children.md](https://github.com/adhikasp/kelir/blob/678662989001d8529419ef04e699bec5c821a142/docs/reference/children.md); [src/features/children/cli.rs](https://github.com/adhikasp/kelir/blob/678662989001d8529419ef04e699bec5c821a142/src/features/children/cli.rs#L137-L218); [src/features/children/ops.rs](https://github.com/adhikasp/kelir/blob/678662989001d8529419ef04e699bec5c821a142/src/features/children/ops.rs#L14-L128); [src/features/children/feature.rs](https://github.com/adhikasp/kelir/blob/678662989001d8529419ef04e699bec5c821a142/src/features/children/feature.rs#L386-L430); [src/core/session/verbloop.rs](https://github.com/adhikasp/kelir/blob/678662989001d8529419ef04e699bec5c821a142/src/core/session/verbloop.rs#L283-L380)
- Basis: Pinned source inspection.
- Confidence: High.
- Caveats: Child caps are fixed/configured, not evidence that the agent can change them.
- Boundary reachability: Native bash can invoke kelir run --child, ls and kill with its session authority; a terminal operator invokes ls, ctl and kill with the owner's token.
- Whole-system current view: Root descendant registry and ls/status expose task, state, model, depth and live children; settlement reports return results.
- Current-control decision scope: Root-wide child commitments and selective cancellation; operator can intervene through the root token and steer the active root.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Root model | Current child portfolio needs intervention | Model shell invokes child kill/start; actual registry and process changes; settlement returned | [docs/reference/children.md](https://github.com/adhikasp/kelir/blob/678662989001d8529419ef04e699bec5c821a142/docs/reference/children.md); [src/features/children/ops.rs](https://github.com/adhikasp/kelir/blob/678662989001d8529419ef04e699bec5c821a142/src/features/children/ops.rs#L14-L128) |
| Parent (`P`) | Workspace operator | Operator observes live tree and chooses intervention | Terminal kill asks root with token; descendant process stopped, registry settled; ctl steering applied to root | [src/features/children/cli.rs](https://github.com/adhikasp/kelir/blob/678662989001d8529419ef04e699bec5c821a142/src/features/children/cli.rs#L181-L218); [src/core/session/verbloop.rs](https://github.com/adhikasp/kelir/blob/678662989001d8529419ef04e699bec5c821a142/src/core/session/verbloop.rs#L283-L380) |


## S3* — Complementary audit

- State: —
- Function: Independent challenge to ordinary operational reporting.
- Disturbance / variety regulated: Possible incorrect completion claims or inaccurate model report.
- Decisive decision or feedback right: No qualifying shipped independent audit decision path established.
- Decision owner: Not established.
- Supporting / enforcement mechanisms: Read-only observe reconstructs logged requests; generic gates can read events and deny turn end; brief copies context.
- Closure path: Observe is an inspection tool; example gate detects hedged text and lack of tool use, not independently verified evidence.
- Why this is / is not agent-owned: Fresh reviewer sessions in repository development do not establish an installed audit function. Generic shell/gate composition and copied-context side questions do not themselves establish complementary audit.
- Evidence: [src/ipc/observe.rs](https://github.com/adhikasp/kelir/blob/678662989001d8529419ef04e699bec5c821a142/src/ipc/observe.rs#L1-L53); [docs/reference/gates.md](https://github.com/adhikasp/kelir/blob/678662989001d8529419ef04e699bec5c821a142/docs/reference/gates.md); [examples/gates/verify_before_claim.py](https://github.com/adhikasp/kelir/blob/678662989001d8529419ef04e699bec5c821a142/examples/gates/verify_before_claim.py); [docs/reference/children.md](https://github.com/adhikasp/kelir/blob/678662989001d8529419ef04e699bec5c821a142/docs/reference/children.md); [README.md](https://github.com/adhikasp/kelir/blob/678662989001d8529419ef04e699bec5c821a142/README.md#L117-L123)
- Basis: Pinned source inspection.
- Confidence: Moderate.
- Caveats: External independently designed audit scripts could be composed, but generic gate events alone are not a function-specific audit constructor.


### Absence scope

- Surfaces inspected: Observe, durable log, turn_end gate and included example, brief and repo review documentation.
- Plausible first-party paths checked: Hedged-answer gate, caller-defined external checks, read-only snapshot question and development reviews.
- Why no material first-party path remains: None provides a native complementary evidence challenge and return of independent judgment; generic gate denies once and fails open.


## S4 — Outside-and-then intelligence

- State: —
- Function: Develop prospective adaptation options for organizational capability.
- Disturbance / variety regulated: Changing models, provider capabilities and workspace context.
- Decisive decision or feedback right: No qualifying prospective adaptation decision path identified.
- Decision owner: Not established.
- Supporting / enforcement mechanisms: Provider model discovery, model switching, prompt sources, skill hint and memory.
- Closure path: Metadata updates and user/model switches support current execution, not a prospective environmental decision loop.
- Why this is / is not agent-owned: Current model selection and note updates are operational; the design philosophy about future models is maintainer intent, not an installed adaptation actor.
- Evidence: [src/features/models.rs](https://github.com/adhikasp/kelir/blob/678662989001d8529419ef04e699bec5c821a142/src/features/models.rs); [src/features/sources/feature.rs](https://github.com/adhikasp/kelir/blob/678662989001d8529419ef04e699bec5c821a142/src/features/sources/feature.rs); [src/features/memory.rs](https://github.com/adhikasp/kelir/blob/678662989001d8529419ef04e699bec5c821a142/src/features/memory.rs); [src/features/gates/builtin/hint.rs](https://github.com/adhikasp/kelir/blob/678662989001d8529419ef04e699bec5c821a142/src/features/gates/builtin/hint.rs); [src/core/session/verbloop.rs](https://github.com/adhikasp/kelir/blob/678662989001d8529419ef04e699bec5c821a142/src/core/session/verbloop.rs#L322-L380)
- Basis: Pinned source inspection.
- Confidence: Moderate.
- Caveats: Configurable agents may undertake research tasks.


### Absence scope

- Surfaces inspected: Provider metadata fetch, model verbs, source watcher, memory and hint gate.
- Plausible first-party paths checked: Model discovery and runtime swap, context-source updates, agent notes.
- Why no material first-party path remains: No native future-oriented environment model generating options and returning them into system capability decisions.


## S5 — Policy and identity

- State: —
- Function: Resolve ultimate policy/identity issues.
- Disturbance / variety regulated: User-selected operating instructions, trusted projects and gate definitions.
- Decisive decision or feedback right: No qualifying runtime ultimate-policy closure identified.
- Decision owner: Not established.
- Supporting / enforcement mechanisms: Configuration, prompt files, project trust and user-defined gates.
- Closure path: Static/trusted configuration constrains later execution; no system-level identity dispute resolution mechanism.
- Why this is / is not agent-owned: Owner authority over local settings or current steering does not establish a policy-level issue and returned resolution.
- Evidence: [README.md](https://github.com/adhikasp/kelir/blob/678662989001d8529419ef04e699bec5c821a142/README.md#L29-L46); [docs/reference/gates.md](https://github.com/adhikasp/kelir/blob/678662989001d8529419ef04e699bec5c821a142/docs/reference/gates.md); [src/config/resolve.rs](https://github.com/adhikasp/kelir/blob/678662989001d8529419ef04e699bec5c821a142/src/config/resolve.rs); [src/sys/trust.rs](https://github.com/adhikasp/kelir/blob/678662989001d8529419ef04e699bec5c821a142/src/sys/trust.rs)
- Basis: Pinned source inspection.
- Confidence: Moderate.
- Caveats: User can author arbitrary scripts and prompts; no inferred constitutional function.


### Absence scope

- Surfaces inspected: Configuration resolution, project trust, source watcher and gate declaration.
- Plausible first-party paths checked: Prompt replacement, gate trust/allow/deny, operator control.
- Why no material first-party path remains: These support task boundaries or preconfigured rules, not an organizational identity/ultimate-policy decision conversation.


## Distributed OSS parent arrangement

The local workspace owner can supervise current root-tree operations. Repository governance and milestone reviews are excluded.

## Self-hosted and non-human modes

Local binary with external provider or local endpoint; headless, TUI and channel modes preserve the same session architecture.

## Recursion

Child sessions have independent logs and bounded descendant rights. No separate full viable organization is implied.

## Variety and escalation

Tool outcomes, child settlements and cap refusal return to model context; authorized root/owner interventions change running commitments. Gates are optional and fail open.

## Evidence gaps

Static source inspection only. No provider execution, independent secondary semantic audit or custom gate behavior tested.

