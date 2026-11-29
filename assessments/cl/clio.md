---
harness_id: clio
project_name: CLIO
repository: https://github.com/SyntheticAutonomicMind/CLIO
review_ref: 0ee4bc23bfb730daf2a609e7aaa09dcb9ea6fd88
reviewed_at: 2026-11-29
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: A
autonomy_s3: A(P)
autonomy_s3_star: —
autonomy_s4: P
autonomy_s5: —
---

# CLIO

## Review boundary

- System in focus: One installed CLIO workspace session and the team of local subagents it manages.
- Purpose and identity: Complete software-development tasks in a terminal, optionally across cooperating subagents.
- Relevant environment: Local Perl runtime and repository, operator, and a configured inference provider.
- Standard-distribution boundary: Native interactive and headless paths, tool registry, broker, local child agents, persistent context and operator commands.
- Credited operating / distribution surfaces: Main workflow and tool execution, agent operations, broker-backed agents and the operator profile workflow.
- Adjacent first-party surfaces excluded from ownership: Adjacent CLIO development projects, optional external services, repository CI and development tests.
- First-party operating / deployment modes considered: Ordinary local interactive session with enabled agent tools, supervised subagent operations, and one-shot or persistent children. Sandbox mode restricts the available paths.
- Recursion level: The team at the controlling CLIO session, with child jobs as operational units.
- Reviewed revision: 0ee4bc23bfb730daf2a609e7aaa09dcb9ea6fd88
- Observation date: 2026-11-29
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The Perl orchestrator sends model requests, dispatches typed tools and feeds the results back. Child processes run local workflows through a broker. The broker mediates file and Git contention, status, child questions and provider request pressure. The CLI supplies both model-callable and operator-callable current-control surfaces. Operator profile building analyzes sessions across projects and returns approved preferences to future prompts.

## Operational model

Main and child model sessions select workspace actions and close individual jobs. A parent session can allocate or interrupt child commitments. The broker enforces exclusion for participating write paths and the operator owns supervised intervention and consent.

## S1 — Operations

