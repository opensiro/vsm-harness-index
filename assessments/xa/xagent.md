---
harness_id: xagent
project_name: xagent
repository: https://github.com/atbe/xagent
review_ref: 86f42e0f9899aa20db85b74015a96e503ef6e32f
reviewed_at: 2026-12-10
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: C
autonomy_s3: —
autonomy_s3_star: C
autonomy_s4: —
autonomy_s5: —
---
# xagent

## Review boundary

- System in focus: shipped CLI/MCP delegation harness and explicitly launched backend sessions.
- Purpose and identity: execute cross-model delegated coding, retrieval and review work through existing CLI subscriptions.
- Relevant environment: caller agent/operator, local repositories, installed backend CLIs, availability, billing and process failures.
- Standard-distribution boundary: Go binary, supported CLI/MCP modes, run artifacts and backend execution.
- Credited operating / distribution surfaces: CLI/MCP dispatch, RunSingle/RunFanout/ResumeRun, backend child invocation, worktree and run records.
- Adjacent first-party surfaces excluded from ownership: release pipeline, formal model, tests, maintainer development and arbitrary external caller orchestration.
- First-party operating / deployment modes considered: single delegate, fanout, read-only cross-family review, isolated writes, resume, show/stats, operator CLI and MCP.
- Recursion level: one xagent deployment coordinating delegated sessions, not vendor or host organization.
- Reviewed revision: 86f42e0f9899aa20db85b74015a96e503ef6e32f
- Observation date: 2026-12-10
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The Go binary launches supported model CLI processes with prompt, working directory, read/write constraints and selected model. RunSingle resolves backend health, retries and fallbacks within one deadline, parses results and records output/session/git summaries. RunFanout starts distinct sessions concurrently; worktree mode gives each its own branch and directory. MCP exposes run, fanout, resume, list, show, stats and cleanup. [internal/xagent/runner.go](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/runner.go); [internal/xagent/mcp.go](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/mcp.go); [internal/xagent/worktree.go](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/worktree.go); [docs/architecture.md](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/docs/architecture.md).

## Operational model

Delegated sessions choose substantive analysis or edits and return outcomes. Caller chooses prompt/model/mode and can resume. Runtime enforces constraints, not model discretion. Unrelated host capabilities are excluded.

## S1 — Operations

- State: A
- Function: Delegated coding, analysis and review
- Disturbance / variety regulated: Task ambiguity and source/tool feedback
- Decisive decision or feedback right: Choose substantive analysis or edits
- Decision owner: Launched backend agent
- Supporting / enforcement mechanisms: RunSingle builds backend command, constrains mode, parses output and saves session
- Closure path: Agent output returned via CLI/MCP; resume uses stored session ID
- Boundary reachability: Standard run/delegate_run actually launches installed coding agents
- Why this is / is not agent-owned: Without the agent, deterministic transport cannot decide task outcomes
- Evidence: [internal/xagent/runner.go](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/runner.go); [internal/xagent/mcp.go](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/mcp.go); [README.md](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/README.md)
- Basis: structural
- Confidence: high
- Caveats: Installed authenticated backend needed; no live invocation.

## S2 — Coordination

- State: C
- Function: Attenuate interference between parallel write sessions
- Disturbance / variety regulated: Concurrent writes in one checkout
- Decisive decision or feedback right: Choose worktree isolation and follow-up disposition
- Decision owner: Caller selects isolation; autonomous coordination loop requires composition
- Supporting / enforcement mechanisms: RunFanout, CreateWorktree, per-run git status/diff
- Closure path: Separate execution directories prevent conflicting writes; return branch/diff metadata for follow-up
- Boundary reachability: Fanout accepts worktree=true and returns each record
- Why this is / is not agent-owned: Isolation is enforced, not an autonomous arbitration decision
- Evidence: [internal/xagent/runner.go](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/runner.go); [internal/xagent/worktree.go](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/worktree.go); [internal/xagent/mcp.go](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/mcp.go)
- Basis: structural
- Confidence: medium
- Caveats: No automatic integration or conflict arbitration.
- Distinct S1 units: concurrently executing delegated coding sessions with separate outcomes.
- Inter-S1 disturbance: competing writes in shared checkout.
- Attenuating coordination relation: per-run Git worktree isolation.
- Feedback into subsequent S1 behaviour: isolated execDir bounds mutations; returned worktree evidence supports resumed/new work.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: explicit isolation specifically attenuates concurrent write interference.

## S3 — Inside-and-now control

- State: —
- Function: No supplied whole-deployment current-regulation decision loop
- Disturbance / variety regulated: Per-run failures, timeout, aggregate cost visibility
- Decisive decision or feedback right: No evidenced whole-current resource/commitment decision
- Decision owner: Caller sets per-run limits; runtime enforces
- Supporting / enforcement mechanisms: Retries, timeout, semaphore, stats, list/show
- Closure path: Individual recovery/reporting; no whole-current return loop
- Why this is / is not agent-owned: Aggregate statistics plus individual task controls do not establish whole-system regulation
- Evidence: [internal/xagent/runner.go](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/runner.go); [internal/xagent/stats.go](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/stats.go); [internal/xagent/mcp.go](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/mcp.go); [internal/xagent/config.go](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/config.go)
- Basis: structural
- Confidence: medium
- Caveats: Host may build its own controller.

