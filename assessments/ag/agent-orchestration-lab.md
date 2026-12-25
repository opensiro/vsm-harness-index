---
harness_id: agent-orchestration-lab
project_name: Agent Orchestration Lab
repository: https://github.com/Starksm/agent-orchestration
review_ref: 1bcf328babd02f593d2e66ee8b056bd62f122395
reviewed_at: 2026-12-25
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: A
autonomy_s3: —
autonomy_s3_star: A
autonomy_s4: —
autonomy_s5: —
---

# Agent Orchestration Lab

## Review boundary

- System in focus: First-party Python experimental orchestration runtime that builds a calculator workspace through one of six executable methods.
- Purpose and identity: Compare alternative orchestration methods while delivering a code solution to a fixed calculator specification.
- Relevant environment: Angular workspace and spec, Claude Code or compatible provider, local build/test commands, experimenter, separate hidden scoring.
- Standard-distribution boundary: Runner, model adapter/native agent loop, tools/workspace, method modules and prompts, meter and results; hidden scorer as experimental measurement surface only.
- Credited operating / distribution surfaces: Explicit runner baseline, builder-verifier, best-of-N, review panel, council and lanes, with actual backend calls and workspace operations.
- Adjacent first-party surfaces excluded from ownership: Hidden tests and reference solution as experimental grading infrastructure, repository maintainer governance, external provider internals; retrospective report not runtime control.
- First-party operating / deployment modes considered: Headless Claude and OpenAI-compatible native tool loop; six selectable methods; configurable council model set and review bounds; standalone hidden scoring.
- Recursion level: One experimental orchestration run delivering a calculator workspace, not a recursive organization of projects or ecosystem.
- Reviewed revision: 1bcf328babd02f593d2e66ee8b056bd62f122395
- Observation date: 2026-12-25
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The runner dispatches one of six explicit methods for each trial, initializes unique workspace/log directories and Meter, and supplies RunContext.agent and ask. Native model loop requests tool calls and appends execution results until completion/limit; alternatively, the CLI adapter supplies headless Claude process with scoped tools and permission rules. Each workspace contains a template and copied specification; ownership constraints restrict lane and reviewer writes. Baseline directly builds. Builder/verifier, panel and council call distinct review roles with the actual produced workspace, produce evidence findings, and return blocking findings to fresh fixer rounds. Best-of-N builds isolated alternatives, filters builds, asks a blind source-snapshot judge for ranking, and only then separately scores candidates for analysis. Lanes builds engine and UI against shared contracts in isolated directories, supplies UI stub, copies disjoint contributions and binds a full-workspace integrator to reconcile combined behavior. Hidden tests are injected into a scoring copy after method execution and results recorded; not material feedback to the productive agents.

