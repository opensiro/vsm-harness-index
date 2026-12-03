---
harness_id: smolpaw
project_name: smolpaw
repository: https://github.com/aurora7795/smolpaw
review_ref: 344106fb87fc1ac7482f729cde2a41abc72b78df
reviewed_at: 2026-12-03
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: —
autonomy_s3: P
autonomy_s3_star: —
autonomy_s4: P
autonomy_s5: —
---

# smolpaw

## Review boundary

- System in focus: One local SmolPaw installation with interactive and scheduled tasks.
- Purpose and identity: Use small local models to discover and operate user-provided services with supervised mutations.
- Relevant environment: Owner, local model server, files, service APIs and web.
- Standard-distribution boundary: Python agent, generic tools, web Session and schedule store; installed smolagents dependency as runtime support.
- Credited operating / distribution surfaces: CLI, web, scheduled read-only mode, saved skills, memory and confirmation hooks.
- Adjacent first-party surfaces excluded from ownership: Development delegation log, benchmark fixtures/evals and Radarr comparison baseline.
- First-party operating / deployment modes considered: Interactive terminal/web, noninteractive and scheduled read-only runs.
- Recursion level: One installation, not project maintainers or external service organizations.
- Reviewed revision: 344106fb87fc1ac7482f729cde2a41abc72b78df
- Observation date: 2026-12-03
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

