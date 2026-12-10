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
status: proposed
autonomy_s1: A
autonomy_s2: A
autonomy_s3: A(P)
autonomy_s3_star: A
autonomy_s4: ?
autonomy_s5: ?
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
- Closure path: model turn executes, produces result/receipt, wakes dispatcher or project bot; further task or acceptance follows.
- Boundary reachability: first-party runtime README and dispatch tools wire ordinary execution to Core.
- Why this is / is not agent-owned: delegation contract prohibits supervisors from prescribing detailed implementation unless user explicitly requests it.
- Evidence: [agents/runtime/platform-prompt.mjs](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/agents/runtime/platform-prompt.mjs); [server/core/src/chief/tools.ts](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/server/core/src/chief/tools.ts); [agents/runtime/README.md](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/agents/runtime/README.md).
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
- Closure path: rejected duplicate/loop dispatch or task status feeds the model; it can choose reuse, cancel duplicate, stop/reissue or escalate once.
- Boundary reachability: platform prompt explicitly requires history search, reuse and duplicate cleanup; tools enforce routing and return E_WAITING_LOOP.
- Distinct S1 units: distinct project-bound and plain execution sessions with their own tasks.
- Inter-S1 disturbance: competing execution for same todo/project and overlapping session requests.
- Attenuating coordination relation: history-aware allocation, queue/lease and duplicate dispatch gate, model-driven cancellation and reuse.
- Feedback into subsequent S1 behaviour: stop/cancel/reuse changes which execution session receives the next task and avoids duplicate work.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: explicit duplicate and lease interference constraints feed a corrective allocation choice.
- Why this is / is not agent-owned: deterministic guard detects/prevents interference, but model chooses routing, reuse and cancellation.
- Evidence: [agents/runtime/platform-prompt.mjs](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/agents/runtime/platform-prompt.mjs); [server/core/src/chief/tools.ts](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/server/core/src/chief/tools.ts); [server/core/src/chief/tasks.ts](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/server/core/src/chief/tasks.ts).
- Basis: structural
- Confidence: medium
- Caveats: not a claim that arbitrary cross-device file collisions are automatically resolved.

## S3 — Inside-and-now control

- State: A(P)
- Function: regulate current portfolio of projects, tasks and execution resources.
- Disturbance / variety regulated: stalled work, failed provider, blocked task, outstanding approvals and competing commitments.
- Decisive decision or feedback right: select work/session, choose healthy executor, stop/redirect, cancel tasks or seek approval; user may approve/reject or alter work direction.
- Decision owner: Chief/Project Bot models for delegated control; user for reserved approval and acceptance.
- Supporting / enforcement mechanisms: Chief/project boards, task and receipt ledgers, agent_list, agent_stop, task_cancel, proposal_create, review_request and wakes.
- Closure path: management choice dispatches or cancels actual session/task; user approval enables authorized dispatch or acceptance completes todo; rejection/follow-up returns to owning bot via inbox.
- Boundary reachability: shipped role prompts and scoped tools implement both automatic low-risk mode and user-required approval mode.
- Whole-system current view: Chief board includes device roster, open tasks, approvals, project state and pending proposals; project board scopes local control.
- Current-control decision scope: resource/session selection, task routing and cancellation, current progress and acceptance gating.
- Why this is / is not agent-owned: model chooses low-risk management actions without per-action human selection; explicit human authority remains for reserved control.
- Evidence: [agents/runtime/platform-prompt.mjs](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/agents/runtime/platform-prompt.mjs); [server/core/src/chief/tools.ts](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/server/core/src/chief/tools.ts); [server/core/src/chief/board.ts](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/server/core/src/chief/board.ts); [server/core/src/chief/tasks.ts](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/server/core/src/chief/tasks.ts); [agents/runtime/project-bot-policy.mjs](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/agents/runtime/project-bot-policy.mjs).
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
- Closure path: model drills down when progress evidence is insufficient, verifies unknown outcomes before retry, then can stop/reissue or update project status and acceptance card.
- Boundary reachability: first-party role contracts instruct progressive inspection; Core tools retrieve raw stored turn/tool output subject to scope; Project Bot may read actual device files.
- Claim being audited: operational progress or dispatch outcome represented in board/digest or returned receipt.
- Ordinary reporting path: project status and completed-turn digest/receipt.
- Complementary access path: raw tool/output/diff slices and direct device file reads outside digest; separate read-only reporter can also inspect.
- Independence boundary: supervising bot uses separate scoped read access rather than asking producing session to self-certify; digest-only agent_ask is not independent evidence.
- Who acts on findings: Chief/Project Bot chooses correction, stop or further dispatch.
- Why this is / is not agent-owned: model selects inspection depth and acts on returned evidence; human acceptance is not the reason for A.
- Evidence: [agents/runtime/platform-prompt.mjs](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/agents/runtime/platform-prompt.mjs); [server/core/src/chief/tools.ts](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/server/core/src/chief/tools.ts); [server/core/src/chief/board.ts](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/server/core/src/chief/board.ts); [agents/runtime/project-bot-policy.mjs](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/agents/runtime/project-bot-policy.mjs).
- Basis: structural
- Confidence: medium
- Caveats: raw tool output is not necessarily independent of executing runtime; direct file access provides the complementary path; no live audit was run.

