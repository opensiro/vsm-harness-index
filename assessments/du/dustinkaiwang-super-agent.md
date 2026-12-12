---
harness_id: dustinkaiwang-super-agent
project_name: Super Agent
repository: https://github.com/DustinKaiWang/super-agent
review_ref: ce2f9d7d6fe8ed5dcc967f3cc3bce35f2fbe4d3c
reviewed_at: 2026-12-12
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: A
autonomy_s3: A(P)
autonomy_s3_star: A
autonomy_s4: —
autonomy_s5: P
---

# Super Agent

## Review boundary

- System in focus: One configured Super Agent coding project with a local MCP-enabled Commander, model-backed Operators and the web console.
- Purpose and identity: Deliver coding work through distributed model workers, current-project control and policy-bounded Git integration.
- Relevant environment: A repository, project owner, configured model adapters, local or remote compute nodes and a designated working branch.
- Standard-distribution boundary: Control-plane server and SQLite, console, Commander MCP tools, bundled adapter and node-runner, Git worktrees and native session return.
- Credited operating / distribution surfaces: Local Claude Code SDK Commander with appended native prompt and MCP bridge, configured local or remote Operators, live project/operator views and owner policy control.
- Adjacent first-party surfaces excluded from ownership: Demo media, contributor/release CI, provider internals and independent downstream remote Git rules.
- First-party operating / deployment modes considered: Configured local SDK Commander with native worktree Operators; remote workers through the node bridge; human-directed manual Operator insertion, cancellation and project protection settings.
- Recursion level: One Super Agent project and its active Operator cohort. Provider and node services support the work without becoming separate project-level authorities.
- Reviewed revision: ce2f9d7d6fe8ed5dcc967f3cc3bce35f2fbe4d3c
- Observation date: 2026-12-12
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The Commander receives a project prompt and MCP server binding in the supported local SDK path. It reads capacity, assigns an Operator to a constrained route and gives it an isolated worktree or remote workspace. The Operator uses native model tools and returns activity, diffs and a summary. Completion wakes the Commander. The Commander may inspect raw artifacts, send another instruction, stop, or integrate within the project target policy. The project console provides a direct management and protection-setting route. [apps/server/src/orchestrator.ts:1485-1504](https://github.com/DustinKaiWang/super-agent/blob/ce2f9d7d6fe8ed5dcc967f3cc3bce35f2fbe4d3c/apps/server/src/orchestrator.ts#L1485-L1504), [harnesses/claude-code/src/index.ts:438-463](https://github.com/DustinKaiWang/super-agent/blob/ce2f9d7d6fe8ed5dcc967f3cc3bce35f2fbe4d3c/harnesses/claude-code/src/index.ts#L438-L463), [apps/server/src/orchestrator.ts:1879-2009](https://github.com/DustinKaiWang/super-agent/blob/ce2f9d7d6fe8ed5dcc967f3cc3bce35f2fbe4d3c/apps/server/src/orchestrator.ts#L1879-L2009), [apps/server/src/orchestrator.ts:2414-2455](https://github.com/DustinKaiWang/super-agent/blob/ce2f9d7d6fe8ed5dcc967f3cc3bce35f2fbe4d3c/apps/server/src/orchestrator.ts#L2414-L2455), [apps/server/src/orchestrator.ts:2012-2041](https://github.com/DustinKaiWang/super-agent/blob/ce2f9d7d6fe8ed5dcc967f3cc3bce35f2fbe4d3c/apps/server/src/orchestrator.ts#L2012-L2041), [apps/server/src/orchestrator.ts:639-690](https://github.com/DustinKaiWang/super-agent/blob/ce2f9d7d6fe8ed5dcc967f3cc3bce35f2fbe4d3c/apps/server/src/orchestrator.ts#L639-L690).

## Operational model

Model-based Operators choose how to reach their workstream objectives. The Commander makes shared assignment and steering decisions using capacity and work status. A supported manual mode gives the human portfolio view and direct control over starting and stopping workers. For branch integration policy, the host enforces the project owner's durable choice across work orders.

## S1 — Operations

- State: A
- Function: Complete an assigned software delivery or investigation workstream.
- Disturbance / variety regulated: Task scope, local or remote workspace, observations from files and tools, and result corrections.
- Decisive decision or feedback right: Decide coding actions and evidence based on the received assignment and actual workspace feedback.
- Decision owner: The configured Operator's model-backed native coding loop.
- Supporting / enforcement mechanisms: Worktree sync, provider launcher, working branch, session event persistence and runtime bounds.
- Closure path: Dispatch starts the native Operator via the bound provider; it drives tool/workspace effects and returns a report and changed artifacts visible to the Commander. Follow-up instructions can resume the same Operator session.
- Boundary reachability: The server creates a provider-linked Operator and sends the task; the local Claude Code SDK adapter executes the model-backed turn in the declared workspace.
- Why this is / is not agent-owned: The orchestration artifacts carry context but the task-specific write, test and interpretation choices are made by the model.
- Evidence: [apps/server/src/orchestrator.ts:1960-2009](https://github.com/DustinKaiWang/super-agent/blob/ce2f9d7d6fe8ed5dcc967f3cc3bce35f2fbe4d3c/apps/server/src/orchestrator.ts#L1960-L2009), [apps/server/src/orchestrator.ts:1485-1504](https://github.com/DustinKaiWang/super-agent/blob/ce2f9d7d6fe8ed5dcc967f3cc3bce35f2fbe4d3c/apps/server/src/orchestrator.ts#L1485-L1504), [harnesses/claude-code/src/index.ts:438-463](https://github.com/DustinKaiWang/super-agent/blob/ce2f9d7d6fe8ed5dcc967f3cc3bce35f2fbe4d3c/harnesses/claude-code/src/index.ts#L438-L463), [apps/server/src/orchestrator.ts:2414-2446](https://github.com/DustinKaiWang/super-agent/blob/ce2f9d7d6fe8ed5dcc967f3cc3bce35f2fbe4d3c/apps/server/src/orchestrator.ts#L2414-L2446)
- Basis: structural
- Confidence: high
- Caveats: Requires a configured model and working adapter. A provider probe alone provides no execution evidence.

## S2 — Coordination

- State: A
- Function: Attenuate shared-file and interface interference between separate Operator workstreams.
- Disturbance / variety regulated: Two writable tasks may touch the same file or depend on evolving interfaces and conflict in the shared target branch.
- Decisive decision or feedback right: Choose when to parallelize, serialize, constrain file scope or return conflicts for rework.
- Decision owner: The Commander model in the native coordination mode.
- Supporting / enforcement mechanisms: Per-Operator worktrees, branch diffs, merge-failure feedback and the scoped follow-up endpoint.
- Closure path: Commander chooses nonoverlapping parallel tasks and serializes overlapping scopes; a conflicting or failed integration returns an actual error, and it can send a rescope or conflict fix back to the existing Operator.
- Boundary reachability: The shipped Commander instruction selects handling based on file overlap and has dispatch, inspect, merge and send-to-operator tools in the configured MCP route.
- Why this is / is not agent-owned: Worktree isolation enforces write separation. The model decides which workstreams need serialization or a revised remit.
- Evidence: [apps/server/src/prompts.ts:19-23](https://github.com/DustinKaiWang/super-agent/blob/ce2f9d7d6fe8ed5dcc967f3cc3bce35f2fbe4d3c/apps/server/src/prompts.ts#L19-L23), [apps/server/src/orchestrator.ts:1960-2009](https://github.com/DustinKaiWang/super-agent/blob/ce2f9d7d6fe8ed5dcc967f3cc3bce35f2fbe4d3c/apps/server/src/orchestrator.ts#L1960-L2009), [apps/server/src/orchestrator.ts:2069-2092](https://github.com/DustinKaiWang/super-agent/blob/ce2f9d7d6fe8ed5dcc967f3cc3bce35f2fbe4d3c/apps/server/src/orchestrator.ts#L2069-L2092), [packages/node-runtime/src/git.ts:316-345](https://github.com/DustinKaiWang/super-agent/blob/ce2f9d7d6fe8ed5dcc967f3cc3bce35f2fbe4d3c/packages/node-runtime/src/git.ts#L316-L345), [apps/server/src/index.ts:1120-1140](https://github.com/DustinKaiWang/super-agent/blob/ce2f9d7d6fe8ed5dcc967f3cc3bce35f2fbe4d3c/apps/server/src/index.ts#L1120-L1140)
- Basis: structural
- Confidence: high
- Caveats: Claim is bounded to the integrated Commander route. The project can fall back to a shared workspace; actual discretion and explicit scope are especially material there.
- Distinct S1 units: Separate model-backed Operators performing distinct coding workstreams, with separate session objectives and workspaces.
- Inter-S1 disturbance: Conflict on overlapping files or tightly coupled interfaces when changes reach one target branch; shared artifacts can also be overwritten in the direct-workspace fallback.
- Attenuating coordination relation: The Commander separates mutually independent scopes, serializes interfering work, and uses inspection or failed integration to identify any needed revision.
- Feedback into subsequent S1 behaviour: A scoped dispatch or same-session conflict repair changes the affected Operator's writes before subsequent integration.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The explicit overlap distinction and correction path affect what units may write and when they proceed across a shared integration target.

## S3 — Inside-and-now control

- State: A(P)
- Function: Make and revise current project commitments across the active Operator cohort.
- Disturbance / variety regulated: Capacity imbalance, competing work, provider/node failure and unsuccessful workstream results.
- Decisive decision or feedback right: Allocate work, runtime capacity and additional repair time or cancel an active commitment.
- Decision owner: Base: the Commander model. Parent mode: the human project operator using the manual controls.
- Supporting / enforcement mechanisms: Fleet metrics, route scorer, full project session list, completion/error callbacks, manual start/stop and tool service.
- Closure path: Commander can react to active capacity and work outcomes through a fresh allocation, follow-up, or cancellation. The human can use a separate project view to withdraw or replace work and the server applies the stop/start to the provider.
- Boundary reachability: The installed Commander receives the native MCP capacity, dispatch and stop tools; the UI manual path reaches the same provider control without an intermediary model decision.
- Why this is / is not agent-owned: Runtime recommendations and cancellation execution carry decisions. The Commander or human chooses the actual commitment to start, revise or withdraw in their corresponding mode.
- Evidence: [apps/server/src/orchestrator.ts:639-690](https://github.com/DustinKaiWang/super-agent/blob/ce2f9d7d6fe8ed5dcc967f3cc3bce35f2fbe4d3c/apps/server/src/orchestrator.ts#L639-L690), [apps/server/src/orchestrator.ts:1815-1875](https://github.com/DustinKaiWang/super-agent/blob/ce2f9d7d6fe8ed5dcc967f3cc3bce35f2fbe4d3c/apps/server/src/orchestrator.ts#L1815-L1875), [apps/server/src/prompts.ts:19-26](https://github.com/DustinKaiWang/super-agent/blob/ce2f9d7d6fe8ed5dcc967f3cc3bce35f2fbe4d3c/apps/server/src/prompts.ts#L19-L26), [apps/server/src/index.ts:237-255](https://github.com/DustinKaiWang/super-agent/blob/ce2f9d7d6fe8ed5dcc967f3cc3bce35f2fbe4d3c/apps/server/src/index.ts#L237-L255), [apps/server/src/orchestrator.ts:1510-1530](https://github.com/DustinKaiWang/super-agent/blob/ce2f9d7d6fe8ed5dcc967f3cc3bce35f2fbe4d3c/apps/server/src/orchestrator.ts#L1510-L1530), [apps/web/src/App.tsx:679-686](https://github.com/DustinKaiWang/super-agent/blob/ce2f9d7d6fe8ed5dcc967f3cc3bce35f2fbe4d3c/apps/web/src/App.tsx#L679-L686), [apps/web/src/App.tsx:1910-1943](https://github.com/DustinKaiWang/super-agent/blob/ce2f9d7d6fe8ed5dcc967f3cc3bce35f2fbe4d3c/apps/web/src/App.tsx#L1910-L1943)
- Basis: structural
- Confidence: high
- Caveats: Bounded to the project recursion and supported tools. Human intervention in a single tool approval alone would not demonstrate this mode.
- Whole-system current view: The Commander has shared node/harness capacity and active loads plus per-Operator completion and failure feedback; the owner console exposes all project Operators and current state.
- Current-control decision scope: Assign concurrent slots and enabled routes, steer corrective effort, or stop and replace current delivery commitments.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Commander model | Live telemetry, capacity or Operator result/error | Dispatch or revise the scope and routing of an active workstream; results wake the Commander for further management. | [apps/server/src/prompts.ts:19-26](https://github.com/DustinKaiWang/super-agent/blob/ce2f9d7d6fe8ed5dcc967f3cc3bce35f2fbe4d3c/apps/server/src/prompts.ts#L19-L26), [apps/server/src/orchestrator.ts:1815-1875](https://github.com/DustinKaiWang/super-agent/blob/ce2f9d7d6fe8ed5dcc967f3cc3bce35f2fbe4d3c/apps/server/src/orchestrator.ts#L1815-L1875), [apps/server/src/orchestrator.ts:2430-2446](https://github.com/DustinKaiWang/super-agent/blob/ce2f9d7d6fe8ed5dcc967f3cc3bce35f2fbe4d3c/apps/server/src/orchestrator.ts#L2430-L2446) |
| Parent (`P`) | Human project operator | Review of active cohort and project commitments in console | Directly cancel a selected current worker, or create a replaced allocation with node/model set by the human; the server changes provider execution and broadcasts the new state. | [apps/server/src/orchestrator.ts:639-690](https://github.com/DustinKaiWang/super-agent/blob/ce2f9d7d6fe8ed5dcc967f3cc3bce35f2fbe4d3c/apps/server/src/orchestrator.ts#L639-L690), [apps/server/src/index.ts:237-255](https://github.com/DustinKaiWang/super-agent/blob/ce2f9d7d6fe8ed5dcc967f3cc3bce35f2fbe4d3c/apps/server/src/index.ts#L237-L255), [apps/server/src/orchestrator.ts:1510-1530](https://github.com/DustinKaiWang/super-agent/blob/ce2f9d7d6fe8ed5dcc967f3cc3bce35f2fbe4d3c/apps/server/src/orchestrator.ts#L1510-L1530), [apps/web/src/App.tsx:1910-1943](https://github.com/DustinKaiWang/super-agent/blob/ce2f9d7d6fe8ed5dcc967f3cc3bce35f2fbe4d3c/apps/web/src/App.tsx#L1910-L1943) |

## S3* — Complementary audit

- State: A
- Function: Challenge workstream-reported completion using fresh, separately retrieved workspace evidence.
- Disturbance / variety regulated: Operator summaries omit relevant changes, tests or unintended effects.
- Decisive decision or feedback right: Select what to challenge and decide whether the actual artifact justifies acceptance or another turn.
- Decision owner: The non-author Commander model.
- Supporting / enforcement mechanisms: Dedicated inspect tool retrieves full local Git diffs or remotely collected workspace diffs, separately from the compact callback.
- Closure path: Completion wakes the Commander with a report. On inspection, it can compare the current diff to the claimed outcome, send the evidence-based finding back to that Operator, and reassess before an eligible merge.
- Boundary reachability: The installed Commander receives the inspect and follow-up tools. The server fetches artifacts from the workspace rather than returning only author-written text.
- Why this is / is not agent-owned: Deterministic diff capture provides complementary access; the Commander model supplies the discretionary review judgment, distinct from the Operator who produced the changes.
- Evidence: [apps/server/src/prompts.ts:21-23](https://github.com/DustinKaiWang/super-agent/blob/ce2f9d7d6fe8ed5dcc967f3cc3bce35f2fbe4d3c/apps/server/src/prompts.ts#L21-L23), [apps/server/src/orchestrator.ts:2012-2041](https://github.com/DustinKaiWang/super-agent/blob/ce2f9d7d6fe8ed5dcc967f3cc3bce35f2fbe4d3c/apps/server/src/orchestrator.ts#L2012-L2041), [apps/server/src/orchestrator.ts:2430-2446](https://github.com/DustinKaiWang/super-agent/blob/ce2f9d7d6fe8ed5dcc967f3cc3bce35f2fbe4d3c/apps/server/src/orchestrator.ts#L2430-L2446), [apps/server/src/index.ts:1120-1145](https://github.com/DustinKaiWang/super-agent/blob/ce2f9d7d6fe8ed5dcc967f3cc3bce35f2fbe4d3c/apps/server/src/index.ts#L1120-L1145), [packages/node-runtime/src/git.ts:244-270](https://github.com/DustinKaiWang/super-agent/blob/ce2f9d7d6fe8ed5dcc967f3cc3bce35f2fbe4d3c/packages/node-runtime/src/git.ts#L244-L270)
- Basis: structural
- Confidence: high
- Caveats: Credited for artifact-backed challenge of a specific completed workstream. An unreachable workspace can leave only cached data. A reported passing test is not itself independently rerun by this path.
- Claim being audited: Whether a completed Operator's summary and claims of implemented scope are consistent with actual changed code.
- Ordinary reporting path: A completion callback with Operator summary and changed-file counts.
- Complementary access path: An explicit inspect call obtains fresh worktree diffs from local Git or the node and returns the actual patches for model judgment.
- Independence boundary: The Commander does not perform the implementation in the supported workflow; raw patch acquisition is independent of the Operator's text report.
- Who acts on findings: The Commander can return a source-specific repair request to the same native session before accepting integration.

## S4 — Outside-and-then intelligence

- State: —
- Function: Outside-and-then intelligence was checked at this recursion.
- Disturbance / variety regulated: Provider changes or evidence of operational limits leading to design, adoption and evaluation of prospective capability options.
- Decisive decision or feedback right: No function-specific decision channel was found.
- Decision owner: No first-party owner of this function was established.
- Supporting / enforcement mechanisms: Fleet observations, cooldown and failure handling, model discovery/selection, project memory and configured provider bindings.
- Closure path: The source implements current capacity routing, retry/skip and stale-binding repair. Discovery and operator settings expose existing choices; the inspected runtime does not close an externally prospective capability-development and adoption loop.
- Why this is / is not agent-owned: The linked stages and controls do not establish this organizational right.
- Evidence: [apps/server/src/orchestrator.ts:596-635](https://github.com/DustinKaiWang/super-agent/blob/ce2f9d7d6fe8ed5dcc967f3cc3bce35f2fbe4d3c/apps/server/src/orchestrator.ts#L596-L635), [apps/server/src/orchestrator.ts:913-957](https://github.com/DustinKaiWang/super-agent/blob/ce2f9d7d6fe8ed5dcc967f3cc3bce35f2fbe4d3c/apps/server/src/orchestrator.ts#L913-L957), [apps/server/src/orchestrator.ts:1815-1875](https://github.com/DustinKaiWang/super-agent/blob/ce2f9d7d6fe8ed5dcc967f3cc3bce35f2fbe4d3c/apps/server/src/orchestrator.ts#L1815-L1875), [apps/server/src/orchestrator.ts:2510-2557](https://github.com/DustinKaiWang/super-agent/blob/ce2f9d7d6fe8ed5dcc967f3cc3bce35f2fbe4d3c/apps/server/src/orchestrator.ts#L2510-L2557), [apps/server/src/prompts.ts:42-65](https://github.com/DustinKaiWang/super-agent/blob/ce2f9d7d6fe8ed5dcc967f3cc3bce35f2fbe4d3c/apps/server/src/prompts.ts#L42-L65)
- Basis: structural
- Confidence: high
- Caveats: The finding is limited to the reviewed distribution and recursion.

### Absence scope

- Surfaces inspected: Fleet observations, cooldown and failure handling, model discovery/selection, project memory and configured provider bindings.
- Plausible first-party paths checked: Provider changes or evidence of operational limits leading to design, adoption and evaluation of prospective capability options.
- Why no material first-party path remains: The source implements current capacity routing, retry/skip and stale-binding repair. Discovery and operator settings expose existing choices; the inspected runtime does not close an externally prospective capability-development and adoption loop.

## S5 — Policy and identity

- State: P
- Function: Set the durable project-level boundary for whether agents may integrate into the protected family of target branches.
- Disturbance / variety regulated: A project may require agent work to land on an intermediate branch, or explicitly delegate integration into the protected target family for subsequent work.
- Decisive decision or feedback right: Determine whether agents have integration authority on these project branches across future assignments.
- Decision owner: The human project operator in the supported single-owner installation.
- Supporting / enforcement mechanisms: Project protection switch, persisted project setting and server-side merge guard read for each operation.
- Closure path: When the target violates the existing rule, the runtime returns the blocked policy conflict. The human can retain or revise the rule via the project console. The persisted decision determines what future agent integrations can execute.
- Boundary reachability: The console directly patches the project setting and the merge path re-reads project state before applying the boundary; the current Commander tools are subject to that path.
- Why this is / is not agent-owned: The active gate enforces the project authority decision. Choosing or changing that durable authorization is assigned to the project console owner.
- Evidence: [apps/web/src/App.tsx:657-670](https://github.com/DustinKaiWang/super-agent/blob/ce2f9d7d6fe8ed5dcc967f3cc3bce35f2fbe4d3c/apps/web/src/App.tsx#L657-L670), [apps/server/src/index.ts:157-174](https://github.com/DustinKaiWang/super-agent/blob/ce2f9d7d6fe8ed5dcc967f3cc3bce35f2fbe4d3c/apps/server/src/index.ts#L157-L174), [apps/server/src/orchestrator.ts:530-586](https://github.com/DustinKaiWang/super-agent/blob/ce2f9d7d6fe8ed5dcc967f3cc3bce35f2fbe4d3c/apps/server/src/orchestrator.ts#L530-L586), [apps/server/src/orchestrator.ts:2044-2061](https://github.com/DustinKaiWang/super-agent/blob/ce2f9d7d6fe8ed5dcc967f3cc3bce35f2fbe4d3c/apps/server/src/orchestrator.ts#L2044-L2061), [apps/server/src/prompts.ts:19-23](https://github.com/DustinKaiWang/super-agent/blob/ce2f9d7d6fe8ed5dcc967f3cc3bce35f2fbe4d3c/apps/server/src/prompts.ts#L19-L23)
- Basis: structural
- Confidence: high
- Caveats: Credit is limited to ultimate agent integration authority for the project, independent of hosted repository settings. Per-merge acceptance and temporary tool approvals do not supply this state.
- Identity / ultimate-policy issue: Whether agent integration may reach the project's protected target branch family across all work orders.
- Ultimate authority in each claimed mode: The human installation/project operator owns the project-wide protection setting in this mode. The Commander can select and submit work only within the returned policy.
- Return-to-operation path: A protected-target refusal names the policy constraint. The console sends the owner's project-scoped decision to persistence; subsequent merge requests read it and apply the revised authority.

## Recursion

The mapping covers one project, where independently working model Operators enact different work orders under shared controls. A remote runner supports the same cell and does not add a separate viable hierarchy.

## Variety and escalation

Telemetry and worktree isolation absorb current resource and write variety. Capacity and worker failures return to the Commander, while protected-target exceptions remain under the project's policy decision.

## Evidence gaps

The supported local SDK tool binding and source-level remote callback path were inspected. No paid model calls, remote worker launches or branch merges were performed against the upstream repository.
