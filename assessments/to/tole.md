---
harness_id: tole
project_name: tole
repository: https://github.com/codecoradev/tole
review_ref: 00c0196e34523126fadf4701c833f95de1cb4cc0
reviewed_at: 2026-12-03
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: A
autonomy_s3: A
autonomy_s3_star: A
autonomy_s4: P
autonomy_s5: —
---

# tole

## Review boundary

- System in focus: One root goal/mission and its delegated agents in a local tole installation.
- Purpose and identity: Durable conversational and autonomous mission work under bounded delegated authority.
- Relevant environment: User, workspace, providers, external services and persistent skills.
- Standard-distribution boundary: Shipped CLI/core mission, delegation, approval and skill paths, optional serve face.
- Credited operating / distribution surfaces: Mission, child agents, sibling notices, typed handoff, delegation ledger and owner-approved skill lifecycle.
- Adjacent first-party surfaces excluded from ownership: Development evals, planned desktop surfaces, external cora and uteke services not credited as owners.
- First-party operating / deployment modes considered: Root mission, delegated execute/consult children, owner-approved learning, optional chain approvals and serve.
- Recursion level: Root goal team, with local installation as parent; no project-maintainer governance credited.
- Reviewed revision: 00c0196e34523126fadf4701c833f95de1cb4cc0
- Observation date: 2026-12-03
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

