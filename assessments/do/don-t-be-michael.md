---
harness_id: don-t-be-michael
project_name: Don't Be Michael
repository: https://github.com/agentvivekkumar/dontbemichael
review_ref: 386ca65d09f00b1b89fdcaf94e05ee29dbec70f9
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
autonomy_s4: P
autonomy_s5: P
---

# Don't Be Michael

## Review boundary

- System in focus: One local Don't Be Michael business office with its manager, hired agents, task board and enabled mailbox workflow.
- Purpose and identity: Operate a small business office by routing work through Michael and role-specific model-driven workers, with reserved owner decisions.
- Relevant environment: Electron desktop, local directories and ledger, configured agent engine, business owner and authorized business integrations.
- Standard-distribution boundary: Packaged desktop app, shipped agent role/instruction generation, provider launch, task and office files, mail and Pulse paths.
- Credited operating / distribution surfaces: Runtime spawning and hooks, live roster and board, peer-hand-off mediation, owner UI, documented native mailbox approval paths and prospective Pulse advice.
- Adjacent first-party surfaces excluded from ownership: Development harness, hosted site, provider account internals, software-repository governance and integration services outside the office authority.
- First-party operating / deployment modes considered: Standard managed business office with active workers, supervised decision cards, enabled business mailbox and explicitly authorized standing mail mode.
- Recursion level: The office as a whole, with individual agents and their role-specific service work as S1 units.
- Reviewed revision: 386ca65d09f00b1b89fdcaf94e05ee29dbec70f9
- Observation date: 2026-11-29
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Electron starts separate provider sessions with workspace and role context. The Hive filesystem and IPC route typed peer requests, dispatch worker work and preserve a shared commitment board. The mail broker owns delivery and stored authorization, while the Pulse surface builds prospective workload and model-use options from telemetry. The owner UI can change task commitments or authority and feeds the decision back into the office.

## Operational model

Workers perform role-specific iterations in separate sessions. Michael uses the live roster, office state and board to decide how to allocate and resolve work. Owner decisions are recorded and delivered into subsequent agent work. The broker can surface actual sent mail alongside the sender's declarations for manager checks.

## S1 — Operations

