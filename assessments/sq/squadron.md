---
harness_id: squadron
project_name: Squadron
repository: https://github.com/Nutomic/squadron
review_ref: 99234eb023487cfd2e6959e38989708d8a0c3260
reviewed_at: 2026-12-15
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: —
autonomy_s3: —
autonomy_s3_star: A
autonomy_s4: —
autonomy_s5: —
---
# Squadron

## Review boundary

- System in focus: One local Squadron web-builder deployment and its native per-run implementer/validator lanes.
- Purpose and identity: Build alternative web-project implementations and rank validated artifacts.
- Relevant environment: User, target folder, local browser/server, configured inference endpoint and host filesystem.
- Standard-distribution boundary: Local server, orchestrator, native agent_loop, gateway, role prompts, store and capture mechanisms. External inference service is environment.
- Credited operating / distribution surfaces: Real AgentInvocation, per-lane implementer and revision loop, separate read-only validator, artifact evidence, judge consensus and chain controls.
- Adjacent first-party surfaces excluded from ownership: Test-only Command agent seam, mock/fixture CI, historical cloud version and development work.
- First-party operating / deployment modes considered: Local real inference, parallel/one-lane execution, optional human case editing, validator revision/exclusion, consensus and deterministic fallback judge, manual chained runs.
- Recursion level: One local producing deployment; each lane is an operational cell, not a separate whole organization by default.
- Reviewed revision: 99234eb023487cfd2e6959e38989708d8a0c3260
- Observation date: 2026-12-15
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Squadron is a local Rust web-builder with native model/tool loops. A planner generates cases; the pipeline runs isolated folder copies concurrently. Implementers produce code and ordinary completion claims. A separately invoked validator uses a read-only tool set and independently gathered artifacts and live-site evidence. Its affirmative findings can force revision or exclude a lane. Surviving lanes are ranked by model consensus, with deterministic fallback and stored winner; a human can choose a lane for a later run. A separate audit role and its complementary evidence are credited, not every routine check. [README.md](https://github.com/Nutomic/squadron/blob/99234eb023487cfd2e6959e38989708d8a0c3260/README.md#L3-L20); [README.md](https://github.com/Nutomic/squadron/blob/99234eb023487cfd2e6959e38989708d8a0c3260/README.md#L40-L54); [crates/orchestrator/src/agent.rs](https://github.com/Nutomic/squadron/blob/99234eb023487cfd2e6959e38989708d8a0c3260/crates/orchestrator/src/agent.rs#L81-L128); [crates/orchestrator/src/pipeline.rs](https://github.com/Nutomic/squadron/blob/99234eb023487cfd2e6959e38989708d8a0c3260/crates/orchestrator/src/pipeline.rs#L563-L650); [crates/orchestrator/src/pipeline.rs](https://github.com/Nutomic/squadron/blob/99234eb023487cfd2e6959e38989708d8a0c3260/crates/orchestrator/src/pipeline.rs#L1597-L1677); [crates/orchestrator/src/pipeline.rs](https://github.com/Nutomic/squadron/blob/99234eb023487cfd2e6959e38989708d8a0c3260/crates/orchestrator/src/pipeline.rs#L887-L968).

## Operational model

Each lane executes its assigned case using native tools. The independent validator challenges implementer-reported completion using real code and site evidence; findings return to deterministic lane control for revision or exclusion. Judge ranking takes place only after lane tasks settle. Human chaining starts a new generation of the product, not an automatic organizational adaptation.

## S1 — Operations

- State: A
- Function: Autonomous web implementation in per-lane folder copies.
- Disturbance / variety regulated: User case, workspace state, tool failures and live-site results.
- Decisive decision or feedback right: Choose file/shell actions, interpret feedback and decide next action or completion.
- Decision owner: Native implementer model.
- Supporting / enforcement mechanisms: AgentLoop, built-in tools, step/token/deadline limits, case prompts.
- Closure path: Model sends tool calls; actual results enter messages and next model step; finish or final text ends the phase.
- Boundary reachability: Real-mode AgentInvocation selects native BuiltinTools; normal local run reaches the pipeline and tool loop.
- Why this is / is not agent-owned: The runtime constrains and executes the model's semantic decisions.
- Evidence: [README.md](https://github.com/Nutomic/squadron/blob/99234eb023487cfd2e6959e38989708d8a0c3260/README.md#L40-L51); [crates/orchestrator/src/agent.rs](https://github.com/Nutomic/squadron/blob/99234eb023487cfd2e6959e38989708d8a0c3260/crates/orchestrator/src/agent.rs#L81-L128); [crates/orchestrator/src/agent.rs](https://github.com/Nutomic/squadron/blob/99234eb023487cfd2e6959e38989708d8a0c3260/crates/orchestrator/src/agent.rs#L159-L175); [crates/agent_loop/src/runner.rs](https://github.com/Nutomic/squadron/blob/99234eb023487cfd2e6959e38989708d8a0c3260/crates/agent_loop/src/runner.rs#L90-L124); [crates/agent_loop/src/runner.rs](https://github.com/Nutomic/squadron/blob/99234eb023487cfd2e6959e38989708d8a0c3260/crates/agent_loop/src/runner.rs#L157-L200)
- Basis: structural
- Confidence: high
- Caveats: No live model or performance verification; test-only command mode not credited.

## S2 — Coordination

- State: —
- Function: Parallel isolated alternative builds; no function-specific adaptive inter-lane interference coordination established.
- Disturbance / variety regulated: Concurrent lane use of compute slots and potential overlapping project writes.
- Decisive decision or feedback right: No supplied cross-unit commitment/conflict decision.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Per-lane copies, slot semaphore, FIFO queue and bounded phase execution.
- Closure path: Each lane executes its assigned alternative independently; slots sequence access, and terminal ranking selects one result.
- Why this is / is not agent-owned: Isolation and scheduling prevent local interference without a supplied S2 decision/feedback relation among S1s.
- Evidence: [README.md](https://github.com/Nutomic/squadron/blob/99234eb023487cfd2e6959e38989708d8a0c3260/README.md#L12-L20); [crates/orchestrator/src/pipeline.rs](https://github.com/Nutomic/squadron/blob/99234eb023487cfd2e6959e38989708d8a0c3260/crates/orchestrator/src/pipeline.rs#L563-L596); [crates/orchestrator/src/pipeline.rs](https://github.com/Nutomic/squadron/blob/99234eb023487cfd2e6959e38989708d8a0c3260/crates/orchestrator/src/pipeline.rs#L1501-L1534); [crates/orchestrator/src/pipeline.rs](https://github.com/Nutomic/squadron/blob/99234eb023487cfd2e6959e38989708d8a0c3260/crates/orchestrator/src/pipeline.rs#L598-L646)
- Basis: structural
- Confidence: high
- Caveats: Validator feedback is to its own lane, not inter-lane conflict regulation.

### Absence scope

- Surfaces inspected: Parallel lane launch, isolated snapshots, queue/slot acquisition, revision and judge.
- Plausible first-party paths checked: Competing writes, shared slot contention, alternative cases and validator feedback.
- Why no material first-party path remains: Fixed isolation and admission bounds, per-lane review, and post-run winner selection do not feed a cross-S1 interference decision into later behavior of distinct units.

## S3 — Inside-and-now control

- State: —
- Function: No supplied discretionary whole-system current-control loop; terminal winner selection and per-lane remediation are evidenced.
- Disturbance / variety regulated: Lane failure, spend/time caps and candidate quality.
- Decisive decision or feedback right: Planner sets initial cases; validator triggers lane-local remediation; judge ranks surviving outputs after work ends.
- Decision owner: No qualifying current-control owner; model judges final outputs and operator sets settings/next run.
- Supporting / enforcement mechanisms: Slot gates, retry/stop rules, planner, validation and judge consensus.
- Closure path: Lanes run to terminal states, judge ranks validated lanes and stores final winner; human can initiate a separate chained task.
- Why this is / is not agent-owned: Initial decomposition, deterministic enforcement and final artifact selection do not establish discretionary current regulation across the live system.
- Evidence: [crates/orchestrator/src/pipeline.rs](https://github.com/Nutomic/squadron/blob/99234eb023487cfd2e6959e38989708d8a0c3260/crates/orchestrator/src/pipeline.rs#L203-L231); [crates/orchestrator/src/pipeline.rs](https://github.com/Nutomic/squadron/blob/99234eb023487cfd2e6959e38989708d8a0c3260/crates/orchestrator/src/pipeline.rs#L563-L650); [crates/orchestrator/src/pipeline.rs](https://github.com/Nutomic/squadron/blob/99234eb023487cfd2e6959e38989708d8a0c3260/crates/orchestrator/src/pipeline.rs#L887-L977); [crates/orchestrator/src/pipeline.rs](https://github.com/Nutomic/squadron/blob/99234eb023487cfd2e6959e38989708d8a0c3260/crates/orchestrator/src/pipeline.rs#L1921-L2003); [crates/orchestrator/src/pipeline.rs](https://github.com/Nutomic/squadron/blob/99234eb023487cfd2e6959e38989708d8a0c3260/crates/orchestrator/src/pipeline.rs#L2020-L2059); [README.md](https://github.com/Nutomic/squadron/blob/99234eb023487cfd2e6959e38989708d8a0c3260/README.md#L52-L54)
- Basis: structural
- Confidence: high
- Caveats: Judge has a whole-run terminal view, but no evidenced judge authority to redirect concurrent live commitments or resources; user continuation is new task selection.

### Absence scope

- Surfaces inspected: Planner, live lane orchestration, budget enforcement, judge persistence and human chaining.
- Plausible first-party paths checked: Decomposition, revision/exclusion, winner ranking, operator override and run budgets.
- Why no material first-party path remains: Revision is lane-local, budgets deterministic, judge runs after lane joins and the operator starts a new task; no returned whole-system current-control intervention.

## S3* — Complementary audit

- State: A
- Function: Independent role challenges implementer claims with actual lane artifacts and live-site evidence.
- Disturbance / variety regulated: False or overstated completion, broken features and security defects.
- Decisive decision or feedback right: Validator chooses evidence-backed pass/fail and concrete findings independently of the implementer report.
- Decision owner: Separately invoked validator model, with the orchestrator controlling access and enforcement.
- Supporting / enforcement mechanisms: Read-only validator tools, artifact-derived evidence, live probe/screenshot capture, output schema and affirmative-findings gate.
- Closure path: Implementer reports done; orchestrator independently gathers artifacts/probe; validator issues findings; control routes bugs/security into revision or excludes lane and uses report in judging.
- Boundary reachability: Real-mode validator is invoked by normal lane pipeline with separate model selection, independent read-only tool access and actual local evidence.
- Why this is / is not agent-owned: Validator makes the discretionary audit judgment; deterministic schema/quality gates enforce its consequences, not its judgment.
- Evidence: [crates/orchestrator/src/agent.rs](https://github.com/Nutomic/squadron/blob/99234eb023487cfd2e6959e38989708d8a0c3260/crates/orchestrator/src/agent.rs#L81-L98); [crates/orchestrator/src/agent.rs](https://github.com/Nutomic/squadron/blob/99234eb023487cfd2e6959e38989708d8a0c3260/crates/orchestrator/src/agent.rs#L179-L215); [crates/orchestrator/src/pipeline.rs](https://github.com/Nutomic/squadron/blob/99234eb023487cfd2e6959e38989708d8a0c3260/crates/orchestrator/src/pipeline.rs#L1597-L1677); [crates/orchestrator/src/pipeline.rs](https://github.com/Nutomic/squadron/blob/99234eb023487cfd2e6959e38989708d8a0c3260/crates/orchestrator/src/pipeline.rs#L1690-L1733); [crates/prompts/src/roles.rs](https://github.com/Nutomic/squadron/blob/99234eb023487cfd2e6959e38989708d8a0c3260/crates/prompts/src/roles.rs#L232-L243); [crates/orchestrator/src/pipeline.rs](https://github.com/Nutomic/squadron/blob/99234eb023487cfd2e6959e38989708d8a0c3260/crates/orchestrator/src/pipeline.rs#L887-L968); [crates/orchestrator/src/pipeline.rs](https://github.com/Nutomic/squadron/blob/99234eb023487cfd2e6959e38989708d8a0c3260/crates/orchestrator/src/pipeline.rs#L1318-L1337); [crates/orchestrator/src/pipeline.rs](https://github.com/Nutomic/squadron/blob/99234eb023487cfd2e6959e38989708d8a0c3260/crates/orchestrator/src/pipeline.rs#L1501-L1534)
- Basis: structural
- Confidence: high
- Caveats: Mandatory placement alone is not the reason for credit; independent raw access and separate role are. Model identity may coincide by configuration; no empirical independence or completeness claim. Unverified items do not alone cause failure; screenshot availability is conditional.

- Claim being audited: Implementer completion, claimed features and operational site correctness/security.
- Ordinary reporting path: Implementer output schema, summary and done claim from the native coding phase.
- Complementary access path: Orchestrator derives file list/excerpts from the collected artifact, live HTTP evidence and conditional screenshot; validator independently reads actual lane files using read-only tools.
- Independence boundary: Separate validator invocation and role, configured validator model, no write or command tools, implementer summary treated as untrusted. Same model weights are possible; independence is role/access and judgment, not guaranteed provider diversity.
- Who acts on findings: Pipeline applies affirmative-findings gate, passes concrete bugs/security to revision implementer or terminates/excludes repeated or capped failures; judge receives retained reports.

## S4 — Outside-and-then intelligence

- State: —
- Function: Alternative product designs and user-chained generations, not prospective organizational adaptation.
- Disturbance / variety regulated: User brief changes and differing candidate web artifacts.
- Decisive decision or feedback right: No evidenced environmental sensing and capability adaptation judgment.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Brief decomposition, final judge, user-selected seed and new-run configuration.
- Closure path: A selected artifact becomes the next task's input folder; no returned change to harness organizational capability.
- Why this is / is not agent-owned: Product evolution is task output evolution, not evidenced adaptation of the producing organization.
- Evidence: [crates/orchestrator/src/pipeline.rs](https://github.com/Nutomic/squadron/blob/99234eb023487cfd2e6959e38989708d8a0c3260/crates/orchestrator/src/pipeline.rs#L249-L309); [crates/orchestrator/src/pipeline.rs](https://github.com/Nutomic/squadron/blob/99234eb023487cfd2e6959e38989708d8a0c3260/crates/orchestrator/src/pipeline.rs#L541-L560); [crates/orchestrator/src/pipeline.rs](https://github.com/Nutomic/squadron/blob/99234eb023487cfd2e6959e38989708d8a0c3260/crates/orchestrator/src/pipeline.rs#L2020-L2059); [README.md](https://github.com/Nutomic/squadron/blob/99234eb023487cfd2e6959e38989708d8a0c3260/README.md#L40-L54)
- Basis: structural
- Confidence: high
- Caveats: Chaining is meaningful product iteration, not by itself S4.

### Absence scope

- Surfaces inspected: Case planner, judge selection, chain start, model settings and runtime self-heal.
- Plausible first-party paths checked: Product variants, next-generation seed, retries and model choice.
- Why no material first-party path remains: No outside/future sensing-to-capability decision and return; next run changes target artifact and prompt.

## S5 — Policy and identity

- State: —
- Function: No supplied runtime ultimate-policy decision loop.
- Disturbance / variety regulated: User task and local operating constraints.
- Decisive decision or feedback right: No qualifying identity-level matter and decision.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Role prompts, local binding requirements, user configuration and run input.
- Closure path: Settings constrain task execution; no identity-policy arbitration or returned governance decision.
- Why this is / is not agent-owned: Static role constraints and operator task choice do not close S5.
- Evidence: [README.md](https://github.com/Nutomic/squadron/blob/99234eb023487cfd2e6959e38989708d8a0c3260/README.md#L34-L54); [README.md](https://github.com/Nutomic/squadron/blob/99234eb023487cfd2e6959e38989708d8a0c3260/README.md#L56-L84); [crates/prompts/src/roles.rs](https://github.com/Nutomic/squadron/blob/99234eb023487cfd2e6959e38989708d8a0c3260/crates/prompts/src/roles.rs#L232-L243); [crates/orchestrator/src/pipeline.rs](https://github.com/Nutomic/squadron/blob/99234eb023487cfd2e6959e38989708d8a0c3260/crates/orchestrator/src/pipeline.rs#L249-L309)
- Basis: structural
- Confidence: high
- Caveats: Operator authority over local deployment settings is not established ultimate-policy closure.

### Absence scope

- Surfaces inspected: Role prompts, settings, trust-boundary docs and chain controls.
- Plausible first-party paths checked: User prompt/target/model choice, safety constraints, final winner override.
- Why no material first-party path remains: All are task or configuration controls without a supplied identity-level governance decision and return.

## Recursion

Parallel case lanes are distinct operational cells inside one local deployment; validator is a distinct complementary evidence actor, not automatically a separate viable organization. Chained product runs are successive tasks.

## Variety and escalation

Tool feedback, lane snapshots, budgets, retry/self-heal, independent validator findings and terminal exclusion handle task and quality disturbances. No separate identity-level escalation loop established.

## Evidence gaps

Pinned source review only; no live provider execution, screenshots generated by this assessment, independent audit of this assessment, or measured runtime effectiveness. Read-only validator tool surface does not guarantee model/provider diversity or OS isolation. Public repository license not verified; no source code redistributed. Historical cloud deployment excluded from current boundary.
