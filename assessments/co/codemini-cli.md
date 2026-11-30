---
harness_id: codemini-cli
project_name: Codemini CLI
repository: https://github.com/havingautism/Codemini-CLI
review_ref: 8392bb7a1a9c9b43de6415ee2e0a14af0a81a80c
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
autonomy_s4: A(P)
autonomy_s5: —
---

# Codemini CLI

## Review boundary

- System in focus: One installed Codemini project runtime, including supported Crew, specification and cross-session learning modes.
- Purpose and identity: Deliver coding, repository research and reviewed changes through the terminal or bundled web interface.
- Relevant environment: Node.js, project and Git worktrees, configured model gateway, operator controls and persisted local session, skill and memory data.
- Standard-distribution boundary: Packaged CLI with chat/run entry points and tool loop, first-party Crew missions and workers, specification handoff, memory consolidation and skill installation.
- Credited operating / distribution surfaces: Workspace coding and review actors, Crew mission ledger and scoped worktrees, operator-controlled specification execution, memory and skill feedback paths.
- Adjacent first-party surfaces excluded from ownership: External gateway internals, optional remote evaluator providers, package/release workflows, documentation examples and tests.
- First-party operating / deployment modes considered: Direct coding, Crew coordination with build, survey and reviewer runs, operator-gated specification workflow, memory consolidation and operator-approved skill reflection.
- Recursion level: One project and its live Crew portfolio. Learning returns to later sessions in the same installed runtime.
- Reviewed revision: 8392bb7a1a9c9b43de6415ee2e0a14af0a81a80c
- Observation date: 2026-11-30
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The CLI dispatches chat, run, web and control entry points. The chat runtime invokes the common model/tool loop and passes the workspace and session state. Crew adds a model coordinator and independently executing scoped branches, with status and completion events on a persistent ledger. Separate reviewer results bind to worker commits. A model-backed memory evaluator and operator-approved skill authoring feed future sessions.

