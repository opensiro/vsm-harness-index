---
harness_id: gauss
project_name: Gauss
repository: https://github.com/michael-berardi/gauss
review_ref: 94d8883d18a0cf1e81e76b721651bae82e8ed302
reviewed_at: 2026-12-20
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: A
autonomy_s3: A
autonomy_s3_star: —
autonomy_s4: P
autonomy_s5: —
---

# Gauss

## Review boundary

- System in focus: One Gauss coding-agent session and its optionally activated native USAP worker group.
- Purpose and identity: Transform coding/workspace requests into verified changes or answers using provider-neutral agent decisions and shell tools.
- Relevant environment: Operator, workspace, shell processes, model provider, concurrent worker scopes and published runtime releases.
- Standard-distribution boundary: Installed Node ESM CLI/SDK and Clack native CLI; default interactive path with lazy tools; external model inference and host-specific integrations not independently credited.
- Credited operating / distribution surfaces: GaussAgent, native agent/tools, interactive lazy worker tools, USAP scopes and hub, session/meter, finish guard and supported CLI release updater.
- Adjacent first-party surfaces excluded from ownership: Repository contributor/CI, benchmark/evaluation scripts and test harnesses; external Carl and provider implementations.
- First-party operating / deployment modes considered: Interactive Node fallback and native CLI, headless print and embeddable SDK modes; USAP claims use documented interactive mode rather than arbitrary host hooks.
- Recursion level: Session and subordinate operational worker group; updater assessed for installed session capability.
- Reviewed revision: 94d8883d18a0cf1e81e76b721651bae82e8ed302
- Observation date: 2026-12-20
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The package exposes a CLI and GaussAgent SDK, while native Clack ports the agent and USAP execution. Agent.runTurn persists assistant tool calls, drives shell/custom tools, feeds tool results into later inference and handles interruptions. Interactive setup installs lazy todo and native USAP tools; it creates worker agents with separate task briefs, caps and provider settings. Hub status/wait/cancel returns group state. Update checking/selection and verified install are explicit supported operator surfaces. [package.json](https://github.com/michael-berardi/gauss/blob/94d8883d18a0cf1e81e76b721651bae82e8ed302/package.json); [src/agent.js](https://github.com/michael-berardi/gauss/blob/94d8883d18a0cf1e81e76b721651bae82e8ed302/src/agent.js); [src/interactive.js](https://github.com/michael-berardi/gauss/blob/94d8883d18a0cf1e81e76b721651bae82e8ed302/src/interactive.js); [src/lazy-tools.js](https://github.com/michael-berardi/gauss/blob/94d8883d18a0cf1e81e76b721651bae82e8ed302/src/lazy-tools.js); [src/usap.js](https://github.com/michael-berardi/gauss/blob/94d8883d18a0cf1e81e76b721651bae82e8ed302/src/usap.js); [clack/src/agent.cl](https://github.com/michael-berardi/gauss/blob/94d8883d18a0cf1e81e76b721651bae82e8ed302/clack/src/agent.cl); [clack/src/usap.cl](https://github.com/michael-berardi/gauss/blob/94d8883d18a0cf1e81e76b721651bae82e8ed302/clack/src/usap.cl); [docs/updates.md](https://github.com/michael-berardi/gauss/blob/94d8883d18a0cf1e81e76b721651bae82e8ed302/docs/updates.md)

## Operational model

One model-directed task loop plus optional autonomous worker cells produces coding/research results. Main agent retains integration, dispatches workers with scoped ownership, reads worker summaries and can intervene in current execution. Runtime carries feedback and limits; human supplies goals and controls installing future releases.

## S1 — Operations

- State: A
- Function: Model-directed workspace action and feedback in an autonomous coding session.
- Disturbance / variety regulated: Changing workspace content, tool outcomes, errors and incomplete work.
- Decisive decision or feedback right: Choose next shell/tool action or terminate with answer based on observations.
- Decision owner: Model instantiated by GaussAgent; same native loop available through Clack.
- Supporting / enforcement mechanisms: Provider adapter, tool executor, transcript, parallel pool, finish guard, compaction.
- Closure path: Assistant tool-use blocks invoke registered tools; returned results are appended to transcript and consumed in later model step; final response ends the turn.
- Boundary reachability: CLI and SDK ship GaussAgent; native agent module is the shipped alternate runtime.
- Why this is / is not agent-owned: Without model judgment the executor cannot choose task-specific commands or synthesize the response.
- Evidence: [src/agent.js](https://github.com/michael-berardi/gauss/blob/94d8883d18a0cf1e81e76b721651bae82e8ed302/src/agent.js); [src/tool-bash.js](https://github.com/michael-berardi/gauss/blob/94d8883d18a0cf1e81e76b721651bae82e8ed302/src/tool-bash.js); [src/interactive.js](https://github.com/michael-berardi/gauss/blob/94d8883d18a0cf1e81e76b721651bae82e8ed302/src/interactive.js); [clack/src/agent.cl](https://github.com/michael-berardi/gauss/blob/94d8883d18a0cf1e81e76b721651bae82e8ed302/clack/src/agent.cl); [package.json](https://github.com/michael-berardi/gauss/blob/94d8883d18a0cf1e81e76b721651bae82e8ed302/package.json)
- Basis: structural
- Confidence: high
- Caveats: Static source witness; no live provider execution.

## S2 — Coordination

- State: A
- Function: Session-level dampening of competing worker edits to a shared workspace.
- Disturbance / variety regulated: Concurrent writers may overlap file ownership and overwrite work.
- Decisive decision or feedback right: Parent model chooses disjoint ownedPaths and read-only versus editor scope for each worker before concurrent dispatch.
- Decision owner: Main session model through native USAP dispatch schema; workers absorb local task variety.
- Supporting / enforcement mechanisms: Task input normalization, buildWorkerBrief prompts, bounded worker pool and status/result reporting; ownership constraints are advisory, not a filesystem sandbox.
- Closure path: Selected scopes enter each worker's brief before its independent run. Workers act on that brief and report actual edits/results to the parent; parent retains final integration and can re-dispatch scoped jobs.
- Boundary reachability: Interactive CLI installs lazy USAP toolset and worker factory, enabling dispatch/hub directly in a later model turn.
- Why this is / is not agent-owned: Removing the model leaves the runtime able to queue but unable to choose which workspace paths the distinct jobs must own.
- Distinct S1 units: Two or more independent headless worker agents with workspace tasks; main session retains integration.
- Inter-S1 disturbance: Parallel writers of overlapping source files, explicitly addressed by disjoint ownedPaths.
- Attenuating coordination relation: Agent-selected mutually distinct owned edit scopes; workers without scope are read-only by instruction.
- Feedback into subsequent S1 behaviour: Worker brief changes which paths each worker may edit; returned worker results inform subsequent dispatch/integration.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: Explicit collision-oriented scope separation, not the mere existence of parallel dispatch or a hub.
- Evidence: [README.md](https://github.com/michael-berardi/gauss/blob/94d8883d18a0cf1e81e76b721651bae82e8ed302/README.md); [src/usap.js](https://github.com/michael-berardi/gauss/blob/94d8883d18a0cf1e81e76b721651bae82e8ed302/src/usap.js); [src/lazy-tools.js](https://github.com/michael-berardi/gauss/blob/94d8883d18a0cf1e81e76b721651bae82e8ed302/src/lazy-tools.js); [src/interactive.js](https://github.com/michael-berardi/gauss/blob/94d8883d18a0cf1e81e76b721651bae82e8ed302/src/interactive.js); [clack/src/usap.cl](https://github.com/michael-berardi/gauss/blob/94d8883d18a0cf1e81e76b721651bae82e8ed302/clack/src/usap.cl)
- Basis: structural
- Confidence: medium
- Caveats: Prompt-level coordination can be violated; no claim of enforced disjointness or measured conflict reduction.

## S3 — Inside-and-now control

- State: A
- Function: Current resource and commitment regulation over the active session’s worker group.
- Disturbance / variety regulated: Worker runs may stall, exhaust effort, fail, or compete for limited execution capacity.
- Decisive decision or feedback right: Choose worker turn/parallelism budgets and intervention (wait, cancel or subsequently re-dispatch) after observing group state.
- Decision owner: Parent session model invoking native dispatch and hub tools.
- Supporting / enforcement mechanisms: USAP_MAX_CONCURRENCY, worker turn caps, status summaries, abort controller and pool draining.
- Closure path: Hub lists queued/running/failed/done cells with tool/turn telemetry; model may cancel a selected run, which aborts workers and produces a refreshed status; new assignments can use different resource settings.
- Boundary reachability: Native interactive lazy toolset exposes usap_subagents and usap_hub to the main model.
- Why this is / is not agent-owned: Deterministic limit enforcement alone cannot decide revised budgets or which entire group to cancel on behalf of the task.
- Whole-system current view: Hub list, run summaries and worker detail for the session's whole active worker group.
- Current-control decision scope: Whole-group current commitments and parallelism, model/turn/allowBash allocation and selective cancellation; not just assignment routing.
- Evidence: [src/usap.js](https://github.com/michael-berardi/gauss/blob/94d8883d18a0cf1e81e76b721651bae82e8ed302/src/usap.js); [src/lazy-tools.js](https://github.com/michael-berardi/gauss/blob/94d8883d18a0cf1e81e76b721651bae82e8ed302/src/lazy-tools.js); [src/interactive.js](https://github.com/michael-berardi/gauss/blob/94d8883d18a0cf1e81e76b721651bae82e8ed302/src/interactive.js); [src/agent.js](https://github.com/michael-berardi/gauss/blob/94d8883d18a0cf1e81e76b721651bae82e8ed302/src/agent.js); [clack/src/usap.cl](https://github.com/michael-berardi/gauss/blob/94d8883d18a0cf1e81e76b721651bae82e8ed302/clack/src/usap.cl)
- Basis: structural
- Confidence: medium
- Caveats: Static reachable decision interface, not evidence that every run performs S3; operator stop/steering alone is not separately established parent S3.

## S3* — Complementary audit

- State: —
- Function: No material complementary independent audit path established in the supported session.
- Disturbance / variety regulated: Worker or main loop may overstate verification or completion.
- Decisive decision or feedback right: Challenge the ordinary reports against distinct independent operational reality and return findings to control.
- Decision owner: No shipped audit-specific owner; parent can request generic read-only work.
- Supporting / enforcement mechanisms: Finish guard uses own completion text/todos; shell and generic workers can verify files, telemetry reports normal run state.
- Closure path: Finish guard re-prompts on unfinished items; it does not corroborate claims independently. Generic worker brief lacks a distinct audit mandate.
- Why this is / is not agent-owned: No audit-specific relationship follows from routine tests, host hooks or possible review tasks.
- Evidence: [src/finish-guard.js](https://github.com/michael-berardi/gauss/blob/94d8883d18a0cf1e81e76b721651bae82e8ed302/src/finish-guard.js); [src/agent.js](https://github.com/michael-berardi/gauss/blob/94d8883d18a0cf1e81e76b721651bae82e8ed302/src/agent.js); [src/usap.js](https://github.com/michael-berardi/gauss/blob/94d8883d18a0cf1e81e76b721651bae82e8ed302/src/usap.js); [src/lazy-tools.js](https://github.com/michael-berardi/gauss/blob/94d8883d18a0cf1e81e76b721651bae82e8ed302/src/lazy-tools.js); [test/finish-guard.test.mjs](https://github.com/michael-berardi/gauss/blob/94d8883d18a0cf1e81e76b721651bae82e8ed302/test/finish-guard.test.mjs)
- Basis: structural
- Confidence: high
- Caveats: Static source witness; no live provider execution.

### Absence scope

- Surfaces inspected: src/finish-guard.js, src/agent.js, src/usap.js, src/lazy-tools.js, test/finish-guard.test.mjs
- Plausible first-party paths checked: Read-only USAP workers, task summary verification, native finish guard and host hooks.
- Why no material first-party path remains: Generic read-only delegation and same-path finish checks do not expose claim-relative independent audit decision/feedback.

## S4 — Outside-and-then intelligence

- State: P
- Function: Operator-mediated prospective adaptation of the installed harness to external releases.
- Disturbance / variety regulated: Stable upstream releases introduce changed capabilities or fixes; a running installed version can become obsolete.
- Decisive decision or feedback right: Decide adopt, skip, defer or revert a specific externally sensed stable release.
- Decision owner: Legitimate local installer/operator; optional automatic updater enforces a preselected policy rather than agent discretion.
- Supporting / enforcement mechanisms: Version check, cached release notes, TUI update choice, checksum validation, activation and rollback.
- Closure path: External release check returns version/notes; /update offers update/skip/remind; installing switches launcher to verified new release for future sessions; rollback restores previous capability.
- Boundary reachability: Documented installed CLI interactive update and rollback mode; source checkout or unknown layouts excluded from direct install.
- Why this is / is not agent-owned: No model owns release adoption judgment; background updater follows configured rule.
- External distinction: Published stable release/version and release notes from the upstream GitHub endpoint.
- Future / prospective distinction: Available future session version contrasted with current installed version and rollback option.
- Adaptation option generated: Adopt the new release, skip/defer or return to previous version.
- Path back into current capability / S3: Verified installer activates new launcher for subsequent sessions while existing sessions keep their version.
- Evidence: [docs/updates.md](https://github.com/michael-berardi/gauss/blob/94d8883d18a0cf1e81e76b721651bae82e8ed302/docs/updates.md); [src/updates.js](https://github.com/michael-berardi/gauss/blob/94d8883d18a0cf1e81e76b721651bae82e8ed302/src/updates.js); [src/update-install.js](https://github.com/michael-berardi/gauss/blob/94d8883d18a0cf1e81e76b721651bae82e8ed302/src/update-install.js); [src/interactive.js](https://github.com/michael-berardi/gauss/blob/94d8883d18a0cf1e81e76b721651bae82e8ed302/src/interactive.js); [clack/src/update.cl](https://github.com/michael-berardi/gauss/blob/94d8883d18a0cf1e81e76b721651bae82e8ed302/clack/src/update.cl)
- Basis: structural
- Confidence: medium
- Caveats: Restricted to supported installed release-adoption loop; no claim of strategic research or agent-owned adaptation.

## S5 — Policy and identity

- State: —
- Function: No established identity/ultimate-policy adjudication loop within session boundary.
- Disturbance / variety regulated: Potential tension between user task intent, tool restrictions and runtime adaptation.
- Decisive decision or feedback right: Resolve ultimate system policy or purpose via authoritative returned decision.
- Decision owner: Static prompt/config and local operator task inputs; no explicit identity-level authority loop.
- Supporting / enforcement mechanisms: Prompt construction, host hooks, finish guard, tool grants and update settings.
- Closure path: Operator can set task and controls; no specific identity/policy dispute and binding return is shown.
- Why this is / is not agent-owned: Routine scope, permission and update choices do not establish S5.
- Evidence: [src/prompt.js](https://github.com/michael-berardi/gauss/blob/94d8883d18a0cf1e81e76b721651bae82e8ed302/src/prompt.js); [src/config.js](https://github.com/michael-berardi/gauss/blob/94d8883d18a0cf1e81e76b721651bae82e8ed302/src/config.js); [src/agent.js](https://github.com/michael-berardi/gauss/blob/94d8883d18a0cf1e81e76b721651bae82e8ed302/src/agent.js); [src/interactive.js](https://github.com/michael-berardi/gauss/blob/94d8883d18a0cf1e81e76b721651bae82e8ed302/src/interactive.js); [docs/updates.md](https://github.com/michael-berardi/gauss/blob/94d8883d18a0cf1e81e76b721651bae82e8ed302/docs/updates.md)
- Basis: structural
- Confidence: high
- Caveats: Static source witness; no live provider execution.

### Absence scope

- Surfaces inspected: src/prompt.js, src/config.js, src/agent.js, src/interactive.js, docs/updates.md
- Plausible first-party paths checked: System prompt, runtime steering/configuration, tool hooks, update policy and stop controls.
- Why no material first-party path remains: The supplied controls govern tasks or technical operation rather than closing an identity/ultimate-policy question.

## Distributed OSS parent arrangement

Maintainer governance, external model services and distribution development are outside the installed-session boundary.

## Self-hosted and non-human modes

Interactive Node fallback wires the native worker and hub path; bare SDK hooks require host composition and do not inherit all interactive modes. Operator release adoption distinguished from fixed automatic update policy.

## Recursion

Worker nesting and task delegation alone do not establish recursively complete viable systems.

## Variety and escalation

Shell outcomes, retries, scoped briefs, worker caps, hub telemetry and stop paths regulate operational variety; finish guard is ordinary feedback, not complementary audit.

## Evidence gaps

Pinned static source review (Node/native alternate surfaces and installed updater). No provider calls, live concurrency experiment, independent semantic review, or actual release installation. Prompt-level scope evidence does not establish hard path isolation; S2/S3/P adoption evidence is structural.
