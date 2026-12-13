---
harness_id: khudi
project_name: Khudi
repository: https://github.com/dsqstudio/khudi
review_ref: 66a21f6f27f4823c236fa76ffba0d76488e171cd
reviewed_at: 2026-12-13
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: C
autonomy_s3: —
autonomy_s3_star: C
autonomy_s4: P
autonomy_s5: P
---
# Khudi

## Review boundary

- System in focus: One user's installed Khudi alignment harness, including shipped skills, CLI/MCP and optional multi-specialist workflow composed in a compatible host.
- Purpose and identity: Private user-owned AI assistance aligned to durable user decisions, with research, writing, local tools and relationship briefs.
- Relevant environment: User, host coding/agent application, local brain and transcripts, external research and community layers, client updates.
- Standard-distribution boundary: Installed plugin/CLI and first-party skill packs, generated always-on rules and local state. Generic host capabilities or external connectors alone not credited.
- Credited operating / distribution surfaces: Agent skills and packs, plugin manifest, CLI/MCP, wisdom retrieval, append/supersede, hooks, layer/updater and Codex.
- Adjacent first-party surfaces excluded from ownership: Upstream product development, marketplace publication, CI, tests and example data; private user state is not shipped evidence of an actual deployment.
- First-party operating / deployment modes considered: CLI init/sync with host agent, Claude Code plugin, local MCP, composed multi-lane bench.
- Recursion level: One user's installed harness, not upstream repository governance or entire external host organization.
- Reviewed revision: 66a21f6f27f4823c236fa76ffba0d76488e171cd
- Observation date: 2026-12-13
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The Python CLI and MCP expose a local Markdown wisdom store and FTS5 index, atomic validated append/supersede, relationship graph, layer/skill sync, and session hooks/nudges. The shipped agent skills instruct the host to retrieve context, make decisions and use tools for tasks; they do not supply a standalone model engine. The manifest installs 15 skills. The host sync code generates an always-on rule and can wire a Claude UserPromptSubmit hook. Dreaming processes human decisions and friction; update nudges and layer management provide explicit capability changes. [README.md](https://github.com/dsqstudio/khudi/blob/66a21f6f27f4823c236fa76ffba0d76488e171cd/README.md); [.claude-plugin/plugin.json](https://github.com/dsqstudio/khudi/blob/66a21f6f27f4823c236fa76ffba0d76488e171cd/.claude-plugin/plugin.json); [khudilib/harnesses.py](https://github.com/dsqstudio/khudi/blob/66a21f6f27f4823c236fa76ffba0d76488e171cd/khudilib/harnesses.py); [khudilib/mcp.py](https://github.com/dsqstudio/khudi/blob/66a21f6f27f4823c236fa76ffba0d76488e171cd/khudilib/mcp.py); [khudilib/store.py](https://github.com/dsqstudio/khudi/blob/66a21f6f27f4823c236fa76ffba0d76488e171cd/khudilib/store.py); [khudilib/append.py](https://github.com/dsqstudio/khudi/blob/66a21f6f27f4823c236fa76ffba0d76488e171cd/khudilib/append.py); [khudilib/nudges.py](https://github.com/dsqstudio/khudi/blob/66a21f6f27f4823c236fa76ffba0d76488e171cd/khudilib/nudges.py); [khudilib/updater.py](https://github.com/dsqstudio/khudi/blob/66a21f6f27f4823c236fa76ffba0d76488e171cd/khudilib/updater.py); [khudilib/layers.py](https://github.com/dsqstudio/khudi/blob/66a21f6f27f4823c236fa76ffba0d76488e171cd/khudilib/layers.py).

## Operational model

The user-facing agent performs research, writing, social briefs and tool building, selects sources and uses shipped commands. In the optional bench pattern, separate specialist lanes deliver outcomes and a workhorse builds tools; front door coordinates/synthesizes. The host must instantiate the optional roles; installation alone does not establish a staffed bench. User-owned personal rules define enduring alignment.

## S1 — Operations

- State: A
- Function: Produce source-grounded research and personal assistance, local tools and relationship briefs.
- Disturbance / variety regulated: Varied questions, missing evidence, changing context and user preferences.
- Decisive decision or feedback right: Choose source searches, interpret results, draft deliverables and call local graph/tool commands.
- Decision owner: Host agent executing shipped Khudi skills.
- Supporting / enforcement mechanisms: Installed SKILL.md, CLI/MCP, FTS5 hydration, provenance-required graph commands and lint.
- Closure path: Agent receives task, retrieves rules/context, selects evidence and tools, writes source-linked output or updates graph with provenance, then returns brief/artifact.
- Boundary reachability: Manifest explicitly installs the operational skills; sync generates always-on rules and hooks; Codex CLI implements the local data surface.
- Why this is / is not agent-owned: Removing model leaves data/store mechanics but not discretionary research, writing or tool choices.
- Evidence: [.claude-plugin/plugin.json](https://github.com/dsqstudio/khudi/blob/66a21f6f27f4823c236fa76ffba0d76488e171cd/.claude-plugin/plugin.json); [plugin/rules/AGENTS.md](https://github.com/dsqstudio/khudi/blob/66a21f6f27f4823c236fa76ffba0d76488e171cd/plugin/rules/AGENTS.md); [khudilib/harnesses.py](https://github.com/dsqstudio/khudi/blob/66a21f6f27f4823c236fa76ffba0d76488e171cd/khudilib/harnesses.py); [packs/codex/SKILL.md](https://github.com/dsqstudio/khudi/blob/66a21f6f27f4823c236fa76ffba0d76488e171cd/packs/codex/SKILL.md); [khudilib/codex.py](https://github.com/dsqstudio/khudi/blob/66a21f6f27f4823c236fa76ffba0d76488e171cd/khudilib/codex.py); [agent/clear-writing/SKILL.md](https://github.com/dsqstudio/khudi/blob/66a21f6f27f4823c236fa76ffba0d76488e171cd/agent/clear-writing/SKILL.md); [agent/verify-first/SKILL.md](https://github.com/dsqstudio/khudi/blob/66a21f6f27f4823c236fa76ffba0d76488e171cd/agent/verify-first/SKILL.md)
- Basis: structural
- Confidence: high
- Caveats: Host and appropriate connectors required; no live provider run.


## S2 — Coordination

- State: C
- Function: Reduce mutually inconsistent specialist lane outputs and duplicate/conflicting demands on the user's attention; protect shared wisdom from cross-scope contamination.
- Disturbance / variety regulated: Several specialist lanes with separate goals may issue incompatible or duplicate user-facing recommendations; concurrent shared log writers and local/global scope conflict.
- Decisive decision or feedback right: Choose the front-door channel and negotiate cross-lane constraints before releasing a single synthesis.
- Decision owner: Constructor composing the bench roles on a host; the shipped skill specifies the relation, not an installed role dispatcher.
- Supporting / enforcement mechanisms: Source-linked handoffs, direct specialist critique, one front door, scope labels and flock-locked append.
- Closure path: Peers exchange source evidence and tensions before conclusion; front door synthesizes after critique, avoiding separate contradictory briefings; subsequent work uses scoped hydrated wisdom.
- Boundary reachability: bench-collaboration is an installed skill; its named front-door/specialist/workhorse role pattern requires host-specific composition.
- Why this is / is not agent-owned: The host can instantiate agents but Khudi does not autonomously create or assign peer roles by itself; C is the specific coordination path.
- Distinct S1 units: Optional specialist lanes delivering independent domain briefs/research and workhorse delivering tools.
- Inter-S1 disturbance: Competing domain north stars, missing shared constraints and multiple specialist messages to the same user; cross-workspace context contamination.
- Attenuating coordination relation: Direct peer constraint checks, source-linked handoffs and single front-door synthesis after cross-critique; scoped shared wisdom.
- Feedback into subsequent S1 behaviour: Peers expand/check constraints before finishing; the front door's synthesis is based on resulting tensions and verified outcomes; scoped retrieval dampens inappropriate rules.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The bench pattern explicitly prevents conflicting and duplicate outputs and requires correction before user-facing conclusion, not just routing tasks.
- Evidence: [agent/bench-collaboration/SKILL.md](https://github.com/dsqstudio/khudi/blob/66a21f6f27f4823c236fa76ffba0d76488e171cd/agent/bench-collaboration/SKILL.md); [agent/two-voice-wisdoms/SKILL.md](https://github.com/dsqstudio/khudi/blob/66a21f6f27f4823c236fa76ffba0d76488e171cd/agent/two-voice-wisdoms/SKILL.md); [packs/calm-attention/SKILL.md](https://github.com/dsqstudio/khudi/blob/66a21f6f27f4823c236fa76ffba0d76488e171cd/packs/calm-attention/SKILL.md); [khudilib/append.py](https://github.com/dsqstudio/khudi/blob/66a21f6f27f4823c236fa76ffba0d76488e171cd/khudilib/append.py); [khudilib/store.py](https://github.com/dsqstudio/khudi/blob/66a21f6f27f4823c236fa76ffba0d76488e171cd/khudilib/store.py); [.claude-plugin/plugin.json](https://github.com/dsqstudio/khudi/blob/66a21f6f27f4823c236fa76ffba0d76488e171cd/.claude-plugin/plugin.json)
- Basis: structural
- Confidence: medium
- Caveats: No observed live bench run; locking alone is not agent coordination.


## S3 — Inside-and-now control

- State: —
- Function: No supplied whole-harness current-control decision path beyond task-level routing and personal attention workflows established.
- Disturbance / variety regulated: Potential competition for current agent work resources and commitments.
- Decisive decision or feedback right: Not established at whole-harness boundary.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Front-door triage, open-loops board, diary clash packs, user confirmations and status/doctor commands.
- Closure path: Task-level choices and personal commitments are recorded, but no demonstrated whole-harness current resource/commitment controller.
- Why this is / is not agent-owned: The user's personal agenda and generic task triage are not by themselves current control of the harness's operational units.
- Evidence: [agent/bench-collaboration/SKILL.md](https://github.com/dsqstudio/khudi/blob/66a21f6f27f4823c236fa76ffba0d76488e171cd/agent/bench-collaboration/SKILL.md); [packs/calm-attention/SKILL.md](https://github.com/dsqstudio/khudi/blob/66a21f6f27f4823c236fa76ffba0d76488e171cd/packs/calm-attention/SKILL.md); [khudilib/doctor.py](https://github.com/dsqstudio/khudi/blob/66a21f6f27f4823c236fa76ffba0d76488e171cd/khudilib/doctor.py); [khudilib/session.py](https://github.com/dsqstudio/khudi/blob/66a21f6f27f4823c236fa76ffba0d76488e171cd/khudilib/session.py); [plugin/rules/AGENTS.md](https://github.com/dsqstudio/khudi/blob/66a21f6f27f4823c236fa76ffba0d76488e171cd/plugin/rules/AGENTS.md)
- Basis: structural
- Confidence: medium
- Caveats: A deployed bench could have an S3 owner, but not credited from role labels or generic open loops alone.

### Absence scope

- Surfaces inspected: Bench roles, calm attention/open loops, CLI status/doctor, session context, parent confirmation.
- Plausible first-party paths checked: Front-door assignment, diary priority, user send-confirm and update decisions.
- Why no material first-party path remains: The front-door workflow specifies task routing/synthesis; user diary decisions regulate the user's life rather than demonstrated whole-harness shared capacity. No first-party specific current resource/commitment control loop identified.


## S3* — Complementary audit

- State: C
- Function: Challenge specialist or compressed reports by complementary access to primary sources before downstream use.
- Disturbance / variety regulated: A peer summary may omit, distort or invent source facts and lead to wrong decisions.
- Decisive decision or feedback right: Re-open raw sources, independently search and judge whether the original report is reliable.
- Decision owner: Composed independent recipient/front-door agent rather than report author; Khudi provides the specific verify-first path but not a separately instantiated auditor.
- Supporting / enforcement mechanisms: Required source pointers, verify-first procedure, bench role separation and cross-critique.
- Closure path: A downstream agent independently opens primary records and searches beyond the peer slice; source disagreement overrides summary and changes the resulting synthesis/action.
- Boundary reachability: verify-first and bench-collaboration are installed skills and explicitly connect peer handoff to primary-source reinspection; host role composition required.
- Why this is / is not agent-owned: Independent judgment belongs to the verifier, not retrieval/lint; separate role not automatically instantiated.
- Claim being audited: A specialist's compressed source-linked report accurately represents primary evidence.
- Ordinary reporting path: Specialist reports verified outcome and source pointer to front door.
- Complementary access path: Receiver opens full original source and runs independent breadth/depth pass rather than relying on peer slice.
- Independence boundary: Distinct recipient in composed bench, not the original summarizer; no separate process/security identity supplied.
- Who acts on findings: Front door/receiving agent treats primary source as authoritative and revises action or final synthesis.
- Evidence: [agent/verify-first/SKILL.md](https://github.com/dsqstudio/khudi/blob/66a21f6f27f4823c236fa76ffba0d76488e171cd/agent/verify-first/SKILL.md); [agent/bench-collaboration/SKILL.md](https://github.com/dsqstudio/khudi/blob/66a21f6f27f4823c236fa76ffba0d76488e171cd/agent/bench-collaboration/SKILL.md); [.claude-plugin/plugin.json](https://github.com/dsqstudio/khudi/blob/66a21f6f27f4823c236fa76ffba0d76488e171cd/.claude-plugin/plugin.json); [agent/two-voice-wisdoms/SKILL.md](https://github.com/dsqstudio/khudi/blob/66a21f6f27f4823c236fa76ffba0d76488e171cd/agent/two-voice-wisdoms/SKILL.md)
- Basis: structural
- Confidence: medium
- Caveats: Claim-relative independence if the receiving agent is distinct; same-agent routine fact checking does not count. No actual independent run claimed.


## S4 — Outside-and-then intelligence

- State: P
- Function: Adapt future harness capability in response to upstream updates and user-environment needs.
- Disturbance / variety regulated: New upstream/layer versions, recurring manual work, changed user needs and potential workflow improvements.
- Decisive decision or feedback right: Choose whether to adopt a proposed upstream update, tool or workflow change.
- Decision owner: User/parent chooses adoption; agent researches and proposes.
- Supporting / enforcement mechanisms: Update nudges/check_update/apply_update, layer management, Dreaming REM proposals and make-the-tool.
- Closure path: Agent compares upstream or repeated friction and proposes capability change; user approves update or tool requirements; update applies and syncs skills or agent builds tested tool in private brain for subsequent work.
- Boundary reachability: Always-on rule and nudges surface actual upstream changes; CLI update and shipped make-the-tool/Dreaming skills provide implementation and return paths.
- Why this is / is not agent-owned: Agent proposes changes but explicit user approval governs update and doctrine changes. Internal memory consolidation alone is not counted.
- External distinction: Upstream Git/PyPI and community layer updates, changing requirements in the user's operating environment.
- Future / prospective distinction: Future client capability, recurring-friction reduction and alternative workflow/tool design.
- Adaptation option generated: Specific update, local tool, skill or workflow change with user-facing proposal.
- Path back into current capability / S3: Parent approves selected change; CLI updates/syncs or agent builds and tests private tool; subsequent host operation uses updated capability.
- Evidence: [plugin/rules/AGENTS.md](https://github.com/dsqstudio/khudi/blob/66a21f6f27f4823c236fa76ffba0d76488e171cd/plugin/rules/AGENTS.md); [khudilib/nudges.py](https://github.com/dsqstudio/khudi/blob/66a21f6f27f4823c236fa76ffba0d76488e171cd/khudilib/nudges.py); [khudilib/updater.py](https://github.com/dsqstudio/khudi/blob/66a21f6f27f4823c236fa76ffba0d76488e171cd/khudilib/updater.py); [khudilib/layers.py](https://github.com/dsqstudio/khudi/blob/66a21f6f27f4823c236fa76ffba0d76488e171cd/khudilib/layers.py); [agent/dreaming/SKILL.md](https://github.com/dsqstudio/khudi/blob/66a21f6f27f4823c236fa76ffba0d76488e171cd/agent/dreaming/SKILL.md); [agent/make-the-tool/SKILL.md](https://github.com/dsqstudio/khudi/blob/66a21f6f27f4823c236fa76ffba0d76488e171cd/agent/make-the-tool/SKILL.md)
- Basis: structural
- Confidence: high
- Caveats: No update or private user operation run in this review; periodic prompting itself is not autonomy.


## S5 — Policy and identity

- State: P
- Function: Keep enduring user-defined purpose, non-negotiable rules and governing authority coherent across host sessions.
- Disturbance / variety regulated: Conflicting earlier and newer rules, user corrections and proposed changes to lasting doctrine.
- Decisive decision or feedback right: Decide whether an active hard rule can be overridden or replaced, and whether L0 doctrine is promoted.
- Decision owner: User as legitimate parent; agent records exact decision and proposes but cannot silently change doctrine.
- Supporting / enforcement mechanisms: Two-Voice log, append/supersede, active rule hydration, generated always-on rule, Dreaming approval boundary.
- Closure path: User locks or supersedes rule, agent logs exact user voice and cites IDs; superseded state changes retrieval, active local hard rules are pinned, next turn hydrates and follows returned policy.
- Boundary reachability: Installed two-voice and dreaming skills, generated rule and CLI/MCP state operations expose the complete route.
- Why this is / is not agent-owned: Agent can interpret and propose but user retains ultimate alignment authority; deterministic store does not decide policy.
- Identity / ultimate-policy issue: Lasting user-defined rules, alignment doctrine and what authority can supersede them, not a routine draft/send decision.
- Ultimate authority in each claimed mode: User owns hard-rule exception, supersession and L0 sign-off.
- Return-to-operation path: Two-Voice log and supersede mark durable authority; FTS5 excludes superseded entries and pins active local hard rules; generated rule requires hydration before planning.
- Evidence: [agent/two-voice-wisdoms/SKILL.md](https://github.com/dsqstudio/khudi/blob/66a21f6f27f4823c236fa76ffba0d76488e171cd/agent/two-voice-wisdoms/SKILL.md); [agent/dreaming/SKILL.md](https://github.com/dsqstudio/khudi/blob/66a21f6f27f4823c236fa76ffba0d76488e171cd/agent/dreaming/SKILL.md); [plugin/rules/AGENTS.md](https://github.com/dsqstudio/khudi/blob/66a21f6f27f4823c236fa76ffba0d76488e171cd/plugin/rules/AGENTS.md); [khudilib/harnesses.py](https://github.com/dsqstudio/khudi/blob/66a21f6f27f4823c236fa76ffba0d76488e171cd/khudilib/harnesses.py); [khudilib/append.py](https://github.com/dsqstudio/khudi/blob/66a21f6f27f4823c236fa76ffba0d76488e171cd/khudilib/append.py); [khudilib/store.py](https://github.com/dsqstudio/khudi/blob/66a21f6f27f4823c236fa76ffba0d76488e171cd/khudilib/store.py); [khudilib/mcp.py](https://github.com/dsqstudio/khudi/blob/66a21f6f27f4823c236fa76ffba0d76488e171cd/khudilib/mcp.py)
- Basis: structural
- Confidence: high
- Caveats: Behavioral instruction, not a tamperproof authorization boundary; user-private content is not inspected.


## Recursion

Specialist lanes and layered memory do not establish complete recursive viable systems.

## Variety and escalation

User correction, context and external sources expand regulatory distinctions. Hydration and scope filtering attenuate noise; hard-rule conflicts and adaptation proposals return to user. No distinct algedonic channel or full viability assertion.

## Evidence gaps

Static pinned source and test-surface inspection only; no live provider, private user data or independent secondary audit. Multi-agent S2/S3* paths need host composition, with no claimed independent security principal.
