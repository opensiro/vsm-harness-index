---
harness_id: harness-lab
project_name: Harness Lab
repository: https://github.com/FarukValjevac/Harness-Lab
review_ref: e4f9a89ad7bf985971a07f026e507528ae3b7283
reviewed_at: 2026-11-30
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: —
autonomy_s3: —
autonomy_s3_star: A
autonomy_s4: P
autonomy_s5: —
---

# Harness Lab

## Review boundary

- System in focus: The Python Harness Lab package and its shipped job runner and operator lessons workflow.
- Purpose and identity: Complete coding or research features through a local language model and measured completion gates.
- Relevant environment: A target project, task specifications, model endpoint, optional Docker command runner and web sources for research tasks.
- Standard-distribution boundary: Shipped run/resume, model and tool execution, workspace checks, reviewer, feature state, and operator acceptance of reusable lessons.
- Credited operating / distribution surfaces: The CLI and enabled first-party operating paths in harness.toml.
- Adjacent first-party surfaces excluded from ownership: Practice fixture, hidden graders, CI, ablation results and developer repository governance.
- First-party operating / deployment modes considered: Code and research jobs, resumed jobs, reviewer-enabled default and configurable optional gates, and workspace lessons application.
- Recursion level: One harness installation operating on jobs in the selected workspace.
- Reviewed revision: e4f9a89ad7bf985971a07f026e507528ae3b7283
- Observation date: 2026-11-30
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

