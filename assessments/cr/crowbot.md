---
harness_id: crowbot
project_name: crowbot
repository: https://github.com/emlinhax/crowbot-cli
review_ref: 1a47b44cfa4c007dfe21fb1e5af2613f59835f7b
reviewed_at: 2026-11-30
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: C
autonomy_s3: P
autonomy_s3_star: C
autonomy_s4: —
autonomy_s5: —
---

# crowbot

## Review boundary

- System in focus: One installed crowbot coding workspace, including child runs and packaged terminal modes.
- Purpose and identity: Perform project coding tasks through a Rust terminal harness with a provider-backed model and resumable tool transcripts.
- Relevant environment: A local project and terminal, the model backend, the operator, workspace commands and a signed release distribution.
- Standard-distribution boundary: Rust CLI and TUI, headless runs, bundled agent kinds and tools, typed session records, permissions, verification and updater.
- Credited operating / distribution surfaces: Root and child agent loop, shared workspace file guards, plan handoff, trusted verify setting, release updater and session store.
- Adjacent first-party surfaces excluded from ownership: Provider internals, benchmark and battery harness, repository CI and maintainer decisions.
- First-party operating / deployment modes considered: Interactive manual, plan and automatic operation, unattended execution, general/explore children, optional verifier and stock updater.
- Recursion level: One installed workspace with root and delegated operational runs.
- Reviewed revision: 1a47b44cfa4c007dfe21fb1e5af2613f59835f7b
- Observation date: 2026-11-30
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The Rust CLI selects the frontend and starts the shared agent loop. The model can dispatch tooling and launch independent child conversations. Tool batches return structured results to the transcript. Shared state carries operator mode, child cancellation and path locking across the root and descendants. A trusted project check can reopen completion, while the release updater handles the installed binary separately.