- State: A
- Function: Perform workspace investigation, changes and verification.
- Disturbance / variety regulated: Task ambiguity, local state and tool success or failure.
- Decisive decision or feedback right: Choose each tool action and subsequent continuation or final response.
- Decision owner: The main or child model session for its assigned work.
- Supporting / enforcement mechanisms: Perl workflow, typed tool registry, history, local state and API transport.
- Closure path: Tool calls execute and their returned observations become the model's subsequent inputs.
- Boundary reachability: The workflow registers stock tools and executes tool rounds in normal session processing.
- Why this is / is not agent-owned: Removing model decisions leaves dispatcher and checks without task-specific action selection.
- Evidence: [lib/CLIO/Core/WorkflowOrchestrator.pm](https://github.com/SyntheticAutonomicMind/CLIO/blob/0ee4bc23bfb730daf2a609e7aaa09dcb9ea6fd88/lib/CLIO/Core/WorkflowOrchestrator.pm#L437-L486), [lib/CLIO/Core/WorkflowOrchestrator.pm](https://github.com/SyntheticAutonomicMind/CLIO/blob/0ee4bc23bfb730daf2a609e7aaa09dcb9ea6fd88/lib/CLIO/Core/WorkflowOrchestrator.pm#L958-L1002), [lib/CLIO/Coordination/SubAgent.pm](https://github.com/SyntheticAutonomicMind/CLIO/blob/0ee4bc23bfb730daf2a609e7aaa09dcb9ea6fd88/lib/CLIO/Coordination/SubAgent.pm#L397-L437)
- Basis: structural
- Confidence: high
- Caveats: A provider and suitable workspace permissions are required.

## S2 — Coordination

- State: A
- Function: Dampen overwrites and concurrent Git mutations by parallel coding units.
- Disturbance / variety regulated: Two child or main/child sessions can modify the same file or concurrently commit in the same checkout.
- Decisive decision or feedback right: Adjust work or timing on a concrete lock denial and release access back to peers after acting.
- Decision owner: The operational agent that receives contention feedback owns its next activity. The broker enforces a deterministic exclusion rule.
- Supporting / enforcement mechanisms: Broker file/Git locks and coordinated mutation tools.
- Closure path: Denied mutations return a conflict observation to the asking model. Release restores a subsequent opportunity for peers.
- Boundary reachability: Subagent spawn initializes the broker and native tools automatically coordinate participating writes.
- Why this is / is not agent-owned: Models still choose where, when and how to pursue their tasks after contention.
- Evidence: [docs/MULTI_AGENT_COORDINATION.md](https://github.com/SyntheticAutonomicMind/CLIO/blob/0ee4bc23bfb730daf2a609e7aaa09dcb9ea6fd88/docs/MULTI_AGENT_COORDINATION.md#L582-L606), [lib/CLIO/Coordination/Broker.pm](https://github.com/SyntheticAutonomicMind/CLIO/blob/0ee4bc23bfb730daf2a609e7aaa09dcb9ea6fd88/lib/CLIO/Coordination/Broker.pm#L441-L496), [lib/CLIO/Tools/FileOperations.pm](https://github.com/SyntheticAutonomicMind/CLIO/blob/0ee4bc23bfb730daf2a609e7aaa09dcb9ea6fd88/lib/CLIO/Tools/FileOperations.pm#L589-L609), [lib/CLIO/Tools/FileOperations.pm](https://github.com/SyntheticAutonomicMind/CLIO/blob/0ee4bc23bfb730daf2a609e7aaa09dcb9ea6fd88/lib/CLIO/Tools/FileOperations.pm#L2255-L2259), [lib/CLIO/Tools/VersionControl.pm](https://github.com/SyntheticAutonomicMind/CLIO/blob/0ee4bc23bfb730daf2a609e7aaa09dcb9ea6fd88/lib/CLIO/Tools/VersionControl.pm#L520-L539)
- Basis: structural
- Confidence: medium
- Caveats: Scope is broker-aware tools with an operative broker. Broker failure degrades that coordination.
- Distinct S1 units: Independent child coding processes and the primary coding session.
- Inter-S1 disturbance: Overlapping writes to a named path and contention for one repository's commit operation.
- Attenuating coordination relation: Mutation requests are mediated through a shared blocker/lock owner relationship.
- Feedback into subsequent S1 behaviour: A failed lock returns an explicit collision error to the agent, which can wait, work elsewhere or coordinate with a peer.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The first-party tool explicitly suppresses a conflicting mutation and informs the affected S1 unit of the contention.

## S3 — Inside-and-now control

- State: A(P)
- Function: Regulate active team commitments in the parent CLIO session.
- Disturbance / variety regulated: Parallel children can block, overrun, fail or need revised guidance.
- Decisive decision or feedback right: Use the roster and inbox to guide, replace, wait for or terminate active agents.
- Decision owner: The primary model in agent-managed mode. The legitimate operator in command-driven mode.
- Supporting / enforcement mechanisms: Broker status and reports, model tool wrappers, UI commands and process manager.
- Closure path: Manager actions change the live roster or deliver new guidance to a persistent child. Later status and inbox returns show the resulting state.
- Boundary reachability: The standard top-level workflow registers agent operations when enabled. The interactive UI independently exposes the same management functions.
- Why this is / is not agent-owned: The session model can choose a discretionary team intervention. In the operator mode that choice is exercised by the user.
- Evidence: [lib/CLIO/Core/WorkflowOrchestrator.pm](https://github.com/SyntheticAutonomicMind/CLIO/blob/0ee4bc23bfb730daf2a609e7aaa09dcb9ea6fd88/lib/CLIO/Core/WorkflowOrchestrator.pm#L489-L520), [lib/CLIO/Tools/SubAgentOperations.pm](https://github.com/SyntheticAutonomicMind/CLIO/blob/0ee4bc23bfb730daf2a609e7aaa09dcb9ea6fd88/lib/CLIO/Tools/SubAgentOperations.pm#L729-L761), [lib/CLIO/Tools/SubAgentOperations.pm](https://github.com/SyntheticAutonomicMind/CLIO/blob/0ee4bc23bfb730daf2a609e7aaa09dcb9ea6fd88/lib/CLIO/Tools/SubAgentOperations.pm#L889-L913), [lib/CLIO/UI/Commands/SubAgent.pm](https://github.com/SyntheticAutonomicMind/CLIO/blob/0ee4bc23bfb730daf2a609e7aaa09dcb9ea6fd88/lib/CLIO/UI/Commands/SubAgent.pm#L453-L547), [docs/MULTI_AGENT_COORDINATION.md](https://github.com/SyntheticAutonomicMind/CLIO/blob/0ee4bc23bfb730daf2a609e7aaa09dcb9ea6fd88/docs/MULTI_AGENT_COORDINATION.md#L304-L340)
- Basis: structural
- Confidence: medium
- Caveats: The claim concerns active team commitments within the current session.
- Whole-system current view: Roster, task, mode, runtime, child inbox, reports and exit events for the team managed by this session.
- Current-control decision scope: Discretionary change or termination of ongoing child commitments and assignment of follow-up work.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Primary CLIO agent | Live team status, a child report or a blockage | The model invokes the management tools, observes changed team status and can allocate follow-up work | [Agent operations](https://github.com/SyntheticAutonomicMind/CLIO/blob/0ee4bc23bfb730daf2a609e7aaa09dcb9ea6fd88/lib/CLIO/Tools/SubAgentOperations.pm#L729-L761) |
| Parent (`P`) | Terminal operator with control of this team | Live operator roster, child status or inbox escalation | The operator issues a team intervention command. The manager changes the child state and displays the result | [Operator commands](https://github.com/SyntheticAutonomicMind/CLIO/blob/0ee4bc23bfb730daf2a609e7aaa09dcb9ea6fd88/lib/CLIO/UI/Commands/SubAgent.pm#L453-L547) |

## S3* — Complementary audit

- State: —
- Function: Independently corroborate operational claims about completed workspace work.
- Disturbance / variety regulated: Child self-reports, truncation and tool-result ambiguity can obscure actual completion.
- Decisive decision or feedback right: The workflow applies an in-loop completion test. The operator or primary agent can read a child's full report.
- Decision owner: The workflow evaluator applies fixed tests and the child produces its report.
- Supporting / enforcement mechanisms: Tool outcomes, finish reason, child logs/reports, repository development checks.
- Closure path: The workflow may retry and the report is visible to its recipient.
- Boundary reachability: The standard session exposes completion checking and child report retrieval.
- Why this is / is not agent-owned: The principal shipped artifacts are outcomes emitted by the working process and local continuation checks.
- Evidence: [lib/CLIO/Core/WorkflowOrchestrator.pm](https://github.com/SyntheticAutonomicMind/CLIO/blob/0ee4bc23bfb730daf2a609e7aaa09dcb9ea6fd88/lib/CLIO/Core/WorkflowOrchestrator.pm#L994-L1026), [lib/CLIO/Core/WorkflowCompletion.pm](https://github.com/SyntheticAutonomicMind/CLIO/blob/0ee4bc23bfb730daf2a609e7aaa09dcb9ea6fd88/lib/CLIO/Core/WorkflowCompletion.pm#L101-L174), [lib/CLIO/Tools/SubAgentOperations.pm](https://github.com/SyntheticAutonomicMind/CLIO/blob/0ee4bc23bfb730daf2a609e7aaa09dcb9ea6fd88/lib/CLIO/Tools/SubAgentOperations.pm#L822-L878), [docs/MULTI_AGENT_COORDINATION.md](https://github.com/SyntheticAutonomicMind/CLIO/blob/0ee4bc23bfb730daf2a609e7aaa09dcb9ea6fd88/docs/MULTI_AGENT_COORDINATION.md#L411-L426)
- Basis: structural
- Confidence: medium
- Caveats: A user can commission independent review as a normal task.

### Absence scope

- Surfaces inspected: Workflow completion checks, direct child report/log access, tool outputs, security feature documentation and development audit tests.
- Plausible first-party paths checked: An independent verifier or dedicated alternate artifact-evaluation path acting on a work claim and returning an audit finding.
- Why no material first-party path remains: Report retrieval exposes the working child's own output. Workflow completion consumes S1 outcomes to decide whether the active turn needs continuation.

## S4 — Outside-and-then intelligence

- State: P
- Function: Adapt future CLIO collaboration to observed operator preferences.
- Disturbance / variety regulated: Working conventions and preferred levels of autonomy differ across projects and over time.
- Decisive decision or feedback right: Review, refine and accept the proposed cross-session collaboration profile.
- Decision owner: The operator accepts or edits the profile. The agent develops the option.
- Supporting / enforcement mechanisms: Session analyzer, built-in profile command and user-profile prompt assembly.
- Closure path: The accepted profile enters future session prompts and changes subsequent collaboration guidance.
- Boundary reachability: The standard /profile build command sends a history-derived proposal for collaborative review. PromptBuilder loads the installed profile.
- Why this is / is not agent-owned: Operator approval is decisive in the supported profile-building workflow.
- Evidence: [lib/CLIO/UI/Commands/Profile.pm](https://github.com/SyntheticAutonomicMind/CLIO/blob/0ee4bc23bfb730daf2a609e7aaa09dcb9ea6fd88/lib/CLIO/UI/Commands/Profile.pm#L174-L202), [lib/CLIO/UI/Commands/Profile.pm](https://github.com/SyntheticAutonomicMind/CLIO/blob/0ee4bc23bfb730daf2a609e7aaa09dcb9ea6fd88/lib/CLIO/UI/Commands/Profile.pm#L278-L296), [lib/CLIO/Core/PromptBuilder.pm](https://github.com/SyntheticAutonomicMind/CLIO/blob/0ee4bc23bfb730daf2a609e7aaa09dcb9ea6fd88/lib/CLIO/Core/PromptBuilder.pm#L701-L733), [docs/FEATURES.md](https://github.com/SyntheticAutonomicMind/CLIO/blob/0ee4bc23bfb730daf2a609e7aaa09dcb9ea6fd88/docs/FEATURES.md#L865-L891)
- Basis: structural
- Confidence: medium
- Caveats: S4 applies to prospective collaboration capability within the same CLIO install.
- External distinction: The operator's working preferences across projects are environmental inputs relative to the CLIO session.
- Future / prospective distinction: Guidance generalizes across future project sessions.
- Adaptation option generated: An inferred collaboration profile that the operator can refine or accept.
- Path back into current capability / S3: The accepted profile is saved into the profile input path and injected into later operating prompts.

## S5 — Policy and identity

- State: —
- Function: Adjudicate ultimate identity and policy of the team organization.
- Disturbance / variety regulated: User guidance, workspace rules and tool permissions constrain the team.
- Decisive decision or feedback right: The operator selects preferences and grants permissions. The runtime assembles and enforces configured rules.
- Decision owner: The user owns direct settings and permission grants.
- Supporting / enforcement mechanisms: Profile injection, role/path configuration, tool registry and sandbox controls.
- Closure path: Later operations use the configured permissions and preferences.
- Boundary reachability: These controls are supplied in the standard distribution and the chosen modes.
- Why this is / is not agent-owned: The shipped controls implement configuration, ongoing supervision and collaboration adaptation.
- Evidence: [lib/CLIO/UI/Commands/Profile.pm](https://github.com/SyntheticAutonomicMind/CLIO/blob/0ee4bc23bfb730daf2a609e7aaa09dcb9ea6fd88/lib/CLIO/UI/Commands/Profile.pm#L236-L252), [lib/CLIO/UI/Commands/Profile.pm](https://github.com/SyntheticAutonomicMind/CLIO/blob/0ee4bc23bfb730daf2a609e7aaa09dcb9ea6fd88/lib/CLIO/UI/Commands/Profile.pm#L284-L296), [lib/CLIO/Core/WorkflowOrchestrator.pm](https://github.com/SyntheticAutonomicMind/CLIO/blob/0ee4bc23bfb730daf2a609e7aaa09dcb9ea6fd88/lib/CLIO/Core/WorkflowOrchestrator.pm#L406-L446), [docs/FEATURES.md](https://github.com/SyntheticAutonomicMind/CLIO/blob/0ee4bc23bfb730daf2a609e7aaa09dcb9ea6fd88/docs/FEATURES.md#L1529-L1539), [docs/FEATURES.md](https://github.com/SyntheticAutonomicMind/CLIO/blob/0ee4bc23bfb730daf2a609e7aaa09dcb9ea6fd88/docs/FEATURES.md#L1580-L1588)
- Basis: structural
- Confidence: medium
- Caveats: OSS product governance is outside the local team.

### Absence scope

- Surfaces inspected: Operator profile workflow, access and roles, sandbox, agent tool filters and shipped team controls.
- Plausible first-party paths checked: An authoritative identity-level disposition that reconciles the team's current demands with prospective policy choices and returns as governing policy.
- Why no material first-party path remains: The observed product supplies role/permission settings and collaboration preferences within a fixed coding-harness purpose.

## Recursion

One session can have persistent or one-shot children and can route work to constituent projects. The child tool registry blocks recursive subagent spawning on the reviewed path.

## Variety and escalation

File-lock denials return to the requesting agent. Child questions, status and completion reports reach the session inbox. The operator can redirect or terminate active work. Workflow truncation can prompt continuation.

## Evidence gaps

Source review of the frozen distribution. No provider, broker or interactive profile build was executed. The assessment does not infer independent audit from security-event logging or repository test suites.
