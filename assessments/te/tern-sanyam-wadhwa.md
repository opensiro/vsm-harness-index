---
harness_id: tern-sanyam-wadhwa
project_name: Tern (Sanyam Wadhwa)
repository: https://github.com/SanyamWadhwa07/tern
review_ref: 82f77c085d28ee395af076dd0da455aa0623a651
reviewed_at: 2026-11-28
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: —
autonomy_s3: —
autonomy_s3_star: C
autonomy_s4: —
autonomy_s5: —
---

# Tern (Sanyam Wadhwa)

## Review boundary

- System in focus: One installed Tern terminal coding run, including the optional completion-check protocol.
- Purpose and identity: Complete a specified workspace coding task using a compact model/tool loop and evidence-bound completion when checks are configured.
- Relevant environment: A local code workspace and compatible model endpoint, with optional caller-supplied test commands and protected evidence paths.
- Standard-distribution boundary: Node CLI, model adapter, tool-call repair and dispatch, completion gate, budgets and run recording.
- Credited operating / distribution surfaces: Single-run loop, read/edit/shell tools, guard and configured completion checks, notes, budgets and CLI/run logging.
- Adjacent first-party surfaces excluded from ownership: External provider, externally authored checks as owners of their assertions, hidden benchmark graders and development CI.
- First-party operating / deployment modes considered: CLI task execution with or without configured checks/protection, and post-run label command as an adjacent observer.
- Recursion level: One coding task attempt and its completion-validation boundary.
- Reviewed revision: 82f77c085d28ee395af076dd0da455aa0623a651
- Observation date: 2026-11-28
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The CLI passes the task, provider and optional audit commands/protected roots to the installed runtime. The model produces calls that are decoded and normalized, dispatched into the workspace, and observed through tool returns. Tern records raw calls, check outcomes and terminal summaries.

## Operational model

The producing model controls workspace actions and initiates completion. The operator can compose a separate check path for the claim using task-specific, independently controlled criteria. The supplied gate enforces the verdict and provides corrective feedback.

## S1 — Operations

