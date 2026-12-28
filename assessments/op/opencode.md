---
harness_id: opencode
project_name: OpenCode
repository: https://github.com/anomalyco/opencode
review_ref: 23ec23f87704439171b7532f7d783fca85ab9861
reviewed_at: 2026-12-08
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
last_checked_ref: 5a8335857b0ebec44ef6aa1d52b339cf25c329ca
last_checked_at: 2026-09-17
assessment_changed_at: 2026-12-08
last_reassessment_round: R2
status: included
autonomy_s1: A
autonomy_s2: C
autonomy_s3: P
autonomy_s3_star: C
autonomy_s4: A
autonomy_s5: —
---

# OpenCode

## Review boundary

- System in focus: first-party OpenCode V2 local coding-agent installation, including concurrent root/child sessions and supported optional runtime modes.
- Purpose and identity: model-led software and knowledge work under user commitments.
- Relevant environment: repositories, shared files, tools, models, changing user requirements and projects.
- Standard-distribution boundary: Core, bundled plugins, plugin SDK, local server/API, TUI/app and supported optional configuration.
- Credited operating / distribution surfaces: session/tool loop, default agents, mutation and permission services, server-plugin hooks, operator session inventory/control, Code Mode agents with bundled skill, enabled local home-memory and global skill discovery.
- Adjacent first-party surfaces excluded from ownership: development/release governance, CI, test fixtures (evidence only), external shell/plugin writers, external organization governance; third-party MCP/plugins do not donate decision owners. Remote/provider-specific modes not independently assessed.
- First-party operating / deployment modes considered: local coding sessions, concurrent cooperating edit/write tools, server plugin composition, operator multi-session control, optional Code Mode agents and local home-memory. Flags default on in local/dev, off by default in release unless configured.
- Recursion level: local installation regulating its sessions; a child/task group is a lower-recursion arrangement, not automatically an installation-wide metasystem.
- Reviewed revision: [23ec23f87704439171b7532f7d783fca85ab9861](https://github.com/anomalyco/opencode/commit/23ec23f87704439171b7532f7d783fca85ab9861), fixed by [Index #3855](https://github.com/opensiro/vsm-harness-index/issues/3855).
- Observation date: 2026-12-08.
- Generated Profile version: unknown (legacy artifact omitted immutable generation-origin metadata).
- Generated Methodology version: unknown (legacy artifact omitted immutable generation-origin metadata).
- Current Profile version: 0.2.4.
- Current Methodology version: 0.3.8 (Index active contract).

## Repository architecture

Core runs persistent model-led sessions through inbox admission, model steps, tools and returned results. Build, General and Explore are built-in agents. Child sessions run separately and return outcomes. Server/client surfaces expose current session state and interventions. Mutation services serialize cooperating file transactions across Locations on one host; plugins register awaited decision hooks and send session feedback. Optional Code Mode supports fresh workers and a shipped verification-composition skill. Optional local home-memory starts a maintenance session to revise reusable skills from user conversations. Evidence: [packages/core/src/session/runner/llm.ts](https://github.com/anomalyco/opencode/blob/23ec23f87704439171b7532f7d783fca85ab9861/packages/core/src/session/runner/llm.ts); [packages/core/src/plugin/agent.ts](https://github.com/anomalyco/opencode/blob/23ec23f87704439171b7532f7d783fca85ab9861/packages/core/src/plugin/agent.ts); [packages/core/src/plugin/internal.ts](https://github.com/anomalyco/opencode/blob/23ec23f87704439171b7532f7d783fca85ab9861/packages/core/src/plugin/internal.ts); [packages/server/src/handlers/session.ts](https://github.com/anomalyco/opencode/blob/23ec23f87704439171b7532f7d783fca85ab9861/packages/server/src/handlers/session.ts); [packages/core/src/plugin/host.ts](https://github.com/anomalyco/opencode/blob/23ec23f87704439171b7532f7d783fca85ab9861/packages/core/src/plugin/host.ts); [packages/schema/src/config/flag.ts](https://github.com/anomalyco/opencode/blob/23ec23f87704439171b7532f7d783fca85ab9861/packages/schema/src/config/flag.ts); [packages/core/src/flag/resolve.ts](https://github.com/anomalyco/opencode/blob/23ec23f87704439171b7532f7d783fca85ab9861/packages/core/src/flag/resolve.ts).

## Operational model

Coding sessions autonomously choose tools and iterate on workspace observations. Concurrent root and General child sessions perform separate work, potentially on shared files. The local operator can inspect and redirect current work. Developers can compose decision/audit actors through native runtime interfaces; an enabled maintenance agent chooses durable capability adaptations. Locks, storage, schemas and permissions enforce rather than own discretionary decisions.

## S1 — Operations

- State: A
- Function: model-led coding and knowledge work.
- Disturbance / variety regulated: user requirements, changing repository state, tool results and failures.
- Decisive decision or feedback right: choose next investigation, edit, tool or completion action in response to observations.
- Decision owner: Build/General model-led agent.
- Supporting / enforcement mechanisms: model-step runner, tool registry, permissions, persistent history/inbox.
- Closure path: model emits calls, receives executed/rejected results, chooses subsequent steps or completion.
- Boundary reachability: default Build and supported General child use the installed loop without custom autonomy-loop code.
- Why this is / is not agent-owned: remove the model and task-specific operational discretion disappears.
- Evidence: [packages/core/src/plugin/agent.ts](https://github.com/anomalyco/opencode/blob/23ec23f87704439171b7532f7d783fca85ab9861/packages/core/src/plugin/agent.ts); [packages/core/src/session/runner/llm.ts](https://github.com/anomalyco/opencode/blob/23ec23f87704439171b7532f7d783fca85ab9861/packages/core/src/session/runner/llm.ts); [packages/core/src/session/runner/step.ts](https://github.com/anomalyco/opencode/blob/23ec23f87704439171b7532f7d783fca85ab9861/packages/core/src/session/runner/step.ts); [packages/core/src/tool.ts](https://github.com/anomalyco/opencode/blob/23ec23f87704439171b7532f7d783fca85ab9861/packages/core/src/tool.ts); [packages/core/src/tool/plugin/subagent.ts](https://github.com/anomalyco/opencode/blob/23ec23f87704439171b7532f7d783fca85ab9861/packages/core/src/tool/plugin/subagent.ts).
- Basis: structural.
- Confidence: high.
- Caveats: user objectives and configured tool permissions constrain operation.

## S2 — Coordination

- State: C
- Function: attenuate shared-file interference among concurrent coding sessions with a composable discretionary owner.
- Disturbance / variety regulated: incompatible edits and overlapping read/prepare/write transactions, including stale exact-match assumptions.
- Decisive decision or feedback right: choose proceed, defer or refusal/handoff between otherwise authorized competing edits.
- Decision owner: developer-composed autonomous coordinator; native runtime provides deterministic serialization, not autonomous peer-conflict arbitration.
- Supporting / enforcement mechanisms: host-shared keyed transaction locks, tool before/after hooks, resolved edit-resource permission decisions, tool results and session synthetic/interrupt methods.
- Closure path: awaited before hook can defer before mutation lock; edit permission hook restricts specific session/resource and returns a reason; ordinary after hook exposes success/typed error; tool result or targeted synthetic feedback alters subsequent work. Claim/release/recovery policy is composed.
- Boundary reachability: installed plugin host registers tool/permission hooks and session methods; Core yields before hook before tool execution and edit/write leaves enter the mutation transaction service.
- Why this is / is not agent-owned: removing composed agent leaves locking and configured permissions but not discretionary arbitration. C rests on the native collision-specific relation and edit-resource decision/feedback seam, not generic extensibility alone.
- Distinct S1 units: concurrently active root or General child coding sessions with separate model decisions.
- Inter-S1 disturbance: conflicting updates to the same absolute file, evidenced by first-party concurrency tests and Code Mode skill.
- Attenuating coordination relation: same-host keyed transactions serialize actual read/prepare/write; before/permission seams permit discretionary selection among authorized edits.
- Feedback into subsequent S1 behaviour: success or stale-match diagnostic; permission denial reason; session/call-specific after outcome and targeted synthetic feedback.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: actual file lock, edit-resource admission and returned result are tied to shared-file interference. Generic hooks/messages alone are insufficient. Code Mode advice to partition files or return changes does not establish a bound autonomous conflict arbiter.
- Evidence: [packages/core/src/file-mutation.ts](https://github.com/anomalyco/opencode/blob/23ec23f87704439171b7532f7d783fca85ab9861/packages/core/src/file-mutation.ts); [packages/core/test/file-mutation.test.ts](https://github.com/anomalyco/opencode/blob/23ec23f87704439171b7532f7d783fca85ab9861/packages/core/test/file-mutation.test.ts); [packages/core/src/tool/plugin/edit.ts](https://github.com/anomalyco/opencode/blob/23ec23f87704439171b7532f7d783fca85ab9861/packages/core/src/tool/plugin/edit.ts); [packages/core/src/file-write.ts](https://github.com/anomalyco/opencode/blob/23ec23f87704439171b7532f7d783fca85ab9861/packages/core/src/file-write.ts); [packages/core/src/tool.ts](https://github.com/anomalyco/opencode/blob/23ec23f87704439171b7532f7d783fca85ab9861/packages/core/src/tool.ts); [packages/core/src/plugin/hooks.ts](https://github.com/anomalyco/opencode/blob/23ec23f87704439171b7532f7d783fca85ab9861/packages/core/src/plugin/hooks.ts); [packages/core/src/permission.ts](https://github.com/anomalyco/opencode/blob/23ec23f87704439171b7532f7d783fca85ab9861/packages/core/src/permission.ts); [packages/core/src/plugin/host.ts](https://github.com/anomalyco/opencode/blob/23ec23f87704439171b7532f7d783fca85ab9861/packages/core/src/plugin/host.ts); [packages/core/src/session/inbox.ts](https://github.com/anomalyco/opencode/blob/23ec23f87704439171b7532f7d783fca85ab9861/packages/core/src/session/inbox.ts); [packages/core/src/tool/plugin/codemode-agents.md](https://github.com/anomalyco/opencode/blob/23ec23f87704439171b7532f7d783fca85ab9861/packages/core/src/tool/plugin/codemode-agents.md); [services/site/src/docs/content/build/plugins/server.mdx](https://github.com/anomalyco/opencode/blob/23ec23f87704439171b7532f7d783fca85ab9861/services/site/src/docs/content/build/plugins/server.mdx).
- Basis: structural.
- Confidence: medium.
- Caveats: configured/managed denies take precedence. Before sees raw input; path aliases, stale claims, cancellation, redirection and recovery need composition. After covers ordinary success/typed errors, not unconditional finally on interruption. Host-local cooperating paths do not cover external shell/plugin writers or other hosts. No composed two-session test was executed.

## S3 — Inside-and-now control

- State: P
- Function: current intervention across installation session commitments.
- Disturbance / variety regulated: concurrent running work, stalled/attention-requiring sessions and changed current priorities.
- Decisive decision or feedback right: choose active work to stop, redirect, resume or change constraints for, using live inventory.
- Decision owner: local operator as legitimate parent. No installation-wide autonomous current-control owner established.
- Supporting / enforcement mechanisms: server-wide session inventory/active state, client attention/running-state views, prompt/update/interrupt and inbox/execution settlement.
- Closure path: operator observes current work across sessions, selects intervention, returns decision through API into execution; updated session state/history supports subsequent regulation.
- Boundary reachability: same first-party local server and TUI/app supply inventory, selection and intervention.
- Whole-system current view: session.active and session.list, per-session requests/history and client view of running roots/families and attention.
- Current-control decision scope: current commitments/priorities, interruption, redirection and constraints across session families.
- Why this is / is not agent-owned: runtime reports/enforces but parent chooses. Child cancellation, Code Mode workers and goal judging concern narrower task-level control. Generic plugins do not establish installation-wide S3-specific autonomy.
- Evidence: [packages/server/src/handlers/session.ts](https://github.com/anomalyco/opencode/blob/23ec23f87704439171b7532f7d783fca85ab9861/packages/server/src/handlers/session.ts); [packages/tui/src/component/dialog-open.tsx](https://github.com/anomalyco/opencode/blob/23ec23f87704439171b7532f7d783fca85ab9861/packages/tui/src/component/dialog-open.tsx); [packages/tui/src/component/prompt/index.tsx](https://github.com/anomalyco/opencode/blob/23ec23f87704439171b7532f7d783fca85ab9861/packages/tui/src/component/prompt/index.tsx); [packages/core/src/session.ts](https://github.com/anomalyco/opencode/blob/23ec23f87704439171b7532f7d783fca85ab9861/packages/core/src/session.ts); [packages/core/src/session/execution.ts](https://github.com/anomalyco/opencode/blob/23ec23f87704439171b7532f7d783fca85ab9861/packages/core/src/session/execution.ts); [packages/core/src/tool/plugin/session-interrupt.ts](https://github.com/anomalyco/opencode/blob/23ec23f87704439171b7532f7d783fca85ab9861/packages/core/src/tool/plugin/session-interrupt.ts); [packages/core/src/tool/plugin/codemode-agents.md](https://github.com/anomalyco/opencode/blob/23ec23f87704439171b7532f7d783fca85ab9861/packages/core/src/tool/plugin/codemode-agents.md); [packages/core/src/plugin/goal.ts](https://github.com/anomalyco/opencode/blob/23ec23f87704439171b7532f7d783fca85ab9861/packages/core/src/plugin/goal.ts).
- Basis: structural.
- Confidence: medium.
- Caveats: local current-work boundary, not project/company governance or global budget allocator. Individual stop/approval alone would not establish P.

## S3* — Complementary audit

- State: C
- Function: compose distinct agent to challenge a producing agent's code finding by inspecting actual repository evidence and returning a corrective verdict.
- Disturbance / variety regulated: erroneous findings unresolved by routine self-report.
- Decisive decision or feedback right: independently test claim against primary evidence and decide whether it survives refutation.
- Decision owner: composed reviewer agent; caller/developer defines scope, complementary inspection and corrective consumption.
- Supporting / enforcement mechanisms: Code Mode fresh child sessions, repository tools/Explore mode, structured verdicts and returned child results.
- Closure path: shipped skill provides finder → separate verifier attempting refutation → structured verdict → calling workflow retains surviving findings. Composition directs primary-artifact inspection and uses verdict to correct work.
- Boundary reachability: CodeModeAgentsPlugin registers runtime agent implementation and bundled skill in supported enabled mode; installed verification-specific recipe and return path.
- Claim being audited: finder agent's alleged code bug/finding.
- Ordinary reporting path: finder returns structured file/summary findings to caller.
- Complementary access path: separate child with repository tools can inspect actual cited artifact rather than repeat originating report.
- Independence boundary: separate child context; caller selects claim-relative access and restrictions; shared provider not itself disqualifying.
- Who acts on findings: calling script/agent keeps or rejects findings based on verdict.
- Why this is / is not agent-owned: distinct reviewer can own audit judgment; trigger, actual complementary inspection and corrective consumption still require composition. No fixed independent audit actor bound for A. Same-session /review and /goal transcript judging not credited.
- Evidence: [packages/core/src/tool/plugin/codemode-agents.md](https://github.com/anomalyco/opencode/blob/23ec23f87704439171b7532f7d783fca85ab9861/packages/core/src/tool/plugin/codemode-agents.md); [packages/core/src/tool/plugin/codemode-agents.ts](https://github.com/anomalyco/opencode/blob/23ec23f87704439171b7532f7d783fca85ab9861/packages/core/src/tool/plugin/codemode-agents.ts); [packages/core/src/plugin/agent.ts](https://github.com/anomalyco/opencode/blob/23ec23f87704439171b7532f7d783fca85ab9861/packages/core/src/plugin/agent.ts); [packages/core/src/plugin/command.ts](https://github.com/anomalyco/opencode/blob/23ec23f87704439171b7532f7d783fca85ab9861/packages/core/src/plugin/command.ts); [packages/core/src/plugin/command/review.txt](https://github.com/anomalyco/opencode/blob/23ec23f87704439171b7532f7d783fca85ab9861/packages/core/src/plugin/command/review.txt); [packages/core/src/plugin/goal/judge.txt](https://github.com/anomalyco/opencode/blob/23ec23f87704439171b7532f7d783fca85ab9861/packages/core/src/plugin/goal/judge.txt); [packages/schema/src/config/flag.ts](https://github.com/anomalyco/opencode/blob/23ec23f87704439171b7532f7d783fca85ab9861/packages/schema/src/config/flag.ts).
- Basis: structural.
- Confidence: medium.
- Caveats: optional mode; judging only prior reports is insufficient. Explore has shell access, so hard read-only isolation is not inferred. Exact composed audit not executed.

## S4 — Outside-and-then intelligence

- State: A
- Function: enabled local home-memory maintenance adapts reusable capabilities to changing user needs and recurring work across projects.
- Disturbance / variety regulated: external user corrections/preferences, recurring workflows and stale skills.
- Decisive decision or feedback right: choose requirements worth retaining and reusable skills/scripts/instructions to create, revise or remove for future use.
- Decision owner: first-party model-led maintenance session, not scheduler/scanner.
- Supporting / enforcement mechanisms: daily eligibility/watermark, cross-project collection, archived maintenance session, writable global skills/workspace, skill discovery/rescan.
- Closure path: collect recent user/assistant conversations, prompt agent to select changed requirements and reusable workflow changes, write global skills; same installation discovers/reloads skills for subsequent model/tool steps.
- Boundary reachability: bundled HomeMemoryPlugin enabled in local mode, supported flag with explicit release opt-in; global skill path loaded by shipped discovery and skill tool.
- External distinction: user statements/corrections across projects rather than internal performance logs.
- Future / prospective distinction: retain future-useful changes, revise obsolete reusable workflows, omit one-offs.
- Adaptation option generated: create/revise/remove reusable skills, instructions or scripts.
- Path back into current capability / S3: same installation discovers/reloads authored global skills for later sessions governed by current operator permissions/commitments.
- Why this is / is not agent-owned: remove model and schedule collects transcripts but cannot decide/design future capability. User enablement is not separately closed parent adaptation.
- Evidence: [packages/core/src/plugin/home-memory.ts](https://github.com/anomalyco/opencode/blob/23ec23f87704439171b7532f7d783fca85ab9861/packages/core/src/plugin/home-memory.ts); [packages/core/test/plugin/home-memory.test.ts](https://github.com/anomalyco/opencode/blob/23ec23f87704439171b7532f7d783fca85ab9861/packages/core/test/plugin/home-memory.test.ts); [packages/core/src/plugin/internal.ts](https://github.com/anomalyco/opencode/blob/23ec23f87704439171b7532f7d783fca85ab9861/packages/core/src/plugin/internal.ts); [packages/core/src/config/discovery.ts](https://github.com/anomalyco/opencode/blob/23ec23f87704439171b7532f7d783fca85ab9861/packages/core/src/config/discovery.ts); [packages/core/src/config/plugin/skill.ts](https://github.com/anomalyco/opencode/blob/23ec23f87704439171b7532f7d783fca85ab9861/packages/core/src/config/plugin/skill.ts); [packages/core/src/tool/plugin/skill.ts](https://github.com/anomalyco/opencode/blob/23ec23f87704439171b7532f7d783fca85ab9861/packages/core/src/tool/plugin/skill.ts); [packages/core/src/session/runner/llm.ts](https://github.com/anomalyco/opencode/blob/23ec23f87704439171b7532f7d783fca85ab9861/packages/core/src/session/runner/llm.ts); [packages/schema/src/config/flag.ts](https://github.com/anomalyco/opencode/blob/23ec23f87704439171b7532f7d783fca85ab9861/packages/schema/src/config/flag.ts); [packages/core/src/flag/resolve.ts](https://github.com/anomalyco/opencode/blob/23ec23f87704439171b7532f7d783fca85ab9861/packages/core/src/flag/resolve.ts).
- Basis: structural.
- Confidence: medium.
- Caveats: enabled local mode with permitted model/file access. Test source verifies scheduling/prompt delivery, not adaptation quality. No unconditional change each run or policy self-modification claimed; memory consolidation alone not credited.

## S5 — Policy and identity

- State: —
- Function: no established runtime identity/ultimate-policy closure at installation boundary.
- Disturbance / variety regulated: conflicts of binding purpose or ultimate policy, present versus future capability, not resolved below.
- Decisive decision or feedback right: no supplied identity/policy-level matter-to-authority-to-return path established.
- Decision owner: users/developers and external policy authors configure constraints; no positive S5 mode.
- Supporting / enforcement mechanisms: identity prompt, agent config, permissions, managed policy and integration documents.
- Closure path: not applicable; configured restrictions and ordinary permission responses constrain operation without ultimate-policy resolution.
- Why this is / is not agent-owned: preselected constraints and task approvals do not establish autonomous identity judgment or specific parent policy closure.
- Evidence: [packages/core/src/plugin/identity.ts](https://github.com/anomalyco/opencode/blob/23ec23f87704439171b7532f7d783fca85ab9861/packages/core/src/plugin/identity.ts); [packages/core/src/plugin/agent.ts](https://github.com/anomalyco/opencode/blob/23ec23f87704439171b7532f7d783fca85ab9861/packages/core/src/plugin/agent.ts); [packages/core/src/permission.ts](https://github.com/anomalyco/opencode/blob/23ec23f87704439171b7532f7d783fca85ab9861/packages/core/src/permission.ts); [packages/core/src/managed-policy.ts](https://github.com/anomalyco/opencode/blob/23ec23f87704439171b7532f7d783fca85ab9861/packages/core/src/managed-policy.ts); [packages/core/src/config/integration.ts](https://github.com/anomalyco/opencode/blob/23ec23f87704439171b7532f7d783fca85ab9861/packages/core/src/config/integration.ts); [services/site/src/docs/content/policies.mdx](https://github.com/anomalyco/opencode/blob/23ec23f87704439171b7532f7d783fca85ab9861/services/site/src/docs/content/policies.mdx); [packages/core/src/plugin/goal.ts](https://github.com/anomalyco/opencode/blob/23ec23f87704439171b7532f7d783fca85ab9861/packages/core/src/plugin/goal.ts); [packages/core/src/plugin/home-memory.ts](https://github.com/anomalyco/opencode/blob/23ec23f87704439171b7532f7d783fca85ab9861/packages/core/src/plugin/home-memory.ts).
- Basis: structural.
- Confidence: medium.
- Caveats: external organizations may have governance; policy delivery/enforcement alone does not establish runtime-originated ultimate-policy resolution.

### Absence scope

- Surfaces inspected: identity/agent config, managed policy and integration docs, permission decision flow, goal/home-memory and installed plugin control paths.
- Plausible first-party paths checked: operator permission/session updates, organization policy delivery, identity instructions, skill maintenance and plugin/goal intervention.
- Why no material first-party path remains: these enforce selected constraints, settle current operations or adapt reusable skills; none establishes an identity/ultimate-policy-level issue reaching legitimate authority and returning a binding resolution at this recursion. External governance and hypothetical custom plugins are excluded.

## Recursion

Separate child contexts and operational results do not imply complete recursive viability. Installation-wide parent current control is distinct from child task management.

## Variety and escalation

Tool failures, exact-edit feedback, permission questions, attention indicators, worker outcomes and interrupts expose operational variety. Locks and managed policy enforce constraints. No identity-level algedonic closure is established by status channels alone.

## Evidence gaps

Source-first pinned-tree reassessment. Upstream test implementations inspected but not run; no provider-backed coordinator, audit or adaptation integration run or independently replicated semantic review claimed. S2 needs composed claim/alias/cancellation/handoff recovery; S3 is local current intervention; S3* is a constructor, not an always-running auditor; S4 requires enabled local mode and allowed skills writes. Earlier canonical assessment is pre-V2; immutable generation-origin metadata remains absent and R2 freshness is preserved.
