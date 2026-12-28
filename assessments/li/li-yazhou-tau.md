---
harness_id: li-yazhou-tau
project_name: Tau
repository: https://github.com/li-yazhou/tau
review_ref: 1d427cd7064275ed19666f7fecde55a7d87d2454
reviewed_at: 2026-12-12
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: —
autonomy_s3: P
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---
# Tau

## Review boundary

- System in focus: Tau's CLI, core agent and first-party session WebUI/control plane for one local repository workspace.
- Purpose and identity: Interactive tool-using coding and research with selectable models and recoverable sessions.
- Relevant environment: The operator, project workspace, installed skills and MCP tools, configured model profiles and providers.
- Standard-distribution boundary: The Tau CLI and buildable WebUI over its native session server. The first-party ACP surface is a separate access route to operation.
- Credited operating / distribution surfaces: Agent turn loop, read-only exploration tool, WebUI session inventory, session event streams and operator intervention.
- Adjacent first-party surfaces excluded from ownership: The development evaluation matrix, replay tests, roadmap, and external clients or MCP servers without a native closure path.
- First-party operating / deployment modes considered: Local interactive coding and plan mode, hosted session control in the same workspace, and streamed/headless use.
- Recursion level: One Tau deployment and its operational sessions. The broader project organization remains outside.
- Reviewed revision: 1d427cd7064275ed19666f7fecde55a7d87d2454
- Observation date: 2026-12-12
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Tau separates provider I/O, turn execution, tool and approval integration, and the CLI/HTTP surfaces. The session server uses a native factory to build TauAgent for each session. The WebUI polls an inventory and subscribes to active session state. [packages/cli/src/surfaces/server.ts:1336-1376](https://github.com/li-yazhou/tau/blob/1d427cd7064275ed19666f7fecde55a7d87d2454/packages/cli/src/surfaces/server.ts#L1336-L1376) [packages/cli/src/surfaces/server.ts:1414-1478](https://github.com/li-yazhou/tau/blob/1d427cd7064275ed19666f7fecde55a7d87d2454/packages/cli/src/surfaces/server.ts#L1414-L1478) [packages/agent/src/session-manager.ts:354-406](https://github.com/li-yazhou/tau/blob/1d427cd7064275ed19666f7fecde55a7d87d2454/packages/agent/src/session-manager.ts#L354-L406) [packages/web/src/App.tsx:126-169](https://github.com/li-yazhou/tau/blob/1d427cd7064275ed19666f7fecde55a7d87d2454/packages/web/src/App.tsx#L126-L169)

## Operational model

A submitted session is an operational cell whose agent chooses actions and consumes the results. It can start a subordinate exploration loop for a narrow read-only task. The local operator can redirect or stop active sessions through the session control plane.

## S1 — Operations

- State: A
- Function: Complete coding or investigation tasks through model-selected workspace and information actions.
- Disturbance / variety regulated: Changing workspace contents, tool errors, task instructions and provider responses.
- Decisive decision or feedback right: Select the next permitted tool and decide when to return.
- Decision owner: The TauAgent session's configured model.
- Supporting / enforcement mechanisms: Typed tool registry, plan/code mode, path checks, tool policy, approvals and session persistence.
- Closure path: The core streams a model turn, executes tools selected by the model, persists results and feeds them into subsequent reasoning.
- Why this is / is not agent-owned: The model owns task-level choices. Operator approval limits the permitted effects of individual actions.
- Boundary reachability: The first-party server factory and local CLI route normal requests into the same TauAgent turn implementation.
- Evidence: [packages/cli/src/surfaces/server.ts:1414-1478](https://github.com/li-yazhou/tau/blob/1d427cd7064275ed19666f7fecde55a7d87d2454/packages/cli/src/surfaces/server.ts#L1414-L1478) [packages/core/src/core/agent-loop.ts:481-522](https://github.com/li-yazhou/tau/blob/1d427cd7064275ed19666f7fecde55a7d87d2454/packages/core/src/core/agent-loop.ts#L481-L522) [packages/core/src/core/agent-loop.ts:591-638](https://github.com/li-yazhou/tau/blob/1d427cd7064275ed19666f7fecde55a7d87d2454/packages/core/src/core/agent-loop.ts#L591-L638) [packages/core/src/core/agent-loop.ts:872-934](https://github.com/li-yazhou/tau/blob/1d427cd7064275ed19666f7fecde55a7d87d2454/packages/core/src/core/agent-loop.ts#L872-L934)
- Basis: structural
- Confidence: high
- Caveats: The cited source establishes control flow with configured providers. It does not measure live task quality.

## S2 — Coordination

- State: —
- Function: Attenuate interference between independently operating Tau sessions or subunits.
- Disturbance / variety regulated: Multiple sessions may act on a shared workspace. The child exploration uses the parent's task scope.
- Decisive decision or feedback right: Assign a conflict rule to affected sessions and carry its result into their later work.
- Decision owner: No shipped inter-session decision relation established.
- Supporting / enforcement mechanisms: Separate session lifecycles, local turn queues and a read-only child tool.
- Closure path: The child returns one result into the invoking session. Sessions track their own active runs and control queues.
- Why this is / is not agent-owned: Model-selected exploration is ordinary task delegation. Its read-only boundary limits one child's effects without coordinating distinct sessions.
- Evidence: [packages/agent/src/tools/subagent.ts:43-88](https://github.com/li-yazhou/tau/blob/1d427cd7064275ed19666f7fecde55a7d87d2454/packages/agent/src/tools/subagent.ts#L43-L88) [packages/agent/src/tools/subagent.ts:134-170](https://github.com/li-yazhou/tau/blob/1d427cd7064275ed19666f7fecde55a7d87d2454/packages/agent/src/tools/subagent.ts#L134-L170) [packages/agent/src/session-manager.ts:354-406](https://github.com/li-yazhou/tau/blob/1d427cd7064275ed19666f7fecde55a7d87d2454/packages/agent/src/session-manager.ts#L354-L406) [packages/cli/src/surfaces/server.ts:727-745](https://github.com/li-yazhou/tau/blob/1d427cd7064275ed19666f7fecde55a7d87d2454/packages/cli/src/surfaces/server.ts#L727-L745) [packages/core/src/core/agent-loop.ts:686-752](https://github.com/li-yazhou/tau/blob/1d427cd7064275ed19666f7fecde55a7d87d2454/packages/core/src/core/agent-loop.ts#L686-L752)
- Basis: structural
- Confidence: high
- Caveats: A user can supply coordination as an external actor by working across sessions.

### Absence scope

- Surfaces inspected: Session factory and active-run guard, turn queue, concurrent tool dispatch and child tool.
- Plausible first-party paths checked: Shared-workspace session interactions, parent/child tool limits, same-turn batching and separate stream delivery.
- Why no material first-party path remains: The first-party paths serialize or isolate within a session. They supply no feedback between separate sessions for shared-workspace conflicts.

## S3 — Inside-and-now control

- State: P
- Function: Supervise and adjust the current work of a Tau deployment's running sessions.
- Disturbance / variety regulated: A running task may be stuck, waiting for a decision, or misaligned with the operator's current commitment.
- Decisive decision or feedback right: Review the sessions collectively and choose which commitment to halt or redirect.
- Decision owner: The local deployment operator using the session control plane.
- Supporting / enforcement mechanisms: Session inventory and running/pending status, per-session snapshots, steering queues and abort delivery.
- Closure path: The operator views current sessions, selects a session and redirects its active tool loop or aborts the commitment. The runtime skips pending tools or returns the abort outcome.
- Why this is / is not agent-owned: The operator decides what intervention to make. Runtime queues and cancellation execute that choice.
- Whole-system current view: The native session list returns loaded/running and pending-approval status at the deployment boundary. The WebUI refreshes this list and opens the selected session's current snapshot.
- Current-control decision scope: Choose which in-flight commitments to stop or redirect and review the return on the same session stream.
- Boundary reachability: Scoped to the installed first-party session server/WebUI mode. Steering and abort reach the running TauAgent and affect its active execution.
- Evidence: [packages/agent/src/session-manager.ts:285-313](https://github.com/li-yazhou/tau/blob/1d427cd7064275ed19666f7fecde55a7d87d2454/packages/agent/src/session-manager.ts#L285-L313) [packages/cli/src/surfaces/server.ts:1065-1072](https://github.com/li-yazhou/tau/blob/1d427cd7064275ed19666f7fecde55a7d87d2454/packages/cli/src/surfaces/server.ts#L1065-L1072) [packages/web/src/App.tsx:126-169](https://github.com/li-yazhou/tau/blob/1d427cd7064275ed19666f7fecde55a7d87d2454/packages/web/src/App.tsx#L126-L169) [packages/web/src/App.tsx:307-322](https://github.com/li-yazhou/tau/blob/1d427cd7064275ed19666f7fecde55a7d87d2454/packages/web/src/App.tsx#L307-L322) [packages/cli/src/surfaces/server.ts:671-680](https://github.com/li-yazhou/tau/blob/1d427cd7064275ed19666f7fecde55a7d87d2454/packages/cli/src/surfaces/server.ts#L671-L680) [packages/cli/src/surfaces/server.ts:796-827](https://github.com/li-yazhou/tau/blob/1d427cd7064275ed19666f7fecde55a7d87d2454/packages/cli/src/surfaces/server.ts#L796-L827) [packages/core/src/core/agent-loop.ts:712-729](https://github.com/li-yazhou/tau/blob/1d427cd7064275ed19666f7fecde55a7d87d2454/packages/core/src/core/agent-loop.ts#L712-L729) [packages/core/src/core/agent-loop.ts:906-930](https://github.com/li-yazhou/tau/blob/1d427cd7064275ed19666f7fecde55a7d87d2454/packages/core/src/core/agent-loop.ts#L906-L930)
- Basis: structural
- Confidence: high
- Caveats: The loop credits the human's deployment-level intervention, not fallback budgets or individual tool approvals by themselves.

## S3* — Complementary audit

- State: —
- Function: Challenge operational reports through independently acquired observations.
- Disturbance / variety regulated: A session could report task completion or a workspace claim inaccurately.
- Decisive decision or feedback right: Form an independently grounded current-work audit verdict and return it to control.
- Decision owner: No dedicated audit judgment authority established.
- Supporting / enforcement mechanisms: Session traces/replay, separately instantiated read-only exploration and development evaluation.
- Closure path: Exploration returns a task-selected summary to the invoking model. Trace/replay reproduce the recorded session.
- Why this is / is not agent-owned: An independent context can acquire files, but the shipped exploration role has no specific audit mandate or required findings return to a current controller.
- Evidence: [packages/agent/src/tools/subagent.ts:43-98](https://github.com/li-yazhou/tau/blob/1d427cd7064275ed19666f7fecde55a7d87d2454/packages/agent/src/tools/subagent.ts#L43-L98) [packages/agent/src/tools/subagent.ts:134-170](https://github.com/li-yazhou/tau/blob/1d427cd7064275ed19666f7fecde55a7d87d2454/packages/agent/src/tools/subagent.ts#L134-L170) [packages/core/src/observability/replay.ts:9-82](https://github.com/li-yazhou/tau/blob/1d427cd7064275ed19666f7fecde55a7d87d2454/packages/core/src/observability/replay.ts#L9-L82) [packages/core/src/observability/replay.ts:175-200](https://github.com/li-yazhou/tau/blob/1d427cd7064275ed19666f7fecde55a7d87d2454/packages/core/src/observability/replay.ts#L175-L200) [packages/evals/src/runner.ts:60-129](https://github.com/li-yazhou/tau/blob/1d427cd7064275ed19666f7fecde55a7d87d2454/packages/evals/src/runner.ts#L60-L129)
- Basis: structural
- Confidence: high
- Caveats: An operator can request a particular read-only investigation. The cited tool does not automatically constitute complementary audit.

### Absence scope

- Surfaces inspected: Read-only explorer, JSONL replay and evaluation runner.
- Plausible first-party paths checked: Separate workspace observation, completed-run evidence and corrective verdict routing.
- Why no material first-party path remains: The explorer investigates the task given by S1. Runtime replay is based on ordinary entries. The evaluation runner uses a separate evaluation workspace and does not regulate a live operating deployment.

## S4 — Outside-and-then intelligence

- State: —
- Function: Use external/prospective evidence to develop a durable capability adaptation.
- Disturbance / variety regulated: Future task or provider performance may make the present configuration inadequate.
- Decisive decision or feedback right: Judge competing capability options using forward-looking evidence and decide a return into operations.
- Decision owner: No shipped S4 owner established.
- Supporting / enforcement mechanisms: Manual model switching, project notes, context compaction and a development eval matrix.
- Closure path: The model setter updates the next turn. Stored notes reappear in context. The eval runner reports evaluations without selecting capabilities in an operating deployment.
- Why this is / is not agent-owned: These are runtime choices and memory mechanisms without a supplied external-sensing, option judgment and adoption loop.
- Evidence: [packages/core/src/core/agent-loop.ts:277-311](https://github.com/li-yazhou/tau/blob/1d427cd7064275ed19666f7fecde55a7d87d2454/packages/core/src/core/agent-loop.ts#L277-L311) [packages/cli/src/surfaces/server.ts:593-630](https://github.com/li-yazhou/tau/blob/1d427cd7064275ed19666f7fecde55a7d87d2454/packages/cli/src/surfaces/server.ts#L593-L630) [packages/core/src/session/memory.ts:85-141](https://github.com/li-yazhou/tau/blob/1d427cd7064275ed19666f7fecde55a7d87d2454/packages/core/src/session/memory.ts#L85-L141) [packages/evals/src/runner.ts:246-300](https://github.com/li-yazhou/tau/blob/1d427cd7064275ed19666f7fecde55a7d87d2454/packages/evals/src/runner.ts#L246-L300)
- Basis: structural
- Confidence: high
- Caveats: The development evaluation suite can inform a person outside the credited runtime. The manual model setting is operational.

### Absence scope

- Surfaces inspected: Runtime model switch, memory loading and eval case/matrix entry points.
- Plausible first-party paths checked: Evidence-led model adoption, cross-session learning and runtime integration of evaluation findings.
- Why no material first-party path remains: The shipped choices alter configuration, but no first-party operational route binds prospective evidence and its judgment to adoption.

## S5 — Policy and identity

- State: —
- Function: Determine and return the deployment's ultimate mandate when identity or policy is in question.
- Disturbance / variety regulated: Project instructions, user requests and operational permission boundaries can differ.
- Decisive decision or feedback right: Resolve an ultimate-purpose or policy question and apply the authoritative returned decision.
- Decision owner: No runtime identity or ultimate-policy decision path established.
- Supporting / enforcement mechanisms: Static instruction discovery, built-in policies, plan/code mode and scoped session grants.
- Closure path: Preconfigured policy and mode constrain runtime execution. Grant decisions affect tool access within this policy.
- Why this is / is not agent-owned: The agent proposes work. The local operator's session permissions and configuration are not an identity decision mechanism.
- Evidence: [packages/core/src/session/memory.ts:125-187](https://github.com/li-yazhou/tau/blob/1d427cd7064275ed19666f7fecde55a7d87d2454/packages/core/src/session/memory.ts#L125-L187) [packages/core/src/core/agent-loop.ts:191-201](https://github.com/li-yazhou/tau/blob/1d427cd7064275ed19666f7fecde55a7d87d2454/packages/core/src/core/agent-loop.ts#L191-L201) [packages/core/src/core/agent-loop.ts:807-852](https://github.com/li-yazhou/tau/blob/1d427cd7064275ed19666f7fecde55a7d87d2454/packages/core/src/core/agent-loop.ts#L807-L852) [packages/cli/src/surfaces/server.ts:575-590](https://github.com/li-yazhou/tau/blob/1d427cd7064275ed19666f7fecde55a7d87d2454/packages/cli/src/surfaces/server.ts#L575-L590) [packages/cli/src/surfaces/server.ts:1109-1124](https://github.com/li-yazhou/tau/blob/1d427cd7064275ed19666f7fecde55a7d87d2454/packages/cli/src/surfaces/server.ts#L1109-L1124)
- Basis: structural
- Confidence: high
- Caveats: The judgment is bounded to the supplied runtime modes and deployment recursion.

### Absence scope

- Surfaces inspected: Instruction assembly, execution-mode gating, approval and grant routes.
- Plausible first-party paths checked: Conflicting policies, mode switching, settings and operator return into runtime.
- Why no material first-party path remains: These paths implement pre-existing permission rules or adjust a session within them. No first-party route resolves an identity or ultimate-policy matter.

## Distributed OSS parent arrangement

The operator's current-control authority is local to the deployment. Open-source maintainership is outside the runtime boundary.

## Self-hosted and non-human modes

The HTTP session server exposes the operator's current-control loop. Headless tool execution can run within configured policy without granting a separate whole-deployment agent control mode.

## Recursion

Each session owns a task loop. The parent of the deployment can inspect and intervene across running sessions.

## Variety and escalation

Provider choice, workspace tools, project memory and the read-only explorer expand operational variety. Mode and approvals constrain action. Steering returns current interventions to active sessions.

## Evidence gaps

Static source review at the pinned revision. No live model or separate independent audit was run.
