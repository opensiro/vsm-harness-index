---
harness_id: cnoc
project_name: Cnoc
repository: https://github.com/finbheara/cnoc
review_ref: 71747e8b3c424aafb916276369694c8b67ffc30b
reviewed_at: 2026-11-30
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: excluded-no-agentic-vsm
autonomy_s1: —
autonomy_s2: —
autonomy_s3: —
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---

# Cnoc

## Review boundary

- System in focus: Cnoc batch scheduling service and host clients for persistent project checkouts.
- Purpose and identity: Queue and place harness sessions on machines that have the required project, CLI and resources.
- Relevant environment: External Claude Code and Codex CLIs, shell, tmux, local hosts, operator-provided job files and policy.
- Standard-distribution boundary: Shipped Bun/TypeScript scheduler, server, host client, feed and terminal adapters; external harness execution loops are adjacent systems.
- Credited operating / distribution surfaces: Job parser, server/store, placement policy, host runner, terminal adapters, report channel, feed and CLI.
- Adjacent first-party surfaces excluded from ownership: CI and development tooling; example job and policy illustrate caller composition rather than native semantic actors.
- First-party operating / deployment modes considered: Server and host clients; Claude, Codex and shell adapters; staged jobs; feed; caller-defined placement policy.
- Recursion level: One Cnoc queue and its managed hosts and sessions, not the inner external agent loops.
- Reviewed revision: 71747e8b3c424aafb916276369694c8b67ffc30b
- Observation date: 2026-11-30
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The placement function orders jobs by priority and submission, filters hosts by feature/capacity and reservations, accounts for shared pools and starvation, and scores hosts with free capacity minus measured load. The policy interface allows operator-provided order/filter/score functions. The runner constructs a job prompt and reporting instructions, starts an external terminal command through tmux, watches for report/timeout/exit, and advances predeclared stages only after success. Bundled Claude and Codex adapters invoke external CLI binaries; shell executes the supplied command. No direct model SDK or native semantic tool loop is shipped in this package. [README.md](https://github.com/finbheara/cnoc/blob/71747e8b3c424aafb916276369694c8b67ffc30b/README.md); [package.json](https://github.com/finbheara/cnoc/blob/71747e8b3c424aafb916276369694c8b67ffc30b/package.json); [src/server/scheduler.ts](https://github.com/finbheara/cnoc/blob/71747e8b3c424aafb916276369694c8b67ffc30b/src/server/scheduler.ts); [src/client/runner.ts](https://github.com/finbheara/cnoc/blob/71747e8b3c424aafb916276369694c8b67ffc30b/src/client/runner.ts); [harness/claude.harness](https://github.com/finbheara/cnoc/blob/71747e8b3c424aafb916276369694c8b67ffc30b/harness/claude.harness); [harness/codex.harness](https://github.com/finbheara/cnoc/blob/71747e8b3c424aafb916276369694c8b67ffc30b/harness/codex.harness); [harness/shell.harness](https://github.com/finbheara/cnoc/blob/71747e8b3c424aafb916276369694c8b67ffc30b/harness/shell.harness).

## Operational model

Operator supplies project, prompt, harness, resources and optional stage/dependency sequence. The server assigns eligible hosts; the host launches the selected external runtime and tracks result. Deterministic failure and timeout handling changes job state. A composed deployment can contain autonomous agents and independent review stages, but Cnoc owns scheduling and enforcement rather than their decisive semantic work. This is a repository-relative exclusion, not a judgment of usefulness or of the assembled external-agent organization.

## S1 — Operations

- State: —
- Function: Open-ended execution of each queued prompt.
- Disturbance / variety regulated: Task ambiguity and tool observations.
- Decisive decision or feedback right: Choose semantic actions and interpret results.
- Decision owner: External Claude Code/Codex runtime; shell command for non-agent jobs.
- Supporting / enforcement mechanisms: Job specification, adapters, tmux launch, report channel.
- Closure path: Job prompt enters external CLI; its native loop runs; runner receives report or timeout.
- Why this is / is not agent-owned: Cnoc launches separately implemented runtimes and does not implement their cognitive/tool loop.
- Evidence: [src/client/runner.ts](https://github.com/finbheara/cnoc/blob/71747e8b3c424aafb916276369694c8b67ffc30b/src/client/runner.ts); [harness/claude.harness](https://github.com/finbheara/cnoc/blob/71747e8b3c424aafb916276369694c8b67ffc30b/harness/claude.harness); [harness/codex.harness](https://github.com/finbheara/cnoc/blob/71747e8b3c424aafb916276369694c8b67ffc30b/harness/codex.harness); [harness/shell.harness](https://github.com/finbheara/cnoc/blob/71747e8b3c424aafb916276369694c8b67ffc30b/harness/shell.harness); [package.json](https://github.com/finbheara/cnoc/blob/71747e8b3c424aafb916276369694c8b67ffc30b/package.json).
- Basis: Pinned source inspection.
- Confidence: High.
- Caveats: No live external harness execution; conclusion restricted to standard distribution and frozen source.

### Absence scope

- Surfaces inspected: All shipped adapters, job runner and dependencies.
- Plausible first-party paths checked: Direct model actor, native tool loop, shell fallback.
- Why no material first-party path remains: Adapters launch external processes; shell fallback is deterministic.

## S2 — Coordination

- State: —
- Function: Regulate interference between concurrent operational units.
- Disturbance / variety regulated: Host capacity, shared resource pools and starvation.
- Decisive decision or feedback right: Place or hold queued jobs under capacity constraints.
- Decision owner: Deterministic scheduler and operator-supplied policy.
- Supporting / enforcement mechanisms: Reservations, priority, backoff, starvation holds, project eligibility.
- Closure path: Scheduler computes placement from snapshot; reservations change eligibility of later external jobs.
- Why this is / is not agent-owned: Real resource interference is regulated, but no qualifying first-party agent S1 plurality exists.
- Evidence: [src/server/scheduler.ts](https://github.com/finbheara/cnoc/blob/71747e8b3c424aafb916276369694c8b67ffc30b/src/server/scheduler.ts); [examples/policy.ts](https://github.com/finbheara/cnoc/blob/71747e8b3c424aafb916276369694c8b67ffc30b/examples/policy.ts); [src/client/runner.ts](https://github.com/finbheara/cnoc/blob/71747e8b3c424aafb916276369694c8b67ffc30b/src/client/runner.ts).
- Basis: Pinned source inspection.
- Confidence: High.
- Caveats: No live external harness execution; conclusion restricted to standard distribution and frozen source.

### Absence scope

- Surfaces inspected: Placement and resource policies, runner, staged jobs.
- Plausible first-party paths checked: Resource pools, starvation holds, sequential handoffs.
- Why no material first-party path remains: Resource coordination is code-owned over external sessions.

## S3 — Inside-and-now control

- State: —
- Function: Control current job portfolio and capacity.
- Disturbance / variety regulated: Queued and active work, failed or unavailable hosts and resource demand.
- Decisive decision or feedback right: Select placement and accept/reject job completion.
- Decision owner: Deterministic server and externally configured job definitions.
- Supporting / enforcement mechanisms: Queue, store, scheduler, report and timeout processing.
- Closure path: Server schedules queued jobs; runner returns terminal state; server tracks outcome for subsequent jobs.
- Why this is / is not agent-owned: Current-control machinery is present but no first-party operational agent or agent-owned resource decision exists.
- Evidence: [src/server/scheduler.ts](https://github.com/finbheara/cnoc/blob/71747e8b3c424aafb916276369694c8b67ffc30b/src/server/scheduler.ts); [src/server/server.ts](https://github.com/finbheara/cnoc/blob/71747e8b3c424aafb916276369694c8b67ffc30b/src/server/server.ts); [src/server/store.ts](https://github.com/finbheara/cnoc/blob/71747e8b3c424aafb916276369694c8b67ffc30b/src/server/store.ts); [src/client/runner.ts](https://github.com/finbheara/cnoc/blob/71747e8b3c424aafb916276369694c8b67ffc30b/src/client/runner.ts).
- Basis: Pinned source inspection.
- Confidence: High.
- Caveats: No live external harness execution; conclusion restricted to standard distribution and frozen source.

### Absence scope

- Surfaces inspected: Scheduler, server, store, runner and policy examples.
- Plausible first-party paths checked: Queue-wide placement, completion gates, custom policy.
- Why no material first-party path remains: Custom policy is supplied code, not a shipped agent actor.

## S3* — Audit

- State: —
- Function: Challenge ordinary job reports by independent evidence.
- Disturbance / variety regulated: Potentially inaccurate success claims.
- Decisive decision or feedback right: No independent first-party semantic audit decision.
- Decision owner: External review CLI if configured by submitter.
- Supporting / enforcement mechanisms: Stage reports, terminal status, scrollback and staged job definitions.
- Closure path: Runner accepts a reported status or timeout; example invokes separate Codex stage after Claude.
- Why this is / is not agent-owned: Example review is externally implemented and user-defined; transcript/status checks do not establish native independent verification.
- Evidence: [src/client/runner.ts](https://github.com/finbheara/cnoc/blob/71747e8b3c424aafb916276369694c8b67ffc30b/src/client/runner.ts); [src/report.ts](https://github.com/finbheara/cnoc/blob/71747e8b3c424aafb916276369694c8b67ffc30b/src/report.ts); [examples/implement-and-review.job](https://github.com/finbheara/cnoc/blob/71747e8b3c424aafb916276369694c8b67ffc30b/examples/implement-and-review.job).
- Basis: Pinned source inspection.
- Confidence: High.
- Caveats: No live external harness execution; conclusion restricted to standard distribution and frozen source.

### Absence scope

- Surfaces inspected: Report handling, runner close/watch and staged review example.
- Plausible first-party paths checked: Second-stage reviewer, transcript capture, status/timeout checks.
- Why no material first-party path remains: Separate external reviewer may audit in a composed system, not within the Cnoc agent ownership boundary.

## S4 — Outside-and-then intelligence

- State: —
- Function: Generate prospective adaptations to the job organization.
- Disturbance / variety regulated: Future job requirements and host environment changes.
- Decisive decision or feedback right: No native agent decision generating and returning adaptation options.
- Decision owner: Operator and deterministic feed/placement logic.
- Supporting / enforcement mechanisms: Feed source, templates, job files and configurable policy.
- Closure path: New externally defined jobs or host changes affect queue placement; no agent-led prospective option loop.
- Why this is / is not agent-owned: Ingress and load response are not prospective organizational intelligence.
- Evidence: [src/feed.ts](https://github.com/finbheara/cnoc/blob/71747e8b3c424aafb916276369694c8b67ffc30b/src/feed.ts); [src/feed-source.ts](https://github.com/finbheara/cnoc/blob/71747e8b3c424aafb916276369694c8b67ffc30b/src/feed-source.ts); [src/server/templates.ts](https://github.com/finbheara/cnoc/blob/71747e8b3c424aafb916276369694c8b67ffc30b/src/server/templates.ts); [src/server/scheduler.ts](https://github.com/finbheara/cnoc/blob/71747e8b3c424aafb916276369694c8b67ffc30b/src/server/scheduler.ts).
- Basis: Pinned source inspection.
- Confidence: High.
- Caveats: No live external harness execution; conclusion restricted to standard distribution and frozen source.

### Absence scope

- Surfaces inspected: Feed paths, templates, scheduler and job specification.
- Plausible first-party paths checked: Dynamic input ingestion and policy extension.
- Why no material first-party path remains: No shipped agent produces prospective change options.

## S5 — Policy and identity

- State: —
- Function: Maintain ultimate organizational identity and resolve policy conflicts.
- Disturbance / variety regulated: Job and scheduling priorities, host and resource definitions.
- Decisive decision or feedback right: No first-party agent holds ultimate policy authority.
- Decision owner: Operator defines jobs and policy.
- Supporting / enforcement mechanisms: Configuration, policy interface and CLI.
- Closure path: Operator configuration sets scheduler behavior; code applies it.
- Why this is / is not agent-owned: Static policy and human configuration do not establish agent-owned ultimate policy at this boundary.
- Evidence: [src/cli.ts](https://github.com/finbheara/cnoc/blob/71747e8b3c424aafb916276369694c8b67ffc30b/src/cli.ts); [src/server/scheduler.ts](https://github.com/finbheara/cnoc/blob/71747e8b3c424aafb916276369694c8b67ffc30b/src/server/scheduler.ts); [examples/policy.ts](https://github.com/finbheara/cnoc/blob/71747e8b3c424aafb916276369694c8b67ffc30b/examples/policy.ts); [examples/server.json](https://github.com/finbheara/cnoc/blob/71747e8b3c424aafb916276369694c8b67ffc30b/examples/server.json).
- Basis: Pinned source inspection.
- Confidence: High.
- Caveats: No live external harness execution; conclusion restricted to standard distribution and frozen source.

### Absence scope

- Surfaces inspected: CLI, server configuration, custom policy interface.
- Plausible first-party paths checked: Policy override, priority and job configuration.
- Why no material first-party path remains: Configuration is not an agentic identity-level authority loop.

## Assessment conclusion

Excluded-no-agentic-vsm: no qualifying first-party autonomous S1 unit at the declared boundary. The scheduler has meaningful resource-placement and state-management mechanisms, but the semantic operations remain in adjacent agent CLIs. No positive repository-relative VSM autonomy state is assigned.
