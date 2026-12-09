---
harness_id: agent-harness-1nm
project_name: Agent Harness (1nm)
repository: https://github.com/1nm/agent-harness
review_ref: 252c9d3faba2144284d8b679494b9ba4cfef9f5a
reviewed_at: 2026-12-09
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: —
autonomy_s3: P
autonomy_s3_star: A
autonomy_s4: —
autonomy_s5: —
---
# Agent Harness (1nm)

## Review boundary

- System in focus: One project delivery cell using the installed first-party Claude Code harness plugin.
- Purpose and identity: Deliver bounded coding work through approved user-visible criteria and verified checkpoints.
- Relevant environment: User, target project, coding host and optional alternate verifier CLI/model.
- Standard-distribution boundary: Plugin, init/next/wrap skills, verifier, guard and generated project files; external host supplies tools and model execution.
- Credited operating / distribution surfaces: .claude-plugin/plugin.json, skills, agents/verifier.md, hooks, templates, PROMPT.md.
- Adjacent first-party surfaces excluded from ownership: Plugin development and maintainer activity.
- First-party operating / deployment modes considered: Installed Claude Code plugin; optional external headless verification and documented manual prompt fallback (manual orchestration is not used to credit A).
- Recursion level: One approved project-delivery cell.
- Reviewed revision: 252c9d3faba2144284d8b679494b9ba4cfef9f5a
- Observation date: 2026-12-09
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The plugin distributes instructions and a named verifier rather than a standalone model API loop. Init creates a draft contract, progress log, bring-up script and independent verifier script, then stops for approval. Next resumes from files and Git, implements one criterion, runs checks and calls the verifier with limited context. Wrap reruns verification and prepares handoff. The Python pre-tool guard prevents some secret-file staging and approved criterion-ID removal; it fails open on internal errors. See [README.md](https://github.com/1nm/agent-harness/blob/252c9d3faba2144284d8b679494b9ba4cfef9f5a/README.md), [skills/init/SKILL.md](https://github.com/1nm/agent-harness/blob/252c9d3faba2144284d8b679494b9ba4cfef9f5a/skills/init/SKILL.md), [skills/next/SKILL.md](https://github.com/1nm/agent-harness/blob/252c9d3faba2144284d8b679494b9ba4cfef9f5a/skills/next/SKILL.md), [skills/wrap/SKILL.md](https://github.com/1nm/agent-harness/blob/252c9d3faba2144284d8b679494b9ba4cfef9f5a/skills/wrap/SKILL.md), [hooks/guard.py](https://github.com/1nm/agent-harness/blob/252c9d3faba2144284d8b679494b9ba4cfef9f5a/hooks/guard.py).

## Operational model

One implementation agent delivers approved criteria; the user retains project scope authority and a separate verifier judges direct evidence. Explore is optional task-local assistance, not another product-producing S1.

## S1 — Operations

- State: A
- Function: Deliver approved user-visible criteria.
- Disturbance / variety regulated: Requirements, code state and failed checks.
- Decisive decision or feedback right: Choose implementation, tests and repairs.
- Decision owner: Main coding agent.
- Supporting / enforcement mechanisms: Contract, init script, host tools, progress log, Git.
- Closure path: Agent changes product, tests and responds to verdict, commits on PASS.
- Boundary reachability: Installed /harness:next runs the host agent under shipped instructions after approval.
- Why this is / is not agent-owned: Without agent discretion the files and hooks cannot choose implementation or repair.
- Evidence: [skills/next/SKILL.md](https://github.com/1nm/agent-harness/blob/252c9d3faba2144284d8b679494b9ba4cfef9f5a/skills/next/SKILL.md); [skills/init/SKILL.md](https://github.com/1nm/agent-harness/blob/252c9d3faba2144284d8b679494b9ba4cfef9f5a/skills/init/SKILL.md)
- Basis: structural
- Confidence: High
- Caveats: Source-level supported mode, no live model run.

## S2 — Coordination

- State: —
- Function: No distinct inter-S1 interference regulation supplied.
- Disturbance / variety regulated: One implementation stream; Explore assists reading and verifier audits rather than producing parallel operational outcomes.
- Decisive decision or feedback right: Not established.
- Decision owner: Not established.
- Supporting / enforcement mechanisms: Sequential criteria, progress, Git.
- Closure path: Not applicable.
- Why this is / is not agent-owned: Sequencing is not inter-S1 mutual adjustment.
- Evidence: [skills/init/SKILL.md](https://github.com/1nm/agent-harness/blob/252c9d3faba2144284d8b679494b9ba4cfef9f5a/skills/init/SKILL.md); [skills/next/SKILL.md](https://github.com/1nm/agent-harness/blob/252c9d3faba2144284d8b679494b9ba4cfef9f5a/skills/next/SKILL.md); [agents/verifier.md](https://github.com/1nm/agent-harness/blob/252c9d3faba2144284d8b679494b9ba4cfef9f5a/agents/verifier.md); [PROMPT.md](https://github.com/1nm/agent-harness/blob/252c9d3faba2144284d8b679494b9ba4cfef9f5a/PROMPT.md)
- Basis: structural
- Confidence: High
- Caveats: Arbitrary host extensions not assessed.

### Absence scope

- Surfaces inspected: README, all skills, verifier, fallback prompt, hooks.
- Plausible first-party paths checked: Explore delegation, independent verification, criterion sequencing and cross-session progress.
- Why no material first-party path remains: The sole implementation stream and non-operational audit/reading roles supply no concrete inter-S1 disturbance and coordination relation.

## S3 — Inside-and-now control

- State: P
- Function: Regulate current project commitments against the whole approved contract.
- Disturbance / variety regulated: Wrong or oversized criteria, deadline and unfinished commitments.
- Decisive decision or feedback right: Decide project scope change or priority when current commitments need revision.
- Decision owner: Project user as parent; the agent proposes changes.
- Supporting / enforcement mechanisms: Contract, progress log, change log, approved-contract hook, end-of-round report.
- Closure path: User approves scope change or selects focus; subsequent next round reads approved criteria and implements against revised commitments.
- Boundary reachability: Installed init and next reserve scope changes for user approval and read the durable contract each round.
- Why this is / is not agent-owned: Agent can repair local criterion but cannot unilaterally revise project-wide commitments; guard only enforces.
- Evidence: [skills/init/SKILL.md](https://github.com/1nm/agent-harness/blob/252c9d3faba2144284d8b679494b9ba4cfef9f5a/skills/init/SKILL.md); [skills/next/SKILL.md](https://github.com/1nm/agent-harness/blob/252c9d3faba2144284d8b679494b9ba4cfef9f5a/skills/next/SKILL.md); [templates/claude-md-section.md](https://github.com/1nm/agent-harness/blob/252c9d3faba2144284d8b679494b9ba4cfef9f5a/templates/claude-md-section.md); [hooks/guard.py](https://github.com/1nm/agent-harness/blob/252c9d3faba2144284d8b679494b9ba4cfef9f5a/hooks/guard.py)
- Basis: explicit
- Confidence: Medium
- Caveats: Current project scope only; guard protects IDs and fails open.
- Whole-system current view: Goal, all criteria, exclusions, progress and remaining-work report.
- Current-control decision scope: Project-wide scope, commitments and priority, not code-level repair or identity policy.

## S3* — Complementary audit

- State: A
- Function: Challenge implementer completion claims through direct observation.
- Disturbance / variety regulated: Self-reported success, hidden failures, regressions and untested inputs.
- Decisive decision or feedback right: Judge PASS/FAIL against criterion by independent execution including novel input.
- Decision owner: First-party verifier agent (or designated fresh headless verifier).
- Supporting / enforcement mechanisms: Contract, init script, Read/Grep/Glob/Bash, verdict log.
- Closure path: PASS permits tick and commit; FAIL requires repair and re-verification; wrap unticks regressions.
- Boundary reachability: /harness:next invokes harness:verifier with criterion ID and contract path only, or invokes generated external script; /harness:wrap reruns all criteria.
- Why this is / is not agent-owned: Verifier selects concrete observations and judgment; implementer cannot self-certify.
- Evidence: [agents/verifier.md](https://github.com/1nm/agent-harness/blob/252c9d3faba2144284d8b679494b9ba4cfef9f5a/agents/verifier.md); [skills/next/SKILL.md](https://github.com/1nm/agent-harness/blob/252c9d3faba2144284d8b679494b9ba4cfef9f5a/skills/next/SKILL.md); [skills/wrap/SKILL.md](https://github.com/1nm/agent-harness/blob/252c9d3faba2144284d8b679494b9ba4cfef9f5a/skills/wrap/SKILL.md); [templates/verify.sh](https://github.com/1nm/agent-harness/blob/252c9d3faba2144284d8b679494b9ba4cfef9f5a/templates/verify.sh)
- Basis: explicit
- Confidence: High
- Caveats: Prompt-level read-only rule, not proven filesystem isolation; different model optional.
- Claim being audited: Claimed criterion completion and earlier PASS validity.
- Ordinary reporting path: Implementer tests, own criterion check and progress report.
- Complementary access path: Separate verifier runs project and user-facing check, tries additional input; final clean checkout and full re-verification.
- Independence boundary: Distinct verifier context, no implementer explanation; alternate model or CLI optional.
- Who acts on findings: Main agent records verdict, fixes FAIL and re-verifies, stops after two failures; wrap unticks failures.

## S4 — Outside-and-then intelligence

- State: —
- Function: No shipped prospective capability adaptation loop.
- Disturbance / variety regulated: Model evolution mentioned as design advice; current failures are operational.
- Decisive decision or feedback right: Not established.
- Decision owner: Not established.
- Supporting / enforcement mechanisms: Init, wrap, model selection instructions, progress files.
- Closure path: Not applicable.
- Why this is / is not agent-owned: No shipped actor senses future external distinctions and returns an adaptation decision to harness capability.
- Evidence: [README.md](https://github.com/1nm/agent-harness/blob/252c9d3faba2144284d8b679494b9ba4cfef9f5a/README.md); [skills/init/SKILL.md](https://github.com/1nm/agent-harness/blob/252c9d3faba2144284d8b679494b9ba4cfef9f5a/skills/init/SKILL.md); [skills/next/SKILL.md](https://github.com/1nm/agent-harness/blob/252c9d3faba2144284d8b679494b9ba4cfef9f5a/skills/next/SKILL.md); [skills/wrap/SKILL.md](https://github.com/1nm/agent-harness/blob/252c9d3faba2144284d8b679494b9ba4cfef9f5a/skills/wrap/SKILL.md); [PROMPT.md](https://github.com/1nm/agent-harness/blob/252c9d3faba2144284d8b679494b9ba4cfef9f5a/PROMPT.md)
- Basis: structural
- Confidence: High
- Caveats: Model-change advice is not an operating loop.

### Absence scope

- Surfaces inspected: README design notes, model config, skills, fallback prompt, templates, guard.
- Plausible first-party paths checked: Model-change advice, verifier-model option, current replanning and final review.
- Why no material first-party path remains: Model choice externally configured; review repairs current product, no process develops prospective options and changes harness capability.

## S5 — Policy and identity

- State: —
- Function: No supplied identity/ultimate-policy decision-return path.
- Disturbance / variety regulated: Task goal, scope and fixed criterion constraints.
- Decisive decision or feedback right: No separate identity/policy right established.
- Decision owner: Not established.
- Supporting / enforcement mechanisms: Static rules, guard and user-approved task contract.
- Closure path: Not applicable.
- Why this is / is not agent-owned: Initial task approval and scope revision govern current commitments, not standing harness identity.
- Evidence: [skills/init/SKILL.md](https://github.com/1nm/agent-harness/blob/252c9d3faba2144284d8b679494b9ba4cfef9f5a/skills/init/SKILL.md); [templates/contract.md](https://github.com/1nm/agent-harness/blob/252c9d3faba2144284d8b679494b9ba4cfef9f5a/templates/contract.md); [templates/claude-md-section.md](https://github.com/1nm/agent-harness/blob/252c9d3faba2144284d8b679494b9ba4cfef9f5a/templates/claude-md-section.md); [hooks/guard.py](https://github.com/1nm/agent-harness/blob/252c9d3faba2144284d8b679494b9ba4cfef9f5a/hooks/guard.py); [PROMPT.md](https://github.com/1nm/agent-harness/blob/252c9d3faba2144284d8b679494b9ba4cfef9f5a/PROMPT.md)
- Basis: structural
- Confidence: Medium
- Caveats: Consequential task scope is not by itself ultimate policy.

### Absence scope

- Surfaces inspected: Init/next/wrap, contract and rules templates, guard, fallback prompt.
- Plausible first-party paths checked: Goal/exclusion approval, change log, repeated failure escalation and guard rules.
- Why no material first-party path remains: Approvals return to current work commitments or static enforcement; no separate ultimate-policy issue, deliberation and return path.

## Recursion

One primary S1; Explore and verification roles do not establish independently viable nested systems.

## Variety and escalation

Smoke failure becomes the repair task; verifier failure feeds repair and re-verification; two failures stop for user with evidence. Wrong or oversized criterion prompts a change-log proposal. File checkpoints and explicit criteria reduce context loss.

## Evidence gaps

Static inspection of the pinned distribution only. No live Claude model or external verifier invocation, independent secondary semantic assessment, or enforcement experiment. Prompt-level separation is credited for the audit claim, not a security guarantee.
