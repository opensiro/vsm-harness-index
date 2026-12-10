---
harness_id: anywhereai
project_name: AnywhereAI
repository: https://github.com/Fanzy27/AnywhereAI
review_ref: 11ec379ac3d3b971e36ae3d3bd589ab2c18fab47
reviewed_at: 2026-12-10
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: A
autonomy_s3: A(P)
autonomy_s3_star: A
autonomy_s4: —
autonomy_s5: P
---
# AnywhereAI

## Review boundary

- System in focus: shipped personal Chief, managed Project Bots and delegated execution sessions on paired devices.
- Purpose and identity: route, execute and follow up on the user's work and information, maintain project documents and deliver results for acceptance.
- Relevant environment: user, source messages, devices, workspaces, model providers, task deadlines and permission constraints.
- Standard-distribution boundary: Core services, DSH/DS-Bot integration, role policies, event wakes, device-backed sessions, Vault and inbox workflows.
- Credited operating / distribution surfaces: Chief, Project Bot and ordinary execution agents; read-only monitor and reporting workers where connected to Chief.
- Adjacent first-party surfaces excluded from ownership: development CI, test fixtures and unexamined provider-specific features; upstream model/agent capabilities only when explicitly bound by the first-party runtime.
- First-party operating / deployment modes considered: Chief with managed/plain projects, project bot dispatch, source/report worker wakes and user acceptance.
- Recursion level: user's AnywhereAI workspace and its managed project/work execution units.
- Reviewed revision: 11ec379ac3d3b971e36ae3d3bd589ab2c18fab47
- Observation date: 2026-12-10
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Core owns sessions, tasks, receipts and documents. The DSH integration registers Chief as a device agent; ordinary-host uses a distinct native execution root. Role-specific platform prompts and runtime tool restrictions bind the model to Core tools. Chief observes board state; Project Bots dispatch within a bound project/device, and execution agents return through queued receipts. Vault memory, source candidates and report wakes feed later turns. [agents/runtime/platform-prompt.mjs](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/agents/runtime/platform-prompt.mjs); [server/core/src/chief/tools.ts](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/server/core/src/chief/tools.ts); [agents/runtime/project-bot-policy.mjs](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/agents/runtime/project-bot-policy.mjs); [agents/runtime/README.md](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/agents/runtime/README.md).

## Operational model

Chief routes managed work via project_dispatch; Project Bot chooses/reuses an execution session and binds a todo to it. Agents select implementation actions; returned receipts update project status and trigger deliverable cards. Approval and acceptance are explicit user decision paths; model does not mark user-owned todos complete unilaterally.

## S1 — Operations

