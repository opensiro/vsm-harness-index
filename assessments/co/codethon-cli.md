---
harness_id: codethon-cli
project_name: CodeThon CLI
repository: https://github.com/zubershk/CodeThon-CLI
review_ref: 14e4e9f49079d53ab18673ea695e0abd68c2a622
reviewed_at: 2026-12-01
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: —
autonomy_s3: —
autonomy_s3_star: C
autonomy_s4: P
autonomy_s5: —
---

# CodeThon CLI

## Review boundary

- System in focus: One installed CodeThon CLI operating on a developer workspace.
- Purpose and identity: Model-assisted execution of software project tasks.
- Relevant environment: Local source workspace, Git, model providers and operator.
- Standard-distribution boundary: Shipped CLI commands, job loop, tools, project state and provider routing.
- Credited operating / distribution surfaces: execute/run, git review, model selection, local status and recovery commands.
- Adjacent first-party surfaces excluded from ownership: Repository maintenance, development tests, external CI and provider infrastructure.
- First-party operating / deployment modes considered: Local CLI, optional tool approval, separate git review, human provider selection.
- Recursion level: One workspace-facing harness, not a company or external team.
- Reviewed revision: 14e4e9f49079d53ab18673ea695e0abd68c2a622
- Observation date: 2026-12-01
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The TypeScript CLI dispatches commands to a model-backed JobLoop; tool execution and the execution ledger return observations and receipts. Other commands expose planning, local project health, Git review and model selection. Specialized prompts do not by themselves imply autonomous cooperating subsystems. [commands/execute.ts L1140-L1161](https://github.com/zubershk/CodeThon-CLI/blob/14e4e9f49079d53ab18673ea695e0abd68c2a622/apps/cli/src/commands/execute.ts#L1140-L1161); [cil/job-loop.ts L375-L432](https://github.com/zubershk/CodeThon-CLI/blob/14e4e9f49079d53ab18673ea695e0abd68c2a622/apps/cli/src/cil/job-loop.ts#L375-L432); [cil/execution-ledger.ts L90-L142](https://github.com/zubershk/CodeThon-CLI/blob/14e4e9f49079d53ab18673ea695e0abd68c2a622/apps/cli/src/cil/execution-ledger.ts#L90-L142).

## Operational model

The operational unit is the coding task execution loop. It selects tools and responds to observations within local permissions. Separate human-invoked helpers operate on the same workspace; they are not evidenced as mutually regulating autonomous units.

## S1 — Operations

- State: A
- Function: Execute coding goals in the current workspace.
- Disturbance / variety regulated: Variable task requirements, files, command results and errors.
- Decisive decision or feedback right: Select the next tool action or report completion.
- Decision owner: The invoked LLM in the job loop.
- Supporting / enforcement mechanisms: Tool executor, permission prompts, iteration limit, execution ledger.
- Closure path: Tool results enter the conversation; subsequent model calls choose actions; terminal receipt is returned.
- Boundary reachability: The CLI execute/run commands construct and invoke JobLoop.
- Why this is / is not agent-owned: Model chooses actions and completion, rather than a fixed task script.
- Evidence: [index.ts L312-L331](https://github.com/zubershk/CodeThon-CLI/blob/14e4e9f49079d53ab18673ea695e0abd68c2a622/apps/cli/src/index.ts#L312-L331); [commands/execute.ts L914-L948](https://github.com/zubershk/CodeThon-CLI/blob/14e4e9f49079d53ab18673ea695e0abd68c2a622/apps/cli/src/commands/execute.ts#L914-L948); [cil/job-loop.ts L272-L341](https://github.com/zubershk/CodeThon-CLI/blob/14e4e9f49079d53ab18673ea695e0abd68c2a622/apps/cli/src/cil/job-loop.ts#L272-L341); [cil/job-loop.ts L375-L432](https://github.com/zubershk/CodeThon-CLI/blob/14e4e9f49079d53ab18673ea695e0abd68c2a622/apps/cli/src/cil/job-loop.ts#L375-L432); [cil/job-loop.ts L503-L554](https://github.com/zubershk/CodeThon-CLI/blob/14e4e9f49079d53ab18673ea695e0abd68c2a622/apps/cli/src/cil/job-loop.ts#L503-L554).
- Basis: source trace
- Confidence: High
- Caveats: Optional approval constrains writes; no live provider execution performed.

## S2 — Coordination

- State: —
- Function: No distinct inter-unit coordination function established.
- Disturbance / variety regulated: Potential interference among concurrently operating S1 units.
- Decisive decision or feedback right: No evidenced decision over inter-unit disturbances.
- Decision owner: Not established.
- Supporting / enforcement mechanisms: Sequential specialized commands, tool concurrency limits and workflow suggestions.
- Closure path: No inter-S1 feedback path established.
- Why this is / is not agent-owned: Sequencing tools and role-labelled calls does not itself establish multiple operational units coordinating.
- Evidence: [commands/plan.ts L135-L169](https://github.com/zubershk/CodeThon-CLI/blob/14e4e9f49079d53ab18673ea695e0abd68c2a622/apps/cli/src/commands/plan.ts#L135-L169); [cil/job-loop.ts L449-L487](https://github.com/zubershk/CodeThon-CLI/blob/14e4e9f49079d53ab18673ea695e0abd68c2a622/apps/cli/src/cil/job-loop.ts#L449-L487); [cil/workflow-orchestrator.ts L4-L43](https://github.com/zubershk/CodeThon-CLI/blob/14e4e9f49079d53ab18673ea695e0abd68c2a622/apps/cli/src/cil/workflow-orchestrator.ts#L4-L43); [cil/workflow-orchestrator.ts L53-L106](https://github.com/zubershk/CodeThon-CLI/blob/14e4e9f49079d53ab18673ea695e0abd68c2a622/apps/cli/src/cil/workflow-orchestrator.ts#L53-L106).
- Basis: bounded source inspection
- Confidence: Medium
- Caveats: A custom external multi-agent arrangement is outside the assessed boundary.

### Absence scope

- Surfaces inspected: Job loop, plan command, workflow orchestrator.
- Plausible first-party paths checked: PM/architect sequencing, concurrent tool dispatch, suggested steps.
- Why no material first-party path remains: The identified paths sequence calls or tools; none resolves an evidenced inter-S1 disturbance.

## S3 — Inside-and-now control

- State: —
- Function: No closed whole-system current-control decision path established.
- Disturbance / variety regulated: Current task failures, project health, resource and commitment trade-offs.
- Decisive decision or feedback right: No evidenced discretionary whole-system intervention right.
- Decision owner: Not established; human authorizes individual actions.
- Supporting / enforcement mechanisms: Fixed health scoring, status display, emergency phase update, tool approval and cancellation.
- Closure path: Emergency advice and fixed phase changes do not demonstrate whole-system commitment arbitration.
- Why this is / is not agent-owned: Neither deterministic metrics nor a local approval transfers current-control discretion to an agent.
- Evidence: [cil/health-score.ts L14-L53](https://github.com/zubershk/CodeThon-CLI/blob/14e4e9f49079d53ab18673ea695e0abd68c2a622/apps/cli/src/cil/health-score.ts#L14-L53); [commands/status.ts L9-L29](https://github.com/zubershk/CodeThon-CLI/blob/14e4e9f49079d53ab18673ea695e0abd68c2a622/apps/cli/src/commands/status.ts#L9-L29); [commands/emergency.ts L21-L43](https://github.com/zubershk/CodeThon-CLI/blob/14e4e9f49079d53ab18673ea695e0abd68c2a622/apps/cli/src/commands/emergency.ts#L21-L43); [commands/debug.ts L55-L106](https://github.com/zubershk/CodeThon-CLI/blob/14e4e9f49079d53ab18673ea695e0abd68c2a622/apps/cli/src/commands/debug.ts#L55-L106); [cil/tools.ts L208-L254](https://github.com/zubershk/CodeThon-CLI/blob/14e4e9f49079d53ab18673ea695e0abd68c2a622/apps/cli/src/cil/tools.ts#L208-L254).
- Basis: bounded source inspection
- Confidence: Medium
- Caveats: Human steering of individual tasks is not excluded; no distinct control role is established.

### Absence scope

- Surfaces inspected: Status, health scoring, emergency/debug commands, recovery, tool approvals.
- Plausible first-party paths checked: Whole-project scoring, escalation response, user approval, current phase changes.
- Why no material first-party path remains: Health reports and fixed transitions do not bind a whole-current discretionary decision to subsequent commitments; local tool approval is not that function.

## S3* — Complementary audit

- State: C
- Function: Provide complementary review of actual changes rather than relying solely on execution reports.
- Disturbance / variety regulated: Risk that delivered code differs from ordinary success claims or contains defects.
- Decisive decision or feedback right: Judge code changes using independently acquired Git diff; connect findings to corrective control.
- Decision owner: A separately prompted model judges the diff; the operator or integrating developer must close the return path.
- Supporting / enforcement mechanisms: Git subprocess, fresh router invocation, parsed findings and CLI presentation.
- Closure path: Findings reach the operator with suggestions; disposition and subsequent corrective operation require composition.
- Boundary reachability: The first-party git review subcommand calls the dedicated reviewCode method.
- Why this is / is not agent-owned: The audit-specific path is shipped; judgment is model-generated, but material control closure is not wired.
- Evidence: [commands/git.ts L71-L82](https://github.com/zubershk/CodeThon-CLI/blob/14e4e9f49079d53ab18673ea695e0abd68c2a622/apps/cli/src/commands/git.ts#L71-L82); [features/git-integration.ts L29-L69](https://github.com/zubershk/CodeThon-CLI/blob/14e4e9f49079d53ab18673ea695e0abd68c2a622/apps/cli/src/features/git-integration.ts#L29-L69); [features/git-integration.ts L162-L188](https://github.com/zubershk/CodeThon-CLI/blob/14e4e9f49079d53ab18673ea695e0abd68c2a622/apps/cli/src/features/git-integration.ts#L162-L188); [cil/execution-ledger.ts L90-L142](https://github.com/zubershk/CodeThon-CLI/blob/14e4e9f49079d53ab18673ea695e0abd68c2a622/apps/cli/src/cil/execution-ledger.ts#L90-L142).
- Basis: source trace
- Confidence: Medium
- Caveats: Diff is truncated; staged changes take precedence, no universal coverage or independent corrective gate. Same provider is possible.
- Claim being audited: Quality of delivered source changes.
- Ordinary reporting path: JobLoop responses and execution receipts.
- Complementary access path: Direct staged or unstaged Git diff acquisition.
- Independence boundary: A fresh review prompt over Git artifacts, without the producing conversation; model vendor may be shared.
- Who acts on findings: Operator or integrating developer must connect review output to corrective operation.

## S4 — Outside-and-then intelligence

- State: P
- Function: Adapt future execution capability by selecting an available model/provider.
- Disturbance / variety regulated: Differences in external provider availability, context capacity and price.
- Decisive decision or feedback right: Select an alternative model/provider for subsequent execution.
- Decision owner: Human parent/operator.
- Supporting / enforcement mechanisms: Provider/model options with credential checks, persisted configuration and provider construction.
- Closure path: Selected model and provider are saved and read by later execution.
- Boundary reachability: The first-party model command is exposed in the CLI and writes configuration consumed by JobLoop.
- Why this is / is not agent-owned: The operator chooses the prospective capability change; deterministic fallback does not own it.
- Evidence: [commands/model.ts L22-L85](https://github.com/zubershk/CodeThon-CLI/blob/14e4e9f49079d53ab18673ea695e0abd68c2a622/apps/cli/src/commands/model.ts#L22-L85); [commands/model.ts L81-L109](https://github.com/zubershk/CodeThon-CLI/blob/14e4e9f49079d53ab18673ea695e0abd68c2a622/apps/cli/src/commands/model.ts#L81-L109); [utils/config.ts L150-L158](https://github.com/zubershk/CodeThon-CLI/blob/14e4e9f49079d53ab18673ea695e0abd68c2a622/apps/cli/src/utils/config.ts#L150-L158); [utils/config.ts L184-L188](https://github.com/zubershk/CodeThon-CLI/blob/14e4e9f49079d53ab18673ea695e0abd68c2a622/apps/cli/src/utils/config.ts#L184-L188); [cil/job-loop.ts L89-L109](https://github.com/zubershk/CodeThon-CLI/blob/14e4e9f49079d53ab18673ea695e0abd68c2a622/apps/cli/src/cil/job-loop.ts#L89-L109); [llm/router.ts L42-L104](https://github.com/zubershk/CodeThon-CLI/blob/14e4e9f49079d53ab18673ea695e0abd68c2a622/apps/cli/src/llm/router.ts#L42-L104).
- Basis: source trace
- Confidence: Medium
- Caveats: Bounded to model/provider adaptation, not general autonomous evolution; metadata is not evidence of continuous environmental monitoring.
- External distinction: Provider availability, model context capacities and prices.
- Future / prospective distinction: Capability available for subsequent tasks.
- Adaptation option generated: Alternative provider/model choices presented by model command.
- Path back into current capability / S3: Persisted selection is read when subsequent JobLoop provider is initialized.

## S5 — Policy and identity

- State: —
- Function: No ultimate-policy or identity-level decision loop established for the harness.
- Disturbance / variety regulated: Potential tension between operating constraints and future capability.
- Decisive decision or feedback right: No evidenced ultimate-policy issue resolution and return path.
- Decision owner: Not established.
- Supporting / enforcement mechanisms: User task definition, permission controls and model settings.
- Closure path: No identity-level decision returned to govern operations.
- Why this is / is not agent-owned: Individual goal selection and action approval are not ultimate-policy closure.
- Evidence: [commands/init.ts L77-L85](https://github.com/zubershk/CodeThon-CLI/blob/14e4e9f49079d53ab18673ea695e0abd68c2a622/apps/cli/src/commands/init.ts#L77-L85); [cil/tools.ts L208-L254](https://github.com/zubershk/CodeThon-CLI/blob/14e4e9f49079d53ab18673ea695e0abd68c2a622/apps/cli/src/cil/tools.ts#L208-L254); [commands/model.ts L81-L109](https://github.com/zubershk/CodeThon-CLI/blob/14e4e9f49079d53ab18673ea695e0abd68c2a622/apps/cli/src/commands/model.ts#L81-L109); [cil/job-loop.ts L38-L69](https://github.com/zubershk/CodeThon-CLI/blob/14e4e9f49079d53ab18673ea695e0abd68c2a622/apps/cli/src/cil/job-loop.ts#L38-L69).
- Basis: bounded source inspection
- Confidence: Medium
- Caveats: Repository maintainer governance is outside the installed CLI boundary.

### Absence scope

- Surfaces inspected: Initialization, execution prompt, approval controls, provider selection.
- Plausible first-party paths checked: Project goal selection, action approvals, changing model configuration.
- Why no material first-party path remains: These are task or capability decisions; no first-party path resolves an identity/ultimate-policy question and returns an authoritative decision.

## Recursion

No additional viable recursive subsystem is claimed. Tool dispatch and specialized prompts remain within the workspace-facing operational boundary.

## Variety and escalation

Tool feedback, permission prompts and emergency commands provide local variety handling. An exceptional user command does not establish an independent algedonic channel or ultimate-policy loop.

## Evidence gaps

Static source assessment at the frozen revision. No live provider-backed run or upstream tests executed. Review findings do not have a demonstrated automatic correction path; the bounded human model adaptation mode is not autonomous capability development.
