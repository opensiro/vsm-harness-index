---
harness_id: agentspace
project_name: AgentSpace
repository: https://github.com/hugoev/AgentSpace
review_ref: c622a565059bada1d58b06e9eba5f7ac92fb22b4
reviewed_at: 2026-12-08
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: —
autonomy_s3: P
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---

# AgentSpace

## Review boundary

- System in focus: One AgentSpace CLI coding session, including its first-party Go engine and supported operator interface.
- Purpose and identity: Perform repository software-engineering work on a user's goal through a model/tool loop.
- Relevant environment: Project workspace, model endpoints, shell/build/test tools, local files, Git and operator.
- Standard-distribution boundary: Shipped CLI, engine, tools, session/memory, workspace, sandbox, extension loading and interactive/headless modes; configured model is the operational agent. User-authored external MCP or script behavior is not assumed.
- Credited operating / distribution surfaces: cmd/agentspace, internal/app, internal/ui, internal/tools, internal/context, internal/llm, internal/workspace, internal/ext and internal/sandbox.
- Adjacent first-party surfaces excluded from ownership: Benchmark runner, test fixtures, repository development and release activity; tests may corroborate behavior, not supply owners.
- First-party operating / deployment modes considered: Interactive and one-shot TTY, piped/headless single task, optional AGENTSPACE_WORKTREE=1 isolation, direct workspace, resume.
- Recursion level: Single CLI harness/session, not an organization of independently launched processes or the upstream developer team.
- Reviewed revision: c622a565059bada1d58b06e9eba5f7ac92fb22b4
- Observation date: 2026-12-08
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The entry point discovers providers, creates or reopens a session and constructs a single Engine; optional worktree isolation is explicitly environment-enabled, not universal. The engine supplies read/edit/search/shell plus lazy extensions, fingerprints the workspace, records assistant/tool messages, compacts context using a fast provider where available and repeats until a response or guard. A deterministic classifier builds an acceptance hint from prompt keywords and stack. Automatic verification runs lint/build/tests and optional diff hygiene on changed files; a failed digest is fed back at most twice, not a guarantee of success. The TUI streams tool/usage evidence and permits cancellation, undo, model switching and optional worktree application. Repository memory stores limited workflow facts rather than an autonomous capability planner. See [cmd/agentspace/main.go](https://github.com/hugoev/AgentSpace/blob/c622a565059bada1d58b06e9eba5f7ac92fb22b4/cmd/agentspace/main.go), [internal/app/engine.go](https://github.com/hugoev/AgentSpace/blob/c622a565059bada1d58b06e9eba5f7ac92fb22b4/internal/app/engine.go), [internal/tools/registry.go](https://github.com/hugoev/AgentSpace/blob/c622a565059bada1d58b06e9eba5f7ac92fb22b4/internal/tools/registry.go), [internal/ui/tui.go](https://github.com/hugoev/AgentSpace/blob/c622a565059bada1d58b06e9eba5f7ac92fb22b4/internal/ui/tui.go), [internal/context/memory.go](https://github.com/hugoev/AgentSpace/blob/c622a565059bada1d58b06e9eba5f7ac92fb22b4/internal/context/memory.go).

## Operational model

The ordinary operational unit is one model-driven coding loop responsible for investigating, editing and checking a repository. The agent owns the choice of tool and next response; deterministic classification, permissions, worktree, spend/loop guards and verification constrain and report that work. The interactive workspace operator owns current intervention/rollback decisions in the supervised session, not autonomous S3 discretion. Fast-tier context compaction does not independently produce a separate operational outcome. No product-level authority is borrowed from maintainers or external extensions.

## S1 — Operations

- State: A
- Function: Transform user coding goals into repository investigation, changes and reports.
- Disturbance / variety regulated: Uncertain source state, tool errors and test outcomes.
- Decisive decision or feedback right: Choose investigation, edit, command, corrective step or final response.
- Decision owner: Primary model in the active Engine loop.
- Supporting / enforcement mechanisms: Tool registry, sandbox, session store, classifier, limits and verifier.
- Closure path: Model stream yields tool calls; engine executes and appends results, then calls the model again; failed verification digest can trigger corrective tool choices.
- Boundary reachability: CLI run constructs Engine and dispatches RunTurn through TUI or headless; registry mounts core tools without custom agent assembly.
- Why this is / is not agent-owned: Without the primary model the runtime cannot select the ordinary discretionary coding operations.
- Evidence: [cmd/agentspace/main.go](https://github.com/hugoev/AgentSpace/blob/c622a565059bada1d58b06e9eba5f7ac92fb22b4/cmd/agentspace/main.go); [internal/app/engine.go](https://github.com/hugoev/AgentSpace/blob/c622a565059bada1d58b06e9eba5f7ac92fb22b4/internal/app/engine.go) (NewEngine, RunTurn, executeToolCalls); [internal/tools/registry.go](https://github.com/hugoev/AgentSpace/blob/c622a565059bada1d58b06e9eba5f7ac92fb22b4/internal/tools/registry.go).
- Basis: explicit
- Confidence: high
- Caveats: Configured provider required; static source review, not executed model trial.


## S2 — Coordination

- State: —
- Function: No inter-S1 coordination relation established at this session boundary.
- Disturbance / variety regulated: Tool call ordering and isolated workspace mutations are within one operation.
- Decisive decision or feedback right: No distinct inter-S1 adjustment right found.
- Decision owner: Not applicable.
- Supporting / enforcement mechanisms: Read-only tool parallelism, serial mutations, optional worktree, queued prompts.
- Closure path: Not applicable.
- Why this is / is not agent-owned: No separate S1 units and specific inter-unit interference are established.
- Evidence: [cmd/agentspace/main.go](https://github.com/hugoev/AgentSpace/blob/c622a565059bada1d58b06e9eba5f7ac92fb22b4/cmd/agentspace/main.go); [internal/app/engine.go](https://github.com/hugoev/AgentSpace/blob/c622a565059bada1d58b06e9eba5f7ac92fb22b4/internal/app/engine.go) (executeToolCalls); [internal/workspace/worktree.go](https://github.com/hugoev/AgentSpace/blob/c622a565059bada1d58b06e9eba5f7ac92fb22b4/internal/workspace/worktree.go); [internal/ui/tui.go](https://github.com/hugoev/AgentSpace/blob/c622a565059bada1d58b06e9eba5f7ac92fb22b4/internal/ui/tui.go).
- Basis: structural
- Confidence: high
- Caveats: Independent concurrent external CLI processes are outside the single-session system.

### Absence scope

- Surfaces inspected: CLI entry, engine, registry, workspace and TUI; provider tiers.
- Plausible first-party paths checked: Parallel read calls, serial mutation calls, worktree isolation, fast-tier compaction, queued prompts.
- Why no material first-party path remains: All are local execution/support paths in one coding loop; no shipped mechanism adjusts interaction between distinct operational units.


## S3 — Inside-and-now control

- State: P
- Function: Supervised current-session intervention over the coding commitment and workspace state.
- Disturbance / variety regulated: Repeated tool failure, alternating diffs, excessive spend and unwanted current changes.
- Decisive decision or feedback right: After a whole-session halt or observed trajectory, decide whether to roll back the turn, revise the goal or continue; in isolation choose whether to apply the workspace result.
- Decision owner: Legitimate workspace/session operator in the interactive mode.
- Supporting / enforcement mechanisms: Deterministic cost, failure and oscillation breaker; TUI live feed, diff, session totals, undo, worktree application and checkpoint machinery.
- Closure path: RunTurn returns BreakerTrip; TUI reports reason and available intervention; operator /undo rewinds session and restores files or worktree; follow-up RunTurn consumes the rewound session and workspace. Application changes the parent workspace if chosen.
- Boundary reachability: Interactive entry wires TUI to the same Engine; its breaker feedback and slash commands execute on that engine and store, including optional isolated worktree.
- Why this is / is not agent-owned: The breaker enforces predetermined constraints, while operator chooses corrective intervention; removing operator leaves halt but not that discretionary recovery. No autonomous whole-session intervention actor or function-specific agent constructor established.
- Whole-system current view: At this single-session recursion: live tool trajectory, current provider/session, cumulative usage, breaker reason, changed files/diff and session head.
- Current-control decision scope: Rollback or preserve current work, revise current commitment and decide subsequent continuation; not ultimate policy or generic permission alone.
- Evidence: [internal/app/circuit_breaker.go](https://github.com/hugoev/AgentSpace/blob/c622a565059bada1d58b06e9eba5f7ac92fb22b4/internal/app/circuit_breaker.go) (RecordCost, RecordToolResult, RecordDiff); [internal/app/engine.go](https://github.com/hugoev/AgentSpace/blob/c622a565059bada1d58b06e9eba5f7ac92fb22b4/internal/app/engine.go) (RunTurn, RestoreTurnFiles); [internal/ui/tui.go](https://github.com/hugoev/AgentSpace/blob/c622a565059bada1d58b06e9eba5f7ac92fb22b4/internal/ui/tui.go) (startTurnAsync, executePrompt, handleSlash /diff and /undo); [internal/workspace/worktree.go](https://github.com/hugoev/AgentSpace/blob/c622a565059bada1d58b06e9eba5f7ac92fb22b4/internal/workspace/worktree.go).
- Basis: structural
- Confidence: medium
- Caveats: P is scoped to interactive operator recovery, not headless execution, and not a multi-session portfolio controller. No guarantee of verification success or rollback success.


## S3* — Complementary audit

- State: —
- Function: No independently owned complementary audit loop established.
- Disturbance / variety regulated: Unreliable completion claims are checked by normal turn QA.
- Decisive decision or feedback right: No separate complementary audit judgment right supplied.
- Decision owner: Not applicable; verifier executes predetermined checks, producing agent receives failures.
- Supporting / enforcement mechanisms: Verify-Before-Finish, sandbox, lint/typecheck/test and diff hygiene.
- Closure path: Ordinary operational repair: failure digest appended to same model conversation with bounded retries.
- Why this is / is not agent-owned: No separate complementary audit actor or audit-specific constructor is wired; a deterministic check alone does not establish this ownership.
- Evidence: [internal/workspace/verifier.go](https://github.com/hugoev/AgentSpace/blob/c622a565059bada1d58b06e9eba5f7ac92fb22b4/internal/workspace/verifier.go); [internal/app/engine.go](https://github.com/hugoev/AgentSpace/blob/c622a565059bada1d58b06e9eba5f7ac92fb22b4/internal/app/engine.go) (no-tool finish branch); [internal/ui/headless.go](https://github.com/hugoev/AgentSpace/blob/c622a565059bada1d58b06e9eba5f7ac92fb22b4/internal/ui/headless.go); [internal/tools/registry.go](https://github.com/hugoev/AgentSpace/blob/c622a565059bada1d58b06e9eba5f7ac92fb22b4/internal/tools/registry.go).
- Basis: structural
- Confidence: medium
- Caveats: Direct test/diff access is real but used as regular completion QA; external reviewers could be configured outside this boundary.

### Absence scope

- Surfaces inspected: Engine finalization, verifier, tool registry, TUI/headless feedback and source tree.
- Plausible first-party paths checked: Independent observation of changes, sandboxed test checks, fast model tier, extensions.
- Why no material first-party path remains: Tests and hygiene are routine task checks; the fast tier compacts context, and generic extensions do not supply audit-specific actor/authority/closure.


## S4 — Outside-and-then intelligence

- State: —
- Function: No prospective capability adaptation decision loop established.
- Disturbance / variety regulated: Current task stack, available providers and remembered workflow facts.
- Decisive decision or feedback right: No future-facing external adaptation judgment supplied.
- Decision owner: Not applicable.
- Supporting / enforcement mechanisms: Provider discovery and switching, fingerprinting, memory, extension loading.
- Closure path: Routine configuration or reuse of facts; no evidenced prospective adaptation option returned to control.
- Why this is / is not agent-owned: The current-task classifier, memory rule and model routing do not autonomously or through a supported parent loop decide future capability adaptation.
- Evidence: [internal/context/memory.go](https://github.com/hugoev/AgentSpace/blob/c622a565059bada1d58b06e9eba5f7ac92fb22b4/internal/context/memory.go); [internal/app/classifier.go](https://github.com/hugoev/AgentSpace/blob/c622a565059bada1d58b06e9eba5f7ac92fb22b4/internal/app/classifier.go); [internal/app/engine.go](https://github.com/hugoev/AgentSpace/blob/c622a565059bada1d58b06e9eba5f7ac92fb22b4/internal/app/engine.go); [internal/llm/router.go](https://github.com/hugoev/AgentSpace/blob/c622a565059bada1d58b06e9eba5f7ac92fb22b4/internal/llm/router.go); [internal/ui/tui.go](https://github.com/hugoev/AgentSpace/blob/c622a565059bada1d58b06e9eba5f7ac92fb22b4/internal/ui/tui.go); [internal/ext/instructions.go](https://github.com/hugoev/AgentSpace/blob/c622a565059bada1d58b06e9eba5f7ac92fb22b4/internal/ext/instructions.go).
- Basis: structural
- Confidence: medium
- Caveats: Model switching changes current provider, but no shipped external-and-prospective deliberation path is shown.

### Absence scope

- Surfaces inspected: Provider router, instructions, memory, engine and operator controls.
- Plausible first-party paths checked: Provider sensing and switch, verified-turn fact extraction, task planning and skill loading.
- Why no material first-party path remains: These select available resources or store immediate workflow facts, not prospective alternatives derived from external change with an adaptation decision and return path.


## S5 — Policy and identity

- State: —
- Function: No runtime identity/ultimate-policy decision loop established.
- Disturbance / variety regulated: Static task boundaries, tool permissions and user instructions.
- Decisive decision or feedback right: No identity/ultimate-policy matter routed to a legitimate deciding authority and returned.
- Decision owner: Not applicable.
- Supporting / enforcement mechanisms: Base system prompt, loaded instructions, confirmation callback, sandbox and operator settings.
- Closure path: Existing rules constrain tasks; no higher-order identity or policy revision closure.
- Why this is / is not agent-owned: Task prompts, permission approval and provider switches are not identity-level governance.
- Evidence: [internal/app/engine.go](https://github.com/hugoev/AgentSpace/blob/c622a565059bada1d58b06e9eba5f7ac92fb22b4/internal/app/engine.go) (BaseSystemPrompt); [internal/ext/instructions.go](https://github.com/hugoev/AgentSpace/blob/c622a565059bada1d58b06e9eba5f7ac92fb22b4/internal/ext/instructions.go); [internal/tools/registry.go](https://github.com/hugoev/AgentSpace/blob/c622a565059bada1d58b06e9eba5f7ac92fb22b4/internal/tools/registry.go); [internal/ui/tui.go](https://github.com/hugoev/AgentSpace/blob/c622a565059bada1d58b06e9eba5f7ac92fb22b4/internal/ui/tui.go); [cmd/agentspace/main.go](https://github.com/hugoev/AgentSpace/blob/c622a565059bada1d58b06e9eba5f7ac92fb22b4/cmd/agentspace/main.go).
- Basis: structural
- Confidence: medium
- Caveats: Operator can edit project guidance externally; no first-party policy issue/decision/return channel demonstrated.

### Absence scope

- Surfaces inspected: Engine prompt and extension loading, CLI/TUI, registry, sandbox boundary.
- Plausible first-party paths checked: System prompt, AGENTS/CLAUDE/skills instructions, confirmation and operator recovery.
- Why no material first-party path remains: Rules are loaded or enforced; current intervention and general configuration do not establish an identity/ultimate-policy feedback loop.


## Recursion

One operational loop; a utility fast-model context compactor and tools do not establish additional viable recursive units. Multiple externally launched sessions are excluded.

## Variety and escalation

Agent adapts task-level actions to tool outcomes; guards limit spend, repetitive failures and diff oscillation. Interactive operator can inspect and rewind. Verification can return failures to the same model; retries are bounded. Headless errors return to caller without an assumed parent decision loop.

## Evidence gaps

Pinned first-party source inspection only; no live provider, integration, or independent secondary assessment run. External custom scripts/MCP behavior, provider quality and sandbox platform behavior are not credited. S3 parent mode is limited to the observed interactive recovery path; no cross-session authority claimed.
