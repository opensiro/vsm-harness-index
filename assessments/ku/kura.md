---
harness_id: kura
project_name: Kura
repository: https://github.com/charliie-dev/kura
review_ref: fd1189b12bb1455cea529f430e40f41653d132cd
reviewed_at: 2026-12-13
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: —
autonomy_s3: A(P)
autonomy_s3_star: A
autonomy_s4: P
autonomy_s5: P
---
# Kura

## Review boundary

- System in focus: A local installation of Kura's first-party agent-harness plugins in the supported Claude Code host, with relevant compatible host modes noted.
- Purpose and identity: Provide agent workflows for software review, corrective changes, capability updates and governed contract-first engineering.
- Relevant environment: User, host coding agent and tools, target Git repositories, GitHub Copilot and GHAS, client/provider releases and configuration.
- Standard-distribution boundary: Installed Kura skills, named agents, hook scripts and documented optional plugin combinations. Host inference and generic tools are supporting machinery; no blanket credit for all host capabilities.
- Credited operating / distribution surfaces: copilot-tools review-loop, pr-review, agent-update-check, cloud-model-update, imp and relevant agent-guard/hook surfaces.
- Adjacent first-party surfaces excluded from ownership: Kura repository build/generator, CI and maintenance work; fixtures corroborate wiring but are not operational actors.
- First-party operating / deployment modes considered: Claude Code plugin installs; Grok and Codex compatible hooks/agent-copy modes where documented; pi skills only and external subagent extension not credited.
- Recursion level: Installed workflow harness for target development and review, not Kura's upstream contributor organization.
- Reviewed revision: fd1189b12bb1455cea529f430e40f41653d132cd
- Observation date: 2026-12-13
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The marketplace ships separately installable capabilities. Plugin manifests point to skill procedures, named agents and pre/post-tool hooks; host-specific generated manifests translate tool payloads. The review-loop main agent dispatches leaf roles, makes fixes, persists a round ledger through dedicated scripts, and closes/restarts rounds through explicit push and verification gates. PR review uses selected seats on pinned worktrees and report projection. Client update and model-update skills inspect environmental changes and can apply approved configuration changes. The imp plugin uses an external checker and per-session, single-use user permits for weakening governing contracts. [README.md](https://github.com/charliie-dev/kura/blob/fd1189b12bb1455cea529f430e40f41653d132cd/README.md); [plugins/copilot-tools/plugin.toml](https://github.com/charliie-dev/kura/blob/fd1189b12bb1455cea529f430e40f41653d132cd/plugins/copilot-tools/plugin.toml); [plugins/copilot-tools/skills/review-loop/SKILL.md](https://github.com/charliie-dev/kura/blob/fd1189b12bb1455cea529f430e40f41653d132cd/plugins/copilot-tools/skills/review-loop/SKILL.md); [plugins/pr-review/plugin.toml](https://github.com/charliie-dev/kura/blob/fd1189b12bb1455cea529f430e40f41653d132cd/plugins/pr-review/plugin.toml); [plugins/pr-review/skills/pr-review/SKILL.md](https://github.com/charliie-dev/kura/blob/fd1189b12bb1455cea529f430e40f41653d132cd/plugins/pr-review/skills/pr-review/SKILL.md); [plugins/agent-update-check/skills/agent-update-check/SKILL.md](https://github.com/charliie-dev/kura/blob/fd1189b12bb1455cea529f430e40f41653d132cd/plugins/agent-update-check/skills/agent-update-check/SKILL.md); [plugins/imp/plugin.toml](https://github.com/charliie-dev/kura/blob/fd1189b12bb1455cea529f430e40f41653d132cd/plugins/imp/plugin.toml); [plugins/imp/hooks/imp_permit_gate.py](https://github.com/charliie-dev/kura/blob/fd1189b12bb1455cea529f430e40f41653d132cd/plugins/imp/hooks/imp_permit_gate.py).

## Operational model

The main coding agent makes source changes and the review specialists deliver findings or reports. The installed skill supplies the roles and closed procedures rather than merely relying on host generic agent capability. Review-loop analyst and challenger roles are current-control/audit functions relative to the main producer; merely counting them as S1 peers would double count. Client-configuration changes are another supported task-specific operational mode. The modes need not be active simultaneously.

## S1 — Operations

- State: A
- Function: Produce review results and corrective repository changes in the installed review-loop or PR-review workflows.
- Disturbance / variety regulated: Variable defects, GitHub findings, code and tests.
- Decisive decision or feedback right: Choose evidence, fix implementation and local tool calls; produce review findings.
- Decision owner: Host agent executing first-party Kura skill and named reviewer agents.
- Supporting / enforcement mechanisms: Role prompts, dispatch, state helpers, Git, tool hooks, report projection and tests.
- Closure path: Review-loop Step 4 performs accepted fixes and commits; results enter ledger and challenge/close; PR-review produces report pair from seat results.
- Boundary reachability: Manifest installs the review-loop skill and named agents in Claude Code; README describes compatible host limits.
- Why this is / is not agent-owned: Without the agent, scripts can record and transport results but cannot choose or implement fixes or judge review findings.
- Evidence: [README.md](https://github.com/charliie-dev/kura/blob/fd1189b12bb1455cea529f430e40f41653d132cd/README.md); [plugins/copilot-tools/plugin.toml](https://github.com/charliie-dev/kura/blob/fd1189b12bb1455cea529f430e40f41653d132cd/plugins/copilot-tools/plugin.toml); [plugins/copilot-tools/skills/review-loop/SKILL.md](https://github.com/charliie-dev/kura/blob/fd1189b12bb1455cea529f430e40f41653d132cd/plugins/copilot-tools/skills/review-loop/SKILL.md); [plugins/copilot-tools/agents/review-analyst.md](https://github.com/charliie-dev/kura/blob/fd1189b12bb1455cea529f430e40f41653d132cd/plugins/copilot-tools/agents/review-analyst.md); [plugins/pr-review/skills/pr-review/SKILL.md](https://github.com/charliie-dev/kura/blob/fd1189b12bb1455cea529f430e40f41653d132cd/plugins/pr-review/skills/pr-review/SKILL.md); [plugins/pr-review/agents/code-reviewer.md](https://github.com/charliie-dev/kura/blob/fd1189b12bb1455cea529f430e40f41653d132cd/plugins/pr-review/agents/code-reviewer.md)
- Basis: structural
- Confidence: high
- Caveats: No live model run; host tools and configuration required.


## S2 — Coordination

- State: —
- Function: No distinct agent-owned or constructor-specific inter-S1 anti-oscillation path established at this boundary.
- Disturbance / variety regulated: Potential interference among reviewers and code writer.
- Decisive decision or feedback right: No separate peer coordination decision demonstrated.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Role-dispatch guard, worktree isolation, seat inventory, report projection, handoff.
- Closure path: These constrain role execution and aggregate findings; no separate peer adjustment closure established.
- Why this is / is not agent-owned: Reviewer disputes are audit/control judgments rather than evidence of two independent operational producers regulating mutual interference.
- Evidence: [plugins/copilot-tools/skills/review-loop/SKILL.md](https://github.com/charliie-dev/kura/blob/fd1189b12bb1455cea529f430e40f41653d132cd/plugins/copilot-tools/skills/review-loop/SKILL.md); [plugins/copilot-tools/plugin.toml](https://github.com/charliie-dev/kura/blob/fd1189b12bb1455cea529f430e40f41653d132cd/plugins/copilot-tools/plugin.toml); [plugins/copilot-tools/skills/review-loop/scripts/loop-guard.sh](https://github.com/charliie-dev/kura/blob/fd1189b12bb1455cea529f430e40f41653d132cd/plugins/copilot-tools/skills/review-loop/scripts/loop-guard.sh); [plugins/pr-review/skills/pr-review/SKILL.md](https://github.com/charliie-dev/kura/blob/fd1189b12bb1455cea529f430e40f41653d132cd/plugins/pr-review/skills/pr-review/SKILL.md); [plugins/handoff/skills/handoff/SKILL.md](https://github.com/charliie-dev/kura/blob/fd1189b12bb1455cea529f430e40f41653d132cd/plugins/handoff/skills/handoff/SKILL.md)
- Basis: structural
- Confidence: medium
- Caveats: Role boundaries prevent misdispatch; the guard is advisory, and isolated review seats do not establish independently adjusting production units.

### Absence scope

- Surfaces inspected: Review-loop role contracts/guard, multi-seat PR-review, handoff and report-writing gates.
- Plausible first-party paths checked: Role boundary conflict, duplicate findings, independent review worktrees, handoff and serial fixer.
- Why no material first-party path remains: Reviewers are read-only and the main agent is sole fix writer; cross-seat verification and report aggregation are not a peer operational coordination loop. No separate supplied inter-S1 conflict settlement route was identified.


## S3 — Inside-and-now control

- State: A(P)
- Function: Regulate the whole current PR review/fix round and decide which work commitments proceed.
- Disturbance / variety regulated: Multiple review findings, unresolved fixes, CI failures, risks, finite rounds and external review status.
- Decisive decision or feedback right: Allocate corrective work by accepting/refining/rejecting/deferring findings and decide whether the round may proceed, pause or close; parent resolves reserved trade-offs and override decisions.
- Decision owner: Agent analyst and orchestrator in routine mode; legitimate user/parent for deferred trade-offs, double-refuted changes and explicit risk acceptance.
- Supporting / enforcement mechanisms: Ledger, review poll, fix preflight, proceeds derivation, round cap, record-decision and close-round scripts enforce and record decisions.
- Closure path: Accepted/refined findings become fixes, push-back and follow-ups route differently; challenger verdicts gate rework/push. Parent decisions overwrite defer verdict or record override and resume the same persisted round.
- Boundary reachability: First-party copilot-tools manifest installs review-loop and roles; Steps 2–6 route decisions through its bundled state scripts.
- Why this is / is not agent-owned: Agent judgments choose corrective commitments; scripts do not determine their semantics. User holds reserved whole-round trade-off rights in a distinct parent mode.
- Whole-system current view: Persisted round ledger, reviewed head, review/GHAS comments, CI status, thread resolution and challenger results for this PR.
- Current-control decision scope: Which findings to fix, reject or defer; when work can proceed, be reworked, pushed or terminated.
- Evidence: [plugins/copilot-tools/skills/review-loop/SKILL.md](https://github.com/charliie-dev/kura/blob/fd1189b12bb1455cea529f430e40f41653d132cd/plugins/copilot-tools/skills/review-loop/SKILL.md); [plugins/copilot-tools/agents/review-analyst.md](https://github.com/charliie-dev/kura/blob/fd1189b12bb1455cea529f430e40f41653d132cd/plugins/copilot-tools/agents/review-analyst.md); [plugins/copilot-tools/skills/review-loop/scripts/seed-round.sh](https://github.com/charliie-dev/kura/blob/fd1189b12bb1455cea529f430e40f41653d132cd/plugins/copilot-tools/skills/review-loop/scripts/seed-round.sh); [plugins/copilot-tools/skills/review-loop/scripts/record-decision.sh](https://github.com/charliie-dev/kura/blob/fd1189b12bb1455cea529f430e40f41653d132cd/plugins/copilot-tools/skills/review-loop/scripts/record-decision.sh); [plugins/copilot-tools/skills/review-loop/scripts/close-round.sh](https://github.com/charliie-dev/kura/blob/fd1189b12bb1455cea529f430e40f41653d132cd/plugins/copilot-tools/skills/review-loop/scripts/close-round.sh); [plugins/copilot-tools/skills/review-loop/scripts/terminate-gate.sh](https://github.com/charliie-dev/kura/blob/fd1189b12bb1455cea529f430e40f41653d132cd/plugins/copilot-tools/skills/review-loop/scripts/terminate-gate.sh)
- Basis: structural
- Confidence: high
- Caveats: Scope is the review/fix round rather than enterprise resource allocation; foreign human review remains outside the bot loop.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Analyst and orchestrator | New review findings or simple CI failure | Classify findings, apply selected fixes, rework or close through ledger and gates | [plugins/copilot-tools/skills/review-loop/SKILL.md](https://github.com/charliie-dev/kura/blob/fd1189b12bb1455cea529f430e40f41653d132cd/plugins/copilot-tools/skills/review-loop/SKILL.md); [plugins/copilot-tools/agents/review-analyst.md](https://github.com/charliie-dev/kura/blob/fd1189b12bb1455cea529f430e40f41653d132cd/plugins/copilot-tools/agents/review-analyst.md); [plugins/copilot-tools/skills/review-loop/scripts/close-round.sh](https://github.com/charliie-dev/kura/blob/fd1189b12bb1455cea529f430e40f41653d132cd/plugins/copilot-tools/skills/review-loop/scripts/close-round.sh) |
| Parent (`P`) | User/parent | Deferred trade-off or double-refuted fix | User chooses action or named risk override; record-decision changes ledger and resumed work | [plugins/copilot-tools/skills/review-loop/SKILL.md](https://github.com/charliie-dev/kura/blob/fd1189b12bb1455cea529f430e40f41653d132cd/plugins/copilot-tools/skills/review-loop/SKILL.md); [plugins/copilot-tools/skills/review-loop/scripts/record-decision.sh](https://github.com/charliie-dev/kura/blob/fd1189b12bb1455cea529f430e40f41653d132cd/plugins/copilot-tools/skills/review-loop/scripts/record-decision.sh) |


## S3* — Complementary audit

- State: A
- Function: Challenge the producer's claim that its corrective commit fixes a finding without introducing regressions.
- Disturbance / variety regulated: Ordinary fixer report/commit may hide regressions or widened boundaries.
- Decisive decision or feedback right: Judge each claimed fix CONFIRMED or REFUTED using independent raw commit and behavioral evidence.
- Decision owner: Fresh-context review-challenger agent, distinct from main author.
- Supporting / enforcement mechanisms: Named read/run-only role, dispatch guard, record-challenger, proceeds derivation and close-round gate.
- Closure path: Challenger directly reads named commit diffs and tests edge cases; verdict recorded per commit; refuted fixes rework or require a recorded parent risk decision before push.
- Boundary reachability: Installed review-loop dispatches its bundled named challenger after Step 4 for every commit; no new reviewer construction required.
- Why this is / is not agent-owned: The challenger, not the parser, owns the judgment; removing it removes the independent judgment and the normal proceeds path.
- Claim being audited: Corrective commit satisfies its stated finding and does not introduce unrelated behavior or regressions.
- Ordinary reporting path: Main orchestrator authors fix, commit and ledger record; analyst supplies original rationale.
- Complementary access path: Fresh challenger reads git show of each SHA and cumulative landing state, runs tests/probes independently.
- Independence boundary: Separate named fresh-context non-author read/run-only role; no writes or fixes; host may not fully enforce declared tool restrictions.
- Who acts on findings: Orchestrator reworks refutations; double-refuted risk returns to user; close-round blocks unproceeded changes.
- Evidence: [plugins/copilot-tools/agents/review-challenger.md](https://github.com/charliie-dev/kura/blob/fd1189b12bb1455cea529f430e40f41653d132cd/plugins/copilot-tools/agents/review-challenger.md); [plugins/copilot-tools/skills/review-loop/SKILL.md](https://github.com/charliie-dev/kura/blob/fd1189b12bb1455cea529f430e40f41653d132cd/plugins/copilot-tools/skills/review-loop/SKILL.md); [plugins/copilot-tools/skills/review-loop/scripts/record-challenger.sh](https://github.com/charliie-dev/kura/blob/fd1189b12bb1455cea529f430e40f41653d132cd/plugins/copilot-tools/skills/review-loop/scripts/record-challenger.sh); [plugins/copilot-tools/skills/review-loop/scripts/close-round.sh](https://github.com/charliie-dev/kura/blob/fd1189b12bb1455cea529f430e40f41653d132cd/plugins/copilot-tools/skills/review-loop/scripts/close-round.sh); [plugins/copilot-tools/skills/review-loop/scripts/tests/record-challenger.bats](https://github.com/charliie-dev/kura/blob/fd1189b12bb1455cea529f430e40f41653d132cd/plugins/copilot-tools/skills/review-loop/scripts/tests/record-challenger.bats)
- Basis: structural
- Confidence: high
- Caveats: Claim-relative role/context independence, not a separate security principal; tool restrictions are not claimed infallible. Parent overrides do not make auditor parent-owned.


## S4 — Outside-and-then intelligence

- State: P
- Function: Adapt installed agent client configuration to changing upstream releases and future capability opportunities.
- Disturbance / variety regulated: New client release settings, deprecations, changed compatibility and provider behavior.
- Decisive decision or feedback right: Select which prospective settings/capability changes to adopt after evidence-based recommendations.
- Decision owner: User/parent owns adoption decision; agent investigates and recommends.
- Supporting / enforcement mechanisms: agent-update-check skill, client-specific sources, configuration checks and baseline record.
- Closure path: Compare upstream releases and current configuration, rank adaptation candidates; user approves exact changes; agent edits maintained configuration, validates loading/behavior and records baseline for later runs.
- Boundary reachability: Installed agent-update-check skill explicitly supports the review-and-approved-edit workflow for Claude Code and Grok Build.
- Why this is / is not agent-owned: Agent generates adaptation options but cannot apply unapproved optional changes; the parent closes the adaptation decision.
- External distinction: Official client releases, changed defaults, integration compatibility and provider capability.
- Future / prospective distinction: Candidate settings and migrations expected to improve future use or replace workarounds.
- Adaptation option generated: Ranked specific configuration values with benefit, cost, risk and exact edit.
- Path back into current capability / S3: User selects edits, agent changes configuration, validates syntax/loading and affected behavior, records new baseline.
- Evidence: [plugins/agent-update-check/skills/agent-update-check/SKILL.md](https://github.com/charliie-dev/kura/blob/fd1189b12bb1455cea529f430e40f41653d132cd/plugins/agent-update-check/skills/agent-update-check/SKILL.md); [plugins/agent-update-check/plugin.toml](https://github.com/charliie-dev/kura/blob/fd1189b12bb1455cea529f430e40f41653d132cd/plugins/agent-update-check/plugin.toml); [plugins/agent-update-check/skills/agent-update-check/references/clients/claude-code.md](https://github.com/charliie-dev/kura/blob/fd1189b12bb1455cea529f430e40f41653d132cd/plugins/agent-update-check/skills/agent-update-check/references/clients/claude-code.md); [plugins/cloud-model-update/plugin.toml](https://github.com/charliie-dev/kura/blob/fd1189b12bb1455cea529f430e40f41653d132cd/plugins/cloud-model-update/plugin.toml)
- Basis: structural
- Confidence: high
- Caveats: An audit-only request does not complete the adaptation loop; P describes the documented applied-change mode.


## S5 — Policy and identity

- State: P
- Function: Preserve the governing obligations and authority constraints of the contract-first development mode, including who may weaken them.
- Disturbance / variety regulated: Agent attempts to relax its own acceptance obligations or approval policy to pass gates.
- Decisive decision or feedback right: Authorize a weakening of governing contract scope, approval threshold or test accountability policy.
- Decision owner: User/parent who issues a specific permit; external meta checker classifies weakening, not ultimate authority.
- Supporting / enforcement mechanisms: imp permit gate, per-session/repo/file one-use permit, external base-branch checker, stop receipt gate; optional agent-guard.
- Closure path: Proposed weakening is denied absent a valid user permit; parent authorizes a particular weakening; gate consumes permit and permits write; maintained contract/base configuration governs later checks and implementation.
- Boundary reachability: Installed imp plugin registers pre-tool weakening gate and pending/Stop hooks; imp skill defines initialization, base-branch authority and subsequent implementation checks.
- Why this is / is not agent-owned: Parent decides whether governing constraints may be relaxed; agent cannot gain authority merely from editing its own requirements.
- Identity / ultimate-policy issue: Whether the development mode may weaken its governing obligations, approval requirement or acceptance authority rather than merely fix an ordinary task.
- Ultimate authority in each claimed mode: User owns permitted weakening; checker and gate enforce policy, not choose it.
- Return-to-operation path: Permit enables scoped contract edit; maintained contract and base-branch configuration determine later implementation/merge/Stop checks.
- Evidence: [plugins/imp/skills/imp/SKILL.md](https://github.com/charliie-dev/kura/blob/fd1189b12bb1455cea529f430e40f41653d132cd/plugins/imp/skills/imp/SKILL.md); [plugins/imp/plugin.toml](https://github.com/charliie-dev/kura/blob/fd1189b12bb1455cea529f430e40f41653d132cd/plugins/imp/plugin.toml); [plugins/imp/hooks/imp_permit_gate.py](https://github.com/charliie-dev/kura/blob/fd1189b12bb1455cea529f430e40f41653d132cd/plugins/imp/hooks/imp_permit_gate.py); [plugins/imp/hooks/imp_permit.py](https://github.com/charliie-dev/kura/blob/fd1189b12bb1455cea529f430e40f41653d132cd/plugins/imp/hooks/imp_permit.py); [plugins/imp/hooks/imp_contract.py](https://github.com/charliie-dev/kura/blob/fd1189b12bb1455cea529f430e40f41653d132cd/plugins/imp/hooks/imp_contract.py)
- Basis: structural
- Confidence: medium
- Caveats: Bounded to the imp-governed development mode and its fundamental acceptance/authority rules, not every Kura plugin. Gate documents uncovered Bash modification routes; no strong security or autonomous S5 claim.


## Recursion

Role dispatch and nested agents do not establish complete recursive viable systems.

## Variety and escalation

Review comments, CI and audit evidence regulate current fixes. Named pause points route non-local trade-offs to parent; state and role guards constrain responses. No full viability or distinct algedonic channel is asserted.

## Evidence gaps

Pinned first-party manifests, procedures, source and fixture inspection; no live provider integration test or independent secondary assessment. Host-specific trust and agent loading vary. S5 is limited to the explicit imp contract-governed mode and is not a security certification.