### Absence scope

- Surfaces inspected: MCP/CLI dispatch, run/fanout/resume, stats and configuration
- Plausible first-party paths checked: Aggregate stats, timeout budget, fanout concurrency, fallback, cancellation and cleanup, operator invocation
- Why no material first-party path remains: Reporting is separate from task-specific settings; no supplied whole-deployment commitment adjustment or qualifying parent mode.

## S3* — Complementary audit

- State: C
- Function: Complementary cross-family review of raw project artifacts
- Disturbance / variety regulated: Correlated reviewer blind spots and unverified code claims
- Decisive decision or feedback right: Independently inspect diff and judge producer claim
- Decision owner: Alternate backend reviewer when selected; caller composes trigger and corrective disposition
- Supporting / enforcement mechanisms: Alternative-family model selection, independent read invocation, output, git-status tripwire
- Closure path: Findings return to caller who may resume or delegate correction; corrective authority not wired
- Boundary reachability: Documented adversarial cross-family review via standard delegate_run/fanout read mode
- Why this is / is not agent-owned: Specific independent review path supplied, but trigger and corrective closure require composition
- Evidence: [README.md](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/README.md); [internal/xagent/models.go](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/models.go); [internal/xagent/runner.go](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/runner.go); [internal/xagent/mcp.go](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/mcp.go)
- Basis: structural
- Confidence: medium
- Caveats: Different family is not proof of total independence or secure isolation.
- Claim being audited: correctness or omissions of producer's code/diff.
- Ordinary reporting path: producer's own output/diff summary.
- Complementary access path: separately launched alternative model inspecting repository or staged diff.
- Independence boundary: different model family, fresh invocation and read mode; shared workspace and supplied prompt limit independence.
- Who acts on findings: caller/operator selects correction or acceptance and invokes follow-up.

## S4 — Outside-and-then intelligence

- State: —
- Function: No supplied prospective external adaptation loop
- Disturbance / variety regulated: Backend availability, models, new releases
- Decisive decision or feedback right: No prospective options-to-capability decision
- Decision owner: User configures or updates; runtime chooses fallback
- Supporting / enforcement mechanisms: Doctor, roster, config loader, upgrade checks
- Closure path: Immediate compatibility/recovery or binary replacement, not prospective options returned through S3
- Why this is / is not agent-owned: Availability sensing and updates do not establish future-oriented adaptation
- Evidence: [internal/xagent/models.go](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/models.go); [internal/xagent/config.go](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/config.go); [internal/xagent/upgrade.go](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/upgrade.go); [internal/xagent/runner.go](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/runner.go)
- Basis: structural
- Confidence: high
- Caveats: External host may use data in its own S4.

### Absence scope

- Surfaces inspected: Model roster, config, doctor/upgrade interfaces, runtime fallback and stats
- Plausible first-party paths checked: Backend probes, alternative model selection, self-update and operator configuration
- Why no material first-party path remains: Present execution selection or binary replacement only; no prospective deliberation and return to current control.

## S5 — Policy and identity

- State: —
- Function: No supplied ultimate-policy/identity decision loop
- Disturbance / variety regulated: Billing mode, recursion limit and permission settings
- Decisive decision or feedback right: No identity-level issue resolution established
- Decision owner: User/developer supplies fixed settings; runtime enforces
- Supporting / enforcement mechanisms: Auth precedence, recursion guard, configuration and sandbox
- Closure path: Configured parameters govern calls; no identity issue/authority/return path
- Why this is / is not agent-owned: Static policy and per-call switches are not S5
- Evidence: [internal/xagent/auth.go](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/auth.go); [internal/xagent/config.go](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/config.go); [internal/xagent/runner.go](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/runner.go); [internal/xagent/mcp.go](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/mcp.go)
- Basis: structural
- Confidence: high
- Caveats: Maintainer governance outside boundary.

### Absence scope

- Surfaces inspected: Configuration, auth, recursion guards, runtime options, MCP/CLI and contributor/release documentation
- Plausible first-party paths checked: Operator auth policy, tool allowlist, recursion limits, developer releases and caller control
- Why no material first-party path remains: Only preselected policy enforcement or local operation decisions; no identity-level decision/return loop.

## Recursion

Depth-bounded nested tasks are not proven recursive viability.

## Variety and escalation

Transient and idle errors trigger bounded retry/fallback, permission or integrity failures return to caller; operational enforcement is not higher-function ownership.

## Evidence gaps

Pinned source review only; no live backend calls, independent secondary assessment or security validation. S2 and S3* require composed closure. No unified current-control or prospective governance loop established.
