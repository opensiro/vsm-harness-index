---
harness_id: hermit
project_name: Hermit
repository: https://github.com/DojoCodingLabs/hermit
review_ref: 97b5d3678dd3b94187a0aa367a618d4edcb48cda
reviewed_at: 2026-12-11
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: C
autonomy_s3: P
autonomy_s3_star: —
autonomy_s4: P
autonomy_s5: P
---
# Hermit

## Review boundary

- System in focus: Hermit’s on-device installation, bot roster, attended and unattended agent sessions and local device owner.
- Purpose and identity: Perform personal information, messaging, calendar and similar work locally under explicit permissions.
- Relevant environment: Android handset, device owner, connected applications and external source/API services.
- Standard-distribution boundary: First-party mobile runtime, cage, operating agent loops, handoffs, routines, local ledger, and connector onboarding.
- Credited operating / distribution surfaces: Supported Android execution, model-backed bots, bot roster and policy UI, handoff and wake paths, and connector installation.
- Adjacent first-party surfaces excluded from ownership: Mac evaluation lab, benchmarks, UI preview fixtures, roadmap/Boost plans and external apps or models considered as component dependencies.
- First-party operating / deployment modes considered: Attended bot turns, handoff and scheduled alone turns, user-confirmed capability changes and per-bot permission modes.
- Recursion level: One device installation with separately scoped operational bots.
- Reviewed revision: 97b5d3678dd3b94187a0aa367a618d4edcb48cda
- Observation date: 2026-12-11
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

