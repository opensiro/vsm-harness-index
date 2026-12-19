---
harness_id: idea-harness
project_name: idea-harness
repository: https://github.com/devarispbrown/idea-harness
review_ref: df0a283c330ac628745458e32d82728098133959
reviewed_at: 2026-12-19
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: C
autonomy_s3: P
autonomy_s3_star: A
autonomy_s4: P
autonomy_s5: ?
---

# idea-harness

## Review boundary

- System in focus: Local-first idea-harness daemon/CLI and packaged web UI, governing product initiatives in one registered project.
- Purpose and identity: Produce reviewed requirements, execution plans, change sets and verified product outcomes using model stages and external coding executors.
- Relevant environment: Project workspace, initiative graph, external foundation-model endpoints and executor processes, user and optional integrations.
- Standard-distribution boundary: Go binary with native workflow, provider adapters, persistent store, security, verification, release and optional automation. External provider models and external coding-agent tool loops not inherited.
- Credited operating / distribution surfaces: Native runModel/stage engine, parallel per-task workflow and change-control APIs, model-backed adversarial audit, project budget and production-configured evaluation/model selection.
- Adjacent first-party surfaces excluded from ownership: Provider internals, external Hermes/Claude Code/Codex/OMP/OpenHands agent loops, demo fixtures as production proof, development CI and repository governance.
- First-party operating / deployment modes considered: Real-provider daemon with explicit executor resolution, manual gates or autopilot, optional parallel manual execute and scheduled/CLI eval; demo is synthetic.
- Recursion level: One registered project across initiatives and task execution cells, not the adopting business or its target product.
- Reviewed revision: df0a283c330ac628745458e32d82728098133959
- Observation date: 2026-12-19
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The daemon implements native model calls with role contracts/structured results, versioned artifacts, stores, deterministic state transitions, independently collected filesystem manifests and change-set verification. Autopilot is a resumable per-initiative event-journal driver; external coding executors work in isolated per-task roots, while the first-party workflow supplies the substantive model-authored PRD, revisions, plan and implementation brief, capture/review and release. CLI/HTTP also expose bounded parallel execution and project settings. [docs/architecture.md](https://github.com/devarispbrown/idea-harness/blob/df0a283c330ac628745458e32d82728098133959/docs/architecture.md); [internal/workflow/engine.go](https://github.com/devarispbrown/idea-harness/blob/df0a283c330ac628745458e32d82728098133959/internal/workflow/engine.go); [internal/workflow/execute.go](https://github.com/devarispbrown/idea-harness/blob/df0a283c330ac628745458e32d82728098133959/internal/workflow/execute.go); [internal/workflow/autopilot_drive.go](https://github.com/devarispbrown/idea-harness/blob/df0a283c330ac628745458e32d82728098133959/internal/workflow/autopilot_drive.go); [internal/daemon/runtime.go](https://github.com/devarispbrown/idea-harness/blob/df0a283c330ac628745458e32d82728098133959/internal/daemon/runtime.go); [internal/model/registry.go](https://github.com/devarispbrown/idea-harness/blob/df0a283c330ac628745458e32d82728098133959/internal/model/registry.go); [internal/daemon/routes.go](https://github.com/devarispbrown/idea-harness/blob/df0a283c330ac628745458e32d82728098133959/internal/daemon/routes.go)

## Operational model

Idea starts native framing/research/product definition and mandatory adversarial review. Model decisions become typed persistent artifacts; blocking findings cause revisions or human judgment. Approved design/plan progresses into per-task model-authored implementation briefs; executor output is independently snapshotted, reviewed and conditionally applied, with verify and merge or escalation. Demo is synthetic; real model mode has structurally reachable native adapters. Autopilot follows deterministic constraints but consumes substantive discretionary model outputs; external coding autonomy is not counted.

## S1 — Operations

- State: A
- Function: Production of initiative PRDs, revised artifacts, plans and task implementation briefs in the project environment.
- Disturbance / variety regulated: Underspecified product ideas, contradictory requirements, review findings, task dependencies and evolving workspace.
- Decisive decision or feedback right: Choose substantive requirement/plan/brief content and revise it based on evidence, rather than only choose a stage label.
- Decision owner: Native role-driven runModel workflow; model provider is an inference dependency, coding executor is external.
- Supporting / enforcement mechanisms: Role contracts, structured decoding, graph/store, context inputs, review convergence, state machine and executor adapter.
- Closure path: Engine Run calls framing/research/product definition/review; structured model outputs persist requirements; failed review feeds new definition passes; per-task runPlanner generates task brief for executor and captured result; autopilot can repeat and advance.
- Why this is / is not agent-owned: Removing model judgment leaves the workflow skeleton and synthetic fallback, not the actual state-conditioned artifact generation.
- Boundary reachability: Published binary installs native daemon/model registry; real provider configured with documented model set; standard Run/Execute/autopilot routes.
- Evidence: [internal/workflow/engine.go](https://github.com/devarispbrown/idea-harness/blob/df0a283c330ac628745458e32d82728098133959/internal/workflow/engine.go); [internal/workflow/advance.go](https://github.com/devarispbrown/idea-harness/blob/df0a283c330ac628745458e32d82728098133959/internal/workflow/advance.go); [internal/workflow/execute.go](https://github.com/devarispbrown/idea-harness/blob/df0a283c330ac628745458e32d82728098133959/internal/workflow/execute.go); [internal/workflow/autopilot_drive.go](https://github.com/devarispbrown/idea-harness/blob/df0a283c330ac628745458e32d82728098133959/internal/workflow/autopilot_drive.go); [internal/model/registry.go](https://github.com/devarispbrown/idea-harness/blob/df0a283c330ac628745458e32d82728098133959/internal/model/registry.go); [docs/configuration.md](https://github.com/devarispbrown/idea-harness/blob/df0a283c330ac628745458e32d82728098133959/docs/configuration.md)
- Basis: structural
- Confidence: high
- Caveats: Static source review; no live provider/executor execution claimed. Synthetic demo does not witness real agent judgment.

## S2 — Coordination

- State: C
- Function: Explicit coordination feedback for overlapping write attempts by independently executed task cells.
- Disturbance / variety regulated: Two parallel ready tasks start from same base and produce overlapping file edits that would overwrite one another.
- Decisive decision or feedback right: Select corrective reconciliation of the conflicted task (reject/reopen and run against updated workspace) or authorize retry after resolving base.
- Decision owner: First-party conflict-specific route supplies the relation; operator or developer-composed autonomous controller must decide the resolution in exposed wave mode.
- Supporting / enforcement mechanisms: ExecuteWave distinct per-task roots, serialized Apply, fsdiff.StaleBase detects conflicting preimage, durable finding and conflicted status.
- Closure path: At apply, divergent file base prevents overwrite and records paths; resolve-conflict supports rejection and reopens task; subsequent Execute obtains current workspace and new model-authored brief, altering the second cell's output.
- Why this is / is not agent-owned: Stale-base enforcement itself is deterministic; C credits a specific first-party conflict decision/feedback constructor between contemporaneous work units, not an autonomous resolution actor.
- Boundary reachability: Runtime dispatches ExecuteWave when execute.max_parallel >1; API resolve-conflict route is registered and executable; per-task pipeline runs native model planner in each cell.
- Evidence: [internal/workflow/execute.go](https://github.com/devarispbrown/idea-harness/blob/df0a283c330ac628745458e32d82728098133959/internal/workflow/execute.go); [internal/daemon/runtime.go](https://github.com/devarispbrown/idea-harness/blob/df0a283c330ac628745458e32d82728098133959/internal/daemon/runtime.go); [internal/daemon/routes.go](https://github.com/devarispbrown/idea-harness/blob/df0a283c330ac628745458e32d82728098133959/internal/daemon/routes.go); [internal/fsdiff/fsdiff.go](https://github.com/devarispbrown/idea-harness/blob/df0a283c330ac628745458e32d82728098133959/internal/fsdiff/fsdiff.go); [internal/workflow/wave_test.go](https://github.com/devarispbrown/idea-harness/blob/df0a283c330ac628745458e32d82728098133959/internal/workflow/wave_test.go)
- Basis: structural
- Confidence: high
- Caveats: Do not infer autonomous wave coordination from serial autopilot retry. Manual/API caller can compose discretion; not crediting generic dependency order.
- Distinct S1 units: two separately executing ready task cells, each with its own runPlanner decision and isolated workspace.
- Inter-S1 disturbance: two independent peers may modify the same file from the same preimage; later apply would overwrite the first.
- Attenuating coordination relation: stale-base conflict determination, finding with conflicting paths, serialized no-write refusal, explicit conflict-resolution operation.
- Feedback into subsequent S1 behaviour: reject conflicted change set reopens the task; execute again on updated workspace with a new brief and change set.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: explicit overlapping-write disturbance, conflict-specific decision interface and returned re-execution path rather than a dependency field alone.

## S3 — Inside-and-now control

- State: P
- Function: Project-wide current control over initiative spending constraints and continuation of parked initiatives.
- Disturbance / variety regulated: Live initiative cost and budget exhaustion across project operations.
- Decisive decision or feedback right: Select/revise individual or project default initiative spend caps based on current status.
- Decision owner: Authorized project operator via first-party budget API; no autonomous aggregate discretionary cap owner.
- Supporting / enforcement mechanisms: Budget view, config validation, writeHarness reload, checkBudget before billed calls, ResumeFromBudget and autopilot restart.
- Closure path: Project budget endpoint lists initiative status and consumption; operator sets default cap; eligible budget-parked initiatives are resumed under the new constraints, and future model calls enforce them.
- Why this is / is not agent-owned: Metering and park/resume under a fixed cap are enforcement of owner policy, not autonomous resource bargaining.
- Boundary reachability: Registered GET/PUT project budget endpoints and initiative budget commands in normal daemon.
- Evidence: [internal/daemon/budget.go](https://github.com/devarispbrown/idea-harness/blob/df0a283c330ac628745458e32d82728098133959/internal/daemon/budget.go); [internal/daemon/routes.go](https://github.com/devarispbrown/idea-harness/blob/df0a283c330ac628745458e32d82728098133959/internal/daemon/routes.go); [internal/workflow/budget.go](https://github.com/devarispbrown/idea-harness/blob/df0a283c330ac628745458e32d82728098133959/internal/workflow/budget.go); [internal/workflow/engine.go](https://github.com/devarispbrown/idea-harness/blob/df0a283c330ac628745458e32d82728098133959/internal/workflow/engine.go); [internal/daemon/autopilot.go](https://github.com/devarispbrown/idea-harness/blob/df0a283c330ac628745458e32d82728098133959/internal/daemon/autopilot.go)
- Basis: structural
- Confidence: high
- Caveats: Project default is a default per-initiative cap, not a single combined shared-dollar pool; do not infer autonomous multi-project allocation.
- Whole-system current view: project-wide rows with per-initiative current status and BudgetStatus.
- Current-control decision scope: change default/individual initiative caps and enable continued work for previously budget-parked operations.

## S3* — Complementary audit

- State: A
- Function: Complementary challenge of the claimed validity of a passing implementation verification, specifically hollow tests.
- Disturbance / variety regulated: Passing build/test/verify signals can mask tests that never assert the frozen criterion or that always pass.
- Decisive decision or feedback right: Judge whether the actual changed test can fail on the criterion's violation and emit a specific blocking verify_hollow finding.
- Decision owner: Separate first-party AdversarialReviewer model run, not the implementation agent or its test-exit report.
- Supporting / enforcement mechanisms: Frozen criteria and verify command, independently captured patch, change-set review context, tamper/suppression checks and finding gate.
- Closure path: Reviewer sees actual captured diff and criterion metric/target/condition/command, identifies vacuous or unrelated test despite positive ordinary run output, persists findings; autopilot assessChangeSet blocks, sends back with findings in next brief or parks after limits.
- Why this is / is not agent-owned: The model judges test adequacy beyond rerunning the same test. Deterministic autopilot consumes that judgment; remove it and ordinary passing results do not yield the same hollow-test finding.
- Boundary reachability: Standard executeTask calls separate change-set review and persistence; enabled autopilot assesses blocking findings and reopens task, with configured real model reviewer.
- Evidence: [internal/workflow/execute.go](https://github.com/devarispbrown/idea-harness/blob/df0a283c330ac628745458e32d82728098133959/internal/workflow/execute.go); [internal/workflow/autopilot.go](https://github.com/devarispbrown/idea-harness/blob/df0a283c330ac628745458e32d82728098133959/internal/workflow/autopilot.go); [internal/workflow/autopilot_drive.go](https://github.com/devarispbrown/idea-harness/blob/df0a283c330ac628745458e32d82728098133959/internal/workflow/autopilot_drive.go); [internal/workflow/acverify_tamper.go](https://github.com/devarispbrown/idea-harness/blob/df0a283c330ac628745458e32d82728098133959/internal/workflow/acverify_tamper.go); [internal/workflow/autopilot_hollow_test.go](https://github.com/devarispbrown/idea-harness/blob/df0a283c330ac628745458e32d82728098133959/internal/workflow/autopilot_hollow_test.go)
- Basis: structural
- Confidence: high
- Caveats: Bounded to machine-checkable criteria and captured changed test artifacts. Shared provider possible; independence is separate context/path and frozen criterion, not organizational or model-family independence. Noncritical addressed hollow findings may become advisory after one corrective round; no claim that every mandatory review is S3*.
- Claim being audited: declared passing verification actually evidences the requirement, rather than a test which cannot fail.
- Ordinary reporting path: implementation/executor report plus deterministic build/tests and criterion command outcome recorded in change set.
- Complementary access path: harness-captured patch and frozen criterion/command inspected in a separate AdversarialReviewer invocation with verify_hollow-specific instructions.
- Independence boundary: reviewer receives independently collected file evidence, not implementer self-report alone; cannot change criterion/accept risk in role output. Model family may be shared.
- Who acts on findings: first-party autopilot gate consumes open blocking findings, sends task back with corrective context or parks for human; ordinary manual gates also deny approval with open blockers.

## S4 — Outside-and-then intelligence

- State: P
- Function: Operator-directed prospective model-capability adaptation of the current project harness.
- Disturbance / variety regulated: External provider/model candidates, changing reviewer capability and quality/cost tradeoffs.
- Decisive decision or feedback right: Choose a model/role configuration after evaluating candidate models on future-work proxy cases against baseline.
- Decision owner: Project operator selects the candidate, evaluates options and sets the default or role-specific model.
- Supporting / enforcement mechanisms: Built-in review evaluation with known planted defects and controls, real-provider selection, baseline comparison and optional scheduled regression reports; provider config API and runModel resolution.
- Closure path: Operator runs candidate review eval and examines recall/false positives/regressions and cost; selects whether to retain or replace current model using model set --role or default, which updates provider configuration and subsequent role inference.
- Why this is / is not agent-owned: Evaluation measurements do not autonomously choose replacement; human owns prospective adaptation. Not inferring S4 from product research or outcome metrics alone.
- Boundary reachability: Packaged CLI `idea eval --suite review --model ...` and `idea model set ... --role ...` use standard daemon; optional scheduled runner registered in normal CLI build.
- Evidence: [docs/cli.md](https://github.com/devarispbrown/idea-harness/blob/df0a283c330ac628745458e32d82728098133959/docs/cli.md); [docs/configuration.md](https://github.com/devarispbrown/idea-harness/blob/df0a283c330ac628745458e32d82728098133959/docs/configuration.md); [internal/eval/review.go](https://github.com/devarispbrown/idea-harness/blob/df0a283c330ac628745458e32d82728098133959/internal/eval/review.go); [internal/eval/scheduled.go](https://github.com/devarispbrown/idea-harness/blob/df0a283c330ac628745458e32d82728098133959/internal/eval/scheduled.go); [internal/daemon/automations.go](https://github.com/devarispbrown/idea-harness/blob/df0a283c330ac628745458e32d82728098133959/internal/daemon/automations.go); [internal/cli/model_cmd.go](https://github.com/devarispbrown/idea-harness/blob/df0a283c330ac628745458e32d82728098133959/internal/cli/model_cmd.go); [internal/daemon/handlers.go](https://github.com/devarispbrown/idea-harness/blob/df0a283c330ac628745458e32d82728098133959/internal/daemon/handlers.go); [internal/workflow/engine.go](https://github.com/devarispbrown/idea-harness/blob/df0a283c330ac628745458e32d82728098133959/internal/workflow/engine.go)
- Basis: structural
- Confidence: high
- Caveats: Candidate selection and evidence interpretation are human-mediated; compare only comparable real runs; docs warn eleven small cases are stochastic samples, not general proof. No autonomous promotion.
- External distinction: alternative provider/model capabilities and changed review performance measured by known-defect cases beyond normal project traffic.
- Future / prospective distinction: test candidate on proxy cases before assigning it future production reviewer responsibility.
- Adaptation option generated: operator selects candidate model and obtains comparative recall/false-positive/cost evidence to retain or replace current role model.
- Path back into current capability / S3: model set issues PUT providers for default/role model; reloaded config is resolved by later native runModel calls.

## S5 — Policy and identity

- State: ?
- Function: Potential parent-governed ultimate-policy path via explicit project constitution, not yet established as identity-level governance closure.
- Disturbance / variety regulated: Violation or conflict involving a project's immutable principles versus delivery demands.
- Decisive decision or feedback right: Unresolved: resolve a constitution-level conflict or revise ultimate identity policy rather than merely approve a product artifact.
- Decision owner: Human operator controls configuration and can disposition findings, but dedicated legitimate identity adjudication loop not established.
- Supporting / enforcement mechanisms: Configuration constitution list, injected project_policy constraint, role reviewer and human judgment gates.
- Closure path: Constitution is injected into model prompts and review flags violations; whether an ultimate-policy matter has a legitimate decision and explicit return beyond ordinary config editing/accept-findings remains unresolved.
- Why this is / is not agent-owned: No agent-owned S5 proved; configuration injection is meaningful but not enough to conclude S5 or deny all plausible parent paths.
- Evidence: [docs/configuration.md](https://github.com/devarispbrown/idea-harness/blob/df0a283c330ac628745458e32d82728098133959/docs/configuration.md); [internal/workflow/engine.go](https://github.com/devarispbrown/idea-harness/blob/df0a283c330ac628745458e32d82728098133959/internal/workflow/engine.go); [internal/workflow/execute.go](https://github.com/devarispbrown/idea-harness/blob/df0a283c330ac628745458e32d82728098133959/internal/workflow/execute.go); [internal/daemon/handlers.go](https://github.com/devarispbrown/idea-harness/blob/df0a283c330ac628745458e32d82728098133959/internal/daemon/handlers.go); [internal/config/config.go](https://github.com/devarispbrown/idea-harness/blob/df0a283c330ac628745458e32d82728098133959/internal/config/config.go)
- Basis: structural
- Confidence: low
- Caveats: Concrete unresolved constitution conflict-to-authority path; distinguish parent policy resolution from product approval and current budget settings.

## Distributed OSS parent arrangement

Project operator owns current budget and prospective model replacement in the packaged daemon. Maintainer/release governance and external provider/coding-agent organizations remain separate.

## Self-hosted and non-human modes

Real configured model mode supports native S1; enabled autopilot closes blocking hollow-test feedback. Manual parallel execution plus resolve-conflict supplies S2 constructor (do not assume parallel autopilot). Scheduled eval is optional, production-reachable and capped; manual comparative review eval plus provider settings supplies P adaptation. Demo/fake is synthetic and not a real inference witness.

## Recursion

Project boundary across initiatives and task cells; graph hierarchy is not independent proof of recursive viability. External coding executors are not credited as native full VSMs.

## Variety and escalation

Structured stage decisions, review convergence, per-task work roots, stale-base conflict refusal, complementary test adequacy judgment, bounded retries and hard human stops attenuate operational uncertainty; configured project-level caps and candidate evaluation keep discretionary resource and adaptation choices with operator.

## Evidence gaps

Frozen static review, no live model/executor or actual evaluation suite run and no independent audit claim. S5 remains unresolved for the constitution authority/return path. C S2 does not claim default autonomous conflict mediation; A S3* is a narrow verification-adequacy audit, not the entire QA pipeline.
