---
harness_id: franco
project_name: Franco
repository: https://github.com/GortexAI/franco
review_ref: 03562ef1d2d27f4832a60132511b8a65c21f8d4f
reviewed_at: 2026-12-06
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: C
autonomy_s3: P
autonomy_s3_star: C
autonomy_s4: P
autonomy_s5: —
---

# Franco

## Review boundary

- System in focus: One self-hosted Franco outbound project with mailbox workflow and configured campaigns.
- Purpose and identity: Research contacts, stage campaign messages and handle replies under owner-set operating rules.
- Relevant environment: Project operator, recipient and mailbox environment, public product and account sources, configured model and mail services.
- Standard-distribution boundary: Installed Python package, CLI, dashboard, SQLite state, training command, heartbeat, writer, sender and reply handler.
- Credited operating / distribution surfaces: Native outbox approvals, campaign preview, independent pre-send checks, mailbox result handling and the optional website trainer.
- Adjacent first-party surfaces excluded from ownership: Development CI and test fixtures, model/transport provider internals and organizational legal authority outside the deployment.
- First-party operating / deployment modes considered: Generated and Raad model-backed modes, approved templates, supervised and autopilot flows, native mail and supported external transport, and explicit train/reload mode.
- Recursion level: One outbound project with multiple campaigns and operational lanes.
- Reviewed revision: 03562ef1d2d27f4832a60132511b8a65c21f8d4f
- Observation date: 2026-12-06
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Franco starts model-backed and deterministic roles around a shared database. The heartbeat separates mailbox observation from sending, and the dashboard exposes the current queue and campaign preview states. [franco/main.py](https://github.com/GortexAI/franco/blob/03562ef1d2d27f4832a60132511b8a65c21f8d4f/franco/main.py#L158-L197), [franco/main.py](https://github.com/GortexAI/franco/blob/03562ef1d2d27f4832a60132511b8a65c21f8d4f/franco/main.py#L254-L319), [franco/dashboard.py](https://github.com/GortexAI/franco/blob/03562ef1d2d27f4832a60132511b8a65c21f8d4f/franco/dashboard.py#L742-L761), [README.md](https://github.com/GortexAI/franco/blob/03562ef1d2d27f4832a60132511b8a65c21f8d4f/README.md#L101-L116)

## Operational model

Writer and reply handler can make model-backed task decisions. The sender checks and applies stored execution constraints. The operator owns campaign sign-off and can pause sending across active work. [franco/agents/writer.py](https://github.com/GortexAI/franco/blob/03562ef1d2d27f4832a60132511b8a65c21f8d4f/franco/agents/writer.py#L145-L187), [franco/agents/handler.py](https://github.com/GortexAI/franco/blob/03562ef1d2d27f4832a60132511b8a65c21f8d4f/franco/agents/handler.py#L242-L293), [franco/agents/sender.py](https://github.com/GortexAI/franco/blob/03562ef1d2d27f4832a60132511b8a65c21f8d4f/franco/agents/sender.py#L432-L477), [franco/dashboard.py](https://github.com/GortexAI/franco/blob/03562ef1d2d27f4832a60132511b8a65c21f8d4f/franco/dashboard.py#L835-L861), [franco/dashboard.py](https://github.com/GortexAI/franco/blob/03562ef1d2d27f4832a60132511b8a65c21f8d4f/franco/dashboard.py#L1013-L1049)

## S1 — Operations

- State: A
- Function: Draft campaign material and handle recipient replies in supported model-backed modes.
- Disturbance / variety regulated: Account evidence, conversation state, incoming intent and runtime tool results.
- Decisive decision or feedback right: Choose the message and response treatment for a particular account or conversation.
- Decision owner: Configured model operating through the packaged writer and reply handler.
- Supporting / enforcement mechanisms: Heartbeat, providers, SQLite, templates and optional human review.
- Closure path: Draft choices produce stored campaigns or outbox drafts. Inbound replies update live conversation state and affect the next action.
- Boundary reachability: The default heartbeat initializes the native role code and dispatches actual configured model work.
- Why this is / is not agent-owned: The model decides content and qualifying on-thread judgments. Sending and safety gates are runtime/operator functions.
- Evidence: [README.md](https://github.com/GortexAI/franco/blob/03562ef1d2d27f4832a60132511b8a65c21f8d4f/README.md#L101-L119), [franco/main.py](https://github.com/GortexAI/franco/blob/03562ef1d2d27f4832a60132511b8a65c21f8d4f/franco/main.py#L167-L197), [franco/agents/writer.py](https://github.com/GortexAI/franco/blob/03562ef1d2d27f4832a60132511b8a65c21f8d4f/franco/agents/writer.py#L145-L187), [franco/agents/handler.py](https://github.com/GortexAI/franco/blob/03562ef1d2d27f4832a60132511b8a65c21f8d4f/franco/agents/handler.py#L248-L314), [franco/agents/handler.py](https://github.com/GortexAI/franco/blob/03562ef1d2d27f4832a60132511b8a65c21f8d4f/franco/agents/handler.py#L604-L633)
- Basis: structural
- Confidence: medium
- Caveats: The approved-template branch is deterministic and does not provide the model ownership witness.

## S2 — Coordination

- State: C
- Function: Coordinate open conversation work and concurrent campaign commitments for the same account.
- Disturbance / variety regulated: A follow-up from a campaign can conflict with a human reply already handled through another lane or contact.
- Decisive decision or feedback right: Give the newly observed conversation state precedence over scheduled outreach and hold unverified dispatch.
- Decision owner: Operator-composed rules are applied by the native handler/heartbeat and sender. The decisive ordering and suppression are fixed.
- Supporting / enforcement mechanisms: Account cancellation, durable status, explicit two-phase heartbeat and send-time check.
- Closure path: Handler state cancels existing queued items. Sender rechecks other contacts' state. Read failure holds the send phase.
- Boundary reachability: The native mail heartbeat invokes the reply handling barrier before draining approved items.
- Why this is / is not agent-owned: The relationship targets a concrete cross-lane conflict. It supplies event and disposition hooks without an autonomous coordination policy owner.
- Evidence: [franco/main.py](https://github.com/GortexAI/franco/blob/03562ef1d2d27f4832a60132511b8a65c21f8d4f/franco/main.py#L280-L319), [franco/agents/handler.py](https://github.com/GortexAI/franco/blob/03562ef1d2d27f4832a60132511b8a65c21f8d4f/franco/agents/handler.py#L249-L293), [franco/agents/sender.py](https://github.com/GortexAI/franco/blob/03562ef1d2d27f4832a60132511b8a65c21f8d4f/franco/agents/sender.py#L432-L465), [franco/agents/sender.py](https://github.com/GortexAI/franco/blob/03562ef1d2d27f4832a60132511b8a65c21f8d4f/franco/agents/sender.py#L549-L559)
- Basis: structural
- Confidence: medium
- Caveats: The documented barrier is credited for the native outbox mode.

- Distinct S1 units: Separate campaign drafting/outreach and model-backed inbound conversation work.
- Inter-S1 disturbance: A still-queued sequence for an account interferes with active reply handling, including another contact at the same account.
- Attenuating coordination relation: Process replies first, cancel account steps and defer sending if mailbox handling did not succeed.
- Feedback into subsequent S1 behaviour: Account/recipient statuses and cancellation stop the outgoing lane's stale work in later cycles.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The readiness barrier and cancellation are explicitly conditioned on interference between inbound conversation and outbound commitments.

## S3 — Inside-and-now control

- State: P
- Function: Control current campaign commitments in the deployed outbound project.
- Disturbance / variety regulated: Pending reviews, approved sends, preview blockers and operational failures compete for operator attention.
- Decisive decision or feedback right: Choose which campaigns advance, reopen a campaign, or pause/resume current project-wide sending.
- Decision owner: Operator responsible for the mailbox and outbound project.
- Supporting / enforcement mechanisms: Dashboard outbox and current views, preview sign-offs, persistent kill switch and approval enforcement.
- Closure path: The next writer/sender decisions read stored campaign or pause state, holding or releasing current work.
- Boundary reachability: Dashboard and CLI ship these controls and the native sender consumes them.
- Why this is / is not agent-owned: The heartbeat chooses next steps with fixed priorities. The operator makes discretionary decisions about real current commitments.
- Evidence: [franco/dashboard.py](https://github.com/GortexAI/franco/blob/03562ef1d2d27f4832a60132511b8a65c21f8d4f/franco/dashboard.py#L742-L761), [franco/dashboard.py](https://github.com/GortexAI/franco/blob/03562ef1d2d27f4832a60132511b8a65c21f8d4f/franco/dashboard.py#L835-L861), [franco/dashboard.py](https://github.com/GortexAI/franco/blob/03562ef1d2d27f4832a60132511b8a65c21f8d4f/franco/dashboard.py#L1013-L1049), [franco/agents/sender.py](https://github.com/GortexAI/franco/blob/03562ef1d2d27f4832a60132511b8a65c21f8d4f/franco/agents/sender.py#L327-L350), [franco/agents/sender.py](https://github.com/GortexAI/franco/blob/03562ef1d2d27f4832a60132511b8a65c21f8d4f/franco/agents/sender.py#L467-L477)
- Basis: structural
- Confidence: medium
- Caveats: Manual oversight is credited for the native outbox operating mode.

- Whole-system current view: Dashboard supplies project queue, active previews, approved and recent sent/failed items, and current pause/autopilot state.
- Current-control decision scope: Operator can reopen/approve campaign commitments and pause or release delivery across the active project.

## S3* — Complementary audit

- State: C
- Function: Inspect actual native outbox artifacts before delivery against configured checks and persisted recipient evidence.
- Disturbance / variety regulated: A draft can be incorrectly rendered or disagree with the actual recipient/deliverability record.
- Decisive decision or feedback right: Determine which supplied policy tests qualify the current artifact and disposition exceptions.
- Decision owner: Operator defines options and prohibited claims; the independent sender-side verifier evaluates the configured predicates.
- Supporting / enforcement mechanisms: Outbox row read, separate prospect read, deterministic check reasons, and failed outcome display.
- Closure path: A rejected artifact is recorded as failed before transport. The operator sees the failure in the dashboard.
- Boundary reachability: The native sender reads persisted artifacts and invokes the built-in verifier even when using autopilot.
- Why this is / is not agent-owned: The verifier is independent of the model's completion claim. Applicable checks depend on supplied criteria; there is no audit model choosing the verdict.
- Evidence: [franco/gate.py](https://github.com/GortexAI/franco/blob/03562ef1d2d27f4832a60132511b8a65c21f8d4f/franco/gate.py#L49-L121), [franco/agents/sender.py](https://github.com/GortexAI/franco/blob/03562ef1d2d27f4832a60132511b8a65c21f8d4f/franco/agents/sender.py#L516-L575), [franco/dashboard.py](https://github.com/GortexAI/franco/blob/03562ef1d2d27f4832a60132511b8a65c21f8d4f/franco/dashboard.py#L742-L761)
- Basis: structural
- Confidence: medium
- Caveats: The audit is limited to evidenced predicates. It does not independently verify every factual claim or establish legal compliance.

- Claim being audited: The actual rendered output and intended recipient meet configured pre-delivery checks.
- Ordinary reporting path: Writer or handler stores a draft and related rationale.
- Complementary access path: The sender reads the actual queued subject/body and retrieves the prospect record for comparison.
- Independence boundary: The gate uses stored evidence and configured checks outside the producer's model turn.
- Who acts on findings: The sender blocks delivery and records reasons. The operator can inspect resulting failed items.

## S4 — Outside-and-then intelligence

- State: P
- Function: Prepare and adopt a durable change to the outreach repertoire for later campaigns.
- Disturbance / variety regulated: Public product information, prospective customer fit and competitive distinctions change.
- Decisive decision or feedback right: Choose whether to use or revise the generated project targeting and operating resource set before the next run.
- Decision owner: Project operator decides activation in the documented train, review and run mode.
- Supporting / enforcement mechanisms: Site extraction and model-based synthesis, generated local config and knowledge files, and standard configuration/skill loaders.
- Closure path: The chosen config and generated skills change the inputs of future scouting, writing and reply handling under the operator's next launch.
- Boundary reachability: The installed train command writes into paths consumed by the ordinary project runner and skill loader.
- Why this is / is not agent-owned: The training model generates options and default resources. The operator's activation and review determine the adopted operating configuration.
- Evidence: [franco/trainer.py](https://github.com/GortexAI/franco/blob/03562ef1d2d27f4832a60132511b8a65c21f8d4f/franco/trainer.py#L332-L386), [franco/trainer.py](https://github.com/GortexAI/franco/blob/03562ef1d2d27f4832a60132511b8a65c21f8d4f/franco/trainer.py#L393-L443), [franco/config.py](https://github.com/GortexAI/franco/blob/03562ef1d2d27f4832a60132511b8a65c21f8d4f/franco/config.py#L566-L590), [franco/main.py](https://github.com/GortexAI/franco/blob/03562ef1d2d27f4832a60132511b8a65c21f8d4f/franco/main.py#L158-L197), [franco/brain.py](https://github.com/GortexAI/franco/blob/03562ef1d2d27f4832a60132511b8a65c21f8d4f/franco/brain.py#L654-L699)
- Basis: structural
- Confidence: medium
- Caveats: The reporting agent also produces suggestions. No automatic decision path takes its report and actuates a change during the heartbeat.

- External distinction: Product site signals, buyer fit and comparative market information from the explicit training run.
- Future / prospective distinction: Profile and knowledge artifacts govern later campaigns beyond the current contact.
- Adaptation option generated: A regenerable local project profile, persona assumptions and reusable operating knowledge.
- Path back into current capability / S3: The owner reviews or adjusts the output and starts the project under the chosen config. The same runner and role prompts consume the new inputs.

## S5 — Policy and identity

- State: —
- Function: No supplied ultimate-purpose or policy adjudication route established at the project recursion.
- Disturbance / variety regulated: Threats and objections may require decisions beyond delivery operations.
- Decisive decision or feedback right: The supported escalation flags an instance for an outside human decision. Configuration encodes standing rules.
- Decision owner: Operator and potentially outside authorities own underlying policy, outside any evidenced endogenous adjudication loop.
- Supporting / enforcement mechanisms: Needs-human state, escalation action log, suppression and configured review rules.
- Closure path: Contacts are held or suppressed under preset policy; the escalation records the case.
- Boundary reachability: The reply handler and project settings expose these mechanisms.
- Why this is / is not agent-owned: Scoped compliance checks and escalation signals do not establish authoritative policy return and adoption.
- Evidence: [franco/agents/handler.py](https://github.com/GortexAI/franco/blob/03562ef1d2d27f4832a60132511b8a65c21f8d4f/franco/agents/handler.py#L332-L370), [franco/agents/sender.py](https://github.com/GortexAI/franco/blob/03562ef1d2d27f4832a60132511b8a65c21f8d4f/franco/agents/sender.py#L432-L477), [franco/state.py](https://github.com/GortexAI/franco/blob/03562ef1d2d27f4832a60132511b8a65c21f8d4f/franco/state.py#L1690-L1717), [franco/dashboard.py](https://github.com/GortexAI/franco/blob/03562ef1d2d27f4832a60132511b8a65c21f8d4f/franco/dashboard.py#L1013-L1049)
- Basis: structural
- Confidence: medium
- Caveats: An external operator can revise organizational policy independently.

### Absence scope

- Surfaces inspected: Reply escalation, preview and autopilot, suppression and policy settings, and explicit training output.
- Plausible first-party paths checked: Checked whether escalations bring a policy dispute to legitimate authority and return a durable authoritative disposition to the running project.
- Why no material first-party path remains: Escalations log a case for human attention. The reviewed implementation supplies no governing policy decision return workflow.

## Recursion

The project includes separate writing and conversation work with a shared sender, outbox and operator control surface. Provider services and the owner's broader policy process remain environmental.

## Variety and escalation

Inbound replies, unresolved mailbox reads, rejected outbox items and campaign preview decisions change what later cycles stage or send.

## Evidence gaps

Pinned static source only. No emails, model calls, site crawls or deliverability tests were performed. The verdict does not certify compliance or objection handling.
