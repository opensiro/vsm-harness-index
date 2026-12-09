---
harness_id: plexus
project_name: Plexus
repository: https://github.com/wuliRothschild/Plexus
review_ref: eb77c0b07dfcb4933481932c1837d8eb6a8c48fb
reviewed_at: 2026-12-09
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: A
autonomy_s3: A(P)
autonomy_s3_star: C
autonomy_s4: —
autonomy_s5: —
---
# Plexus

## Review boundary

- System in focus: Native-agent orchestration control plane with its shipped workflow, Kanban and Teamwork skills and runtime adapters.
- Purpose and identity: Deliver collaborative engineering work through native model-driven actors and durable coordination.
- Relevant environment: Configured external agent harnesses/model providers, repositories, operator and local daemon.
- Standard-distribution boundary: Core daemon, workflow engine, MCP/CLI, adapters, first-party bundled orchestration skills and their supported use.
- Credited operating / distribution surfaces: Native session spawn/send/return, board coordinator skill, stage-gate management, explicit workflow audit construction.
- Adjacent first-party surfaces excluded from ownership: Upstream native harness internals, development-only tests, application maintenance.
- First-party operating / deployment modes considered: Configured native harness workflow actors, MCP-enabled coordinator/Teamwork, operator approval gates; dynamically authored workflows.
- Recursion level: One board sprint or engineering team/workflow with distinct task agents; no claim over organizational governance of the software vendor.
- Reviewed revision: eb77c0b07dfcb4933481932c1837d8eb6a8c48fb
- Observation date: 2026-12-09
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Plexus drives actual native harness sessions rather than reimplementing their tool loops. Workflow driver resolves adapters, spawns/resumes actors, sends turns and receives results. Kanban persists cards, dependencies, leases and messages; Teamwork stores stages, gates, roster and delegation links. Workspace manager isolates and lands branches. Bundled skills instruct an MCP-enabled host model how to operate the board, author workflows and govern team delivery. [README.md](https://github.com/wuliRothschild/Plexus/blob/eb77c0b07dfcb4933481932c1837d8eb6a8c48fb/README.md); [packages/core/src/modes/workflow/driver.ts](https://github.com/wuliRothschild/Plexus/blob/eb77c0b07dfcb4933481932c1837d8eb6a8c48fb/packages/core/src/modes/workflow/driver.ts); [packages/core/src/modes/kanban/kanban-service.ts](https://github.com/wuliRothschild/Plexus/blob/eb77c0b07dfcb4933481932c1837d8eb6a8c48fb/packages/core/src/modes/kanban/kanban-service.ts); [packages/core/src/modes/teamwork/teamwork-service.ts](https://github.com/wuliRothschild/Plexus/blob/eb77c0b07dfcb4933481932c1837d8eb6a8c48fb/packages/core/src/modes/teamwork/teamwork-service.ts); [packages/skills/skills/plexus-kanban-swarm/SKILL.md](https://github.com/wuliRothschild/Plexus/blob/eb77c0b07dfcb4933481932c1837d8eb6a8c48fb/packages/skills/skills/plexus-kanban-swarm/SKILL.md); [packages/skills/skills/plexus-teamwork/SKILL.md](https://github.com/wuliRothschild/Plexus/blob/eb77c0b07dfcb4933481932c1837d8eb6a8c48fb/packages/skills/skills/plexus-teamwork/SKILL.md).

## Operational model

Model-backed actors execute delegated tasks through configured native harnesses. A coordinator using shipped skills chooses cards, dependencies, isolation and review transitions. Teamwork provides current-run delegation and stage rework controls. Audit-specific workflow construction is shipped, but actual independent reviewer composition is not mandatory or automatically deployed for every run.

## S1 — Operations

- State: A
- Function: Execute requested engineering/research tasks through native model-backed sessions.
- Disturbance / variety regulated: Task requirements, actual workspace/tool outcomes and provider responses.
- Decisive decision or feedback right: Choose operational actions and revise work based on native feedback.
- Decision owner: Configured native model-backed actor instantiated by Plexus.
- Supporting / enforcement mechanisms: Workflow driver, runtime adapters, native session/prompt context, journal and worker-pull bridge.
- Closure path: Driver spawns/resumes actor, sends turn, receives structured/native result; results settle workflow or delegated job.
- Boundary reachability: Supported configured ACP/app-server or host-pull execution; providers and harnesses must be configured.
- Why this is / is not agent-owned: Model owns work choice; Plexus owns session construction and return, not external native internals.
- Evidence: [README.md](https://github.com/wuliRothschild/Plexus/blob/eb77c0b07dfcb4933481932c1837d8eb6a8c48fb/README.md); [packages/core/src/modes/workflow/driver.ts](https://github.com/wuliRothschild/Plexus/blob/eb77c0b07dfcb4933481932c1837d8eb6a8c48fb/packages/core/src/modes/workflow/driver.ts); [packages/core/src/runtime/host-pull-driver.ts](https://github.com/wuliRothschild/Plexus/blob/eb77c0b07dfcb4933481932c1837d8eb6a8c48fb/packages/core/src/runtime/host-pull-driver.ts)
- Basis: structural
- Confidence: high
- Caveats: No live external provider or native harness test; default config requires setup.

## S2 — Coordination

- State: A
- Function: Regulate collisions and dependencies among workers on a shared sprint.
- Disturbance / variety regulated: Multiple operational workers can contend for the same card or make incompatible repository edits.
- Decisive decision or feedback right: Coordinator model chooses dependency ordering, isolation and reassign/reclaim actions; atomic lease denies competing claims.
- Decision owner: MCP host model following bundled Kanban coordinator skill; enforcement by daemon.
- Supporting / enforcement mechanisms: Card leases, WIP/dependency gates, isolated worktree modes, mention/wait and landing conflict errors.
- Closure path: Coordinator inspects board, creates dependency-ordered isolated cards, dispatches workers, receives updates, reclaims expired claims to Ready and revises dispatch.
- Boundary reachability: Supported MCP/CLI coordinator workflow explicitly prescribed by shipped skill.
- Why this is / is not agent-owned: Conflict-specific coordination choices remain model-selected; SQLite atomic admission and worktree manager enforce constraints.
- Evidence: [packages/skills/skills/plexus-kanban-swarm/SKILL.md](https://github.com/wuliRothschild/Plexus/blob/eb77c0b07dfcb4933481932c1837d8eb6a8c48fb/packages/skills/skills/plexus-kanban-swarm/SKILL.md); [packages/core/src/modes/kanban/kanban-service.ts](https://github.com/wuliRothschild/Plexus/blob/eb77c0b07dfcb4933481932c1837d8eb6a8c48fb/packages/core/src/modes/kanban/kanban-service.ts); [packages/mcp/src/tool-routes.ts](https://github.com/wuliRothschild/Plexus/blob/eb77c0b07dfcb4933481932c1837d8eb6a8c48fb/packages/mcp/src/tool-routes.ts); [packages/core/src/workspace/workspace-manager.ts](https://github.com/wuliRothschild/Plexus/blob/eb77c0b07dfcb4933481932c1837d8eb6a8c48fb/packages/core/src/workspace/workspace-manager.ts)
- Basis: structural
- Confidence: high
- Caveats: No live demonstration; merge conflict abort itself does not autonomously resolve semantic conflicts.

- Distinct S1 units: Independently executing native workers assigned sprint cards.
- Inter-S1 disturbance: Competing claims for one card and concurrent file edits/dependent work.
- Attenuating coordination relation: Explicit coordinator-selected dependency ordering and isolation, exclusive lease with holder/expiry feedback, reclaim and dispatch.
- Feedback into subsequent S1 behaviour: Failed claims identify holder/expiry; expired leases return card to Ready, coordinator can dispatch another worker or adjust dependent work through mentions and moves.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The lease specifically denies duplicate competing work and the skill explicitly assigns isolation to prevent concurrent edit collisions; coordinator acts on lease/review state.

## S3 — Inside-and-now control

- State: A(P)
- Function: Regulate the whole current sprint/team commitments and delivery progression.
- Disturbance / variety regulated: Blocked cards, WIP pressure, incomplete stages, failed verification and changed current delivery needs.
- Decisive decision or feedback right: Coordinator/lead chooses dispatch, reclaim, review and stage advancement or rework; parent responds to explicit gate with approval, reject or loop-back.
- Decision owner: Native host coordinator using first-party skills; user/lead as parent for designated approval interaction.
- Supporting / enforcement mechanisms: Board snapshots, acceptance criteria, WIP limits, linked delegations, Teamwork stage and gate state, InteractionStore.
- Closure path: Model reads board/run, selects action, reclaims/redirects or advances/loops back; resolved human gate writes decision and can reset stages.
- Boundary reachability: Bundled Kanban and Teamwork skills with MCP routes; explicit gate approval mode.
- Why this is / is not agent-owned: Model supplies discretionary current-run management; daemon enforces constraints, parent mode supplies distinct stage decision.
- Evidence: [packages/skills/skills/plexus-kanban-swarm/SKILL.md](https://github.com/wuliRothschild/Plexus/blob/eb77c0b07dfcb4933481932c1837d8eb6a8c48fb/packages/skills/skills/plexus-kanban-swarm/SKILL.md); [packages/skills/skills/plexus-teamwork/SKILL.md](https://github.com/wuliRothschild/Plexus/blob/eb77c0b07dfcb4933481932c1837d8eb6a8c48fb/packages/skills/skills/plexus-teamwork/SKILL.md); [packages/core/src/modes/kanban/kanban-service.ts](https://github.com/wuliRothschild/Plexus/blob/eb77c0b07dfcb4933481932c1837d8eb6a8c48fb/packages/core/src/modes/kanban/kanban-service.ts); [packages/core/src/modes/teamwork/teamwork-service.ts](https://github.com/wuliRothschild/Plexus/blob/eb77c0b07dfcb4933481932c1837d8eb6a8c48fb/packages/core/src/modes/teamwork/teamwork-service.ts); [packages/mcp/src/tool-routes.ts](https://github.com/wuliRothschild/Plexus/blob/eb77c0b07dfcb4933481932c1837d8eb6a8c48fb/packages/mcp/src/tool-routes.ts)
- Basis: structural
- Confidence: high
- Caveats: Bounded to sprint/team current delivery, not all daemon resources; gate service does not guarantee independent verifier authority.

- Whole-system current view: Board cards, dependencies, leases and status; Teamwork current stage, gates, roster and linked workflow/board IDs.
- Current-control decision scope: Dispatch/reclaim workers, delegate substreams, gate or redirect whole current delivery pipeline.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Host coordinator/lead model | Current board/run state and worker or verification result | Create/dispatch/reclaim cards, advance or loop back team run | [packages/skills/skills/plexus-kanban-swarm/SKILL.md](https://github.com/wuliRothschild/Plexus/blob/eb77c0b07dfcb4933481932c1837d8eb6a8c48fb/packages/skills/skills/plexus-kanban-swarm/SKILL.md); [packages/skills/skills/plexus-teamwork/SKILL.md](https://github.com/wuliRothschild/Plexus/blob/eb77c0b07dfcb4933481932c1837d8eb6a8c48fb/packages/skills/skills/plexus-teamwork/SKILL.md); [packages/core/src/modes/kanban/kanban-service.ts](https://github.com/wuliRothschild/Plexus/blob/eb77c0b07dfcb4933481932c1837d8eb6a8c48fb/packages/core/src/modes/kanban/kanban-service.ts); [packages/core/src/modes/teamwork/teamwork-service.ts](https://github.com/wuliRothschild/Plexus/blob/eb77c0b07dfcb4933481932c1837d8eb6a8c48fb/packages/core/src/modes/teamwork/teamwork-service.ts) |
| Parent (`P`) | Human/authorized lead responding in gate interaction | Explicit stage gate request | Approval records passing gate; reject blocks; loop-back records failed gate and returns pipeline to earlier stage | [packages/skills/skills/plexus-teamwork/SKILL.md](https://github.com/wuliRothschild/Plexus/blob/eb77c0b07dfcb4933481932c1837d8eb6a8c48fb/packages/skills/skills/plexus-teamwork/SKILL.md); [packages/core/src/modes/teamwork/teamwork-service.ts](https://github.com/wuliRothschild/Plexus/blob/eb77c0b07dfcb4933481932c1837d8eb6a8c48fb/packages/core/src/modes/teamwork/teamwork-service.ts) |

## S3* — Complementary audit

- State: C
- Function: Construct complementary inspection of claimed work rather than relying on author reports.
- Disturbance / variety regulated: False self-check claims, missed regressions and unverified criteria.
- Decisive decision or feedback right: Separate verifier chooses counterexamples and reports judgment; composed workflow uses this to return corrective work and validates actual test exit.
- Decision owner: Constructor supplied; actual workflow author must instantiate reviewer and its authority/context.
- Supporting / enforcement mechanisms: Teamwork independent verification stage, role/gate/rework routes; dynamic workflow fresh-reviewer and adversarial-verifier pattern with direct file reads and world.run.
- Closure path: Example separate verifier inspects implementation, creates tests and returns counterexamples to implementer; reruns real tests and reports verified or not; team gate can loop back.
- Boundary reachability: Bundled first-party skills/examples intentionally guide deployment of audit-specific workflows.
- Why this is / is not agent-owned: Audit construction is function-specific, not automatic independent auditing of every team run; gate storage accepts supplied evidence.
- Evidence: [packages/skills/skills/plexus-dynamic-workflow/SKILL.md](https://github.com/wuliRothschild/Plexus/blob/eb77c0b07dfcb4933481932c1837d8eb6a8c48fb/packages/skills/skills/plexus-dynamic-workflow/SKILL.md); [packages/skills/skills/plexus-dynamic-workflow/examples.md](https://github.com/wuliRothschild/Plexus/blob/eb77c0b07dfcb4933481932c1837d8eb6a8c48fb/packages/skills/skills/plexus-dynamic-workflow/examples.md); [packages/skills/skills/plexus-teamwork/SKILL.md](https://github.com/wuliRothschild/Plexus/blob/eb77c0b07dfcb4933481932c1837d8eb6a8c48fb/packages/skills/skills/plexus-teamwork/SKILL.md); [packages/core/src/modes/teamwork/teamwork-service.ts](https://github.com/wuliRothschild/Plexus/blob/eb77c0b07dfcb4933481932c1837d8eb6a8c48fb/packages/core/src/modes/teamwork/teamwork-service.ts)
- Basis: explicit
- Confidence: high
- Caveats: Example is a shipped construction recipe, not an automatically running default verifier. Role names/gates alone do not ensure identity or isolation.

- Claim being audited: Author's completion/self-check and implementation property claim.
- Ordinary reporting path: Implementer reports changed files, self-check and notes to coordinator.
- Complementary access path: Distinct verifier context reads actual implementation, writes independent property tests and returns counterexamples; world.run executes tests directly.
- Independence boundary: Separate agent session and opposed roles are constructed by workflow author; no universally enforced audit actor/permissions in Teamwork gate API.
- Who acts on findings: Workflow sends counterexamples back to implementer and reruns verification; Teamwork supports stage loop_back for rejected gates.

## S4 — Outside-and-then intelligence

- State: —
- Function: No established prospective harness-capability adaptation governance.
- Disturbance / variety regulated: Current provider availability, workflow failure or changing task execution preferences.
- Decisive decision or feedback right: No distinct externally prospective capability proposal and return decision.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Model catalog, model switching, live workflow amend/resume, skill resources.
- Closure path: Switch rolls back active turn and restarts; amend/resume repairs current workflow.
- Why this is / is not agent-owned: Runtime selection and current-run changes are not a prospective external adaptation loop.
- Evidence: [README.md](https://github.com/wuliRothschild/Plexus/blob/eb77c0b07dfcb4933481932c1837d8eb6a8c48fb/README.md); [packages/core/src/runtime/model-switch-service.ts](https://github.com/wuliRothschild/Plexus/blob/eb77c0b07dfcb4933481932c1837d8eb6a8c48fb/packages/core/src/runtime/model-switch-service.ts); [packages/core/src/modes/workflow/driver.ts](https://github.com/wuliRothschild/Plexus/blob/eb77c0b07dfcb4933481932c1837d8eb6a8c48fb/packages/core/src/modes/workflow/driver.ts); [packages/skills/skills/plexus-dynamic-workflow/SKILL.md](https://github.com/wuliRothschild/Plexus/blob/eb77c0b07dfcb4933481932c1837d8eb6a8c48fb/packages/skills/skills/plexus-dynamic-workflow/SKILL.md)
- Basis: structural
- Confidence: medium
- Caveats: New workflows can be authored for future use; no evidenced external-prospective organizational decision loop.

### Absence scope

- Surfaces inspected: Model discovery and switch service, workflow amend/resume, bundled workflow authoring skill and runtime driver.
- Plausible first-party paths checked: Switching model/runtime, saving or amending workflows, current task research.
- Why no material first-party path remains: These support configured capability and present workflow construction/repair; no first-party prospective environmental assessment with capability-governance decision and return.

## S5 — Policy and identity

- State: —
- Function: No distinct ultimate-purpose/identity policy adjudication established.
- Disturbance / variety regulated: Host permissions, board guardrails and stage approval decisions.
- Decisive decision or feedback right: No demonstrated ultimate-policy issue resolution and returned policy path.
- Decision owner: Operator/configuration supplies constraints; stage actors decide current delivery.
- Supporting / enforcement mechanisms: Permission policy, read-only coordinator option, gate approval and stage schema.
- Closure path: Policies constrain calls; gates advance or redirect current work.
- Why this is / is not agent-owned: Ordinary permissions and current delivery approval do not establish S5.
- Evidence: [README.md](https://github.com/wuliRothschild/Plexus/blob/eb77c0b07dfcb4933481932c1837d8eb6a8c48fb/README.md); [packages/skills/skills/plexus-kanban-swarm/SKILL.md](https://github.com/wuliRothschild/Plexus/blob/eb77c0b07dfcb4933481932c1837d8eb6a8c48fb/packages/skills/skills/plexus-kanban-swarm/SKILL.md); [packages/skills/skills/plexus-teamwork/SKILL.md](https://github.com/wuliRothschild/Plexus/blob/eb77c0b07dfcb4933481932c1837d8eb6a8c48fb/packages/skills/skills/plexus-teamwork/SKILL.md); [packages/core/src/modes/teamwork/teamwork-service.ts](https://github.com/wuliRothschild/Plexus/blob/eb77c0b07dfcb4933481932c1837d8eb6a8c48fb/packages/core/src/modes/teamwork/teamwork-service.ts); [packages/mcp/src/tool-routes.ts](https://github.com/wuliRothschild/Plexus/blob/eb77c0b07dfcb4933481932c1837d8eb6a8c48fb/packages/mcp/src/tool-routes.ts)
- Basis: structural
- Confidence: high
- Caveats: No claim about governance of external native harnesses.

### Absence scope

- Surfaces inspected: Configuration/settings, coordinator guardrails, Teamwork role/gate and interaction routes.
- Plausible first-party paths checked: Host permission changes, stage human approval, team role configuration.
- Why no material first-party path remains: All evidenced decisions are supplied operational constraints or current-delivery control; no separate identity-level issue adjudication and return.

## Recursion

Teamwork delegates substreams to workflow/Kanban; distinct native sessions can be composed into a team. Positive claims concern the selected sprint or team, not every possible custom workflow.

## Variety and escalation

Lease conflict and expiry, WIP/dependency limits, native worktree isolation, structured result repair and stage gates attenuate operational disturbances. Explicit approval requests return parent decisions to the active stage; failed audit construction can send counterexamples to an implementer.

## Evidence gaps

Static pinned-source inspection only. No live native provider, daemon integration or independent replication performed. Native harness internals are excluded. The independent verification pattern requires workflow composition; gate recording alone does not establish an autonomous independent audit.