An Android app composes the TypeScript runtime, local model, bot roster, signed activity store, skills, approval cage and unattended wakes. A turn gets a bot-specific menu, persona, grants and sources. External sources and operations pass through explicit connectors; app controls manage the durable bot population and callable capabilities. [docs/architecture.md:42–65](https://github.com/DojoCodingLabs/hermit/blob/97b5d3678dd3b94187a0aa367a618d4edcb48cda/docs/architecture.md#L42-L65), [packages/runtime/src/hermit.ts:976–1000](https://github.com/DojoCodingLabs/hermit/blob/97b5d3678dd3b94187a0aa367a618d4edcb48cda/packages/runtime/src/hermit.ts#L976-L1000), [packages/runtime/src/hermit.ts:1639–1657](https://github.com/DojoCodingLabs/hermit/blob/97b5d3678dd3b94187a0aa367a618d4edcb48cda/packages/runtime/src/hermit.ts#L1639-L1657), [packages/runtime/src/bots-wake.ts:81–111](https://github.com/DojoCodingLabs/hermit/blob/97b5d3678dd3b94187a0aa367a618d4edcb48cda/packages/runtime/src/bots-wake.ts#L81-L111)

## Operational model

The model can choose and parameterize a typed skill in an attended or alone turn. The cage determines whether the operation can proceed and the runtime feeds the actual result back. Separate bot sessions can accept bounded handoffs, report results and run authorized recurring jobs. The owner manages portfolio intervention, available tools and standing permissions.

## S1 — Operations

- State: A
- Function: Read, organize and act on personal information and approved device workflows.
- Disturbance / variety regulated: Ambiguous natural-language tasks, uncertain external content, tool outcomes and bot-specific capability scopes.
- Decisive decision or feedback right: Choose the next skill and its task-dependent parameters; revise after tool feedback.
- Decision owner: The model for the acting bot’s attended or alone turn.
- Supporting / enforcement mechanisms: Router, typed skills, deterministic argument normalization, cage, device adapters and exact-action approvals.
- Closure path: The first-party turn executes allowed skills and returns outcome or denial into the loop or final response. A delegated alone turn returns its underlying result to the sender’s chat.
- Boundary reachability: Mobile runtime wires both ordinary turns and isolated received handoffs to model-backed execution and bot-specific skills.
- Why this is / is not agent-owned: The cage limits possible actions and owns no general user-task judgment. The model still owns skill selection and response within that scope.
- Evidence: [packages/agent/src/loop.ts:320–367](https://github.com/DojoCodingLabs/hermit/blob/97b5d3678dd3b94187a0aa367a618d4edcb48cda/packages/agent/src/loop.ts#L320-L367), [packages/agent/src/loop.ts:571–610](https://github.com/DojoCodingLabs/hermit/blob/97b5d3678dd3b94187a0aa367a618d4edcb48cda/packages/agent/src/loop.ts#L571-L610), [packages/agent/src/loop.ts:615–682](https://github.com/DojoCodingLabs/hermit/blob/97b5d3678dd3b94187a0aa367a618d4edcb48cda/packages/agent/src/loop.ts#L615-L682), [packages/runtime/src/hermit.ts:1640–1661](https://github.com/DojoCodingLabs/hermit/blob/97b5d3678dd3b94187a0aa367a618d4edcb48cda/packages/runtime/src/hermit.ts#L1640-L1661), [packages/runtime/src/handoffs.ts:424–477](https://github.com/DojoCodingLabs/hermit/blob/97b5d3678dd3b94187a0aa367a618d4edcb48cda/packages/runtime/src/handoffs.ts#L424-L477)
- Basis: structural
- Confidence: high
- Caveats: Scope includes readings and allowed operations. Expensive or sensitive effects can remain user-approved.

## S2 — Coordination

- State: C
- Function: Prevent agent-to-agent task exchanges from amplifying into recursive messages and unnecessary repeated work.
- Disturbance / variety regulated: A recipient can start a new handoff to the sender of its current request or extend a chain beyond the allowed hop count.
- Decisive decision or feedback right: Choose a legitimate reply, alternate route or stop when a handoff would interfere with ongoing work.
- Decision owner: First-party task-specific guards enforce exact restrictions. The route back into coordination is exposed to the bot and owner; a general autonomous arbitration role is not established.
- Supporting / enforcement mechanisms: Source/target resolution, recorded handoff context, one-reply rule, chain cap, direct reply operation and notice.
- Closure path: The invalid handoff is rejected before enqueueing and the caller receives a specific reason. The reply path completes the correct original task, returns the answer or silence, and the cap can be surfaced to the coordinator’s chat.
- Boundary reachability: The bot turn’s bus tools are bound to a concrete received task for reply. The anti-loop guard runs in the ordinary handoff path.
- Distinct S1 units: Separate bot IDs, grants, notes and model turns perform independently scoped tasks.
- Inter-S1 disturbance: A receiver creating a second task for its sender can make a ping-pong chain instead of answering work that is already in progress.
- Attenuating coordination relation: Causal receiver/sender identity check and hop cap constrain the live chain; the receiver gets a reply operation bound to the existing task.
- Feedback into subsequent S1 behaviour: Specific refusal or result returns to the responsible bot/chat and an authorized actor can answer the existing task or stop the chain.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The test is based on the sender relationship of an active request and the accumulated chain, specifically preventing reciprocal or unbounded work.
- Why this is / is not agent-owned: Model-owned task routing exists; the witnessed anti-oscillation decision is fixed and its follow-up path exposed. Independent automatic arbitration beyond the fixed guard is not evidenced.
- Evidence: [packages/runtime/src/hermit.ts:976–999](https://github.com/DojoCodingLabs/hermit/blob/97b5d3678dd3b94187a0aa367a618d4edcb48cda/packages/runtime/src/hermit.ts#L976-L999), [packages/runtime/src/handoffs.ts:48–67](https://github.com/DojoCodingLabs/hermit/blob/97b5d3678dd3b94187a0aa367a618d4edcb48cda/packages/runtime/src/handoffs.ts#L48-L67), [packages/runtime/src/handoffs.ts:232–270](https://github.com/DojoCodingLabs/hermit/blob/97b5d3678dd3b94187a0aa367a618d4edcb48cda/packages/runtime/src/handoffs.ts#L232-L270), [packages/runtime/src/handoffs.ts:295–325](https://github.com/DojoCodingLabs/hermit/blob/97b5d3678dd3b94187a0aa367a618d4edcb48cda/packages/runtime/src/handoffs.ts#L295-L325)
- Basis: structural
- Confidence: high
- Caveats: This grade covers handoffs. Group chat speaker sequencing alone contributes no S2 witness.

## S3 — Inside-and-now control

- State: P
- Function: Regulate delivery commitments and limited resources across currently running or waiting bots.
- Disturbance / variety regulated: Current work accumulates in handoff queues, a recipient reaches its run budget, or the owner needs to stop pending delegation.
- Decisive decision or feedback right: Use current roster and waiting state to decide whether to retain, expedite, or stop pending handoff activity.
- Decision owner: The human device owner through the app’s handoff controls.
- Supporting / enforcement mechanisms: Roster status, waiting notices, metered daily budget, shared wake lock, book-kept task states and chat notices.
- Closure path: An owner intervention can disable messaging, cancel all submitted jobs and refuse renewed delegation, or explicitly release a recipient’s queued work against the routine budget. Subsequent wake and execution see the changed status.
- Boundary reachability: The mobile Settings switch invokes the installed runtime handoff controller. Waiting status and user-invoked execution act on the same live queue.
- Whole-system current view: Roster and Activity expose the bot installation’s needs-OK/results/running state. Folded handoff histories and waiting notices expose blocked load.
- Current-control decision scope: Release waiting per-bot commitments or cancel queued handoff work across the roster and stop new submissions.
- Why this is / is not agent-owned: Wake scheduling and quotas enforce selected constraints; the phone owner decides intervention over the current portfolio. Task dispatch alone does not establish an agent-owned portfolio decision.
- Evidence: [packages/runtime/src/bots.ts:231–251](https://github.com/DojoCodingLabs/hermit/blob/97b5d3678dd3b94187a0aa367a618d4edcb48cda/packages/runtime/src/bots.ts#L231-L251), [apps/mobile/src/app/settings.tsx:163–181](https://github.com/DojoCodingLabs/hermit/blob/97b5d3678dd3b94187a0aa367a618d4edcb48cda/apps/mobile/src/app/settings.tsx#L163-L181), [packages/runtime/src/handoffs.ts:341–371](https://github.com/DojoCodingLabs/hermit/blob/97b5d3678dd3b94187a0aa367a618d4edcb48cda/packages/runtime/src/handoffs.ts#L341-L371), [packages/runtime/src/handoffs.ts:393–422](https://github.com/DojoCodingLabs/hermit/blob/97b5d3678dd3b94187a0aa367a618d4edcb48cda/packages/runtime/src/handoffs.ts#L393-L422), [packages/runtime/src/bots-wake.ts:81–110](https://github.com/DojoCodingLabs/hermit/blob/97b5d3678dd3b94187a0aa367a618d4edcb48cda/packages/runtime/src/bots-wake.ts#L81-L110)
- Basis: structural
- Confidence: high
- Caveats: Control witness is the pending portfolio and shared delivery regime, rather than one action consent or an isolated kill button.

## S3* — Complementary audit

- State: —
- Function: Complementary audit of an operator or bot’s reported outcome was checked in the shipped installation.
- Disturbance / variety regulated: Potential misleading model reports or gaps in the monitoring record.
- Decisive decision or feedback right: No separate organizational actor or constructor independently tests the adequacy of the reported outcome and returns a corrective finding.
- Decision owner: The runtime records operations and verifies signatures and chain integrity. The owner can inspect the resulting record.
- Supporting / enforcement mechanisms: Typed execution outcomes, signed SQLite activity chain, activity view and clear gate, and quarantined read utilities.
- Closure path: Chain checks identify broken record integrity and preserve the log. They do not independently re-observe whether an operation actually achieved a claimed goal.
- Why this is / is not agent-owned: Signed provenance protects the ordinary activity record. Rechecking that record’s structure or verifying an approval payload is distinct from auditing operational reality.
- Evidence: [packages/runtime/src/hermit.ts:1864–1876](https://github.com/DojoCodingLabs/hermit/blob/97b5d3678dd3b94187a0aa367a618d4edcb48cda/packages/runtime/src/hermit.ts#L1864-L1876), [packages/runtime/src/hermit.ts:1924–1929](https://github.com/DojoCodingLabs/hermit/blob/97b5d3678dd3b94187a0aa367a618d4edcb48cda/packages/runtime/src/hermit.ts#L1924-L1929), [packages/cage/src/audit-log.ts:84–93](https://github.com/DojoCodingLabs/hermit/blob/97b5d3678dd3b94187a0aa367a618d4edcb48cda/packages/cage/src/audit-log.ts#L84-L93), [packages/agent/src/loop.ts:571–610](https://github.com/DojoCodingLabs/hermit/blob/97b5d3678dd3b94187a0aa367a618d4edcb48cda/packages/agent/src/loop.ts#L571-L610), [packages/runtime/src/hermit.ts:1300–1332](https://github.com/DojoCodingLabs/hermit/blob/97b5d3678dd3b94187a0aa367a618d4edcb48cda/packages/runtime/src/hermit.ts#L1300-L1332)
- Basis: structural
- Confidence: high
- Caveats: Pre-release evaluations and verification tools for an individual action are outside the complementary production-audit claim.

### Absence scope

- Surfaces inspected: Signed activity chain and view, approval verifier, isolated readers and turn outcome code.
- Plausible first-party paths checked: Independent direct read of a bot’s claimed result, audit disposition returning into current work, and user Activity controls.
- Why no material first-party path remains: Observed separate calls interpret source data or validate authorization/log integrity. No outcome-audit decision or corrective return path is supplied.

## S4 — Outside-and-then intelligence

- State: P
- Function: Add or alter reusable capabilities in response to an external service interface or durable new category of work.
- Disturbance / variety regulated: A user needs the installation to handle an external API that has no existing installed skill or a sustained new bot role.
- Decisive decision or feedback right: Choose whether to adopt a derived connector, which proposed operations to enable and how strongly to restrict them in future turns.
- Decision owner: The device owner, making the authorized adoption decision after reviewing the model-produced proposal and available probe result.
- Supporting / enforcement mechanisms: Constrained external API-document reader and draft engine, schema validation, test call, confirmed install and durable settings.
- Closure path: A reviewed connector definition is installed, then held/enabled connector operations are mapped to typed skills and made available to subsequent bot turns. Users can also authorize new bot roles and grants in the proposal flow.
- Boundary reachability: The supported mobile runtime wires connector draft, test and install ports to the user-facing flow and exposes the enabled definitions in future turn menus.
- External distinction: Documentation and observable behaviour of an external service expose operations absent from the current local tool menu.
- Future / prospective distinction: An installation decision provides a durable ability to use selected service operations in subsequent work.
- Adaptation option generated: A validated connector draft with candidate typed operations and adoption restrictions.
- Path back into current capability / S3: Owner-confirmed install writes the connector registry; the next turn derives held operations from the selected set.
- Why this is / is not agent-owned: The model generates an option from external evidence. Adoption and its durable scope are explicitly decided by the owner.
- Evidence: [packages/runtime/src/hermit.ts:828–874](https://github.com/DojoCodingLabs/hermit/blob/97b5d3678dd3b94187a0aa367a618d4edcb48cda/packages/runtime/src/hermit.ts#L828-L874), [packages/runtime/src/hermit.ts:930–952](https://github.com/DojoCodingLabs/hermit/blob/97b5d3678dd3b94187a0aa367a618d4edcb48cda/packages/runtime/src/hermit.ts#L930-L952), [packages/runtime/src/hermit.ts:2034–2048](https://github.com/DojoCodingLabs/hermit/blob/97b5d3678dd3b94187a0aa367a618d4edcb48cda/packages/runtime/src/hermit.ts#L2034-L2048), [packages/connectors/src/connect/installs.ts:234–282](https://github.com/DojoCodingLabs/hermit/blob/97b5d3678dd3b94187a0aa367a618d4edcb48cda/packages/connectors/src/connect/installs.ts#L234-L282), [packages/connectors/src/connect/installs.ts:287–348](https://github.com/DojoCodingLabs/hermit/blob/97b5d3678dd3b94187a0aa367a618d4edcb48cda/packages/connectors/src/connect/installs.ts#L287-L348), [packages/connectors/src/connect/installs.ts:376–402](https://github.com/DojoCodingLabs/hermit/blob/97b5d3678dd3b94187a0aa367a618d4edcb48cda/packages/connectors/src/connect/installs.ts#L376-L402)
- Basis: structural
- Confidence: high
- Caveats: This is the supported connector onboarding loop. Simple user-memory updates and the fixed night schedule are not used as S4 evidence.

## S5 — Policy and identity

- State: P
- Function: Govern the installation’s standing permission doctrine and the durable distribution of authority across the bot population.
- Disturbance / variety regulated: Different bots need different grants, allowed sources and autonomy modes; global defaults can conflict with bot-level policy.
- Decisive decision or feedback right: Choose the global mode and authorize durable grants or mode exceptions for specific bots.
- Decision owner: Legitimate device owner acting through user settings and, for widened authority, an explicit confirmation/fingerprint route.
- Supporting / enforcement mechanisms: Global and bot mode persistence, fixed permission hierarchy, confirmation before rights widen, capability filtering and signed attribution.
- Closure path: Authorized global or bot-specific policy is saved. The next turn loads persistent grants, effective mode and source policy and applies them to skill visibility and action authority.
- Boundary reachability: The installed owner UI changes policy through `modes` and bot settings, and the runtime reconstructs the authority envelope for each turn.
- Identity / ultimate-policy issue: Who has standing authority to act on behalf of the phone owner and with what default delegation, within the non-overridable product limits.
- Ultimate authority in each claimed mode: The device owner owns the choice of installed bot role and global/bot exception mode. The agent can propose a role but cannot make it authoritative.
- Return-to-operation path: Owned settings decision → durable mode/grants → turn-level menu and cage recomputation → subsequent effective authority.
- Why this is / is not agent-owned: One-off approval is an operational gate. The cited parent path redefines delegated authority across later sessions.
- Evidence: [packages/runtime/src/bots.ts:189–217](https://github.com/DojoCodingLabs/hermit/blob/97b5d3678dd3b94187a0aa367a618d4edcb48cda/packages/runtime/src/bots.ts#L189-L217), [packages/runtime/src/bots.ts:580–614](https://github.com/DojoCodingLabs/hermit/blob/97b5d3678dd3b94187a0aa367a618d4edcb48cda/packages/runtime/src/bots.ts#L580-L614), [packages/runtime/src/hermit.ts:976–1000](https://github.com/DojoCodingLabs/hermit/blob/97b5d3678dd3b94187a0aa367a618d4edcb48cda/packages/runtime/src/hermit.ts#L976-L1000), [packages/cage/src/modes.ts:126–160](https://github.com/DojoCodingLabs/hermit/blob/97b5d3678dd3b94187a0aa367a618d4edcb48cda/packages/cage/src/modes.ts#L126-L160), [apps/mobile/src/app/bot-settings.tsx:344–355](https://github.com/DojoCodingLabs/hermit/blob/97b5d3678dd3b94187a0aa367a618d4edcb48cda/apps/mobile/src/app/bot-settings.tsx#L344-L355)
- Basis: structural
- Confidence: high
- Caveats: Human parent of the local organization only. Fixed cage limitations and external service governance remain outside discretionary scope.

## Recursion

Bots have separate roles, grants, state, turns and task outcomes. Inter-bot relationships close at the roster level. A separately viable six-function organization inside each bot is not established.

## Variety and escalation

Typed tool selection, taint, source filtering and approval constrain external effects. Anti-loop work controls return scoped refusal to the handoff chain. The owner retains authority over durable capabilities and shared delivery.

## Evidence gaps

Static analysis of the frozen pre-alpha revision. Benchmarks were not rerun and phone/provider paths were not exercised. Independent outcome auditing and agent-owned whole-roster current control were not evidenced.