- State: A
- Function: Produce role-specific business outcomes through worker sessions.
- Disturbance / variety regulated: Office requests, workspace state, provider results and inbound integration events.
- Decisive decision or feedback right: Select task actions, use role tools and report results or a block.
- Decision owner: Each active worker model for its own role work.
- Supporting / enforcement mechanisms: Provider PTY, injected role instructions, folders, hooks and authorized integrations.
- Closure path: Messages reach distinct worker sessions, which run native model/tool turns and return work or status to the office.
- Boundary reachability: The packaged app assembles the worker profile, starts the engine and supplies its resource files and operational hooks.
- Why this is / is not agent-owned: Once assigned, the worker exercises local discretion over the task and absorbs tool feedback.
- Evidence: [README.md](https://github.com/agentvivekkumar/dontbemichael/blob/386ca65d09f00b1b89fdcaf94e05ee29dbec70f9/README.md#L60-L90), [electron-builder.yml](https://github.com/agentvivekkumar/dontbemichael/blob/386ca65d09f00b1b89fdcaf94e05ee29dbec70f9/electron-builder.yml#L52-L91), [src/main/index.ts](https://github.com/agentvivekkumar/dontbemichael/blob/386ca65d09f00b1b89fdcaf94e05ee29dbec70f9/src/main/index.ts#L4031-L4055), [src/main/hive.ts](https://github.com/agentvivekkumar/dontbemichael/blob/386ca65d09f00b1b89fdcaf94e05ee29dbec70f9/src/main/hive.ts#L478-L505), [src/main/hive.ts](https://github.com/agentvivekkumar/dontbemichael/blob/386ca65d09f00b1b89fdcaf94e05ee29dbec70f9/src/main/hive.ts#L3548-L3566)
- Basis: structural
- Confidence: high
- Caveats: A supported agent engine and credentials are external runtime prerequisites.

## S2 — Coordination

- State: A
- Function: Prevent workers from imposing conflicting assignments on peers while permitting direct information exchange.
- Disturbance / variety regulated: Independently acting workers can cause contradictory commitments by asking busy or differently assigned peers to do new work.
- Decisive decision or feedback right: Decide on the proposed hand-off and issue an authoritative assignment or guidance after seeing the originally addressed request.
- Decision owner: Michael's active agent session adjudicates the request. Router enforces the single-assignment relation.
- Supporting / enforcement mechanisms: Hive roster, hand-off filter, reroute event, worker notice and manager task board.
- Closure path: The intended recipient avoids an unauthorized work commitment. The proposer receives a notice and Michael can issue a replacement task that enters the selected worker's inbox.
- Boundary reachability: The shipped Hive router checks peer requests and feeds them to the supplied manager role.
- Why this is / is not agent-owned: The selected work assignment depends on Michael’s judgment about the active roster and the contested request.
- Evidence: [src/shared/handoffRule.ts](https://github.com/agentvivekkumar/dontbemichael/blob/386ca65d09f00b1b89fdcaf94e05ee29dbec70f9/src/shared/handoffRule.ts#L1-L38), [src/main/hive.ts](https://github.com/agentvivekkumar/dontbemichael/blob/386ca65d09f00b1b89fdcaf94e05ee29dbec70f9/src/main/hive.ts#L407-L418), [src/main/hive.ts](https://github.com/agentvivekkumar/dontbemichael/blob/386ca65d09f00b1b89fdcaf94e05ee29dbec70f9/src/main/hive.ts#L3548-L3566)
- Basis: structural
- Confidence: medium
- Caveats: Factual queries use a separate direct peer path.
- Distinct S1 units: Role-specific workers with separate mailboxes, operating tasks and live sessions.
- Inter-S1 disturbance: Peer requests could impose new obligations on a worker with another job or an overlapping remit.
- Attenuating coordination relation: The shipped router prevents peer work assignment and relays the proposed commitment to the entitled manager agent.
- Feedback into subsequent S1 behaviour: The original worker is told the request was rerouted. Michael's decision reaches the selected worker as the authoritative assignment.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The same transport distinguishes factual coordination from competing work assignment, selectively blocks the latter and sends return feedback.

## S3 — Inside-and-now control

- State: A(P)
- Function: Regulate the office's portfolio of current work and resource commitments.
- Disturbance / variety regulated: Stalled, overloaded, misassigned or completed work changes what the office can deliver.
- Decisive decision or feedback right: Decide assignments, reallocations and intervention from the current board and fleet. The owner can close or reopen a live commitment.
- Decision owner: Michael in manager mode. Business owner on the supplied portfolio override path.
- Supporting / enforcement mechanisms: Live fleet and registry, task ledger, routing rules, owner IPC, control surfaces.
- Closure path: Manager dispatch and task state affect subsequent work. Owner moves change the task record and notify Michael to handle the revised commitment.
- Boundary reachability: The distributed prompts and office scheduler expose current facts to Michael. The owner UI routes moves and closure through the runtime.
- Why this is / is not agent-owned: Michael owns the discretionary manager branch. The owner's task-board action exercises separate legitimate current control.
- Evidence: [src/main/hive.ts](https://github.com/agentvivekkumar/dontbemichael/blob/386ca65d09f00b1b89fdcaf94e05ee29dbec70f9/src/main/hive.ts#L407-L428), [src/main/hive.ts](https://github.com/agentvivekkumar/dontbemichael/blob/386ca65d09f00b1b89fdcaf94e05ee29dbec70f9/src/main/hive.ts#L2254-L2258), [src/main/hive.ts](https://github.com/agentvivekkumar/dontbemichael/blob/386ca65d09f00b1b89fdcaf94e05ee29dbec70f9/src/main/hive.ts#L4194-L4232), [src/main/index.ts](https://github.com/agentvivekkumar/dontbemichael/blob/386ca65d09f00b1b89fdcaf94e05ee29dbec70f9/src/main/index.ts#L2715-L2738), [src/main/index.ts](https://github.com/agentvivekkumar/dontbemichael/blob/386ca65d09f00b1b89fdcaf94e05ee29dbec70f9/src/main/index.ts#L5616-L5631)
- Basis: structural
- Confidence: medium
- Caveats: This grade concerns the business-office scope and native current commitment controls.
- Whole-system current view: Fleet activity, task and assignee status, roster and operating budget indicators across the office.
- Current-control decision scope: Choose allocation or replacement of workers for open obligations and follow through on their state. The owner can end or reopen commitments.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Michael agent | Live fleet or task-board change, worker blockage | Manager assigns, reroutes or changes the commitment on the board and returns an instruction into worker operation | [Live manager contract](https://github.com/agentvivekkumar/dontbemichael/blob/386ca65d09f00b1b89fdcaf94e05ee29dbec70f9/src/main/hive.ts#L2254-L2258) |
| Parent (`P`) | Business owner | Portfolio review, task error or need to stop an obligation | UI persists the new state and relays its reason to Michael for office follow-through | [Owner task move](https://github.com/agentvivekkumar/dontbemichael/blob/386ca65d09f00b1b89fdcaf94e05ee29dbec70f9/src/main/hive.ts#L4194-L4232) |

## S3* — Complementary audit

- State: A
- Function: Cross-check a worker's declared outgoing promises against the actual dispatched text and track only surviving obligations.
- Disturbance / variety regulated: An approved or edited email can omit an item in the worker's proposed list of follow-up promises.
- Decisive decision or feedback right: Disregard a declared promise absent from the sent artifact and register or amend the actual follow-up obligation.
- Decision owner: Michael, in a separate manager session from the sender.
- Supporting / enforcement mechanisms: Mail service completion, post-send handoff, actual sent text and source link, work ledger.
- Closure path: The app calls Michael with the list and the actual as-sent subject/body. Michael checks it and files or adjusts only substantiated follow-up cards for subsequent operation.
- Boundary reachability: The standard native mail send path invokes the promise receipt when promises were supplied and a message was sent.
- Why this is / is not agent-owned: Michael judges the claim using the independently returned service-side artifact and can change subsequent follow-up.
- Evidence: [src/main/mail.ts](https://github.com/agentvivekkumar/dontbemichael/blob/386ca65d09f00b1b89fdcaf94e05ee29dbec70f9/src/main/mail.ts#L1786-L1796), [src/main/mail.ts](https://github.com/agentvivekkumar/dontbemichael/blob/386ca65d09f00b1b89fdcaf94e05ee29dbec70f9/src/main/mail.ts#L1989-L1997), [src/main/mailApprovals.ts](https://github.com/agentvivekkumar/dontbemichael/blob/386ca65d09f00b1b89fdcaf94e05ee29dbec70f9/src/main/mailApprovals.ts#L368-L377), [src/shared/mailProposals.ts](https://github.com/agentvivekkumar/dontbemichael/blob/386ca65d09f00b1b89fdcaf94e05ee29dbec70f9/src/shared/mailProposals.ts#L455-L473)
- Basis: structural
- Confidence: medium
- Caveats: The as-sent text given in this view is bounded to 4,000 characters. The scope is declared promises on integrated sends.
- Claim being audited: The worker's separate list of promises that the dispatched email allegedly made.
- Ordinary reporting path: Worker send/proposal metadata includes the claimed promise list, alongside normal agent task reporting.
- Complementary access path: The broker forwards exact as-sent text and a provider-side message link from successful delivery. The approved text can incorporate owner edits.
- Independence boundary: Separate Michael session adjudicates the worker's list using the broker-supplied send payload.
- Who acts on findings: Michael drops unsupported lines and creates or folds verified follow-ups into assigned tasks.

## S4 — Outside-and-then intelligence

- State: P
- Function: Develop and select prospective changes to model/cadence capability for the business office.
- Disturbance / variety regulated: The office faces changing demand, external model capabilities/prices and observed cost or outcome differences.
- Decisive decision or feedback right: Accept a candidate model/cadence change surfaced from observed work and the currently offered model ladder.
- Decision owner: Business owner makes the adoption decision. Pulse computes and presents alternatives.
- Supporting / enforcement mechanisms: Prospective model-tier comparison, outcome and usage telemetry, advice UI and configuration application.
- Closure path: Owner Apply sends the selected option to S3 capability. A configured schedule changes future dispatch or the selected model is applied and recorded for later runs.
- Boundary reachability: The installed Pulse service generates options and the owner IPC exposes adoption.
- Why this is / is not agent-owned: The prospective alternative is proposed in product and the returned owner decision changes office capability.
- Evidence: [src/shared/teamAdvice.ts](https://github.com/agentvivekkumar/dontbemichael/blob/386ca65d09f00b1b89fdcaf94e05ee29dbec70f9/src/shared/teamAdvice.ts#L79-L117), [src/shared/teamAdvice.ts](https://github.com/agentvivekkumar/dontbemichael/blob/386ca65d09f00b1b89fdcaf94e05ee29dbec70f9/src/shared/teamAdvice.ts#L201-L233), [src/main/pulse.ts](https://github.com/agentvivekkumar/dontbemichael/blob/386ca65d09f00b1b89fdcaf94e05ee29dbec70f9/src/main/pulse.ts#L216-L251), [src/main/pulse.ts](https://github.com/agentvivekkumar/dontbemichael/blob/386ca65d09f00b1b89fdcaf94e05ee29dbec70f9/src/main/pulse.ts#L553-L599), [src/main/index.ts](https://github.com/agentvivekkumar/dontbemichael/blob/386ca65d09f00b1b89fdcaf94e05ee29dbec70f9/src/main/index.ts#L6529-L6536)
- Basis: structural
- Confidence: medium
- Caveats: The model includes evidence thresholds and supports dismissing advice.
- External distinction: Available provider model tiers and their cost/capability trade-offs relative to the business's operating requirements.
- Future / prospective distinction: A proposed model tier or schedule changes costs and expected capability of future work.
- Adaptation option generated: Move the work to a cheaper or stronger supplied tier, or change run frequency under observed demand.
- Path back into current capability / S3: The owner's apply decision updates the eligible model or schedule and is recorded by the service.

## S5 — Policy and identity

- State: P
- Function: Set policy for which categories of external mail the office can authorize without further owner consent.
- Disturbance / variety regulated: Recurring sends can be approved consistently while other messages need owner review and business risk differs by content.
- Decisive decision or feedback right: Grant or revoke a prospective standing send authority for a named kind, agent and mailbox.
- Decision owner: Business owner decides the external authority boundary. The worker can propose it and the runtime checks and enforces it.
- Supporting / enforcement mechanisms: Needs you offer, persisted standing rules, owner IPC, send-time checker and revocation.
- Closure path: A standing authorization changes the approval route for future matching messages. Revocation returns future sends to owner review and notifies the agent.
- Boundary reachability: The standard mailbox UI and native broker wire proposal, owned policy choice and enforcement.
- Why this is / is not agent-owned: The consequential transfer of decision authority remains with the business owner.
- Evidence: [README.md](https://github.com/agentvivekkumar/dontbemichael/blob/386ca65d09f00b1b89fdcaf94e05ee29dbec70f9/README.md#L106-L120), [src/main/mailApprovals.ts](https://github.com/agentvivekkumar/dontbemichael/blob/386ca65d09f00b1b89fdcaf94e05ee29dbec70f9/src/main/mailApprovals.ts#L389-L438), [src/main/mailApprovals.ts](https://github.com/agentvivekkumar/dontbemichael/blob/386ca65d09f00b1b89fdcaf94e05ee29dbec70f9/src/main/mailApprovals.ts#L192-L202), [src/main/mail.ts](https://github.com/agentvivekkumar/dontbemichael/blob/386ca65d09f00b1b89fdcaf94e05ee29dbec70f9/src/main/mail.ts#L1999-L2035), [src/main/mail.ts](https://github.com/agentvivekkumar/dontbemichael/blob/386ca65d09f00b1b89fdcaf94e05ee29dbec70f9/src/main/mail.ts#L2050-L2082), [src/main/index.ts](https://github.com/agentvivekkumar/dontbemichael/blob/386ca65d09f00b1b89fdcaf94e05ee29dbec70f9/src/main/index.ts#L6783-L6791)
- Basis: structural
- Confidence: medium
- Caveats: The evidence covers durable authorization for a recurring external communication category.
- Identity / ultimate-policy issue: Whether the office may communicate in a recurring external category as the business without asking on each instance.
- Ultimate authority in each claimed mode: The business owner grants, declines or revokes a scope. Michael and members cannot extend it on their own.
- Return-to-operation path: Stored scope and validation change how later sends are authorized, with feedback to the member and ordinary review on mismatch or revocation.

## Recursion

The office coordinates persistent roles with independent folders and sessions. Michael has an office-level mandate and can still perform small operational tasks. Individual tasks and external service accounts sit at different recursion levels.

## Variety and escalation

Peer assignment attempts are redirected. Blocked work and out-of-scope requests enter the board. Owner responses and manager choices then return to active agent sessions.

## Evidence gaps

Static assessment of the frozen packaged source. Mail, model providers and owner workflows were not executed. Grades apply to the supplied configuration paths and depend on configured accounts and permissions.