Primary architecture sources: [README.md](https://github.com/Starksm/agent-orchestration/blob/1bcf328babd02f593d2e66ee8b056bd62f122395/README.md); [harness/runner.py](https://github.com/Starksm/agent-orchestration/blob/1bcf328babd02f593d2e66ee8b056bd62f122395/harness/runner.py); [harness/agent.py](https://github.com/Starksm/agent-orchestration/blob/1bcf328babd02f593d2e66ee8b056bd62f122395/harness/agent.py); [harness/claude_cli.py](https://github.com/Starksm/agent-orchestration/blob/1bcf328babd02f593d2e66ee8b056bd62f122395/harness/claude_cli.py); [harness/tools.py](https://github.com/Starksm/agent-orchestration/blob/1bcf328babd02f593d2e66ee8b056bd62f122395/harness/tools.py); [harness/workspace.py](https://github.com/Starksm/agent-orchestration/blob/1bcf328babd02f593d2e66ee8b056bd62f122395/harness/workspace.py); [harness/score.py](https://github.com/Starksm/agent-orchestration/blob/1bcf328babd02f593d2e66ee8b056bd62f122395/harness/score.py); [methods/baseline.py](https://github.com/Starksm/agent-orchestration/blob/1bcf328babd02f593d2e66ee8b056bd62f122395/methods/baseline.py); [methods/best_of_n.py](https://github.com/Starksm/agent-orchestration/blob/1bcf328babd02f593d2e66ee8b056bd62f122395/methods/best_of_n.py); [methods/builder_verifier.py](https://github.com/Starksm/agent-orchestration/blob/1bcf328babd02f593d2e66ee8b056bd62f122395/methods/builder_verifier.py); [methods/review_panel.py](https://github.com/Starksm/agent-orchestration/blob/1bcf328babd02f593d2e66ee8b056bd62f122395/methods/review_panel.py); [methods/council.py](https://github.com/Starksm/agent-orchestration/blob/1bcf328babd02f593d2e66ee8b056bd62f122395/methods/council.py); [methods/lanes.py](https://github.com/Starksm/agent-orchestration/blob/1bcf328babd02f593d2e66ee8b056bd62f122395/methods/lanes.py); [methods/prompts.py](https://github.com/Starksm/agent-orchestration/blob/1bcf328babd02f593d2e66ee8b056bd62f122395/methods/prompts.py).

## Operational model

Model-directed builders/fixers produce software artifacts; lanes independently own different functional subsystems and the integrator reconciles them. Fresh verifier model roles inspect artifacts and return findings to repair. Runner supplies deterministic schedules and resource guards; the experimental hidden scorer records quality after delivery and does not donate its function to the assessed agents. Supported methods are different modes, not simultaneous proof that every run has all functions.

## S1 — Operations

- State: A
- Function: Produce a working calculator application from a fixed requirements set, by model-selected implementation and verification actions.
- Disturbance / variety regulated: Different code solutions, interface requirements, compiler/test failures and edge cases.
- Decisive decision or feedback right: Builder and fixer model roles choose source edits, tests and tool calls; the engine/UI lane models independently implement parts.
- Decision owner: RunContext-bound Claude CLI or native OpenAI-compatible model-driven agent; not deterministic harness runner.
- Supporting / enforcement mechanisms: Fresh isolated workspaces, task-specific prompts, first-party tool schemas, model conversation, configured limits, workspace write restrictions, test commands.
- Closure path: runner invokes chosen method → builder model receives specs/workspace → reads/edits/builds/tests → tool results return to model → completion returns working workspace; supported methods may fix and review before delivery.
- Boundary reachability: runner selects named methods and backends, baseline directly invokes builder, other modes bind same native invocation. Alternative backend uses run_agent loop; Claude mode spawns headless CLI.
- Why this is / is not agent-owned: Removing model decisions leaves workspace/template and commands but no substantive implementation or repair choices.
- Evidence: [README.md](https://github.com/Starksm/agent-orchestration/blob/1bcf328babd02f593d2e66ee8b056bd62f122395/README.md); [harness/runner.py](https://github.com/Starksm/agent-orchestration/blob/1bcf328babd02f593d2e66ee8b056bd62f122395/harness/runner.py); [harness/agent.py](https://github.com/Starksm/agent-orchestration/blob/1bcf328babd02f593d2e66ee8b056bd62f122395/harness/agent.py); [harness/claude_cli.py](https://github.com/Starksm/agent-orchestration/blob/1bcf328babd02f593d2e66ee8b056bd62f122395/harness/claude_cli.py); [harness/tools.py](https://github.com/Starksm/agent-orchestration/blob/1bcf328babd02f593d2e66ee8b056bd62f122395/harness/tools.py); [harness/workspace.py](https://github.com/Starksm/agent-orchestration/blob/1bcf328babd02f593d2e66ee8b056bd62f122395/harness/workspace.py); [methods/baseline.py](https://github.com/Starksm/agent-orchestration/blob/1bcf328babd02f593d2e66ee8b056bd62f122395/methods/baseline.py); [methods/prompts.py](https://github.com/Starksm/agent-orchestration/blob/1bcf328babd02f593d2e66ee8b056bd62f122395/methods/prompts.py); [methods/lanes.py](https://github.com/Starksm/agent-orchestration/blob/1bcf328babd02f593d2e66ee8b056bd62f122395/methods/lanes.py)
- Basis: structural
- Confidence: high
- Caveats: Frozen source only; no live provider call, candidate test execution or independent assessment claim.

## S2 — Coordination

- State: A
- Function: Regulate implementation-boundary interference between independently working engine and UI units in lanes mode.
- Disturbance / variety regulated: The UI develops against a stub while engine separately chooses the real implementation; the behaviors and interface assumptions must be reconciled after merging, even though file write regions do not overlap.
- Decisive decision or feedback right: Integrator model inspects combined workspace, builds/runs tests and determines which cross-boundary mismatches or specification violations to repair.
- Decision owner: Fresh integrator model with full combined workspace access; deterministic copy only transports disjoint artifacts.
- Supporting / enforcement mechanisms: Lane-specific prompts, disjoint owned paths and isolated workspaces, predetermined interface spec, stub, copy_paths, final integrator prompt and tool execution.
- Closure path: Engine and UI models build separately with constrained writes → independently produced source copied into integrated workspace → integrator inspects actual combined implementation and tests → chooses corrective edits to combined S1 outputs → repaired workspace returned.
- Boundary reachability: runner's lanes method starts the two calls in parallel, assembles both actual workspaces and calls integrator. Both backends receive lane ownership and integration mode. Integration is explicitly part of the shipped method.
- Why this is / is not agent-owned: Deterministic disjoint merging avoids textual collisions but cannot reconcile behavior that UI assumed from stub across actual engine boundary; integrator judges and changes implementation and tests. The coordination loop is specific to interaction between the two producing units.
- Evidence: [methods/lanes.py](https://github.com/Starksm/agent-orchestration/blob/1bcf328babd02f593d2e66ee8b056bd62f122395/methods/lanes.py); [methods/prompts.py](https://github.com/Starksm/agent-orchestration/blob/1bcf328babd02f593d2e66ee8b056bd62f122395/methods/prompts.py); [harness/workspace.py](https://github.com/Starksm/agent-orchestration/blob/1bcf328babd02f593d2e66ee8b056bd62f122395/harness/workspace.py); [harness/runner.py](https://github.com/Starksm/agent-orchestration/blob/1bcf328babd02f593d2e66ee8b056bd62f122395/harness/runner.py); [harness/agent.py](https://github.com/Starksm/agent-orchestration/blob/1bcf328babd02f593d2e66ee8b056bd62f122395/harness/agent.py); [harness/tools.py](https://github.com/Starksm/agent-orchestration/blob/1bcf328babd02f593d2e66ee8b056bd62f122395/harness/tools.py); [harness/claude_cli.py](https://github.com/Starksm/agent-orchestration/blob/1bcf328babd02f593d2e66ee8b056bd62f122395/harness/claude_cli.py); [spec/INTERFACE.md](https://github.com/Starksm/agent-orchestration/blob/1bcf328babd02f593d2e66ee8b056bd62f122395/spec/INTERFACE.md)
- Basis: structural
- Confidence: medium
- Caveats: Structural witness for the interference and correction path, not an observed successful conflict resolution or guarantee of isolation.
- Distinct S1 units: Independently prompted engine implementation lane and UI implementation lane operate in separate workspaces, each with its own code/test output.
- Inter-S1 disturbance: UI's stub-based testing can be incompatible with actual engine behavior or exported contract after replacement; both independently made design choices must work together.
- Attenuating coordination relation: Dedicated post-merge integrator receives combined real code and interface spec; it can cross previously disjoint write boundaries to resolve integration defects rather than just copy files.
- Feedback into subsequent S1 behaviour: Integration corrections modify combined engine/UI code or tests and are returned as final product execution behavior; original lane sessions need not be reopened.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The mechanism specifically reconciles separately generated, functionally interdependent engine/UI outputs against the common contract, after stub replacement.

## S3 — Current control

- State: —
- Function: Potential discretionary whole-current intervention over active experiment resources, commitments and priorities.
- Disturbance / variety regulated: Quota exhaustion, candidate alternatives, failed builds and review rounds.
- Decisive decision or feedback right: Runner options select fixed method/trials/budget; best-of-N judge chooses the best complete product from available candidates, not current whole-run resource or commitment intervention.
- Decision owner: Experimental operator supplies initial method and bounds; judge owns product ranking; deterministic runner stops on quota or finishes configured series.
- Supporting / enforcement mechanisms: Meter, configured max steps, fixed review-round caps, executor grouping, build screening and trial loop.
- Closure path: Model sessions produce candidates → build filter → judge ranks → selected workspace returned; quotas stop series and CLI asks human to rerun later. No supported current whole-system control view/intervention and returned commitment.
- Boundary reachability: Runner and method files expose initial CLI selection, quota stop and final metrics; no current rescheduling controller. Best-of-N final selection occurs after builders have run and before external scoring.
- Why this is / is not agent-owned: Deciding which candidate implements specification best is output selection, not discretionary resource control; fixed budgets, loops and a manual restart do not demonstrate whole-current governance.
- Evidence: [harness/runner.py](https://github.com/Starksm/agent-orchestration/blob/1bcf328babd02f593d2e66ee8b056bd62f122395/harness/runner.py); [harness/agent.py](https://github.com/Starksm/agent-orchestration/blob/1bcf328babd02f593d2e66ee8b056bd62f122395/harness/agent.py); [harness/metrics.py](https://github.com/Starksm/agent-orchestration/blob/1bcf328babd02f593d2e66ee8b056bd62f122395/harness/metrics.py); [methods/best_of_n.py](https://github.com/Starksm/agent-orchestration/blob/1bcf328babd02f593d2e66ee8b056bd62f122395/methods/best_of_n.py); [methods/builder_verifier.py](https://github.com/Starksm/agent-orchestration/blob/1bcf328babd02f593d2e66ee8b056bd62f122395/methods/builder_verifier.py); [methods/review_panel.py](https://github.com/Starksm/agent-orchestration/blob/1bcf328babd02f593d2e66ee8b056bd62f122395/methods/review_panel.py); [methods/council.py](https://github.com/Starksm/agent-orchestration/blob/1bcf328babd02f593d2e66ee8b056bd62f122395/methods/council.py); [README.md](https://github.com/Starksm/agent-orchestration/blob/1bcf328babd02f593d2e66ee8b056bd62f122395/README.md)
- Basis: structural
- Confidence: high
- Caveats: Frozen source only; no live provider call, candidate test execution or independent assessment claim.

### Absence scope

- Surfaces inspected: CLI options, trial loop, usage/stop outputs, best-of-N ranking, reviewer fixes, quota handling.
- Plausible first-party paths checked: Checked whether rank selection or review rounds reallocate current commitments among active S1 units, and whether operator restart uses a whole-current commitment view.
- Why no material first-party path remains: Rank chooses finished artifact, review findings correct product, quota stop is fixed and later invocation is external; no material discretionary current-control return route identified.

## S3* — Complementary audit

- State: A
- Function: Independently inspect produced calculator against specification, judge material defects and return evidence for correction.
- Disturbance / variety regulated: Builder success summaries or own tests may omit acceptance failures or implementation mistakes.
- Decisive decision or feedback right: Fresh verifier chooses evidenced findings/severity/pass; panel and council gather independently sourced evidence then aggregator/chair judges which findings survive, returned to fixer.
- Decision owner: First-party bound verifier model (or panel/council reviewers and model chair), separate from builder conversation; fixer independently tests and repairs.
- Supporting / enforcement mechanisms: Review-mode actual workspace access, read/run tools, test-only write permission, parser and blocking threshold, bounded rounds and fix prompts.
- Closure path: Builder produces workspace → verifier reads real artifacts and executes/creates independent tests → evidence-bearing findings parsed → PASS/no blocking terminates or fixer receives findings and verifies/repairs → subsequent review up to limit.
- Boundary reachability: builder_verifier, review_panel and council are first-party runner methods; RunContext.agent binds fresh role calls in actual workspace. Council diversity requires configuration; no requirement that it be cross-model for basic complementary audit.
- Why this is / is not agent-owned: The verifier independently inspects implementation rather than merely voting on builder's answer; model judgment drives correction through a separate role. Hidden scorer measures final delivery but is not credited as an autonomous audit path.
- Evidence: [methods/builder_verifier.py](https://github.com/Starksm/agent-orchestration/blob/1bcf328babd02f593d2e66ee8b056bd62f122395/methods/builder_verifier.py); [methods/review_panel.py](https://github.com/Starksm/agent-orchestration/blob/1bcf328babd02f593d2e66ee8b056bd62f122395/methods/review_panel.py); [methods/council.py](https://github.com/Starksm/agent-orchestration/blob/1bcf328babd02f593d2e66ee8b056bd62f122395/methods/council.py); [methods/common.py](https://github.com/Starksm/agent-orchestration/blob/1bcf328babd02f593d2e66ee8b056bd62f122395/methods/common.py); [methods/prompts.py](https://github.com/Starksm/agent-orchestration/blob/1bcf328babd02f593d2e66ee8b056bd62f122395/methods/prompts.py); [harness/runner.py](https://github.com/Starksm/agent-orchestration/blob/1bcf328babd02f593d2e66ee8b056bd62f122395/harness/runner.py); [harness/tools.py](https://github.com/Starksm/agent-orchestration/blob/1bcf328babd02f593d2e66ee8b056bd62f122395/harness/tools.py); [harness/claude_cli.py](https://github.com/Starksm/agent-orchestration/blob/1bcf328babd02f593d2e66ee8b056bd62f122395/harness/claude_cli.py); [harness/agent.py](https://github.com/Starksm/agent-orchestration/blob/1bcf328babd02f593d2e66ee8b056bd62f122395/harness/agent.py); [harness/score.py](https://github.com/Starksm/agent-orchestration/blob/1bcf328babd02f593d2e66ee8b056bd62f122395/harness/score.py)
- Basis: structural
- Confidence: high
- Caveats: Structural evidence of supported review methods, not observed live test outcomes; hidden benchmark remains outside repair loop and is not credited.
- Claim being audited: Produced calculator conforms to fixed interface and acceptance behavior, not merely builder-reported completion.
- Ordinary reporting path: Builder final summary plus own build/tests.
- Complementary access path: Actual post-build workspace and binding spec, fresh reviewer can inspect source and run or compose distinct tests; source snapshots are also provided to best-of-N judge.
- Independence boundary: Separate role prompt/messages, reviewer implementation write restriction and raw artifacts; panel/council may share workspace/test files and provider, so no complete institutional or filesystem independence claimed.
- Who acts on findings: Method parses blocking findings and invokes a fresh fixer with findings and actual workspace; fixer checks against spec and changes code; subsequent review may observe correction.

## S4 — Intelligence

- State: —
- Function: Potential prospective sensing of external changes and adaptation of later organizational capability.
- Disturbance / variety regulated: Different orchestration approaches/providers and future experiment requirements.
- Decisive decision or feedback right: No first-party future-oriented autonomous or parent-controlled adaptation decision loop. Methods are preselected; score reports support external experiment analysis.
- Decision owner: External experimenter chooses future runs/methods; runtime models implement current fixed spec. Judge selects present product.
- Supporting / enforcement mechanisms: Multiple fixed methods, CLI model options, report/score outputs, meter and archived logs.
- Closure path: Each trial runs chosen method then returns score/log; best-of-N scores all after chosen result for analysis. No mechanism converts outcomes or outside environment into a new reusable orchestration capability and adopts it in subsequent runs.
- Boundary reachability: Runner method/trial loop and analysis report read data; no evidence of automatic or supported governed method adaptation feeding back. User may independently edit code or rerun with changed options.
- Why this is / is not agent-owned: Current code repair and comparative benchmark do not themselves establish an outside-and-then capabilities decision-return path.
- Evidence: [README.md](https://github.com/Starksm/agent-orchestration/blob/1bcf328babd02f593d2e66ee8b056bd62f122395/README.md); [harness/runner.py](https://github.com/Starksm/agent-orchestration/blob/1bcf328babd02f593d2e66ee8b056bd62f122395/harness/runner.py); [harness/score.py](https://github.com/Starksm/agent-orchestration/blob/1bcf328babd02f593d2e66ee8b056bd62f122395/harness/score.py); [methods/best_of_n.py](https://github.com/Starksm/agent-orchestration/blob/1bcf328babd02f593d2e66ee8b056bd62f122395/methods/best_of_n.py); [methods/builder_verifier.py](https://github.com/Starksm/agent-orchestration/blob/1bcf328babd02f593d2e66ee8b056bd62f122395/methods/builder_verifier.py); [methods/lanes.py](https://github.com/Starksm/agent-orchestration/blob/1bcf328babd02f593d2e66ee8b056bd62f122395/methods/lanes.py); [analysis/report.py](https://github.com/Starksm/agent-orchestration/blob/1bcf328babd02f593d2e66ee8b056bd62f122395/analysis/report.py)
- Basis: structural
- Confidence: high
- Caveats: Frozen source only; no live provider call, candidate test execution or independent assessment claim.

### Absence scope

- Surfaces inspected: Method dispatch/trials, comparative score and report, fixed prompts, CLI model choices, review/repair.
- Plausible first-party paths checked: Checked whether hidden-test results or comparative reports feed an actor that designs/adopts new methods/configuration for future capability.
- Why no material first-party path remains: Scoring is retrospective, method choice is supplied at start, and no prospective adaptation return mechanism is tied to scores.

## S5 — Policy

- State: —
- Function: Potential legitimate resolution of identity-level or ultimate-policy questions.
- Disturbance / variety regulated: Possible change of experiment purpose/specification or governing constraints.
- Decisive decision or feedback right: No runtime policy dispute/authority/return. Specs and experiment constraints are fixed inputs.
- Decision owner: Experimenter sets original spec/CLI method; no distinctive runtime S5 owner.
- Supporting / enforcement mechanisms: Copied read-only spec, write rights, method prompts, tool restrictions, deterministic violations checks.
- Closure path: Initial spec governs agents and scorer; fixer checks findings against same spec, not reassessing ultimate purpose; no policy-resolution route.
- Boundary reachability: Workspace, runner and prompts constrain operation; operator starts experiments or later reruns, not a surfaced identity-level feedback loop.
- Why this is / is not agent-owned: Contract enforcement and choice of experiment method are not S5 deliberation.
- Evidence: [README.md](https://github.com/Starksm/agent-orchestration/blob/1bcf328babd02f593d2e66ee8b056bd62f122395/README.md); [harness/runner.py](https://github.com/Starksm/agent-orchestration/blob/1bcf328babd02f593d2e66ee8b056bd62f122395/harness/runner.py); [harness/workspace.py](https://github.com/Starksm/agent-orchestration/blob/1bcf328babd02f593d2e66ee8b056bd62f122395/harness/workspace.py); [harness/tools.py](https://github.com/Starksm/agent-orchestration/blob/1bcf328babd02f593d2e66ee8b056bd62f122395/harness/tools.py); [harness/claude_cli.py](https://github.com/Starksm/agent-orchestration/blob/1bcf328babd02f593d2e66ee8b056bd62f122395/harness/claude_cli.py); [harness/score.py](https://github.com/Starksm/agent-orchestration/blob/1bcf328babd02f593d2e66ee8b056bd62f122395/harness/score.py); [methods/prompts.py](https://github.com/Starksm/agent-orchestration/blob/1bcf328babd02f593d2e66ee8b056bd62f122395/methods/prompts.py)
- Basis: structural
- Confidence: high
- Caveats: Frozen source only; no live provider call, candidate test execution or independent assessment claim.

### Absence scope

- Surfaces inspected: Spec copying, CLI parameters, prompts, tool permission modes and hidden scorer.
- Plausible first-party paths checked: Checked whether a spec conflict or verifier finding becomes a policy question routed to legitimate authority rather than repaired against existing rules.
- Why no material first-party path remains: Spec remains binding/read-only and fixes remain within it; no runtime ultimate-policy decision/return supplied.

## Recursion

Alternative builders and specialist roles are not independently viable nested organizations. The chosen recursion is one experiment run; no recursive metasystem is evidenced.

## Variety and escalation

Models absorb task and implementation variety; fixed spec, workspace scopes, tool restrictions and bounded steps/rounds attenuate noise. Review findings are returned for repair; quota exhaustion stops the trial sequence and is reported to experimenter, not an autonomous algedonic control channel.

## Evidence gaps

Static pinned source only. No live model run, Angular build, candidate test execution, or independent review of this assessment. The archive is not used as proof that all methods completed. Workspace permissions are source-intended controls, not security certification. Hidden benchmark outcomes are not attributed to agentic audit. Repository license is not asserted (NOASSERTION at discovery); source is linked and analyzed, not redistributed.
