---
harness_id: switchyard
project_name: Switchyard
repository: https://github.com/mercurial-systems/switchyard
review_ref: 1e7d06481ff3463252387a4178181a97b4dc22fc
reviewed_at: 2026-12-12
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: A
autonomy_s3: P
autonomy_s3_star: A
autonomy_s4: P
autonomy_s5: P
---
# Switchyard

## Review boundary

- System in focus: One installed Switchyard company, including the native roster, durable event store, department queues, packaged Verity session engine and founder-facing desktop controls.
- Purpose and identity: Operate a founder-directed company of agent departments that execute, coordinate and review assigned work.
- Relevant environment: The founder and company inputs, imported documents and workspaces, model services, project repositories and exposed external information.
- Standard-distribution boundary: The Switchyard desktop/CLI plus native engineering and governance adapters, using the bundled engine and configured external providers.
- Credited operating / distribution surfaces: Agent-bound runtime sessions, work queue rules and repository contention gates, assigned review sessions, Founder's Office and roster changes.
- Adjacent first-party surfaces excluded from ownership: The project's development/release machinery, smoke fixtures and Verity/Workbench capabilities not reached by Switchyard's runtime.
- First-party operating / deployment modes considered: Supervised and autonomous department work, queued agent review and rework, founder control, and changes to an existing company's staffing.
- Recursion level: One company. Departments and their workers are its operational units. A department's autonomous decision envelope does not by itself govern the whole company.
- Reviewed revision: 1e7d06481ff3463252387a4178181a97b4dc22fc
- Observation date: 2026-12-12
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The agent-bound harness adapter sends work to distinct Verity sessions and records state in the company event log. Validated events fold into task, blocker, review and authority state. The run pump dispatches and holds work from this state, and the founder-facing assistant offers explicit action cards for company decisions. [switchyard/core/harness.mjs:548-608](https://github.com/mercurial-systems/switchyard/blob/1e7d06481ff3463252387a4178181a97b4dc22fc/switchyard/core/harness.mjs#L548-L608) [switchyard/core/harness.mjs:688-704](https://github.com/mercurial-systems/switchyard/blob/1e7d06481ff3463252387a4178181a97b4dc22fc/switchyard/core/harness.mjs#L688-L704) [switchyard/core/store.mjs:233-264](https://github.com/mercurial-systems/switchyard/blob/1e7d06481ff3463252387a4178181a97b4dc22fc/switchyard/core/store.mjs#L233-L264) [switchyard/core/runtime.mjs:349-369](https://github.com/mercurial-systems/switchyard/blob/1e7d06481ff3463252387a4178181a97b4dc22fc/switchyard/core/runtime.mjs#L349-L369) [switchyard/electron/assistant.cjs:113-141](https://github.com/mercurial-systems/switchyard/blob/1e7d06481ff3463252387a4178181a97b4dc22fc/switchyard/electron/assistant.cjs#L113-L141)

## Operational model

Department roles operate tasks in distinct model sessions, with outcome criteria and concrete artifacts. Scoped agents may plan and hand off work. The native application separately holds output for review and returns correction or approval. The founder governs company-level priorities, staffing and authority.

## S1 — Operations

- State: A
- Function: Produce project deliverables and complete company tasks under a bound role.
- Disturbance / variety regulated: Changing task requirements, domain information and tool/workspace observations.
- Decisive decision or feedback right: Choose actions and submit the concrete task output and evidence.
- Decision owner: The assigned operational agent.
- Supporting / enforcement mechanisms: Agent role binding, task brief, read/write roots, company tools and event logging.
- Closure path: A run receives the task and allowed tools, acts in its workspace and submits a deliverable with direct output links. Submission changes the tracked task to in-review.
- Why this is / is not agent-owned: The assigned model selects operational work within its envelope. Separate review owns acceptance.
- Boundary reachability: The installed Switchyard runtime creates agent-bound sessions through the bundled engine and sends the native task prompt.
- Evidence: [switchyard/core/harness.mjs:548-608](https://github.com/mercurial-systems/switchyard/blob/1e7d06481ff3463252387a4178181a97b4dc22fc/switchyard/core/harness.mjs#L548-L608) [switchyard/core/harness.mjs:688-704](https://github.com/mercurial-systems/switchyard/blob/1e7d06481ff3463252387a4178181a97b4dc22fc/switchyard/core/harness.mjs#L688-L704) [switchyard/core/promptBlocks.mjs:245-268](https://github.com/mercurial-systems/switchyard/blob/1e7d06481ff3463252387a4178181a97b4dc22fc/switchyard/core/promptBlocks.mjs#L245-L268) [switchyard/core/rules.mjs:403-412](https://github.com/mercurial-systems/switchyard/blob/1e7d06481ff3463252387a4178181a97b4dc22fc/switchyard/core/rules.mjs#L403-L412) [switchyard/core/store.mjs:233-241](https://github.com/mercurial-systems/switchyard/blob/1e7d06481ff3463252387a4178181a97b4dc22fc/switchyard/core/store.mjs#L233-L241)
- Basis: structural
- Confidence: high
- Caveats: Execution requires configured model access. No live agent or customer task was run for this assessment.

## S2 — Coordination

- State: A
- Function: Regulate interference between company operational units sharing dependencies and repository working folders.
- Disturbance / variety regulated: A consumer can start before its producer's result, and separate code runs can contend for the same live repository folder.
- Decisive decision or feedback right: Define or adjust the task dependency/handoff, and hold conflicting execution until the relevant commitment clears.
- Decision owner: Authorized agent owners/managers can shape the task relation. The supplied scheduler enforces readiness and repository holds; the founder also has planning rights.
- Supporting / enforcement mechanisms: Scoped planner edits, cycle rejection, dependency status gate and per-repository run reservations.
- Closure path: Owners and managers write dependency and handoff decisions. The folded snapshot changes which work is eligible. A dependent run can start when its prerequisite completes, and same-repository work waits for the current holder.
- Why this is / is not agent-owned: Agents can make the task relationship decisions in the native tool path, while the deterministic runtime executes the inter-unit exclusion and returned status.
- Distinct S1 units: Separate department roles own distinct operational tasks in their own bound sessions.
- Inter-S1 disturbance: Shared repository work can overlap, or one department may start before another has delivered the prerequisite it needs.
- Attenuating coordination relation: An authorized agent can record task dependencies or handoffs; the planner rejects cycles, and the run pump serializes contested repository use and waits on unfinished inputs.
- Feedback into subsequent S1 behaviour: The task plan and queue reasons expose the hold, and folded prerequisite completion releases a waiting run. The new activity sees the current task/ownership state.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The same-folder contention gate rejects a structurally identified conflict and applies its result to future run admission. Dependencies act on actual task completion.
- Boundary reachability: Native Switchyard task commands expose dependency/handoff updates inside agent scope, and the installed Electron pump consumes the validated plan and contention state.
- Evidence: [switchyard/cli/switchyard.mjs:45-56](https://github.com/mercurial-systems/switchyard/blob/1e7d06481ff3463252387a4178181a97b4dc22fc/switchyard/cli/switchyard.mjs#L45-L56) [switchyard/core/rules.mjs:323-355](https://github.com/mercurial-systems/switchyard/blob/1e7d06481ff3463252387a4178181a97b4dc22fc/switchyard/core/rules.mjs#L323-L355) [switchyard/core/rules.mjs:372-384](https://github.com/mercurial-systems/switchyard/blob/1e7d06481ff3463252387a4178181a97b4dc22fc/switchyard/core/rules.mjs#L372-L384) [switchyard/core/store.mjs:208-225](https://github.com/mercurial-systems/switchyard/blob/1e7d06481ff3463252387a4178181a97b4dc22fc/switchyard/core/store.mjs#L208-L225) [switchyard/core/queue.mjs:69-86](https://github.com/mercurial-systems/switchyard/blob/1e7d06481ff3463252387a4178181a97b4dc22fc/switchyard/core/queue.mjs#L69-L86) [switchyard/core/runtime.mjs:368-416](https://github.com/mercurial-systems/switchyard/blob/1e7d06481ff3463252387a4178181a97b4dc22fc/switchyard/core/runtime.mjs#L368-L416) [switchyard/electron/main.cjs:244-266](https://github.com/mercurial-systems/switchyard/blob/1e7d06481ff3463252387a4178181a97b4dc22fc/switchyard/electron/main.cjs#L244-L266)
- Basis: structural
- Confidence: high
- Caveats: The repository relation depends on tasks declaring their repositories. Scheduler limits alone are not the agent-owned part of this grade.

## S3 — Inside-and-now control

- State: P
- Function: Regulate current company-wide commitments, queues and run resources.
- Disturbance / variety regulated: Competing tasks, unresolved blockers, overloaded departments and misaligned runs require current intervention.
- Decisive decision or feedback right: Choose which current work to prioritize, assign, start, stop or resume across the company.
- Decision owner: The founder. Agents can decide bounded department matters where delegated.
- Supporting / enforcement mechanisms: Company current-work brief, dependency plan, founder action cards, queue and live-run controls.
- Closure path: The founder sees the current operational situation and returns a priority, assignment or pause/resume. Founder-attributed events change admission and the pump reads the resulting state. STOP also aborts live sessions.
- Why this is / is not agent-owned: The founder owns the company-wide decision. Department executive runs close narrower delegated corrections and do not replace the company-level owner.
- Whole-system current view: The founder briefing collects decisions, blockers, reviews, work, settings and live/queued counts across departments, and shows the computed work plan.
- Current-control decision scope: Current company task allocation, prioritization and continuing or pausing commitments across departments.
- Boundary reachability: The native founder action handler records approved operations. The master control writes events and invokes the session stop path.
- Evidence: [switchyard/core/assistant.mjs:64-97](https://github.com/mercurial-systems/switchyard/blob/1e7d06481ff3463252387a4178181a97b4dc22fc/switchyard/core/assistant.mjs#L64-L97) [switchyard/core/assistant.mjs:125-135](https://github.com/mercurial-systems/switchyard/blob/1e7d06481ff3463252387a4178181a97b4dc22fc/switchyard/core/assistant.mjs#L125-L135) [switchyard/electron/assistant.cjs:113-141](https://github.com/mercurial-systems/switchyard/blob/1e7d06481ff3463252387a4178181a97b4dc22fc/switchyard/electron/assistant.cjs#L113-L141) [switchyard/electron/main.cjs:200-227](https://github.com/mercurial-systems/switchyard/blob/1e7d06481ff3463252387a4178181a97b4dc22fc/switchyard/electron/main.cjs#L200-L227) [switchyard/electron/main.cjs:244-267](https://github.com/mercurial-systems/switchyard/blob/1e7d06481ff3463252387a4178181a97b4dc22fc/switchyard/electron/main.cjs#L244-L267) [switchyard/core/queue.mjs:281-319](https://github.com/mercurial-systems/switchyard/blob/1e7d06481ff3463252387a4178181a97b4dc22fc/switchyard/core/queue.mjs#L281-L319)
- Basis: structural
- Confidence: high
- Caveats: There is scoped autonomous current control at the department recursion. The evaluated vector is for the whole company.

## S3* — Complementary audit

- State: A
- Function: Check an operational deliverable independently against its success criteria and return a corrective verdict.
- Disturbance / variety regulated: A producer's summary and checks may misstate whether the submitted work meets its task.
- Decisive decision or feedback right: Decide approval, changes required or inability to assess from inspection of the concrete output.
- Decision owner: A different roster agent assigned as reviewer, where the normal queue routes one. The founder may own a separate top-level review.
- Supporting / enforcement mechanisms: Concrete artifact links, distinct review session, default read-only mode and enforced verdict/rework event contract.
- Closure path: Submitter reports a deliverable. The assigned reviewer separately reads task and evidence links. Its verdict closes the task or queues rework with findings.
- Why this is / is not agent-owned: The reviewer model determines the verdict. The event rules enforce who may give it and apply the result.
- Claim being audited: The submitted output satisfies the task's stated outcome and each done criterion.
- Ordinary reporting path: The producer's task progress and submitted deliverable title, summary and claimed checks.
- Complementary access path: The review-specific prompt directs the reviewer to read the task, every linked output and checks, with read access to underlying files or project artifacts.
- Independence boundary: The reviewer is the submitting actor's assigned superior using a distinct agent identity and separately bound session. Review work can retain its own prior context.
- Who acts on findings: The event fold applies the verdict. Changed work is sent back to its owner with the review note and the queue can schedule another attempt.
- Boundary reachability: For agent-held submissions the native queue requests a review run. The default engine path starts a separate read-only reviewer by identity and task.
- Evidence: [switchyard/core/rules.mjs:403-424](https://github.com/mercurial-systems/switchyard/blob/1e7d06481ff3463252387a4178181a97b4dc22fc/switchyard/core/rules.mjs#L403-L424) [switchyard/core/harness.mjs:548-608](https://github.com/mercurial-systems/switchyard/blob/1e7d06481ff3463252387a4178181a97b4dc22fc/switchyard/core/harness.mjs#L548-L608) [switchyard/core/promptBlocks.mjs:180-185](https://github.com/mercurial-systems/switchyard/blob/1e7d06481ff3463252387a4178181a97b4dc22fc/switchyard/core/promptBlocks.mjs#L180-L185) [switchyard/core/store.mjs:233-251](https://github.com/mercurial-systems/switchyard/blob/1e7d06481ff3463252387a4178181a97b4dc22fc/switchyard/core/store.mjs#L233-L251) [switchyard/core/queue.mjs:140-159](https://github.com/mercurial-systems/switchyard/blob/1e7d06481ff3463252387a4178181a97b4dc22fc/switchyard/core/queue.mjs#L140-L159) [switchyard/core/queue.mjs:205-214](https://github.com/mercurial-systems/switchyard/blob/1e7d06481ff3463252387a4178181a97b4dc22fc/switchyard/core/queue.mjs#L205-L214)
- Basis: structural
- Confidence: high
- Caveats: The workflow supports complementary inspection; a run without reachable artifacts does not establish an audit judgment. No independent audit was performed for this Index artifact.

## S4 — Outside-and-then intelligence

- State: P
- Function: Adapt an operating company's future capability when new work from outside its current portfolio is uncovered.
- Disturbance / variety regulated: Imported project documents can describe work that no existing department covers.
- Decisive decision or feedback right: Decide whether to adopt a proposed new department and staffing structure.
- Decision owner: The founder explicitly applies or declines the assistant's proposal.
- Supporting / enforcement mechanisms: Founder imports, an organization-aware briefing and assistant, structured department/hire cards and roster materialization.
- Closure path: The assistant inspects outside inputs and proposes a mission and staffing design. On founder approval the native handler creates a department and role files, adds the roster entries and issues staffing tasks. These units can then enter ordinary task planning and execution.
- Why this is / is not agent-owned: The assistant proposes a prospective capability option. It has no write authority until the founder applies it.
- External distinction: Founder-imported documents describe work outside the current company coverage and are read as evidence, through the assistant's import/drive surface.
- Future / prospective distinction: An uncovered workload leads to a proposal for a continuing department and roles for subsequent work, beyond the next task assignment.
- Adaptation option generated: A new department with a named mission, executive, manager teams and proposed roles, or a specific additional hire.
- Path back into current capability / S3: Founder application writes the live roster and role directories and creates staffing tasks. The refreshed run/scheduling paths resolve the added agents from that roster.
- Boundary reachability: The installed assistant materializes a founder-approved department using the same setup/store used by the desktop and runtime.
- Evidence: [switchyard/core/assistant.mjs:123-137](https://github.com/mercurial-systems/switchyard/blob/1e7d06481ff3463252387a4178181a97b4dc22fc/switchyard/core/assistant.mjs#L123-L137) [switchyard/core/assistant.mjs:248-263](https://github.com/mercurial-systems/switchyard/blob/1e7d06481ff3463252387a4178181a97b4dc22fc/switchyard/core/assistant.mjs#L248-L263) [switchyard/electron/assistant.cjs:113-141](https://github.com/mercurial-systems/switchyard/blob/1e7d06481ff3463252387a4178181a97b4dc22fc/switchyard/electron/assistant.cjs#L113-L141) [switchyard/core/setup.mjs:545-583](https://github.com/mercurial-systems/switchyard/blob/1e7d06481ff3463252387a4178181a97b4dc22fc/switchyard/core/setup.mjs#L545-L583) [switchyard/core/runtime.mjs:349-369](https://github.com/mercurial-systems/switchyard/blob/1e7d06481ff3463252387a4178181a97b4dc22fc/switchyard/core/runtime.mjs#L349-L369)
- Basis: structural
- Confidence: high
- Caveats: This is a supported parent-owned capability return, conditional on actual outside inputs and a founder decision. It does not claim automatic market analysis.

## S5 — Policy and identity

- State: P
- Function: Set and arbitrate the company's ultimate goals and the authority delegated to departments.
- Disturbance / variety regulated: An operating request may require action beyond a department's hard lines, or the company may change its governing objectives and authority.
- Decisive decision or feedback right: Decide company goals, issue binding directives and set which categories are reserved to the founder.
- Decision owner: The founder identified by the company roster.
- Supporting / enforcement mechanisms: Role-bound event validation, founder-only company goals/directives/settings, hard-line escalation, and event-folded governing state.
- Closure path: A reserved decision is routed to the founder. The founder can record the resolution, issue a directive or change the authority rules. Later routing and run envelopes use the folded settings and communicated directives.
- Why this is / is not agent-owned: Department agents can act within delegated authority. They cannot change company goals or its ultimate authority boundary.
- Identity / ultimate-policy issue: What the company is pursuing and which categories of decision remain reserved at company level across its departments.
- Ultimate authority in each claimed mode: The founder, enforced by actor checks on goals, directives and hard-line/authority settings.
- Return-to-operation path: Authority choices are folded into default and department settings used at routing and launch. Directives enter later agent prompt deltas. A decided hard-line item is returned to its task owner by the work chain.
- Boundary reachability: The native founder-facing application issues founder-attributed events while bound agent sessions operate only as their roster identities.
- Evidence: [switchyard/core/rules.mjs:179-198](https://github.com/mercurial-systems/switchyard/blob/1e7d06481ff3463252387a4178181a97b4dc22fc/switchyard/core/rules.mjs#L179-L198) [switchyard/core/rules.mjs:272-287](https://github.com/mercurial-systems/switchyard/blob/1e7d06481ff3463252387a4178181a97b4dc22fc/switchyard/core/rules.mjs#L272-L287) [switchyard/core/rules.mjs:426-442](https://github.com/mercurial-systems/switchyard/blob/1e7d06481ff3463252387a4178181a97b4dc22fc/switchyard/core/rules.mjs#L426-L442) [switchyard/core/rules.mjs:473-476](https://github.com/mercurial-systems/switchyard/blob/1e7d06481ff3463252387a4178181a97b4dc22fc/switchyard/core/rules.mjs#L473-L476) [switchyard/core/rules.mjs:588-599](https://github.com/mercurial-systems/switchyard/blob/1e7d06481ff3463252387a4178181a97b4dc22fc/switchyard/core/rules.mjs#L588-L599) [switchyard/core/store.mjs:341-350](https://github.com/mercurial-systems/switchyard/blob/1e7d06481ff3463252387a4178181a97b4dc22fc/switchyard/core/store.mjs#L341-L350) [switchyard/core/promptBlocks.mjs:145-150](https://github.com/mercurial-systems/switchyard/blob/1e7d06481ff3463252387a4178181a97b4dc22fc/switchyard/core/promptBlocks.mjs#L145-L150) [switchyard/core/queue.mjs:32-47](https://github.com/mercurial-systems/switchyard/blob/1e7d06481ff3463252387a4178181a97b4dc22fc/switchyard/core/queue.mjs#L32-L47) [switchyard/core/queue.mjs:200-214](https://github.com/mercurial-systems/switchyard/blob/1e7d06481ff3463252387a4178181a97b4dc22fc/switchyard/core/queue.mjs#L200-L214)
- Basis: structural
- Confidence: high
- Caveats: This concerns one company deployment and its actor model, not the governance of the software project or third-party providers.

## Distributed OSS parent arrangement

The local founder is the legitimate parent of the company instance. Software maintainers and contributors do not own its operating decisions.

## Self-hosted and non-human modes

An installed company can run delegated autonomous departments or supervised departments. Company-level authority remains with the founder even when departments settle local current decisions.

## Recursion

The company contains departments and assigned work across distinct agent roles. Local executive regulation is narrower than company-level policy and cross-company resource authority.

## Variety and escalation

Agent role specialization, imported documents, provider choices and bounded tools expand viable responses. Explicit decision routing, dependency holds and reviewer feedback return problems to the appropriate actors.

## Evidence gaps

Static source review at the exact revision. External account access, actual company deployments, model quality and an independent reviewer execution were not tested.
