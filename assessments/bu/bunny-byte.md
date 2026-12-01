---
harness_id: bunny-byte
project_name: Bunny Byte
repository: https://github.com/LISAooo1234/Bunny-Byte
review_ref: 2506c0c0ecb05a0784601b7fac8e35d02a4385a6
reviewed_at: 2026-12-01
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: A
autonomy_s3: A
autonomy_s3_star: A
autonomy_s4: A
autonomy_s5: P
---

# Bunny Byte

## Review boundary

- System in focus: one installed Bunny Byte coding session, its core runtime, directly managed children and optional review/skill-maintenance actors.
- Purpose and identity: execute user-authorized repository work with inspectable changes, evidence-backed completion and recoverability.
- Relevant environment: user requests, repository files and tests, project policies, provider/model responses, tool outputs, dependencies and later project tasks.
- Standard-distribution boundary: Python package and bunny CLI, including REPL/TUI, headless, goal, worker, critic and skill-evolution modes.
- Credited operating / distribution surfaces: installed CLI entry, core runtime, worker tools, policy and permission machinery, optional critic/goal evaluator, interactive policy-change guard, first-party skill evolution.
- Adjacent first-party surfaces excluded from ownership: benchmarks, acceptance tests, repository development instructions, CI/release and maintainer governance.
- First-party operating / deployment modes considered: interactive, headless, background workers, enabled critic or goal review, interactive skill evolution and guarded policy changes.
- Recursion level: session/workspace harness and its direct operational children, not the upstream developer organization or an entire customer enterprise.
- Reviewed revision: 2506c0c0ecb05a0784601b7fac8e35d02a4385a6
- Observation date: 2026-12-01
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The packaged CLI provides a model-driven iterative runtime, local tools and session/run persistence. Child runtimes share the repository root and cost meter but have separate session histories and bounded tool profiles. A parent can spawn, continue or stop workers. Runtime checks and optional model review return evidence into the main loop. Interactive skill evolution can turn project experience into later reusable operational capabilities. Guards prevent unapproved control-plane changes. See [pyproject.toml L40](https://github.com/LISAooo1234/Bunny-Byte/blob/2506c0c0ecb05a0784601b7fac8e35d02a4385a6/pyproject.toml#L40), [bunnybyte/core/engine_turn.py L94-L172](https://github.com/LISAooo1234/Bunny-Byte/blob/2506c0c0ecb05a0784601b7fac8e35d02a4385a6/bunnybyte/core/engine_turn.py#L94-L172), [bunnybyte/core/worker_runtime.py L8-L51](https://github.com/LISAooo1234/Bunny-Byte/blob/2506c0c0ecb05a0784601b7fac8e35d02a4385a6/bunnybyte/core/worker_runtime.py#L8-L51), [docs/configuration.md L127-L156](https://github.com/LISAooo1234/Bunny-Byte/blob/2506c0c0ecb05a0784601b7fac8e35d02a4385a6/docs/configuration.md#L127-L156).

## Operational model

The main coding actor directly performs repository work; spawned workers produce separate investigation or scoped modification outcomes with their own model loop. The main agent also exercises worker coordination and commitment control. Runtime machinery persists and enforces those choices. Separate model calls can challenge claimed completion, and separate learning actors propose and judge future reusable skills. The interactive user retains ultimate authority over changes to durable project behavior/policy.

## S1 — Operations

- State: A
- Function: transform a repository task into file changes, investigation, tool actions and an answer.
- Disturbance / variety regulated: changing files, command errors, user goals and tool observations.
- Decisive decision or feedback right: select actions, use results to revise subsequent actions, and produce the operational answer.
- Decision owner: the model-driven main agent and, where spawned, bounded worker agents.
- Supporting / enforcement mechanisms: prompt construction, model provider, tool registry and permission checker, persistence, stall and budget limits.
- Closure path: tool observations return to the turn loop before subsequent model calls; final answer and evidence are recorded.
- Boundary reachability: the packaged bunny CLI invokes the runtime without developer construction of the decision/action/observation loop; workers instantiate the same runtime.
- Why this is / is not agent-owned: removing the model-driven actor leaves enforcement/storage but no discretionary selection of repository actions.
- Evidence: [bunnybyte/core/engine_turn.py L94-L172](https://github.com/LISAooo1234/Bunny-Byte/blob/2506c0c0ecb05a0784601b7fac8e35d02a4385a6/bunnybyte/core/engine_turn.py#L94-L172); [bunnybyte/core/engine_turn.py L367-L459](https://github.com/LISAooo1234/Bunny-Byte/blob/2506c0c0ecb05a0784601b7fac8e35d02a4385a6/bunnybyte/core/engine_turn.py#L367-L459); [bunnybyte/core/worker_runtime.py L8-L51](https://github.com/LISAooo1234/Bunny-Byte/blob/2506c0c0ecb05a0784601b7fac8e35d02a4385a6/bunnybyte/core/worker_runtime.py#L8-L51).
- Basis: structural.
- Confidence: high.
- Caveats: bounded by permissions and configured step/cost limits.

## S2 — Coordination

- State: A
- Function: constrain concurrent work on the same repository by assigning bounded write territories and read-only investigation modes.
- Disturbance / variety regulated: inter-worker and main/worker conflicting workspace mutations.
- Decisive decision or feedback right: the coordinating model chooses scope and worker mode at spawn, and whether to continue an existing child after its result.
- Decision owner: main agent; worker scope restriction is enforced by deterministic runtime.
- Supporting / enforcement mechanisms: write_scope arguments, read-only Explore profile, path checking, worker session records and completion notifications.
- Closure path: out-of-scope writes are rejected and child results return into main session; main agent can adapt subsequent scoped work.
- Boundary reachability: agent, send_message and task_stop are first-party model tools, with child runtime scopes and permissions wired in supported worker modes.
- Why this is / is not agent-owned: runtime does not select which repository territory to assign to each child; the agent selects scope and can adjust future work.
- Distinct S1 units: main coding actor and separately running scoped write-capable worker(s), each producing local repository outcomes.
- Inter-S1 disturbance: independent workers share the repository root; concurrent filesystem changes can interfere, including documented hook/snapshot interference.
- Attenuating coordination relation: agent-selected write_scope and read-only child modes restrict worker mutation territories rather than relying only on messaging.
- Feedback into subsequent S1 behaviour: denied writes constrain the child loop; worker completion/artifact notifications enter main history, after which the main actor can continue or assign different scopes.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: path-specific restrictions attenuate a concrete shared-workspace interference path.
- Evidence: [bunnybyte/tools/agents.py L7-L72](https://github.com/LISAooo1234/Bunny-Byte/blob/2506c0c0ecb05a0784601b7fac8e35d02a4385a6/bunnybyte/tools/agents.py#L7-L72); [bunnybyte/core/worker_runtime.py L8-L49](https://github.com/LISAooo1234/Bunny-Byte/blob/2506c0c0ecb05a0784601b7fac8e35d02a4385a6/bunnybyte/core/worker_runtime.py#L8-L49); [bunnybyte/core/permissions.py L35-L91](https://github.com/LISAooo1234/Bunny-Byte/blob/2506c0c0ecb05a0784601b7fac8e35d02a4385a6/bunnybyte/core/permissions.py#L35-L91); [bunnybyte/core/worker_execution.py L27-L66](https://github.com/LISAooo1234/Bunny-Byte/blob/2506c0c0ecb05a0784601b7fac8e35d02a4385a6/bunnybyte/core/worker_execution.py#L27-L66); [bunnybyte/core/engine.py L32-L52](https://github.com/LISAooo1234/Bunny-Byte/blob/2506c0c0ecb05a0784601b7fac8e35d02a4385a6/bunnybyte/core/engine.py#L32-L52); [docs/hooks.md L59](https://github.com/LISAooo1234/Bunny-Byte/blob/2506c0c0ecb05a0784601b7fac8e35d02a4385a6/docs/hooks.md#L59).
- Basis: structural.
- Confidence: medium.
- Caveats: scopes are not globally checked for overlap; main actor is not restricted by child scope, and hooks/MCP may bypass path scopes. Bounded coordination, not conflict-free concurrency.

## S3 — Inside-and-now control

- State: A
- Function: supervise current commitments of the session's active worker portfolio and intervene in worker execution.
- Disturbance / variety regulated: failed or stalled child work, changing commitments, unnecessary continuing work within the shared session.
- Decisive decision or feedback right: choose whether to continue, stop or launch scoped workers in response to known assignments and returned outcomes.
- Decision owner: main coordinating agent in first-party worker mode.
- Supporting / enforcement mechanisms: worker registry, shared cost meter, status and artifact notifications, stop-request execution, fixed step/budget limits.
- Closure path: stop invokes child abort; continued work resumes the same idle child context; completion/failure notifications enter main model history.
- Boundary reachability: native agent tools connect to the WorkerManager, which creates child runtimes and supplies notifications during the main turn.
- Why this is / is not agent-owned: without the main actor, limits and stop mechanics remain but the choice of which current commitment to discontinue or continue is not made by those mechanisms.
- Whole-system current view: at this session recursion main actor has its current task and launched worker IDs/assignments from tool calls, completed/failed status, preview, usage and artifact notifications. Registry maintains worker records; human UI sees aggregate status.
- Current-control decision scope: bounded session-wide work commitments and intervention across child runs; not autonomous revision of the externally configured monetary budget.
- Evidence: [bunnybyte/core/worker_manager.py L38-L79](https://github.com/LISAooo1234/Bunny-Byte/blob/2506c0c0ecb05a0784601b7fac8e35d02a4385a6/bunnybyte/core/worker_manager.py#L38-L79); [bunnybyte/core/worker_manager.py L112-L172](https://github.com/LISAooo1234/Bunny-Byte/blob/2506c0c0ecb05a0784601b7fac8e35d02a4385a6/bunnybyte/core/worker_manager.py#L112-L172); [bunnybyte/core/worker_runtime.py L40-L45](https://github.com/LISAooo1234/Bunny-Byte/blob/2506c0c0ecb05a0784601b7fac8e35d02a4385a6/bunnybyte/core/worker_runtime.py#L40-L45); [bunnybyte/core/worker_notifications.py L6-L38](https://github.com/LISAooo1234/Bunny-Byte/blob/2506c0c0ecb05a0784601b7fac8e35d02a4385a6/bunnybyte/core/worker_notifications.py#L6-L38); [bunnybyte/core/engine_turn.py L137-L159](https://github.com/LISAooo1234/Bunny-Byte/blob/2506c0c0ecb05a0784601b7fac8e35d02a4385a6/bunnybyte/core/engine_turn.py#L137-L159); [bunnybyte/tools/agents.py L64-L81](https://github.com/LISAooo1234/Bunny-Byte/blob/2506c0c0ecb05a0784601b7fac8e35d02a4385a6/bunnybyte/tools/agents.py#L64-L81).
- Basis: structural.
- Confidence: medium.
- Caveats: no complete real-time model-side resource optimization dashboard established; credit limited to direct worker commitment/control loop. User steering and abort exist but no distinct sufficiently evidenced parent whole-system current-control mode is credited.

## S3* — Complementary audit

- State: A
- Function: challenge the operational actor's completion claim using complementary direct artifact inspection after ordinary verification.
- Disturbance / variety regulated: plausible but unsupported or incorrect completion claims even when routine checks pass.
- Decisive decision or feedback right: independently prompted reviewer model raises evidence-backed objections to candidate final answer/diff.
- Decision owner: optional critic model call, or goal evaluator in enabled goal mode; gating machinery transports judgment.
- Supporting / enforcement mechanisms: shadow-tree snapshots, disk reads, redaction, reviewer prompt, bounded objections and repair retries.
- Closure path: critic objections recorded as tool feedback cause main turn to continue; enabled goal reviewer veto can trigger another goal round after a passing check.
- Boundary reachability: first-party configuration enables critic or goal evaluator, including a separate provider profile without custom reviewer composition.
- Why this is / is not agent-owned: review judgment is model-generated against independent artifact input, rather than deterministic verdict parsing or producer self-report.
- Claim being audited: whether proposed completion meets user objective and project rules.
- Ordinary reporting path: main model final answer and routine verification receipts.
- Complementary access path: independently acquired shadow diff or current changed-file contents and separate bounded review call.
- Independence boundary: fresh prompt and separately configurable provider/client; critic is not a continuation of producer's conversation, but may use same underlying model and has bounded evidence.
- Who acts on findings: main operational actor receives objections and repairs; runtime returns control into turn/goal loop.
- Evidence: [bunnybyte/core/critic_gate.py L36-L80](https://github.com/LISAooo1234/Bunny-Byte/blob/2506c0c0ecb05a0784601b7fac8e35d02a4385a6/bunnybyte/core/critic_gate.py#L36-L80); [bunnybyte/core/critic_gate.py L87-L180](https://github.com/LISAooo1234/Bunny-Byte/blob/2506c0c0ecb05a0784601b7fac8e35d02a4385a6/bunnybyte/core/critic_gate.py#L87-L180); [bunnybyte/core/engine_turn.py L432-L440](https://github.com/LISAooo1234/Bunny-Byte/blob/2506c0c0ecb05a0784601b7fac8e35d02a4385a6/bunnybyte/core/engine_turn.py#L432-L440); [bunnybyte/core/goal_review.py L110-L158](https://github.com/LISAooo1234/Bunny-Byte/blob/2506c0c0ecb05a0784601b7fac8e35d02a4385a6/bunnybyte/core/goal_review.py#L110-L158); [bunnybyte/core/goal.py L261-L279](https://github.com/LISAooo1234/Bunny-Byte/blob/2506c0c0ecb05a0784601b7fac8e35d02a4385a6/bunnybyte/core/goal.py#L261-L279); [docs/configuration.md L127-L156](https://github.com/LISAooo1234/Bunny-Byte/blob/2506c0c0ecb05a0784601b7fac8e35d02a4385a6/docs/configuration.md#L127-L156).
- Basis: structural.
- Confidence: high.
- Caveats: optional, fail-open on provider or malformed review, clipped evidence and budgets limit coverage.

## S4 — Outside-and-then intelligence

- State: A
- Function: turn evidence of project/user-environment task classes into prospective reusable operational capabilities, with independent proposal review and promotion.
- Disturbance / variety regulated: recurring project needs or environmental task patterns not covered by current skill repertoire.
- Decisive decision or feedback right: proposal actor judges whether an environment-facing completed workflow is reusable beyond that task; review actor decides accept/reject/revise against existing capabilities.
- Decision owner: isolated skill proposal and review agents; runtime enforces threshold and promotion.
- Supporting / enforcement mechanisms: completed turn selection, event history, project skill inventory, proposal quality gate, evidence files, skill refresh and prompt hints.
- Closure path: accepted new skill is written into project skills and refreshed into runtime; later operational prompts expose skill for use.
- Boundary reachability: skill-evolution manager is constructed in runtime and called after completed turn; supported interactive model-client-factory mode enables isolated agents and promotion.
- Why this is / is not agent-owned: agents select prospective workflow and decide necessity; deterministic code persists and refreshes accepted capability.
- External distinction: task history includes user requirements and observed tool/project results, with transient environment failures and one-off tasks explicitly filtered out.
- Future / prospective distinction: proposal must be class-level and reusable, with trigger conditions, when not to use it and future verification steps; not merely storing previous answer.
- Adaptation option generated: new reusable project skill judged against existing skill landscape.
- Path back into current capability / S3: accepted skill promoted into .bunnybyte/skills, refresh_skills rebuilds discovered skill inventory and runtime prefix for future tasks.
- Evidence: [bunnybyte/core/skill_evolution.py L50-L140](https://github.com/LISAooo1234/Bunny-Byte/blob/2506c0c0ecb05a0784601b7fac8e35d02a4385a6/bunnybyte/core/skill_evolution.py#L50-L140); [bunnybyte/core/skill_evolution.py L317-L429](https://github.com/LISAooo1234/Bunny-Byte/blob/2506c0c0ecb05a0784601b7fac8e35d02a4385a6/bunnybyte/core/skill_evolution.py#L317-L429); [bunnybyte/core/skill_evolution.py L521-L549](https://github.com/LISAooo1234/Bunny-Byte/blob/2506c0c0ecb05a0784601b7fac8e35d02a4385a6/bunnybyte/core/skill_evolution.py#L521-L549); [bunnybyte/core/runtime.py L575-L603](https://github.com/LISAooo1234/Bunny-Byte/blob/2506c0c0ecb05a0784601b7fac8e35d02a4385a6/bunnybyte/core/runtime.py#L575-L603); [bunnybyte/core/engine_turn.py L490-L495](https://github.com/LISAooo1234/Bunny-Byte/blob/2506c0c0ecb05a0784601b7fac8e35d02a4385a6/bunnybyte/core/engine_turn.py#L490-L495).
- Basis: structural.
- Confidence: medium.
- Caveats: narrow adaptation to recurring user/project task classes; no claim of external market forecasting or general strategic planning. Headless/unsupported modes can disable this loop.

## S5 — Policy and identity

- State: P
- Function: retain legitimate operator authority over durable rules and configuration governing agent's future behavior, particularly unrequested changes to its own governing constraints.
- Disturbance / variety regulated: repository instructions or tool actions attempting to alter agent's long-lived policy without operator authorization.
- Decisive decision or feedback right: authorize or reject proposed change to governing project rules or agent configuration in protected mode.
- Decision owner: legitimate workspace operator, not agent proposing change.
- Supporting / enforcement mechanisms: classification of policy-bearing files, trusted configuration precedence, named user request checks, interactive confirmation, blocking or restoring unauthorized changes, project rule reload and prefix injection.
- Closure path: policy-changing write allowed only on relevant authorization; rejected/unconfirmed edits blocked or restored; approved durable rule changes loaded into subsequent prompts.
- Boundary reachability: guard and project rule loader wired into first-party permission and prompt paths; interactive guard mode supplies user confirmation.
- Why this is / is not agent-owned: agent can propose policy changes, but cannot independently authorize unrequested protected change in guarded mode. Internal skill promotion and ordinary permissions do not establish agent-owned ultimate policy.
- Identity / ultimate-policy issue: who may redefine agent's durable operating rules and configuration, including attempts to weaken the guard itself.
- Ultimate authority in each claimed mode: workspace operator in guarded interactive mode; no internal autonomous ultimate-policy owner established.
- Return-to-operation path: operator decision permits or denies durable rule edit; subsequent runtime workspace/prefix refresh reads governing rules, or prior rules remain.
- Evidence: [bunnybyte/core/control_plane.py L1-L61](https://github.com/LISAooo1234/Bunny-Byte/blob/2506c0c0ecb05a0784601b7fac8e35d02a4385a6/bunnybyte/core/control_plane.py#L1-L61); [bunnybyte/core/control_plane.py L174-L216](https://github.com/LISAooo1234/Bunny-Byte/blob/2506c0c0ecb05a0784601b7fac8e35d02a4385a6/bunnybyte/core/control_plane.py#L174-L216); [bunnybyte/core/control_watch.py L309-L344](https://github.com/LISAooo1234/Bunny-Byte/blob/2506c0c0ecb05a0784601b7fac8e35d02a4385a6/bunnybyte/core/control_watch.py#L309-L344); [bunnybyte/core/project_rules.py L35-L81](https://github.com/LISAooo1234/Bunny-Byte/blob/2506c0c0ecb05a0784601b7fac8e35d02a4385a6/bunnybyte/core/project_rules.py#L35-L81); [bunnybyte/core/runtime.py L585-L628](https://github.com/LISAooo1234/Bunny-Byte/blob/2506c0c0ecb05a0784601b7fac8e35d02a4385a6/bunnybyte/core/runtime.py#L585-L628); [bunnybyte/core/runtime_context.py L177](https://github.com/LISAooo1234/Bunny-Byte/blob/2506c0c0ecb05a0784601b7fac8e35d02a4385a6/bunnybyte/core/runtime_context.py#L177).
- Basis: structural.
- Confidence: medium.
- Caveats: only durable behavior/policy edits qualify, not ordinary tool approval. Warn/off modes, explicit user mentions, and internal skill/memory exceptions limit enforcement; no enterprise-wide or upstream-project governance is inferred.

## Distributed OSS parent arrangement

Operator path concerns a single installed workspace/session and durable policy. Upstream maintainers and contributors are outside reviewed runtime.

## Self-hosted and non-human modes

Local interactive operation supports guarded operator policy decisions; headless execution can lack human confirmer. Critic, goal review and background skill evolution are configuration-dependent first-party modes.

## Recursion

Worker child runtimes are recursively constructed with separate session state and bounded tools and share parent workspace/cost meter. No full six-function profile claimed for children.

## Variety and escalation

Tool observations, scope enforcement, user steering, stop controls, provider failures, verification and critic feedback absorb distinct varieties. Cost/step limits and policy guards constrain operation; a blocked unrequested policy change can be referred to operator. No separate algedonic channel asserted.

## Evidence gaps

Static source inspection only; no live provider call, worker contention experiment, critic effectiveness test, long-running learning trial or independent secondary semantic assessment executed. S2/S3 credit limited to supported worker-mode paths and not a general multi-workspace scheduler. S4 bounded to project/user task-class adaptation. S5 parent credit depends on guarded durable policy changes, not generic task approvals. Optional modes and guard limitations recorded above.
