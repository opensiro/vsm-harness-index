---
harness_id: tycho
project_name: Tycho
repository: https://github.com/XaineChaeson/tycho
review_ref: ff9794547bfdd46d94dd1f36bced67ce311433dc
reviewed_at: 2026-11-29
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: A
autonomy_s3: A(P)
autonomy_s3_star: A
autonomy_s4: A(P)
autonomy_s5: P
---

# Tycho

## Review boundary

- System in focus: One Tycho self-hosted project control plane with its project Router, dispatched worker sessions and host owner.
- Purpose and identity: Turn project requests into tracked outcomes and independently verify or regulate their delivery.
- Relevant environment: Node and SQLite host, enrolled worker machines, and a configured supported native agent CLI and account.
- Standard-distribution boundary: Installed Host and Node, built-in per-project Router and tools, native adapters, ledger, and owner console. Model inference and coding effects can occur in external CLI processes selected by the package.
- Credited operating / distribution surfaces: Router session and task loop, worker dispatch, delivery/clarification contracts, independent review, knowledge changes and host role policy.
- Adjacent first-party surfaces excluded from ownership: Upstream CLI internals, repository CI and contributor governance, separate integrations and design-only self-update steps.
- First-party operating / deployment modes considered: Ordinary native Router and dispatch, independent non-writer review, standard knowledge gate and owner-governed operation.
- Recursion level: One project delivery organization in a Tycho host.
- Reviewed revision: ff9794547bfdd46d94dd1f36bced67ce311433dc
- Observation date: 2026-11-29
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The Host opens a project Router session with packaged instructions, project material and a Tycho-owned tool catalog. The Router delegates work via the ledger, which persists tasks, rounds, requests and readbacks. Workers execute via native CLI adapters. The same Host exposes departmental delivery contracts, fixed-product review bindings and a gated knowledge capability registry. It applies standing role permissions from the host owner.

## Operational model

The Router autonomously maps project requests to concrete task and follow-up actions. Direct worker operations are supplied through configured native agents. The Host owns enforced state transitions and snapshots. The assessed S1 closure credits the packaged Router's choices and ledger outcomes, with native workers treated as the supplied execution mode.

## S1 — Operations

