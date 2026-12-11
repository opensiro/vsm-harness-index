---
harness_id: poly
project_name: Poly
repository: https://github.com/IluvatarLabs/poly
review_ref: c2f336e69e41e5f4951a87af7e3b68c38667b02f
reviewed_at: 2026-12-11
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: C
autonomy_s3: —
autonomy_s3_star: C
autonomy_s4: —
autonomy_s5: —
---
# Poly

## Review boundary

- System in focus: Poly desktop engine coordinating active native-CLI or ACP sessions, with local/worktree operation and detached review.
- Purpose and identity: Carry coding work across supported agent engines without losing the running conversational context.
- Relevant environment: User, project Git checkouts, installed CLI agents, provider usage limits and remote hosts where the project is configured for them.
- Standard-distribution boundary: Poly app and engine, shipped adapters, session/brief persistence, Git workspace integration and documented configuration modes.
- Credited operating / distribution surfaces: Worker startup and IPC, native provider sessions launched by Poly, worktree-aware chat creation, limit handling and detached Codex review.
- Adjacent first-party surfaces excluded from ownership: Repository CI, release machinery, example screenshots, third-party provider internal management and arbitrary external orchestrators.
- First-party operating / deployment modes considered: Local Git worktree or working directory, supported native or ACP agent, handoff and detached review. Docs on schedules and optional remote operation were checked for metasystem paths.
- Recursion level: One Poly deployment running independent coding chats and project worktrees.
- Reviewed revision: c2f336e69e41e5f4951a87af7e3b68c38667b02f
- Observation date: 2026-12-11
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

