---
harness_id: hashgentic
project_name: HashGentic
repository: https://github.com/Hash-7777/HashGentic-CLI
review_ref: 2fd37a035989c2d145607a6b2ce8574cd4f3126c
reviewed_at: 2026-12-18
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: —
autonomy_s3: —
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---
# HashGentic

## Review boundary

- System in focus: One first-party terminal coding/media agent installation, including optional read-only helper runs.
- Purpose and identity: Produce requested code, research or media deliverables on the operator's computer.
- Relevant environment: User tasks, model endpoints, project files, tools, web, local device and media dependencies.
- Standard-distribution boundary: Rust interactive and headless runtime, native model adapters, tool dispatcher, workspace, task watcher, permission/grants, memory, media render/check and helper paths.
- Credited operating / distribution surfaces: Native model/tool loop, optional same-model parallel read-only helpers, tool-result feedback, proof and permission mechanisms.
- Adjacent first-party surfaces excluded from ownership: CI/release tests and external model services, system packages, browser/encoder internals; not a separate repository-development organization.
- First-party operating / deployment modes considered: Interactive and headless, manual/auto/god/plan-only settings, helpers off/on, main and backup model.
- Recursion level: One local deployment/run with subordinate research helpers; independent recursive viability unestablished.
- Reviewed revision: 2fd37a035989c2d145607a6b2ce8574cd4f3126c
- Observation date: 2026-12-18
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Run owns model selection, history, tools, workspace/grants, watch state, progress and proof. Interactive app and headless mode instantiate it and transmit events and permission replies. The model stream yields text and tool calls; the latter execute in sequence with feedback. Optional helpers create bounded read-only runs and join results into the parent's tool response. Film tools render sample images and comparator diagnostics. Memory persists facts/lessons, settings select model, backup and permission. Native task watcher stops or warns upon repeated failures, edits, and step exhaustion.

## Operational model

Primary S1 produces the user's requested transformation with native model-owned tool choice; helpers can produce research reports in parallel when enabled, but cannot change files, execute commands or spawn helpers. User may answer questions or approve specific writes or installs. Headless mode refuses ungranted permissions instead of fabricating consent. Task proof is a native same-run test/refinement loop rather than an independent organizational audit.

## S1 — Operations

