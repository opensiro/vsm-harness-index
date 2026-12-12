---
harness_id: too-many-agents
project_name: Too Many Agents
repository: https://github.com/himanshu5trpth/too-many-agents
review_ref: 9d6fbfefbaa06b887c6d37e8c3999226bf1191b9
reviewed_at: 2026-12-12
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: excluded-no-agentic-vsm
autonomy_s1: —
autonomy_s2: —
autonomy_s3: —
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---

# Too Many Agents

## Review boundary

- System in focus: Too Many Agents terminal and packaged host integration at the frozen revision.
- Purpose and identity: Maintain shared project state, inspect worker capability, stage task intents, expose planning/verification primitives and supply an offline reference workflow.
- Relevant environment: Local SQLite/artefacts, participating host agents, optional subprocesses and DOI records, project operator.
- Standard-distribution boundary: Python package, CLI, stdio MCP dispatcher, bundled host skill, storage, simulator, approval staging and verifier.
- Credited operating / distribution surfaces: State mutations, host instructions, task intent receipt, snapshot, simulator, optional isolated script adapter and verifier helpers.
- Adjacent first-party surfaces excluded from ownership: Downstream host execution loops, demo fixtures as production observations, README claims beyond the wired commands, providers and maintainer CI.
- First-party operating / deployment modes considered: CLI project create/export/replay, host skill via MCP, offline demo, direct verifier helper.
- Recursion level: One project control-plane installation at the command/host boundary.
- Reviewed revision: 9d6fbfefbaa06b887c6d37e8c3999226bf1191b9
- Observation date: 2026-12-12
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The CLI exposes discovery, demo/map, project export, replay and MCP. The live MCP assignment endpoint saves a PLANNED record and returns its revision. Snapshot and counterfactual endpoints read stored state. The offline demo runs an isolated helper process on fixed fixture data. The separate bibliography verifier outputs a claim-bound receipt, with an explicit retraction helper, but the live dispatcher does not invoke that worker or consume the receipt. [src/tma/cli.py:110-154](https://github.com/himanshu5trpth/too-many-agents/blob/9d6fbfefbaa06b887c6d37e8c3999226bf1191b9/src/tma/cli.py#L110-L154), [src/tma/cli.py:191-208](https://github.com/himanshu5trpth/too-many-agents/blob/9d6fbfefbaa06b887c6d37e8c3999226bf1191b9/src/tma/cli.py#L191-L208), [src/tma/cli.py:251-265](https://github.com/himanshu5trpth/too-many-agents/blob/9d6fbfefbaa06b887c6d37e8c3999226bf1191b9/src/tma/cli.py#L251-L265), [src/tma/mcp_server.py:156-240](https://github.com/himanshu5trpth/too-many-agents/blob/9d6fbfefbaa06b887c6d37e8c3999226bf1191b9/src/tma/mcp_server.py#L156-L240), [src/tma/demo_runner.py:143-191](https://github.com/himanshu5trpth/too-many-agents/blob/9d6fbfefbaa06b887c6d37e8c3999226bf1191b9/src/tma/demo_runner.py#L143-L191), [src/tma/workers/bibtex_verify.py:234-300](https://github.com/himanshu5trpth/too-many-agents/blob/9d6fbfefbaa06b887c6d37e8c3999226bf1191b9/src/tma/workers/bibtex_verify.py#L234-L300).

## Operational model

The installed system records plans and approvals and exports shared state for participating hosts. `tma_delegate_task` acknowledges an intent with `PLANNED`; the dispatcher exposes no worker dispatch, results, replay-to-agent or publication-resume route. External hosts or custom integrations must close those operations. Canonically excluded from the autonomous agent harness corpus at this revision. The exclusion is a judgment about the published runtime boundary, independent of the utility of its planning and evidence primitives.

## S1 — Operations

- State: —
- Function: Operations was checked at this recursion.
- Disturbance / variety regulated: Agent selects a real worker, the worker executes a task, and observed outcomes come back through the installed product to inform the next local action.
- Decisive decision or feedback right: No function-specific decision channel was found.
- Decision owner: No first-party owner of this function was established.
- Supporting / enforcement mechanisms: Installed terminal dispatch, bundled host instructions, MCP task call, SQLite task writes, subprocess adapter and offline demo.
- Closure path: Host instructions cover planning and verification guidance. The live dispatch result is only PLANNED. The isolated subprocess is called by the offline demo, and subsequent live work and its result channel require an external host integration.
- Why this is / is not agent-owned: The linked stages and controls do not establish this organizational right.
- Evidence: [skills/tma/SKILL.md:13-32](https://github.com/himanshu5trpth/too-many-agents/blob/9d6fbfefbaa06b887c6d37e8c3999226bf1191b9/skills/tma/SKILL.md#L13-L32), [src/tma/cli.py:110-154](https://github.com/himanshu5trpth/too-many-agents/blob/9d6fbfefbaa06b887c6d37e8c3999226bf1191b9/src/tma/cli.py#L110-L154), [src/tma/mcp_server.py:156-189](https://github.com/himanshu5trpth/too-many-agents/blob/9d6fbfefbaa06b887c6d37e8c3999226bf1191b9/src/tma/mcp_server.py#L156-L189), [src/tma/storage.py:326-385](https://github.com/himanshu5trpth/too-many-agents/blob/9d6fbfefbaa06b887c6d37e8c3999226bf1191b9/src/tma/storage.py#L326-L385), [src/tma/demo_runner.py:143-165](https://github.com/himanshu5trpth/too-many-agents/blob/9d6fbfefbaa06b887c6d37e8c3999226bf1191b9/src/tma/demo_runner.py#L143-L165)
- Basis: structural
- Confidence: high
- Caveats: The finding is limited to the reviewed distribution and recursion.

### Absence scope

- Surfaces inspected: Installed terminal dispatch, bundled host instructions, MCP task call, SQLite task writes, subprocess adapter and offline demo.
- Plausible first-party paths checked: Agent selects a real worker, the worker executes a task, and observed outcomes come back through the installed product to inform the next local action.
- Why no material first-party path remains: Host instructions cover planning and verification guidance. The live dispatch result is only PLANNED. The isolated subprocess is called by the offline demo, and subsequent live work and its result channel require an external host integration.

## S2 — Coordination

- State: —
- Function: Coordination was checked at this recursion.
- Disturbance / variety regulated: Live peer blocking or contradictory simultaneous worker outputs, with retraction and feedback into changed worker behavior.
- Decisive decision or feedback right: No function-specific decision channel was found.
- Decision owner: No first-party owner of this function was established.
- Supporting / enforcement mechanisms: MCP assignment, SQLite DAG metadata, WaitForGraph and demo contested-claim cascade.
- Closure path: The demo illustrates those disturbances. The exposed task route writes a planning record and does not execute the wait/retraction loop against active peers. No live inter-worker return is wired.
- Why this is / is not agent-owned: The linked stages and controls do not establish this organizational right.
- Evidence: [src/tma/mcp_server.py:169-189](https://github.com/himanshu5trpth/too-many-agents/blob/9d6fbfefbaa06b887c6d37e8c3999226bf1191b9/src/tma/mcp_server.py#L169-L189), [src/tma/storage.py:326-372](https://github.com/himanshu5trpth/too-many-agents/blob/9d6fbfefbaa06b887c6d37e8c3999226bf1191b9/src/tma/storage.py#L326-L372), [src/tma/demo_runner.py:177-201](https://github.com/himanshu5trpth/too-many-agents/blob/9d6fbfefbaa06b887c6d37e8c3999226bf1191b9/src/tma/demo_runner.py#L177-L201), [src/tma/world_model.py:134-200](https://github.com/himanshu5trpth/too-many-agents/blob/9d6fbfefbaa06b887c6d37e8c3999226bf1191b9/src/tma/world_model.py#L134-L200)
- Basis: structural
- Confidence: high
- Caveats: The finding is limited to the reviewed distribution and recursion.

### Absence scope

- Surfaces inspected: MCP assignment, SQLite DAG metadata, WaitForGraph and demo contested-claim cascade.
- Plausible first-party paths checked: Live peer blocking or contradictory simultaneous worker outputs, with retraction and feedback into changed worker behavior.
- Why no material first-party path remains: The demo illustrates those disturbances. The exposed task route writes a planning record and does not execute the wait/retraction loop against active peers. No live inter-worker return is wired.

## S3 — Inside-and-now control

- State: —
- Function: Inside-and-now control was checked at this recursion.
- Disturbance / variety regulated: Coordinator regulating live resource or assignment commitments after portfolio feedback; human approval returning to executing work.
- Decisive decision or feedback right: No function-specific decision channel was found.
- Decision owner: No first-party owner of this function was established.
- Supporting / enforcement mechanisms: Project snapshot, resource envelope storage, pending intent and simulated assignment comparisons.
- Closure path: The snapshot and simulator provide insights and planning changes. Pending intent produces an elicitation response; the live dispatcher has no authoritative outcome and intervention feedback path into running workers.
- Why this is / is not agent-owned: The linked stages and controls do not establish this organizational right.
- Evidence: [src/tma/mcp_server.py:156-234](https://github.com/himanshu5trpth/too-many-agents/blob/9d6fbfefbaa06b887c6d37e8c3999226bf1191b9/src/tma/mcp_server.py#L156-L234), [src/tma/storage.py:511-573](https://github.com/himanshu5trpth/too-many-agents/blob/9d6fbfefbaa06b887c6d37e8c3999226bf1191b9/src/tma/storage.py#L511-L573), [src/tma/cli.py:251-265](https://github.com/himanshu5trpth/too-many-agents/blob/9d6fbfefbaa06b887c6d37e8c3999226bf1191b9/src/tma/cli.py#L251-L265)
- Basis: structural
- Confidence: high
- Caveats: The finding is limited to the reviewed distribution and recursion.

### Absence scope

- Surfaces inspected: Project snapshot, resource envelope storage, pending intent and simulated assignment comparisons.
- Plausible first-party paths checked: Coordinator regulating live resource or assignment commitments after portfolio feedback; human approval returning to executing work.
- Why no material first-party path remains: The snapshot and simulator provide insights and planning changes. Pending intent produces an elicitation response; the live dispatcher has no authoritative outcome and intervention feedback path into running workers.

## S3* — Complementary audit

- State: —
- Function: Complementary audit was checked at this recursion.
- Disturbance / variety regulated: Verifier reads raw sources independently and its findings invalidate actual running output through the standard control plane.
- Decisive decision or feedback right: No function-specific decision channel was found.
- Decision owner: No first-party owner of this function was established.
- Supporting / enforcement mechanisms: Demo subprocess receipts, packaged bibliography verifier, retraction helper, CLI replay and MCP tools.
- Closure path: The verifier and receipt-to-ATMS helper can be composed. The default dispatcher cannot invoke the verifier or apply its judgment to an operating worker, and the sample metrics come from an authored fixture.
- Why this is / is not agent-owned: The linked stages and controls do not establish this organizational right.
- Evidence: [src/tma/demo_runner.py:143-165](https://github.com/himanshu5trpth/too-many-agents/blob/9d6fbfefbaa06b887c6d37e8c3999226bf1191b9/src/tma/demo_runner.py#L143-L165), [src/tma/workers/bibtex_verify.py:234-300](https://github.com/himanshu5trpth/too-many-agents/blob/9d6fbfefbaa06b887c6d37e8c3999226bf1191b9/src/tma/workers/bibtex_verify.py#L234-L300), [src/tma/mcp_server.py:156-240](https://github.com/himanshu5trpth/too-many-agents/blob/9d6fbfefbaa06b887c6d37e8c3999226bf1191b9/src/tma/mcp_server.py#L156-L240)
- Basis: structural
- Confidence: high
- Caveats: The finding is limited to the reviewed distribution and recursion.

### Absence scope

- Surfaces inspected: Demo subprocess receipts, packaged bibliography verifier, retraction helper, CLI replay and MCP tools.
- Plausible first-party paths checked: Verifier reads raw sources independently and its findings invalidate actual running output through the standard control plane.
- Why no material first-party path remains: The verifier and receipt-to-ATMS helper can be composed. The default dispatcher cannot invoke the verifier or apply its judgment to an operating worker, and the sample metrics come from an authored fixture.

## S4 — Outside-and-then intelligence

- State: —
- Function: Outside-and-then intelligence was checked at this recursion.
- Disturbance / variety regulated: Use witnessed provider performance or external changes to generate and adopt persistent capability options for future project operation.
- Decisive decision or feedback right: No function-specific decision channel was found.
- Decision owner: No first-party owner of this function was established.
- Supporting / enforcement mechanisms: Environment probing, simulator, fixed provider posteriors, and external MCP schema records.
- Closure path: Counterfactual output is explicitly simulated and its MCP posteriors are fixed. Provider availability and schema inspection can inform external callers; neither returns an adopted operational capability change.
- Why this is / is not agent-owned: The linked stages and controls do not establish this organizational right.
- Evidence: [src/tma/cli.py:178-189](https://github.com/himanshu5trpth/too-many-agents/blob/9d6fbfefbaa06b887c6d37e8c3999226bf1191b9/src/tma/cli.py#L178-L189), [src/tma/mcp_server.py:215-239](https://github.com/himanshu5trpth/too-many-agents/blob/9d6fbfefbaa06b887c6d37e8c3999226bf1191b9/src/tma/mcp_server.py#L215-L239), [src/tma/world_model.py:327-425](https://github.com/himanshu5trpth/too-many-agents/blob/9d6fbfefbaa06b887c6d37e8c3999226bf1191b9/src/tma/world_model.py#L327-L425)
- Basis: structural
- Confidence: high
- Caveats: The finding is limited to the reviewed distribution and recursion.

### Absence scope

- Surfaces inspected: Environment probing, simulator, fixed provider posteriors, and external MCP schema records.
- Plausible first-party paths checked: Use witnessed provider performance or external changes to generate and adopt persistent capability options for future project operation.
- Why no material first-party path remains: Counterfactual output is explicitly simulated and its MCP posteriors are fixed. Provider availability and schema inspection can inform external callers; neither returns an adopted operational capability change.

## S5 — Policy and identity

- State: —
- Function: Policy and identity was checked at this recursion.
- Disturbance / variety regulated: Escalation of a legitimate project identity or ultimate-policy issue, followed by changed authority on subsequent work.
- Decisive decision or feedback right: No function-specific decision channel was found.
- Decision owner: No first-party owner of this function was established.
- Supporting / enforcement mechanisms: Project creation and classification, approval staging, persisted policy version fields and host operating rules.
- Closure path: The project takes input settings; the dispatcher creates pending action approvals and snapshots. No first-party process settles an identity/policy dispute and returns that decision through live work.
- Why this is / is not agent-owned: The linked stages and controls do not establish this organizational right.
- Evidence: [src/tma/storage.py:229-253](https://github.com/himanshu5trpth/too-many-agents/blob/9d6fbfefbaa06b887c6d37e8c3999226bf1191b9/src/tma/storage.py#L229-L253), [src/tma/mcp_server.py:190-214](https://github.com/himanshu5trpth/too-many-agents/blob/9d6fbfefbaa06b887c6d37e8c3999226bf1191b9/src/tma/mcp_server.py#L190-L214), [src/tma/cli.py:210-228](https://github.com/himanshu5trpth/too-many-agents/blob/9d6fbfefbaa06b887c6d37e8c3999226bf1191b9/src/tma/cli.py#L210-L228), [skills/tma/SKILL.md:15-21](https://github.com/himanshu5trpth/too-many-agents/blob/9d6fbfefbaa06b887c6d37e8c3999226bf1191b9/skills/tma/SKILL.md#L15-L21)
- Basis: structural
- Confidence: high
- Caveats: The finding is limited to the reviewed distribution and recursion.

### Absence scope

- Surfaces inspected: Project creation and classification, approval staging, persisted policy version fields and host operating rules.
- Plausible first-party paths checked: Escalation of a legitimate project identity or ultimate-policy issue, followed by changed authority on subsequent work.
- Why no material first-party path remains: The project takes input settings; the dispatcher creates pending action approvals and snapshots. No first-party process settles an identity/policy dispute and returns that decision through live work.

## Recursion

Project, agent labels and task records are represented, but the pinned distribution does not instantiate recurrent operational units controlled at that recursion.

## Variety and escalation

Fixture runs and calculations demonstrate support primitives. Live command failures return to their caller, and pending approvals report a staged intent.

## Evidence gaps

This review is static and excludes external agent runtimes. The demo subprocess executes fixed metric data; its output does not evidence an end-to-end live assessment or benchmark.
