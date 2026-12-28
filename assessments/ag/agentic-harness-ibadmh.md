---
harness_id: agentic-harness-ibadmh
project_name: Agentic Harness (ibadmh)
repository: https://github.com/ibadmh/Agentic-Harness
review_ref: 6b077bd2497a3553fe8541299c5348e29c72f1b5
reviewed_at: 2026-12-25
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: A
autonomy_s3: P
autonomy_s3_star: A
autonomy_s4: —
autonomy_s5: —
---

# Agentic Harness (ibadmh)

## Review boundary

- System in focus: Packaged agentic-harness v0.1 software-engineering run, from approved design/task plan through delivery of a branch and report.
- Purpose and identity: Produce tested code for a user design, with separate model sessions and deterministic acceptance.
- Relevant environment: User's source repository and design, Claude Code provider, Docker, optional Ollama scout and host package registries.
- Standard-distribution boundary: Python CLI, configured role sessions, engine, state, repository and gate, sandbox, optional scouting.
- Credited operating / distribution surfaces: CLI plan/approve/work/status/deliver and wired Engine with ClaudeAgent and Docker sandbox.
- Adjacent first-party surfaces excluded from ownership: Package development CI and repository governance; external Claude internals, downstream merge and acceptance by the user's team.
- First-party operating / deployment modes considered: Interactive and automatic plan approval, approved work, paused/resumed work, background work service, scout on/off, scripted-test witness.
- Recursion level: One run organizing the planner/tester/builder/reviewer sessions; not the host's whole software organization.
- Reviewed revision: 6b077bd2497a3553fe8541299c5348e29c72f1b5
- Observation date: 2026-12-25
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The CLI creates an isolated work branch from the source repo and snapshots a design and configuration; Engine.plan requests a structured task graph from a read-only planner and validates it. Approved execution is a durable state machine: separate tester writes acceptance tests, builder writes code, and Gate runs acceptance and baseline checks after restoring protected tests. The builder receives failures and may dispute a test; Engine lets the tester correct it once, including specified older conflicting tests, retaining builder work and restoring failed changes as necessary. Bounded escalation and human handoff follow failed attempts. A read-only reviewer observes the full branch diff and work tree from the design, independently of prior builder sessions; blocking findings become repair tasks. State and events persist in run.json and git; work can resume after interruption. Sandbox mounts are read-only for planner/reviewer; the scout answers searches and summarizes logs but does not write. The standard path delivers a branch, never automatically merges.

