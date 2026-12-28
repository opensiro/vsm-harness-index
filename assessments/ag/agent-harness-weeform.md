---
harness_id: agent-harness-weeform
project_name: Agent Harness (weeform)
repository: https://github.com/weeform/agent-harness
review_ref: 48fc58063c5b43933cea322701d864f7b7a53fcd
reviewed_at: 2026-12-28
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.10
profile_version: 0.2.4
assessment_procedure_version: 0.3.10
status: excluded-no-agentic-vsm
autonomy_s1: —
autonomy_s2: —
autonomy_s3: —
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---

# Agent Harness (weeform)

## Review boundary

- System in focus: The weeform configuration distribution and its shipped workflow artifacts for multiple installed coding clients.
- Purpose and identity: Maintain one source of agent guidance and project it into installed clients, including role definitions, review procedures, commands and supporting scripts.
- Relevant environment: A personal development workspace, operators, externally installed clients and optional per-device external services.
- Standard-distribution boundary: Canonical content, enabled client adapters, generator/check/deployment engine and distributed scripts. Native clients are separate systems.
- Credited operating / distribution surfaces: Build, status, doctor and deploy for Claude Code, OpenCode, Codex CLI and DeepSeek Harness, plus their projected prompts and utility hooks.
- Adjacent first-party surfaces excluded from ownership: Tool/model decisions inside the native clients, repository dogfood settings, device settings, workplace repositories, and per-device MCP credential registration.
- First-party operating / deployment modes considered: Each enabled adapter and the manually invoked overnight, commit review, model probe and optional external-search tool surfaces.
- Recursion level: One distribution and its administrator. An external coding client using the generated instructions remains separately assessable.
- Reviewed revision: 48fc58063c5b43933cea322701d864f7b7a53fcd
- Observation date: 2026-12-28
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.10
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.10

## Repository architecture