[src/cli.js](https://github.com/havingautism/Codemini-CLI/blob/8392bb7a1a9c9b43de6415ee2e0a14af0a81a80c/src/cli.js#L31-L67) · [src/core/chat-runtime.js](https://github.com/havingautism/Codemini-CLI/blob/8392bb7a1a9c9b43de6415ee2e0a14af0a81a80c/src/core/chat-runtime.js#L6415-L6475) · [src/core/chat-runtime.js](https://github.com/havingautism/Codemini-CLI/blob/8392bb7a1a9c9b43de6415ee2e0a14af0a81a80c/src/core/chat-runtime.js#L4977-L5027) · [src/core/chat-runtime.js](https://github.com/havingautism/Codemini-CLI/blob/8392bb7a1a9c9b43de6415ee2e0a14af0a81a80c/src/core/chat-runtime.js#L8050-L8104) · [src/core/crew-worker-run.js](https://github.com/havingautism/Codemini-CLI/blob/8392bb7a1a9c9b43de6415ee2e0a14af0a81a80c/src/core/crew-worker-run.js#L182-L224) · [src/core/chat-runtime.js](https://github.com/havingautism/Codemini-CLI/blob/8392bb7a1a9c9b43de6415ee2e0a14af0a81a80c/src/core/chat-runtime.js#L9020-L9055)

## Operational model

The direct coding model and separately dispatched Crew build agents produce project changes, with read-only survey agents supplying evidence. The coordinator manages current missions and decides how to handle conflicting work. A distinct reviewer can challenge a claimed completion and prevent landing. The specification mode separately lets the operator authorize the whole requested implementation.

## S1 — Operations

- State: A
- Function: Produce code, investigation or scoped implementation outcomes from an installed project workspace.
- Disturbance / variety regulated: Unexpected repository state, tool results, blocked requests and worker handoffs.
- Decisive decision or feedback right: Choose tools or worker work, interpret outcomes and choose when to return or submit work.
- Decision owner: The model in the packaged coding agent and native Crew worker loops.
- Supporting / enforcement mechanisms: Tool registry, gateway adapter, task scopes, worktrees, approvals, persistent sessions and status receipts.
- Closure path: Tool results, errors and blocked calls are written into model messages. Crew contributions enter the ledger through explicit scoped mission submission.
- Boundary reachability: CLI chat/run routes reach the packaged chat and model loop. Crew child execution launches runSubAgentTask wired to the same runtime facilities.
- Why this is / is not agent-owned: The model decides the workspace actions and next steps. Runtime checks enforce their bounds.
- Evidence: [src/cli.js](https://github.com/havingautism/Codemini-CLI/blob/8392bb7a1a9c9b43de6415ee2e0a14af0a81a80c/src/cli.js#L31-L67) · [src/core/chat-runtime.js](https://github.com/havingautism/Codemini-CLI/blob/8392bb7a1a9c9b43de6415ee2e0a14af0a81a80c/src/core/chat-runtime.js#L6434-L6468) · [src/core/agent-loop.js](https://github.com/havingautism/Codemini-CLI/blob/8392bb7a1a9c9b43de6415ee2e0a14af0a81a80c/src/core/agent-loop.js#L1928-L1969) · [src/core/crew-worker-run.js](https://github.com/havingautism/Codemini-CLI/blob/8392bb7a1a9c9b43de6415ee2e0a14af0a81a80c/src/core/crew-worker-run.js#L182-L224) · [src/core/crew-missions.js](https://github.com/havingautism/Codemini-CLI/blob/8392bb7a1a9c9b43de6415ee2e0a14af0a81a80c/src/core/crew-missions.js#L332-L409)
- Basis: structural
- Confidence: high
- Caveats: Source inspection at the pinned revision.

## S2 — Coordination

- State: A
- Function: Coordinate overlapping commitments across separate Crew build worktrees and repair interference before landing.
- Disturbance / variety regulated: Two live missions can claim overlapping files. Landing an earlier result can also invalidate another worker's base.
- Decisive decision or feedback right: Split scopes or declare dependencies after the overlap response, and choose how to rebase, resume or reassign affected work.
- Decision owner: The coding-model coordinator acting through Crew tools.
- Supporting / enforcement mechanisms: Scoped worktree allocation, persistent mission links, overlap checks, stale-base gate and Git rebase/merge.
- Closure path: An overlap is returned with both scopes and the choice between a split and ordering. Rebase conflict clears prior review and returns affected paths. The coordinator dispatches a repair or changes the mission plan, and the replacement work returns through review and landing.
- Boundary reachability: Crew mode exposes crew_plan and crew_rebase to the model. The chat runtime wires the latter to the live project's workers and worktrees.
- Why this is / is not agent-owned: The runtime detects and blocks interference. The coordinator chooses changed scopes, dependency order or worker repair and gives that choice effect through the shipped tools.
- Evidence: [src/core/crew-missions.js](https://github.com/havingautism/Codemini-CLI/blob/8392bb7a1a9c9b43de6415ee2e0a14af0a81a80c/src/core/crew-missions.js#L169-L255) · [src/core/tools.js](https://github.com/havingautism/Codemini-CLI/blob/8392bb7a1a9c9b43de6415ee2e0a14af0a81a80c/src/core/tools.js#L6525-L6540) · [src/core/chat-runtime.js](https://github.com/havingautism/Codemini-CLI/blob/8392bb7a1a9c9b43de6415ee2e0a14af0a81a80c/src/core/chat-runtime.js#L4989-L5015) · [src/core/crew-rebase.js](https://github.com/havingautism/Codemini-CLI/blob/8392bb7a1a9c9b43de6415ee2e0a14af0a81a80c/src/core/crew-rebase.js#L186-L208) · [src/core/crew-land.js](https://github.com/havingautism/Codemini-CLI/blob/8392bb7a1a9c9b43de6415ee2e0a14af0a81a80c/src/core/crew-land.js#L93-L98) · [src/core/crew-worktree.js](https://github.com/havingautism/Codemini-CLI/blob/8392bb7a1a9c9b43de6415ee2e0a14af0a81a80c/src/core/crew-worktree.js#L122-L140)
- Basis: structural
- Confidence: moderate
- Caveats: Source inspection at the pinned revision.
- Distinct S1 units: Separately launched build agents with independent worktrees and mission outcomes.
- Inter-S1 disturbance: Overlapping path claims and a previously landed mission changing the base for another pending contribution.
- Attenuating coordination relation: Scope overlap or stale base blocks progress, and the coordinator chooses a dependency/path revision or a worker rebase and repair.
- Feedback into subsequent S1 behaviour: The returned conflicting paths or required new base become a revised plan or a concrete resumed assignment, recorded in the same mission flow.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The paths and base checks are tied to interference among independently executing writers and have a model-selectable correction path.

## S3 — Inside-and-now control

- State: A(P)
- Function: Regulate current project commitments and choose what work proceeds or is integrated.
- Disturbance / variety regulated: An active mission may become blocked, stale, in conflict with project priorities or unfit to land.
- Decisive decision or feedback right: In Crew, choose which commitments to abandon, dispatch, rebase, or land. In specification mode, decide which whole implementation proposal to authorize.
- Decision owner: The model coordinator in Crew. The project operator in the distinct pending-spec mode.
- Supporting / enforcement mechanisms: Live mission and worker roster, queued wakes, worktree ledger, status tools and persisted spec approval.
- Closure path: Coordinator decisions change mission/worker state and the base workspace when landed. The operator's approved specification becomes the next implementation submission.
- Boundary reachability: The shipped chat runtime attaches Crew status and effectors when enabled. Structured spec actions reach approvePendingSpec and implementation dispatch.
- Why this is / is not agent-owned: Crew contains a model-selectable whole-portfolio control mode. The separate spec approval supplies a whole-current commitment decision to the operator.
- Evidence: [src/core/tools.js](https://github.com/havingautism/Codemini-CLI/blob/8392bb7a1a9c9b43de6415ee2e0a14af0a81a80c/src/core/tools.js#L6525-L6602) · [src/core/crew-missions.js](https://github.com/havingautism/Codemini-CLI/blob/8392bb7a1a9c9b43de6415ee2e0a14af0a81a80c/src/core/crew-missions.js#L169-L185) · [src/core/chat-runtime.js](https://github.com/havingautism/Codemini-CLI/blob/8392bb7a1a9c9b43de6415ee2e0a14af0a81a80c/src/core/chat-runtime.js#L4989-L5015) · [src/core/chat-runtime.js](https://github.com/havingautism/Codemini-CLI/blob/8392bb7a1a9c9b43de6415ee2e0a14af0a81a80c/src/core/chat-runtime.js#L8050-L8104) · [src/core/chat-runtime.js](https://github.com/havingautism/Codemini-CLI/blob/8392bb7a1a9c9b43de6415ee2e0a14af0a81a80c/src/core/chat-runtime.js#L8881-L8953) · [src/core/chat-runtime.js](https://github.com/havingautism/Codemini-CLI/blob/8392bb7a1a9c9b43de6415ee2e0a14af0a81a80c/src/core/chat-runtime.js#L8986-L9006)
- Basis: structural
- Confidence: moderate
- Caveats: Source inspection at the pinned revision.
- Whole-system current view: Crew status exposes active workers, in-flight and pending events and live mission state. The pending spec view represents the whole implementation commitment in its supported mode.
- Current-control decision scope: Proceed, abandon, repair or integrate current Crew commitments, or authorize the whole pending project specification.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Crew coordinator model | Live status, completion, review or conflict outcome | Choose abandonment, dispatch, rebase or landing, which changes the mission ledger or base workspace. | [src/core/tools.js](https://github.com/havingautism/Codemini-CLI/blob/8392bb7a1a9c9b43de6415ee2e0a14af0a81a80c/src/core/tools.js#L6525-L6602) · [src/core/chat-runtime.js](https://github.com/havingautism/Codemini-CLI/blob/8392bb7a1a9c9b43de6415ee2e0a14af0a81a80c/src/core/chat-runtime.js#L4989-L5015) · [src/core/chat-runtime.js](https://github.com/havingautism/Codemini-CLI/blob/8392bb7a1a9c9b43de6415ee2e0a14af0a81a80c/src/core/chat-runtime.js#L8050-L8104) |
| Parent (`P`) | Project operator | Pending implementation specification brought to a structured approval action | Approval dispatches the accepted spec into the implementation loop and returns updated session state. | [src/core/chat-runtime.js](https://github.com/havingautism/Codemini-CLI/blob/8392bb7a1a9c9b43de6415ee2e0a14af0a81a80c/src/core/chat-runtime.js#L8881-L8953) · [src/core/chat-runtime.js](https://github.com/havingautism/Codemini-CLI/blob/8392bb7a1a9c9b43de6415ee2e0a14af0a81a80c/src/core/chat-runtime.js#L8986-L9006) |

## S3* — Complementary audit

- State: A
- Function: Independently examine a Crew worker's claimed deliverable before its commit may land.
- Disturbance / variety regulated: A worker may claim completion despite defects, off-scope edits or a stale handoff.
- Decisive decision or feedback right: Return a binding pass or failure with findings on the independently resolved commit and diff.
- Decision owner: The separate Crew reviewer model run.
- Supporting / enforcement mechanisms: Scoped read-only role, Git artifact selection, verdict schema, exact-commit review record and landing check.
- Closure path: A negative verdict updates the receipt and can reopen the mission, returning findings to the coordinator. Landing checks for passing evidence on the current worker commit.
- Boundary reachability: The model dispatches an explicit review of a completed worker, and chat constructs a separate reviewer run with the submitted worker's actual artifact.
- Why this is / is not agent-owned: The distinct model decides what the raw changes show and emits the verdict. The runtime records it and applies the gate.
- Evidence: [src/core/crew-worktree.js](https://github.com/havingautism/Codemini-CLI/blob/8392bb7a1a9c9b43de6415ee2e0a14af0a81a80c/src/core/crew-worktree.js#L143-L160) · [src/core/crew-worktree.js](https://github.com/havingautism/Codemini-CLI/blob/8392bb7a1a9c9b43de6415ee2e0a14af0a81a80c/src/core/crew-worktree.js#L208-L248) · [src/core/chat-runtime.js](https://github.com/havingautism/Codemini-CLI/blob/8392bb7a1a9c9b43de6415ee2e0a14af0a81a80c/src/core/chat-runtime.js#L5275-L5354) · [src/core/crew-worker-run.js](https://github.com/havingautism/Codemini-CLI/blob/8392bb7a1a9c9b43de6415ee2e0a14af0a81a80c/src/core/crew-worker-run.js#L182-L224) · [src/core/crew-worker-run.js](https://github.com/havingautism/Codemini-CLI/blob/8392bb7a1a9c9b43de6415ee2e0a14af0a81a80c/src/core/crew-worker-run.js#L305-L321) · [src/core/crew-store.js](https://github.com/havingautism/Codemini-CLI/blob/8392bb7a1a9c9b43de6415ee2e0a14af0a81a80c/src/core/crew-store.js#L328-L347) · [src/core/crew-land.js](https://github.com/havingautism/Codemini-CLI/blob/8392bb7a1a9c9b43de6415ee2e0a14af0a81a80c/src/core/crew-land.js#L139-L177)
- Basis: structural
- Confidence: moderate
- Caveats: Source inspection at the pinned revision.
- Claim being audited: A specific completed Crew mission's clean worktree commit is ready to integrate.
- Ordinary reporting path: Worker self-submission and stored handoff text.
- Complementary access path: The distinct reviewer receives the resolved Git commit, its diff to the recorded base and access to the scoped worktree.
- Independence boundary: A separate reviewer context and role owns structured judgment. Its workspace observation is bound to an exact commit and the role does not implement fixes.
- Who acts on findings: The native record and landing gate withhold merge. The coordinator receives the result and can order another worker shift.

## S4 — Outside-and-then intelligence

- State: A(P)
- Function: Convert evidence about the project and tool environment into reusable operating knowledge or skills for future work.
- Disturbance / variety regulated: Prior sessions expose recurring tool failures, conventions and lessons that future work would otherwise rediscover.
- Decisive decision or feedback right: A model evaluator chooses what held-out observations become durable memory. In reflection, the operator chooses what proposed new skill becomes installed.
- Decision owner: Model evaluator in consolidation. The operator owns adoption in the distinct reflect approval mode.
- Supporting / enforcement mechanisms: Observation inbox, dry-run modes, persisted memory, retrieval/bootstrap, reflect candidates and skill registry.
- Closure path: Model-approved entries are promoted into persisted scoped memory and read into later prompts. An approved reflect candidate is written as a skill, loaded and made available in the command set.
- Boundary reachability: The stock runtime exposes dream consolidation and threshold-triggered execution, and handles explicit reflect draft approval.
- Why this is / is not agent-owned: Model judgment decides what durable capability guidance is worth reusing. The separate skill workflow reserves admission to the operator.
- Evidence: [src/core/agent-loop.js](https://github.com/havingautism/Codemini-CLI/blob/8392bb7a1a9c9b43de6415ee2e0a14af0a81a80c/src/core/agent-loop.js#L763-L790) · [src/core/dream-consolidate.js](https://github.com/havingautism/Codemini-CLI/blob/8392bb7a1a9c9b43de6415ee2e0a14af0a81a80c/src/core/dream-consolidate.js#L270-L331) · [src/core/dream-evaluator.js](https://github.com/havingautism/Codemini-CLI/blob/8392bb7a1a9c9b43de6415ee2e0a14af0a81a80c/src/core/dream-evaluator.js#L106-L154) · [src/core/memory-prompt.js](https://github.com/havingautism/Codemini-CLI/blob/8392bb7a1a9c9b43de6415ee2e0a14af0a81a80c/src/core/memory-prompt.js#L91-L150) · [src/core/chat-runtime.js](https://github.com/havingautism/Codemini-CLI/blob/8392bb7a1a9c9b43de6415ee2e0a14af0a81a80c/src/core/chat-runtime.js#L8378-L8397) · [src/core/chat-runtime.js](https://github.com/havingautism/Codemini-CLI/blob/8392bb7a1a9c9b43de6415ee2e0a14af0a81a80c/src/core/chat-runtime.js#L9009-L9055)
- Basis: structural
- Confidence: moderate
- Caveats: The finding is confined to reusable behavior through persisted lessons and skill activation. It does not establish self-modification of the binary or evaluator quality.
- External distinction: Observed project conventions, user evidence and tool/project failures enter the learning inbox from operating sessions.
- Future / prospective distinction: Evaluate a candidate for reusable benefit in later work, separately from immediate error recovery.
- Adaptation option generated: Promote/refine a scoped durable lesson or derive a reusable project/global skill candidate.
- Path back into current capability / S3: Persisted memories are rendered into later model requests. Approved skill material is written and reloaded into the installed runtime.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Memory evaluator model | Consolidation of previously captured environment and session observations | Apply keep/scope/content decisions to persistent records used by later memory bootstrap and recall. | [src/core/dream-evaluator.js](https://github.com/havingautism/Codemini-CLI/blob/8392bb7a1a9c9b43de6415ee2e0a14af0a81a80c/src/core/dream-evaluator.js#L106-L154) · [src/core/dream-consolidate.js](https://github.com/havingautism/Codemini-CLI/blob/8392bb7a1a9c9b43de6415ee2e0a14af0a81a80c/src/core/dream-consolidate.js#L270-L331) · [src/core/chat-runtime.js](https://github.com/havingautism/Codemini-CLI/blob/8392bb7a1a9c9b43de6415ee2e0a14af0a81a80c/src/core/chat-runtime.js#L8378-L8397) |
| Parent (`P`) | Local operator | Reflect generates proposed reusable skill from working-session evidence | The accepted draft is written and added to the loaded skill set. | [src/core/reflect-skill.js](https://github.com/havingautism/Codemini-CLI/blob/8392bb7a1a9c9b43de6415ee2e0a14af0a81a80c/src/core/reflect-skill.js#L180-L272) · [src/core/chat-runtime.js](https://github.com/havingautism/Codemini-CLI/blob/8392bb7a1a9c9b43de6415ee2e0a14af0a81a80c/src/core/chat-runtime.js#L9009-L9055) |

## S5 — Policy and identity

- State: —
- Function: No closed ultimate-policy or identity adjudication is supplied.
- Disturbance / variety regulated: A received task, whole spec or new skill might conflict with the harness's standing mandate.
- Decisive decision or feedback right: No function-specific decisive path was established.
- Decision owner: No evidenced decision owner at this boundary.
- Supporting / enforcement mechanisms: Fixed execution modes, project/context instructions, sandbox controls, scope setting and operator confirmation.
- Closure path: The supported decisions govern current implementations, workspace constraints or capability activation. No identity-level exception path gives a legitimate top-level authority a new binding purpose decision with operational return.
- Boundary reachability: The cited code is part of the assessed source distribution.
- Why this is / is not agent-owned: The supported decisions govern current implementations, workspace constraints or capability activation. No identity-level exception path gives a legitimate top-level authority a new binding purpose decision with operational return.
- Evidence: [src/core/coding-turn-policy.js](https://github.com/havingautism/Codemini-CLI/blob/8392bb7a1a9c9b43de6415ee2e0a14af0a81a80c/src/core/coding-turn-policy.js#L1-L45) · [src/core/chat-runtime.js](https://github.com/havingautism/Codemini-CLI/blob/8392bb7a1a9c9b43de6415ee2e0a14af0a81a80c/src/core/chat-runtime.js#L8986-L9006) · [src/core/chat-runtime.js](https://github.com/havingautism/Codemini-CLI/blob/8392bb7a1a9c9b43de6415ee2e0a14af0a81a80c/src/core/chat-runtime.js#L9033-L9055) · [src/core/tools.js](https://github.com/havingautism/Codemini-CLI/blob/8392bb7a1a9c9b43de6415ee2e0a14af0a81a80c/src/core/tools.js#L6653-L6691)
- Basis: structural
- Confidence: moderate
- Caveats: Source inspection at the pinned revision.

### Absence scope

- Surfaces inspected: Execution-mode rules, specification decision, skill registry update and sandbox escalation.
- Plausible first-party paths checked: End-to-end return of an identity or ultimate-policy decision beyond local tool, commitment and skill choices.
- Why no material first-party path remains: The supported decisions govern current implementations, workspace constraints or capability activation. No identity-level exception path gives a legitimate top-level authority a new binding purpose decision with operational return.

## Distributed OSS parent arrangement

The operator has explicit, function-specific authority over committing a pending specification and adopting a new skill. Contributor and release governance are outside the installed project's operating boundary.

## Self-hosted and non-human modes

The application has local entry points and configurable model services. The supported learning and governance paths are in the shipped runtime. External gateway and optional evaluator service implementations are outside the assessment.

## Recursion

Crew build and survey workers have separate context, mission and workspace. The Crew coordinator governs the project roster. Review workers supply complementary evidence at this recursion.

## Variety and escalation

Scope restrictions, explicit dependencies, live wakes, review receipts and bounded retries attenuate conflicting work. Persisted memory and externally grounded skill descriptions expand future operating repertoire.

## Evidence gaps

The result is based on pinned source. No provider call, workspace merge, feature-performance test or empirical independence test was run. Default gateway/evaluator availability and all deployment-specific restrictions remain environment-dependent.