One engine forks an adapter worker for a selected chat and resumes or starts its provider session in the chosen workspace. The adapter streams outputs, choices and results. The engine can take over a capped turn through an operator-configured provider order, with a resumable or fresh session and handoff context. Worktrees are individually provisioned for parallel project chats. Detached review starts a separate chat around an explicit change target. [src/engine.ts:4347-4374](https://github.com/IluvatarLabs/poly/blob/c2f336e69e41e5f4951a87af7e3b68c38667b02f/src/engine.ts#L4347-L4374), [src/provider-worker.ts:193-239](https://github.com/IluvatarLabs/poly/blob/c2f336e69e41e5f4951a87af7e3b68c38667b02f/src/provider-worker.ts#L193-L239), [docs/switching-agents.md:13-44](https://github.com/IluvatarLabs/poly/blob/c2f336e69e41e5f4951a87af7e3b68c38667b02f/docs/switching-agents.md#L13-L44), [src/services/worktree-service.ts:183-211](https://github.com/IluvatarLabs/poly/blob/c2f336e69e41e5f4951a87af7e3b68c38667b02f/src/services/worktree-service.ts#L183-L211), [src/engine.ts:5772-5790](https://github.com/IluvatarLabs/poly/blob/c2f336e69e41e5f4951a87af7e3b68c38667b02f/src/engine.ts#L5772-L5790).

## Operational model

An active Claude, Codex or supported ACP coding session owns the choice of edits and investigation needed to satisfy its work request. The operator sets goals and environment, chooses a session and may direct the treatment of review findings. Illustrated states credit only the shipped operational paths.

## S1 — Operations

- State: A
- Function: Agent-owned coding work in a launched project session.
- Disturbance / variety regulated: Repository and tool observations change how the agent implements the request.
- Decisive decision or feedback right: Choose substantive investigation, tool actions, edits and response.
- Decision owner: Active agent session implemented by the selected CLI/provider and started by Poly.
- Supporting / enforcement mechanisms: Worker fork, native adapter transport, project/worktree context, approval UI and result capture.
- Closure path: Engine starts a worker in the declared workspace, the adapter starts or resumes the provider's turn, and the turn streams events and returns its completion into the chat. The selected agent uses tool outcomes to revise how it carries out the request.
- Why this is / is not agent-owned: Launching and enforcing workspace or approval constraints leaves the substantive operational choice in the agent process.
- Boundary reachability: The desktop chat's normal send uses the bundled engine and adapter. Native provider execution is supported directly once an installed CLI is configured.
- Evidence: [src/engine.ts:4347-4374](https://github.com/IluvatarLabs/poly/blob/c2f336e69e41e5f4951a87af7e3b68c38667b02f/src/engine.ts#L4347-L4374), [src/provider-worker.ts:193-239](https://github.com/IluvatarLabs/poly/blob/c2f336e69e41e5f4951a87af7e3b68c38667b02f/src/provider-worker.ts#L193-L239), [src/codex.ts:1670-1692](https://github.com/IluvatarLabs/poly/blob/c2f336e69e41e5f4951a87af7e3b68c38667b02f/src/codex.ts#L1670-L1692), [docs/getting-started.md:31-48](https://github.com/IluvatarLabs/poly/blob/c2f336e69e41e5f4951a87af7e3b68c38667b02f/docs/getting-started.md#L31-L48)
- Basis: structural
- Confidence: high
- Caveats: Scope is successfully configured agent sessions. No model invocation performed in this review.

## S2 — Coordination

- State: C
- Function: Dampening of conflicting edits from concurrent project chats.
- Disturbance / variety regulated: Independent edits can land in the same project files when chats share a checkout.
- Decisive decision or feedback right: Choose isolated worktrees for concurrent units and their starting ref.
- Decision owner: Operator selects isolation. Poly provides the function-specific constructor.
- Supporting / enforcement mechanisms: Per-chat Git worktree creation, saved workspace mapping and worker's workspace-bound cwd.
- Closure path: Create-chat connects the resulting worktree to the chat entry. Agent execution uses that entry's working scope, so a concurrent chat in a distinct tree does not mutate those same working files.
- Why this is / is not agent-owned: The shipped path enforces the selected relation. It does not negotiate conflicts or select unit isolation autonomously.
- Boundary reachability: Standard new-chat UI supports a worktree and the engine binds it before worker start.
- Evidence: [docs/workspace.md:44-51](https://github.com/IluvatarLabs/poly/blob/c2f336e69e41e5f4951a87af7e3b68c38667b02f/docs/workspace.md#L44-L51), [src/services/worktree-service.ts:183-211](https://github.com/IluvatarLabs/poly/blob/c2f336e69e41e5f4951a87af7e3b68c38667b02f/src/services/worktree-service.ts#L183-L211), [src/worktree.ts:65-113](https://github.com/IluvatarLabs/poly/blob/c2f336e69e41e5f4951a87af7e3b68c38667b02f/src/worktree.ts#L65-L113), [src/engine.ts:4353-4362](https://github.com/IluvatarLabs/poly/blob/c2f336e69e41e5f4951a87af7e3b68c38667b02f/src/engine.ts#L4353-L4362)
- Basis: structural
- Confidence: high
- Caveats: Separate checkouts do not reconcile divergent changes merged later.
- Distinct S1 units: Two separate live coding chats with distinct work requests in the same Git project.
- Inter-S1 disturbance: Concurrent write interference in one checkout.
- Attenuating coordination relation: Assign each chat a separate worktree and bind worker cwd to it.
- Feedback into subsequent S1 behaviour: The allocated folder persists with the chat and scopes its next turns.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The folder assignment directly removes shared working-file interference.

## S3 — Inside-and-now control

- State: —
- Function: No proven whole-deployment current-regulation decision loop.
- Disturbance / variety regulated: Rate-limit and credit failures in individual sessions, local schedules, and worktree lifecycle.
- Decisive decision or feedback right: Choose initial provider priority, limit mode and chat schedules.
- Decision owner: Operator configures settings. Engine applies priority, timed execution and recovery.
- Supporting / enforcement mechanisms: Provider-limit detection, eligible takeover selection, selected run continuation and cleanup guards.
- Closure path: A capped turn resumes under the next configured eligible option or waits for the user. Worktree cleanup and timer dispatch have their own bounded branches. No path was found that decides which current commitments across the deployment merit capacity or changes allocation among them.
- Why this is / is not agent-owned: Immediate recovery keeps an existing turn running under supplied rules. It does not establish a distinct agent or parent authority loop for whole-deployment capacity decisions.
- Evidence: [docs/switching-agents.md:33-44](https://github.com/IluvatarLabs/poly/blob/c2f336e69e41e5f4951a87af7e3b68c38667b02f/docs/switching-agents.md#L33-L44), [src/engine.ts:5319-5416](https://github.com/IluvatarLabs/poly/blob/c2f336e69e41e5f4951a87af7e3b68c38667b02f/src/engine.ts#L5319-L5416), [src/engine.ts:1302-1347](https://github.com/IluvatarLabs/poly/blob/c2f336e69e41e5f4951a87af7e3b68c38667b02f/src/engine.ts#L1302-L1347), [src/services/worktree-service.ts:455-475](https://github.com/IluvatarLabs/poly/blob/c2f336e69e41e5f4951a87af7e3b68c38667b02f/src/services/worktree-service.ts#L455-L475)
- Basis: structural
- Confidence: high
- Caveats: The fallback may use provider availability shared across sessions, while the implementation resolves the active turn.

### Absence scope

- Surfaces inspected: Engine limit and key handling, schedules, worktree operations and user approval/settings surfaces.
- Plausible first-party paths checked: Automatic and manual takeover, schedule changes, live approval and cleanup.
- Why no material first-party path remains: The implementation returns per-turn or per-workspace changes. No evidenced portfolio-level regulation decision with returned commitments.

## S3* — Complementary audit

- State: C
- Function: Complementary review of a coding claim through a detached artifact review.
- Disturbance / variety regulated: Implementation summaries can omit regressions visible in Git state.
- Decisive decision or feedback right: Select independent review target and disposition; judge the target.
- Decision owner: Operator triggers and acts on findings. A detached Codex reviewer supplies the resulting audit judgment.
- Supporting / enforcement mechanisms: Separate review chat, optional copied worktree, explicit target and native review event stream.
- Closure path: Detached review creates a new chat over the explicit change target and calls Codex review instead of the normal prompt path. Findings are delivered as the review turn reply and can drive the operator's next correction or acceptance decision.
- Why this is / is not agent-owned: The shipped constructor supplies complementary raw-artifact access and judgment. Audit initiation and corrective disposition depend on the operator.
- Boundary reachability: Documented detached delivery reaches engine review with a new chat and explicit Git target via the bundled Codex adapter.
- Evidence: [docs/workspace.md:35-42](https://github.com/IluvatarLabs/poly/blob/c2f336e69e41e5f4951a87af7e3b68c38667b02f/docs/workspace.md#L35-L42), [src/engine.ts:5772-5790](https://github.com/IluvatarLabs/poly/blob/c2f336e69e41e5f4951a87af7e3b68c38667b02f/src/engine.ts#L5772-L5790), [src/services/worktree-service.ts:253-261](https://github.com/IluvatarLabs/poly/blob/c2f336e69e41e5f4951a87af7e3b68c38667b02f/src/services/worktree-service.ts#L253-L261), [src/codex.ts:1677-1688](https://github.com/IluvatarLabs/poly/blob/c2f336e69e41e5f4951a87af7e3b68c38667b02f/src/codex.ts#L1677-L1688)
- Basis: structural
- Confidence: medium
- Caveats: Credit is limited to detached review, with possible shared model family and common source artifacts. It does not imply a guarantee of reviewer independence for every risk.
- Claim being audited: Correctness of the implementation represented by an explicit Git change target.
- Ordinary reporting path: Producer chat's own coding result and implementation summary.
- Complementary access path: Separate chat and Codex native review of the target worktree or comparison.
- Independence boundary: Detached conversation bypasses the producer transcript and uses direct Git artifacts. Provider family may be shared.
- Who acts on findings: Operator decides whether the producer or another session should revise the work.

## S4 — Outside-and-then intelligence

- State: —
- Function: No prospective deployment adaptation loop established.
- Disturbance / variety regulated: Changing provider availability, keys, API limits and model options.
- Decisive decision or feedback right: Choose future provider configurations and supported extensions.
- Decision owner: Operator or developers.
- Supporting / enforcement mechanisms: Provider settings, brief preferences, model lists and runtime key fallback.
- Closure path: Settings are applied to later work and fallbacks handle present failures. No shipped loop traces external trends into alternatives evaluated and returned by a deployment adaptation decision.
- Why this is / is not agent-owned: Current limit routing and provider setup do not assign a future-oriented intelligence owner.
- Evidence: [docs/settings-and-providers.md:54-75](https://github.com/IluvatarLabs/poly/blob/c2f336e69e41e5f4951a87af7e3b68c38667b02f/docs/settings-and-providers.md#L54-L75), [docs/switching-agents.md:25-44](https://github.com/IluvatarLabs/poly/blob/c2f336e69e41e5f4951a87af7e3b68c38667b02f/docs/switching-agents.md#L25-L44), [src/engine.ts:5319-5416](https://github.com/IluvatarLabs/poly/blob/c2f336e69e41e5f4951a87af7e3b68c38667b02f/src/engine.ts#L5319-L5416)
- Basis: structural
- Confidence: high
- Caveats: Agent chats can be given prospective research tasks manually, outside any supplied adaptation loop.

### Absence scope

- Surfaces inspected: Agent/model selection and limits, extensions, scheduling, brief notes and settings.
- Plausible first-party paths checked: Provider changes, configuration advice, handoff context and timed prompts.
- Why no material first-party path remains: They supply current continuity and general building blocks without a deployment-specific external sensing, option and returned adaptation path.

## S5 — Policy and identity

- State: —
- Function: No identity-level arbitration loop in the assessed deployment.
- Disturbance / variety regulated: Changes to permission preferences, model defaults or user coding constraints.
- Decisive decision or feedback right: Author local preferences, choose approvals, and edit native policy.
- Decision owner: User or external native governance.
- Supporting / enforcement mechanisms: Native permission/configuration adapter and UI presets.
- Closure path: Settings constrain future turns. Approval requests return individual action permissions. No identity-level escalation and returned whole-deployment resolution was found.
- Why this is / is not agent-owned: Control of configurable guardrails is visible. An ultimate-policy decision loop across operations and adaptation is absent in this scope.
- Evidence: [docs/settings-and-providers.md:68-85](https://github.com/IluvatarLabs/poly/blob/c2f336e69e41e5f4951a87af7e3b68c38667b02f/docs/settings-and-providers.md#L68-L85), [src/final-machines/permissions.ts:23-34](https://github.com/IluvatarLabs/poly/blob/c2f336e69e41e5f4951a87af7e3b68c38667b02f/src/final-machines/permissions.ts#L23-L34), [src/provider-worker.ts:200-216](https://github.com/IluvatarLabs/poly/blob/c2f336e69e41e5f4951a87af7e3b68c38667b02f/src/provider-worker.ts#L200-L216)
- Basis: structural
- Confidence: high
- Caveats: An organization may impose its own native CLI policy.

### Absence scope

- Surfaces inspected: User approvals, CLI permission settings, prompt/skill configuration and deployment defaults.
- Plausible first-party paths checked: Rule changes, whole-policy escalation through the app and parent-governed return.
- Why no material first-party path remains: The shipped pathways supply configuration or task permissions without an organizational identity dispute/decision channel.

## Recursion, variety, and escalation

A Poly project can host distinct operating chats. Provider handoff absorbs interruptions on individual work requests, while per-chat worktrees contain edit interference. The user's ability to intervene in a chat is the observed authority boundary.

## Evidence gaps

Pinned source only. No live CLI/provider was invoked, and optional remote deployments and external host governance were excluded from positive claims. Detached review warrants complementary access evidence but does not establish universal independence across providers.
