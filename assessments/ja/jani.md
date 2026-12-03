---
harness_id: jani
project_name: Jani
repository: https://github.com/ifinsta/jani
review_ref: 65da0617af140b98f6b330e207d0742ee4675f90
reviewed_at: 2026-12-03
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: —
autonomy_s3: P
autonomy_s3_star: C
autonomy_s4: —
autonomy_s5: —
---

# Jani

## Review boundary

- System in focus: One local Jani installation with its coding sessions, durable worker queue and optional governed MCP mode.
- Purpose and identity: Perform model-directed work under explicit operator authority and independently checkable evidence.
- Relevant environment: User, Git worktrees, model providers, tools and optional signed MCP sources.
- Standard-distribution boundary: Shipped Rust agent, broker, local work queue, evidence and certificate paths, Mirror and Lab.
- Credited operating / distribution surfaces: Interactive and unattended agent, operator work commands and restricted manager-signed MCP assignment certification.
- Adjacent first-party surfaces excluded from ownership: External collaboration/coordination, prototype hosting, synthetic corpus, CI and project development governance.
- First-party operating / deployment modes considered: Local interactive/run/deliver, unattended worker and optional signed restricted enterprise MCP work.
- Recursion level: Local installation and its operational tasks, not employer or project-maintainer organization.
- Reviewed revision: 65da0617af140b98f6b330e207d0742ee4675f90
- Observation date: 2026-12-03
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Rust model/tool loop uses a broker and frozen authority; local worker claims durable tasks with leases and runs delivery in a worktree. Host acceptance checks can reopen work. A separately keyed MCP verifier can certify a frozen completion candidate. Mirror and Lab analyze recorded evidence without rewriting the runtime. [backend/server/src/agent.rs L1125-L1170](https://github.com/ifinsta/jani/blob/65da0617af140b98f6b330e207d0742ee4675f90/backend/server/src/agent.rs#L1125-L1170); [docs/WORK.md L28-L60](https://github.com/ifinsta/jani/blob/65da0617af140b98f6b330e207d0742ee4675f90/docs/WORK.md#L28-L60); [docs/integrations/MCP_SERVER_GUIDE.md L117-L127](https://github.com/ifinsta/jani/blob/65da0617af140b98f6b330e207d0742ee4675f90/docs/integrations/MCP_SERVER_GUIDE.md#L117-L127); [docs/LAB.md L1-L23](https://github.com/ifinsta/jani/blob/65da0617af140b98f6b330e207d0742ee4675f90/docs/LAB.md#L1-L23).

## Operational model

Model-directed sessions and workers produce work under scoped permissions. The operator owns queue commitments; deterministic broker, leases and acceptance enforce authority and state transitions. Optional independent completion certification is a distinct actor path, not autonomous reviewer ownership.

## S1 — Operations

- State: A
- Function: Perform coding and restricted tool-based tasks.
- Disturbance / variety regulated: Changing workspace, task and tool outcomes.
- Decisive decision or feedback right: Choose tools and next actions, generate answer or request clarification.
- Decision owner: Operating model.
- Supporting / enforcement mechanisms: Broker, scoped authority, step and token bounds, durable checkpoint.
- Closure path: Model-selected tool calls execute within broker authority; actual results enter subsequent model messages.
- Boundary reachability: Native agent loop is used by local run and unattended delivery workers.
- Why this is / is not agent-owned: Model chooses work within authorized bounds; tool enforcement is not its decision owner.
- Evidence: [backend/server/src/agent.rs L1125-L1170](https://github.com/ifinsta/jani/blob/65da0617af140b98f6b330e207d0742ee4675f90/backend/server/src/agent.rs#L1125-L1170); [backend/server/src/agent.rs L1350-L1410](https://github.com/ifinsta/jani/blob/65da0617af140b98f6b330e207d0742ee4675f90/backend/server/src/agent.rs#L1350-L1410); [backend/server/src/agent.rs L1495-L1524](https://github.com/ifinsta/jani/blob/65da0617af140b98f6b330e207d0742ee4675f90/backend/server/src/agent.rs#L1495-L1524); [docs/WORK.md L28-L40](https://github.com/ifinsta/jani/blob/65da0617af140b98f6b330e207d0742ee4675f90/docs/WORK.md#L28-L40).
- Basis: structural
- Confidence: Medium
- Caveats: Frozen source inspection; no live provider run.

## S2 — Coordination

- State: —
- Function: No qualifying inter-S1 coordination judgment established.
- Disturbance / variety regulated: Multiple workers contending for the same task and possible worktree overlaps.
- Decisive decision or feedback right: None established for inter-worker conflict resolution.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Task leases, fencing, separate worktrees and local locks.
- Closure path: A worker skips a locked task or loses its claim; the queue prevents duplicate execution, but does not supply cross-task coordination feedback to distinct operating models.
- Why this is / is not agent-owned: Claim arbitration and isolation are deterministic execution controls; README explicitly places collaboration outside the binary.
- Evidence: [README.md L59-L73](https://github.com/ifinsta/jani/blob/65da0617af140b98f6b330e207d0742ee4675f90/README.md#L59-L73); [docs/WORK.md L50-L60](https://github.com/ifinsta/jani/blob/65da0617af140b98f6b330e207d0742ee4675f90/docs/WORK.md#L50-L60); [backend/server/src/work.rs L339-L418](https://github.com/ifinsta/jani/blob/65da0617af140b98f6b330e207d0742ee4675f90/backend/server/src/work.rs#L339-L418).
- Basis: structural
- Confidence: Medium
- Caveats: Frozen source inspection; no live provider run.

### Absence scope

- Surfaces inspected: Local queue, worker claims, worktree isolation, external collaboration boundary and MCP batch graph.
- Plausible first-party paths checked: Duplicate-claim fencing, local task isolation, model tool-call dependency graph and external coordination.
- Why no material first-party path remains: No native path shown for distinct operating agents to decide and return a correction to conflicting work on different commitments.

## S3 — Inside-and-now control

- State: P
- Function: Regulate current commitments of the local work queue.
- Disturbance / variety regulated: Blocked, failed, uncertain and no-longer-needed work.
- Decisive decision or feedback right: Operator decides queue additions, answers, cancellation and authorized retry after observing task state.
- Decision owner: Installation operator.
- Supporting / enforcement mechanisms: Queue list/show, status and claim tokens, heartbeat and persisted records.
- Closure path: Owner reads whole queue and decides; answer/retry changes task back to queued, cancellation clears claim and worker stops at safe point.
- Boundary reachability: Shipped work command and unattended worker operate on same local task store.
- Whole-system current view: Work list exposes task portfolio and show supplies per-task detail; uncertain tasks require separate reconciliation.
- Current-control decision scope: Current work commitments, continuation, retry and stop, within operator-granted worker scope.
- Why this is / is not agent-owned: Workers choose operational actions, but operator controls task portfolio; no native autonomous allocator established.
- Evidence: [docs/WORK.md L28-L60](https://github.com/ifinsta/jani/blob/65da0617af140b98f6b330e207d0742ee4675f90/docs/WORK.md#L28-L60); [backend/server/src/work.rs L514-L590](https://github.com/ifinsta/jani/blob/65da0617af140b98f6b330e207d0742ee4675f90/backend/server/src/work.rs#L514-L590); [backend/server/src/work.rs L815-L870](https://github.com/ifinsta/jani/blob/65da0617af140b98f6b330e207d0742ee4675f90/backend/server/src/work.rs#L815-L870).
- Basis: structural
- Confidence: Medium
- Caveats: Frozen source inspection; no live provider run.

## S3* — Complementary audit

- State: C
- Function: Independently challenge and certify a restricted MCP task's completion claim.
- Disturbance / variety regulated: False success claims or completion evidence not matching the frozen assignment.
- Decisive decision or feedback right: Independent verifier must inspect exact evidence and sign; native certify accepts only verified exact-context certificate.
- Decision owner: Externally supplied independent verifier; not a shipped autonomous model actor.
- Supporting / enforcement mechanisms: Separate verifier keys, signed source receipts, exact checkpoint/evidence digests and atomic state transition.
- Closure path: Candidate freezes awaiting certification; certification-context reconstructs evidence; external reviewer signs; certify rechecks and changes task to completed, otherwise withheld.
- Boundary reachability: Opt-in manager-signed restricted MCP mode exposes explicit certification-context and certify commands, not generic plug-in affordance.
- Claim being audited: Specified restricted read acceptance and candidate completion.
- Ordinary reporting path: Worker's proposed answer and normal acceptance evidence.
- Complementary access path: Independent verifier receives evidence bound to frozen candidate, rechecks protected signed receipts and signs with separate root.
- Independence boundary: Worker cannot certify itself; separate key and identity label; verifier actor must be composed externally.
- Who acts on findings: Certification gate updates durable task status or leaves candidate uncompleted; operator/verifier supplies judgment.
- Why this is / is not agent-owned: C credits the specific native independent audit acceptance path, not automatic verifier ownership. Ordinary host acceptance and Mirror alone are not credited.
- Evidence: [docs/integrations/MCP_SERVER_GUIDE.md L117-L127](https://github.com/ifinsta/jani/blob/65da0617af140b98f6b330e207d0742ee4675f90/docs/integrations/MCP_SERVER_GUIDE.md#L117-L127); [backend/server/src/mcp_certification.rs L9-L75](https://github.com/ifinsta/jani/blob/65da0617af140b98f6b330e207d0742ee4675f90/backend/server/src/mcp_certification.rs#L9-L75); [backend/store/src/tasks.rs L622-L665](https://github.com/ifinsta/jani/blob/65da0617af140b98f6b330e207d0742ee4675f90/backend/store/src/tasks.rs#L622-L665).
- Basis: structural
- Confidence: Medium
- Caveats: Frozen source inspection; no live provider run.

## S4 — Outside-and-then intelligence

- State: —
- Function: No complete first-party external-and-prospective adaptation loop established.
- Disturbance / variety regulated: Operational friction, possible improvements and durable project knowledge.
- Decisive decision or feedback right: None established for prospective organizational capability adoption.
- Decision owner: None established for S4; operator controls separate implementation.
- Supporting / enforcement mechanisms: Mirror findings, Lab hypotheses and independent paired-trial evaluation; advisory project memory.
- Closure path: Lab returns review_candidate or not_proven but never applies a candidate; memory saves bounded advisory facts, not a native prospective adaptation selection loop.
- Why this is / is not agent-owned: Advisory facts and experiment output can inform later work; no first-party capability-promotion or decision return from Lab into operational runtime.
- Evidence: [docs/LAB.md L1-L23](https://github.com/ifinsta/jani/blob/65da0617af140b98f6b330e207d0742ee4675f90/docs/LAB.md#L1-L23); [backend/server/src/lab.rs L268-L285](https://github.com/ifinsta/jani/blob/65da0617af140b98f6b330e207d0742ee4675f90/backend/server/src/lab.rs#L268-L285); [backend/server/src/agent.rs L540-L579](https://github.com/ifinsta/jani/blob/65da0617af140b98f6b330e207d0742ee4675f90/backend/server/src/agent.rs#L540-L579); [backend/server/src/memory.rs L145-L165](https://github.com/ifinsta/jani/blob/65da0617af140b98f6b330e207d0742ee4675f90/backend/server/src/memory.rs#L145-L165).
- Basis: structural
- Confidence: Medium
- Caveats: Frozen source inspection; no live provider run.

### Absence scope

- Surfaces inspected: Mirror, Lab, project memory, skill loading and update path.
- Plausible first-party paths checked: Evidence-bound hypotheses and trials, durable notes, optional external candidate implementation.
- Why no material first-party path remains: Lab explicitly cannot approve/deploy; memory provides advisory facts without a function-specific prospective adaptation judgment/return. Separate human implementation is outside boundary.

## S5 — Policy and identity

- State: —
- Function: No distinct runtime ultimate-policy reconciliation loop established.
- Disturbance / variety regulated: Scope, trust, permissions, policy and exceptional actions.
- Decisive decision or feedback right: None established for identity-level reconciliation.
- Decision owner: Operator and signed external authority provide constraints.
- Supporting / enforcement mechanisms: Broker, signed policy, assignment, approval and permission modes.
- Closure path: Policy and assignment bound current operations; operator can switch permitted modes, but no evidenced identity-level issue adjudication returning a new ultimate policy.
- Why this is / is not agent-owned: Policy evaluation, signed authority and exact action approvals enforce constraints rather than establish S5 ownership.
- Evidence: [backend/server/src/agent.rs L540-L579](https://github.com/ifinsta/jani/blob/65da0617af140b98f6b330e207d0742ee4675f90/backend/server/src/agent.rs#L540-L579); [docs/integrations/MCP_SERVER_GUIDE.md L101-L115](https://github.com/ifinsta/jani/blob/65da0617af140b98f6b330e207d0742ee4675f90/docs/integrations/MCP_SERVER_GUIDE.md#L101-L115); [docs/WEB_WORKSPACE.md L58-L74](https://github.com/ifinsta/jani/blob/65da0617af140b98f6b330e207d0742ee4675f90/docs/WEB_WORKSPACE.md#L58-L74).
- Basis: structural
- Confidence: Medium
- Caveats: Frozen source inspection; no live provider run.

### Absence scope

- Surfaces inspected: Signed policy and assignment, broker, mode switches, work contract and Lab.
- Plausible first-party paths checked: Authority revocation, operator permission change, adaptation proposals.
- Why no material first-party path remains: These are scoped task controls, externally provisioned policy or advisory proposals; no identity conflict and returned ultimate policy decision loop at installation recursion.

## Distributed OSS parent arrangement

The local operator or signed manager owns authority. Project development and external workflow coordination are not assessed.

## Self-hosted and non-human modes

Local CLI and queued workers operate under frozen authority. The opt-in restricted MCP mode requires independent verifier composition for certification.

## Recursion

Multiple local workers claim separate tasks; no nested viable organization is established.

## Variety and escalation

Broker denies or requests authorization, workers quarantine uncertain effects, and task questions return to the operator. Independent certification prevents self-certification of the restricted candidate.

## Evidence gaps

Static evidence only; no live provider or independently reproduced semantic review. Lab remains advisory, and independent certification is limited to the specified signed read acceptance.
