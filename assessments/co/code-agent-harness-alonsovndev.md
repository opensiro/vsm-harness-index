---
harness_id: code-agent-harness-alonsovndev
project_name: Code Agent Harness (alonsovndev)
repository: https://github.com/alonsovndev/code-agent-harness
review_ref: 0399f442a84091526bc96f111964519b63395722
reviewed_at: 2026-12-18
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: excluded-no-agentic-vsm
autonomy_s1: —
autonomy_s2: —
autonomy_s3: —
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---
# Code Agent Harness (alonsovndev)

## Review boundary

- System in focus: The installed cross-provider configuration and launch toolkit, not any one external coding CLI.
- Purpose and identity: Distribute consistent engineering instructions, specialist roles, workflows and evidence contracts across coding assistants.
- Relevant environment: Engineer, local checkout, installed Claude Code, Codex, OpenCode, Copilot or Antigravity CLI, their credentials and tools.
- Standard-distribution boundary: First-party instructions, skills, provider agent definitions, router/handoff/quality-gate contracts, install/verify and launch scripts.
- Credited operating / distribution surfaces: Provider-specific adapters, runnable CLI launch wrapper, role definitions, read-only reviewer, workflow guidance and manual handoff.
- Adjacent first-party surfaces excluded from ownership: Distribution self-tests and package release CI; provider's own model/tool loop, context, subagent runner and credential/session management are external.
- First-party operating / deployment modes considered: Unix/Windows installation; five provider configurations and work/plan/auto launch; manual provider switching and local specialist handoffs.
- Recursion level: One toolkit installation; broader provider-operated coding organization is outside the declared boundary.
- Reviewed revision: 0399f442a84091526bc96f111964519b63395722
- Observation date: 2026-12-18
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The project distributes shared instructions, original skills, named commands and provider-specific agent definitions; installers materialize configuration, verification checks parity, and launch scripts select provider/model/effort/agent and replace the process with the selected CLI. The architecture explicitly states that no agent executor, hosted control plane, cross-provider execution or session sync is supplied. The router and handoff contract instruct those external agents how to select specialists, wait for their findings and review changes.

## Operational model

The engineer launches one vendor CLI in a checkout, the CLI loads applicable configuration, its agent makes coding/tool decisions, and the engineer reviews results and chooses the next action. Removing those external CLI execution loops leaves static role/task contracts, configuration install/verify, and a launcher with no operational agent. No first-party agent runtime/feedback integration implementing the coding operation is supplied. The real first-party role definitions do not make those third-party operating loops toolkit-owned. Proposed disposition: excluded-no-agentic-vsm.

## S1 — Operations

