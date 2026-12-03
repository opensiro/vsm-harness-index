---
harness_id: lasso
project_name: Lasso
repository: https://github.com/elanmed/lasso
review_ref: b8f2a21a3f48b7637f0682eb99f222d5a0781b9a
reviewed_at: 2026-12-02
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: —
autonomy_s3: A
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---

# Lasso

## Review boundary

- System in focus: One Lasso task installation with a top-level session and its supervised child sessions.
- Purpose and identity: Terminal agent for user-directed workspace and research tasks.
- Relevant environment: User, working tree, external models, shell, MCP servers and remote information.
- Standard-distribution boundary: Installed CLI, model turn, shell and mail tools, supervisor and storage.
- Credited operating / distribution surfaces: Interactive, oneshot and listen modes; built-in tools and prompts.
- Adjacent first-party surfaces excluded from ownership: Repository-local .lasso review prompt, scratch designs, tests and maintainer governance.
- First-party operating / deployment modes considered: Independent task session, supervised multi-session task, read-only child and interactive steering.
- Recursion level: One top-level session and supervised task group.
- Reviewed revision: b8f2a21a3f48b7637f0682eb99f222d5a0781b9a
- Observation date: 2026-12-02
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The model turn uses native shell, resource, skill and session tools. A parent launches an independent listen-mode process with a task and selected model; mail is persisted and injected at step boundaries. Process output and liveness are separately visible. [src/turn.ts L40-L165](https://github.com/elanmed/lasso/blob/b8f2a21a3f48b7637f0682eb99f222d5a0781b9a/src/turn.ts#L40-L165); [src/subagents.ts L13-L51](https://github.com/elanmed/lasso/blob/b8f2a21a3f48b7637f0682eb99f222d5a0781b9a/src/subagents.ts#L13-L51); [src/inbox.ts L14-L49](https://github.com/elanmed/lasso/blob/b8f2a21a3f48b7637f0682eb99f222d5a0781b9a/src/inbox.ts#L14-L49).

## Operational model

Top-level and child sessions can perform separate tasks. The parent receives automatic lifecycle and declared-change reports and can steer or stop its children. The pinned prompts do not implement a file-conflict protocol despite the README description of announce-before-edit coordination.

## S1 — Operations

- State: A
- Function: Execute user and delegated workspace tasks.
- Disturbance / variety regulated: Uncertain task state, tool failures and environmental observations.
- Decisive decision or feedback right: Select shell/resource/tool actions and further reasoning.
- Decision owner: Runtime model session.
- Supporting / enforcement mechanisms: AI SDK turn, tool schema, shell execution and retained conversation.
- Closure path: Model actions return results, step messages are persisted and subsequent model steps consume them.
- Boundary reachability: Standard turn and headless listen paths.
- Why this is / is not agent-owned: Model determines work, not the shell or prewritten sequence.
- Evidence: [src/turn.ts L40-L135](https://github.com/elanmed/lasso/blob/b8f2a21a3f48b7637f0682eb99f222d5a0781b9a/src/turn.ts#L40-L135); [src/tools.ts L612-L635](https://github.com/elanmed/lasso/blob/b8f2a21a3f48b7637f0682eb99f222d5a0781b9a/src/tools.ts#L612-L635); [src/headless.ts L33-L60](https://github.com/elanmed/lasso/blob/b8f2a21a3f48b7637f0682eb99f222d5a0781b9a/src/headless.ts#L33-L60).
- Basis: structural
- Confidence: High
- Caveats: No live task execution.

## S2 — Coordination

- State: —
- Function: No material conflict-specific inter-S1 coordination loop established.
- Disturbance / variety regulated: Parallel child edits to shared working tree.
- Decisive decision or feedback right: No native conflict-specific arbitration or peer attenuation decision evidenced.
- Decision owner: None established for S2; parent steering serves general current control.
- Supporting / enforcement mechanisms: Mail, declared file-change reports, shared checkout and session registry.
- Closure path: Generic messages reach subsequent turns, but no conflict-specific ownership or response relation shown.
- Why this is / is not agent-owned: Implemented prompts contain generic steering and file-operation instructions, not documented announce-before-edit protocol.
- Evidence: [README.md L541-L545](https://github.com/elanmed/lasso/blob/b8f2a21a3f48b7637f0682eb99f222d5a0781b9a/README.md#L541-L545); [src/prompts.ts L80-L88](https://github.com/elanmed/lasso/blob/b8f2a21a3f48b7637f0682eb99f222d5a0781b9a/src/prompts.ts#L80-L88); [src/prompts.ts L139-L193](https://github.com/elanmed/lasso/blob/b8f2a21a3f48b7637f0682eb99f222d5a0781b9a/src/prompts.ts#L139-L193); [src/turn.ts L74-L102](https://github.com/elanmed/lasso/blob/b8f2a21a3f48b7637f0682eb99f222d5a0781b9a/src/turn.ts#L74-L102).
- Basis: structural
- Confidence: Medium
- Caveats: README and ADR describe a stronger coordination convention than pinned runtime code demonstrates.

### Absence scope

- Surfaces inspected: Main/child prompt builders, mail and turn integration, supervisor and shared workspace documentation.
- Plausible first-party paths checked: Announce-before-edit, mail, lifecycle reports and parent intervention.
- Why no material first-party path remains: Pinned prompt does not encode advertised conflict-specific protocol; generic mail and post-edit reports can be composed but do not by themselves establish S2.

## S3 — Inside-and-now control

- State: A
- Function: Regulate commitments of the supervised group during current tasks.
- Disturbance / variety regulated: Stalled, failed or misdirected delegated work and need to redirect resources.
- Decisive decision or feedback right: Choose which child to launch, which model/access scope, corrective instruction and whether to stop a supervised process.
- Decision owner: Top-level agent acting over its child task group.
- Supporting / enforcement mechanisms: Automatic start/change/finish/failure reports, registry, supervisor process status and signals.
- Closure path: Child reports and observed status inform parent decisions; mail becomes child input and stop signals terminate selected processes; parent may launch replacement work.
- Boundary reachability: Installed parent prompt and exposed launch, list, stop and send_mail tools.
- Why this is / is not agent-owned: Runtime transports reports and enforces selected interventions; model chooses intervention.
- Evidence: [src/prompts.ts L80-L88](https://github.com/elanmed/lasso/blob/b8f2a21a3f48b7637f0682eb99f222d5a0781b9a/src/prompts.ts#L80-L88); [src/tools.ts L817-L862](https://github.com/elanmed/lasso/blob/b8f2a21a3f48b7637f0682eb99f222d5a0781b9a/src/tools.ts#L817-L862); [src/tools.ts L925-L979](https://github.com/elanmed/lasso/blob/b8f2a21a3f48b7637f0682eb99f222d5a0781b9a/src/tools.ts#L925-L979); [src/supervisor.ts L143-L178](https://github.com/elanmed/lasso/blob/b8f2a21a3f48b7637f0682eb99f222d5a0781b9a/src/supervisor.ts#L143-L178); [src/mail.ts L42-L69](https://github.com/elanmed/lasso/blob/b8f2a21a3f48b7637f0682eb99f222d5a0781b9a/src/mail.ts#L42-L69); [src/turn.ts L122-L133](https://github.com/elanmed/lasso/blob/b8f2a21a3f48b7637f0682eb99f222d5a0781b9a/src/turn.ts#L122-L133).
- Basis: structural
- Confidence: Medium
- Caveats: Scope is direct supervised children, not arbitrary machine-wide sessions; human steering is not separately established as a whole-group controller.
- Whole-system current view: Parent receives reports for its children and can list all supervised processes with running state, exit code and session IDs.
- Current-control decision scope: Launch, steer, stop and replace delegated work within the task group.

## S3* — Complementary audit

- State: —
- Function: No independent complementary audit path instantiated in standard distribution.
- Disturbance / variety regulated: Potential false completion and hidden defects in child changes.
- Decisive decision or feedback right: No native audit-specific verdict or correction authority.
- Decision owner: None established for S3*.
- Supporting / enforcement mechanisms: Read-only child option, shell diff presentation, status reports.
- Closure path: A developer may assign a review task, but no first-party audit obligation or verdict-return contract is exposed.
- Why this is / is not agent-owned: Read-only access is a generic investigation scope; automatic reports derive from ordinary operation.
- Evidence: [src/tools.ts L612-L635](https://github.com/elanmed/lasso/blob/b8f2a21a3f48b7637f0682eb99f222d5a0781b9a/src/tools.ts#L612-L635); [src/tools.ts L679-L688](https://github.com/elanmed/lasso/blob/b8f2a21a3f48b7637f0682eb99f222d5a0781b9a/src/tools.ts#L679-L688); [src/subagents.ts L34-L51](https://github.com/elanmed/lasso/blob/b8f2a21a3f48b7637f0682eb99f222d5a0781b9a/src/subagents.ts#L34-L51); [src/mail.ts L42-L69](https://github.com/elanmed/lasso/blob/b8f2a21a3f48b7637f0682eb99f222d5a0781b9a/src/mail.ts#L42-L69).
- Basis: structural
- Confidence: Medium
- Caveats: Read-only is a declared shell access type, not a security sandbox.

### Absence scope

- Surfaces inspected: Read-only child, diff presentation, mail reports and repo-local review command.
- Plausible first-party paths checked: Separate investigator, verification of child claims, development review prompt.
- Why no material first-party path remains: Generic investigation and mail require external composition of audit purpose and judgment; repo-local review command is development context, not native installed audit mode.

## S4 — Outside-and-then intelligence

- State: —
- Function: No established future capability adaptation loop.
- Disturbance / variety regulated: Potential changes in future task demands, tools and model availability.
- Decisive decision or feedback right: No native prospective capability-change decision exposed.
- Decision owner: None established for S4.
- Supporting / enforcement mechanisms: Web fetch, skills, configuration and context compaction.
- Closure path: Information returns to current task, not a future capability adoption mechanism.
- Why this is / is not agent-owned: Generic external information retrieval and user config are not a prospective adaptation path.
- Evidence: [src/tools.ts L576-L611](https://github.com/elanmed/lasso/blob/b8f2a21a3f48b7637f0682eb99f222d5a0781b9a/src/tools.ts#L576-L611); [src/turn.ts L122-L135](https://github.com/elanmed/lasso/blob/b8f2a21a3f48b7637f0682eb99f222d5a0781b9a/src/turn.ts#L122-L135); [src/prompts.ts L195-L210](https://github.com/elanmed/lasso/blob/b8f2a21a3f48b7637f0682eb99f222d5a0781b9a/src/prompts.ts#L195-L210).
- Basis: structural
- Confidence: Medium
- Caveats: No restriction on future external extensions inferred.

### Absence scope

- Surfaces inspected: Web tools, skill loading, config, session storage and compaction.
- Plausible first-party paths checked: Research, changing model for children, persistent configuration and summarization.
- Why no material first-party path remains: These support current tasks or user-selected settings without a native future-facing adaptation proposal/return loop.

## S5 — Policy and identity

- State: —
- Function: No established ultimate-policy or identity adjudication loop.
- Disturbance / variety regulated: Potential conflicts in mission and legitimate policy.
- Decisive decision or feedback right: No native identity-level decision right established.
- Decision owner: None established for S5.
- Supporting / enforcement mechanisms: Base prompt, configured model/access and operator input.
- Closure path: Ordinary task steering does not route identity conflicts to a policy authority.
- Why this is / is not agent-owned: Task instructions and static config do not establish S5.
- Evidence: [src/prompts.ts L98-L137](https://github.com/elanmed/lasso/blob/b8f2a21a3f48b7637f0682eb99f222d5a0781b9a/src/prompts.ts#L98-L137); [src/prompts.ts L139-L193](https://github.com/elanmed/lasso/blob/b8f2a21a3f48b7637f0682eb99f222d5a0781b9a/src/prompts.ts#L139-L193); [src/headless.ts L11-L16](https://github.com/elanmed/lasso/blob/b8f2a21a3f48b7637f0682eb99f222d5a0781b9a/src/headless.ts#L11-L16).
- Basis: structural
- Confidence: Medium
- Caveats: Maintainer governance outside boundary.

### Absence scope

- Surfaces inspected: Base/child prompts, interactive steering, configuration and headless flags.
- Plausible first-party paths checked: Operator input, access scopes, model configuration and escalation mail.
- Why no material first-party path remains: No identity-policy conflict and authority return mechanism distinct from current task decisions.

## Recursion

Nested sessions permit delegation; no claim that each child is a recursively viable system.

## Variety and escalation

Mail and process supervision return operational disturbances to the parent agent; context compaction reduces history size. Child questions and failures are ordinary current-control feedback, not automatically an S5 algedonic loop.

## Evidence gaps

Pinned static inspection only, no live tool or provider run. README conflict-coordination description not implemented by inspected prompt builder. No claims of sandbox security, independent review or guaranteed conflict avoidance.