- State: A
- Function: Handle a project's request by forming, dispatching and following a tracked work item.
- Disturbance / variety regulated: Variable incoming requests, project context and worker outcomes.
- Decisive decision or feedback right: Choose a task goal, acceptance and execution entry and take further action from state and results.
- Decision owner: The packaged Tycho Router agent running through a configured native process.
- Supporting / enforcement mechanisms: Host session launcher, first-party tool catalog, SQLite ledger and deterministic worker dispatcher.
- Closure path: Model tool calls create and queue work, inspect current task state and return created identifiers and outcomes into continued operation.
- Boundary reachability: Tycho wires the project session with its own material, native launch and task actions in the supported installation.
- Why this is / is not agent-owned: The agent makes the operational task choice. Installing a supported model executor supplies its inference transport and worker capability.
- Evidence: [README.md](https://github.com/XaineChaeson/tycho/blob/ff9794547bfdd46d94dd1f36bced67ce311433dc/README.md#L20-L38), [service/main.ts](https://github.com/XaineChaeson/tycho/blob/ff9794547bfdd46d94dd1f36bced67ce311433dc/service/main.ts#L1285-L1316), [service/session-host.ts](https://github.com/XaineChaeson/tycho/blob/ff9794547bfdd46d94dd1f36bced67ce311433dc/service/session-host.ts#L51-L60), [service/tools.ts](https://github.com/XaineChaeson/tycho/blob/ff9794547bfdd46d94dd1f36bced67ce311433dc/service/tools.ts#L605-L702), [service/tools.ts](https://github.com/XaineChaeson/tycho/blob/ff9794547bfdd46d94dd1f36bced67ce311433dc/service/tools.ts#L860-L895).
- Basis: structural
- Confidence: high
- Caveats: Credit is limited to Tycho's built-in task loop. It does not import the internals of the external coding agents.

## S2 — Coordination

- State: A
- Function: Reconcile blocking producer-to-consumer mismatches among project workers.
- Disturbance / variety regulated: A consumer can be blocked on a specific version or interpretation of another worker's delivery.
- Decisive decision or feedback right: Decide the clarification, then return the resolved contract and matching delivery version to workers.
- Decision owner: Tycho Router or the authorized producer operating through the packaged contract path.
- Supporting / enforcement mechanisms: Versioned contract, producer revision binding, bounded clarification list and coalesced change notices.
- Closure path: A block carries an identified question. The Router/producer answers it, changes contract state, and the dispatcher includes the contract in worker material.
- Boundary reachability: The built-in project tool catalog provides contract actions and the normal dispatcher supplies their state.
- Why this is / is not agent-owned: The answer and corrective course are agent decisions. Version checking and status changes execute them.
- Evidence: [service/tools.ts](https://github.com/XaineChaeson/tycho/blob/ff9794547bfdd46d94dd1f36bced67ce311433dc/service/tools.ts#L1297-L1362), [service/collaboration.ts](https://github.com/XaineChaeson/tycho/blob/ff9794547bfdd46d94dd1f36bced67ce311433dc/service/collaboration.ts#L336-L420), [service/dispatcher.ts](https://github.com/XaineChaeson/tycho/blob/ff9794547bfdd46d94dd1f36bced67ce311433dc/service/dispatcher.ts#L329-L350).
- Basis: structural
- Confidence: medium
- Caveats: The claim is scoped to tasks that participate in a first-party artifact contract.
- Distinct S1 units: Producer and consumer execution units operating on separate project tasks.
- Inter-S1 disturbance: A consumer is blocked by an incompatible, ambiguous or missing producer delivery at a tracked version.
- Attenuating coordination relation: The bounded clarification separates a dependent unit's blockage from generic progress messages and assigns it to the producer or Router.
- Feedback into subsequent S1 behaviour: The version-bound answer and updated contract appear in dispatched task material and determine what the consumer can use.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The packaged path repairs an explicitly recorded incompatibility across operational task boundaries.

## S3 — Inside-and-now control

- State: A(P)
- Function: Control the project portfolio's live work and acceptance commitments.
- Disturbance / variety regulated: A round may stall, deliver inadequate work or report completion before the active commitment is met.
- Decisive decision or feedback right: Continue, rework or accept a tracked result within the delegated gate. The owner can pause the project and intervene in work.
- Decision owner: Project Router in automatic operation, and host/project owner in the console control mode.
- Supporting / enforcement mechanisms: Task/round ledger, product gates, current console views and persisted intervention state.
- Closure path: Router actions change task state and later dispatch. Owner pause and acceptance interventions return decisions into the same lead/worker operation.
- Boundary reachability: The Router tool catalog and owner console are first-party modes of the same Host.
- Why this is / is not agent-owned: The active request and evidence are assessed by the Router or operator. The ledger applies the resulting transition and keeps restrictions.
- Evidence: [service/tools.ts](https://github.com/XaineChaeson/tycho/blob/ff9794547bfdd46d94dd1f36bced67ce311433dc/service/tools.ts#L860-L895), [service/tools.ts](https://github.com/XaineChaeson/tycho/blob/ff9794547bfdd46d94dd1f36bced67ce311433dc/service/tools.ts#L933-L1078), [service/http.ts](https://github.com/XaineChaeson/tycho/blob/ff9794547bfdd46d94dd1f36bced67ce311433dc/service/http.ts#L1824-L1845), [service/http.ts](https://github.com/XaineChaeson/tycho/blob/ff9794547bfdd46d94dd1f36bced67ce311433dc/service/http.ts#L2438-L2498).
- Basis: structural
- Confidence: high
- Caveats: The Router cannot waive an owner-reserved review exception.
- Whole-system current view: Project task/round state, acceptance and review state, capacity and active project material.
- Current-control decision scope: Continue or rework commitments, accept eligible deliveries, or pause the project when the owner intervenes.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Project Router | A tracked result arrives or a task needs a revised next round | The Router's acceptance or rework decision changes ledger state and the next eligible round. | [service/tools.ts](https://github.com/XaineChaeson/tycho/blob/ff9794547bfdd46d94dd1f36bced67ce311433dc/service/tools.ts#L933-L1078) |
| Parent (`P`) | Host/project owner | Active project needs to pause or a result needs direct acceptance intervention | The console returns a change to the ledger, which controls dispatch and current disposition. | [service/http.ts](https://github.com/XaineChaeson/tycho/blob/ff9794547bfdd46d94dd1f36bced67ce311433dc/service/http.ts#L1824-L1845), [service/http.ts](https://github.com/XaineChaeson/tycho/blob/ff9794547bfdd46d94dd1f36bced67ce311433dc/service/http.ts#L2438-L2498) |

## S3* — Complementary audit

- State: A
- Function: Audit a delivered worker product through a separately dispatched review bound to the exact delivery.
- Disturbance / variety regulated: The worker's completion claim may be incorrect or refer to stale content.
- Decisive decision or feedback right: Inspect the bound product against its acceptance, report findings and judge pass or rejection.
- Decision owner: Independent reviewer agent on a distinct non-writing executor in the preferred review mode.
- Supporting / enforcement mechanisms: Product binding, writer exclusion, read-only review brief, revision checks and acceptance gate.
- Closure path: Reviewer verdict is recorded separately. An effective pass is tied to the exact product and allows the current acceptance path to proceed.
- Boundary reachability: The project tool can request a bound review and the standard dispatcher supplies independent placement and source material.
- Why this is / is not agent-owned: Audit judgment is made by the reviewer model. Ledger and dispatcher enforce binding and currentness.
- Evidence: [service/tools.ts](https://github.com/XaineChaeson/tycho/blob/ff9794547bfdd46d94dd1f36bced67ce311433dc/service/tools.ts#L605-L702), [service/dispatcher.ts](https://github.com/XaineChaeson/tycho/blob/ff9794547bfdd46d94dd1f36bced67ce311433dc/service/dispatcher.ts#L532-L540), [service/dispatcher.ts](https://github.com/XaineChaeson/tycho/blob/ff9794547bfdd46d94dd1f36bced67ce311433dc/service/dispatcher.ts#L814-L848), [runner/snapshot.ts](https://github.com/XaineChaeson/tycho/blob/ff9794547bfdd46d94dd1f36bced67ce311433dc/runner/snapshot.ts#L571-L635), [service/ledger.ts](https://github.com/XaineChaeson/tycho/blob/ff9794547bfdd46d94dd1f36bced67ce311433dc/service/ledger.ts#L1702-L1808).
- Basis: structural
- Confidence: high
- Caveats: The claim uses the separate non-writer mode. Same-executor fallback and owner waiver are separate alternatives.
- Claim being audited: The worker's finished deliverable meets its acceptance conditions at the identified revision.
- Ordinary reporting path: Worker round receipt and declared artifacts settle the task.
- Complementary access path: Read-only review receives the bound artifacts or exact code commit and inspects the product in its own round.
- Independence boundary: The preferred path chooses a non-writer executor and opens a separate review task with its own brief.
- Who acts on findings: The ledger evaluates current review applicability and the Router/owner uses the resulting acceptance or rework state.

## S4 — Outside-and-then intelligence

- State: A(P)
- Function: Adapt reusable operating knowledge and skills from observed project or tool-environment changes for future runs.
- Disturbance / variety regulated: Recurring environment behavior or changed capability can make previously effective practices obsolete.
- Decisive decision or feedback right: Select and authorize a scoped future-use skill or knowledge change, within agent or owner authority.
- Decision owner: Model proposer and gate agent for delegated changes. Host owner for changes held for owner approval.
- Supporting / enforcement mechanisms: Evidence and scope records, distinct gate task, digest binding, versioned registry and dispatch-time applicability.
- Closure path: A scoped verdict publishes an eligible revision or routes a reserved change to the owner. Approved revisions become applicable to later Router and worker rounds.
- Boundary reachability: The standard project tools expose proposal and the Host supplies gating, owner decisions and revision injection.
- Why this is / is not agent-owned: Agents judge publishable prospective changes in the delegated branch. The owner's separate verdict governs reserved changes.
- Evidence: [service/tools.ts](https://github.com/XaineChaeson/tycho/blob/ff9794547bfdd46d94dd1f36bced67ce311433dc/service/tools.ts#L1228-L1244), [service/knowledge.ts](https://github.com/XaineChaeson/tycho/blob/ff9794547bfdd46d94dd1f36bced67ce311433dc/service/knowledge.ts#L1268-L1313), [service/knowledge.ts](https://github.com/XaineChaeson/tycho/blob/ff9794547bfdd46d94dd1f36bced67ce311433dc/service/knowledge.ts#L1399-L1424), [service/dispatcher.ts](https://github.com/XaineChaeson/tycho/blob/ff9794547bfdd46d94dd1f36bced67ce311433dc/service/dispatcher.ts#L239-L257), [docs/design/knowledge-and-skills.md](https://github.com/XaineChaeson/tycho/blob/ff9794547bfdd46d94dd1f36bced67ce311433dc/docs/design/knowledge-and-skills.md#L378-L384).
- Basis: structural
- Confidence: medium
- Caveats: The claim covers governed reusable capability revisions. A routine memory write or a particular software release does not establish this mode.
- External distinction: Project tools, operating environment and evidence of which procedures work under changing external conditions.
- Future / prospective distinction: Proposals state where findings generalize and when later tasks should load the revised capability.
- Adaptation option generated: Scoped publication, revision or retirement of reusable knowledge and skills.
- Path back into current capability / S3: The gate or owner publishes the revision into the registry; later dispatch and Router material select applicable revisions.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Proposal and gate agents | A scoped capability change is supported for later work | A passing model verdict publishes the eligible change and later task material consumes it. | [service/tools.ts](https://github.com/XaineChaeson/tycho/blob/ff9794547bfdd46d94dd1f36bced67ce311433dc/service/tools.ts#L1228-L1244), [service/knowledge.ts](https://github.com/XaineChaeson/tycho/blob/ff9794547bfdd46d94dd1f36bced67ce311433dc/service/knowledge.ts#L1268-L1313), [service/dispatcher.ts](https://github.com/XaineChaeson/tycho/blob/ff9794547bfdd46d94dd1f36bced67ce311433dc/service/dispatcher.ts#L239-L257) |
| Parent (`P`) | Host owner | A broader or owner-governed change is returned for decision | The owner approves or rejects the bound proposal. An approved revision is published for later operations. | [service/knowledge.ts](https://github.com/XaineChaeson/tycho/blob/ff9794547bfdd46d94dd1f36bced67ce311433dc/service/knowledge.ts#L1272-L1280), [service/knowledge.ts](https://github.com/XaineChaeson/tycho/blob/ff9794547bfdd46d94dd1f36bced67ce311433dc/service/knowledge.ts#L1399-L1424) |

## S5 — Policy and identity

- State: P
- Function: Determine standing role authority and review policy for project operations.
- Disturbance / variety regulated: A role's ordinary permissions or required review may no longer express the host owner's standing policy.
- Decisive decision or feedback right: Decide which role authority and review requirement persists across tasks.
- Decision owner: Authenticated host owner.
- Supporting / enforcement mechanisms: Role validation, versioned ledger updates and task/round role resolution.
- Closure path: The owner's role definition is stored and resolved by later dispatch and acceptance, returning the authoritative rule into operating permissions.
- Boundary reachability: The owner console's role path and ledger are packaged with the same Host and govern its default task processing.
- Why this is / is not agent-owned: The owner retains the standing policy choice. Task agents are limited by resolved role permissions and review requirements.
- Evidence: [service/roles.ts](https://github.com/XaineChaeson/tycho/blob/ff9794547bfdd46d94dd1f36bced67ce311433dc/service/roles.ts#L1-L58), [service/http.ts](https://github.com/XaineChaeson/tycho/blob/ff9794547bfdd46d94dd1f36bced67ce311433dc/service/http.ts#L3731-L3748), [service/http.ts](https://github.com/XaineChaeson/tycho/blob/ff9794547bfdd46d94dd1f36bced67ce311433dc/service/http.ts#L4519-L4526), [service/ledger.ts](https://github.com/XaineChaeson/tycho/blob/ff9794547bfdd46d94dd1f36bced67ce311433dc/service/ledger.ts#L6778-L6814), [service/dispatcher.ts](https://github.com/XaineChaeson/tycho/blob/ff9794547bfdd46d94dd1f36bced67ce311433dc/service/dispatcher.ts#L239-L259).
- Basis: structural
- Confidence: medium
- Caveats: This covers standing role and acceptance policy, a different decision from approving a single delivery.
- Identity / ultimate-policy issue: Who is entitled to set a role's standing action authority and whether its deliverables require independent review.
- Ultimate authority in each claimed mode: Authenticated host owner acting through the first-party owner console.
- Return-to-operation path: Host records role changes and resolves the current role into subsequent dispatch and review gates.

## Distributed OSS parent arrangement

Host ownership is bounded to the installation, including reserved standing role policy and operator decisions. External executor vendors and Tycho contributors do not supply this runtime authority.

## Self-hosted and non-human modes

The source supports autonomous project Router action, owner-supervised project intervention, preferred independent reviewer placement and both delegated and owner-governed capability revision.

## Recursion

The project team coordinates separate worker tasks. Fleet topology and child task nesting do not establish a further viable recursion.

## Variety and escalation

Bound delivery revisions, independent readback, owner intervention and governed reusable capability changes address worker outages, delivery mismatch, stale review and changed procedures.

## Evidence gaps

Static review of first-party code and tests at the pinned source. No hosted accounts, network dispatch, provider sessions, review executions or upgrade rehearsal were run.