- State: —
- Function: Deliver a coding task on a local project.
- Disturbance / variety regulated: Task, code and environmental variation.
- Decisive decision or feedback right: Next substantive coding action and tool-result response.
- Decision owner: External CLI model/agent; toolkit supplies instructions and launch options.
- Supporting / enforcement mechanisms: Provider-specific role/skill configurations and executable selection.
- Closure path: Engineer selects CLI → exec external process → external agent handles tools/feedback → engineer reviews.
- Why this is / is not agent-owned: Removing external agents leaves no first-party operational loop, even with specialist role definitions retained.
- Evidence: [docs/architecture-overview.md#L9-L20](https://github.com/alonsovndev/code-agent-harness/blob/0399f442a84091526bc96f111964519b63395722/docs/architecture-overview.md#L9-L20); [docs/architecture-overview.md#L39-L61](https://github.com/alonsovndev/code-agent-harness/blob/0399f442a84091526bc96f111964519b63395722/docs/architecture-overview.md#L39-L61); [scripts/run-agent.sh#L92-L125](https://github.com/alonsovndev/code-agent-harness/blob/0399f442a84091526bc96f111964519b63395722/scripts/run-agent.sh#L92-L125)
- Basis: structural
- Confidence: high
- Caveats: Usable configured agents are not denied; the boundary is the toolkit itself.

### Absence scope

- Surfaces inspected: Installation, provider agent definitions, CLI wrapper and documented execution boundary.
- Plausible first-party paths checked: Provider-specific agent invocation, plan/auto modes and installed workflow skills.
- Why no material first-party path remains: Launch is process replacement and feedback stays inside external CLI; no first-party tool execution/result path.

## S2 — Coordination

- State: —
- Function: Attenuate inter-operation interference.
- Disturbance / variety regulated: Cross-domain edits and specialist handoffs.
- Decisive decision or feedback right: Decide specialist sequence and resolve conflicting findings.
- Decision owner: External main agent following router guidance; human switches providers.
- Supporting / enforcement mechanisms: Serial routing rules and structured handoff.
- Closure path: Main agent instructed to wait, summarize results and decide follow-up; no toolkit-owned inter-agent execution path.
- Why this is / is not agent-owned: The guidance is concrete but does not close a first-party agentic S1 coordination relation.
- Evidence: [orchestration/router.md#L44-L63](https://github.com/alonsovndev/code-agent-harness/blob/0399f442a84091526bc96f111964519b63395722/orchestration/router.md#L44-L63); [orchestration/handoff-contract.md#L30-L54](https://github.com/alonsovndev/code-agent-harness/blob/0399f442a84091526bc96f111964519b63395722/orchestration/handoff-contract.md#L30-L54)
- Basis: structural
- Confidence: high
- Caveats: The router is instructional rather than an executable model router.

### Absence scope

- Surfaces inspected: Router, handoff and provider role mappings.
- Plausible first-party paths checked: Serial specialist delegation, scope preservation and cross-provider handoff.
- Why no material first-party path remains: External CLI/engineer owns invocation and result consumption; no in-boundary coordination cycle over toolkit-owned S1s.

## S3 — Inside-and-now control

- State: —
- Function: Regulate current aggregate work.
- Disturbance / variety regulated: Scope, verification and readiness risk.
- Decisive decision or feedback right: Decide proceed, fix, delegate or approve external action.
- Decision owner: External main agent and engineer.
- Supporting / enforcement mechanisms: Handoff done criteria, review and release approval rules.
- Closure path: External agent reviews returned findings and chooses next step; human explicitly authorizes external actions.
- Why this is / is not agent-owned: First-party workflow contracts guide but do not supply a current-control loop over first-party S1.
- Evidence: [orchestration/router.md#L44-L63](https://github.com/alonsovndev/code-agent-harness/blob/0399f442a84091526bc96f111964519b63395722/orchestration/router.md#L44-L63); [orchestration/handoff-contract.md#L30-L54](https://github.com/alonsovndev/code-agent-harness/blob/0399f442a84091526bc96f111964519b63395722/orchestration/handoff-contract.md#L30-L54)
- Basis: structural
- Confidence: high
- Caveats: Approval instructions are not a native current-control decision channel.

### Absence scope

- Surfaces inspected: Router, handoff contract, launch profiles and quality-gate roles.
- Plausible first-party paths checked: Findings, scope, approval, disposition and next specialist.
- Why no material first-party path remains: No first-party aggregate operational state, decision routing and returned control over qualifying local S1.

## S3* — Complementary audit

- State: —
- Function: Independently inspect operational claims.
- Disturbance / variety regulated: Incorrect completion or unverifiable tests.
- Decisive decision or feedback right: Separate reviewer decides findings and severity from direct worktree evidence.
- Decision owner: External CLI reviewer instantiated by the provider using first-party agent definition.
- Supporting / enforcement mechanisms: Read-only Codex reviewer, concrete output contract, conditional test/security roles.
- Closure path: Reviewer is instructed to inspect worktree and report findings; external main agent or human consumes report.
- Why this is / is not agent-owned: Specific independent-review instructions are substantial, but still rely on external provider invocation/return and do not audit toolkit-owned S1.
- Evidence: [agents/codex/code-review.toml#L1-L26](https://github.com/alonsovndev/code-agent-harness/blob/0399f442a84091526bc96f111964519b63395722/agents/codex/code-review.toml#L1-L26); [agents/codex/code-review.toml#L28-L55](https://github.com/alonsovndev/code-agent-harness/blob/0399f442a84091526bc96f111964519b63395722/agents/codex/code-review.toml#L28-L55); [orchestration/router.md#L44-L63](https://github.com/alonsovndev/code-agent-harness/blob/0399f442a84091526bc96f111964519b63395722/orchestration/router.md#L44-L63); [orchestration/handoff-contract.md#L30-L54](https://github.com/alonsovndev/code-agent-harness/blob/0399f442a84091526bc96f111964519b63395722/orchestration/handoff-contract.md#L30-L54)
- Basis: structural
- Confidence: high
- Caveats: Codex read-only setting is concrete; other provider enforcement varies. No assertion that reviews are ineffective.

### Absence scope

- Surfaces inspected: Provider reviewer role, handoff template, conditional independent checks and execution boundary.
- Plausible first-party paths checked: Independent worktree inspection, severity report and review-before-done rule.
- Why no material first-party path remains: Absent first-party operational agent and first-party audit invocation/return path; configurations alone do not close organizational S3*.

## S4 — Outside-and-then intelligence

- State: —
- Function: Prospective adaptation of capability.
- Disturbance / variety regulated: Provider/configuration evolution and changing project stacks.
- Decisive decision or feedback right: Choose future organizational capabilities from external possibilities.
- Decision owner: Maintainer/operator selects provider, profile and configuration changes.
- Supporting / enforcement mechanisms: Shared version-controlled resources, installation and manual handoff.
- Closure path: Engineer installs/updates or switches provider and resumes manually.
- Why this is / is not agent-owned: No first-party prospective sensing/options/choice/return loop; distribution maintenance is not adaptive intelligence.
- Evidence: [docs/architecture-overview.md#L9-L20](https://github.com/alonsovndev/code-agent-harness/blob/0399f442a84091526bc96f111964519b63395722/docs/architecture-overview.md#L9-L20); [docs/architecture-overview.md#L39-L61](https://github.com/alonsovndev/code-agent-harness/blob/0399f442a84091526bc96f111964519b63395722/docs/architecture-overview.md#L39-L61); [scripts/run-agent.sh#L92-L125](https://github.com/alonsovndev/code-agent-harness/blob/0399f442a84091526bc96f111964519b63395722/scripts/run-agent.sh#L92-L125); [orchestration/router.md#L44-L63](https://github.com/alonsovndev/code-agent-harness/blob/0399f442a84091526bc96f111964519b63395722/orchestration/router.md#L44-L63); [orchestration/handoff-contract.md#L30-L54](https://github.com/alonsovndev/code-agent-harness/blob/0399f442a84091526bc96f111964519b63395722/orchestration/handoff-contract.md#L30-L54)
- Basis: structural
- Confidence: high
- Caveats: The toolkit supports future configuration updates without establishing S4.

### Absence scope

- Surfaces inspected: Distribution channels, provider launch profiles, switching guide, routing roles.
- Plausible first-party paths checked: Version updates, profile fit, switching tools and architecture planning.
- Why no material first-party path remains: No supplied externally prospective adaptation decision process returning to local agentic operations.

## S5 — Policy and identity

- State: —
- Function: Resolve ultimate organizational policy.
- Disturbance / variety regulated: Permission/approval and scope disputes.
- Decisive decision or feedback right: Choose binding policy or identity under competing requirements.
- Decision owner: Engineer/developer of instructions; external CLI enforces its own permissions.
- Supporting / enforcement mechanisms: Static guidance, read-only roles, no autonomous external action.
- Closure path: Engineer chooses permissions and approves individual external action; external CLI follows rules.
- Why this is / is not agent-owned: Static workflow norms and user choice are not an ultimate-policy closure at an operational first-party boundary.
- Evidence: [orchestration/router.md#L44-L63](https://github.com/alonsovndev/code-agent-harness/blob/0399f442a84091526bc96f111964519b63395722/orchestration/router.md#L44-L63); [orchestration/handoff-contract.md#L30-L54](https://github.com/alonsovndev/code-agent-harness/blob/0399f442a84091526bc96f111964519b63395722/orchestration/handoff-contract.md#L30-L54); [docs/architecture-overview.md#L9-L20](https://github.com/alonsovndev/code-agent-harness/blob/0399f442a84091526bc96f111964519b63395722/docs/architecture-overview.md#L9-L20); [docs/architecture-overview.md#L39-L61](https://github.com/alonsovndev/code-agent-harness/blob/0399f442a84091526bc96f111964519b63395722/docs/architecture-overview.md#L39-L61); [scripts/run-agent.sh#L92-L125](https://github.com/alonsovndev/code-agent-harness/blob/0399f442a84091526bc96f111964519b63395722/scripts/run-agent.sh#L92-L125)
- Basis: structural
- Confidence: high
- Caveats: Do not transfer provider permission internals into this toolkit.

### Absence scope

- Surfaces inspected: Permissions and release rules, deployment architecture, role contracts and launch options.
- Plausible first-party paths checked: Explicit approvals, role isolation and policy constraints.
- Why no material first-party path remains: No first-party ultimate-policy decision/return path distinct from static configuration and per-action consent.

## Recursion

Specialists are defined and provider-executed; no evidence of recursively viable units inside the toolkit itself.

## Variety and escalation

Role selection, serial handoff, checklists and read-only review attenuate engineering-work variety in externally operated sessions. The toolkit does not own those sessions or establish a distinct algedonic channel.

## Evidence gaps

Exact-revision static source inspection only; no provider credentials, installed runtime trials or observed cross-provider execution. Exclusion is limited to this toolkit, not its usefulness nor the VSM properties of any external CLI.