- State: A
- Function: Produce requested coding, research or media outputs.
- Disturbance / variety regulated: Task variation, file state, tool failures and output feedback.
- Decisive decision or feedback right: Select model actions and tool arguments; decide next action after observations.
- Decision owner: Active configured model in Run; helper model owns read-only research choices.
- Supporting / enforcement mechanisms: Tool schemas, configured permission, workspace and watcher, proof checks.
- Closure path: User prompt → model stream → tool calls → tool execution responses in history → new turn or answer.
- Why this is / is not agent-owned: Runtime transports/enforces choices; removing model leaves no discretionary action sequence.
- Evidence: [src/harness.rs#L1274-L1389](https://github.com/Hash-7777/HashGentic-CLI/blob/2fd37a035989c2d145607a6b2ce8574cd4f3126c/src/harness.rs#L1274-L1389); [src/harness.rs#L1508-L1551](https://github.com/Hash-7777/HashGentic-CLI/blob/2fd37a035989c2d145607a6b2ce8574cd4f3126c/src/harness.rs#L1508-L1551); [src/harness.rs#L1748-L1800](https://github.com/Hash-7777/HashGentic-CLI/blob/2fd37a035989c2d145607a6b2ce8574cd4f3126c/src/harness.rs#L1748-L1800); [src/headless.rs#L68-L104](https://github.com/Hash-7777/HashGentic-CLI/blob/2fd37a035989c2d145607a6b2ce8574cd4f3126c/src/headless.rs#L68-L104); [src/harness.rs#L3234-L3261](https://github.com/Hash-7777/HashGentic-CLI/blob/2fd37a035989c2d145607a6b2ce8574cd4f3126c/src/harness.rs#L3234-L3261)
- Basis: structural
- Confidence: high
- Caveats: Manual/plan-only settings constrain action; autonomous operational mode exists without manual per-call selection.
- Boundary reachability: Headless creates Run and calls go_guarded; Run.go calls turn and actual tool dispatcher; optional helpers use same supplied model loop with restricted tools.

## S2 — Coordination

- State: —
- Function: Stabilize interference among distinct operations.
- Disturbance / variety regulated: Parallel helper work and hypothetical duplicate reads or conflicting findings.
- Decisive decision or feedback right: No shipped S2-specific conflict attenuation choice/feedback.
- Decision owner: Parent model assigns self-contained research tasks; fixed join and read-only restrictions.
- Supporting / enforcement mechanisms: Bounded helper count, restricted tools, shared mutex workspace, joined reports.
- Closure path: Parent supplies task list → independent read-only helper runs → aggregate reports returned to caller; no inter-helper collision resolution feedback.
- Why this is / is not agent-owned: Delegation and deterministic separation of read/write capabilities are not an agent-owned inter-S1 coordination relation.
- Evidence: [src/harness.rs#L1329-L1341](https://github.com/Hash-7777/HashGentic-CLI/blob/2fd37a035989c2d145607a6b2ce8574cd4f3126c/src/harness.rs#L1329-L1341); [src/harness.rs#L2167-L2232](https://github.com/Hash-7777/HashGentic-CLI/blob/2fd37a035989c2d145607a6b2ce8574cd4f3126c/src/harness.rs#L2167-L2232); [src/harness.rs#L3234-L3261](https://github.com/Hash-7777/HashGentic-CLI/blob/2fd37a035989c2d145607a6b2ce8574cd4f3126c/src/harness.rs#L3234-L3261); [src/harness.rs#L3734-L3746](https://github.com/Hash-7777/HashGentic-CLI/blob/2fd37a035989c2d145607a6b2ce8574cd4f3126c/src/harness.rs#L3734-L3746); [src/settings.rs#L46-L58](https://github.com/Hash-7777/HashGentic-CLI/blob/2fd37a035989c2d145607a6b2ce8574cd4f3126c/src/settings.rs#L46-L58)
- Basis: structural
- Confidence: high
- Caveats: Do not dismiss the real concurrent helpers; distinguish their read-only result flow from S2-specific regulation.

### Absence scope

- Surfaces inspected: Helper creation/permissions, task join, tool restrictions, workspace locking, interactive/headless entry.
- Plausible first-party paths checked: Conflicts during file writes, duplicate helper reading, reports and fixed bounds.
- Why no material first-party path remains: No supplied conflict report and adjustment path among independent operations; read-only helper reports are returned to the parent for task synthesis.

## S3 — Inside-and-now control

- State: —
- Function: Whole-system current regulation and allocation.
- Disturbance / variety regulated: Local task progress, repeated edits, failed commands and model availability.
- Decisive decision or feedback right: No discretionary whole-operation resource/commitment decision owner in shipped workflow.
- Decision owner: Parent run model decomposes task; user approves permissions; deterministic Watch selects prewritten verdict.
- Supporting / enforcement mechanisms: Progress watcher, step caps, backup model, operator meter, permissions.
- Closure path: Task observations → Watch warning/stop → subsequent turn or termination; parent launches research helpers for one task.
- Why this is / is not agent-owned: Watch enforces predetermined thresholds and task-local outcome, not a whole-system current-control right.
- Evidence: [src/policy.rs#L23-L150](https://github.com/Hash-7777/HashGentic-CLI/blob/2fd37a035989c2d145607a6b2ce8574cd4f3126c/src/policy.rs#L23-L150); [src/harness.rs#L1768-L1800](https://github.com/Hash-7777/HashGentic-CLI/blob/2fd37a035989c2d145607a6b2ce8574cd4f3126c/src/harness.rs#L1768-L1800); [src/harness.rs#L1100-L1133](https://github.com/Hash-7777/HashGentic-CLI/blob/2fd37a035989c2d145607a6b2ce8574cd4f3126c/src/harness.rs#L1100-L1133); [src/harness.rs#L3234-L3261](https://github.com/Hash-7777/HashGentic-CLI/blob/2fd37a035989c2d145607a6b2ce8574cd4f3126c/src/harness.rs#L3234-L3261); [src/app.rs#L1519-L1553](https://github.com/Hash-7777/HashGentic-CLI/blob/2fd37a035989c2d145607a6b2ce8574cd4f3126c/src/app.rs#L1519-L1553); [src/settings.rs#L24-L58](https://github.com/Hash-7777/HashGentic-CLI/blob/2fd37a035989c2d145607a6b2ce8574cd4f3126c/src/settings.rs#L24-L58)
- Basis: structural
- Confidence: high
- Caveats: Single run may have meaningful progress regulation; no separate aggregate control scope across operating commitments is shown.

### Absence scope

- Surfaces inspected: Run watcher, helper assignment, meter, permission events, model fallback settings.
- Plausible first-party paths checked: Repeated-failure/step intervention, operator stop, helper allocation and budget, backup model.
- Why no material first-party path remains: No multi-commitment regulatory loop with whole-system scope and returned discretionary allocation; local controls and decomposition are bounded to one user request.

## S3* — Complementary audit

- State: —
- Function: Alternative independent operational audit judgment.
- Disturbance / variety regulated: Potential false report of completed code or rendered output.
- Decisive decision or feedback right: No dedicated complementary audit owner/returned judgment path distinguished from same-task validation.
- Decision owner: Same Run triggers prove and may call render checks/read-only helpers.
- Supporting / enforcement mechanisms: Native test command, explicit test output, sampled artifacts, audit metadata and read-only reports.
- Closure path: After relevant code changes Run proves behavior and may inject test failure into same model history; film stills return to same agent. Helpers receive generic research tasks rather than a shipped independent audit assignment/control path.
- Why this is / is not agent-owned: Direct artifact checking is real, but ordinary production proof and generic helpers do not establish complementary independent audit.
- Evidence: [src/harness.rs#L1381-L1390](https://github.com/Hash-7777/HashGentic-CLI/blob/2fd37a035989c2d145607a6b2ce8574cd4f3126c/src/harness.rs#L1381-L1390); [src/harness.rs#L1465-L1485](https://github.com/Hash-7777/HashGentic-CLI/blob/2fd37a035989c2d145607a6b2ce8574cd4f3126c/src/harness.rs#L1465-L1485); [src/harness.rs#L2683-L2718](https://github.com/Hash-7777/HashGentic-CLI/blob/2fd37a035989c2d145607a6b2ce8574cd4f3126c/src/harness.rs#L2683-L2718); [src/harness.rs#L2167-L2232](https://github.com/Hash-7777/HashGentic-CLI/blob/2fd37a035989c2d145607a6b2ce8574cd4f3126c/src/harness.rs#L2167-L2232); [src/harness.rs#L3234-L3261](https://github.com/Hash-7777/HashGentic-CLI/blob/2fd37a035989c2d145607a6b2ce8574cd4f3126c/src/harness.rs#L3234-L3261); [src/harness.rs#L1128-L1133](https://github.com/Hash-7777/HashGentic-CLI/blob/2fd37a035989c2d145607a6b2ce8574cd4f3126c/src/harness.rs#L1128-L1133)
- Basis: structural
- Confidence: high
- Caveats: The same runtime can inspect raw artifacts; no claim that raw tests are unreliable, only lack of organizational complementary audit ownership.

### Absence scope

- Surfaces inspected: Proof loop, film frame comparator, generic helper reports, audit logging, interactive events.
- Plausible first-party paths checked: Raw tests and sampled images, alternative helper reading, user viewing displayed diff.
- Why no material first-party path remains: No separate claim-specific independent audit judgment and feedback to control is supplied; normal same-run production QA is credited only as support.

## S4 — Outside-and-then intelligence

- State: —
- Function: Future capability adaptation in relation to external environment.
- Disturbance / variety regulated: Model availability/size, missing helper binaries, accumulated task lessons.
- Decisive decision or feedback right: No supplied externally prospective adaptation option decision and return; current task repairs only.
- Decision owner: Operator selects configured models/permissions and approves task dependency installs; model saves facts/lessons.
- Supporting / enforcement mechanisms: Fit by model size, backup model, host facts and installation/verification flow.
- Closure path: Current dependency missing → ask → install/test → resume current render/task; memory lessons may affect later prompts but no external prospective choice process.
- Why this is / is not agent-owned: Existing mechanisms fit or repair present execution; they do not supply a differentiated future capability adaptation loop.
- Evidence: [src/harness.rs#L1338-L1358](https://github.com/Hash-7777/HashGentic-CLI/blob/2fd37a035989c2d145607a6b2ce8574cd4f3126c/src/harness.rs#L1338-L1358); [src/harness.rs#L2562-L2614](https://github.com/Hash-7777/HashGentic-CLI/blob/2fd37a035989c2d145607a6b2ce8574cd4f3126c/src/harness.rs#L2562-L2614); [src/harness.rs#L2690-L2718](https://github.com/Hash-7777/HashGentic-CLI/blob/2fd37a035989c2d145607a6b2ce8574cd4f3126c/src/harness.rs#L2690-L2718); [src/settings.rs#L24-L58](https://github.com/Hash-7777/HashGentic-CLI/blob/2fd37a035989c2d145607a6b2ce8574cd4f3126c/src/settings.rs#L24-L58); [src/memory.rs#L96-L135](https://github.com/Hash-7777/HashGentic-CLI/blob/2fd37a035989c2d145607a6b2ce8574cd4f3126c/src/memory.rs#L96-L135); [src/harness.rs#L361-L411](https://github.com/Hash-7777/HashGentic-CLI/blob/2fd37a035989c2d145607a6b2ce8574cd4f3126c/src/harness.rs#L361-L411)
- Basis: structural
- Confidence: high
- Caveats: Installations can persist and model settings affect later runs, but cited decisions solve present task/configuration needs, not a shipped outside-and-then operating mode.

### Absence scope

- Surfaces inspected: Model picker/backup/settings, fit, host facts, install and media paths, memory.
- Plausible first-party paths checked: Dependency acquisition consent, model failover, learned lessons, web research.
- Why no material first-party path remains: No shipped adaptation-options loop relating external possible futures to deployment capabilities and choice return beyond present execution and setup.

## S5 — Policy and identity

- State: —
- Function: Resolve ultimate policy/identity at the local deployment boundary.
- Disturbance / variety regulated: User tradeoff, access restrictions, permission mode.
- Decisive decision or feedback right: No identity-level decisive policy closure.
- Decision owner: Operator sets permissions and approves individual actions; static user/project rules.
- Supporting / enforcement mechanisms: Prompt and configured permission modes, grants, denylist and per-action reply channel.
- Closure path: Config/approval constrains selected writes and tools; no supplied ultimate-policy problem route and authoritative return.
- Why this is / is not agent-owned: Generic user choice, grant and static prompt do not establish S5.
- Evidence: [src/harness.rs#L361-L411](https://github.com/Hash-7777/HashGentic-CLI/blob/2fd37a035989c2d145607a6b2ce8574cd4f3126c/src/harness.rs#L361-L411); [src/harness.rs#L1100-L1133](https://github.com/Hash-7777/HashGentic-CLI/blob/2fd37a035989c2d145607a6b2ce8574cd4f3126c/src/harness.rs#L1100-L1133); [src/harness.rs#L2136-L2166](https://github.com/Hash-7777/HashGentic-CLI/blob/2fd37a035989c2d145607a6b2ce8574cd4f3126c/src/harness.rs#L2136-L2166); [src/settings.rs#L52-L66](https://github.com/Hash-7777/HashGentic-CLI/blob/2fd37a035989c2d145607a6b2ce8574cd4f3126c/src/settings.rs#L52-L66); [src/agent.rs#L142-L157](https://github.com/Hash-7777/HashGentic-CLI/blob/2fd37a035989c2d145607a6b2ce8574cd4f3126c/src/agent.rs#L142-L157); [src/headless.rs#L68-L95](https://github.com/Hash-7777/HashGentic-CLI/blob/2fd37a035989c2d145607a6b2ce8574cd4f3126c/src/headless.rs#L68-L95)
- Basis: structural
- Confidence: high
- Caveats: Manual/auto/god etc are real user-selected permissions; do not infer identity/policy dispute closure from them.

### Absence scope

- Surfaces inspected: System prompt, policy modes, grants, project instructions, interactive/headless reply.
- Plausible first-party paths checked: Durable settings and Always grant, user questions, project notes and refusal.
- Why no material first-party path remains: Choices select task execution policy/configuration; no identity or ultimate-purpose regulation path beyond them.

## Recursion

Helpers have local research decisions but their read-only boundaries and report join do not establish complete recursive organizational viability.

## Variety and escalation

Model actions absorb environmental variation; bounded watcher, permission gates, proof and output compression attenuate error/loop variety. User can answer or deny actions. No distinct algedonic channel established.

## Evidence gaps

Pinned source review only; no live provider, helper-concurrency, media rendering or installation test. External model/third-party tool internals excluded. Negative findings bounded to shipped modes.
