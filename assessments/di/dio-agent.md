---
harness_id: dio-agent
project_name: DIO Agent
repository: https://github.com/fercandid10/dio-agent
review_ref: 17387e9377a51e23735fd0e22669e45a7b2b190a
reviewed_at: 2026-12-13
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
# DIO Agent

## Review boundary

- System in focus: The fercandid10/dio-agent educational mentor instruction distribution, including its experimental GuardAI specialization, at the exact frozen revision.
- Purpose and identity: Help learners understand technology, plan studies and practice securely without completing their learning challenges for them.
- Relevant environment: Learner, DIO educational material, separately installed agent host and its optional web-search/MCP tools, local educational lab.
- Standard-distribution boundary: Repository workspace with AGENTS.md, CLAUDE.md import, persona, knowledge files, seven skills and a standalone Python/SQLite learning lab; no independently shipped agent execution runtime.
- Credited operating / distribution surfaces: Host-loaded instructions, skill selection guidance, knowledge, optional external search setup instructions, and local parameterized-login demonstration.
- Adjacent first-party surfaces excluded from ownership: GuardAI screenshots, lab report and learning exercises as evidence of lab work rather than a live mentor control loop; separately installed host model, tools and execution loop are external.
- First-party operating / deployment modes considered: Open workspace in a compatible external AGENTS.md host or Claude Code import; host-native web search or user-configured external MCP; direct execution of the educational SQLite lab.
- Recursion level: The pinned repository distribution, not the educational platform, learner's career, external host or development organization.
- Reviewed revision: 17387e9377a51e23735fd0e22669e45a7b2b190a
- Observation date: 2026-12-13
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The README explicitly distinguishes the mentor from the harness and requires the user to install a separate host, then open the workspace. AGENTS.md defines a single mentor, a skill-selection table, behavior constraints and an update instruction. CLAUDE.md imports the same instructions. Skills specify instructional conversations, research, portfolio review and vulnerability-learning guidance. Web search is performed by the external host or a separately configured MCP server, with a learner fallback if unavailable. The only Python source, app.py, creates an in-memory SQLite table and performs a parameterized interactive login; it contains no model invocation, agent dispatch, tool-result loop or connection to the mentor. GuardAI documentation describes that code as a controlled learning lab. The complete pinned tree contains Markdown, images, the lab script and gitignore, not an installed mentor engine or agent-specific tool adapter. [README.md](https://github.com/fercandid10/dio-agent/blob/17387e9377a51e23735fd0e22669e45a7b2b190a/README.md); [AGENTS.md](https://github.com/fercandid10/dio-agent/blob/17387e9377a51e23735fd0e22669e45a7b2b190a/AGENTS.md); [CLAUDE.md](https://github.com/fercandid10/dio-agent/blob/17387e9377a51e23735fd0e22669e45a7b2b190a/CLAUDE.md); [skills/README.md](https://github.com/fercandid10/dio-agent/blob/17387e9377a51e23735fd0e22669e45a7b2b190a/skills/README.md); [skills/web-search/SKILL.md](https://github.com/fercandid10/dio-agent/blob/17387e9377a51e23735fd0e22669e45a7b2b190a/skills/web-search/SKILL.md); [docs/youcom-mcp.md](https://github.com/fercandid10/dio-agent/blob/17387e9377a51e23735fd0e22669e45a7b2b190a/docs/youcom-mcp.md); [app.py](https://github.com/fercandid10/dio-agent/blob/17387e9377a51e23735fd0e22669e45a7b2b190a/app.py); [docs/guardai/README.md](https://github.com/fercandid10/dio-agent/blob/17387e9377a51e23735fd0e22669e45a7b2b190a/docs/guardai/README.md).

## Operational model

Learner opens the repository in a separately installed host, the host reads the mentor instructions, chooses a skill and performs conversation or tool actions, then the host interprets results and responds to the learner. The first-party workspace specifies what a mentor should do but neither creates nor operates the autonomous decision/action loop. The standalone lab performs a deterministic login demonstration without agent involvement. The candidate is distinct from the original DIO repository named in its setup guide (GitHub repository ID 1494586428 for the reviewed candidate); no source substitution was made. 

**Canonical disposition: excluded-no-agentic-vsm.** This is a boundary-relative finding about first-party harness ownership, not a judgment against the usefulness of the mentor skills or the agentic behavior of a combined external host deployment.

## S1 — Operations

- State: —
- Function: No first-party autonomous mentor decision/action loop is supplied.
- Disturbance / variety regulated: Learner goals, uncertain curriculum content, missing sources and feedback about comprehension.
- Decisive decision or feedback right: No function-specific organizational decision path supplied at the reviewed first-party boundary.
- Decision owner: None established at that boundary.
- Supporting / enforcement mechanisms: Persona, skill routing instructions, source-grounding procedures, external search configuration, deterministic lab.
- Closure path: A host agent chooses and executes the procedure and consumes its search or learner feedback. The local lab accepts input, queries SQLite and prints a result without agent cognition.
- Why this is / is not agent-owned: The dynamic choices belong to the separately installed host. Removing it leaves instructions, knowledge and a deterministic learning example, not an autonomous mentor execution path.
- Evidence: [README.md](https://github.com/fercandid10/dio-agent/blob/17387e9377a51e23735fd0e22669e45a7b2b190a/README.md); [AGENTS.md](https://github.com/fercandid10/dio-agent/blob/17387e9377a51e23735fd0e22669e45a7b2b190a/AGENTS.md); [CLAUDE.md](https://github.com/fercandid10/dio-agent/blob/17387e9377a51e23735fd0e22669e45a7b2b190a/CLAUDE.md); [skills/study-plan/SKILL.md](https://github.com/fercandid10/dio-agent/blob/17387e9377a51e23735fd0e22669e45a7b2b190a/skills/study-plan/SKILL.md); [skills/web-search/SKILL.md](https://github.com/fercandid10/dio-agent/blob/17387e9377a51e23735fd0e22669e45a7b2b190a/skills/web-search/SKILL.md); [docs/youcom-mcp.md](https://github.com/fercandid10/dio-agent/blob/17387e9377a51e23735fd0e22669e45a7b2b190a/docs/youcom-mcp.md); [app.py](https://github.com/fercandid10/dio-agent/blob/17387e9377a51e23735fd0e22669e45a7b2b190a/app.py)
- Basis: explicit and structural
- Confidence: high
- Caveats: Bounded to the pinned distribution; does not deny capabilities of a separately installed host or a composite deployment.

### Absence scope

- Surfaces inspected: Complete tree, host setup/import, skill registry and procedures, search integration guide, sole Python file, lab documentation.
- Plausible first-party paths checked: Host-loaded skill selection as owned agent operation; conditional search and student feedback as a first-party tool loop; lab execution as an agent runtime.
- Why no material first-party path remains: The repository explicitly requires the external harness and does not mount or drive its model/tool loop. Its only executable program implements unrelated deterministic login. No first-party agent actor or runtime feedback binding remains.

## S2 — Coordination

- State: —
- Function: No coordination between distinct first-party autonomous operational units.
- Disturbance / variety regulated: Potential conflicts between mentoring, research and study-planning activity.
- Decisive decision or feedback right: No function-specific organizational decision path supplied at the reviewed first-party boundary.
- Decision owner: None established at that boundary.
- Supporting / enforcement mechanisms: Single mentor skill table, sequential skill recommendations and learner conversation.
- Closure path: One external host selects or combines procedures; no peer coordination feedback is supplied.
- Why this is / is not agent-owned: Different skills are not independent operating actors, and skill sequencing is not mutual interference regulation.
- Evidence: [AGENTS.md](https://github.com/fercandid10/dio-agent/blob/17387e9377a51e23735fd0e22669e45a7b2b190a/AGENTS.md); [skills/README.md](https://github.com/fercandid10/dio-agent/blob/17387e9377a51e23735fd0e22669e45a7b2b190a/skills/README.md); [skills/study-plan/SKILL.md](https://github.com/fercandid10/dio-agent/blob/17387e9377a51e23735fd0e22669e45a7b2b190a/skills/study-plan/SKILL.md); [skills/ai-builder-path/SKILL.md](https://github.com/fercandid10/dio-agent/blob/17387e9377a51e23735fd0e22669e45a7b2b190a/skills/ai-builder-path/SKILL.md)
- Basis: explicit and structural
- Confidence: high
- Caveats: Bounded to the pinned distribution; does not deny capabilities of a separately installed host or a composite deployment.

### Absence scope

- Surfaces inspected: Skill registry, study-plan prerequisites, AI Builder recommendation and single mentor instructions.
- Plausible first-party paths checked: Multiple skill paths as separate S1 cells; switching between them as coordination; independent host sessions as peers.
- Why no material first-party path remains: All seven skills are procedures for one mentor. No distinct owned S1 units or mutual interference and corrective feedback relation is provided.

## S3 — Inside-and-now control

- State: —
- Function: No whole-harness current-control decision path.
- Disturbance / variety regulated: Potential constraints on task effort, source searches and learner commitments.
- Decisive decision or feedback right: No function-specific organizational decision path supplied at the reviewed first-party boundary.
- Decision owner: None established at that boundary.
- Supporting / enforcement mechanisms: Search-attempt limits, learner questions, course scheduling guidance and update requests.
- Closure path: Instructions constrain the external agent's local task choices and adjust the learner's plan, not current resource commitments across owned operations.
- Why this is / is not agent-owned: Study-plan scheduling concerns the learner's work; fixed search bounds and isolated user feedback are not whole-harness current control.
- Evidence: [AGENTS.md](https://github.com/fercandid10/dio-agent/blob/17387e9377a51e23735fd0e22669e45a7b2b190a/AGENTS.md); [skills/study-plan/SKILL.md](https://github.com/fercandid10/dio-agent/blob/17387e9377a51e23735fd0e22669e45a7b2b190a/skills/study-plan/SKILL.md); [skills/web-search/SKILL.md](https://github.com/fercandid10/dio-agent/blob/17387e9377a51e23735fd0e22669e45a7b2b190a/skills/web-search/SKILL.md); [skills/ai-builder-path/SKILL.md](https://github.com/fercandid10/dio-agent/blob/17387e9377a51e23735fd0e22669e45a7b2b190a/skills/ai-builder-path/SKILL.md)
- Basis: explicit and structural
- Confidence: high
- Caveats: Bounded to the pinned distribution; does not deny capabilities of a separately installed host or a composite deployment.

### Absence scope

- Surfaces inspected: Task limits, study-plan feedback, learner decision rights and skill selection.
- Plausible first-party paths checked: Search bounds as resource allocation, learner selecting a course as parent current control, adaptive tutoring as controller.
- Why no material first-party path remains: No whole-system view, discretion over active operating commitments, or returned parent current-control decision for the harness itself is supplied.

## S3* — Complementary audit

- State: —
- Function: No claim-relative independent audit path into current harness control.
- Disturbance / variety regulated: Potential discrepancy between a mentor claim and evidence or lab output.
- Decisive decision or feedback right: No function-specific organizational decision path supplied at the reviewed first-party boundary.
- Decision owner: None established at that boundary.
- Supporting / enforcement mechanisms: Citation guidance, source checking, portfolio review, lab validation and saved test evidence.
- Closure path: The same host mentor checks sources and advises on learner artifacts; lab documentation describes tests, not independent review of mentor operations.
- Why this is / is not agent-owned: External source lookup and review of a learner's work are ordinary mentoring tasks, not an independent auditor of the mentor's own claims.
- Evidence: [skills/web-search/SKILL.md](https://github.com/fercandid10/dio-agent/blob/17387e9377a51e23735fd0e22669e45a7b2b190a/skills/web-search/SKILL.md); [skills/portfolio-review/SKILL.md](https://github.com/fercandid10/dio-agent/blob/17387e9377a51e23735fd0e22669e45a7b2b190a/skills/portfolio-review/SKILL.md); [skills/vulnerability-analysis/SKILL.md](https://github.com/fercandid10/dio-agent/blob/17387e9377a51e23735fd0e22669e45a7b2b190a/skills/vulnerability-analysis/SKILL.md); [docs/guardai/README.md](https://github.com/fercandid10/dio-agent/blob/17387e9377a51e23735fd0e22669e45a7b2b190a/docs/guardai/README.md); [app.py](https://github.com/fercandid10/dio-agent/blob/17387e9377a51e23735fd0e22669e45a7b2b190a/app.py)
- Basis: explicit and structural
- Confidence: high
- Caveats: Bounded to the pinned distribution; does not deny capabilities of a separately installed host or a composite deployment.

### Absence scope

- Surfaces inspected: Research and portfolio skills, vulnerability-analysis procedure, lab implementation and evidence documentation.
- Plausible first-party paths checked: Source grounding as audit, portfolio review as complementary control, lab verification as independent mentor audit.
- Why no material first-party path remains: No independent judgment actor or operational finding-return channel into harness control is supplied. The lab tests are separate learning artifacts.

## S4 — Outside-and-then intelligence

- State: —
- Function: No prospective harness adaptation decision loop.
- Disturbance / variety regulated: Potential changes in educational content, technology versions and repository updates.
- Decisive decision or feedback right: No function-specific organizational decision path supplied at the reviewed first-party boundary.
- Decision owner: None established at that boundary.
- Supporting / enforcement mechanisms: Web research, learner career recommendations, manual skill authoring instructions and on-request Git update.
- Closure path: External host retrieves current facts for answers; learner chooses a learning path; user request can trigger retrieval of existing repository changes.
- Why this is / is not agent-owned: Changing subject matter or downloading an update is not a harness adaptation judgment based on future options and feedback to current capability.
- Evidence: [AGENTS.md](https://github.com/fercandid10/dio-agent/blob/17387e9377a51e23735fd0e22669e45a7b2b190a/AGENTS.md); [README.md](https://github.com/fercandid10/dio-agent/blob/17387e9377a51e23735fd0e22669e45a7b2b190a/README.md); [skills/web-search/SKILL.md](https://github.com/fercandid10/dio-agent/blob/17387e9377a51e23735fd0e22669e45a7b2b190a/skills/web-search/SKILL.md); [skills/ai-builder-path/SKILL.md](https://github.com/fercandid10/dio-agent/blob/17387e9377a51e23735fd0e22669e45a7b2b190a/skills/ai-builder-path/SKILL.md); [skills/README.md](https://github.com/fercandid10/dio-agent/blob/17387e9377a51e23735fd0e22669e45a7b2b190a/skills/README.md)
- Basis: explicit and structural
- Confidence: high
- Caveats: Bounded to the pinned distribution; does not deny capabilities of a separately installed host or a composite deployment.

### Absence scope

- Surfaces inspected: Web-search and career skills, update instruction and skill authoring guide.
- Plausible first-party paths checked: Current source research as intelligence, career recommendation as future adaptation, on-request git pull and manual skill authoring as parent-governed adaptation.
- Why no material first-party path remains: The researched future belongs to the learner's education; the update path installs a selected upstream version without a first-party harness adaptation proposal/decision/return process.

## S5 — Policy and identity

- State: —
- Function: No runtime ultimate-policy decision and return path is supplied.
- Disturbance / variety regulated: Potential conflict of educational mission, integrity and requested behavior.
- Decisive decision or feedback right: No function-specific organizational decision path supplied at the reviewed first-party boundary.
- Decision owner: None established at that boundary.
- Supporting / enforcement mechanisms: Static persona, mentor boundaries, integrity instructions and explicit learner decisions about courses.
- Closure path: Host applies fixed mentor constraints; learner may choose their own educational direction. Editing files or updating the repository is possible, but no identity-level adjudication is wired.
- Why this is / is not agent-owned: The persona expresses intended identity rather than an organizational owner capable of settling identity disputes; user course choices do not govern harness identity.
- Evidence: [AGENTS.md](https://github.com/fercandid10/dio-agent/blob/17387e9377a51e23735fd0e22669e45a7b2b190a/AGENTS.md); [CLAUDE.md](https://github.com/fercandid10/dio-agent/blob/17387e9377a51e23735fd0e22669e45a7b2b190a/CLAUDE.md); [agent/persona.md](https://github.com/fercandid10/dio-agent/blob/17387e9377a51e23735fd0e22669e45a7b2b190a/agent/persona.md); [skills/ai-builder-path/SKILL.md](https://github.com/fercandid10/dio-agent/blob/17387e9377a51e23735fd0e22669e45a7b2b190a/skills/ai-builder-path/SKILL.md); [skills/unblock-challenge/SKILL.md](https://github.com/fercandid10/dio-agent/blob/17387e9377a51e23735fd0e22669e45a7b2b190a/skills/unblock-challenge/SKILL.md)
- Basis: explicit and structural
- Confidence: high
- Caveats: Bounded to the pinned distribution; does not deny capabilities of a separately installed host or a composite deployment.

### Absence scope

- Surfaces inspected: Identity/persona files, learner choice, integrity rules, fallback behavior and update instructions.
- Plausible first-party paths checked: Persona as autonomous policy, learner course choice as parent authority, human instruction edits or repository update as policy closure.
- Why no material first-party path remains: No first-party identity-level escalation to legitimate authority and returned decision controlling future harness operation is supplied.

## Recursion

One mentor persona and a set of skill procedures are supplied. No lower-level autonomous organizational units or higher-level control recursion are instantiated by the repository.

## Variety and escalation

The procedures tell an external host how to distinguish learner needs, use sources and ask the learner when information is unavailable. These are bounded conversation and task-level responses. No distinct algedonic channel or whole-harness escalation mechanism is demonstrated.

## Evidence gaps

Static pinned primary-source review, including the complete file tree and sole executable Python file. No external host/provider execution or separate independent audit was performed. Host behavior and live educational platform availability are not inferred. No repository-level license grant was verified; no source redistribution.