Primary architecture sources: [README.md](https://github.com/ibadmh/Agentic-Harness/blob/6b077bd2497a3553fe8541299c5348e29c72f1b5/README.md); [src/agentic_harness/cli.py](https://github.com/ibadmh/Agentic-Harness/blob/6b077bd2497a3553fe8541299c5348e29c72f1b5/src/agentic_harness/cli.py); [src/agentic_harness/engine.py](https://github.com/ibadmh/Agentic-Harness/blob/6b077bd2497a3553fe8541299c5348e29c72f1b5/src/agentic_harness/engine.py); [src/agentic_harness/state.py](https://github.com/ibadmh/Agentic-Harness/blob/6b077bd2497a3553fe8541299c5348e29c72f1b5/src/agentic_harness/state.py); [src/agentic_harness/gate.py](https://github.com/ibadmh/Agentic-Harness/blob/6b077bd2497a3553fe8541299c5348e29c72f1b5/src/agentic_harness/gate.py); [src/agentic_harness/claude.py](https://github.com/ibadmh/Agentic-Harness/blob/6b077bd2497a3553fe8541299c5348e29c72f1b5/src/agentic_harness/claude.py); [src/agentic_harness/sandbox.py](https://github.com/ibadmh/Agentic-Harness/blob/6b077bd2497a3553fe8541299c5348e29c72f1b5/src/agentic_harness/sandbox.py); [src/agentic_harness/repo.py](https://github.com/ibadmh/Agentic-Harness/blob/6b077bd2497a3553fe8541299c5348e29c72f1b5/src/agentic_harness/repo.py); [src/agentic_harness/config.py](https://github.com/ibadmh/Agentic-Harness/blob/6b077bd2497a3553fe8541299c5348e29c72f1b5/src/agentic_harness/config.py); [tests/test_engine.py](https://github.com/ibadmh/Agentic-Harness/blob/6b077bd2497a3553fe8541299c5348e29c72f1b5/tests/test_engine.py).

## Operational model

The productive units are independently prompted planner (decomposition), tester (acceptance artifact), and builder/escalation (source transformation); later review provides complementary evaluation. They use model-selected tool actions inside their sandbox. Engine supplies sequence, scheduling, retries, file boundaries and deterministic enforcement; it does not make the models' substantive code/test judgments. The human supplies the design and approval boundary and may decide to recommit paused/unfinished work after inspecting current state.

## S1 — Operations

- State: A
- Function: Transform a design into working, acceptance-tested branch changes.
- Disturbance / variety regulated: Task dependencies, repository variability, failures and test feedback.
- Decisive decision or feedback right: Planner chooses task decomposition; tester and builder choose tests/code and repair actions.
- Decision owner: First-party configured model sessions via ClaudeAgent.ask; the models select the content and actions.
- Supporting / enforcement mechanisms: Engine plan schema, check_plan, sandbox, git commits, Gate.check, attempts and limits.
- Closure path: Design → plan → approved task → tester writes acceptance → builder executes model-selected changes → gate failure returned or commit → next task → delivery.
- Boundary reachability: CLI with_engine wires Engine, Repo, ClaudeAgent, DockerSandbox; tests witness success, repair and restart.
- Why this is / is not agent-owned: Removing model discretion leaves commands/checks but no design decomposition, acceptance-test construction or code solution.
- Evidence: [src/agentic_harness/engine.py](https://github.com/ibadmh/Agentic-Harness/blob/6b077bd2497a3553fe8541299c5348e29c72f1b5/src/agentic_harness/engine.py); [src/agentic_harness/claude.py](https://github.com/ibadmh/Agentic-Harness/blob/6b077bd2497a3553fe8541299c5348e29c72f1b5/src/agentic_harness/claude.py); [src/agentic_harness/gate.py](https://github.com/ibadmh/Agentic-Harness/blob/6b077bd2497a3553fe8541299c5348e29c72f1b5/src/agentic_harness/gate.py); [src/agentic_harness/cli.py](https://github.com/ibadmh/Agentic-Harness/blob/6b077bd2497a3553fe8541299c5348e29c72f1b5/src/agentic_harness/cli.py); [tests/test_engine.py](https://github.com/ibadmh/Agentic-Harness/blob/6b077bd2497a3553fe8541299c5348e29c72f1b5/tests/test_engine.py)
- Basis: structural
- Confidence: high
- Caveats: Pinned source and shipped test witnesses inspected; no live provider execution or independent semantic review claimed.

## S2 — Coordination

- State: A
- Function: Resolve interference between separately generated test and implementation contracts, including older task tests that conflict with new tasks.
- Disturbance / variety regulated: Builder's attempted edits to acceptance tests and contradictory criteria/contracts across tasks.
- Decisive decision or feedback right: Tester judges whether a disputed test contradicts the task and chooses the narrowly corrected acceptance artifact; builder receives corrected tests and repairs.
- Decision owner: Fresh tester and builder model roles resolve substantive mismatch; engine owns deterministic invocation, protection and rollback.
- Supporting / enforcement mechanisms: Engine.do_task, correct_tests, write_tests, attempt; protected acceptance files, set_aside/bring_back and bounded retries.
- Closure path: Builder returns test_problem → engine triggers a single correction attempt → tester changes disputed acceptance within guard → builder work restored with corrected test → subsequent build/check; failed task restores prior tests.
- Boundary reachability: Native retry/dispute path is part of every approved run, not a generic orchestration API; tests exercise conflicting older tests and restoration.
- Why this is / is not agent-owned: A fixed sequence alone does not resolve a contradictory contract; tester decides the content of correction, and code prevents unrelated test edits.
- Evidence: [src/agentic_harness/engine.py](https://github.com/ibadmh/Agentic-Harness/blob/6b077bd2497a3553fe8541299c5348e29c72f1b5/src/agentic_harness/engine.py); [src/agentic_harness/repo.py](https://github.com/ibadmh/Agentic-Harness/blob/6b077bd2497a3553fe8541299c5348e29c72f1b5/src/agentic_harness/repo.py); [src/agentic_harness/prompts/build.md](https://github.com/ibadmh/Agentic-Harness/blob/6b077bd2497a3553fe8541299c5348e29c72f1b5/src/agentic_harness/prompts/build.md); [src/agentic_harness/prompts/tests.md](https://github.com/ibadmh/Agentic-Harness/blob/6b077bd2497a3553fe8541299c5348e29c72f1b5/src/agentic_harness/prompts/tests.md); [tests/test_engine.py](https://github.com/ibadmh/Agentic-Harness/blob/6b077bd2497a3553fe8541299c5348e29c72f1b5/tests/test_engine.py)
- Basis: structural
- Confidence: high
- Caveats: Pinned source and shipped test witnesses inspected; no live provider execution or independent semantic review claimed.
- Distinct S1 units: Independently prompted tester produces test artifacts; builder produces passing code; earlier completed task can own a test contract.
- Inter-S1 disturbance: One unit's test may prohibit a behavior another task must implement; a builder may attempt to weaken shared acceptance.
- Attenuating coordination relation: Authenticated tester role adjudicates the builder's complaint while runtime restricts allowed changes and preserves the builder's work.
- Feedback into subsequent S1 behaviour: Corrected test artifact and failure context constrain the next builder attempt; protected tests restored or rolled back on failure.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: Specific conflict is handled through a separate tester decision and an enforced returned artifact; ordinary task order is not credited.

## S3 — Current control

- State: P
- Function: Recommit or withhold the run's active task portfolio when it arrives at a paused/unfinished state.
- Disturbance / variety regulated: Exhausted attempts, paused budget/credentials and unfinished dependent tasks.
- Decisive decision or feedback right: Legitimate operator decides whether the finished/paused run should resume, recommitting previously needs-human tasks, versus leaving it stopped.
- Decision owner: User/operator controlling the run via status and approve. Engine enforces current limits and order without discretionary reallocation.
- Supporting / enforcement mechanisms: Persisted RunState with statuses, spend and notes; report_text/status; approve requeues needs-human tasks and resets attempts; work selects approved runs.
- Closure path: Whole-run report/status exposes incomplete and paused work → operator chooses approve/recommit or withhold → CLI writes approved status and requeues stuck tasks → work resumes under returned commitment.
- Boundary reachability: README explicitly instructs status and approve/work for paused runs; CLI approve accepts planned, paused or finished runs, resets needs-human tasks; work consumes approved runs.
- Why this is / is not agent-owned: No agent owns the return decision; deterministic retry is not S3 and simple startup approval alone is not the reason for P.
- Evidence: [README.md](https://github.com/ibadmh/Agentic-Harness/blob/6b077bd2497a3553fe8541299c5348e29c72f1b5/README.md); [src/agentic_harness/cli.py](https://github.com/ibadmh/Agentic-Harness/blob/6b077bd2497a3553fe8541299c5348e29c72f1b5/src/agentic_harness/cli.py); [src/agentic_harness/state.py](https://github.com/ibadmh/Agentic-Harness/blob/6b077bd2497a3553fe8541299c5348e29c72f1b5/src/agentic_harness/state.py); [src/agentic_harness/engine.py](https://github.com/ibadmh/Agentic-Harness/blob/6b077bd2497a3553fe8541299c5348e29c72f1b5/src/agentic_harness/engine.py); [tests/test_engine.py](https://github.com/ibadmh/Agentic-Harness/blob/6b077bd2497a3553fe8541299c5348e29c72f1b5/tests/test_engine.py)
- Basis: structural
- Confidence: medium
- Caveats: P limited to whole-run recommitment/intervention via supported operator mode; no general priority/financial resource controller or live operator receipt.
- Whole-system current view: CLI report_text includes done/stuck/waiting tasks and state; status shows run spend and totals.
- Current-control decision scope: Commitment to resume unfinished work after inspecting current run status; no autonomous S3 allocation or broad supervisory control.

## S3* — Complementary audit

- State: A
- Function: Judge product reality independently of builders' ordinary success reports and acceptance tests, with corrective task return.
- Disturbance / variety regulated: Passing tests that miss design requirements, defects in integration and broken/missing implementations.
- Decisive decision or feedback right: Reviewer chooses which confirmed source findings are blocking, with evidence and test description.
- Decision owner: Separate read-only model reviewer with independent prompt/context and branch access.
- Supporting / enforcement mechanisms: Engine.review writes branch diff, passes design and unfinished tasks; sandbox read-only mount and role tool restriction; finding schema and review rounds.
- Closure path: Reviewer sees actual branch/diff → judges source defects → blocking findings converted by fix_task into queued repair/test tasks → engine executes repairs; residual findings surfaced at limit.
- Boundary reachability: Engine.execute calls review after productive tasks; blocking findings trigger another task loop. README and review prompt explicitly distinguish tests from source review.
- Why this is / is not agent-owned: Reviewer—not deterministic schema or gate—judges source/design discrepancy and severity; engine transports decision to repairs.
- Evidence: [src/agentic_harness/engine.py](https://github.com/ibadmh/Agentic-Harness/blob/6b077bd2497a3553fe8541299c5348e29c72f1b5/src/agentic_harness/engine.py); [src/agentic_harness/prompts/review.md](https://github.com/ibadmh/Agentic-Harness/blob/6b077bd2497a3553fe8541299c5348e29c72f1b5/src/agentic_harness/prompts/review.md); [src/agentic_harness/sandbox.py](https://github.com/ibadmh/Agentic-Harness/blob/6b077bd2497a3553fe8541299c5348e29c72f1b5/src/agentic_harness/sandbox.py); [src/agentic_harness/claude.py](https://github.com/ibadmh/Agentic-Harness/blob/6b077bd2497a3553fe8541299c5348e29c72f1b5/src/agentic_harness/claude.py); [src/agentic_harness/state.py](https://github.com/ibadmh/Agentic-Harness/blob/6b077bd2497a3553fe8541299c5348e29c72f1b5/src/agentic_harness/state.py); [tests/test_engine.py](https://github.com/ibadmh/Agentic-Harness/blob/6b077bd2497a3553fe8541299c5348e29c72f1b5/tests/test_engine.py)
- Basis: structural
- Confidence: high
- Caveats: Pinned source and shipped test witnesses inspected; no live provider execution or independent semantic review claimed.
- Claim being audited: Branch implements approved design even when ordinary generated acceptance tests pass.
- Ordinary reporting path: Builder summary, task commit/status, gate check and progress log.
- Complementary access path: Separate read-only actual work tree and full branch diff from base, plus design and unfinished task list.
- Independence boundary: Fresh reviewer session lacks builder conversation, cannot modify work tree, and does not rely on builder summary; same underlying provider may be used, so role independence not independent institutional audit.
- Who acts on findings: Engine fix_task translates blocking finding into test/build repair loop; operator receives unresolved findings.

## S4 — Intelligence

- State: —
- Function: Prospective external sensing and adaptation of later organizational capability, if supplied.
- Disturbance / variety regulated: Potential future environment/capability changes, distinct from immediate source/build errors.
- Decisive decision or feedback right: No supplied prospective intelligence-to-capability adoption path.
- Decision owner: None in the declared run.
- Supporting / enforcement mechanisms: Planner, scout, review, model role config and static retry policy.
- Closure path: Planner, scout and review feed current design/run only; no prospective adaptation return.
- Boundary reachability: CLI/engine supplies present run work; roadmap and package changes outside boundary.
- Why this is / is not agent-owned: Adapting a task solution or switching to preset escalation model is operational repair; no later-capability judgment and return shown.
- Evidence: [README.md](https://github.com/ibadmh/Agentic-Harness/blob/6b077bd2497a3553fe8541299c5348e29c72f1b5/README.md); [src/agentic_harness/engine.py](https://github.com/ibadmh/Agentic-Harness/blob/6b077bd2497a3553fe8541299c5348e29c72f1b5/src/agentic_harness/engine.py); [src/agentic_harness/config.py](https://github.com/ibadmh/Agentic-Harness/blob/6b077bd2497a3553fe8541299c5348e29c72f1b5/src/agentic_harness/config.py); [src/agentic_harness/scout.py](https://github.com/ibadmh/Agentic-Harness/blob/6b077bd2497a3553fe8541299c5348e29c72f1b5/src/agentic_harness/scout.py); [src/agentic_harness/state.py](https://github.com/ibadmh/Agentic-Harness/blob/6b077bd2497a3553fe8541299c5348e29c72f1b5/src/agentic_harness/state.py)
- Basis: structural
- Confidence: high
- Caveats: Pinned source and shipped test witnesses inspected; no live provider execution or independent semantic review claimed.

### Absence scope

- Surfaces inspected: Planner, optional scout, review, config, persisted state and documented run modes.
- Plausible first-party paths checked: Checked planner differences, scout repository search, review-generated tasks, role-model switching and restart for prospective future sensing and adaptation.
- Why no material first-party path remains: All act on present design/run, or are static caller configuration or adjacent repository development. No first-party future-oriented decision-return loop is exposed.

## S5 — Policy

- State: —
- Function: Resolve ultimate run identity/policy questions through a legitimate authority, if supplied.
- Disturbance / variety regulated: Potential conflicts over purpose or fundamental policy.
- Decisive decision or feedback right: No explicit policy issue and authoritative returned decision beyond configuring/approving a task.
- Decision owner: User supplies design, rules and configuration; no demonstrated runtime identity/policy feedback owner.
- Supporting / enforcement mechanisms: Rules, plan approval, configuration, sandbox allowlist and gate.
- Closure path: Configuration and initial design constrain execution; approval/recommit is operational control rather than ultimate-policy deliberation.
- Boundary reachability: CLI config/init, approve and work; no policy-resolution route in the packaged run.
- Why this is / is not agent-owned: Neither model execution nor static parent rules establish identity/policy decision-and-return.
- Evidence: [README.md](https://github.com/ibadmh/Agentic-Harness/blob/6b077bd2497a3553fe8541299c5348e29c72f1b5/README.md); [src/agentic_harness/cli.py](https://github.com/ibadmh/Agentic-Harness/blob/6b077bd2497a3553fe8541299c5348e29c72f1b5/src/agentic_harness/cli.py); [src/agentic_harness/context.py](https://github.com/ibadmh/Agentic-Harness/blob/6b077bd2497a3553fe8541299c5348e29c72f1b5/src/agentic_harness/context.py); [src/agentic_harness/config.py](https://github.com/ibadmh/Agentic-Harness/blob/6b077bd2497a3553fe8541299c5348e29c72f1b5/src/agentic_harness/config.py); [src/agentic_harness/engine.py](https://github.com/ibadmh/Agentic-Harness/blob/6b077bd2497a3553fe8541299c5348e29c72f1b5/src/agentic_harness/engine.py); [src/agentic_harness/sandbox.py](https://github.com/ibadmh/Agentic-Harness/blob/6b077bd2497a3553fe8541299c5348e29c72f1b5/src/agentic_harness/sandbox.py)
- Basis: structural
- Confidence: high
- Caveats: Pinned source and shipped test witnesses inspected; no live provider execution or independent semantic review claimed.

### Absence scope

- Surfaces inspected: Design, rules packet, config, sandbox restrictions, approve/status/work, role prompts.
- Plausible first-party paths checked: Checked initial design approval, pause/resume and editable defaults as possible agent or parent ultimate-policy closure.
- Why no material first-party path remains: They set initial commitments or return current intervention, not a surfaced identity/policy question resolved by legitimate authority and returned to govern later operation.

## Recursion

Task dependency graph and fresh sessions are not recursively nested viable systems. The declared central run organizes specialist S1 units but no independently viable nested organization is established.

## Variety and escalation

Model sessions absorb substantive software variability; deterministic gate, file restoration, sandbox and limits attenuate noise and constrain attempts. Failed retries escalate to a stronger model then human-visible needs_human status; review can add repair tasks. No claim of an independent organization-wide algedonic channel.

## Evidence gaps

Pinned source and shipped test definitions only; no execution of live Claude, Docker, Ollama or human operation in this review. The README states early release and no large completed project. Read-only reviewer separation is source-proven role separation, not independent review of this Index assessment.