- State: A
- Function: execution of delegated coding, research, document and other tasks.
- Disturbance / variety regulated: task specifics, tool results and local implementation problems.
- Decisive decision or feedback right: select implementation steps and tool calls within scope.
- Decision owner: executing model-backed session.
- Supporting / enforcement mechanisms: agent_send, paired device runtime, native tool adapter, session queue and task binding.
- Closure path: The device/runtime integration exposes separate ordinary execution roots; agent_send binds work to a todo/session and dispatches goal/context/constraints. The executing model chooses implementation and its result receipt returns to its supervising Bot for follow-up.
- Boundary reachability: first-party runtime README and dispatch tools wire ordinary execution to Core.
- Why this is / is not agent-owned: delegation contract prohibits supervisors from prescribing detailed implementation unless user explicitly requests it.
- Evidence: [agents/runtime/platform-prompt.mjs](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/agents/runtime/platform-prompt.mjs); [server/core/src/chief/tools.ts](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/server/core/src/chief/tools.ts); [agents/runtime/README.md](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/agents/runtime/README.md); [agents/runtime/README.md:1-15](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/agents/runtime/README.md#L1-L15); [agents/runtime/platform-prompt.mjs:127-139](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/agents/runtime/platform-prompt.mjs#L127-L139); [agents/runtime/platform-prompt.mjs:304-317](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/agents/runtime/platform-prompt.mjs#L304-L317); [server/core/src/chief/tools.ts:593-615](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/server/core/src/chief/tools.ts#L593-L615)
- Basis: structural
- Confidence: high
- Caveats: no live provider call in this assessment.

## S2 — Coordination

- State: A
- Function: prevent duplicate or conflicting work across execution sessions and project routing.
- Disturbance / variety regulated: parallel duplicate dispatch, concurrent write lease interference and repeated Chief/Project Bot escalation.
- Decisive decision or feedback right: choose continuation/reuse versus new session, void duplicate tasks, route within project or escalate.
- Decision owner: Chief and Project Bot models in assigned scopes.
- Supporting / enforcement mechanisms: queue-only agent_send, managed project gate, todo binding, task_cancel, checkPingPongBreaker and dispatch receipts.
- Closure path: Project Bot must search history before opening sessions, reuse the same todo/task on retry and cancel duplicate/orphan work. Core checks active managed-project dispatch and refuses repeated escalation/dispatch ping-pong via E_WAITING_LOOP. The model can reuse, cancel, stop/reissue or escalate once rather than create competing execution commitments.
- Boundary reachability: platform prompt explicitly requires history search, reuse and duplicate cleanup; tools enforce routing and return E_WAITING_LOOP.
- Distinct S1 units: distinct project-bound and plain execution sessions with their own tasks.
- Inter-S1 disturbance: competing execution for same todo/project and overlapping session requests.
- Attenuating coordination relation: history-aware allocation, queue/lease and duplicate dispatch gate, model-driven cancellation and reuse.
- Feedback into subsequent S1 behaviour: stop/cancel/reuse changes which execution session receives the next task and avoids duplicate work.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: explicit duplicate and lease interference constraints feed a corrective allocation choice.
- Why this is / is not agent-owned: deterministic guard detects/prevents interference, but model chooses routing, reuse and cancellation.
- Evidence: [agents/runtime/platform-prompt.mjs](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/agents/runtime/platform-prompt.mjs); [server/core/src/chief/tools.ts](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/server/core/src/chief/tools.ts); [server/core/src/chief/tasks.ts](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/server/core/src/chief/tasks.ts); [agents/runtime/platform-prompt.mjs:310-317](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/agents/runtime/platform-prompt.mjs#L310-L317); [server/core/src/chief/tools.ts:2081-2150](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/server/core/src/chief/tools.ts#L2081-L2150); [server/core/src/chief/tools.ts:593-638](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/server/core/src/chief/tools.ts#L593-L638); [server/core/src/chief/tools.ts:4281-4300](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/server/core/src/chief/tools.ts#L4281-L4300); [server/core/src/chief/tasks.ts:171-188](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/server/core/src/chief/tasks.ts#L171-L188)
- Basis: structural
- Confidence: high
- Caveats: not a claim that arbitrary cross-device file collisions are automatically resolved.

## S3 — Inside-and-now control

- State: A(P)
- Function: regulate current portfolio of projects, tasks and execution resources.
- Disturbance / variety regulated: stalled work, failed provider, blocked task, outstanding approvals and competing commitments.
- Decisive decision or feedback right: select work/session, choose healthy executor, stop/redirect, cancel tasks or seek approval; user may approve/reject or alter work direction.
- Decision owner: Chief/Project Bot models for delegated control; user for reserved approval and acceptance.
- Supporting / enforcement mechanisms: Chief/project boards, task and receipt ledgers, agent_list, agent_stop, task_cancel, proposal_create, review_request and wakes.
- Closure path: Chief gets the whole-current board and scoped project views; model selects dispatch, cancellation, healthy executor or correction, and receipts wake its next turn. Parent mode is explicit ask_all/approval: user can reject, defer or change target/message, then decideProposal binds the approved payload and dispatchProposal creates/reuses an actual task/session.
- Boundary reachability: shipped role prompts and scoped tools implement both automatic low-risk mode and user-required approval mode.
- Whole-system current view: Chief board includes device roster, open tasks, approvals, project state and pending proposals; project board scopes local control.
- Current-control decision scope: resource/session selection, task routing and cancellation, current progress and acceptance gating.
- Why this is / is not agent-owned: model chooses low-risk management actions without per-action human selection; explicit human authority remains for reserved control.
- Evidence: [agents/runtime/platform-prompt.mjs](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/agents/runtime/platform-prompt.mjs); [server/core/src/chief/tools.ts](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/server/core/src/chief/tools.ts); [server/core/src/chief/board.ts](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/server/core/src/chief/board.ts); [server/core/src/chief/tasks.ts](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/server/core/src/chief/tasks.ts); [agents/runtime/project-bot-policy.mjs](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/agents/runtime/project-bot-policy.mjs); [server/core/src/chief/board.ts:56-155](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/server/core/src/chief/board.ts#L56-L155); [agents/runtime/platform-prompt.mjs:293-317](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/agents/runtime/platform-prompt.mjs#L293-L317); [agents/runtime/platform-prompt.mjs:405-436](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/agents/runtime/platform-prompt.mjs#L405-L436); [server/core/src/chief/tools.ts:593-650](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/server/core/src/chief/tools.ts#L593-L650); [server/core/src/proposals/service.ts:441-474](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/server/core/src/proposals/service.ts#L441-L474); [server/core/src/proposals/service.ts:586-612](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/server/core/src/proposals/service.ts#L586-L612)
- Basis: structural
- Confidence: high
- Caveats: user acceptance is mandatory for todo completion; this is not fully autonomous final acceptance.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Chief / Project Bot model | board, receipt, failure or task request | select execution session, dispatch/cancel/redirect and update status | [agents/runtime/platform-prompt.mjs](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/agents/runtime/platform-prompt.mjs); [server/core/src/chief/tools.ts](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/server/core/src/chief/tools.ts) |
| Parent (`P`) | user | reserved proposal, approval or acceptance | approved work proceeds or accepted todo changes state; follow-up returns to owner | [agents/runtime/platform-prompt.mjs](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/agents/runtime/platform-prompt.mjs); [server/core/src/chief/tools.ts](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/server/core/src/chief/tools.ts) |

## S3* — Complementary audit

- State: A
- Function: direct inspection of operational evidence behind current summaries and management claims.
- Disturbance / variety regulated: stale/incomplete summaries, unknown dispatch outcome and unsupported progress claims.
- Decisive decision or feedback right: choose targeted raw turn/tool output or device/file inspection rather than relying on reported digest, and decide corrective dispatch/stop.
- Decision owner: Chief or supervising Project Bot model, separate from inspected execution session.
- Supporting / enforcement mechanisms: L0 board, L1 session list, L2 outline, L3 session_read/session_grep, read-only device_call, side-channel agent_ask with explicit degraded state.
- Closure path: Supervisor drills down from summaries to raw turn/tool output and device_call resolves the declared file-read tool, permission tier, online state and RPC result. Separate supervisor can inspect actual artifacts on the bound device and use agent_stop/agent_send for correction, rather than relying on a digest or worker self-answer.
- Boundary reachability: first-party role contracts instruct progressive inspection; Core tools retrieve raw stored turn/tool output subject to scope; Project Bot may read actual device files.
- Claim being audited: operational progress or dispatch outcome represented in board/digest or returned receipt.
- Ordinary reporting path: project status and completed-turn digest/receipt.
- Complementary access path: raw tool/output/diff slices and direct device file reads outside digest; separate read-only reporter can also inspect.
- Independence boundary: supervising bot uses separate scoped read access rather than asking producing session to self-certify; digest-only agent_ask is not independent evidence.
- Who acts on findings: Chief/Project Bot chooses correction, stop or further dispatch.
- Why this is / is not agent-owned: model selects inspection depth and acts on returned evidence; human acceptance is not the reason for A.
- Evidence: [agents/runtime/platform-prompt.mjs](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/agents/runtime/platform-prompt.mjs); [server/core/src/chief/tools.ts](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/server/core/src/chief/tools.ts); [server/core/src/chief/board.ts](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/server/core/src/chief/board.ts); [agents/runtime/project-bot-policy.mjs](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/agents/runtime/project-bot-policy.mjs); [agents/runtime/platform-prompt.mjs:310-317](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/agents/runtime/platform-prompt.mjs#L310-L317); [agents/runtime/platform-prompt.mjs:405-414](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/agents/runtime/platform-prompt.mjs#L405-L414); [server/core/src/chief/tools.ts:560-574](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/server/core/src/chief/tools.ts#L560-L574); [server/core/src/chief/tools.ts:2847-2873](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/server/core/src/chief/tools.ts#L2847-L2873); [server/core/src/chief/tools.ts:3879-3898](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/server/core/src/chief/tools.ts#L3879-L3898)
- Basis: structural
- Confidence: high
- Caveats: Conditional on device read authorization and accessible primary artifacts. Raw transcript alone need not be independent; ordinary acceptance is not complementary audit. No live reproduction.

## S4 — Outside-and-then intelligence

- State: —
- Function: no first-party externally and prospectively oriented organizational capability adaptation loop at the assessed workspace recursion.
- Disturbance / variety regulated: external source events, evolving user goals, recurring project bottlenecks and durable preferences.
- Decisive decision or feedback right: models triage source candidates, recommend next work and distill user facts/preferences; no supplied prospective capability-option selection established.
- Decision owner: SourceBot selects candidate/skip, Chief chooses disposition/dispatch, Reporter summarizes and recommends work, distiller selects memory edits; user changes project configuration on request.
- Supporting / enforcement mechanisms: monitor read-only tool scope, evidence-backed candidates and candidate wake/resolve, periodic reports, report_deliver, nightly memory commit/injection, project config sync.
- Closure path: external messages become archive/todo/task candidates; Chief may resolve, propose or dispatch current work. Periodic reporting synthesizes internal work history and suggests subsequent priorities; report handoff instructs Chief to convey the report. Nightly distillation retains durable user facts/preferences. Project config supports user-directed capability/routing edits, but none of these wired paths develops prospective external alternatives and returns an adaptation decision changing present organizational capability.
- Why this is / is not agent-owned: external sensing and prospective work recommendations are real; their demonstrated destinations are task intake/reporting/context and work prioritization. Generic research and editable configuration do not establish an S4-specific option-to-capability feedback loop or supported parent-owned adaptation deliberation.
- Evidence: [agents/runtime/platform-prompt.mjs:175-207](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/agents/runtime/platform-prompt.mjs#L175-L207); [server/core/src/chief/tools.ts:713-735](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/server/core/src/chief/tools.ts#L713-L735); [server/core/src/chief/tools.ts:1104-1120](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/server/core/src/chief/tools.ts#L1104-L1120); [server/core/src/chief/tools.ts:1215-1245](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/server/core/src/chief/tools.ts#L1215-L1245); [server/core/src/reports/prompts.ts:314-329](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/server/core/src/reports/prompts.ts#L314-L329); [server/core/src/reports/prompts.ts:386-399](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/server/core/src/reports/prompts.ts#L386-L399); [server/core/src/reports/prompts.ts:611-646](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/server/core/src/reports/prompts.ts#L611-L646); [server/core/src/digest/memory-distill.ts:434-465](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/server/core/src/digest/memory-distill.ts#L434-L465); [server/core/src/digest/memory-distill.ts:591-604](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/server/core/src/digest/memory-distill.ts#L591-L604); [server/core/src/projects/service.ts:279-367](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/server/core/src/projects/service.ts#L279-L367); [packages/docs/src/presets/researcher.ts:40-73](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/packages/docs/src/presets/researcher.ts#L40-L73).
- Basis: structural
- Confidence: high
- Caveats: bounded to shipped Chief/Project Bot/execution organization, not user's possible strategic research or a future dedicated adaptation bot.

### Absence scope

- Surfaces inspected: SourceBot candidate contract, Chief disposition, weekly/monthly prospective prompts and handoff, nightly memory distillation, researcher pack, project config synchronization.
- Plausible first-party paths checked: source-based opportunity/requirement triage, prospective priorities, durable user rules, user-specified model/agent/routing/autonomy changes, generic research support.
- Why no material first-party path remains: candidates govern current work/archival actions, reports recommend next tasks and are presented to user, memory preserves user context. Capability configuration changes are user-instructed rather than linked to supplied prospective external adaptation deliberation. No complete S4 owner and return loop is established.

## S5 — Policy and identity

- State: P
- Function: parent-governed standing organizational authority and identity-policy configuration of the user's Bot hierarchy, distinct from individual task acceptance.
- Disturbance / variety regulated: changes in enduring supervisory responsibility, who may direct managed projects and where subordinate blockers/decisions are escalated.
- Decisive decision or feedback right: user decides a change to the organization-wide reporting and delegated supervision relationship; the Bot records authoritative reports_to change, with Chief retained as root.
- Decision owner: legitimate parent user in supported user-instructed org-governance mode. Agent performs authorized document update, not ultimate policy decision.
- Supporting / enforcement mechanisms: validated bots/org.md with fixed root, declared roles and acyclic hierarchy; observed-document cache invalidation; BotOrgService snapshot/ancestor resolution; tool-discovery and project_dispatch authority checks; notify_anywhere and project_escalate wake routing.
- Closure path: durable responsibility/supervisory change reaches user via supervisory decision channel or originates as user's standing policy instruction; role contract explicitly instructs agent to edit reporting relation when user requests it. Vault observation commits updated org document and invalidates cache. Subsequent tool exposure/authorization and escalation destination are recomputed from new hierarchy, changing ongoing organizational authority.
- Boundary reachability: shipped role prompt defines user-directed hierarchy changes, validated org document and runtime enforcement are implemented in Core, and pinned integration test exercises before/after routing and dispatch permission.
- Identity / ultimate-policy issue: who holds standing supervisory authority over managed projects and subordinate bots within personal workspace, under fixed sole Chief identity.
- Ultimate authority in each claimed mode: user decides enduring organization/reporting change; Chief and subordinate Bots execute it within fixed root and validation constraints. No internally autonomous ultimate-policy mode claimed.
- Return-to-operation path: user-instructed reports_to edit -> validated Vault sync -> BotOrg snapshot invalidation/recomputation -> conditional project_dispatch exposure and ancestry check -> subsequent notices/escalations routed to designated supervisor.
- Why this is / is not agent-owned: parent mode is supported by explicit user-directed authority assignment and operationally consequential live governance, unlike task approvals or model preference alone. File-write capability is not autonomous authority. No evidence that agents hold ultimate discretionary authority to redefine hierarchy independently of parent.
- Evidence: [agents/runtime/platform-prompt.mjs:93-125](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/agents/runtime/platform-prompt.mjs#L93-L125); [agents/runtime/platform-prompt.mjs:395-400](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/agents/runtime/platform-prompt.mjs#L395-L400); [packages/docs/src/botOrg.ts:293-397](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/packages/docs/src/botOrg.ts#L293-L397); [packages/docs/src/botOrg.ts:895-909](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/packages/docs/src/botOrg.ts#L895-L909); [server/core/src/bots/org.ts:125-157](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/server/core/src/bots/org.ts#L125-L157); [server/core/src/bots/org.ts:524-603](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/server/core/src/bots/org.ts#L524-L603); [server/core/src/bots/org.ts:605-663](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/server/core/src/bots/org.ts#L605-L663); [server/core/src/chief/tools.ts:1174-1214](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/server/core/src/chief/tools.ts#L1174-L1214); [server/core/src/chief/tools.ts:1420-1469](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/server/core/src/chief/tools.ts#L1420-L1469); [server/core/src/chief/tools.ts:7860-7895](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/server/core/src/chief/tools.ts#L7860-L7895); [server/core/src/chief/tools.ts:8027-8056](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/server/core/src/chief/tools.ts#L8027-L8056); [server/core/test/bot-org.test.ts:205-330](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/server/core/test/bot-org.test.ts#L205-L330).
- Basis: structural
- Confidence: high
- Caveats: P restricted to explicitly user-governed standing supervisory policy; root Chief and platform safety constraints fixed. Native writes technically possible by bots, so no claim of cryptographic enforcement of user consent or autonomous S5. Integration test source read, not executed.

## Recursion

Chief and Project Bot scopes are explicit, with project-specific board and control and escalation to supervisor. This does not establish full viable recursion without function-level evidence within each project.

## Variety and escalation

Dispatch guards, task cancellation, role-scoped tools and wake/receipt handling attenuate errors. Unknown delivery is not blindly retried. High-risk or blocked work goes to user approval/inbox; cross-project matters escalate to Chief.

## Evidence gaps

Same-ref evidence deepening under Index issue #3957 (batch #3942): S4 ? -> bounded —, S5 ? -> P on the user-directed organizational supervisory authority path, with fixed Chief root. S1/S2/S3/S3* revalidated through pinned runtime/control/evidence paths. High confidence describes structural mapping only. No live agent calls or independent secondary agreement; repository integration tests read, not run. No claim that every possible research/custom Bot configuration lacks adaptation, or that user consent is cryptographically enforced for all document writes.
