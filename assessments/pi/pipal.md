---
harness_id: pipal
project_name: Pipal
repository: https://github.com/PipalAI/pipal
review_ref: 0b059150f51c9b269fbe74ae41b64f5fa930f2c7
reviewed_at: 2026-12-20
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: A
autonomy_s3: P
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---

# Pipal

## Review boundary

- System in focus: Pipal single-user self-hosted chat workspace and its first-party runtime, server, web client and shipped tools.
- Purpose and identity: Durable model/tool conversations, user-directed coding and research, delegated work and routines.
- Relevant environment: User, configured provider endpoints, local or configured project workspace, operating host.
- Standard-distribution boundary: Repository-delivered Pipal code and explicit adapter wiring; Pi Durable and Pi AI are dependencies, not independent credited organizational layers.
- Credited operating / distribution surfaces: Host start, core admission and model/tool runtime, default delegation and routines, opt-in project and diagnostic tools, browser/API.
- Adjacent first-party surfaces excluded from ownership: No ownership of provider intelligence, arbitrary external MCP servers or user-authored extensions; user administration is external to agent authority.
- First-party operating / deployment modes considered: Single long-lived host with ordinary chat, delegated conversations and scheduled routines; optional workspace tools with manual approval or authorized scope.
- Recursion level: One Pipal workspace, root chat and independently executing child tasks; children cannot recursively delegate.
- Reviewed revision: 0b059150f51c9b269fbe74ae41b64f5fa930f2c7
- Observation date: 2026-12-20
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Hono server assembles createRuntime, loads instructions and enabled host tools; core provides durable admission, deadlines, model selection, delegation and routines, delegating transcript execution and recovery to Pi Durable. Svelte client projects snapshots. SQLite owns durable work and separately locks the host directory. The default delegation extension creates owned child conversations with independent deadlines and task receipts; optional project tool backend serializes shared volume access. [docs/architecture.md](https://github.com/PipalAI/pipal/blob/0b059150f51c9b269fbe74ae41b64f5fa930f2c7/docs/architecture.md); [docs/adr-runtime.md](https://github.com/PipalAI/pipal/blob/0b059150f51c9b269fbe74ae41b64f5fa930f2c7/docs/adr-runtime.md); [packages/server/src/main.ts](https://github.com/PipalAI/pipal/blob/0b059150f51c9b269fbe74ae41b64f5fa930f2c7/packages/server/src/main.ts); [packages/core/src/index.ts](https://github.com/PipalAI/pipal/blob/0b059150f51c9b269fbe74ae41b64f5fa930f2c7/packages/core/src/index.ts); [packages/core/src/workers.ts](https://github.com/PipalAI/pipal/blob/0b059150f51c9b269fbe74ae41b64f5fa930f2c7/packages/core/src/workers.ts); [packages/server/src/project-shell.ts](https://github.com/PipalAI/pipal/blob/0b059150f51c9b269fbe74ae41b64f5fa930f2c7/packages/server/src/project-shell.ts)

## Operational model

A root conversation admits a user submission and the configured model drives subsequent tool calls. The runtime can select model settings, install model-callable delegation/routine tools, grant workspace tools under operator-selected conditions, and surface intermediate results. Child assignments survive parent response interruption, and follow-up/cancellation use durable identities. A provider and any workspace permissions remain prerequisites; the model does not own host configuration.

## S1 — Operations

- State: A
- Function: Operational delivery of user-directed chat, research, coding/tool actions and delegated assignments.
- Disturbance / variety regulated: Unstructured goals, tool results, incomplete intermediate work and task failures.
- Decisive decision or feedback right: The model selects subsequent operational actions and calls shipped tools, including delegate, continue_delegate, wait_delegate and cancel_delegate, using feedback from recorded task outcomes.
- Decision owner: Configured model acting inside Pipal runtime; user sets goal and workspace permissions.
- Supporting / enforcement mechanisms: createRuntime installs model-callable extensions; admission commits durable input; workers create independent child conversation and return completion; Pi dependency supplies generation/task execution.
- Closure path: User input -> admitted turn -> model-selected tools/children -> tool results or child status -> subsequent model turn -> response/artifact.
- Boundary reachability: Default root/child mode; project actions opt in, not assumed for base chat.
- Why this is / is not agent-owned: First-party code explicitly grants callable tools and connects durable results to the model. Human approval of workspace actions bounds authority, not every operational choice.
- Evidence: [packages/core/src/index.ts](https://github.com/PipalAI/pipal/blob/0b059150f51c9b269fbe74ae41b64f5fa930f2c7/packages/core/src/index.ts); [packages/core/src/workers.ts](https://github.com/PipalAI/pipal/blob/0b059150f51c9b269fbe74ae41b64f5fa930f2c7/packages/core/src/workers.ts); [packages/server/src/main.ts](https://github.com/PipalAI/pipal/blob/0b059150f51c9b269fbe74ae41b64f5fa930f2c7/packages/server/src/main.ts); [docs/architecture.md](https://github.com/PipalAI/pipal/blob/0b059150f51c9b269fbe74ae41b64f5fa930f2c7/docs/architecture.md)
- Basis: structural
- Confidence: high
- Caveats: Static wiring supports operational autonomy; provider availability or successful concrete runs was not tested.

## S2 — Coordination

- State: A
- Function: Coordination of concurrent independent child assignments sharing a parent workspace and limited worker slots.
- Disturbance / variety regulated: Conflicting edits in a shared workspace, redundant overlapping assignments, exhausted worker slots, pending child work.
- Decisive decision or feedback right: Parent model assigns independent bounded tasks and separate edit paths, observes live status and results, waits or cancels/reassigns as needed; runtime enforces slot occupancy and the optional project runner serializes shared volume calls.
- Decision owner: Parent model for task separation and follow-up; deterministic runtime enforces slot/queue constraints.
- Supporting / enforcement mechanisms: grants() instructs explicit separate files and integration; workers assign/describe/finish track slots, defer if busy, surface terminal state and wake waiters; project-shell queues same-volume calls in order.
- Closure path: Concurrent assignment and conflict/occupancy constraint -> parent assignment separation -> status/slot feedback and completion wake -> parent waits, cancels or continues with updated assignment; backend serializes actual calls.
- Boundary reachability: Default delegation paths; shared Docker project queue only when configured. Children cannot delegate.
- Why this is / is not agent-owned: The concrete shared-workspace interference is addressed by model-owned task partitioning with enforceable admission and feedback; not merely messaging or generic web request routing.
- Distinct S1 units: Root operational model and separately admitted child model conversations with independent prompts, own budgets and tool calls.
- Inter-S1 disturbance: Concurrent edits against same selected workspace or contention for bounded worker capacity.
- Attenuating coordination relation: Parent's separate-file assignment guidance and bounded child slots; serialized project calls when opted in.
- Feedback into subsequent S1 behaviour: Busy slot errors and status/final answers are returned to parent model, completion wakes wait_delegate and follow-up or cancellation changes work.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: Explicit collision-avoidance instruction plus shared resource admission and completion feedback regulate interference among distinct operational workers.
- Evidence: [packages/core/src/index.ts](https://github.com/PipalAI/pipal/blob/0b059150f51c9b269fbe74ae41b64f5fa930f2c7/packages/core/src/index.ts); [packages/core/src/workers.ts](https://github.com/PipalAI/pipal/blob/0b059150f51c9b269fbe74ae41b64f5fa930f2c7/packages/core/src/workers.ts); [packages/server/src/project-shell.ts](https://github.com/PipalAI/pipal/blob/0b059150f51c9b269fbe74ae41b64f5fa930f2c7/packages/server/src/project-shell.ts); [docs/architecture.md](https://github.com/PipalAI/pipal/blob/0b059150f51c9b269fbe74ae41b64f5fa930f2c7/docs/architecture.md)
- Basis: structural
- Confidence: high
- Caveats: Separate-file assignment is prompt-level guidance, not a file-level conflict lock; shared Docker operation serialization is not an edit ownership sandbox.

## S3 — Inside-and-now control

- State: P
- Function: Current-control regulation of the self-hosted workspace's root and delegated operational conversations and shared workspace resource access.
- Disturbance / variety regulated: Concurrent active commitments, waiting approvals, continuing specialist assignments, or current workspace resource access that the owner needs to withdraw across sessions.
- Decisive decision or feedback right: The authenticated single-user workspace owner inspects root conversations and their current run/delegation status, can selectively stop a root run or cancel a child assignment, and can disable a shared workspace location; the latter affects active work across roots and independent children. The owner chooses which current operation or resource capability to withdraw, rather than a fixed runtime rule choosing it.
- Decision owner: Human workspace owner as the legitimate parent of the one self-hosted operational workspace. The root model's task-management rights are restricted to its own children and do not establish agent-owned whole-workspace S3.
- Supporting / enforcement mechanisms: list() enumerates root conversations; currentSnapshot uses view.snapshot to expose running/idle/stopped status, run ID and current delegated assignments, including children when their root is idle; waitingForApproval scans sleeping decisions and maps them to roots. API stop fences intervention by current task ID; cancelDelegation fences by assignment ID. DeveloperWorkspace saves revision-checked enabled locations; workspace-locations persists selection and revokes life-time bindings; setWorkspaceSettings calls interruptLocations over inspected current tasks and aborts impacted runs durably.
- Closure path: Owner reads root list and current per-root snapshots/approval list -> chooses a selective stop/cancel or shared-location withdrawal -> authenticated API records the decision -> runtime signals/aborts the specific assignment or every affected active run and removes the workspace binding -> snapshots/availability reflect changed operation, enabling subsequent owner decisions. Restart re-applies interruption for disabled locations.
- Boundary reachability: First-party authenticated workspace API and browser controls; global location withdrawal applies where workspace locations are configured, while root and child intervention is available through the standard workspace even without a configured code workspace.
- Why this is / is not agent-owned: The workspace owner has a current control view and actual cross-conversation intervention rights. Model tools only enumerate/control the owning chat's children, and deterministic runtime enforcement cannot confer organization-wide agency. P records the evidenced parent-governed mode, not partial autonomy. No autonomous A or C whole-workspace S3 mode is established.
- Whole-system current view: The authenticated owner can enumerate all top-level conversations with list(), retrieve each current snapshot containing run status and its active/independent delegated assignments, and scan the waiting-approval roots. Global workspace settings expose enabled shared locations and their availability; this is a reconstructable portfolio view through multiple requests, not a claim of a single real-time consolidated dashboard.
- Current-control decision scope: Current root-run and delegated-assignment intervention, and withdrawal of workspace-resource access across all affected root/child runs; current task identity fences protect successors. No claim of autonomous host-wide priority, model budget reallocation or S5 policy authority.
- Evidence: [packages/core/src/index.ts](https://github.com/PipalAI/pipal/blob/0b059150f51c9b269fbe74ae41b64f5fa930f2c7/packages/core/src/index.ts); [packages/core/src/view.ts](https://github.com/PipalAI/pipal/blob/0b059150f51c9b269fbe74ae41b64f5fa930f2c7/packages/core/src/view.ts); [packages/core/src/workers.ts](https://github.com/PipalAI/pipal/blob/0b059150f51c9b269fbe74ae41b64f5fa930f2c7/packages/core/src/workers.ts); [packages/server/src/app.ts](https://github.com/PipalAI/pipal/blob/0b059150f51c9b269fbe74ae41b64f5fa930f2c7/packages/server/src/app.ts); [packages/server/src/workspace-locations.ts](https://github.com/PipalAI/pipal/blob/0b059150f51c9b269fbe74ae41b64f5fa930f2c7/packages/server/src/workspace-locations.ts); [packages/web/src/lib/DeveloperWorkspace.svelte](https://github.com/PipalAI/pipal/blob/0b059150f51c9b269fbe74ae41b64f5fa930f2c7/packages/web/src/lib/DeveloperWorkspace.svelte); [docs/architecture.md](https://github.com/PipalAI/pipal/blob/0b059150f51c9b269fbe74ae41b64f5fa930f2c7/docs/architecture.md)
- Basis: structural
- Confidence: high
- Caveats: Parent mode is human-owned, not a partial autonomous grade; shared-location resource control is configuration-dependent. Current-control evidence is the operator portfolio visibility plus selective and cross-session resource intervention, not generic per-call approval. No live execution was performed.

## S3* — Complementary audit

- State: —
- Function: No material complementary independent audit channel established for claims made by the workspace current-control layer.
- Disturbance / variety regulated: Potentially inaccurate worker status or current-control claims.
- Decisive decision or feedback right: No demonstrated independent audit decision or escalation path.
- Decision owner: No credited organizational owner.
- Supporting / enforcement mechanisms: Child transcript retrieval, durable logs, status and server diagnostic tools are ordinary observability or task tools, not independent audit of an S3 report.
- Closure path: No source-defined complementary claim-verification-to-current-control loop.
- Why this is / is not agent-owned: Parent's ordinary status and completion receipts originate in the same execution/reporting relation; diagnostic service status does not establish a separate audit mandate.
- Evidence: [packages/core/src/workers.ts](https://github.com/PipalAI/pipal/blob/0b059150f51c9b269fbe74ae41b64f5fa930f2c7/packages/core/src/workers.ts); [packages/core/src/view.ts](https://github.com/PipalAI/pipal/blob/0b059150f51c9b269fbe74ae41b64f5fa930f2c7/packages/core/src/view.ts); [packages/core/src/fault-log.ts](https://github.com/PipalAI/pipal/blob/0b059150f51c9b269fbe74ae41b64f5fa930f2c7/packages/core/src/fault-log.ts); [packages/server/src/system-diagnostics.ts](https://github.com/PipalAI/pipal/blob/0b059150f51c9b269fbe74ae41b64f5fa930f2c7/packages/server/src/system-diagnostics.ts); [docs/architecture.md](https://github.com/PipalAI/pipal/blob/0b059150f51c9b269fbe74ae41b64f5fa930f2c7/docs/architecture.md)
- Basis: structural
- Confidence: high
- Caveats: Static source witness; no live provider execution.

### Absence scope

- Surfaces inspected: packages/core/src/workers.ts, packages/core/src/view.ts, packages/core/src/fault-log.ts, packages/server/src/system-diagnostics.ts, docs/architecture.md
- Plausible first-party paths checked: Child transcript and delegated status; fault logging; host diagnostics and routine service checks.
- Why no material first-party path remains: These expose operational state or host observations, without a complementary S3 claim, independent access/owner and action loop within the stated boundary.

## S4 — Outside-and-then intelligence

- State: —
- Function: No established outside-and-then intelligence function that generates adaptation options for Pipal as an organization.
- Disturbance / variety regulated: Prospective changes to provider/environment or workspace needs.
- Decisive decision or feedback right: No demonstrated standing right to investigate future viability and drive adaptation into whole-system controls.
- Decision owner: Operator/developer outside credited agency.
- Supporting / enforcement mechanisms: Provider-hosted and public web tools serve tasks; routines schedule user-requested work and optional service-state checks; model/extension config is externally selected.
- Closure path: No demonstrated external prospective distinction -> adaptation option -> change of Pipal's capability or S3 controls.
- Why this is / is not agent-owned: Search and recurring service monitoring are operational facilities; observing changed service state and running a requested prompt is not by itself strategic adaptation.
- Evidence: [packages/core/src/routines.ts](https://github.com/PipalAI/pipal/blob/0b059150f51c9b269fbe74ae41b64f5fa930f2c7/packages/core/src/routines.ts); [packages/core/src/hosted-search.ts](https://github.com/PipalAI/pipal/blob/0b059150f51c9b269fbe74ae41b64f5fa930f2c7/packages/core/src/hosted-search.ts); [packages/core/src/models.ts](https://github.com/PipalAI/pipal/blob/0b059150f51c9b269fbe74ae41b64f5fa930f2c7/packages/core/src/models.ts); [packages/server/src/system-diagnostics.ts](https://github.com/PipalAI/pipal/blob/0b059150f51c9b269fbe74ae41b64f5fa930f2c7/packages/server/src/system-diagnostics.ts); [packages/server/src/config.ts](https://github.com/PipalAI/pipal/blob/0b059150f51c9b269fbe74ae41b64f5fa930f2c7/packages/server/src/config.ts); [docs/architecture.md](https://github.com/PipalAI/pipal/blob/0b059150f51c9b269fbe74ae41b64f5fa930f2c7/docs/architecture.md)
- Basis: structural
- Confidence: high
- Caveats: Static source witness; no live provider execution.

### Absence scope

- Surfaces inspected: packages/core/src/routines.ts, packages/core/src/hosted-search.ts, packages/core/src/models.ts, packages/server/src/system-diagnostics.ts, packages/server/src/config.ts, docs/architecture.md
- Plausible first-party paths checked: Routines and condition checks, search adapter, model registry, host extension configuration.
- Why no material first-party path remains: The candidate paths operate user tasks, react to present changes or implement externally chosen configuration; no material future-oriented self-adaptation feedback into Pipal control was established.

## S5 — Policy and identity

- State: —
- Function: No agent-owned ultimate identity/policy decision mechanism established.
- Disturbance / variety regulated: Conflicting policy choices about the workspace identity, tool privileges or acceptable goals.
- Decisive decision or feedback right: User/operator owns editable instructions, model configuration and workspace permissions.
- Decision owner: External human operator; deterministic runtime enforces choices.
- Supporting / enforcement mechanisms: loadAgent reads instruction file, host configuration controls enabled extensions, and workspace approval gates apply grants.
- Closure path: Operator config/approval -> runtime enforcement; no higher policy arbitration delegated to an agent.
- Why this is / is not agent-owned: Task-level choices, routine creation and approval mechanics are not ultimate identity or policy ownership.
- Evidence: [packages/core/src/agent.ts](https://github.com/PipalAI/pipal/blob/0b059150f51c9b269fbe74ae41b64f5fa930f2c7/packages/core/src/agent.ts); [packages/server/src/config.ts](https://github.com/PipalAI/pipal/blob/0b059150f51c9b269fbe74ae41b64f5fa930f2c7/packages/server/src/config.ts); [packages/core/src/workspace-approval.ts](https://github.com/PipalAI/pipal/blob/0b059150f51c9b269fbe74ae41b64f5fa930f2c7/packages/core/src/workspace-approval.ts); [packages/core/src/index.ts](https://github.com/PipalAI/pipal/blob/0b059150f51c9b269fbe74ae41b64f5fa930f2c7/packages/core/src/index.ts); [docs/architecture.md](https://github.com/PipalAI/pipal/blob/0b059150f51c9b269fbe74ae41b64f5fa930f2c7/docs/architecture.md)
- Basis: structural
- Confidence: high
- Caveats: Static source witness; no live provider execution.

### Absence scope

- Surfaces inspected: packages/core/src/agent.ts, packages/server/src/config.ts, packages/core/src/workspace-approval.ts, packages/core/src/index.ts, docs/architecture.md
- Plausible first-party paths checked: Instruction file, host configuration, workspace grant/approval mode, model settings and user-managed routines.
- Why no material first-party path remains: No first-party agent authority to settle ultimate policy and return it to workspace operations; configuration remains operator-owned.

## Distributed OSS parent arrangement

The repository's MIT distribution and public development do not by themselves establish external S3*, S4 or S5 autonomy. No dependent provider or community governance credited.

## Self-hosted and non-human modes

The standard self-hosted mode is the assessed boundary. Scheduled and delegated work continues without an open browser; it still depends on operator setup and provider access. Manual approval is a guard; authorized workspace scope does not grant ultimate policy ownership.

## Recursion

Root and independent child model conversations provide operational units; child recursion is explicitly disabled. No full recursive VSM closure inferred.

## Variety and escalation

Durable admission, workspace grants, slots, deadlines, cancellation and scoped task status constrain current variety; parent-model task feedback allows limited redirection inside its own conversation. The authenticated operator can intervene across the workspace portfolio and revoke shared location access; this is the evidenced parent-governed S3 mode.

## Evidence gaps

Pinned source-only inspection; no live provider call, Docker/SSH project execution, or independent reviewer claimed. S2 file separation is model guidance rather than enforced ownership. Source evidence is strong for the wiring and boundary, not measured reliability.
