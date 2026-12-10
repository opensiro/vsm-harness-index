---
harness_id: agentmux
project_name: agentmux
repository: https://github.com/adam0307a/agentmux
review_ref: 23ff6458a4654e952d70c8cb583bf0ff52398ea2
reviewed_at: 2026-12-10
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: A
autonomy_s3: C
autonomy_s3_star: A
autonomy_s4: —
autonomy_s5: —
---
# agentmux

## Review boundary

- System in focus: agentmux CLI/TUI/MCP and supplied host-agent skill with invoked coding CLI workers.
- Purpose and identity: multiplex coding agents, reuse context and return checked isolated work.
- Relevant environment: local project Git checkout, operator, configured model CLIs, quotas and process failures.
- Standard-distribution boundary: Rust binary, embedded installable skill, configured roles and pipelines, supported backend processes.
- Credited operating / distribution surfaces: backend execution, parallel/chain dispatch, worktree verification, MCP job store, embedded skill, TUI and memory.
- Adjacent first-party surfaces excluded from ownership: development plans, test harnesses, release CI and external host capabilities not supplied by the skill.
- First-party operating / deployment modes considered: standalone CLI/TUI, MCP server and installed skill; optional role/pipeline configuration.
- Recursion level: one agentmux work environment with delegated CLI sessions.
- Reviewed revision: 23ff6458a4654e952d70c8cb583bf0ff52398ea2
- Observation date: 2026-12-10
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Rust wrapper executes backend CLIs, supports fallback, detached worktrees and verification; pipeline carries output and diff between steps; parallel runner bounds concurrency; MCP job store tracks/cancels jobs; TUI supports diff acceptance and quota visibility. The installed skill gives a host agent specific delegation, conflict-avoidance and result-checking instructions. [src/backends/mod.rs](https://github.com/adam0307a/agentmux/blob/23ff6458a4654e952d70c8cb583bf0ff52398ea2/src/backends/mod.rs); [src/parallel.rs](https://github.com/adam0307a/agentmux/blob/23ff6458a4654e952d70c8cb583bf0ff52398ea2/src/parallel.rs); [src/pipeline.rs](https://github.com/adam0307a/agentmux/blob/23ff6458a4654e952d70c8cb583bf0ff52398ea2/src/pipeline.rs); [src/mcp/jobs.rs](https://github.com/adam0307a/agentmux/blob/23ff6458a4654e952d70c8cb583bf0ff52398ea2/src/mcp/jobs.rs); [skills/agentmux/SKILL.md](https://github.com/adam0307a/agentmux/blob/23ff6458a4654e952d70c8cb583bf0ff52398ea2/skills/agentmux/SKILL.md).

## Operational model

Backend sessions own local coding/review decisions. Host agent in supplied skill mode selects disjoint scopes, reviewer and correction; operator may run the TUI and choose diff application. Deterministic worktree and process machinery enforce settings; generic external host intelligence is not credited.

## S1 — Operations

- State: A
- Function: Produce coding, investigation and review outcomes
- Disturbance / variety regulated: Task ambiguity and source/tool feedback
- Decisive decision or feedback right: Choose substantive reasoning and edits
- Decision owner: Launched backend coding agent
- Supporting / enforcement mechanisms: Native backend dispatch, subprocess, role prompt, worktree and result capture
- Closure path: Run executes backend session and returns result/diff; subsequent session can continue
- Boundary reachability: CLI/TUI run or MCP run_agent executes installed coding CLI without custom loop
- Why this is / is not agent-owned: The worker owns task actions; deterministic wrapper only executes and captures
- Evidence: [src/backends/mod.rs](https://github.com/adam0307a/agentmux/blob/23ff6458a4654e952d70c8cb583bf0ff52398ea2/src/backends/mod.rs); [src/process.rs](https://github.com/adam0307a/agentmux/blob/23ff6458a4654e952d70c8cb583bf0ff52398ea2/src/process.rs); [src/mcp/server.rs](https://github.com/adam0307a/agentmux/blob/23ff6458a4654e952d70c8cb583bf0ff52398ea2/src/mcp/server.rs); [skills/agentmux/SKILL.md](https://github.com/adam0307a/agentmux/blob/23ff6458a4654e952d70c8cb583bf0ff52398ea2/skills/agentmux/SKILL.md)
- Basis: structural
- Confidence: high
- Caveats: Installed and authenticated CLI required.

## S2 — Coordination

- State: A
- Function: Prevent parallel writers interfering at shared repository
- Disturbance / variety regulated: Overlapping edits and conflicting patches
- Decisive decision or feedback right: Choose disjoint scopes, isolate writers, inspect conflicts and adapt subsequent work
- Decision owner: Host model following shipped agentmux skill
- Supporting / enforcement mechanisms: Parallel request labels, max_concurrency, detached worktrees, diff/verification, follow-up session
- Closure path: Host partitions by different files; worktrees isolate writes; receives diffs and verification, revises or applies accepted work
- Boundary reachability: Embedded installable skill explicitly directs parallel disjoint-file edits and result handling through run_parallel
- Why this is / is not agent-owned: Without the host model only preselected isolation/concurrency is enforced; no task partition or correction judgment
- Evidence: [skills/agentmux/SKILL.md](https://github.com/adam0307a/agentmux/blob/23ff6458a4654e952d70c8cb583bf0ff52398ea2/skills/agentmux/SKILL.md); [src/parallel.rs](https://github.com/adam0307a/agentmux/blob/23ff6458a4654e952d70c8cb583bf0ff52398ea2/src/parallel.rs); [src/backends/mod.rs](https://github.com/adam0307a/agentmux/blob/23ff6458a4654e952d70c8cb583bf0ff52398ea2/src/backends/mod.rs); [src/worktree.rs](https://github.com/adam0307a/agentmux/blob/23ff6458a4654e952d70c8cb583bf0ff52398ea2/src/worktree.rs); [src/skills.rs](https://github.com/adam0307a/agentmux/blob/23ff6458a4654e952d70c8cb583bf0ff52398ea2/src/skills.rs)
- Basis: structural
- Confidence: medium
- Caveats: No runtime autonomous merge arbitration; the skill-enabled mode is the credited actor.
- Distinct S1 units: concurrently delegated implementation workers with separate local tasks and diffs.
- Inter-S1 disturbance: competing file edits create conflicts at application.
- Attenuating coordination relation: skill-directed disjoint-file scopes and separate detached worktrees.
- Feedback into subsequent S1 behaviour: returned diffs and failed checks trigger correction or selective application before subsequent work.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: installed skill explicitly regulates known file-overlap conflict, not merely task routing.

## S3 — Inside-and-now control

- State: C
- Function: Regulate currently running MCP job commitments
- Disturbance / variety regulated: Limited slots, stalled jobs and quota
- Decisive decision or feedback right: Decide which current jobs to cancel, wait on or launch
- Decision owner: Caller must compose portfolio-level judgment
- Supporting / enforcement mechanisms: JobStore all-job snapshot, cancel, result, 32-job cap and backend discovery
- Closure path: Cancel signal terminates worker processes, releases running-job capacity; subsequent admission sees available slot
- Boundary reachability: MCP job_status without ID and cancel_job expose all-job control in standard serve mode
- Why this is / is not agent-owned: The job cap and cancellation enforce selected intervention; no supplied whole-portfolio policy or actor selecting interventions beyond individual work
- Evidence: [src/mcp/jobs.rs](https://github.com/adam0307a/agentmux/blob/23ff6458a4654e952d70c8cb583bf0ff52398ea2/src/mcp/jobs.rs); [src/mcp/server.rs](https://github.com/adam0307a/agentmux/blob/23ff6458a4654e952d70c8cb583bf0ff52398ea2/src/mcp/server.rs); [src/process.rs](https://github.com/adam0307a/agentmux/blob/23ff6458a4654e952d70c8cb583bf0ff52398ea2/src/process.rs); [skills/agentmux/SKILL.md](https://github.com/adam0307a/agentmux/blob/23ff6458a4654e952d70c8cb583bf0ff52398ea2/skills/agentmux/SKILL.md)
- Basis: structural
- Confidence: medium
- Caveats: TUI single-run cancellation is not a separate whole-portfolio parent mode.
- Whole-system current view: all jobs in the current MCP server, their status, tool and elapsed time.
- Current-control decision scope: choose cancellation/wait and use finite shared running-job capacity across active commitments.

## S3* — Complementary audit

- State: A
- Function: Challenge worker report using independent read-only cross-model checks of code/diff
- Disturbance / variety regulated: False worker claims and correlated blind spots
- Decisive decision or feedback right: Select independent second opinion, judge evidence and return correction
- Decision owner: Host agent following embedded skill and separate reviewer model
- Supporting / enforcement mechanisms: Reviewer role, separate read-only backend invocation, diff/template handoff, result and session resume
- Closure path: Skill directs host to spot-check claims and review diffs, send failed evidence back or repair, apply only accepted work
- Boundary reachability: Shipped installable skill explicitly supplies adversarial second opinion from different family, reviewer role and corrective instructions
- Why this is / is not agent-owned: Host and separate reviewer exercise judgment; ordinary verify command alone does not count
- Evidence: [skills/agentmux/SKILL.md](https://github.com/adam0307a/agentmux/blob/23ff6458a4654e952d70c8cb583bf0ff52398ea2/skills/agentmux/SKILL.md); [src/roles.rs](https://github.com/adam0307a/agentmux/blob/23ff6458a4654e952d70c8cb583bf0ff52398ea2/src/roles.rs); [src/pipeline.rs](https://github.com/adam0307a/agentmux/blob/23ff6458a4654e952d70c8cb583bf0ff52398ea2/src/pipeline.rs); [src/backends/mod.rs](https://github.com/adam0307a/agentmux/blob/23ff6458a4654e952d70c8cb583bf0ff52398ea2/src/backends/mod.rs); [agents.example.toml](https://github.com/adam0307a/agentmux/blob/23ff6458a4654e952d70c8cb583bf0ff52398ea2/agents.example.toml)
- Basis: structural
- Confidence: medium
- Caveats: No live isolation or independence test; generic same-chain routine review alone not credited.
- Claim being audited: correctness of worker code or stated findings.
- Ordinary reporting path: worker output and worktree result.
- Complementary access path: separately launched read-only different-family reviewer and host spot-check of source/diff.
- Independence boundary: distinct backend/session and source evidence; caller selects, not producer self-review.
- Who acts on findings: skill-enabled host selects correction, resume or selective application.

## S4 — Outside-and-then intelligence

- State: —
- Function: No supplied prospective external adaptation loop
- Disturbance / variety regulated: Changing quota, availability and project context
- Decisive decision or feedback right: No evidence of prospective options returned to capability control
- Decision owner: Operator chooses config; runtime uses fallback
- Supporting / enforcement mechanisms: Quota store, discovery, memory, roles and pipeline configuration
- Closure path: Immediate routing and context reuse only
- Why this is / is not agent-owned: Quota visibility and memory are not future-oriented capability adaptation
- Evidence: [src/quota/mod.rs](https://github.com/adam0307a/agentmux/blob/23ff6458a4654e952d70c8cb583bf0ff52398ea2/src/quota/mod.rs); [src/config.rs](https://github.com/adam0307a/agentmux/blob/23ff6458a4654e952d70c8cb583bf0ff52398ea2/src/config.rs); [src/memory.rs](https://github.com/adam0307a/agentmux/blob/23ff6458a4654e952d70c8cb583bf0ff52398ea2/src/memory.rs); [skills/agentmux/SKILL.md](https://github.com/adam0307a/agentmux/blob/23ff6458a4654e952d70c8cb583bf0ff52398ea2/skills/agentmux/SKILL.md); [README.md](https://github.com/adam0307a/agentmux/blob/23ff6458a4654e952d70c8cb583bf0ff52398ea2/README.md)
- Basis: structural
- Confidence: medium
- Caveats: Roadmap smarter quota routing is not shipped.

### Absence scope

- Surfaces inspected: Quota detection, backend discovery/fallback, session memory, role/pipeline configuration, roadmap and skill
- Plausible first-party paths checked: Availability sensing, backend switch, user-edited roles, memory export
- Why no material first-party path remains: Present task routing or persistence; no first-party prospective options-to-current-capability loop or parent closure.

## S5 — Policy and identity

- State: —
- Function: No supplied ultimate-policy decision loop
- Disturbance / variety regulated: Permissions, defaults, user preferences
- Decisive decision or feedback right: No identity-level issue/return path established
- Decision owner: User supplies settings; runtime enforces
- Supporting / enforcement mechanisms: Config, role permission, worktree apply/discard, skill rules
- Closure path: Parameters constrain individual tasks; no policy matter reaching ultimate authority and returning
- Why this is / is not agent-owned: Generic permission and acceptance choices are not S5
- Evidence: [src/config.rs](https://github.com/adam0307a/agentmux/blob/23ff6458a4654e952d70c8cb583bf0ff52398ea2/src/config.rs); [src/roles.rs](https://github.com/adam0307a/agentmux/blob/23ff6458a4654e952d70c8cb583bf0ff52398ea2/src/roles.rs); [src/tui/app.rs](https://github.com/adam0307a/agentmux/blob/23ff6458a4654e952d70c8cb583bf0ff52398ea2/src/tui/app.rs); [skills/agentmux/SKILL.md](https://github.com/adam0307a/agentmux/blob/23ff6458a4654e952d70c8cb583bf0ff52398ea2/skills/agentmux/SKILL.md)
- Basis: structural
- Confidence: high
- Caveats: Product development governance excluded.

### Absence scope

- Surfaces inspected: Config/role editor, TUI acceptance, permissions, embedded skill and contribution surfaces
- Plausible first-party paths checked: Role defaults, safety rules, human apply/discard, repo maintainer governance
- Why no material first-party path remains: Operational settings and local approval, no supplied identity-level dispute/decision/return loop.

## Recursion

Worker roles and pipelines do not demonstrate recursive viable systems.

## Variety and escalation

Fallback absorbs backend errors, verification failure returns evidence, cancel signals stop active jobs. Skill-enabled host absorbs scope and quality disturbances.

## Evidence gaps

Pinned source review only. No live model/provider invocation, independent secondary assessment or security validation. S2/S3* depend on supported installed-skill mode; S3 is constructor-level job-portfolio control, not automatic resource policy.