The manifest inventories canonical content. The CLI compiles the chosen adapters, compares expected and actual files, and applies copy/backup operations. The rendered outputs depend on the native clients for behavior. [manifest.yaml](https://github.com/weeform/agent-harness/blob/48fc58063c5b43933cea322701d864f7b7a53fcd/manifest.yaml), [bin/harness/cli.py](https://github.com/weeform/agent-harness/blob/48fc58063c5b43933cea322701d864f7b7a53fcd/bin/harness/cli.py), [bin/harness/planner.py](https://github.com/weeform/agent-harness/blob/48fc58063c5b43933cea322701d864f7b7a53fcd/bin/harness/planner.py), [bin/harness/executor.py](https://github.com/weeform/agent-harness/blob/48fc58063c5b43933cea322701d864f7b7a53fcd/bin/harness/executor.py), [ARCHITECTURE.md](https://github.com/weeform/agent-harness/blob/48fc58063c5b43933cea322701d864f7b7a53fcd/ARCHITECTURE.md).

## Operational model

A human invokes the compiler/deployer and the client loads generated policy and role content. Helper scripts implement discrete checks and tools. The overnight recipe delegates model and action feedback to the connected client. The distribution lacks its own model tool loop in this boundary.

## S1 — Operations

- State: —
- Function: Model-directed operational action against the environment.
- Disturbance / variety regulated: Varied coding tasks, tool results and repository changes.
- Decisive decision or feedback right: No first-party model tool/observation closure was found in the distribution.
- Decision owner: External native client owns model and tool turns; user selects a workflow; the compiler owns deterministic projection.
- Supporting / enforcement mechanisms: Generated commands, native adapter overlays, scripts for git classification and optional search.
- Closure path: Build plan → deploy files → client reload; any coding/feedback loop runs under that separately installed client.
- Boundary reachability: Checked executable dispatch, all enabled adapter output classes, overnight command and search MCP server.
- Why this is / is not agent-owned: Role prompts and the search tool are shipped, but tool invocation, observation interpretation and subsequent action depend on the external client.
- Evidence: [manifest.yaml](https://github.com/weeform/agent-harness/blob/48fc58063c5b43933cea322701d864f7b7a53fcd/manifest.yaml), [bin/harness/cli.py](https://github.com/weeform/agent-harness/blob/48fc58063c5b43933cea322701d864f7b7a53fcd/bin/harness/cli.py), [canonical/commands/user/overnight.md](https://github.com/weeform/agent-harness/blob/48fc58063c5b43933cea322701d864f7b7a53fcd/canonical/commands/user/overnight.md), [canonical/agents/engineer.md](https://github.com/weeform/agent-harness/blob/48fc58063c5b43933cea322701d864f7b7a53fcd/canonical/agents/engineer.md), [canonical/scripts/deepseek_search_mcp.py](https://github.com/weeform/agent-harness/blob/48fc58063c5b43933cea322701d864f7b7a53fcd/canonical/scripts/deepseek_search_mcp.py#L157-L182)
- Basis: structural
- Confidence: high
- Caveats: Exclusion concerns the distribution as system-in-focus; it does not assess a particular client plus device configuration.

### Absence scope

- Surfaces inspected: [manifest.yaml](https://github.com/weeform/agent-harness/blob/48fc58063c5b43933cea322701d864f7b7a53fcd/manifest.yaml), [bin/harness/cli.py](https://github.com/weeform/agent-harness/blob/48fc58063c5b43933cea322701d864f7b7a53fcd/bin/harness/cli.py), [canonical/commands/user/overnight.md](https://github.com/weeform/agent-harness/blob/48fc58063c5b43933cea322701d864f7b7a53fcd/canonical/commands/user/overnight.md), [canonical/agents/engineer.md](https://github.com/weeform/agent-harness/blob/48fc58063c5b43933cea322701d864f7b7a53fcd/canonical/agents/engineer.md), [canonical/scripts/deepseek_search_mcp.py](https://github.com/weeform/agent-harness/blob/48fc58063c5b43933cea322701d864f7b7a53fcd/canonical/scripts/deepseek_search_mcp.py#L157-L182)
- Plausible first-party paths checked: Checked executable dispatch, all enabled adapter output classes, overnight command and search MCP server.
- Why no material first-party path remains: Role prompts and the search tool are shipped, but tool invocation, observation interpretation and subsequent action depend on the external client.

## S2 — Coordination

- State: —
- Function: Stabilization between distinct operational units.
- Disturbance / variety regulated: Potential conflicts between tasks or delegated coding roles.
- Decisive decision or feedback right: No first-party inter-unit mechanism was found that regulates observable interference and feeds changes back.
- Decision owner: The native parent client owns delegation and tasks; a human or project can supply explicit routing.
- Supporting / enforcement mechanisms: Scope-check and coordination instructions, role cards and adapter overlays.
- Closure path: Instructions guide a client and its runtime may carry results; the distribution does not observe participant state or reconcile conflicting operations.
- Boundary reachability: Checked delegation fallback, role settings and native adapters for an in-bound coordination path.
- Why this is / is not agent-owned: The material is a delegation and sequencing protocol with no bound inter-S1 feedback in the distributed engine.
- Evidence: [canonical/skills/subagent-delegation/SKILL.md](https://github.com/weeform/agent-harness/blob/48fc58063c5b43933cea322701d864f7b7a53fcd/canonical/skills/subagent-delegation/SKILL.md), [canonical/principles/memory/subagents.md](https://github.com/weeform/agent-harness/blob/48fc58063c5b43933cea322701d864f7b7a53fcd/canonical/principles/memory/subagents.md), [adapters/claude/adapter.yaml](https://github.com/weeform/agent-harness/blob/48fc58063c5b43933cea322701d864f7b7a53fcd/adapters/claude/adapter.yaml), [adapters/dsh/adapter.yaml](https://github.com/weeform/agent-harness/blob/48fc58063c5b43933cea322701d864f7b7a53fcd/adapters/dsh/adapter.yaml)
- Basis: structural
- Confidence: high
- Caveats: The docs acknowledge that some runtimes do not offer a role/preset argument.

### Absence scope

- Surfaces inspected: [canonical/skills/subagent-delegation/SKILL.md](https://github.com/weeform/agent-harness/blob/48fc58063c5b43933cea322701d864f7b7a53fcd/canonical/skills/subagent-delegation/SKILL.md), [canonical/principles/memory/subagents.md](https://github.com/weeform/agent-harness/blob/48fc58063c5b43933cea322701d864f7b7a53fcd/canonical/principles/memory/subagents.md), [adapters/claude/adapter.yaml](https://github.com/weeform/agent-harness/blob/48fc58063c5b43933cea322701d864f7b7a53fcd/adapters/claude/adapter.yaml), [adapters/dsh/adapter.yaml](https://github.com/weeform/agent-harness/blob/48fc58063c5b43933cea322701d864f7b7a53fcd/adapters/dsh/adapter.yaml)
- Plausible first-party paths checked: Checked delegation fallback, role settings and native adapters for an in-bound coordination path.
- Why no material first-party path remains: The material is a delegation and sequencing protocol with no bound inter-S1 feedback in the distributed engine.

## S3 — Inside-and-now control

- State: —
- Function: Current control across substantive operational units.
- Disturbance / variety regulated: Potential project priorities, resource limits or failed tasks across clients.
- Decisive decision or feedback right: No first-party current system-wide control loop identified.
- Decision owner: Native client coordinator and operator control downstream work; deployment engine reconciles files.
- Supporting / enforcement mechanisms: Status/doctor, context usage script, planning and task-log conventions.
- Closure path: CLI status and repair return to deployment artifacts; external coordinators may change project priorities separately.
- Boundary reachability: Checked engine ledger/planner, visible status paths, workflow instructions and context scripts.
- Why this is / is not agent-owned: The whole-tree view is about configuration materialization and has no current-control actor for ongoing model-run work.
- Evidence: [bin/harness/cli.py](https://github.com/weeform/agent-harness/blob/48fc58063c5b43933cea322701d864f7b7a53fcd/bin/harness/cli.py), [bin/harness/planner.py](https://github.com/weeform/agent-harness/blob/48fc58063c5b43933cea322701d864f7b7a53fcd/bin/harness/planner.py), [canonical/principles/memory/workflow-discipline.md](https://github.com/weeform/agent-harness/blob/48fc58063c5b43933cea322701d864f7b7a53fcd/canonical/principles/memory/workflow-discipline.md), [canonical/scripts/context-usage.py](https://github.com/weeform/agent-harness/blob/48fc58063c5b43933cea322701d864f7b7a53fcd/canonical/scripts/context-usage.py)
- Basis: structural
- Confidence: high
- Caveats: Config drift management is implemented and operational.

### Absence scope

- Surfaces inspected: [bin/harness/cli.py](https://github.com/weeform/agent-harness/blob/48fc58063c5b43933cea322701d864f7b7a53fcd/bin/harness/cli.py), [bin/harness/planner.py](https://github.com/weeform/agent-harness/blob/48fc58063c5b43933cea322701d864f7b7a53fcd/bin/harness/planner.py), [canonical/principles/memory/workflow-discipline.md](https://github.com/weeform/agent-harness/blob/48fc58063c5b43933cea322701d864f7b7a53fcd/canonical/principles/memory/workflow-discipline.md), [canonical/scripts/context-usage.py](https://github.com/weeform/agent-harness/blob/48fc58063c5b43933cea322701d864f7b7a53fcd/canonical/scripts/context-usage.py)
- Plausible first-party paths checked: Checked engine ledger/planner, visible status paths, workflow instructions and context scripts.
- Why no material first-party path remains: The whole-tree view is about configuration materialization and has no current-control actor for ongoing model-run work.

## S3* — Complementary audit

- State: —
- Function: Complementary audit of an operational claim.
- Disturbance / variety regulated: A staged change may differ from the implementation claim or fail review.
- Decisive decision or feedback right: The commit protocol specifies a fresh review verdict, but does not bind reviewer identity, alternate access and control return in the executable distribution.
- Decision owner: An external fresh-context reviewer makes judgments; the caller checks their receipt and the operator can control commit consent.
- Supporting / enforcement mechanisms: Staged-diff lane script, staged fingerprint, reviewer template and return instructions.
- Closure path: The workflow instructs a hosted caller to use findings before committing. The script classifies file changes and does not instantiate or attest the review loop.
- Boundary reachability: Checked the commit and overnight gates, reviewer role/spawn instructions and classifier for executable independent access and subsequent control wiring.
- Why this is / is not agent-owned: A complementary review procedure is documented and distributed. Its reviewer, contextual isolation and control closure depend on external client/operator orchestration at this assessed boundary.
- Evidence: [canonical/commands/user/commit.md](https://github.com/weeform/agent-harness/blob/48fc58063c5b43933cea322701d864f7b7a53fcd/canonical/commands/user/commit.md#L18-L55), [canonical/principles/memory/review-ceremony.md](https://github.com/weeform/agent-harness/blob/48fc58063c5b43933cea322701d864f7b7a53fcd/canonical/principles/memory/review-ceremony.md#L28-L65), [canonical/principles/memory/subagents.md](https://github.com/weeform/agent-harness/blob/48fc58063c5b43933cea322701d864f7b7a53fcd/canonical/principles/memory/subagents.md#L94-L106), [canonical/scripts/commit-lane.py](https://github.com/weeform/agent-harness/blob/48fc58063c5b43933cea322701d864f7b7a53fcd/canonical/scripts/commit-lane.py)
- Basis: structural
- Confidence: high
- Caveats: The pinned evidence is stronger than routine lint and supports a separate composite deployment assessment if a specific runtime is declared.

### Absence scope

- Surfaces inspected: [canonical/commands/user/commit.md](https://github.com/weeform/agent-harness/blob/48fc58063c5b43933cea322701d864f7b7a53fcd/canonical/commands/user/commit.md#L18-L55), [canonical/principles/memory/review-ceremony.md](https://github.com/weeform/agent-harness/blob/48fc58063c5b43933cea322701d864f7b7a53fcd/canonical/principles/memory/review-ceremony.md#L28-L65), [canonical/principles/memory/subagents.md](https://github.com/weeform/agent-harness/blob/48fc58063c5b43933cea322701d864f7b7a53fcd/canonical/principles/memory/subagents.md#L94-L106), [canonical/scripts/commit-lane.py](https://github.com/weeform/agent-harness/blob/48fc58063c5b43933cea322701d864f7b7a53fcd/canonical/scripts/commit-lane.py)
- Plausible first-party paths checked: Checked the commit and overnight gates, reviewer role/spawn instructions and classifier for executable independent access and subsequent control wiring.
- Why no material first-party path remains: A complementary review procedure is documented and distributed. Its reviewer, contextual isolation and control closure depend on external client/operator orchestration at this assessed boundary.

## S4 — Outside-and-then intelligence

- State: —
- Function: Externally informed prospective adaptation of the harness.
- Disturbance / variety regulated: Model catalog availability changes or access errors.
- Decisive decision or feedback right: No in-boundary prospective capability choice was evidenced.
- Decision owner: User invokes the probe, whose script maps provider status to predetermined OpenCode flags.
- Supporting / enforcement mechanisms: Provider probes, eligibility filters, managed state and configuration writeback.
- Closure path: Status checks may disable or restore a model in the external OpenCode profile.
- Boundary reachability: Checked the user-only probe command, provider diagnostics and the concrete config-write path.
- Why this is / is not agent-owned: The closed helper responds to current provider availability, and changes an adjacent profile by fixed rules. It does not generate prospective alternatives for the assessed distribution or return a capability decision into its current control.
- Evidence: [canonical/commands/user/probe-models.md](https://github.com/weeform/agent-harness/blob/48fc58063c5b43933cea322701d864f7b7a53fcd/canonical/commands/user/probe-models.md), [canonical/scripts/probe-models.mjs](https://github.com/weeform/agent-harness/blob/48fc58063c5b43933cea322701d864f7b7a53fcd/canonical/scripts/probe-models.mjs#L289-L385), [adapters/opencode/adapter.yaml](https://github.com/weeform/agent-harness/blob/48fc58063c5b43933cea322701d864f7b7a53fcd/adapters/opencode/adapter.yaml)
- Basis: structural
- Confidence: high
- Caveats: The supported provider probe is credited as an actual deterministic adaptation utility.

### Absence scope

- Surfaces inspected: [canonical/commands/user/probe-models.md](https://github.com/weeform/agent-harness/blob/48fc58063c5b43933cea322701d864f7b7a53fcd/canonical/commands/user/probe-models.md), [canonical/scripts/probe-models.mjs](https://github.com/weeform/agent-harness/blob/48fc58063c5b43933cea322701d864f7b7a53fcd/canonical/scripts/probe-models.mjs#L289-L385), [adapters/opencode/adapter.yaml](https://github.com/weeform/agent-harness/blob/48fc58063c5b43933cea322701d864f7b7a53fcd/adapters/opencode/adapter.yaml)
- Plausible first-party paths checked: Checked the user-only probe command, provider diagnostics and the concrete config-write path.
- Why no material first-party path remains: The closed helper responds to current provider availability, and changes an adjacent profile by fixed rules. It does not generate prospective alternatives for the assessed distribution or return a capability decision into its current control.

## S5 — Policy and identity

- State: —
- Function: Ultimate identity and policy decision of the distributed harness.
- Disturbance / variety regulated: Conflicting user, project or workstation requirements could change the mandate.
- Decisive decision or feedback right: No operating-system identity policy decision/return path identified inside this distribution.
- Decision owner: Repository author defines defaults; administrator selects deployment; users of an external client decide their own commitments.
- Supporting / enforcement mechanisms: Canonical identity and refusal prompts, manual consent and scope rules.
- Closure path: Content revisions feed another render/deploy; runtime issues requiring human judgment return in the external conversation.
- Boundary reachability: Checked identity/refusal, manifest-level constraints and user-only workflow commands.
- Why this is / is not agent-owned: These are real policy inputs and escalation guidance, without a shipped policy-level question resolution and return channel for a constituted agent harness.
- Evidence: [canonical/principles/memory/identity.md](https://github.com/weeform/agent-harness/blob/48fc58063c5b43933cea322701d864f7b7a53fcd/canonical/principles/memory/identity.md), [canonical/principles/memory/refusal-protocol.md](https://github.com/weeform/agent-harness/blob/48fc58063c5b43933cea322701d864f7b7a53fcd/canonical/principles/memory/refusal-protocol.md), [manifest.yaml](https://github.com/weeform/agent-harness/blob/48fc58063c5b43933cea322701d864f7b7a53fcd/manifest.yaml), [canonical/commands/user/overnight.md](https://github.com/weeform/agent-harness/blob/48fc58063c5b43933cea322701d864f7b7a53fcd/canonical/commands/user/overnight.md)
- Basis: structural
- Confidence: high
- Caveats: Maintainer governance and downstream legitimate parent authority are outside this review boundary.

### Absence scope

- Surfaces inspected: [canonical/principles/memory/identity.md](https://github.com/weeform/agent-harness/blob/48fc58063c5b43933cea322701d864f7b7a53fcd/canonical/principles/memory/identity.md), [canonical/principles/memory/refusal-protocol.md](https://github.com/weeform/agent-harness/blob/48fc58063c5b43933cea322701d864f7b7a53fcd/canonical/principles/memory/refusal-protocol.md), [manifest.yaml](https://github.com/weeform/agent-harness/blob/48fc58063c5b43933cea322701d864f7b7a53fcd/manifest.yaml), [canonical/commands/user/overnight.md](https://github.com/weeform/agent-harness/blob/48fc58063c5b43933cea322701d864f7b7a53fcd/canonical/commands/user/overnight.md)
- Plausible first-party paths checked: Checked identity/refusal, manifest-level constraints and user-only workflow commands.
- Why no material first-party path remains: These are real policy inputs and escalation guidance, without a shipped policy-level question resolution and return channel for a constituted agent harness.

## Recursion

One distribution and its administrator. An external coding client using the generated instructions remains separately assessable.

## Variety and escalation

Build/deploy checks handle drift and path faults. Staged-diff classification and explicit authorization reviews guide client behavior. Model probe failure routes filter provider settings deterministically. Human consent and native-client session state remain dependencies.

## Evidence gaps

Pinned source and exact-head upstream [CI run 52054280831](https://github.com/weeform/agent-harness/actions/runs/52054280831) corroborate build, doctor and native tests. Client sessions, workspace state, credentials and provider calls were not exercised.
