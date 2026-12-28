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
- Closure path: MCP dispatch invokes RunSingle; a distinct run ID and backend session are persisted before/after subprocess execution, and parsed output returns with status. ResumeRunWithOptions reuses the recorded session and execution directory. This is a runtime-bound agent session, not only a prompt template.
- Boundary reachability: Standard run/delegate_run actually launches installed coding agents
- Why this is / is not agent-owned: Without the agent, deterministic transport cannot decide task outcomes
- Evidence: [internal/xagent/runner.go](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/runner.go); [internal/xagent/mcp.go](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/mcp.go); [README.md](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/README.md); [internal/xagent/mcp.go:340-587](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/mcp.go#L340-L587); [internal/xagent/runner.go:785-858](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/runner.go#L785-L858); [internal/xagent/runner.go:1065-1130](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/runner.go#L1065-L1130); [internal/xagent/runner_integration_test.go:116-218](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/runner_integration_test.go#L116-L218)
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
- Closure path: RunFanout starts one RunSingle per model and propagates Worktree. Each worker receives its own execDir from CreateWorktree; the result records the branch and git status/diff stat. The caller can choose a follow-up using that run's recorded session and execDir. This is specifically a parallel-write isolation constructor; xagent does not assign disjoint tasks or resolve competing patches autonomously.
- Boundary reachability: Fanout accepts worktree=true and returns each record
- Why this is / is not agent-owned: Isolation is enforced, not an autonomous arbitration decision
- Evidence: [internal/xagent/runner.go](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/runner.go); [internal/xagent/worktree.go](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/worktree.go); [internal/xagent/mcp.go](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/mcp.go); [internal/xagent/mcp.go:90-133](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/mcp.go#L90-L133); [internal/xagent/runner.go:811-833](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/runner.go#L811-L833); [internal/xagent/runner.go:1198-1319](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/runner.go#L1198-L1319); [internal/xagent/worktree.go:37-62](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/worktree.go#L37-L62); [internal/xagent/runner.go:1145-1168](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/runner.go#L1145-L1168)
- Basis: structural
- Confidence: high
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
- Closure path: The fanout semaphore is per invocation. Recent run metadata and aggregated statistics are observation only; the listed tools expose resume/cleanup, not a deployment-wide priority, resource allocation, or current commitment controller. Ordinary request timeouts, fallback and cancelling the invocation are not a separate parent control mode.
- Why this is / is not agent-owned: Aggregate statistics plus individual task controls do not establish whole-system regulation
- Evidence: [internal/xagent/runner.go](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/runner.go); [internal/xagent/stats.go](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/stats.go); [internal/xagent/mcp.go](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/mcp.go); [internal/xagent/config.go](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/config.go); [internal/xagent/mcp.go:139-179](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/mcp.go#L139-L179); [internal/xagent/runner.go:1198-1319](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/runner.go#L1198-L1319); [internal/xagent/runner.go:1322-1378](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/runner.go#L1322-L1378); [internal/xagent/stats.go:254-330](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/stats.go#L254-L330)
- Basis: structural
- Confidence: high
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
- Why this is / is not agent-owned: The explicit alternate-family plus read-only constructor supports fresh direct diff/code inspection, but the README's caller instructions must be manually added; no bundled autonomous audit controller selects the trigger and correction. A different family alone is not independence. C credits the intentionally supplied complementary-review path, not arbitrary external host orchestration.
- Evidence: [README.md](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/README.md); [internal/xagent/models.go](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/models.go); [internal/xagent/runner.go](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/runner.go); [internal/xagent/mcp.go](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/mcp.go); [README.md:24-37](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/README.md#L24-L37); [README.md:213-224](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/README.md#L213-L224); [internal/xagent/mcp.go:66-117](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/mcp.go#L66-L117); [internal/xagent/models.go:396-443](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/models.go#L396-L443); [internal/xagent/runner.go:811-865](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/runner.go#L811-L865); [internal/xagent/runner.go:1065-1130](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/runner.go#L1065-L1130)
- Basis: structural
- Confidence: high
- Caveats: Git-status tripwire is not complete filesystem isolation and runs on the read/non-worktree branch; read+worktree takes the worktree summary branch. No live reviewer model or security test was executed.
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
- Closure path: Alternative-family selection filters currently available backends; user config changes effective roster; upgrade resolves and installs an already published release. These are present routing/configuration and release consumption, not an external prospective adaptation option returned to current capability.
- Why this is / is not agent-owned: Availability sensing and updates do not establish future-oriented adaptation
- Evidence: [internal/xagent/models.go](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/models.go); [internal/xagent/config.go](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/config.go); [internal/xagent/upgrade.go](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/upgrade.go); [internal/xagent/runner.go](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/runner.go); [internal/xagent/models.go:396-443](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/models.go#L396-L443); [internal/xagent/config.go:78-154](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/config.go#L78-L154); [internal/xagent/upgrade.go:126-246](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/upgrade.go#L126-L246)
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
- Closure path: Auth and recursive delegation limits constrain calls; operator-selected config and per-request flags do not provide identity-level issue escalation or a returned ultimate policy decision.
- Why this is / is not agent-owned: Static policy and per-call switches are not S5
- Evidence: [internal/xagent/auth.go](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/auth.go); [internal/xagent/config.go](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/config.go); [internal/xagent/runner.go](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/runner.go); [internal/xagent/mcp.go](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/mcp.go); [internal/xagent/auth.go:30-65](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/auth.go#L30-L65); [internal/xagent/auth.go:161-224](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/auth.go#L161-L224); [internal/xagent/runner.go:175-225](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/runner.go#L175-L225); [internal/xagent/mcp.go:66-135](https://github.com/atbe/xagent/blob/86f42e0f9899aa20db85b74015a96e503ef6e32f/internal/xagent/mcp.go#L66-L135)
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

Same-ref evidence deepening under Index issue #3953 (batch #3942). Each function was revalidated against the exact pinned entry points and return paths; all six states are unchanged. High confidence here refers to structural classification at the declared CLI/MCP boundary, not measured performance or security guarantees. No provider-backed run or independent secondary semantic assessment was performed. S2 and S3* remain C: their caller-composed decision/return loops are not autonomous.
