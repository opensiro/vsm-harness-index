---
harness_id: pdlc-autopilot
project_name: PDLC Autopilot
repository: https://github.com/vishnujayvel/pdlc-autopilot
review_ref: 5136a08be3031d4114459e2ceab6b3d9066817e8
reviewed_at: 2026-12-19
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: —
autonomy_s3: P
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---

# PDLC Autopilot

## Review boundary

- System in focus: PDLC Autopilot workflow package and its shipped reference outer-loop driver; orchestration of a single feature lifecycle.
- Purpose and identity: Generate and dispatch state-conditioned PDLC work instructions and track progression across specification, planning, implementation and review.
- Relevant environment: Feature artifacts, working tree, external Claude CLI/cc-sdd or host skills, developer/operator and machine resources.
- Standard-distribution boundary: npm package includes hooks/ and templates/; direct execution of shipped hooks/pdlc-outer-loop.sh is a documented reference mode. External agent tool loops are not inherited.
- Credited operating / distribution surfaces: Reference shell driver, bounded model-backed Director decision/parser, HANDOFF state, resource and lifecycle guards, critic and skill contracts.
- Adjacent first-party surfaces excluded from ownership: Provider/model implementation, external Claude Code Actor and Task/Skill subagent loops, external hosts, cc-sdd and project organization.
- First-party operating / deployment modes considered: Claude Code skill and host /goal + /loop modes, optional direct reference outer-loop execution with Claude CLI; only native driver decisions credited.
- Recursion level: Single-feature orchestration boundary, not the composed coding host or product organization.
- Reviewed revision: 5136a08be3031d4114459e2ceab6b3d9066817e8
- Observation date: 2026-12-19
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The ordinary skill delegates generic loop mechanics to its host. The separately shipped reference script is stronger than the skill alone: it invokes a one-turn Director model call with current state, validates its JSON, and dispatches the resulting Actor instructions to Claude CLI. It reads lifecycle artifacts, cost, resource state, critic status and working-tree changes and returns to a new decision or exits; its model-dependent orchestration is first-party even though coding and subagents are not. package.json includes hooks in the standard package. The mode value is recorded but the shown driver dispatches Claude in a fresh process in either branch; no implemented parallel strategy is inferred. [package.json](https://github.com/vishnujayvel/pdlc-autopilot/blob/5136a08be3031d4114459e2ceab6b3d9066817e8/package.json); [src/cli.ts](https://github.com/vishnujayvel/pdlc-autopilot/blob/5136a08be3031d4114459e2ceab6b3d9066817e8/src/cli.ts); [templates/skills/pdlc-autopilot/SKILL.md](https://github.com/vishnujayvel/pdlc-autopilot/blob/5136a08be3031d4114459e2ceab6b3d9066817e8/templates/skills/pdlc-autopilot/SKILL.md); [hooks/pdlc-outer-loop.sh](https://github.com/vishnujayvel/pdlc-autopilot/blob/5136a08be3031d4114459e2ceab6b3d9066817e8/hooks/pdlc-outer-loop.sh); [hooks/lib/pdlc-director.sh](https://github.com/vishnujayvel/pdlc-autopilot/blob/5136a08be3031d4114459e2ceab6b3d9066817e8/hooks/lib/pdlc-director.sh); [hooks/lib/pdlc-state.sh](https://github.com/vishnujayvel/pdlc-autopilot/blob/5136a08be3031d4114459e2ceab6b3d9066817e8/hooks/lib/pdlc-state.sh)

## Operational model

Direct driver iterates over inferred spec lifecycle, constructs the Director prompt from task counts, freshness, architecture, test strategy, previous checkpoint, budget and retries; a bounded Claude call returns action and actor_prompt, parsed with validation/fallback. Driver gates dispatch on machine pressure, invokes external Actor CLI with explicit budgets/tool restrictions, evaluates recorded critic verdicts, records checkpoint, detects Git changes and advances, retries or escalates. This is native work-instruction production and dispatch feedback, not claimed native implementation or independent audit.

## S1 — Operations

- State: A
- Function: Operational production and enactment of the next feature-work instruction by the PDLC reference driver.
- Disturbance / variety regulated: Changing feature artifacts/lifecycle, incomplete tasks and prior session outcomes.
- Decisive decision or feedback right: Select the next lifecycle action and substantive Actor instruction from observed feature state.
- Decision owner: First-party Director prompt/parser and shell driver, using the external CLI as a bounded model call; Actor's execution remains external.
- Supporting / enforcement mechanisms: Lifecycle inference, HANDOFF fields, structured JSON validation, resource guard and actor dispatch.
- Closure path: Director reads current state and checkpoint; its model-generated action and actor_prompt are parsed and used as next-session instruction; critic/progress/lifecycle state feeds subsequent iteration or termination.
- Why this is / is not agent-owned: Removing the Director model judgment leaves the deterministic fallback, not the same state-specific instruction-generating agent. No credit for the external Actor's coding loop.
- Boundary reachability: hooks/pdlc-outer-loop.sh is packaged and documented as a reference driver; PDLC_SPEC_DIR and installed claude CLI required.
- Evidence: [package.json](https://github.com/vishnujayvel/pdlc-autopilot/blob/5136a08be3031d4114459e2ceab6b3d9066817e8/package.json); [hooks/pdlc-outer-loop.sh](https://github.com/vishnujayvel/pdlc-autopilot/blob/5136a08be3031d4114459e2ceab6b3d9066817e8/hooks/pdlc-outer-loop.sh); [hooks/lib/pdlc-director.sh](https://github.com/vishnujayvel/pdlc-autopilot/blob/5136a08be3031d4114459e2ceab6b3d9066817e8/hooks/lib/pdlc-director.sh); [hooks/lib/pdlc-lifecycle.sh](https://github.com/vishnujayvel/pdlc-autopilot/blob/5136a08be3031d4114459e2ceab6b3d9066817e8/hooks/lib/pdlc-lifecycle.sh); [hooks/lib/pdlc-session.sh](https://github.com/vishnujayvel/pdlc-autopilot/blob/5136a08be3031d4114459e2ceab6b3d9066817e8/hooks/lib/pdlc-session.sh); [templates/skills/pdlc-autopilot/SKILL.md](https://github.com/vishnujayvel/pdlc-autopilot/blob/5136a08be3031d4114459e2ceab6b3d9066817e8/templates/skills/pdlc-autopilot/SKILL.md)
- Basis: structural
- Confidence: high
- Caveats: Static source witness; test-mode integration uses deterministic fallback. Ordinary skill-only host mode is not independently A; no live provider or Actor run.

## S2 — Coordination

- State: —
- Function: No established native inter-S1 coordination.
- Disturbance / variety regulated: Potential parallel implementation overlap and shared test-resource pressure.
- Decisive decision or feedback right: Resolve interference among at least two distinct native S1 units and change subsequent behavior.
- Decision owner: One native orchestration loop; host team mechanics are external.
- Supporting / enforcement mechanisms: Resource checks, serialization, skill batching/teammate guidance; maximum parallel reserved.
- Closure path: Driver skips dispatch under pressure and drains external test processes; no demonstrated native mutual adjustment among distinct S1 units.
- Why this is / is not agent-owned: Resource hygiene and sequential host dispatch do not establish S2 at this recursion level.
- Evidence: [hooks/pdlc-outer-loop.sh](https://github.com/vishnujayvel/pdlc-autopilot/blob/5136a08be3031d4114459e2ceab6b3d9066817e8/hooks/pdlc-outer-loop.sh); [hooks/lib/pdlc-resource.sh](https://github.com/vishnujayvel/pdlc-autopilot/blob/5136a08be3031d4114459e2ceab6b3d9066817e8/hooks/lib/pdlc-resource.sh); [templates/skills/pdlc-autopilot/SKILL.md](https://github.com/vishnujayvel/pdlc-autopilot/blob/5136a08be3031d4114459e2ceab6b3d9066817e8/templates/skills/pdlc-autopilot/SKILL.md); [templates/skills/pdlc-autopilot/ref/t-mode-strategies.md](https://github.com/vishnujayvel/pdlc-autopilot/blob/5136a08be3031d4114459e2ceab6b3d9066817e8/templates/skills/pdlc-autopilot/ref/t-mode-strategies.md)
- Basis: structural
- Confidence: high
- Caveats: Composed host teams may coordinate; they are outside credited boundary.

### Absence scope

- Surfaces inspected: hooks/pdlc-outer-loop.sh, hooks/lib/pdlc-resource.sh, templates/skills/pdlc-autopilot/SKILL.md, templates/skills/pdlc-autopilot/ref/t-mode-strategies.md
- Plausible first-party paths checked: Reserved parallel mode and test backpressure, host Task/Agent teams, sequential batch state.
- Why no material first-party path remains: Only one credited operational loop; parallel mode is reserved and coordination prompts rely on external host.

## S3 — Inside-and-now control

- State: P
- Function: Operator-owned feature-wide current resource and continuation constraints.
- Disturbance / variety regulated: Aggregate session/cost consumption, no-progress and machine pressure during one feature run.
- Decisive decision or feedback right: Set aggregate cost, session and no-progress limits and decide continuation after a breaker or escalation.
- Decision owner: Human operator configures limits and may resume execution with revised limits; fixed guard code enforces them.
- Supporting / enforcement mechanisms: Environment configuration, aggregate counters, circuit breakers, state-preserving exit and explicit resume instructions.
- Closure path: Driver displays aggregate current consumption or escalation, exits with HANDOFF preserved; operator chooses whether/how to resume with the configured caps, which the subsequent loop enforces.
- Why this is / is not agent-owned: The Director sees cost and recommends mode, but the driver does not operationalize a distinct mode branch; hard caps and retry limits are not model-selected resource decisions.
- Boundary reachability: Documented direct invocation with environment overrides and state-preserving resume.
- Evidence: [hooks/pdlc-outer-loop.sh](https://github.com/vishnujayvel/pdlc-autopilot/blob/5136a08be3031d4114459e2ceab6b3d9066817e8/hooks/pdlc-outer-loop.sh); [hooks/lib/pdlc-director.sh](https://github.com/vishnujayvel/pdlc-autopilot/blob/5136a08be3031d4114459e2ceab6b3d9066817e8/hooks/lib/pdlc-director.sh); [hooks/lib/pdlc-resource.sh](https://github.com/vishnujayvel/pdlc-autopilot/blob/5136a08be3031d4114459e2ceab6b3d9066817e8/hooks/lib/pdlc-resource.sh); [hooks/lib/pdlc-state.sh](https://github.com/vishnujayvel/pdlc-autopilot/blob/5136a08be3031d4114459e2ceab6b3d9066817e8/hooks/lib/pdlc-state.sh)
- Basis: structural
- Confidence: high
- Caveats: Bounded feature-wide current control only; no multi-feature resource allocation or agent ability to revise caps.
- Whole-system current view: aggregate cost/session count, current lifecycle and retained failure/checkpoint state for the feature driver.
- Current-control decision scope: human selects current aggregate limits and continuation after termination; script enforces the resulting configuration.

## S3* — Complementary audit

- State: —
- Function: No established first-party complementary audit closure.
- Disturbance / variety regulated: False Actor-reported completion and unreported implementation deficiencies.
- Decisive decision or feedback right: Independently challenge ordinary operational claims with complementary access and feed a finding into control.
- Decision owner: External host Critic subagents or deterministic local check libraries.
- Supporting / enforcement mechanisms: CriticGate, static xref/placeholder/test checks, status-based consensus and retry.
- Closure path: Driver consumes recorded critic fields and routine Git/diff observations; host critics inspect reported Actor artifacts, and the skill explicitly prohibits rerunning tests.
- Why this is / is not agent-owned: Separate labels/QA stages do not establish a native independent access path for the claim; external substantive critic judgment is not inherited.
- Evidence: [hooks/lib/pdlc-critic.sh](https://github.com/vishnujayvel/pdlc-autopilot/blob/5136a08be3031d4114459e2ceab6b3d9066817e8/hooks/lib/pdlc-critic.sh); [hooks/critic-gate.sh](https://github.com/vishnujayvel/pdlc-autopilot/blob/5136a08be3031d4114459e2ceab6b3d9066817e8/hooks/critic-gate.sh); [hooks/pdlc-outer-loop.sh](https://github.com/vishnujayvel/pdlc-autopilot/blob/5136a08be3031d4114459e2ceab6b3d9066817e8/hooks/pdlc-outer-loop.sh); [hooks/lib/pdlc-director.sh](https://github.com/vishnujayvel/pdlc-autopilot/blob/5136a08be3031d4114459e2ceab6b3d9066817e8/hooks/lib/pdlc-director.sh); [templates/skills/pdlc-autopilot/SKILL.md](https://github.com/vishnujayvel/pdlc-autopilot/blob/5136a08be3031d4114459e2ceab6b3d9066817e8/templates/skills/pdlc-autopilot/SKILL.md)
- Basis: structural
- Confidence: high
- Caveats: Credit ordinary first-party structural checks and enforcement as support, not S3*; external host mode may realize meaningful audit.

### Absence scope

- Surfaces inspected: hooks/lib/pdlc-critic.sh, hooks/critic-gate.sh, hooks/pdlc-outer-loop.sh, hooks/lib/pdlc-director.sh, templates/skills/pdlc-autopilot/SKILL.md
- Plausible first-party paths checked: Advocate/Skeptic deterministic scans, host critic prompts, git diff/progress and consensus feedback.
- Why no material first-party path remains: Shipped driver uses routine status/critics as the production gate; no evidenced repository-owned complementary discretionary witness beyond those reports.

## S4 — Outside-and-then intelligence

- State: —
- Function: No native prospective external adaptation loop for the reference driver's capability.
- Disturbance / variety regulated: Future product needs and changing design requirements.
- Decisive decision or feedback right: Select adaptation of the harness itself based on external/prospective distinctions and return to operations.
- Decision owner: Product owner and external product/engineering host; no demonstrated native capability adaptation owner.
- Supporting / enforcement mechanisms: Product Skeptic prompts, freshness and architecture context, retrospective instructions.
- Closure path: Inputs alter target-product plans and current work instructions, not the harness's future capability.
- Why this is / is not agent-owned: Target-product discovery, artifact drift and current planning are operational PDLC work rather than S4 at this boundary.
- Evidence: [hooks/lib/pdlc-director.sh](https://github.com/vishnujayvel/pdlc-autopilot/blob/5136a08be3031d4114459e2ceab6b3d9066817e8/hooks/lib/pdlc-director.sh); [hooks/lib/pdlc-freshness.sh](https://github.com/vishnujayvel/pdlc-autopilot/blob/5136a08be3031d4114459e2ceab6b3d9066817e8/hooks/lib/pdlc-freshness.sh); [hooks/lib/pdlc-skeptic.sh](https://github.com/vishnujayvel/pdlc-autopilot/blob/5136a08be3031d4114459e2ceab6b3d9066817e8/hooks/lib/pdlc-skeptic.sh); [templates/skills/pdlc-autopilot/ref/product-skeptic.md](https://github.com/vishnujayvel/pdlc-autopilot/blob/5136a08be3031d4114459e2ceab6b3d9066817e8/templates/skills/pdlc-autopilot/ref/product-skeptic.md); [templates/skills/pdlc-autopilot/SKILL.md](https://github.com/vishnujayvel/pdlc-autopilot/blob/5136a08be3031d4114459e2ceab6b3d9066817e8/templates/skills/pdlc-autopilot/SKILL.md)
- Basis: structural
- Confidence: high
- Caveats: No assumption about adopting product organization's S4.

### Absence scope

- Surfaces inspected: hooks/lib/pdlc-director.sh, hooks/lib/pdlc-freshness.sh, hooks/lib/pdlc-skeptic.sh, templates/skills/pdlc-autopilot/ref/product-skeptic.md, templates/skills/pdlc-autopilot/SKILL.md
- Plausible first-party paths checked: Product Skeptic future-market questions, freshness and retrospective/architecture context.
- Why no material first-party path remains: No returned prospective adaptation decision over the native driver or its own capability.

## S5 — Policy and identity

- State: —
- Function: No established ultimate-policy or identity-level loop.
- Disturbance / variety regulated: Conflict between project goals, workflow rules and operational constraints.
- Decisive decision or feedback right: Resolve system identity or ultimate policy, with authoritative return.
- Decision owner: Human provides product direction and may intervene; package rules are static.
- Supporting / enforcement mechanisms: Environment flags, hard guards, product approvals, escalation status and resume.
- Closure path: Operator can alter operational limits or resume, but no identity-level dispute/authority/return is shown.
- Why this is / is not agent-owned: Task approval and opt-out flags are not ultimate-policy closure.
- Evidence: [README.md](https://github.com/vishnujayvel/pdlc-autopilot/blob/5136a08be3031d4114459e2ceab6b3d9066817e8/README.md); [hooks/pdlc-outer-loop.sh](https://github.com/vishnujayvel/pdlc-autopilot/blob/5136a08be3031d4114459e2ceab6b3d9066817e8/hooks/pdlc-outer-loop.sh); [templates/skills/pdlc-autopilot/SKILL.md](https://github.com/vishnujayvel/pdlc-autopilot/blob/5136a08be3031d4114459e2ceab6b3d9066817e8/templates/skills/pdlc-autopilot/SKILL.md); [templates/ref/pdlc-goal.md](https://github.com/vishnujayvel/pdlc-autopilot/blob/5136a08be3031d4114459e2ceab6b3d9066817e8/templates/ref/pdlc-goal.md)
- Basis: structural
- Confidence: high
- Caveats: Operator control of current constraints credited only as S3; maintainer governance is outside system.

### Absence scope

- Surfaces inspected: README.md, hooks/pdlc-outer-loop.sh, templates/skills/pdlc-autopilot/SKILL.md, templates/ref/pdlc-goal.md
- Plausible first-party paths checked: PDLC_DISABLED, user interventions, hard constraints and escalation.
- Why no material first-party path remains: These address operational process and product goals; no shipped identity-level policy adjudication path.

## Distributed OSS parent arrangement

Package maintainers and external host/provider owners are outside the feature-driver boundary.

## Self-hosted and non-human modes

Skill-only /goal and /loop rely on host decisions. Documented shell driver is reachable directly from source/packaged hooks; requires Claude CLI and feature spec. Deterministic fallback preserves operation without Director judgment but does not confer A on fallback alone.

## Recursion

Director/Actor/Critic names and nested batches are not evidence of nested viable systems. One credited native orchestration S1; external agents out of boundary.

## Variety and escalation

Structured model decision, artifact freshness, current state, retry signals, resource guards and operator escalation reduce feature-work variety; model-selected mode is recorded but no actual mode-dependent dispatch shown.

## Evidence gaps

Static frozen-source review, no live Claude provider execution, integration test execution or independent audit claim. The provisional distinction is between native one-turn Director decision/enactment and external host Actor/critic loops; do not extend credit to skill-alone mode.