[src/cli.rs](https://github.com/emlinhax/crowbot-cli/blob/1a47b44cfa4c007dfe21fb1e5af2613f59835f7b/src/cli.rs#L96-L177) · [src/agent/run.rs](https://github.com/emlinhax/crowbot-cli/blob/1a47b44cfa4c007dfe21fb1e5af2613f59835f7b/src/agent/run.rs#L24-L85) · [src/agent/run.rs](https://github.com/emlinhax/crowbot-cli/blob/1a47b44cfa4c007dfe21fb1e5af2613f59835f7b/src/agent/run.rs#L144-L232) · [src/agent/child.rs](https://github.com/emlinhax/crowbot-cli/blob/1a47b44cfa4c007dfe21fb1e5af2613f59835f7b/src/agent/child.rs#L26-L106) · [src/live/state.rs](https://github.com/emlinhax/crowbot-cli/blob/1a47b44cfa4c007dfe21fb1e5af2613f59835f7b/src/live/state.rs#L25-L108)

## Operational model

The root session delivers the overall workspace task. General child sessions can deliver bounded implementation subtasks and explore children return read-only investigations. The model decides actions for each run. The workspace operator can approve or revise the current whole plan and change the operating mode.

## S1 — Operations

- State: A
- Function: Produce coding and investigation outcomes in the supported workspace.
- Disturbance / variety regulated: Uncertain file state, failing commands, incomplete plans and child returns.
- Decisive decision or feedback right: Select tools and child task calls, act on observations, and decide whether operational work is ready to return.
- Decision owner: The model executing inside crowbot's root and supported child agent runs.
- Supporting / enforcement mechanisms: Provider adapter, contextual prompt, run registry, structured tool results, permission gates and persistent transcript.
- Closure path: Tool and child results enter the transcript and drive the next model request. Completion returns to the frontend or calling agent.
- Boundary reachability: The shipped CLI starts the same native run machinery for interactive and unattended modes. The task tool runs a registered first-party child kind.
- Why this is / is not agent-owned: Agent replies contain the tool, delegation and finish choices. The Rust runtime carries them out within configured constraints.
- Evidence: [src/cli.rs](https://github.com/emlinhax/crowbot-cli/blob/1a47b44cfa4c007dfe21fb1e5af2613f59835f7b/src/cli.rs#L96-L177) · [src/agent/run.rs](https://github.com/emlinhax/crowbot-cli/blob/1a47b44cfa4c007dfe21fb1e5af2613f59835f7b/src/agent/run.rs#L95-L196) · [src/agent/batch.rs](https://github.com/emlinhax/crowbot-cli/blob/1a47b44cfa4c007dfe21fb1e5af2613f59835f7b/src/agent/batch.rs#L137-L181) · [src/tools/task.rs](https://github.com/emlinhax/crowbot-cli/blob/1a47b44cfa4c007dfe21fb1e5af2613f59835f7b/src/tools/task.rs#L73-L95) · [src/agent/child.rs](https://github.com/emlinhax/crowbot-cli/blob/1a47b44cfa4c007dfe21fb1e5af2613f59835f7b/src/agent/child.rs#L49-L104)
- Basis: structural
- Confidence: high
- Caveats: Source inspection at the pinned revision.

## S2 — Coordination

- State: C
- Function: Contain competing writes across concurrently operating root and general child runs sharing one project.
- Disturbance / variety regulated: A writer can prepare an edit against a file version that another independently running agent changes first.
- Decisive decision or feedback right: The shared mutation path provides a per-path contention outcome and stale-read refusal. Higher-level conflict disposition requires additional composition.
- Decision owner: The runtime enforces file ownership and freshness. A constructor would compose the actor and rule for resolving the returned cross-worker conflict.
- Supporting / enforcement mechanisms: Per-path asynchronous lock, per-conversation read evidence and split handling of child task results.
- Closure path: A stale edit is held back at the write boundary. The error returns as a tool result to the affected model conversation before its next action.
- Boundary reachability: The native task tool creates a child sharing the operational file guards, and the write tool validates freshness under a shared lock.
- Why this is / is not agent-owned: The supplied inter-run conflict path is specific and reachable. The actual write winner follows lock acquisition and freshness checks. No agent receives responsibility for choosing a cross-worker resolution.
- Evidence: [src/agent/batch.rs](https://github.com/emlinhax/crowbot-cli/blob/1a47b44cfa4c007dfe21fb1e5af2613f59835f7b/src/agent/batch.rs#L137-L181) · [src/agent/child.rs](https://github.com/emlinhax/crowbot-cli/blob/1a47b44cfa4c007dfe21fb1e5af2613f59835f7b/src/agent/child.rs#L49-L63) · [src/live/state.rs](https://github.com/emlinhax/crowbot-cli/blob/1a47b44cfa4c007dfe21fb1e5af2613f59835f7b/src/live/state.rs#L68-L84) · [src/live/files.rs](https://github.com/emlinhax/crowbot-cli/blob/1a47b44cfa4c007dfe21fb1e5af2613f59835f7b/src/live/files.rs#L23-L82) · [src/tools/write.rs](https://github.com/emlinhax/crowbot-cli/blob/1a47b44cfa4c007dfe21fb1e5af2613f59835f7b/src/tools/write.rs#L41-L83) · [src/agent/run.rs](https://github.com/emlinhax/crowbot-cli/blob/1a47b44cfa4c007dfe21fb1e5af2613f59835f7b/src/agent/run.rs#L158-L175)
- Basis: structural
- Confidence: moderate
- Caveats: Source inspection at the pinned revision.
- Distinct S1 units: Root coding run and separately executing general child runs with their own task and transcript.
- Inter-S1 disturbance: Two runs can target the same workspace file. One writer can invalidate the other run's previously read baseline.
- Attenuating coordination relation: File claims share locks across runs but each run validates its own read timestamp. A stale write is refused.
- Feedback into subsequent S1 behaviour: The refusal returns to the affected run's tool transcript before the next decision.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The guard explicitly arbitrates an interfering write to the same path across separately operating conversations and exposes its result.

## S3 — Inside-and-now control

- State: P
- Function: Control a whole coding commitment at the transition from plan to implementation.
- Disturbance / variety regulated: The proposed scope or operating permissions may be unsuitable for the current workspace.
- Decisive decision or feedback right: Choose whether to keep planning, revise the plan, or commit the workspace to MANUAL or AUTO implementation.
- Decision owner: The interactive workspace operator.
- Supporting / enforcement mechanisms: Shared session mode, plan file, plan-exit confirmation and request/response routing.
- Closure path: The mode changes for subsequent operations. The tool returns the selection, edited plan or requested changes to the model.
- Boundary reachability: PLAN mode and plan_exit are packaged, with an interactive prompt that routes the operator's decision to shared state.
- Why this is / is not agent-owned: The model drafts and submits a plan. The human authorizes the whole commitment and operating mode.
- Evidence: [src/tools/plan_exit.rs](https://github.com/emlinhax/crowbot-cli/blob/1a47b44cfa4c007dfe21fb1e5af2613f59835f7b/src/tools/plan_exit.rs#L58-L113) · [data/tools/plan_exit.toml](https://github.com/emlinhax/crowbot-cli/blob/1a47b44cfa4c007dfe21fb1e5af2613f59835f7b/data/tools/plan_exit.toml#L3-L22) · [src/live/state.rs](https://github.com/emlinhax/crowbot-cli/blob/1a47b44cfa4c007dfe21fb1e5af2613f59835f7b/src/live/state.rs#L95-L110) · [src/agent/run.rs](https://github.com/emlinhax/crowbot-cli/blob/1a47b44cfa4c007dfe21fb1e5af2613f59835f7b/src/agent/run.rs#L197-L214)
- Basis: structural
- Confidence: moderate
- Caveats: Source inspection at the pinned revision.
- Whole-system current view: The plan artifact represents the current root workspace work and the UI provides its live tool and child progress.
- Current-control decision scope: Authorize, constrain, revise or defer the current workspace commitment as a whole.

## S3* — Complementary audit

- State: C
- Function: Check a root run's proposed completion with a direct workspace examination through an independently configured evaluator command.
- Disturbance / variety regulated: A model may finish changed work while a project-level condition is unsatisfied.
- Decisive decision or feedback right: The verify-specific hook ties independently defined check failure to reopening the proposed completion. The operator supplies the actual evaluator and criteria.
- Decision owner: The evaluator's judgment is supplied by the trusted constructor configuration. The runtime gates completion and the root coding agent reacts to findings.
- Supporting / enforcement mechanisms: Changed-work marker, project-scoped command execution, captured output, attempt limits and branch back to the agent loop.
- Closure path: Before termination, a failing check injects the captured evidence into the transcript and causes another top-level turn.
- Boundary reachability: The stock top-level finish and empty-reply paths converge on the configured verification hook.
- Why this is / is not agent-owned: A separately composed command may audit the workspace directly. The default product supplies a gate and feedback path, with no shipped autonomous audit judgment.
- Evidence: [src/agent/run.rs](https://github.com/emlinhax/crowbot-cli/blob/1a47b44cfa4c007dfe21fb1e5af2613f59835f7b/src/agent/run.rs#L196-L232) · [src/agent/verify.rs](https://github.com/emlinhax/crowbot-cli/blob/1a47b44cfa4c007dfe21fb1e5af2613f59835f7b/src/agent/verify.rs#L23-L76) · [src/config/settings.rs](https://github.com/emlinhax/crowbot-cli/blob/1a47b44cfa4c007dfe21fb1e5af2613f59835f7b/src/config/settings.rs#L29-L40)
- Basis: structural
- Confidence: moderate
- Caveats: Unset by default. Credit applies to the supplied completion-audit constructor, subject to the operator supplying an independent evaluator. Ordinary in-turn tests are outside this claim.
- Claim being audited: The changed-work root run proposes to finish as operationally complete.
- Ordinary reporting path: The root model's finish or text reply and its normal tool transcript.
- Complementary access path: The trusted separately configured check runs against the project working directory and captures its own evidence.
- Independence boundary: The coding model does not select the verifier via the normal run path. Actual evaluator independence depends on the trusted command the operator supplies.
- Who acts on findings: The native completion gate withholds terminal success and returns the evidence to the root coding run for correction.

## S4 — Outside-and-then intelligence

- State: —
- Function: No agentic or parent-judged outside-and-then adaptation loop is established.
- Disturbance / variety regulated: External releases and provider conditions can require future capability changes.
- Decisive decision or feedback right: No function-specific decisive path was established.
- Decision owner: No evidenced decision owner at this boundary.
- Supporting / enforcement mechanisms: Signed binary updater, startup check, operator update command and configuration-driven model presets.
- Closure path: The updater installs the published artifact automatically or when invoked. The reviewed modes do not present an informed adaptation choice to a deciding operator before application or let an agent evaluate alternatives. Model presets select configured inference resources for a request.
- Boundary reachability: The cited code is part of the assessed source distribution.
- Why this is / is not agent-owned: The updater installs the published artifact automatically or when invoked. The reviewed modes do not present an informed adaptation choice to a deciding operator before application or let an agent evaluate alternatives. Model presets select configured inference resources for a request.
- Evidence: [src/release/update.rs](https://github.com/emlinhax/crowbot-cli/blob/1a47b44cfa4c007dfe21fb1e5af2613f59835f7b/src/release/update.rs#L117-L161) · [src/release/update.rs](https://github.com/emlinhax/crowbot-cli/blob/1a47b44cfa4c007dfe21fb1e5af2613f59835f7b/src/release/update.rs#L178-L239) · [src/commands/update.rs](https://github.com/emlinhax/crowbot-cli/blob/1a47b44cfa4c007dfe21fb1e5af2613f59835f7b/src/commands/update.rs#L10-L33) · [src/models/preset.rs](https://github.com/emlinhax/crowbot-cli/blob/1a47b44cfa4c007dfe21fb1e5af2613f59835f7b/src/models/preset.rs#L290-L311)
- Basis: structural
- Confidence: moderate
- Caveats: Source inspection at the pinned revision.

### Absence scope

- Surfaces inspected: Release lookup and replacement, operator update command, preset rules and run context.
- Plausible first-party paths checked: Prospective capability judgment driven by external evidence, including an operator decision returned after examining alternatives.
- Why no material first-party path remains: The updater installs the published artifact automatically or when invoked. The reviewed modes do not present an informed adaptation choice to a deciding operator before application or let an agent evaluate alternatives. Model presets select configured inference resources for a request.

## S5 — Policy and identity

- State: —
- Function: No identity or ultimate-policy escalation path is supplied in the workspace.
- Disturbance / variety regulated: A task or tool request may violate workspace-level constraints.
- Decisive decision or feedback right: No function-specific decisive path was established.
- Decision owner: No evidenced decision owner at this boundary.
- Supporting / enforcement mechanisms: Fixed agent kinds, trusted settings, project rules and operator-controlled modes.
- Closure path: Modes implement permissions for current workspace work. The reviewed paths cannot adjudicate a purpose-level conflict and return a new identity mandate.
- Boundary reachability: The cited code is part of the assessed source distribution.
- Why this is / is not agent-owned: Modes implement permissions for current workspace work. The reviewed paths cannot adjudicate a purpose-level conflict and return a new identity mandate.
- Evidence: [src/agent/kinds.rs](https://github.com/emlinhax/crowbot-cli/blob/1a47b44cfa4c007dfe21fb1e5af2613f59835f7b/src/agent/kinds.rs#L29-L67) · [src/mode.rs](https://github.com/emlinhax/crowbot-cli/blob/1a47b44cfa4c007dfe21fb1e5af2613f59835f7b/src/mode.rs#L31-L54) · [src/tools/plan_exit.rs](https://github.com/emlinhax/crowbot-cli/blob/1a47b44cfa4c007dfe21fb1e5af2613f59835f7b/src/tools/plan_exit.rs#L83-L112) · [src/live/state.rs](https://github.com/emlinhax/crowbot-cli/blob/1a47b44cfa4c007dfe21fb1e5af2613f59835f7b/src/live/state.rs#L95-L110)
- Basis: structural
- Confidence: moderate
- Caveats: Source inspection at the pinned revision.

### Absence scope

- Surfaces inspected: Agent kind registry, mode verdicts, shared mode and plan approval.
- Plausible first-party paths checked: Resolution of an exceptional identity or ultimate-policy matter through a legitimate owner with operational return.
- Why no material first-party path remains: Modes implement permissions for current workspace work. The reviewed paths cannot adjudicate a purpose-level conflict and return a new identity mandate.

## Distributed OSS parent arrangement

The local operator owns the active coding commitment and the trusted verifier setting. Upstream releases and project-maintainer decisions belong to adjacent arrangements.

## Self-hosted and non-human modes

Terminal and unattended frontends use the packaged runtime with the configured backend. The documented interactive plan path supplies S3 parent ownership, and configured completion verification supplies a separate constructor path.

## Recursion

Child runs have their own prompts, tool sets and transcripts. They inherit parent cancellation and shared workspace controls. No child metasystem is inferred from nesting.

## Variety and escalation

Independent tool transcripts and child kinds expand local inquiry. Permission checks, cancellation, file contention guards, completion checks and diagnostic events constrain the work.

## Evidence gaps

Source-only evidence. No provider, installer or live parallel file collision was run. The actual independence of a configured verifier depends on the operator-supplied command.