## S4 — Outside-and-then intelligence

- State: ?
- Function: prospective adaptation of organizational capability unresolved.
- Disturbance / variety regulated: external messages, evolving user goals and durable preferences.
- Decisive decision or feedback right: source monitor selects relevant evidence and Chief resolves candidates; nightly distiller proposes memory changes, but strategic capability-change ownership not established.
- Decision owner: models for source triage and memory curation; prospective adaptation ownership unresolved.
- Supporting / enforcement mechanisms: candidate_write, source_query, task candidate wakes, weekly/monthly reports and nightly memory commits.
- Closure path: candidates reach Chief and can become tasks; durable facts/preferences are committed and re-injected, but future options versus present capability decision loop remains unproven.
- Why this is / is not agent-owned: information monitoring and user-preference memory are evidenced, not enough to prove S4.
- Evidence: [agents/runtime/platform-prompt.mjs](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/agents/runtime/platform-prompt.mjs); [agents/runtime/monitor-policy.mjs](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/agents/runtime/monitor-policy.mjs); [server/core/src/digest/memory-distill.ts](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/server/core/src/digest/memory-distill.ts); [agents/runtime/reporter-policy.mjs](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/agents/runtime/reporter-policy.mjs).
- Basis: structural
- Confidence: low
- Caveats: long-horizon report-to-project-configuration adaptation needs deeper evidence.

## S5 — Policy and identity

- State: ?
- Function: ultimate policy and identity arbitration unresolved.
- Disturbance / variety regulated: competing user goals, role boundaries and autonomy settings.
- Decisive decision or feedback right: user can change project autonomy/permissions/routing in configuration; ultimate workspace identity-policy arbitration not established.
- Decision owner: user for project configuration; ultimate policy closure unresolved.
- Supporting / enforcement mechanisms: role contracts, project config synchronization, user preferences and approval mode.
- Closure path: updated project configuration changes dispatch constraints; whether there is an ultimate policy decision loop distinct from S3 remains unproven.
- Why this is / is not agent-owned: permission gates and user-defined working rules alone do not prove ultimate policy governance.
- Evidence: [agents/runtime/platform-prompt.mjs](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/agents/runtime/platform-prompt.mjs); [agents/runtime/project-bot-policy.mjs](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/agents/runtime/project-bot-policy.mjs); [server/core/src/digest/memory-distill.ts](https://github.com/Fanzy27/AnywhereAI/blob/11ec379ac3d3b971e36ae3d3bd589ab2c18fab47/server/core/src/digest/memory-distill.ts).
- Basis: structural
- Confidence: low
- Caveats: broader organizational profile/configuration authority paths not exhaustively assessed.

## Recursion

Chief and Project Bot scopes are explicit, with project-specific board and control and escalation to supervisor. This does not establish full viable recursion without function-level evidence within each project.

## Variety and escalation

Dispatch guards, task cancellation, role-scoped tools and wake/receipt handling attenuate errors. Unknown delivery is not blindly retried. High-risk or blocked work goes to user approval/inbox; cross-project matters escalate to Chief.

## Evidence gaps

Static pinned source review only; no live model, independent secondary assessment or security validation. Prospective organizational adaptation and ultimate policy adoption are plausible but unresolved at this boundary, so S4/S5 are unknown rather than asserted absent.