- State: A
- Function: Coding work through model-selected local actions.
- Disturbance / variety regulated: Task intent, file contents, results and failures.
- Decisive decision or feedback right: Choose inspection, edits, commands and the moment to submit a completion claim.
- Decision owner: The first-party model-backed coding loop.
- Supporting / enforcement mechanisms: Reply repair, typed workspace tools, protected paths, budget and completion rules.
- Closure path: The runtime appends each tool result to the conversation and the model selects the next action or calls done.
- Boundary reachability: CLI invokes run with a configured provider and workspace. Tool execution is shipped.
- Why this is / is not agent-owned: The producing model controls action selection even when the gate constrains final acceptance.
- Evidence: [src/cli.ts](https://github.com/SanyamWadhwa07/tern/blob/82f77c085d28ee395af076dd0da455aa0623a651/src/cli.ts#L109-L130), [src/agent.ts](https://github.com/SanyamWadhwa07/tern/blob/82f77c085d28ee395af076dd0da455aa0623a651/src/agent.ts#L104-L139), [src/agent.ts](https://github.com/SanyamWadhwa07/tern/blob/82f77c085d28ee395af076dd0da455aa0623a651/src/agent.ts#L151-L185), [src/tools.ts](https://github.com/SanyamWadhwa07/tern/blob/82f77c085d28ee395af076dd0da455aa0623a651/src/tools.ts#L57-L66)
- Basis: Static inspection of pinned first-party implementation.
- Confidence: high
- Caveats: Provider compatibility and local tool behavior are prerequisites.

## S2 — Coordination

- State: —
- Function: Inter-S1 coordination.
- Disturbance / variety regulated: Potential interference among independently executing operating units.
- Decisive decision or feedback right: No inter-agent control or coordination right identified.
- Decision owner: One coding model owns all calls in the scoped run.
- Supporting / enforcement mechanisms: Ordered tool execution and protected shared paths.
- Closure path: All operating returns flow into one conversation.
- Boundary reachability: The shipped entry point creates one run and dispatches one sequence of calls.
- Why this is / is not agent-owned: Shell subprocesses and verification commands do not own separate S1 task choices.
- Evidence: [src/cli.ts](https://github.com/SanyamWadhwa07/tern/blob/82f77c085d28ee395af076dd0da455aa0623a651/src/cli.ts#L109-L125), [src/agent.ts](https://github.com/SanyamWadhwa07/tern/blob/82f77c085d28ee395af076dd0da455aa0623a651/src/agent.ts#L67-L86), [src/agent.ts](https://github.com/SanyamWadhwa07/tern/blob/82f77c085d28ee395af076dd0da455aa0623a651/src/agent.ts#L151-L178)
- Basis: Static inspection of pinned first-party implementation.
- Confidence: medium
- Caveats: Separate processes launched outside this run are outside its coordination scope.

### Absence scope

- Surfaces inspected: CLI construction, model loop, tool dispatcher and completion gate.
- Plausible first-party paths checked: Native simultaneous independent agent runtimes, workspace conflict resolution and feedback between S1 units.
- Why no material first-party path remains: The source shows one producing session and subordinate sequential tool actions.

## S3 — Inside-and-now control

- State: —
- Function: Current control over the whole run.
- Disturbance / variety regulated: Possible resource, commitment or priority intervention during execution.
- Decisive decision or feedback right: No discretionary control surface over allocations or commitments identified.
- Decision owner: Operator supplies start-time constraints; the runtime applies limits.
- Supporting / enforcement mechanisms: Budget thresholds, abort signal, loop stops and check gate.
- Closure path: Limits produce notices, stop the run, or reject one completion claim.
- Boundary reachability: The CLI sets limits before run and the runtime checks them deterministically.
- Why this is / is not agent-owned: The agent adjusts its own task actions within those constraints. There is no aggregate commitment view with returned discretionary intervention.
- Evidence: [src/cli.ts](https://github.com/SanyamWadhwa07/tern/blob/82f77c085d28ee395af076dd0da455aa0623a651/src/cli.ts#L69-L94), [src/cli.ts](https://github.com/SanyamWadhwa07/tern/blob/82f77c085d28ee395af076dd0da455aa0623a651/src/cli.ts#L109-L130), [src/budget.ts](https://github.com/SanyamWadhwa07/tern/blob/82f77c085d28ee395af076dd0da455aa0623a651/src/budget.ts#L25-L50), [src/agent.ts](https://github.com/SanyamWadhwa07/tern/blob/82f77c085d28ee395af076dd0da455aa0623a651/src/agent.ts#L86-L102)
- Basis: Static inspection of pinned first-party implementation.
- Confidence: medium
- Caveats: A supervising process could choose another run outside the assessed boundary.

### Absence scope

- Surfaces inspected: CLI limits, budget/loop code, SIGINT and completion checks.
- Plausible first-party paths checked: Live whole-current resource and commitment intervention from agent or parent.
- Why no material first-party path remains: Fixed ceilings and completion/interrupt controls implement scoped enforcement rather than a native supervisory loop.

## S3* — Complementary audit

- State: C
- Function: Complementary audit of a coding run's completion claim when an independent criterion is composed.
- Disturbance / variety regulated: False completion and compromised or inconsistent workspace evidence.
- Decisive decision or feedback right: Supply the independent criterion and protected evidence scope whose result can reject a done claim.
- Decision owner: The task author or caller composes independent checks and evidence paths. The shipped gate executes the evaluation protocol.
- Supporting / enforcement mechanisms: Separate check list, pre-run protected-path snapshots and structured check outcome record.
- Closure path: On done, the gate restores protected data, reads actual check exits and outputs, records the verdict, and returns failure to the production model for corrective work.
- Boundary reachability: CLI exposes repeatable --check and --protect and invokes the gate inside the native done branch.
- Why this is / is not agent-owned: The model owns the claim but cannot supply its own gate verdict. The caller must configure an independence-preserving evidence and check boundary.
- Evidence: [src/cli.ts](https://github.com/SanyamWadhwa07/tern/blob/82f77c085d28ee395af076dd0da455aa0623a651/src/cli.ts#L13-L27), [src/cli.ts](https://github.com/SanyamWadhwa07/tern/blob/82f77c085d28ee395af076dd0da455aa0623a651/src/cli.ts#L109-L125), [src/gate.ts](https://github.com/SanyamWadhwa07/tern/blob/82f77c085d28ee395af076dd0da455aa0623a651/src/gate.ts#L19-L53), [src/gate.ts](https://github.com/SanyamWadhwa07/tern/blob/82f77c085d28ee395af076dd0da455aa0623a651/src/gate.ts#L57-L86), [src/agent.ts](https://github.com/SanyamWadhwa07/tern/blob/82f77c085d28ee395af076dd0da455aa0623a651/src/agent.ts#L160-L178)
- Basis: Static inspection of pinned first-party implementation.
- Confidence: medium
- Caveats: Ordinary agent-chosen shell tests and the unverified zero-check mode do not establish this case. Static source establishes the configurable mechanism, not guarantees about arbitrary user checks.
- Claim being audited: The model's done claim that the target task is complete.
- Ordinary reporting path: Its summary and normal workspace tool feedback inside the coding turn.
- Complementary access path: Caller-configured commands independently inspect the actual workspace after restoring any caller-protected artifacts.
- Independence boundary: Inputs `--check` and `--protect` enter from the caller as run options, separately from the model's done summary and tool calls. Effective independence depends on the composed criterion and protection.
- Who acts on findings: The gate denies acceptance on failed checks or detected tampering and the producing model receives the findings and may revise the workspace.

## S4 — Outside-and-then intelligence

- State: —
- Function: Outside-and-then adaptation.
- Disturbance / variety regulated: Potential changes in future task capability or model environment.
- Decisive decision or feedback right: No shipped prospective selection and returned adoption loop identified.
- Decision owner: Caller selects the model and constraints; the run manages task-local notes.
- Supporting / enforcement mechanisms: Context trimming, notes, run results and an optional post-run external label.
- Closure path: Notes feed the same run, while labels append observational results.
- Boundary reachability: The CLI and label helper expose the recorded results independently of runtime model selection.
- Why this is / is not agent-owned: The packaged runtime does not convert labels or prospective measurements into governed future capability changes.
- Evidence: [src/cli.ts](https://github.com/SanyamWadhwa07/tern/blob/82f77c085d28ee395af076dd0da455aa0623a651/src/cli.ts#L58-L79), [src/agent.ts](https://github.com/SanyamWadhwa07/tern/blob/82f77c085d28ee395af076dd0da455aa0623a651/src/agent.ts#L86-L102), [src/runlog.ts](https://github.com/SanyamWadhwa07/tern/blob/82f77c085d28ee395af076dd0da455aa0623a651/src/runlog.ts#L44-L61)
- Basis: Static inspection of pinned first-party implementation.
- Confidence: medium
- Caveats: External benchmarking can inform maintainers.

### Absence scope

- Surfaces inspected: Model configuration, notes, trajectory logging and post-run grading.
- Plausible first-party paths checked: Future capability selection or a parent-directed adaptation return from external benchmarking.
- Why no material first-party path remains: The notes preserve task context and labels end in the log, with no shipped adoption path.

## S5 — Policy and identity

- State: —
- Function: Identity and ultimate policy.
- Disturbance / variety regulated: Potential challenge to the run's governing mandate or authority.
- Decisive decision or feedback right: No supported identity-level issue adjudication and return identified.
- Decision owner: Caller sets per-run task and constraints; maintainers own repository policy.
- Supporting / enforcement mechanisms: Startup arguments, tool rules and protected path enforcement.
- Closure path: Configured restrictions apply for that run.
- Boundary reachability: The CLI wires check and guard preferences into the runtime.
- Why this is / is not agent-owned: Task-specific permission and acceptance criteria operate inside the supplied mandate.
- Evidence: [src/cli.ts](https://github.com/SanyamWadhwa07/tern/blob/82f77c085d28ee395af076dd0da455aa0623a651/src/cli.ts#L13-L27), [src/cli.ts](https://github.com/SanyamWadhwa07/tern/blob/82f77c085d28ee395af076dd0da455aa0623a651/src/cli.ts#L109-L125), [src/gate.ts](https://github.com/SanyamWadhwa07/tern/blob/82f77c085d28ee395af076dd0da455aa0623a651/src/gate.ts#L19-L53)
- Basis: Static inspection of pinned first-party implementation.
- Confidence: medium
- Caveats: Repository governance is outside the operating boundary.

### Absence scope

- Surfaces inspected: Task entry, option parsing, protected path guard and termination policy.
- Plausible first-party paths checked: Autonomous or parent identity/policy dispute resolution returned into later operating policy.
- Why no material first-party path remains: The CLI carries direct per-run instructions and fixed enforcement without institutional policy adjudication.

## Recursion

Tern ships a single producing agent at this boundary. Commands and check processes are execution components. The configured checks supply claim-relative evidence independent of the model's report.

## Variety and escalation

Malformed-call repair, context trimming, budgets and loop detection constrain a run. Protected state is restored at completion checks. Failed checks give the model direct corrective feedback until the run reaches a terminal condition.

## Evidence gaps

Static inspection only. No inference or task checks ran. S3* depends on meaningful independently controlled checks or evidence paths being supplied. The zero-check path accepts a claim without verification.
