---
harness_id: bmad-method
project_name: BMad Method
repository: https://github.com/bmad-code-org/BMAD-METHOD
review_ref: 466d3822ba28eeff215d08a52500b2aa4df06cf3
reviewed_at: 2026-12-19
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

# BMad Method

## Review boundary

- System in focus: BMad Method v7 core and method skill distribution; optional in-repo Founder, Creative and Toolsmith considered for admission counterevidence.
- Purpose and identity: Guide product and software teams from clarification through planning/build/review and adaptation.
- Relevant environment: External skill-capable coding tools, project/worktree files, uv, Git, humans and model endpoints.
- Standard-distribution boundary: Pinned skills/templates, deterministic Python rendering/configuration/ticket/verification scripts; host agent runtimes and separately distributed BMad Loop excluded.
- Credited operating / distribution surfaces: Core Tools, method skills, build-auto, reviewer prompts, bmad-eval scripts, optional module definitions.
- Adjacent first-party surfaces excluded from ownership: Documentation site, release/eval fixtures, development dogfood and external BMad Loop/plugins or coding-agent native reasoning.
- First-party operating / deployment modes considered: Standard installer/Skills CLI/native plugin entry; manual, build-auto, party-mode host subagents and optional evals.
- Recursion level: Repository-local installable workflow/skill layer, not a composed host plus BMad deployment.
- Reviewed revision: 466d3822ba28eeff215d08a52500b2aa4df06cf3
- Observation date: 2026-12-19
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The pinned README explicitly requires a skill-capable AI coding tool. Core Tools supplies setup and renders customizable workflows; bmad-build and bmad-build-auto both run render_skill.py and instruct the external session to follow its output. Method tracks initiatives/epics/stories as files; review instructs the host to launch subagents, with a manual separate-session fallback if absent. Toolsmith eval runs skills through a separately configured external agent harness, not a native BMad agent engine. The separately linked BMad Loop CLI/TUI is not this repository. LICENSE text is MIT with trademark notice (GitHub SPDX detector returns NOASSERTION). [README.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/466d3822ba28eeff215d08a52500b2aa4df06cf3/README.md); [LICENSE](https://github.com/bmad-code-org/BMAD-METHOD/blob/466d3822ba28eeff215d08a52500b2aa4df06cf3/LICENSE); [skills/method/bmad-build/SKILL.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/466d3822ba28eeff215d08a52500b2aa4df06cf3/skills/method/bmad-build/SKILL.md); [skills/method/bmad-build-auto/SKILL.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/466d3822ba28eeff215d08a52500b2aa4df06cf3/skills/method/bmad-build-auto/SKILL.md); [skills/core-tools/bmad/scripts/render_skill.py](https://github.com/bmad-code-org/BMAD-METHOD/blob/466d3822ba28eeff215d08a52500b2aa4df06cf3/skills/core-tools/bmad/scripts/render_skill.py); [skills/toolsmith/bmad-eval/SKILL.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/466d3822ba28eeff215d08a52500b2aa4df06cf3/skills/toolsmith/bmad-eval/SKILL.md)

## Operational model

The host reads an installed skill, consumes rendered instructions, uses its own model/tools, writes project artifacts, and follows BMad phase and feedback instructions. Native scripts support state/rendering and validation. Their supplied execution path is not a native first-party autonomous model/action/observation loop; the standard distribution is excluded without denying the usefulness or agentic character of the composed host.

## S1 — Operations

- State: —
- Function: No repository-owned autonomous specification or coding actor.
- Disturbance / variety regulated: Novel requirements, code changes and test observations.
- Decisive decision or feedback right: Select substantive tool and correction action after observations.
- Decision owner: External coding tool/session; human specifies or approves intent.
- Supporting / enforcement mechanisms: Skill render/config scripts, plan templates, ticket state and instructions.
- Closure path: Host invokes renderer then acts on rendered workflow using its own tools and model; no native BMad model-tool loop.
- Why this is / is not agent-owned: Removing external agents leaves actionable instructions and deterministic scripts but no reasoning/action actor.
- Evidence: [README.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/466d3822ba28eeff215d08a52500b2aa4df06cf3/README.md); [skills/method/bmad-build/SKILL.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/466d3822ba28eeff215d08a52500b2aa4df06cf3/skills/method/bmad-build/SKILL.md); [skills/method/bmad-build-auto/SKILL.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/466d3822ba28eeff215d08a52500b2aa4df06cf3/skills/method/bmad-build-auto/SKILL.md); [skills/core-tools/bmad/scripts/render_skill.py](https://github.com/bmad-code-org/BMAD-METHOD/blob/466d3822ba28eeff215d08a52500b2aa4df06cf3/skills/core-tools/bmad/scripts/render_skill.py); [skills/method/bmad-build/step-03-implement.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/466d3822ba28eeff215d08a52500b2aa4df06cf3/skills/method/bmad-build/step-03-implement.md)
- Basis: structural
- Confidence: high
- Caveats: Unattended behavior is a genuine prescribed host mode; no live host execution or built-in agent engine proved.

### Absence scope

- Surfaces inspected: README.md, skills/method/bmad-build/SKILL.md, skills/method/bmad-build-auto/SKILL.md, skills/core-tools/bmad/scripts/render_skill.py, skills/method/bmad-build/step-03-implement.md
- Plausible first-party paths checked: Build-auto route, implementation instructions, setup/render scripts and external orchestrator.
- Why no material first-party path remains: The skill execution command renders a workflow, whose interpretation and execution belong to the external host.

## S2 — Coordination

- State: —
- Function: No autonomous first-party inter-S1 coordination.
- Disturbance / variety regulated: Inter-story dependencies, competing design viewpoints.
- Decisive decision or feedback right: Resolve actual operational interference and feed decisions to later S1 acts.
- Decision owner: External coding session or host subagents; human may decide.
- Supporting / enforcement mechanisms: Ticket ordering, role definitions, party roster and memory helpers.
- Closure path: Host party discussion and workflow handoffs; no native feedback owner.
- Why this is / is not agent-owned: Inline personas are explicitly one mind; subagent/team modes depend on host.
- Evidence: [skills/core-tools/bmad-party-mode/SKILL.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/466d3822ba28eeff215d08a52500b2aa4df06cf3/skills/core-tools/bmad-party-mode/SKILL.md); [skills/core-tools/bmad-party-mode/scripts/resolve_party.py](https://github.com/bmad-code-org/BMAD-METHOD/blob/466d3822ba28eeff215d08a52500b2aa4df06cf3/skills/core-tools/bmad-party-mode/scripts/resolve_party.py); [docs/start/how-bmad-works.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/466d3822ba28eeff215d08a52500b2aa4df06cf3/docs/start/how-bmad-works.md); [skills/method/bmod-method/scripts/tickets.py](https://github.com/bmad-code-org/BMAD-METHOD/blob/466d3822ba28eeff215d08a52500b2aa4df06cf3/skills/method/bmod-method/scripts/tickets.py)
- Basis: structural
- Confidence: high
- Caveats: Composed host coordination may be substantial; not imported.

### Absence scope

- Surfaces inspected: skills/core-tools/bmad-party-mode/SKILL.md, skills/core-tools/bmad-party-mode/scripts/resolve_party.py, docs/start/how-bmad-works.md, skills/method/bmod-method/scripts/tickets.py
- Plausible first-party paths checked: Story dependency order and party session/subagent/team modes.
- Why no material first-party path remains: Ordering supplies predeclared dependencies; native roster scripts do not decide or enforce novel cross-agent conflict resolutions.

## S3 — Inside-and-now control

- State: —
- Function: No native whole-current controller.
- Disturbance / variety regulated: Current workload/commitments, incomplete ticket state.
- Decisive decision or feedback right: Allocate present shared resources or intervene across operational units.
- Decision owner: External Chief of Staff persona or human product owner.
- Supporting / enforcement mechanisms: Ticket tree, setup/help, recommended next activity.
- Closure path: External session reads tickets and recommends next work; runtime control remains outside repository.
- Why this is / is not agent-owned: The title Chief of Staff and current status file do not confer actual native decision/feedback rights.
- Evidence: [README.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/466d3822ba28eeff215d08a52500b2aa4df06cf3/README.md); [docs/start/how-bmad-works.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/466d3822ba28eeff215d08a52500b2aa4df06cf3/docs/start/how-bmad-works.md); [skills/core-tools/bmad/SKILL.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/466d3822ba28eeff215d08a52500b2aa4df06cf3/skills/core-tools/bmad/SKILL.md); [skills/method/bmod-method/scripts/tickets.py](https://github.com/bmad-code-org/BMAD-METHOD/blob/466d3822ba28eeff215d08a52500b2aa4df06cf3/skills/method/bmod-method/scripts/tickets.py)
- Basis: structural
- Confidence: high
- Caveats: Product/project owner decisions are not native S3 of the skill layer.

### Absence scope

- Surfaces inspected: README.md, docs/start/how-bmad-works.md, skills/core-tools/bmad/SKILL.md, skills/method/bmod-method/scripts/tickets.py
- Plausible first-party paths checked: Chief of Staff recommendation, ticket state, scope/plan approval and external BMad Loop.
- Why no material first-party path remains: No first-party model/controller autonomously decides current portfolio resources; deterministic tickets record not own choices.

## S3* — Complementary audit

- State: —
- Function: No repository-local agent-owned independent audit closure.
- Disturbance / variety regulated: False claims of correctness, missed code defects and test gaps.
- Decisive decision or feedback right: Independently inspect actual diff/tests, decide findings, return for correction.
- Decision owner: External host subagents and main session/human; BMad supplies review protocol.
- Supporting / enforcement mechanisms: Diff path, separate lens prompts, finding triage and loopback instructions.
- Closure path: Host launches lenses, reads results, classifies/patches; if unavailable the workflow halts and requests separate human-managed sessions.
- Why this is / is not agent-owned: Review protocol is materially specific, but independent execution and corrective choice both belong to external agent runtime.
- Evidence: [skills/method/bmad-build/step-04-review.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/466d3822ba28eeff215d08a52500b2aa4df06cf3/skills/method/bmad-build/step-04-review.md); [skills/method/bmad-code-review/SKILL.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/466d3822ba28eeff215d08a52500b2aa4df06cf3/skills/method/bmad-code-review/SKILL.md); [skills/core-tools/bmad-review/SKILL.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/466d3822ba28eeff215d08a52500b2aa4df06cf3/skills/core-tools/bmad-review/SKILL.md)
- Basis: structural
- Confidence: high
- Caveats: A composed setup can have strong complementary audit; not the native repository boundary of this exclusion.

### Absence scope

- Surfaces inspected: skills/method/bmad-build/step-04-review.md, skills/method/bmad-code-review/SKILL.md, skills/core-tools/bmad-review/SKILL.md
- Plausible first-party paths checked: Independent review lenses, host subagent or manual fallback, triage and correction return.
- Why no material first-party path remains: All discretionary reviewer and corrective actors are host sessions; no repository-owned agent runtime establishes the function.

## S4 — Outside-and-then intelligence

- State: —
- Function: No native external-prospective adaptation owner.
- Disturbance / variety regulated: Changing requirements, learning from prior epics and skill performance.
- Decisive decision or feedback right: Choose future capability changes and establish return.
- Decision owner: External host agent and human skill author or product owner.
- Supporting / enforcement mechanisms: Retrospective evidence scripts, skill evals, customization and templates.
- Closure path: Host generates retrospective and replan, or runs eval through chosen harness and modifies skill with user-directed authoring.
- Why this is / is not agent-owned: Evidence tools and configuration are useful construction machinery, not a repository-owned autonomous S4 actor.
- Evidence: [docs/start/how-bmad-works.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/466d3822ba28eeff215d08a52500b2aa4df06cf3/docs/start/how-bmad-works.md); [skills/method/bmad-retrospective/SKILL.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/466d3822ba28eeff215d08a52500b2aa4df06cf3/skills/method/bmad-retrospective/SKILL.md); [skills/method/bmad-retrospective/scripts/git_evidence.py](https://github.com/bmad-code-org/BMAD-METHOD/blob/466d3822ba28eeff215d08a52500b2aa4df06cf3/skills/method/bmad-retrospective/scripts/git_evidence.py); [skills/toolsmith/bmad-eval/SKILL.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/466d3822ba28eeff215d08a52500b2aa4df06cf3/skills/toolsmith/bmad-eval/SKILL.md); [skills/toolsmith/bmad-toolsmith/SKILL.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/466d3822ba28eeff215d08a52500b2aa4df06cf3/skills/toolsmith/bmad-toolsmith/SKILL.md)
- Basis: structural
- Confidence: high
- Caveats: Toolsmith is an optional module and evals can inform actual adaptation by a composed agent system.

### Absence scope

- Surfaces inspected: docs/start/how-bmad-works.md, skills/method/bmad-retrospective/SKILL.md, skills/method/bmad-retrospective/scripts/git_evidence.py, skills/toolsmith/bmad-eval/SKILL.md, skills/toolsmith/bmad-toolsmith/SKILL.md
- Plausible first-party paths checked: Learn-and-adjust, skill evaluation and description-optimization, user customization.
- Why no material first-party path remains: Host executes decisions and writes revised content; no native prospective agent loop is implemented.

## S5 — Policy and identity

- State: —
- Function: No native ultimate-policy owner.
- Disturbance / variety regulated: Rules and scope disputes affecting installed skills.
- Decisive decision or feedback right: Decide identity or ultimate policy and return to operations.
- Decision owner: Human project owner/external session; static skill instructions.
- Supporting / enforcement mechanisms: Customization layers, frozen intent and human escalation.
- Closure path: Rendered workflow follows configured rules; intent gaps halt for human, not a whole-system native policy decision.
- Why this is / is not agent-owned: Static customization and task intent approval do not establish S5 closure.
- Evidence: [skills/core-tools/bmad-customize/SKILL.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/466d3822ba28eeff215d08a52500b2aa4df06cf3/skills/core-tools/bmad-customize/SKILL.md); [skills/core-tools/bmad/scripts/resolve_customization.py](https://github.com/bmad-code-org/BMAD-METHOD/blob/466d3822ba28eeff215d08a52500b2aa4df06cf3/skills/core-tools/bmad/scripts/resolve_customization.py); [skills/method/bmad-build/step-04-review.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/466d3822ba28eeff215d08a52500b2aa4df06cf3/skills/method/bmad-build/step-04-review.md); [docs/start/how-bmad-works.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/466d3822ba28eeff215d08a52500b2aa4df06cf3/docs/start/how-bmad-works.md)
- Basis: structural
- Confidence: high
- Caveats: Maintainer governance and host policies excluded.

### Absence scope

- Surfaces inspected: skills/core-tools/bmad-customize/SKILL.md, skills/core-tools/bmad/scripts/resolve_customization.py, skills/method/bmad-build/step-04-review.md, docs/start/how-bmad-works.md
- Plausible first-party paths checked: Customization and rule resolution, frozen intent, user loopback.
- Why no material first-party path remains: No runtime identity-level matter-to-authority-return loop inside the distributed skill layer.

## Distributed OSS parent arrangement

Repository maintainers are outside the installed workflow and do not inherit an organization-level P grade.

## Self-hosted and non-human modes

External coding host required; build-auto uses the same skill rendering and host execution path. Party modes are explicitly conditional on host-supported mechanics.

## Recursion

Ticket hierarchy and nested personas are not proof of nested viable systems.

## Variety and escalation

Skill routing, review lens findings, loopback cap, human escalations and deterministic validation are support. No independent execution claim.

## Evidence gaps

Static frozen-source review, no installed coding-host run, toolsmith benchmark execution or BMad Loop assessment. This exclusion does not mean the host-plus-BMad organizational arrangement is non-agentic.
