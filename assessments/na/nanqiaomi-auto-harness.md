---
harness_id: nanqiaomi-auto-harness
project_name: NanQiaoMi Auto Harness
repository: https://github.com/NanQiaoMi/auto-harness
review_ref: 2312f076a69353d3e0581d3fbb32c2a6a60cb61f
reviewed_at: 2026-12-04
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: A
autonomy_s3: A(P)
autonomy_s3_star: C
autonomy_s4: P
autonomy_s5: —
---

# NanQiaoMi Auto Harness

## Review boundary

- System in focus: One native Auto Harness agent session and its bounded tree of delegated workers, including the native workflow, verification and operator capability-management surfaces that can alter that session type.
- Purpose and identity: Run tool-using model agents in a project workspace for coding and other pack-defined tasks.
- Relevant environment: Project workspace, configured model provider, host or selected executor, and the session operator.
- Standard-distribution boundary: Go harness CLI, REPL/TUI, RPC and serve adapters, agent and child runtime, first-party profiles, packs, workflows, verifier, trace and skill tools.
- Credited operating / distribution surfaces: Native model loop, Git-worktree child delegation, task tree feedback and operator intervention, verification hooks and maker/checker workflow construction, and operator-controlled eval and skill lifecycle.
- Adjacent first-party surfaces excluded from ownership: Provider services, arbitrary extensions and external MCP actors, repository CI and tests as independent runtime owners, and future self-improvement design steps.
- First-party operating / deployment modes considered: Single-shot and interactive local harness, registered Git-worktree or shared child modes, configured checker/workflow modes, named profiles, and self-hosted run and workflow adapters.
- Recursion level: Root work session and its operational child tree, with the local operator as parent. The upstream maintainer organization is outside this assessment.
- Reviewed revision: 2312f076a69353d3e0581d3fbb32c2a6a60cb61f
- Observation date: 2026-12-04
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The CLI assembles a provider-backed Go runtime, tool registry and session, then invokes a model/tool/observation loop. Sessions, traces, task records and worktree checkpoints retain relevant run state. The runtime can create delegated agents with separate sessions and workspaces, exposes workflow execution, and supports operator control via REPL and service surfaces. Function-specific hooks can verify workspace changes after tools have executed. Profiles, packs, plugins, prompts, MCP and configurable executors extend the distribution without transferring the authority of external actors to the native harness. See [runtime/runtime.go](https://github.com/NanQiaoMi/auto-harness/blob/2312f076a69353d3e0581d3fbb32c2a6a60cb61f/runtime/runtime.go#L740-L838), [runtime/runtime.go](https://github.com/NanQiaoMi/auto-harness/blob/2312f076a69353d3e0581d3fbb32c2a6a60cb61f/runtime/runtime.go#L897-L939) and [runtime/subagents.go](https://github.com/NanQiaoMi/auto-harness/blob/2312f076a69353d3e0581d3fbb32c2a6a60cb61f/runtime/subagents.go#L72-L115).

## Operational model

The root model closes commissioned task work through tools and observed results. Delegated models independently resolve bounded subtasks and return summaries to the root. The root can choose the division and continued commitment of child work. The runtime enforces queueing, scope, isolation and resource bounds. The authorized operator can inspect and cancel commitments and can select durable skill changes for later sessions.

## S1 — Operations

- State: A
- Function: Transform a user task into a workspace change, investigation or response through model-selected tools.
- Disturbance / variety regulated: Unknown repository state, tool observations and incomplete task information.
- Decisive decision or feedback right: Choose subsequent actions, incorporate tool observations and decide on a final answer.
- Decision owner: The model actor in the root loop and each delegated worker for its bounded task.
- Supporting / enforcement mechanisms: Registered tools, provider streaming, session history, permission checks and time or token bounds.
- Closure path: The runtime executes emitted tool calls, inserts results in the conversation, and runs the next model turn or settles the task.
- Boundary reachability: The native runtime constructs the agent with the registry. The child factory creates the same operational loop in a separate session.
- Why this is / is not agent-owned: The model selects actions and revises them in response to results within the active configuration.
- Evidence: [agent/agent.go](https://github.com/NanQiaoMi/auto-harness/blob/2312f076a69353d3e0581d3fbb32c2a6a60cb61f/agent/agent.go#L680-L746), [runtime/runtime.go](https://github.com/NanQiaoMi/auto-harness/blob/2312f076a69353d3e0581d3fbb32c2a6a60cb61f/runtime/runtime.go#L762-L839), [runtime/subagents.go](https://github.com/NanQiaoMi/auto-harness/blob/2312f076a69353d3e0581d3fbb32c2a6a60cb61f/runtime/subagents.go#L360-L379).
- Basis: Pinned implementation entry points and control flow.
- Confidence: High.
- Caveats: No live provider run was executed.

## S2 — Coordination

- State: A
- Function: Avoid mutually disruptive concurrent writes between delegated operational units on one Git project.
- Disturbance / variety regulated: Concurrent child tasks may otherwise edit the same checkout or overwrite root changes.
- Decisive decision or feedback right: Select isolated Git worktrees for multiple child jobs and use their returned status and bounded outputs to decide subsequent integration or follow-up.
- Decision owner: The root model through the first-party agent tool.
- Supporting / enforcement mechanisms: A detached worktree per task, child-local tool roots and separate session history. Shared workspace is also an explicit option.
- Closure path: The isolation decision changes the child workspace before tool execution. Returned task state and summaries can drive wait, follow-up, or changed division of work.
- Boundary reachability: The agent tool is registered natively and exposes isolation on spawn plus scoped list, wait and send. The native child factory selects and configures the workspace.
- Why this is / is not agent-owned: The model can select isolation for the delegated tasks. Git and the runtime realize the selected separation.
- Distinct S1 units: Separate delegated model tool loops with independent sessions and bounded tasks.
- Inter-S1 disturbance: Overlapping write targets in a common checkout while subtasks proceed concurrently.
- Attenuating coordination relation: Root-selected project-worktree isolation puts each chosen child on a distinct writable checkout.
- Feedback into subsequent S1 behaviour: Wait and status return the resulting task state and summary to the root. It can revise task routing, request follow-up, or decide how to use isolated outputs.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The native choice changes filesystem interference between concurrently operating units. Generic dispatch and fixed concurrency limits do not establish this claim.
- Evidence: [orchestrator/tool.go](https://github.com/NanQiaoMi/auto-harness/blob/2312f076a69353d3e0581d3fbb32c2a6a60cb61f/orchestrator/tool.go#L95-L152), [runtime/subagents.go](https://github.com/NanQiaoMi/auto-harness/blob/2312f076a69353d3e0581d3fbb32c2a6a60cb61f/runtime/subagents.go#L72-L115), [runtime/subagents.go](https://github.com/NanQiaoMi/auto-harness/blob/2312f076a69353d3e0581d3fbb32c2a6a60cb61f/runtime/subagents.go#L260-L315), [orchestrator/manager.go](https://github.com/NanQiaoMi/auto-harness/blob/2312f076a69353d3e0581d3fbb32c2a6a60cb61f/orchestrator/manager.go#L719-L735).
- Basis: Git-backed delegation control flow and explicit shared-workspace counterfactual.
- Confidence: Moderate.
- Caveats: Limited to the Git worktree mode and working-copy interference. There is no claim of automatic semantic integration or shared-workspace conflict resolution.

## S3 — Inside-and-now control

- State: A(P)
- Function: Regulate the root task group's active commitments as children make progress, fail or require follow-up.
- Disturbance / variety regulated: Unfinished, stale or failed delegated commitments and limited concurrent capacity.
- Decisive decision or feedback right: Inspect the active tree, redirect a delegation, add an alternative child, or cancel its commitment.
- Decision owner: Root model in its autonomous tool loop. The interactive operator independently owns the supervised cancellation path.
- Supporting / enforcement mechanisms: Persisted task states, task scope, queueing, completion summaries, timeouts and descendant cancellation.
- Closure path: The tool/command calls the manager. Send enqueues changed work and cancel ends the scoped commitment and its descendants. Updated state returns to the controlling actor.
- Boundary reachability: The root's agent tool is installed in the native registry. The native REPL independently registers the human task-tree commands.
- Why this is / is not agent-owned: The model can select new work and intervene after observing group state. The separate operator mode can remove commitments from the same live tree.
- Whole-system current view: Recursive list/status and bounded outcomes cover the declared task group. The human can list all task rows and inspect individual JSON state.
- Current-control decision scope: Add, redirect or cancel current child commitments, including scoped descendant cancellation.
- Evidence: [orchestrator/tool.go](https://github.com/NanQiaoMi/auto-harness/blob/2312f076a69353d3e0581d3fbb32c2a6a60cb61f/orchestrator/tool.go#L98-L162), [orchestrator/manager.go](https://github.com/NanQiaoMi/auto-harness/blob/2312f076a69353d3e0581d3fbb32c2a6a60cb61f/orchestrator/manager.go#L337-L385), [orchestrator/manager.go](https://github.com/NanQiaoMi/auto-harness/blob/2312f076a69353d3e0581d3fbb32c2a6a60cb61f/orchestrator/manager.go#L409-L500), [runtime/agent_commands.go](https://github.com/NanQiaoMi/auto-harness/blob/2312f076a69353d3e0581d3fbb32c2a6a60cb61f/runtime/agent_commands.go#L16-L91).
- Basis: Model and operator entry points linked to the manager decision effects.
- Confidence: High.
- Caveats: The parent mode covers the delegated task group, without claiming fleet oversight.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Root model | Observed child state, bounded outcome or failed commitment | Choose send, spawn or cancel and observe the resulting task state | [orchestrator/tool.go](https://github.com/NanQiaoMi/auto-harness/blob/2312f076a69353d3e0581d3fbb32c2a6a60cb61f/orchestrator/tool.go#L98-L162) |
| Parent (`P`) | Local session operator | Observe full task list and inspect current commitment | Cancel selected committed work through the native task manager | [runtime/agent_commands.go](https://github.com/NanQiaoMi/auto-harness/blob/2312f076a69353d3e0581d3fbb32c2a6a60cb61f/runtime/agent_commands.go#L30-L90) |

## S3* — Complementary audit

- State: C
- Function: Collect complementary evidence about an agent-produced workspace change through direct checks and an explicit checker-role construction path.
- Disturbance / variety regulated: Ordinary model summaries may omit defects, missed tests or a failing workspace state.
- Decisive decision or feedback right: Define the evaluator and required evidence, then act on independently produced findings before accepting the change.
- Decision owner: Operator/workflow composer supplies checker profiles and criteria. The verifier executes the configured commands and returns concrete observations.
- Supporting / enforcement mechanisms: Native event subscriptions, workspace-generation tracking, process exit evidence, bounded feedback and a profile-aware workflow engine.
- Closure path: Workspace mutation triggers out-of-band commands before settle. On failure the verifier can feed the result into another maker turn. The maker/checker recipe routes direct review into the workflow result and operator gate.
- Boundary reachability: The runtime installs the verifier when configured. The native workflow CLI can run the shipped checker recipe after the operator supplies the profiles.
- Why this is / is not agent-owned: The native verifier is a deterministic complement and the developer supplies the independent evaluator profile, criteria and authority. The distribution does not guarantee a self-contained autonomous auditor.
- Claim being audited: The changed workspace passes selected checks or satisfies the checker's review criteria.
- Ordinary reporting path: Maker model output and task summary.
- Complementary access path: Verifier executes commands against the changed workspace. The checker recipe explicitly prompts the second profile to inspect the actual diff.
- Independence boundary: Checks collect process output independently of the maker's textual claim. The separate checker role requires configured profiles and workspace criteria for the specific deployment.
- Who acts on findings: The maker can retry on verifier feedback. The workflow operator decides at the configured approval stage.
- Evidence: [runtime/verify.go](https://github.com/NanQiaoMi/auto-harness/blob/2312f076a69353d3e0581d3fbb32c2a6a60cb61f/runtime/verify.go#L17-L40), [verify/verify.go](https://github.com/NanQiaoMi/auto-harness/blob/2312f076a69353d3e0581d3fbb32c2a6a60cb61f/verify/verify.go#L218-L289), [verify/verify.go](https://github.com/NanQiaoMi/auto-harness/blob/2312f076a69353d3e0581d3fbb32c2a6a60cb61f/verify/verify.go#L313-L354), [examples/workflows/maker-checker.json](https://github.com/NanQiaoMi/auto-harness/blob/2312f076a69353d3e0581d3fbb32c2a6a60cb61f/examples/workflows/maker-checker.json#L1-L35), [workflow/engine.go](https://github.com/NanQiaoMi/auto-harness/blob/2312f076a69353d3e0581d3fbb32c2a6a60cb61f/workflow/engine.go#L335-L371).
- Basis: Native verification invocation and explicit independent review recipe, with bounded ownership.
- Confidence: Moderate.
- Caveats: Source does not establish that a default checker is separately provisioned or always runs on any session.

## S4 — Outside-and-then intelligence

- State: P
- Function: Adjust reusable operating capability for future jobs using external provider, workload and outcome evidence.
- Disturbance / variety regulated: A profile or procedure may regress under changed task mixes and providers.
- Decisive decision or feedback right: Interpret per-task before/after results, revise and approve a skill or profile change, and install it for later runs.
- Decision owner: Operator who controls the selected pack/profile and the trusted skill directories.
- Supporting / enforcement mechanisms: Eval report comparison, trace-derived skill draft, supported skill discovery and prompt registration.
- Closure path: The operator compares run evidence, chooses and edits a candidate procedure, and places the approved skill in an active trusted directory. Later runtime setup registers it and makes it available to the model.
- Boundary reachability: The native CLI ships compare and single-trace draft commands. The native loader registers selected trusted skills for subsequent runs.
- Why this is / is not agent-owned: The harness computes evidence and formats a draft. The operator owns the selection and activation of durable capability changes.
- External distinction: Different evaluation workloads, profiles and model/provider results.
- Future / prospective distinction: Measure candidate changes conditionally before adopting them for future task runs.
- Adaptation option generated: A trace-derived draft procedure or an operator revision to skills/profile based on per-task regressions and gains.
- Path back into current capability / S3: The operator installs the approved skill into a discovered directory and selects it for later sessions. Runtime prompt and skill commands expose the changed procedure.
- Evidence: [cmd/harness/eval_compare.go](https://github.com/NanQiaoMi/auto-harness/blob/2312f076a69353d3e0581d3fbb32c2a6a60cb61f/cmd/harness/eval_compare.go#L52-L82), [cmd/harness/skill_cli.go](https://github.com/NanQiaoMi/auto-harness/blob/2312f076a69353d3e0581d3fbb32c2a6a60cb61f/cmd/harness/skill_cli.go#L96-L128), [runtime/skills.go](https://github.com/NanQiaoMi/auto-harness/blob/2312f076a69353d3e0581d3fbb32c2a6a60cb61f/runtime/skills.go#L47-L105), [runtime/skills.go](https://github.com/NanQiaoMi/auto-harness/blob/2312f076a69353d3e0581d3fbb32c2a6a60cb61f/runtime/skills.go#L194-L238), [docs/design/self-improvement-loop.md](https://github.com/NanQiaoMi/auto-harness/blob/2312f076a69353d3e0581d3fbb32c2a6a60cb61f/docs/design/self-improvement-loop.md#L43-L52).
- Basis: Shipped eval/skill tools and supported operator installation path, with planned automation excluded.
- Confidence: Moderate.
- Caveats: Bulk failed-report ingestion and a live baseline-to-adoption experiment were not established at this snapshot. No automatic skill adoption is credited.

## S5 — Policy and identity

- State: —
- Function: Resolve identity or ultimate-policy ambiguity for the declared root harness recursion.
- Disturbance / variety regulated: Potential conflicts over enduring purpose or who may set the harness's top-level authority.
- Decisive decision or feedback right: No material first-party adjudication path was established.
- Decision owner: No qualifying closure shown in the reviewed boundary.
- Supporting / enforcement mechanisms: Named profiles, pack selection, project trust, tool permissions and owner-defined workflow approval.
- Closure path: No identity/ultimate-policy change loop was established from these controls.
- Why this is / is not agent-owned: The runtime applies the selected profile, trust and approval settings. No model or parent workflow in scope adjudicates a conflict over the system's purpose or constitutional authority.
- Evidence: [runtime/profile.go](https://github.com/NanQiaoMi/auto-harness/blob/2312f076a69353d3e0581d3fbb32c2a6a60cb61f/runtime/profile.go#L23-L76), [runtime/runtime.go](https://github.com/NanQiaoMi/auto-harness/blob/2312f076a69353d3e0581d3fbb32c2a6a60cb61f/runtime/runtime.go#L453-L473), [workflow/engine.go](https://github.com/NanQiaoMi/auto-harness/blob/2312f076a69353d3e0581d3fbb32c2a6a60cb61f/workflow/engine.go#L356-L372), [runtime/trust.go](https://github.com/NanQiaoMi/auto-harness/blob/2312f076a69353d3e0581d3fbb32c2a6a60cb61f/runtime/trust.go#L419-L475).
- Basis: Pinned source inspection of profile assembly, project trust and approval boundaries.
- Confidence: Moderate.
- Caveats: A bespoke extension could supply a separate authority arrangement.

### Absence scope

- Surfaces inspected: Profile and pack assembly, project trust, runtime tool policy, workflow approval, RPC and self-hosted control surfaces.
- Plausible first-party paths checked: Parent profile selection or trust update as ultimate-purpose authority, workflow approval as constitutional decision, and model-owned rule change through standard tools.
- Why no material first-party path remains: The visible controls configure admissibility and local work or enact the operator's supplied settings. They do not expose a purpose/identity conflict path with authoritative resolution returned to operation.

## Recursion

A child can run the same model/tool loop and delegate within bounded depth where supported. This establishes nested operational work. Independent organization-level ownership is not implied.

## Variety and escalation

Tool and model feedback absorb task variety. The model or operator can redirect delegated commitments. Verification output can re-enter work, while permission gates and limits constrain execution.

## Evidence gaps

Source-first inspection of an immutable revision. No live model or provider execution, independent secondary semantic assessment, or proof of cross-platform performance. External extensions, overlapping shared-workspace resolution and future bulk skill-draft work are outside the credited modes.
