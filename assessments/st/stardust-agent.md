---
harness_id: stardust-agent
project_name: Stardust Agent
repository: https://github.com/zds-xiaoxin/stardust
review_ref: 91d714dbeea35730162ac6c81b148f831b09f5aa
reviewed_at: 2026-12-04
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: C
autonomy_s3: P
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---

# Stardust Agent

## Review boundary

- System in focus: One Stardust project workbench with its supported agent threads and installed workflow server.
- Purpose and identity: Operate on a project through agent turns and supported multi-stage workflows.
- Relevant environment: Workspace/worktrees, operator, configured provider sessions, source-control service and optional event triggers.
- Standard-distribution boundary: Desktop/web workbench and local/headless server, supported provider adapters and the Labs workflow mode.
- Credited operating / distribution surfaces: Project-scoped agent turns, provider control/streaming, workflow threads and pools, optional review-guide and approved project context.
- Adjacent first-party surfaces excluded from ownership: Repository CI, release governance, slider demos, provider internals and unrelated external integrations do not contribute ownership.
- First-party operating / deployment modes considered: Interactive workbench, linked provider agent turns and Labs workflows. Also inspected review guides, settings-managed memory and updates.
- Recursion level: One project workbench. Configured agent runs are operating units within it. Provider companies and the host's organization are outside.
- Reviewed revision: 91d714dbeea35730162ac6c81b148f831b09f5aa
- Observation date: 2026-12-04
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The workbench maintains provider session and run records, launches native provider-backed turns and observes their activity. The Labs workflow server checkpoints script steps, can launch ordinary agent threads, and resumes durable waits. Agent providers require their own login and retain their internal tool policies. [README.en.md](https://github.com/zds-xiaoxin/stardust/blob/91d714dbeea35730162ac6c81b148f831b09f5aa/README.en.md#L9-L20); [README.en.md](https://github.com/zds-xiaoxin/stardust/blob/91d714dbeea35730162ac6c81b148f831b09f5aa/README.en.md#L174-L190); [docs/user/workflows.md](https://github.com/zds-xiaoxin/stardust/blob/91d714dbeea35730162ac6c81b148f831b09f5aa/docs/user/workflows.md#L1-L16); [apps/server/src/orchestration-v2/ProviderTurnStartService.ts](https://github.com/zds-xiaoxin/stardust/blob/91d714dbeea35730162ac6c81b148f831b09f5aa/apps/server/src/orchestration-v2/ProviderTurnStartService.ts#L2370-L2428); [docs/user/workflows.md](https://github.com/zds-xiaoxin/stardust/blob/91d714dbeea35730162ac6c81b148f831b09f5aa/docs/user/workflows.md#L71-L90)

## Operational model

A linked native agent chooses coding actions inside a task thread. Workflow scripts bind agent tasks and resources. A human supervising a workflow can observe live threads, answer blocking questions and cancel or resume current commitments. [apps/server/src/orchestration-v2/ProviderTurnStartService.ts](https://github.com/zds-xiaoxin/stardust/blob/91d714dbeea35730162ac6c81b148f831b09f5aa/apps/server/src/orchestration-v2/ProviderTurnStartService.ts#L2370-L2428); [docs/user/workflows.md](https://github.com/zds-xiaoxin/stardust/blob/91d714dbeea35730162ac6c81b148f831b09f5aa/docs/user/workflows.md#L71-L90); [apps/server/src/workflows/WorkflowEngine.ts](https://github.com/zds-xiaoxin/stardust/blob/91d714dbeea35730162ac6c81b148f831b09f5aa/apps/server/src/workflows/WorkflowEngine.ts#L1248-L1272)

## S1 — Operations

- State: A
- Function: Carry out project work through a linked agent turn.
- Disturbance / variety regulated: Task ambiguity, workspace state and tool feedback.
- Decisive decision or feedback right: The active agent selects workspace actions and follows evidence through to a task result.
- Decision owner: The provider-backed agent in the workbench's supported task session.
- Supporting / enforcement mechanisms: Provider adapter, launch context, durable turn projection, workflow watch and workspace selection.
- Closure path: The adapter starts the turn and records its results. In workflow mode the step waits for the agent thread's result and resumes the script on that outcome.
- Boundary reachability: Signed-in supported agent CLI connection is the documented normal first-launch configuration. Workflow agent steps run through ordinary workbench threads.
- Why this is / is not agent-owned: Without the agent's decision process the server can schedule and display turns but cannot deliver coding actions.
- Evidence: [README.en.md](https://github.com/zds-xiaoxin/stardust/blob/91d714dbeea35730162ac6c81b148f831b09f5aa/README.en.md#L174-L190); [apps/server/src/orchestration-v2/ProviderTurnStartService.ts](https://github.com/zds-xiaoxin/stardust/blob/91d714dbeea35730162ac6c81b148f831b09f5aa/apps/server/src/orchestration-v2/ProviderTurnStartService.ts#L2370-L2428); [docs/user/workflows.md](https://github.com/zds-xiaoxin/stardust/blob/91d714dbeea35730162ac6c81b148f831b09f5aa/docs/user/workflows.md#L71-L90); [apps/server/src/workflows/WorkflowEngine.ts](https://github.com/zds-xiaoxin/stardust/blob/91d714dbeea35730162ac6c81b148f831b09f5aa/apps/server/src/workflows/WorkflowEngine.ts#L245-L269)
- Basis: structural
- Confidence: medium
- Caveats: Provider login and the supported driver are execution dependencies. No credit is assigned for internal provider metasystem behavior.

## S2 — Coordination

- State: C
- Function: Construct coordination over interference between agent-bearing workflows contending for the same project resource.
- Disturbance / variety regulated: Concurrent independent agent steps may contend for one workspace, builder or other shared exclusive resource.
- Decisive decision or feedback right: Define the resource group, capacity and span of exclusivity among the agents.
- Decision owner: The workflow author composes the scope; the first-party pool admits and wakes the waiting unit under that relation.
- Supporting / enforcement mechanisms: Named shared pools, persisted place requests/grants, FIFO waiting and release hooks.
- Closure path: The composed step waits for a slot. Completion releases the pool and the runtime grants/wakes queued work before its next agent step runs.
- Boundary reachability: The supported Labs runtime exposes within on arbitrary step scopes including agent steps and provides persisted release/wake feedback.
- Why this is / is not agent-owned: Each workflow must designate the common resource correctly. There is no evidenced agent that discovers the conflicting scope and installs the coordination policy on its own.
- Evidence: [docs/user/workflows.md](https://github.com/zds-xiaoxin/stardust/blob/91d714dbeea35730162ac6c81b148f831b09f5aa/docs/user/workflows.md#L71-L90); [apps/server/src/workflows/workflow.ts](https://github.com/zds-xiaoxin/stardust/blob/91d714dbeea35730162ac6c81b148f831b09f5aa/apps/server/src/workflows/workflow.ts#L683-L758); [apps/server/src/workflows/WorkflowEngine.ts](https://github.com/zds-xiaoxin/stardust/blob/91d714dbeea35730162ac6c81b148f831b09f5aa/apps/server/src/workflows/WorkflowEngine.ts#L1248-L1259); [apps/server/src/workflows/WorkflowStore.ts](https://github.com/zds-xiaoxin/stardust/blob/91d714dbeea35730162ac6c81b148f831b09f5aa/apps/server/src/workflows/WorkflowStore.ts#L661-L710)
- Basis: structural
- Confidence: medium
- Caveats: C concerns a resource-scoped multi-run mode. A global throughput cap alone is weaker evidence.
- Distinct S1 units: Separate provider-backed agent runs in separately launched workflow threads.
- Inter-S1 disturbance: Concurrent units attempt to use the same named exclusive workspace/build resource.
- Attenuating coordination relation: Compose their protected actions under the same named pool with a one-slot limit.
- Feedback into subsequent S1 behaviour: Release grants a queued request, wakes the exact workflow step and lets its agent execution proceed only after the interfering scope exits.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The same resource relation mediates intact, independent runs and blocks simultaneous access at the bound step; its returned grant changes when the waiting unit operates.

## S3 — Inside-and-now control

- State: P
- Function: Control current commitments for a running project workflow or agent thread.
- Disturbance / variety regulated: Active work can fail, block on an operator answer or need interruption/reprioritization.
- Decisive decision or feedback right: Choose whether to return a blocking decision, resume a paused run, or cancel the live commitment and its dependent activity.
- Decision owner: Project workbench operator.
- Supporting / enforcement mechanisms: Run and agent-thread projections, question wait, resume/cancel controls, provider interrupt and checkpoint persistence.
- Closure path: The answer releases the matching workflow wait. Cancel stops child runs and turns. The provider interrupt path regulates active execution on this decision.
- Boundary reachability: Workflows shows the current run and its agent threads with question, resume and cancel actions. Thread execution also offers native interrupt.
- Why this is / is not agent-owned: The runtime applies the operator's current control decisions. Pool limits and retries supply deterministic enforcement.
- Evidence: [docs/user/workflows.md](https://github.com/zds-xiaoxin/stardust/blob/91d714dbeea35730162ac6c81b148f831b09f5aa/docs/user/workflows.md#L43-L69); [docs/user/workflows.md](https://github.com/zds-xiaoxin/stardust/blob/91d714dbeea35730162ac6c81b148f831b09f5aa/docs/user/workflows.md#L71-L90); [apps/server/src/orchestration-v2/ProviderTurnControlService.ts](https://github.com/zds-xiaoxin/stardust/blob/91d714dbeea35730162ac6c81b148f831b09f5aa/apps/server/src/orchestration-v2/ProviderTurnControlService.ts#L278-L343); [apps/server/src/workflows/WorkflowEngine.ts](https://github.com/zds-xiaoxin/stardust/blob/91d714dbeea35730162ac6c81b148f831b09f5aa/apps/server/src/workflows/WorkflowEngine.ts#L1248-L1272)
- Basis: structural
- Confidence: medium
- Caveats: Claim is at the governed workbench/project workflow boundary, not a second autonomous management agent.
- Whole-system current view: Run state, current step and watched agent threads, pending input, completion/failure and current workbench session evidence.
- Current-control decision scope: Keep, resume or drop a project run's current commitment and stop its active agent turns/child workflows.

## S3* — Complementary audit

- State: —
- Function: No distinct complementary audit verdict over production-agent claims established.
- Disturbance / variety regulated: A reported result can diverge from the actual changed artifact.
- Decisive decision or feedback right: No supplied corrective audit judgment over operational truth reached from the guide or standard workload.
- Decision owner: No evidenced independent operational auditor.
- Supporting / enforcement mechanisms: Pinned PR checkout and diff guides, operator diff view, hand-authored workflow and artifact access.
- Closure path: A guide returns annotated tradeoffs and reading stops to the operator. It does not evaluate whether producer-reported outcomes are true.
- Boundary reachability: The shipped guide is specific to maintainer orientation. A generic workflow can be authored for other purposes.
- Why this is / is not agent-owned: The guide uses independent access to real files but its decision product is a tour. It assumes defect review exists elsewhere.
- Evidence: [apps/server/src/pullRequest/PullRequestReviewGuideService.ts](https://github.com/zds-xiaoxin/stardust/blob/91d714dbeea35730162ac6c81b148f831b09f5aa/apps/server/src/pullRequest/PullRequestReviewGuideService.ts#L376-L428); [packages/provider-core/src/server/textGenerationPrompts.ts](https://github.com/zds-xiaoxin/stardust/blob/91d714dbeea35730162ac6c81b148f831b09f5aa/packages/provider-core/src/server/textGenerationPrompts.ts#L220-L242); [apps/web/src/components/pullRequest/PullRequestGuideTab.tsx](https://github.com/zds-xiaoxin/stardust/blob/91d714dbeea35730162ac6c81b148f831b09f5aa/apps/web/src/components/pullRequest/PullRequestGuideTab.tsx#L125-L187); [docs/user/workflows.md](https://github.com/zds-xiaoxin/stardust/blob/91d714dbeea35730162ac6c81b148f831b09f5aa/docs/user/workflows.md#L71-L90)
- Basis: structural
- Confidence: medium
- Caveats: A newly composed independent reviewer could change the organization of a different configured project.

### Absence scope

- Surfaces inspected: PR checkout/readback, prompt and guide UI, workflow agent composition and existing thread output.
- Plausible first-party paths checked: Potential independent review guide, existing PR activity and hand-authored verifier workflow.
- Why no material first-party path remains: The guide forbids bug investigation and organizes design calls. Existing reviews are external inputs. Workflow composition does not itself ship a claim-linked independent auditor and corrective return.

## S4 — Outside-and-then intelligence

- State: —
- Function: No supplied prospective intelligence loop selecting future workbench capability.
- Disturbance / variety regulated: Changes in environment, dependencies or future project work.
- Decisive decision or feedback right: No dedicated actor develops and selects prospective adaptation options on external evidence.
- Decision owner: No evidenced S4 decision owner.
- Supporting / enforcement mechanisms: Memory proposals, approved context, workflow versions and release updater.
- Closure path: Approved facts enter subsequent prompts. Version changes are authored locally or supplied as application releases.
- Boundary reachability: The supplied paths manage knowledge or install externally chosen changes.
- Why this is / is not agent-owned: There is no first-party strategic comparison and return of a selected capability option.
- Evidence: [apps/server/src/memory/memory.ts](https://github.com/zds-xiaoxin/stardust/blob/91d714dbeea35730162ac6c81b148f831b09f5aa/apps/server/src/memory/memory.ts#L23-L91); [apps/server/src/mcp/toolkits/project/tools.ts](https://github.com/zds-xiaoxin/stardust/blob/91d714dbeea35730162ac6c81b148f831b09f5aa/apps/server/src/mcp/toolkits/project/tools.ts#L197-L215); [apps/server/src/orchestration-v2/ProviderTurnStartService.ts](https://github.com/zds-xiaoxin/stardust/blob/91d714dbeea35730162ac6c81b148f831b09f5aa/apps/server/src/orchestration-v2/ProviderTurnStartService.ts#L2370-L2428); [docs/user/workflows.md](https://github.com/zds-xiaoxin/stardust/blob/91d714dbeea35730162ac6c81b148f831b09f5aa/docs/user/workflows.md#L11-L41); [README.en.md](https://github.com/zds-xiaoxin/stardust/blob/91d714dbeea35730162ac6c81b148f831b09f5aa/README.en.md#L154-L162)
- Basis: structural
- Confidence: medium
- Caveats: The memory proposal can inform future turns but its scope is a durable fact, without a corresponding capability selection contract.

### Absence scope

- Surfaces inspected: Memory proposal/approval and prompt injection, workflow versioning, provider control and application updater.
- Plausible first-party paths checked: Past run feedback and memories, human-authored workflow changes and externally released versions.
- Why no material first-party path remains: Those paths provide context, load a version or maintain compatibility. No evidenced owner converts a specific external/future distinction into a chosen adaptation of the current workbench's capability.

## S5 — Policy and identity

- State: —
- Function: No supplied closure for an ultimate policy or identity dispute.
- Disturbance / variety regulated: Tension about durable purpose or acceptable mission boundary.
- Decisive decision or feedback right: No reported runtime identity problem routes to legitimate authority and returns as an authoritative decision.
- Decision owner: No evidenced S5 owner in scope.
- Supporting / enforcement mechanisms: Operator's mode switches, workflow questions, permissions and durable memory review.
- Closure path: User selections return to individual workflows or context. They carry local authority over that work rather than a workbench identity adjudication.
- Boundary reachability: The ordinary modes ship action permissions and questions; no identity-decision contract was found.
- Why this is / is not agent-owned: Removing the operator leaves no policy setter, but the reviewed setting path is not a decision loop over identity.
- Evidence: [README.en.md](https://github.com/zds-xiaoxin/stardust/blob/91d714dbeea35730162ac6c81b148f831b09f5aa/README.en.md#L94-L106); [docs/user/workflows.md](https://github.com/zds-xiaoxin/stardust/blob/91d714dbeea35730162ac6c81b148f831b09f5aa/docs/user/workflows.md#L60-L81); [apps/server/src/memory/memory.ts](https://github.com/zds-xiaoxin/stardust/blob/91d714dbeea35730162ac6c81b148f831b09f5aa/apps/server/src/memory/memory.ts#L23-L91); [apps/server/src/mcp/toolkits/project/tools.ts](https://github.com/zds-xiaoxin/stardust/blob/91d714dbeea35730162ac6c81b148f831b09f5aa/apps/server/src/mcp/toolkits/project/tools.ts#L197-L215)
- Basis: structural
- Confidence: medium
- Caveats: Maintainers govern releases and project purpose outside this application workbench.

### Absence scope

- Surfaces inspected: Workflow input and question return, mode controls, managed settings and memory review.
- Plausible first-party paths checked: Human answer to a blocking workflow question, global access control, and acceptance/rejection of a durable fact.
- Why no material first-party path remains: These return local commitments, enforce a constraint or provide context, with no supplied ultimate-policy case, adjudication and binding return across project operation.

## Recursion

Project threads run as operating units, including ordinary agent threads used by workflows. Cross-workflow pool scope is credited only where the workflows share the declared resources of this workbench.

## Variety and escalation

A paused workflow or pending question is visible to the operator. The operator's response can release the specific wait, resume that commitment, or terminate agent turns and descendants.

## Evidence gaps

Static source review at the frozen revision. No live agent, web server, or workflow execution. The coordination grade describes the source-supported named pool composition, not an observed configured installation.