A ToolCallingAgent uses generic tools against a selected local model provider. Requests run through one session, with status/history, step limits, stall detection and owner confirmation for writes. The scheduler dispatches read-only prompts serially; outcomes are recorded. Skills and memory persist on disk. A direct HTTP readback verifies writes for the human report. [agent.py L328-388](https://github.com/aurora7795/smolpaw/blob/344106fb87fc1ac7482f729cde2a41abc72b78df/agent.py#L328-L388); [scheduler.py L52-84](https://github.com/aurora7795/smolpaw/blob/344106fb87fc1ac7482f729cde2a41abc72b78df/scheduler.py#L52-L84); [web.py L435-514](https://github.com/aurora7795/smolpaw/blob/344106fb87fc1ac7482f729cde2a41abc72b78df/web.py#L435-L514); [generic_tools.py L689-746](https://github.com/aurora7795/smolpaw/blob/344106fb87fc1ac7482f729cde2a41abc72b78df/generic_tools.py#L689-L746).

## Operational model

The model chooses service discovery, calls and answers for ordinary tasks. One active task uses the installation at a time; the scheduler and human-set limits constrain execution. The parent owner controls recurring commitments and chooses whether to retain model-proposed reusable procedures. Tool approvals alone are local operational permissions.

## S1 — Operations

- State: A
- Function: Discover and operate services, retrieve information and answer requests.
- Disturbance / variety regulated: Uncertain service schema, task and tool results.
- Decisive decision or feedback right: Choose next tool action and response.
- Decision owner: Local model in ToolCallingAgent.
- Supporting / enforcement mechanisms: Tool definitions, approval and path checks, stall and step limits.
- Closure path: Tool execution feeds model run; answer and actual action summary are returned.
- Boundary reachability: Shipped CLI and web instantiate this agent; scheduled reads use the same path.
- Why this is / is not agent-owned: The model selects actions, including freely executable reads; approval constrains particular mutations, not every ordinary decision.
- Evidence: [agent.py L328-388](https://github.com/aurora7795/smolpaw/blob/344106fb87fc1ac7482f729cde2a41abc72b78df/agent.py#L328-L388); [generic_tools.py L792-841](https://github.com/aurora7795/smolpaw/blob/344106fb87fc1ac7482f729cde2a41abc72b78df/generic_tools.py#L792-L841); [generic_tools.py L1585-1595](https://github.com/aurora7795/smolpaw/blob/344106fb87fc1ac7482f729cde2a41abc72b78df/generic_tools.py#L1585-L1595).
- Basis: structural
- Confidence: Medium
- Caveats: Pinned source inspection; no live provider execution.

## S2 — Coordination

- State: —
- Function: No distinct inter-S1 conflict regulation function established.
- Disturbance / variety regulated: Potential simultaneous prompts or scheduled work.
- Decisive decision or feedback right: No qualifying coordination judgment.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Session lock, oldest-due dispatch and one active request.
- Closure path: New requests wait for the single operating loop.
- Why this is / is not agent-owned: Serial mutual exclusion prevents concurrent execution; no distinct co-operating S1 units or conflict-specific feedback.
- Evidence: [scheduler.py L52-84](https://github.com/aurora7795/smolpaw/blob/344106fb87fc1ac7482f729cde2a41abc72b78df/scheduler.py#L52-L84); [web.py L352-402](https://github.com/aurora7795/smolpaw/blob/344106fb87fc1ac7482f729cde2a41abc72b78df/web.py#L352-L402); [agent.py L328-388](https://github.com/aurora7795/smolpaw/blob/344106fb87fc1ac7482f729cde2a41abc72b78df/agent.py#L328-L388).
- Basis: structural
- Confidence: Medium
- Caveats: Pinned source inspection; no live provider execution.

### Absence scope

- Surfaces inspected: Agent builder, web session, scheduler and schedule store.
- Plausible first-party paths checked: Multi-chat history, periodic prompt dispatch, summary model and lock.
- Why no material first-party path remains: All dispatch reaches the same serial operational agent; summary generation is not a distinct operational unit.

## S3 — Inside-and-now control

- State: P
- Function: Owner regulates current commitments of the installation's recurring task portfolio.
- Disturbance / variety regulated: Overdue, failed, unapproved or no-longer-needed recurring tasks and competing use of one model slot.
- Decisive decision or feedback right: Change recurring work, enable/disable, edit or remove commitments and set global execution constraints from current status.
- Decision owner: Installation owner.
- Supporting / enforcement mechanisms: Schedule status API, persistence, settings rebuild and deterministic dispatch.
- Closure path: Outcome/status appears to owner; accepted edits affect due prompts and constraints in subsequent runs.
- Boundary reachability: Web owner mode includes the schedule list, current run status, controls and saved schedule settings.
- Why this is / is not agent-owned: Owner chooses which obligations continue and under which shared limits; scheduler only enforces choice.
- Evidence: [web.py L860-901](https://github.com/aurora7795/smolpaw/blob/344106fb87fc1ac7482f729cde2a41abc72b78df/web.py#L860-L901); [web.py L941-996](https://github.com/aurora7795/smolpaw/blob/344106fb87fc1ac7482f729cde2a41abc72b78df/web.py#L941-L996); [web.py L1050-1082](https://github.com/aurora7795/smolpaw/blob/344106fb87fc1ac7482f729cde2a41abc72b78df/web.py#L1050-L1082); [web.py L1105-1172](https://github.com/aurora7795/smolpaw/blob/344106fb87fc1ac7482f729cde2a41abc72b78df/web.py#L1105-L1172); [schedules.py L267-321](https://github.com/aurora7795/smolpaw/blob/344106fb87fc1ac7482f729cde2a41abc72b78df/schedules.py#L267-L321); [scheduler.py L52-84](https://github.com/aurora7795/smolpaw/blob/344106fb87fc1ac7482f729cde2a41abc72b78df/scheduler.py#L52-L84).
- Basis: structural
- Confidence: Medium
- Caveats: Pinned source inspection; no live provider execution.
- Whole-system current view: One active session, current run, all supported schedules with last status, next/last run and errors, plus shared model and timeout settings.
- Current-control decision scope: Portfolio commitment changes and common resource/step constraints; returned decisions govern the single dispatch loop.

## S3* — Complementary audit

- State: —
- Function: No autonomous or constructor-specific complementary audit judgment established.
- Disturbance / variety regulated: Misreported writes and incorrect summaries.
- Decisive decision or feedback right: No agent audit decision; direct readback reports mechanically computed mismatches.
- Decision owner: Runtime fixed checks and human reader.
- Supporting / enforcement mechanisms: Follow-up GET, activity feed and logs, external test fixtures.
- Closure path: Warnings go to human report, not back to an independent audit actor.
- Why this is / is not agent-owned: Independent data retrieval alone is not autonomous judgment; development evaluations do not close operational audit.
- Evidence: [generic_tools.py L689-746](https://github.com/aurora7795/smolpaw/blob/344106fb87fc1ac7482f729cde2a41abc72b78df/generic_tools.py#L689-L746); [generic_tools.py L828-841](https://github.com/aurora7795/smolpaw/blob/344106fb87fc1ac7482f729cde2a41abc72b78df/generic_tools.py#L828-L841); [agent.py L383-388](https://github.com/aurora7795/smolpaw/blob/344106fb87fc1ac7482f729cde2a41abc72b78df/agent.py#L383-L388); [web.py L941-975](https://github.com/aurora7795/smolpaw/blob/344106fb87fc1ac7482f729cde2a41abc72b78df/web.py#L941-L975).
- Basis: structural
- Confidence: Medium
- Caveats: Pinned source inspection; no live provider execution.

### Absence scope

- Surfaces inspected: HTTP readback, runtime activity report, web run history, summary generation and separate development evaluations.
- Plausible first-party paths checked: Independent verification of mutations, trace inspection, extra summary call, eval scripts.
- Why no material first-party path remains: Readback is fixed comparison and human-facing; no first-party audit-specific agent decision/feedback path is supplied.

## S4 — Outside-and-then intelligence

- State: P
- Function: Retain learned reusable service-operating procedures for future work.
- Disturbance / variety regulated: Unfamiliar external service schemas, failed approaches and changing interfaces.
- Decisive decision or feedback right: Approve or reject proposed reusable skill that changes future task procedure.
- Decision owner: Installation owner; model proposes skill content.
- Supporting / enforcement mechanisms: write_skill confirmation, persisted Markdown skill, list/read and prompt injection.
- Closure path: Agent learns a service-specific procedure, proposes it, owner confirms, file persists and later skill reading or agent construction applies it.
- Boundary reachability: Standard generic toolset exposes write_skill/read_skill and the builder loads skills.
- Why this is / is not agent-owned: Agent proposes future capability changes but cannot persist them without the parent's decision; unattended mode declines writes.
- Evidence: [generic_tools.py L1395-1460](https://github.com/aurora7795/smolpaw/blob/344106fb87fc1ac7482f729cde2a41abc72b78df/generic_tools.py#L1395-L1460); [generic_tools.py L1585-1616](https://github.com/aurora7795/smolpaw/blob/344106fb87fc1ac7482f729cde2a41abc72b78df/generic_tools.py#L1585-L1616); [agent.py L340-348](https://github.com/aurora7795/smolpaw/blob/344106fb87fc1ac7482f729cde2a41abc72b78df/agent.py#L340-L348); [web.py L435-443](https://github.com/aurora7795/smolpaw/blob/344106fb87fc1ac7482f729cde2a41abc72b78df/web.py#L435-L443).
- Basis: structural
- Confidence: Medium
- Caveats: Pinned source inspection; no live provider execution.
- External distinction: Learn how an external service or unfamiliar task environment actually works using tool evidence.
- Future / prospective distinction: Instruction explicitly identifies reusable lessons for later tasks, separate from finishing the current request.
- Adaptation option generated: Model proposes new/updated reusable how-to skill with exact learned procedure.
- Path back into current capability / S3: Owner approval writes the skill; later list/read or agent construction makes the learned procedure usable in future operations.

## S5 — Policy and identity

- State: —
- Function: No first-party identity or ultimate-policy issue resolution loop established.
- Disturbance / variety regulated: Potential competing owner preferences and safety rules.
- Decisive decision or feedback right: No system-level identity/policy decision loop evidenced.
- Decision owner: Owner/developer supplies fixed configuration and permissions.
- Supporting / enforcement mechanisms: Static guidance, notes, settings, per-action approval.
- Closure path: Ordinary settings and local confirmations affect task execution, not a returned identity/policy decision.
- Why this is / is not agent-owned: Owner ability to configure or stop an agent is not sufficient for S5.
- Evidence: [generic_tools.py L1585-1616](https://github.com/aurora7795/smolpaw/blob/344106fb87fc1ac7482f729cde2a41abc72b78df/generic_tools.py#L1585-L1616); [web.py L560-599](https://github.com/aurora7795/smolpaw/blob/344106fb87fc1ac7482f729cde2a41abc72b78df/web.py#L560-L599); [web.py L1050-1082](https://github.com/aurora7795/smolpaw/blob/344106fb87fc1ac7482f729cde2a41abc72b78df/web.py#L1050-L1082).
- Basis: structural
- Confidence: Medium
- Caveats: Pinned source inspection; no live provider execution.

### Absence scope

- Surfaces inspected: Prompt guidance, notes, skill/memory tools, web settings and approval routes.
- Plausible first-party paths checked: Policy escalation to owner, preference memory, configuration edits, project governance.
- Why no material first-party path remains: The supplied mechanisms constrain individual tasks and future procedures; no identity/ultimate-policy issue, decisive authority and return loop at installation recursion.

## Distributed OSS parent arrangement

Project development and delegated coding reviews are outside this installation boundary; owner authority is installation-local.

## Self-hosted and non-human modes

Local interactive operation supports owner-controlled schedule commitments and parent-gated skill persistence; scheduled operation declines approval-requiring actions.

## Recursion

No nested organizational recursion established; the summary model call is not a nested viable system.

## Variety and escalation

Tool feedback, bounded retries/stall stops, owner confirmation and schedule outcome reporting absorb local variety. Deferred schedule approvals are reports, not a distinct algedonic channel or an automatic approval replay.

## Evidence gaps

Static inspection at the frozen revision only; live model quality, effects across fresh installations and independently reproduced semantic audit not established. No claim that every possible custom composition lacks a function.