A model-directed loop executes task tools. The session installs code or citation checks, then an independent rubric reviewer. The job runner processes features serially, maintains progress and can restart the current feature from a note. A separate operator command analyses traces of repeated workspace failures and feeds approved guidance to later coding sessions. [src/harness/cli.py#L67][src-1] · [src/harness/session.py#L34][src-2] · [src/harness/session.py#L95][src-3] · [src/harness/agent.py#L77][src-4] · [src/harness/reviewer.py#L92][src-5] · [src/harness/lessons.py#L143][src-6] · [src/harness/guides.py#L82][src-7]

## Operational model

The model chooses operational actions. The fixed job runner owns feature sequence and enforcement. A separately prompted reviewer judges completion evidence. The workspace operator decides which proposed lessons become future instructions.

## S1 — Operations

- State: A
- Function: Complete coding changes or sourced research for a specified feature.
- Disturbance / variety regulated: Incomplete information, changing workspace and external source results, and tool or gate failures.
- Decisive decision or feedback right: Select successive actions and submit a candidate completion after considering results.
- Decision owner: The operational model invoked in run_agent.
- Supporting / enforcement mechanisms: Toolbox, limits, sandbox, feature state and completion gates.
- Closure path: Tool results and rejected completion feedback enter the same task loop and affect the next operational response.
- Why this is / is not agent-owned: Feature order and checks constrain work. The model still chooses how to produce the change or answer.
- Evidence: [src/harness/cli.py#L67][src-1] · [src/harness/session.py#L34][src-2] · [src/harness/agent.py#L98][src-8] · [src/harness/agent.py#L117][src-9] · [src/harness/agent.py#L131][src-10]
- Basis: Structural, from the pinned first-party source.
- Confidence: High for the bounded source claim.
- Caveats: Source inspection. Live provider behavior was outside this review.
- Boundary reachability: The normal run CLI starts the supplied job and session code with native tool and model wiring.

## S2 — Coordination

- State: —
- Function: Attenuate interference between distinct operational units.
- Disturbance / variety regulated: Repeated features share a workspace and prior change history.
- Decisive decision or feedback right: No qualifying function-specific decision is shipped in the reviewed mode.
- Decision owner: No qualifying decision owner identified at this boundary.
- Supporting / enforcement mechanisms: Serial feature selection, Git commits, and handoff notes.
- Closure path: State and workspace effects flow from one feature session to a successor.
- Why this is / is not agent-owned: A persistent job and successor context make a serial S1 path. The reviewer exercises a different audit function.
- Evidence: [src/harness/session.py#L95][src-3] · [src/harness/session.py#L105][src-11] · [src/harness/session.py#L119][src-12] · [src/harness/reviewer.py#L92][src-5]
- Basis: Structural, from the pinned first-party source.
- Confidence: High for the bounded source claim.
- Caveats: Source inspection. Live provider behavior was outside this review.

### Absence scope

- Surfaces inspected: Job scheduling, context resets, audit and evaluation paths.
- Plausible first-party paths checked: Simultaneous operators, successive feature sessions, reviewer participation and comparison runs.
- Why no material first-party path remains: No shipped operational relation detects or attenuates interference between distinct concurrently responsible S1 units and returns a changed delegation/coordination decision.

## S3 — Inside-and-now control

- State: —
- Function: Make discretionary current resource or commitment decisions at the job boundary.
- Disturbance / variety regulated: Check failures, finite step and time budgets, and unfinished features.
- Decisive decision or feedback right: No qualifying function-specific decision is shipped in the reviewed mode.
- Decision owner: No qualifying decision owner identified at this boundary.
- Supporting / enforcement mechanisms: Fixed continuation, rollback, task ordering, reviewer enforcement and resume command.
- Closure path: The configured runner advances, restarts, or stops according to feature results and static limits.
- Why this is / is not agent-owned: The operative control is enforcement of configured policy. Audit judgment is specific to completion evidence.
- Evidence: [src/harness/session.py#L95][src-3] · [src/harness/session.py#L105][src-11] · [src/harness/agent.py#L98][src-8] · [src/harness/cli.py#L67][src-1] · [harness.toml][src-13]
- Basis: Structural, from the pinned first-party source.
- Confidence: High for the bounded source claim.
- Caveats: Source inspection. Live provider behavior was outside this review.

### Absence scope

- Surfaces inspected: Run/resume CLI, job scheduling, failure stop, context reset, review gate and configuration.
- Plausible first-party paths checked: Feature reprioritization, exception restart, budget and workspace allocation, operator recovery.
- Why no material first-party path remains: The shipped operator can start and resume declared work, and the runtime applies preset rules. No returned supervisory decision about live commitments or resources is established.

## S3* — Complementary audit

- State: A
- Function: Audit a model's completion claim against a complementary evidence surface.
- Disturbance / variety regulated: A model may assert success before a feature meets its acceptance criteria.
- Decisive decision or feedback right: Independently judge the submitted work against the rubric and return actionable reasons when it fails.
- Decision owner: The fresh reviewer model call in the first-party reviewer gate.
- Supporting / enforcement mechanisms: Direct Git diff from the workspace for code, submitted answer for research, static checks and bounded reviewer rounds.
- Closure path: A rejection returns reasons into the operating model's next request, allowing revision before a second completion attempt.
- Why this is / is not agent-owned: The separate reviewer supplies evidence judgment without inheriting the operator conversation or editing the workspace. Fixed gates enforce its feedback.
- Evidence: [src/harness/session.py#L51][src-14] · [src/harness/session.py#L68][src-15] · [src/harness/reviewer.py#L71][src-16] · [src/harness/reviewer.py#L85][src-17] · [src/harness/reviewer.py#L92][src-5] · [src/harness/agent.py#L117][src-9] · [harness.toml][src-13]
- Basis: Structural, from the pinned first-party source.
- Confidence: High for the bounded source claim.
- Caveats: The reviewer is bounded by its round cap and diff length. The positive witness is the code-diff path. Research-answer-only review has a narrower evidence boundary.
- Boundary reachability: Enabled by default in the supplied run configuration and called after deterministic checks.
- Claim being audited: The current feature is complete and meets its task acceptance criteria.
- Ordinary reporting path: The coding model's text completion and its own tool transcript.
- Complementary access path: For coding, a separate process reads the actual workspace diff, including untracked additions, and provides it to the reviewer under a fixed rubric.
- Independence boundary: The judge gets a fresh request with the task and work only, no originating model transcript or edit tools. The model endpoint can be shared.
- Who acts on findings: The operating model receives grounds for rejection and can change the implementation before resubmission.

## S4 — Outside-and-then intelligence

- State: P
- Function: Choose a prospective change to workspace instructions using repeated evidence of operating friction.
- Disturbance / variety regulated: Across tasks, the target workspace's import conventions, test expectations and tools can systematically conflict with the agent's approach.
- Decisive decision or feedback right: Approve or decline a candidate preventive rule for future agent sessions after reviewing recurrent trace failures.
- Decision owner: Workspace operator invoking the lessons command in acceptance mode.
- Supporting / enforcement mechanisms: Trace classifier, failure counts, thresholded rule proposals, AGENTS.md write path and guide loader.
- Closure path: Accepted rules are appended to the workspace's AGENTS.md and loaded into later coding prompts when guides are enabled.
- Why this is / is not agent-owned: The classifier proposes from a finite rule table. The operator owns the capability change decision and the first-party loader returns it to operation.
- Evidence: [src/harness/cli.py#L133][src-18] · [src/harness/lessons.py#L16][src-19] · [src/harness/lessons.py#L76][src-20] · [src/harness/lessons.py#L112][src-21] · [src/harness/lessons.py#L135][src-22] · [src/harness/guides.py#L82][src-7] · [src/harness/session.py#L74][src-23]
- Basis: Structural, from the pinned first-party source.
- Confidence: High for the bounded source claim.
- Caveats: The operator acceptance mode is opt-in. The source does not establish autonomous rule acceptance or online learning.
- Boundary reachability: The lessons CLI can apply approved proposals directly to the same workspace guides consumed by the shipped run command.
- External distinction: Workspace tools and project rules yield actual import/test/edit failures, distinguished across traces. This grade covers those environmental constraints.
- Future / prospective distinction: Repeated failures predict friction in later features in that workspace, even after today's feature is closed.
- Adaptation option generated: A category-specific preventive change to agent guidance, such as applying the workspace's import rules before completion.
- Path back into current capability / S3: Operator acceptance changes AGENTS.md immediately. The shipped guide loader passes the rule into subsequent job sessions with guides enabled.

## S5 — Policy and identity

- State: —
- Function: Adjudicate identity or ultimate policy at the installation recursion.
- Disturbance / variety regulated: Competing operating purposes or superseding authority.
- Decisive decision or feedback right: No qualifying function-specific decision is shipped in the reviewed mode.
- Decision owner: No qualifying decision owner identified at this boundary.
- Supporting / enforcement mechanisms: Fixed code/research roles, task specs, harness settings and approved lesson rules.
- Closure path: Selected guides and configuration affect subsequent runs.
- Why this is / is not agent-owned: Workspace lesson acceptance changes operating technique within the installed mandate.
- Evidence: [src/harness/guides.py#L17][src-24] · [src/harness/guides.py#L82][src-7] · [src/harness/cli.py#L133][src-18] · [harness.toml][src-13]
- Basis: Structural, from the pinned first-party source.
- Confidence: High for the bounded source claim.
- Caveats: Source inspection. Live provider behavior was outside this review.

### Absence scope

- Surfaces inspected: Role definitions, settings, task briefs and guidance-update path.
- Plausible first-party paths checked: Changes between code and research tasks and parent approval of lessons.
- Why no material first-party path remains: No governing-purpose conflict is routed to a policy authority and returned as a superseding operational mandate.

## Distributed OSS parent arrangement

The workspace operator owns the accepted lesson choice for that workspace. Contributor governance is outside this installation boundary.

## Self-hosted and non-human modes

The local CLI supports source-defined reviewer and lesson modes. Remote model servers are optional inference providers.

## Recursion

A job contains serial feature sessions. The reviewer is an audit actor in those sessions, with a bounded correction path.

## Variety and escalation

Review rejection, repeated tool failures and context reset yield explicit feedback. Exhausted attempts stop and leave state for later resume.

## Evidence gaps

Pinned source inspection. Published ablations help locate paths but do not independently replicate this classification. Live model behavior and actual lesson adoption were not observed.

[src-1]: https://github.com/FarukValjevac/Harness-Lab/blob/e4f9a89ad7bf985971a07f026e507528ae3b7283/src/harness/cli.py#L67
[src-2]: https://github.com/FarukValjevac/Harness-Lab/blob/e4f9a89ad7bf985971a07f026e507528ae3b7283/src/harness/session.py#L34
[src-3]: https://github.com/FarukValjevac/Harness-Lab/blob/e4f9a89ad7bf985971a07f026e507528ae3b7283/src/harness/session.py#L95
[src-4]: https://github.com/FarukValjevac/Harness-Lab/blob/e4f9a89ad7bf985971a07f026e507528ae3b7283/src/harness/agent.py#L77
[src-5]: https://github.com/FarukValjevac/Harness-Lab/blob/e4f9a89ad7bf985971a07f026e507528ae3b7283/src/harness/reviewer.py#L92
[src-6]: https://github.com/FarukValjevac/Harness-Lab/blob/e4f9a89ad7bf985971a07f026e507528ae3b7283/src/harness/lessons.py#L143
[src-7]: https://github.com/FarukValjevac/Harness-Lab/blob/e4f9a89ad7bf985971a07f026e507528ae3b7283/src/harness/guides.py#L82
[src-8]: https://github.com/FarukValjevac/Harness-Lab/blob/e4f9a89ad7bf985971a07f026e507528ae3b7283/src/harness/agent.py#L98
[src-9]: https://github.com/FarukValjevac/Harness-Lab/blob/e4f9a89ad7bf985971a07f026e507528ae3b7283/src/harness/agent.py#L117
[src-10]: https://github.com/FarukValjevac/Harness-Lab/blob/e4f9a89ad7bf985971a07f026e507528ae3b7283/src/harness/agent.py#L131
[src-11]: https://github.com/FarukValjevac/Harness-Lab/blob/e4f9a89ad7bf985971a07f026e507528ae3b7283/src/harness/session.py#L105
[src-12]: https://github.com/FarukValjevac/Harness-Lab/blob/e4f9a89ad7bf985971a07f026e507528ae3b7283/src/harness/session.py#L119
[src-13]: https://github.com/FarukValjevac/Harness-Lab/blob/e4f9a89ad7bf985971a07f026e507528ae3b7283/harness.toml
[src-14]: https://github.com/FarukValjevac/Harness-Lab/blob/e4f9a89ad7bf985971a07f026e507528ae3b7283/src/harness/session.py#L51
[src-15]: https://github.com/FarukValjevac/Harness-Lab/blob/e4f9a89ad7bf985971a07f026e507528ae3b7283/src/harness/session.py#L68
[src-16]: https://github.com/FarukValjevac/Harness-Lab/blob/e4f9a89ad7bf985971a07f026e507528ae3b7283/src/harness/reviewer.py#L71
[src-17]: https://github.com/FarukValjevac/Harness-Lab/blob/e4f9a89ad7bf985971a07f026e507528ae3b7283/src/harness/reviewer.py#L85
[src-18]: https://github.com/FarukValjevac/Harness-Lab/blob/e4f9a89ad7bf985971a07f026e507528ae3b7283/src/harness/cli.py#L133
[src-19]: https://github.com/FarukValjevac/Harness-Lab/blob/e4f9a89ad7bf985971a07f026e507528ae3b7283/src/harness/lessons.py#L16
[src-20]: https://github.com/FarukValjevac/Harness-Lab/blob/e4f9a89ad7bf985971a07f026e507528ae3b7283/src/harness/lessons.py#L76
[src-21]: https://github.com/FarukValjevac/Harness-Lab/blob/e4f9a89ad7bf985971a07f026e507528ae3b7283/src/harness/lessons.py#L112
[src-22]: https://github.com/FarukValjevac/Harness-Lab/blob/e4f9a89ad7bf985971a07f026e507528ae3b7283/src/harness/lessons.py#L135
[src-23]: https://github.com/FarukValjevac/Harness-Lab/blob/e4f9a89ad7bf985971a07f026e507528ae3b7283/src/harness/session.py#L74
[src-24]: https://github.com/FarukValjevac/Harness-Lab/blob/e4f9a89ad7bf985971a07f026e507528ae3b7283/src/harness/guides.py#L17
