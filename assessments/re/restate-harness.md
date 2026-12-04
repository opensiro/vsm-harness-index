---
harness_id: restate-harness
project_name: Restate Harness
repository: https://github.com/restatedev/harness
review_ref: 08706de553d4f84131df4d8d1559de739aa6e592
reviewed_at: 2026-12-04
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: C
autonomy_s3: A(P)
autonomy_s3_star: C
autonomy_s4: —
autonomy_s5: —
---

# Restate Harness

## Review boundary

- System in focus: The published TypeScript harness conducting one durable root agent run and its owned child operations in a Restate handler. Assess supplied application composition paths at that recursion.
- Purpose and identity: Support long-lived model-guided application tasks that can continue through durable tool calls, restarts and external signals.
- Relevant environment: Embedding application, Restate coroutine/handler infrastructure, model provider, application tools and run operator or client.
- Standard-distribution boundary: The published @restatedev/harness library, including the native run, tool, conversation, child, handoff and guardrail APIs. The runnable repository lessons show concrete first-party constructions using those APIs.
- Credited operating / distribution surfaces: Installed native model/tool loop, fork and handoff primitives, background operation controls and durable signals. The runnable lessons are evidence for explicit composition of scoped coordination, evaluation and operator modes.
- Adjacent first-party surfaces excluded from ownership: Provider actors, Restate server infrastructure as a source of discretionary ownership, independent reference applications outside the pinned repository, benchmark/replay test drivers, development agents and release CI.
- First-party operating / deployment modes considered: Direct handler run, keyed conversations, background tools and child/fork runs, model-selected handoff, composed reviewed output, and a supervised session with shared control handlers.
- Recursion level: A root invocation and its child operations. Customer applications and the Restate service ecosystem are higher or adjacent boundaries.
- Reviewed revision: 08706de553d4f84131df4d8d1559de739aa6e592
- Observation date: 2026-12-04
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The TypeScript package embeds an agent in a durable Restate handler. The run builds model requests from current messages and tools, executes selected calls, folds results into the history and persists the accepted result or failure. A keyed conversation exposes running history to other handlers. Subagents and forks have scoped lifecycle and results. The runtime can enforce approvals, journaled waits, interruption and guardrails. The example app serves multiple explicitly composed services. See [packages/core/src/agent-run.ts](https://github.com/restatedev/harness/blob/08706de553d4f84131df4d8d1559de739aa6e592/packages/core/src/agent-run.ts#L570-L655), [packages/core/src/conversation.ts](https://github.com/restatedev/harness/blob/08706de553d4f84131df4d8d1559de739aa6e592/packages/core/src/conversation.ts#L138-L175), [packages/examples/src/app.ts](https://github.com/restatedev/harness/blob/08706de553d4f84131df4d8d1559de739aa6e592/packages/examples/src/app.ts#L1-L8).

## Operational model

The embedding application supplies task objectives, capabilities and policies. A model controls the normal tool/action loop and can select a handoff or cancel a pending operation when configured with the relevant tools. Restate realizes durable ordering, execution and control delivery. The session parent can observe current progress and steer or interrupt live work through the example control handlers.

## S1 — Operations

- State: A
- Function: Complete a commissioned task or side task through a durable model/tool/observed-result loop.
- Disturbance / variety regulated: Variable task inputs, service responses, tool output and interrupted execution.
- Decisive decision or feedback right: Select actions and respond to evidence from tool calls before yielding a final answer.
- Decision owner: The model actor inside the active agent definition.
- Supporting / enforcement mechanisms: Durable tool scheduling, journaled provider actions, limits, conversation state and typed results.
- Closure path: The model request includes tools and current history. The runtime executes the chosen batch, integrates foreground/background results and returns the accepted output.
- Boundary reachability: The package supplies the loop directly, including for agent definitions configured by an embedding developer. The normal tutorial invokes agent.run from an ordinary handler.
- Why this is / is not agent-owned: The application sets supported capabilities and starts the run. The model chooses the use of those capabilities and responses to resulting observations.
- Evidence: [README.md](https://github.com/restatedev/harness/blob/08706de553d4f84131df4d8d1559de739aa6e592/README.md#L83-L115), [packages/core/src/agent-run.ts](https://github.com/restatedev/harness/blob/08706de553d4f84131df4d8d1559de739aa6e592/packages/core/src/agent-run.ts#L570-L606), [packages/core/src/agent-run.ts](https://github.com/restatedev/harness/blob/08706de553d4f84131df4d8d1559de739aa6e592/packages/core/src/agent-run.ts#L617-L654), [packages/core/src/agent-run.ts](https://github.com/restatedev/harness/blob/08706de553d4f84131df4d8d1559de739aa6e592/packages/core/src/agent-run.ts#L926-L956).
- Basis: Pinned package entry and runtime control flow.
- Confidence: High.
- Caveats: No live provider or server execution was performed.

## S2 — Coordination

- State: C
- Function: Coordinate redundant S1 branches competing to satisfy the same result commitment in the supplied racing construction.
- Disturbance / variety regulated: Two candidates pursue the same answer concurrently. Publishing both or allowing a losing candidate to keep using resources after a valid answer would undermine the single-result contract.
- Decisive decision or feedback right: Define the eligible completion criterion, choose a single successful result and signal losing work to stop.
- Decision owner: The embedding application author selects the shipped recipe and acceptance policy. In the recipe, fixed orchestration executes the choice.
- Supporting / enforcement mechanisms: Named candidate tasks, success-sensitive durable race, interruption and join. Version-checked conversations and fork-local histories separately bound state overlap.
- Closure path: Both agent branches start. An incomplete result fails its branch. The first valid success releases the output and triggers interruption and joining of remaining branches.
- Boundary reachability: The repository ships and registers the specific RacingAgents service as a runnable example using the same installed agent loop. An application must opt into the cross-unit policy.
- Why this is / is not agent-owned: Candidate models decide their own local work. No agent chooses or revises the first-success coordination policy in the provided construction.
- Distinct S1 units: Separate quick and thorough candidate agent runs with their own model requests and local step bounds.
- Inter-S1 disturbance: Redundant branches compete to satisfy one acceptance slot and can continue spending after that slot is filled.
- Attenuating coordination relation: A valid completion from either branch disables further competing work and the recipe accepts only the completed winner.
- Feedback into subsequent S1 behaviour: The winning branch's completed result causes the losing model or tool work to be interrupted and joined.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The declared recipe resolves a concrete shared-result conflict and terminates redundant sibling work. General RPC, fork and concurrency primitives receive no independent credit.
- Evidence: [packages/examples/src/lessons/07_racing_agents.ts](https://github.com/restatedev/harness/blob/08706de553d4f84131df4d8d1559de739aa6e592/packages/examples/src/lessons/07_racing_agents.ts#L20-L74), [packages/examples/src/lessons/services.ts](https://github.com/restatedev/harness/blob/08706de553d4f84131df4d8d1559de739aa6e592/packages/examples/src/lessons/services.ts#L20-L44), [packages/core/src/agent-run.ts](https://github.com/restatedev/harness/blob/08706de553d4f84131df4d8d1559de739aa6e592/packages/core/src/agent-run.ts#L883-L923), [packages/core/src/conversation.ts](https://github.com/restatedev/harness/blob/08706de553d4f84131df4d8d1559de739aa6e592/packages/core/src/conversation.ts#L147-L167).
- Basis: Executable first-party concurrent construction and preserved lifecycle semantics.
- Confidence: Moderate.
- Caveats: S2 credit is limited to the racing pattern. The installed package alone does not grant an agent discretion over coordination of arbitrary shared artifacts.

## S3 — Inside-and-now control

- State: A(P)
- Function: Regulate the root run's current commitments and capability allocation when work becomes unnecessary or the active agent must change.
- Disturbance / variety regulated: Pending work that no longer serves the objective, an unsuitable active tool set and new parent direction during a live run.
- Decisive decision or feedback right: End selected pending commitments or transfer the whole run to a configured specialist. In a separate mode, steer or stop the active run using its live state.
- Decision owner: Active model with configured handoff/cancellation tools in the base mode. Authorized application operator in the supervised mode.
- Supporting / enforcement mechanisms: Whole-run history, pending operation IDs, output events, active catalog replacement, shared session status and durable control signals.
- Closure path: The model receives pending operation feedback and can cancel the selected work; a selected handoff replaces the active agent and tool catalog while preserving run state. Parent steering updates the next planning step; interruption stops the owned tree and saves the stopped result.
- Boundary reachability: Handoff and cancellation are exported first-party tools callable from the model loop. The shipped support-session handler wires current status/history and the operator's shared controls directly to the run.
- Why this is / is not agent-owned: The model selects changes to the root run's active resources and commitments within the application policy. The separately configured human control path uses whole-run state and can directly change execution.
- Whole-system current view: Current run conversation and pending events are available at the root; the session parent has the active invocation, pending approval and full ongoing conversation history.
- Current-control decision scope: Cancel background commitments, replace the active model/tool actor, or steer or interrupt the current root and owned tasks.
- Evidence: [packages/core/src/builtins.ts](https://github.com/restatedev/harness/blob/08706de553d4f84131df4d8d1559de739aa6e592/packages/core/src/builtins.ts#L53-L66), [packages/core/src/tool.ts](https://github.com/restatedev/harness/blob/08706de553d4f84131df4d8d1559de739aa6e592/packages/core/src/tool.ts#L194-L207), [packages/core/src/agent-run.ts](https://github.com/restatedev/harness/blob/08706de553d4f84131df4d8d1559de739aa6e592/packages/core/src/agent-run.ts#L617-L654), [packages/core/src/agent-run.ts](https://github.com/restatedev/harness/blob/08706de553d4f84131df4d8d1559de739aa6e592/packages/core/src/agent-run.ts#L817-L837), [packages/examples/src/lessons/09_support_session.ts](https://github.com/restatedev/harness/blob/08706de553d4f84131df4d8d1559de739aa6e592/packages/examples/src/lessons/09_support_session.ts#L58-L112), [packages/examples/src/lessons/09_support_session.ts](https://github.com/restatedev/harness/blob/08706de553d4f84131df4d8d1559de739aa6e592/packages/examples/src/lessons/09_support_session.ts#L129-L151).
- Basis: Native model tools and concrete current-run parent integration.
- Confidence: Moderate.
- Caveats: State is scoped to the invocation, not the deployment fleet. Receipt of parent steering does not undo external effects already committed.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Active model | Pending operation or revised need for a specialist | Choose cancellation or handoff. Current operation or run capabilities change and subsequent model turns see the result | [packages/core/src/agent-run.ts](https://github.com/restatedev/harness/blob/08706de553d4f84131df4d8d1559de739aa6e592/packages/core/src/agent-run.ts#L617-L654) |
| Parent (`P`) | Application session operator | Observe active invocation, approval state and live history | Send steering or interrupt through the shared handler; next model turn or whole owned task set changes | [packages/examples/src/lessons/09_support_session.ts](https://github.com/restatedev/harness/blob/08706de553d4f84131df4d8d1559de739aa6e592/packages/examples/src/lessons/09_support_session.ts#L58-L151) |

## S3* — Complementary audit

- State: C
- Function: Independently inspect the writer's exact code artifact against the original task and return a corrective decision before accepting it.
- Disturbance / variety regulated: A producing model may complete its run while returning code that does not satisfy requirements or edge cases.
- Decisive decision or feedback right: Examine the artifact and original requirement, emit typed accept/revise judgment, and route feedback to the writer.
- Decision owner: A separate evaluator model in the supplied application construction. The host chooses whether and how to bind it to a production agent.
- Supporting / enforcement mechanisms: Typed evaluator output, distinct run names, bounded regenerate loop and optional root output review callback.
- Closure path: The example passes the exact code and task to an independent run. Its approval accepts the artifact; feedback is given to the next writer attempt. A bounded stop reports an unresolved draft.
- Boundary reachability: The repository supplies an audit-specific executable writer/evaluator service and a peer-review RPC variant. Use of these paths for an installed agent requires application composition.
- Why this is / is not agent-owned: The evaluator in the lesson can judge independently of the writer. The package does not assign that actor to installed runs without a host-defined review configuration.
- Claim being audited: Generated code satisfies the original task and handles relevant edge cases.
- Ordinary reporting path: The writer's completed status and typed generated-code output.
- Complementary access path: A separately invoked evaluator sees the actual candidate code and original requirement, not just a status or writer summary.
- Independence boundary: Evaluator has its own instructions and run, and the writer does not choose the typed evaluation result. Evidence is bounded to static code review.
- Who acts on findings: The embedding correction loop returns structured evaluator feedback to a new writer attempt or accepts the candidate.
- Evidence: [packages/examples/src/lessons/05_evaluator_optimizer.ts](https://github.com/restatedev/harness/blob/08706de553d4f84131df4d8d1559de739aa6e592/packages/examples/src/lessons/05_evaluator_optimizer.ts#L20-L74), [packages/examples/src/lessons/15_peer_review_rpc.ts](https://github.com/restatedev/harness/blob/08706de553d4f84131df4d8d1559de739aa6e592/packages/examples/src/lessons/15_peer_review_rpc.ts#L60-L100), [packages/core/src/agent-run.ts](https://github.com/restatedev/harness/blob/08706de553d4f84131df4d8d1559de739aa6e592/packages/core/src/agent-run.ts#L704-L733), [packages/core/src/agent-run.ts](https://github.com/restatedev/harness/blob/08706de553d4f84131df4d8d1559de739aa6e592/packages/core/src/agent-run.ts#L799-L814).
- Basis: Auditor-specific first-party construction and direct artifact feedback.
- Confidence: Moderate.
- Caveats: No unconfigured autonomous auditor is inferred. The example reviewer does not execute tests and can exhaust its repair budget.

## S4 — Outside-and-then intelligence

- State: —
- Function: Prospectively change the harness's future capabilities based on external or environmental evidence.
- Disturbance / variety regulated: Changes in the operating environment, provider quality or demands over future task runs.
- Decisive decision or feedback right: No material shipped prospective selection and adoption path was established.
- Decision owner: No qualifying actor at the declared boundary.
- Supporting / enforcement mechanisms: Skills, developer-provided model configuration, compaction, replay tests and current-candidate correction.
- Closure path: None shown for prospective adaptation of durable harness capability.
- Why this is / is not agent-owned: Runtime discovery and compaction serve the current task. The supplied reviewer loop corrects the candidate output. No path selects and activates future capabilities from environmental evidence.
- Evidence: [packages/core/src/skills.ts](https://github.com/restatedev/harness/blob/08706de553d4f84131df4d8d1559de739aa6e592/packages/core/src/skills.ts#L19-L68), [packages/examples/src/lessons/05_evaluator_optimizer.ts](https://github.com/restatedev/harness/blob/08706de553d4f84131df4d8d1559de739aa6e592/packages/examples/src/lessons/05_evaluator_optimizer.ts#L55-L75), [README.md](https://github.com/restatedev/harness/blob/08706de553d4f84131df4d8d1559de739aa6e592/README.md#L183-L197).
- Basis: Pinned review of packaged skills, tool and model selection, review and example surfaces.
- Confidence: Moderate.
- Caveats: Host applications can build their own adaptation loop.

### Absence scope

- Surfaces inspected: Core skill and tool catalog, context handling, review loops, model/provider configuration, package tutorials and replay tests.
- Plausible first-party paths checked: Skill and model choices as durable adaptation, reviewer feedback as future learning, and replay tests as operational feedback.
- Why no material first-party path remains: Skill discovery and review are current work mechanisms. Developer edits and development tests do not supply a shipped environment-to-option-to-capability adoption path.

## S5 — Policy and identity

- State: —
- Function: Resolve identity or ultimate-policy ambiguity for the durable root run and its harness boundary.
- Disturbance / variety regulated: Potential conflicts over enduring purpose or who sets ultimate policy.
- Decisive decision or feedback right: No first-party path for resolving such a conflict was shown.
- Decision owner: No qualifying closure shown. The embedding application defines existing policies.
- Supporting / enforcement mechanisms: Root and active-agent guardrails, developer-defined instructions, controlled handoff and human approval signals.
- Closure path: The root rules continue to govern actual execution. No identity/policy adjudication and return loop was established.
- Why this is / is not agent-owned: The model can change the active operational specialist subject to the same root policy. The approval service can govern a pending action. Neither decides ultimate policy at this boundary.
- Evidence: [packages/core/src/agent-run.ts](https://github.com/restatedev/harness/blob/08706de553d4f84131df4d8d1559de739aa6e592/packages/core/src/agent-run.ts#L570-L595), [packages/core/src/agent-run.ts](https://github.com/restatedev/harness/blob/08706de553d4f84131df4d8d1559de739aa6e592/packages/core/src/agent-run.ts#L646-L654), [packages/examples/src/lessons/06_human_approval.ts](https://github.com/restatedev/harness/blob/08706de553d4f84131df4d8d1559de739aa6e592/packages/examples/src/lessons/06_human_approval.ts#L35-L80), [CONTEXT.md](https://github.com/restatedev/harness/blob/08706de553d4f84131df4d8d1559de739aa6e592/CONTEXT.md#L3-L16).
- Basis: Pinned policy application, approval and handoff code.
- Confidence: High.
- Caveats: Different host applications can introduce their own owner-governance paths.

### Absence scope

- Surfaces inspected: Agent config, root/active guardrails, human approval and live control handlers, handoffs and adjacent developer governance.
- Plausible first-party paths checked: Specialist handoff as identity change, policy hooks as authority and local human approval as parent closure.
- Why no material first-party path remains: The observed controls apply extant root instructions, switch operational roles or grant individual actions. No shipped path settles and carries forward an authoritative change in purpose or ultimate policy.

## Recursion

A root agent can start a fresh subagent or a fork with a separate history view and bounded budget. Fork replies return as tool results and the parent retains oversight of owned work.

## Variety and escalation

Tool and model feedback, retries and compaction support operational variety. Human approval and durable controls handle specific escalations. Root interruption propagates to owned units and returns a stopped result.

## Evidence gaps

Source-first inspection of an immutable revision. No live provider or Restate execution and no independent secondary semantic assessment. Application-specific security, audit policy and outer service governance were not attributed to the package.
