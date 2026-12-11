---
harness_id: lattice
project_name: Lattice
repository: https://github.com/actava-ai/lattice
review_ref: 6269e151068e3168faa882d9924366dbeed3455bb1a0a307f87e177c7dc78fcd
reviewed_at: 2026-12-11
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: A
autonomy_s3: A(P)
autonomy_s3_star: C
autonomy_s4: —
autonomy_s5: P
---
# Lattice

## Review boundary

- System in focus: Shipped Lattice deployment in local coding-team and model-backed campaign modes.
- Purpose and identity: Coordinate independently operating coding or research units and return their evidence and deliverables to the operator.
- Relevant environment: User, source projects and research inputs, installed coding CLIs and configured sandbox pools or local workers.
- Standard-distribution boundary: Lattice CLI/MCP, bundled admiral and worker guidance, workload and campaign runner, result storage and control paths.
- Credited operating / distribution surfaces: Model-backed CLI launches, campaign unit sessions with artifact and peer feedback, admiral/campaign controls, composable evidence review and durable owner playbook rules.
- Adjacent first-party surfaces excluded from ownership: Research demonstrations, example recipes as outcome claims, repository development and release systems, model providers' organizations.
- First-party operating / deployment modes considered: Local admiral-led workers, model-backed campaigns, user-directed campaign control and local policy rule adoption. Shell-only units are outside positive agent ownership claims.
- Recursion level: One Lattice deployment, taking a campaign's active multi-unit cohort or an admiral's owned local workers as its operating units.
- Reviewed revision: 6269e151068e3168faa882d9924366dbeed3455bb1a0a307f87e177c7dc78fcd
- Observation date: 2026-12-11
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Launch binds a model-backed worker to project scope, and the campaign runner starts distinct goal units in local or provider pools. Unit prompts declare per-unit output directories, visibility of peer records and incoming steering. Work results and evidence are aggregated and reported to the original admiral. Native controls apply a paused or revised concurrency state to the next dispatch. Local worker launches resolve durable playbook layers. [internal/lattice/lattice.go:369-425](https://github.com/actava-ai/lattice/blob/6269e151068e3168faa882d9924366dbeed3455bb1a0a307f87e177c7dc78fcd/internal/lattice/lattice.go#L369-L425), [internal/campaign/run.go:263-292](https://github.com/actava-ai/lattice/blob/6269e151068e3168faa882d9924366dbeed3455bb1a0a307f87e177c7dc78fcd/internal/campaign/run.go#L263-L292), [internal/campaign/run.go:377-415](https://github.com/actava-ai/lattice/blob/6269e151068e3168faa882d9924366dbeed3455bb1a0a307f87e177c7dc78fcd/internal/campaign/run.go#L377-L415), [internal/campaign/prompt.go:20-53](https://github.com/actava-ai/lattice/blob/6269e151068e3168faa882d9924366dbeed3455bb1a0a307f87e177c7dc78fcd/internal/campaign/prompt.go#L20-L53), [internal/lattice/campaign_report.go:26-39](https://github.com/actava-ai/lattice/blob/6269e151068e3168faa882d9924366dbeed3455bb1a0a307f87e177c7dc78fcd/internal/lattice/campaign_report.go#L26-L39), [internal/playbook/playbook.go:125-145](https://github.com/actava-ai/lattice/blob/6269e151068e3168faa882d9924366dbeed3455bb1a0a307f87e177c7dc78fcd/internal/playbook/playbook.go#L125-L145).

## Operational model

Model-backed units own their local work and evidence outputs. In configured peer-read mode they can respond to material conflicts in research coverage. The admiral can regulate the current portfolio, with a separate direct human-control mode. A configured comparator can inspect raw unit outputs and report a challenge.

## S1 — Operations

- State: A
- Function: Execute an assigned coding or research unit.
- Disturbance / variety regulated: Repository or experiment observations, command outputs and peer evidence relevant to a goal.
- Decisive decision or feedback right: Choose the substantive investigation, tool actions and resulting artifact.
- Decision owner: The model-backed unit's CLI agent.
- Supporting / enforcement mechanisms: First-party process launch, per-unit goal/scope, output directory, metering and findings capture.
- Closure path: Runner starts the goal-bearing agent, exposes its working and evidence files, and gathers its resulting artifacts and summary. Unit can revise findings and read accountable steering on its next update.
- Why this is / is not agent-owned: Tools and admission select where the unit runs, while the model owns work choices and the resulting claim.
- Boundary reachability: A campaign goal unit runs through the first-party runner with a configured model provider. A local project worker uses the normal spawn path.
- Evidence: [internal/campaign/run.go:377-415](https://github.com/actava-ai/lattice/blob/6269e151068e3168faa882d9924366dbeed3455bb1a0a307f87e177c7dc78fcd/internal/campaign/run.go#L377-L415), [internal/campaign/prompt.go:20-51](https://github.com/actava-ai/lattice/blob/6269e151068e3168faa882d9924366dbeed3455bb1a0a307f87e177c7dc78fcd/internal/campaign/prompt.go#L20-L51), [internal/lattice/lattice.go:369-425](https://github.com/actava-ai/lattice/blob/6269e151068e3168faa882d9924366dbeed3455bb1a0a307f87e177c7dc78fcd/internal/lattice/lattice.go#L369-L425)
- Basis: structural
- Confidence: high
- Caveats: Scope is actual model-goal units, not deterministic shell commands packaged as other units.

## S2 — Coordination

- State: A
- Function: Anticipate and dampen redundant parallel investigation by separate campaign units.
- Disturbance / variety regulated: Separate agents may repeat the same approach or file the same blocker, wasting concurrent capacity.
- Decisive decision or feedback right: Choose how to redirect individual work after examining peer working files and findings.
- Decision owner: Each model unit in the documented cooperative peer-read mode. The admiral/author configures availability of the mode.
- Supporting / enforcement mechanisms: Per-unit output ownership, current peer work snapshots, findings visibility and instruction to use them to avoid repeated work.
- Closure path: Each unit forms its own approach, can inspect peers' working evidence and own analysis, and changes later investigation or suppresses an already reported blocker. It writes the updated evidence in its own folder for others.
- Why this is / is not agent-owned: The runtime supplies the channels. The unit evaluates actual overlap and chooses the investigative response; the isolated mode alone does not establish autonomous coordination.
- Boundary reachability: Supported campaign peer-read selection is used by UnitAgent and changes the native unit prompt and workspace visibility.
- Evidence: [internal/campaign/run.go:377-401](https://github.com/actava-ai/lattice/blob/6269e151068e3168faa882d9924366dbeed3455bb1a0a307f87e177c7dc78fcd/internal/campaign/run.go#L377-L401), [internal/campaign/prompt.go:20-51](https://github.com/actava-ai/lattice/blob/6269e151068e3168faa882d9924366dbeed3455bb1a0a307f87e177c7dc78fcd/internal/campaign/prompt.go#L20-L51), [internal/campaign/prompt_board.go:3-29](https://github.com/actava-ai/lattice/blob/6269e151068e3168faa882d9924366dbeed3455bb1a0a307f87e177c7dc78fcd/internal/campaign/prompt_board.go#L3-L29), [internal/mcp/instructions.md:119-141](https://github.com/actava-ai/lattice/blob/6269e151068e3168faa882d9924366dbeed3455bb1a0a307f87e177c7dc78fcd/internal/mcp/instructions.md#L119-L141)
- Basis: structural
- Confidence: medium
- Caveats: Bounded to the cooperative mode and document-corroborated source behavior. Independent replication may be intentionally retained.
- Distinct S1 units: Separate goal-bearing model units within one live cohort, with autonomous methods and artifacts.
- Inter-S1 disturbance: Duplicated investigative work and redundant blocker reports across concurrently active units.
- Attenuating coordination relation: Access to in-progress peer files and a board that identifies known blockers, plus structurally distinct write scopes.
- Feedback into subsequent S1 behaviour: Units inspect updated peer evidence and revise their own actions and findings while preserving separate work products.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The peer-read path explicitly connects current peer work to avoiding concrete duplicated effort and blockers.

## S3 — Inside-and-now control

- State: A(P)
- Function: Regulate the capacity and active commitments of a current campaign.
- Disturbance / variety regulated: Failure bursts, stalled work, capacity/spend limits and unjustified results can threaten a running cohort.
- Decisive decision or feedback right: Choose whether to pause/resume, revise future concurrent starts, retry another attempt or steer units.
- Decision owner: Bundled admiral model when using its MCP path. Separately, a human operator through direct native controls.
- Supporting / enforcement mechanisms: Campaign-wide status/reports, persistent control events, control-state folding and dispatch checks.
- Closure path: In model mode campaign reports reach the admiral, which can select a revised concurrency or continuation decision and call the native control. Direct CLI operator decisions use the same event path independently of that agent. The next runner step applies the current state to starts.
- Why this is / is not agent-owned: Thresholds are enforced mechanically. The choice to apply a revised ceiling, hold or continue on the observed situation belongs to the active authority in each mode.
- Boundary reachability: Admiral instructions and MCP pool handler provide live status and control tools. Operator CLI pause/scale is a separate supported direct path.
- Evidence: [internal/mcp/instructions.md:38-52](https://github.com/actava-ai/lattice/blob/6269e151068e3168faa882d9924366dbeed3455bb1a0a307f87e177c7dc78fcd/internal/mcp/instructions.md#L38-L52), [internal/mcp/pool.go:39-43](https://github.com/actava-ai/lattice/blob/6269e151068e3168faa882d9924366dbeed3455bb1a0a307f87e177c7dc78fcd/internal/mcp/pool.go#L39-L43), [internal/mcp/pool_control.go:14-69](https://github.com/actava-ai/lattice/blob/6269e151068e3168faa882d9924366dbeed3455bb1a0a307f87e177c7dc78fcd/internal/mcp/pool_control.go#L14-L69), [cmd/lattice/campaign_control.go:14-33](https://github.com/actava-ai/lattice/blob/6269e151068e3168faa882d9924366dbeed3455bb1a0a307f87e177c7dc78fcd/cmd/lattice/campaign_control.go#L14-L33), [internal/campaign/run.go:233-288](https://github.com/actava-ai/lattice/blob/6269e151068e3168faa882d9924366dbeed3455bb1a0a307f87e177c7dc78fcd/internal/campaign/run.go#L233-L288)
- Basis: structural
- Confidence: high
- Caveats: Assessment credits campaign-level concurrency/current-start discretion. Lowering a ceiling does not end already running units.
- Whole-system current view: Running/queued units, cohort failures and findings, budget spent and concurrency across the campaign.
- Current-control decision scope: Campaign pause/resume, changed ceiling of future starts and targeted rework or steering within the configured envelope.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Admiral model via MCP | Campaign report or status calls disclose a whole-cohort problem | Model chooses the intervention, appends the control event through the tool and the runner changes subsequent dispatch. | [internal/mcp/instructions.md:38-52](https://github.com/actava-ai/lattice/blob/6269e151068e3168faa882d9924366dbeed3455bb1a0a307f87e177c7dc78fcd/internal/mcp/instructions.md#L38-L52), [internal/mcp/pool_control.go:14-69](https://github.com/actava-ai/lattice/blob/6269e151068e3168faa882d9924366dbeed3455bb1a0a307f87e177c7dc78fcd/internal/mcp/pool_control.go#L14-L69), [internal/campaign/run.go:233-288](https://github.com/actava-ai/lattice/blob/6269e151068e3168faa882d9924366dbeed3455bb1a0a307f87e177c7dc78fcd/internal/campaign/run.go#L233-L288) |
| Parent (`P`) | Human campaign operator via CLI | Direct inspection of live campaign state or a report requiring steering | Operator selects pause/scale. The CLI writes the event into the campaign log and the runner applies it without an admiral choosing. | [cmd/lattice/campaign_control.go:14-33](https://github.com/actava-ai/lattice/blob/6269e151068e3168faa882d9924366dbeed3455bb1a0a307f87e177c7dc78fcd/cmd/lattice/campaign_control.go#L14-L33), [internal/campaign/control.go:171-215](https://github.com/actava-ai/lattice/blob/6269e151068e3168faa882d9924366dbeed3455bb1a0a307f87e177c7dc78fcd/internal/campaign/control.go#L171-L215), [internal/campaign/run.go:233-288](https://github.com/actava-ai/lattice/blob/6269e151068e3168faa882d9924366dbeed3455bb1a0a307f87e177c7dc78fcd/internal/campaign/run.go#L233-L288) |

## S3* — Complementary audit

- State: C
- Function: Provide a distinct inspection path for challenging reported findings.
- Disturbance / variety regulated: Conclusions or summaries may obscure unsupported claims or missing evidence in related files.
- Decisive decision or feedback right: Configure a separate comparison unit, choose what it independently checks, and disposition the resulting challenge.
- Decision owner: Configured comparison agent judges evidence. An operator/admiral supplies its audit scope and disposition.
- Supporting / enforcement mechanisms: Fresh dependent session, direct access to per-unit evidence files, findings board and dismiss/restore control.
- Closure path: An explicitly scoped comparison unit can inspect raw artifacts after selected producer units finish. It returns an evidence-linked result. The control actor can dismiss a challenged item with a reason, altering the board agents use.
- Why this is / is not agent-owned: The shipped constructor has complementary access. A generic combining unit executing routine synthesis or the ordinary completion check does not supply independent audit by itself.
- Boundary reachability: First-party campaign unit dependency mode passes artifact paths into a separate session. The live findings mechanism accepts an explicit disposition.
- Evidence: [internal/campaign/prompt.go:20-53](https://github.com/actava-ai/lattice/blob/6269e151068e3168faa882d9924366dbeed3455bb1a0a307f87e177c7dc78fcd/internal/campaign/prompt.go#L20-L53), [internal/campaign/prompt_board.go:16-29](https://github.com/actava-ai/lattice/blob/6269e151068e3168faa882d9924366dbeed3455bb1a0a307f87e177c7dc78fcd/internal/campaign/prompt_board.go#L16-L29), [internal/mcp/pool_control.go:71-88](https://github.com/actava-ai/lattice/blob/6269e151068e3168faa882d9924366dbeed3455bb1a0a307f87e177c7dc78fcd/internal/mcp/pool_control.go#L71-L88), [internal/campaign/dismiss.go:29-46](https://github.com/actava-ai/lattice/blob/6269e151068e3168faa882d9924366dbeed3455bb1a0a307f87e177c7dc78fcd/internal/campaign/dismiss.go#L29-L46)
- Basis: structural
- Confidence: medium
- Caveats: This classification credits configurable complementary review. It does not claim that every campaign or reviewer enforces separation of model family, workspace access or audit mandate.
- Claim being audited: Correctness of a reported finding supported by a unit-produced evidence file.
- Ordinary reporting path: Producer summary/headline, status and campaign report aggregation.
- Complementary access path: Separately started comparison unit inspecting raw files and findings directly.
- Independence boundary: Different unit session and role, with the underlying campaign artifact store in common.
- Who acts on findings: Operator or admiral can reason about the challenge and dismiss or restore the affected finding.

## S4 — Outside-and-then intelligence

- State: —
- Function: No prospective adaptation loop established for deployment capability.
- Disturbance / variety regulated: New scientific findings, repeated process friction or changing work requests.
- Decisive decision or feedback right: Choose new research goals or adopt a different routable task policy.
- Decision owner: User or current-work admiral, depending on the scoped task.
- Supporting / enforcement mechanisms: Campaign dependencies, reports, routes and suggested retrospectives.
- Closure path: A later unit builds on completed evidence and can propose what to try next. Routes or playbook rules can be revised on user direction. No separate supplied loop models the future environment, compares adaptation options and feeds them into deployment capability.
- Why this is / is not agent-owned: Choosing later tasks in a research search is part of the declared current operational purpose. Retros are local signals without an evidenced prospective adaptation decision loop.
- Evidence: [internal/campaign/prompt.go:20-53](https://github.com/actava-ai/lattice/blob/6269e151068e3168faa882d9924366dbeed3455bb1a0a307f87e177c7dc78fcd/internal/campaign/prompt.go#L20-L53), [internal/mcp/instructions.md:96-103](https://github.com/actava-ai/lattice/blob/6269e151068e3168faa882d9924366dbeed3455bb1a0a307f87e177c7dc78fcd/internal/mcp/instructions.md#L96-L103), [internal/mcp/instructions.md:137-144](https://github.com/actava-ai/lattice/blob/6269e151068e3168faa882d9924366dbeed3455bb1a0a307f87e177c7dc78fcd/internal/mcp/instructions.md#L137-L144), [internal/playbook/playbook.go:125-145](https://github.com/actava-ai/lattice/blob/6269e151068e3168faa882d9924366dbeed3455bb1a0a307f87e177c7dc78fcd/internal/playbook/playbook.go#L125-L145)
- Basis: structural
- Confidence: high
- Caveats: A customized campaign's research target or a future governance layer can exhibit additional mechanisms.

### Absence scope

- Surfaces inspected: Campaign rounds and feedback, user routes, persistent notes and worker playbooks.
- Plausible first-party paths checked: Following promising unit results, repeated retro to playbook proposal, user correction of routes.
- Why no material first-party path remains: Only task continuation or local experiential preferences were evidenced. No supplied external change model and decision closure into prospective deployment capability.

## S5 — Policy and identity

- State: P
- Function: Maintain standing installation policy for future local workers under user mandate.
- Disturbance / variety regulated: Immediate work efficiency can conflict with the owner's durable delegation and operating constraints.
- Decisive decision or feedback right: Decide, add or withdraw a standing user rule for every local worker.
- Decision owner: Human installation owner acting as organizational parent in the supported local mode.
- Supporting / enforcement mechanisms: CLI rule add/remove, admiral-mediated recording, durable policy layers and launch-time application.
- Closure path: A recurring concern can be raised to the user as a playbook change. The user decides the lasting rule. The CLI or admiral rule record changes the user playbook layer; future launches resolve the new layer into agent prompts.
- Why this is / is not agent-owned: The admiral can propose or record the user decision, while the standing authority is assigned to the user. Task-level approvals are separate evidence.
- Boundary reachability: The shipped owner rule interface stores standing constraints, and normal local worker launch reads the resulting playbook layer.
- Evidence: [internal/mcp/instructions.md:79-94](https://github.com/actava-ai/lattice/blob/6269e151068e3168faa882d9924366dbeed3455bb1a0a307f87e177c7dc78fcd/internal/mcp/instructions.md#L79-L94), [internal/mcp/instructions.md:137-144](https://github.com/actava-ai/lattice/blob/6269e151068e3168faa882d9924366dbeed3455bb1a0a307f87e177c7dc78fcd/internal/mcp/instructions.md#L137-L144), [internal/mcp/rule.go:14-24](https://github.com/actava-ai/lattice/blob/6269e151068e3168faa882d9924366dbeed3455bb1a0a307f87e177c7dc78fcd/internal/mcp/rule.go#L14-L24), [cmd/lattice/rule.go:18-71](https://github.com/actava-ai/lattice/blob/6269e151068e3168faa882d9924366dbeed3455bb1a0a307f87e177c7dc78fcd/cmd/lattice/rule.go#L18-L71), [internal/playbook/playbook.go:125-145](https://github.com/actava-ai/lattice/blob/6269e151068e3168faa882d9924366dbeed3455bb1a0a307f87e177c7dc78fcd/internal/playbook/playbook.go#L125-L145), [internal/lattice/lattice.go:419-449](https://github.com/actava-ai/lattice/blob/6269e151068e3168faa882d9924366dbeed3455bb1a0a307f87e177c7dc78fcd/internal/lattice/lattice.go#L419-L449)
- Basis: structural
- Confidence: high
- Caveats: Scope is durable installation policy conveyed as instructions for new local workers, not proof of provider-side enforcement or universal application to cloud units.
- Identity / ultimate-policy issue: A user-defined standing boundary on how the installation's future workers may operate across tasks.
- Ultimate authority in each claimed mode: The installation owner chooses and can remove a durable worker rule. The admiral may record the owner's decision.
- Return-to-operation path: Changed user rule is resolved into the next local worker's launch playbook.

## Recursion, variety, and escalation

Model units absorb local task variety while peer-read and independent modes choose different feedback exposure. Campaign-wide pauses, starts and ceilings can return through admiral or operator controls. Standing local owner rules travel into future launches.

## Evidence gaps

Pinned first-party source review. No live CLI model, cloud pool or experiment was run. Evidence does not establish reviewer independence for every custom campaign, full enforcement of instruction-layer isolation, or a separately implemented deployment adaptation process.