A durable model/tool state machine backs chat, mission, ACP and serve. Mission turns use budgets, optional verification and task state; delegation creates budgeted child missions and records leases, reports and charges. The owner may promote reusable skill drafts. [crates/tole-core/src/turn/mod.rs L610-L655](https://github.com/codecoradev/tole/blob/00c0196e34523126fadf4701c833f95de1cb4cc0/crates/tole-core/src/turn/mod.rs#L610-L655); [crates/tole-cli/src/delegation/delegate.rs L1-L39](https://github.com/codecoradev/tole/blob/00c0196e34523126fadf4701c833f95de1cb4cc0/crates/tole-cli/src/delegation/delegate.rs#L1-L39); [crates/tole-cli/src/skill/drafts.rs L275-L345](https://github.com/codecoradev/tole/blob/00c0196e34523126fadf4701c833f95de1cb4cc0/crates/tole-cli/src/skill/drafts.rs#L275-L345).

## Operational model

Model-directed root and child tasks produce actual work and reports. The root chooses child roles, commitments and budget allocations; native lease checks and sibling notices constrain conflicts. An optional verify child inspects another agent's artifacts. Future work can use owner-approved model-proposed skills.

## S1 — Operations

- State: A
- Function: Execute goal and delegated workspace tasks.
- Disturbance / variety regulated: Changing task state, evidence and tool outcomes.
- Decisive decision or feedback right: Choose tools, task actions and completion.
- Decision owner: Operating model in root or child mission.
- Supporting / enforcement mechanisms: Durable state machine, risk gate, tool registry and bounds.
- Closure path: Model tool calls execute and results enter subsequent turns; mission reports completion.
- Boundary reachability: CLI and delegated child missions run the shipped core turn loop.
- Why this is / is not agent-owned: Model chooses work; constraints and approvals bound actions rather than author ordinary operational decisions.
- Evidence: [crates/tole-core/src/turn/mod.rs L610-L655](https://github.com/codecoradev/tole/blob/00c0196e34523126fadf4701c833f95de1cb4cc0/crates/tole-core/src/turn/mod.rs#L610-L655); [crates/tole-core/src/turn/mod.rs L863-L1067](https://github.com/codecoradev/tole/blob/00c0196e34523126fadf4701c833f95de1cb4cc0/crates/tole-core/src/turn/mod.rs#L863-L1067); [crates/tole-cli/src/mission.rs L118-L146](https://github.com/codecoradev/tole/blob/00c0196e34523126fadf4701c833f95de1cb4cc0/crates/tole-cli/src/mission.rs#L118-L146).
- Basis: structural
- Confidence: Medium
- Caveats: Frozen source inspection; no live provider run.

## S2 — Coordination

- State: A
- Function: Attenuate incompatible sibling work and stale shared-file knowledge.
- Disturbance / variety regulated: Write-lease contention and another child changing a previously read or written file.
- Decisive decision or feedback right: Choose wait, alternative consult work or re-read/revise affected work.
- Decision owner: Delegating model and affected child model.
- Supporting / enforcement mechanisms: Canonical write leases, shared touch log, notice queue, safe-point delivery.
- Closure path: Lease error names holder and alternatives; sibling change notice enters next model call; model may choose a new allocation or re-read before proceeding.
- Boundary reachability: Delegate and child file-tool wrappers/watcher are shipped; notices apply to tracked depth-1 siblings.
- Distinct S1 units: Separate delegated operating missions.
- Inter-S1 disturbance: Overlapping write scopes and stale observations of sibling-modified paths.
- Attenuating coordination relation: Conflict-specific lease feedback and sibling path-change notice.
- Feedback into subsequent S1 behaviour: Model sees refusal/notice before further action and may choose nonconflicting work or refresh.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The feedback identifies a particular cross-child interference, not merely a generic mailbox.
- Why this is / is not agent-owned: Runtime detects/refuses conflict; model decides how to change subsequent work. Notices can be ignored; no claim of guaranteed conflict elimination.
- Evidence: [crates/tole-cli/src/delegation/delegate.rs L489-L530](https://github.com/codecoradev/tole/blob/00c0196e34523126fadf4701c833f95de1cb4cc0/crates/tole-cli/src/delegation/delegate.rs#L489-L530); [crates/tole-core/src/children/sibling_watch.rs L1-L18](https://github.com/codecoradev/tole/blob/00c0196e34523126fadf4701c833f95de1cb4cc0/crates/tole-core/src/children/sibling_watch.rs#L1-L18); [crates/tole-cli/src/sibling.rs L1-L87](https://github.com/codecoradev/tole/blob/00c0196e34523126fadf4701c833f95de1cb4cc0/crates/tole-cli/src/sibling.rs#L1-L87); [crates/tole-core/src/turn/mod.rs L623-L630](https://github.com/codecoradev/tole/blob/00c0196e34523126fadf4701c833f95de1cb4cc0/crates/tole-core/src/turn/mod.rs#L623-L630).
- Basis: structural
- Confidence: Medium
- Caveats: Frozen source inspection; no live provider run.

## S3 — Inside-and-now control

- State: A
- Function: Regulate commitments and finite goal resources across delegated missions.
- Disturbance / variety regulated: Competing child tasks, resource pressure, incomplete reports and authority exceptions.
- Decisive decision or feedback right: Root model chooses task, mode, budget carve and subsequent work after poll; granted chain mode can decide pending child actions.
- Decision owner: Root delegating model within its goal envelope.
- Supporting / enforcement mechanisms: Ledger limits, machine guard, FIFO queue, usage charges, grant intersections.
- Closure path: Delegation and poll expose budget, queue, status, usage and report; model can alter later commitments and child allocations.
- Boundary reachability: Native delegate/delegate_poll in root mission; chain mode optional and explicitly granted.
- Whole-system current view: Root knows its own goal and direct allocations; poll returns child settlement and goal queue; subtree budgets are charged to the parent's carve.
- Current-control decision scope: Goal-level resource and commitment allocation, not machine-wide policy.
- Why this is / is not agent-owned: The model selects discretionary allocations within limits. Owner audit and individual approval are not separately credited as whole-goal parent control.
- Evidence: [crates/tole-cli/src/delegation/delegate.rs L489-L575](https://github.com/codecoradev/tole/blob/00c0196e34523126fadf4701c833f95de1cb4cc0/crates/tole-cli/src/delegation/delegate.rs#L489-L575); [crates/tole-cli/src/delegation/delegate.rs L950-L1017](https://github.com/codecoradev/tole/blob/00c0196e34523126fadf4701c833f95de1cb4cc0/crates/tole-cli/src/delegation/delegate.rs#L950-L1017); [docs/approving-delegated-work.md L90-L115](https://github.com/codecoradev/tole/blob/00c0196e34523126fadf4701c833f95de1cb4cc0/docs/approving-delegated-work.md#L90-L115).
- Basis: structural
- Confidence: Medium
- Caveats: Frozen source inspection; no live provider run.

## S3* — Complementary audit

- State: A
- Function: Challenge another child or root's work through a separate verification mission inspecting artifacts.
- Disturbance / variety regulated: False or incomplete completion and defects missed by implementation.
- Decisive decision or feedback right: Select and judge actual evidence in the verify child; parent decides corrective work after its returned findings.
- Decision owner: Separate verify-role model and root model for response.
- Supporting / enforcement mechanisms: Fresh child mission, typed artifact references and handoff, poll result, repair prompt.
- Closure path: Parent invokes verify on work; separate model checks referenced files and reports; parent receives handoff and may delegate fix.
- Boundary reachability: Delegate exposes verify role and consumes; launch forwards role into child mission; poll attaches handoff.
- Claim being audited: Correctness of another agent's work.
- Ordinary reporting path: Implementer completion report and its own verification.
- Complementary access path: Verify child directly checks referenced workspace artifacts under its own mission context.
- Independence boundary: Separate OS process/mission with verify brief to not change work; not an absolute sandbox guarantee.
- Who acts on findings: Root model receives typed findings and chooses corrective work.
- Why this is / is not agent-owned: Distinct model actor judges evidence; fixed gate alone is not credited. Advisor sees recent transcript only and is not the credited audit path.
- Evidence: [crates/tole-cli/src/delegation/delegate.rs L1278-L1297](https://github.com/codecoradev/tole/blob/00c0196e34523126fadf4701c833f95de1cb4cc0/crates/tole-cli/src/delegation/delegate.rs#L1278-L1297); [crates/tole-core/src/children/handoff.rs L282-L305](https://github.com/codecoradev/tole/blob/00c0196e34523126fadf4701c833f95de1cb4cc0/crates/tole-core/src/children/handoff.rs#L282-L305); [crates/tole-core/src/children/agents.rs L1155-L1215](https://github.com/codecoradev/tole/blob/00c0196e34523126fadf4701c833f95de1cb4cc0/crates/tole-core/src/children/agents.rs#L1155-L1215); [crates/tole-cli/src/delegation/delegate.rs L950-L990](https://github.com/codecoradev/tole/blob/00c0196e34523126fadf4701c833f95de1cb4cc0/crates/tole-cli/src/delegation/delegate.rs#L950-L990).
- Basis: structural
- Confidence: Medium
- Caveats: Frozen source inspection; no live provider run.

## S4 — Outside-and-then intelligence

- State: P
- Function: Adapt future mission capabilities by retaining reusable procedures learned from external tasks and owner correction.
- Disturbance / variety regulated: New external workflows, failed paths, changing task requirements.
- Decisive decision or feedback right: Owner chooses whether the model's drafted future procedure enters the active library.
- Decision owner: Installation owner; model proposes.
- Supporting / enforcement mechanisms: Draft trigger and provenance, content hash, approval ledger and skill loader.
- Closure path: Model proposes a skill after correction, dead end or repeated workflow; owner promotes exact bytes; approved skills become loadable for later missions.
- Boundary reachability: Native skill_propose, owner draft promotion and load_skill paths.
- External distinction: Owner correction or working path discovered in external task environment.
- Future / prospective distinction: Draft is explicitly a reusable procedure, not an incident log.
- Adaptation option generated: New or improved SKILL.md.
- Path back into current capability / S3: Promotion makes approved procedure available to later operating missions; curator usage can inform owner disposition.
- Why this is / is not agent-owned: Draft is never loadable until owner promotion; agent does not own decisive adoption.
- Evidence: [crates/tole-cli/src/skill/propose.rs L134-L169](https://github.com/codecoradev/tole/blob/00c0196e34523126fadf4701c833f95de1cb4cc0/crates/tole-cli/src/skill/propose.rs#L134-L169); [crates/tole-cli/src/skill/drafts.rs L225-L250](https://github.com/codecoradev/tole/blob/00c0196e34523126fadf4701c833f95de1cb4cc0/crates/tole-cli/src/skill/drafts.rs#L225-L250); [crates/tole-cli/src/skill/drafts.rs L275-L345](https://github.com/codecoradev/tole/blob/00c0196e34523126fadf4701c833f95de1cb4cc0/crates/tole-cli/src/skill/drafts.rs#L275-L345); [README.md L585-L597](https://github.com/codecoradev/tole/blob/00c0196e34523126fadf4701c833f95de1cb4cc0/README.md#L585-L597).
- Basis: structural
- Confidence: Medium
- Caveats: Frozen source inspection; no live provider run.

## S5 — Policy and identity

- State: —
- Function: No distinct runtime ultimate-policy reconciliation loop established.
- Disturbance / variety regulated: Trust, secrets, skill and plugin authority boundaries.
- Decisive decision or feedback right: None established for goal identity/ultimate policy beyond fixed owner-defined envelope.
- Decision owner: Owner/developer supplies constraints.
- Supporting / enforcement mechanisms: Owner-only commands, exact-call approvals, allowlists and approval ledgers.
- Closure path: Approval or denial returns to a particular action; policy configuration constrains subsequent use.
- Why this is / is not agent-owned: Reserved authority and exact-call escalation do not by themselves establish identity-level adjudication; no native goal-identity decision return found.
- Evidence: [docs/approving-delegated-work.md L31-L83](https://github.com/codecoradev/tole/blob/00c0196e34523126fadf4701c833f95de1cb4cc0/docs/approving-delegated-work.md#L31-L83); [docs/approving-delegated-work.md L90-L115](https://github.com/codecoradev/tole/blob/00c0196e34523126fadf4701c833f95de1cb4cc0/docs/approving-delegated-work.md#L90-L115); [crates/tole-cli/src/delegation/delegate.rs L1-L39](https://github.com/codecoradev/tole/blob/00c0196e34523126fadf4701c833f95de1cb4cc0/crates/tole-cli/src/delegation/delegate.rs#L1-L39).
- Basis: structural
- Confidence: Medium
- Caveats: Frozen source inspection; no live provider run.

### Absence scope

- Surfaces inspected: Mission prompt, delegation authorization chain, owner-only configuration, plugin and skill approvals.
- Plausible first-party paths checked: Escalation of exceptional writes, goal identity, plugin trust and skill promotion.
- Why no material first-party path remains: Paths resolve scoped tool authorization, current resource control or skill adoption; no distinct identity/ultimate-policy issue reconciliation at the declared goal recursion.

## Distributed OSS parent arrangement

The local owner governs the installation. Repository maintainers and development workflows are excluded.

## Self-hosted and non-human modes

Local root and children can execute under preapproved bounds; owner-gated skill adoption is separate. Chain approval requires explicit grant.

## Recursion

Nested missions have distinct task scopes and budgets; independent complete viability of each child is not asserted.

## Variety and escalation

Lease conflict feedback, sibling notices, budget enforcement, report settlement and opt-in approval escalation. Advisory verdicts do not independently control the mission.

## Evidence gaps

Static source review only. No live execution, independent replication, or claim about planned desktop/daemon modes. S3 judgment is bounded to the root goal tree and not installation-wide resource allocation.
