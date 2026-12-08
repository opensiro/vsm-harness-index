---
harness_id: brood
project_name: Brood
repository: https://github.com/dextermiguel/brood
review_ref: 80bf262a625b252d7caeccc188e9af73909fa758
reviewed_at: 2026-12-08
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: A
autonomy_s3: A(P)
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---

# Brood

## Review boundary

- System in focus: Brood's locally operated project-scoped multi-agent harness.
- Purpose and identity: Persistent model-driven coding lanes that cooperate on a project.
- Relevant environment: Project checkout, external model providers, tools, operator, repository and optional network services.
- Standard-distribution boundary: First-party Elixir daemon, native prompts, agent templates, terminal/web clients, and local workspace services.
- Credited operating / distribution surfaces: Native agent worker and conversation, REPL, named lanes, orchestrator mode, child worktrees, roster and operator control.
- Adjacent first-party surfaces excluded from ownership: Upstream maintainers, external model internals, remote project organizations and external custom tools.
- First-party operating / deployment modes considered: Local orchestrator and workers; operator directly managing project lanes.
- Recursion level: One project swarm, including its operational lanes; not the whole daemon across unrelated projects.
- Reviewed revision: 80bf262a625b252d7caeccc188e9af73909fa758
- Observation date: 2026-12-08
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The OTP worker starts a lane-specific REPL and Conversation under a local supervisor ([server/lib/brood/server/agent_worker.ex 79-125](https://github.com/dextermiguel/brood/blob/80bf262a625b252d7caeccc188e9af73909fa758/server/lib/brood/server/agent_worker.ex#L79-L125)). Conversation routes inference with the lane's provider, model, skill index, SOUL and orchestrator flag ([server/lib/brood/server/conversation.ex 1510-1545](https://github.com/dextermiguel/brood/blob/80bf262a625b252d7caeccc188e9af73909fa758/server/lib/brood/server/conversation.ex#L1510-L1545)). Agent registry starts independent named workers, materializes templates, optionally establishes isolated work roots, and enqueues assignments ([server/lib/brood/server/agents.ex 881-958](https://github.com/dextermiguel/brood/blob/80bf262a625b252d7caeccc188e9af73909fa758/server/lib/brood/server/agents.ex#L881-L958)). Child settlement relays the final message to the parent ([server/lib/brood/server/agents.ex 1294-1327](https://github.com/dextermiguel/brood/blob/80bf262a625b252d7caeccc188e9af73909fa758/server/lib/brood/server/agents.ex#L1294-L1327)). The standard orchestrator prompt routes tasks across researcher and implementer lanes; the swarm prompt makes reuse and disjoint scope explicit ([server/priv/prompts/orchestrator.md](https://github.com/dextermiguel/brood/blob/80bf262a625b252d7caeccc188e9af73909fa758/server/priv/prompts/orchestrator.md); [server/priv/prompts/swarm.md](https://github.com/dextermiguel/brood/blob/80bf262a625b252d7caeccc188e9af73909fa758/server/priv/prompts/swarm.md)). Operators can list the project roster and send messages to selected conversations using the native dispatch interface ([server/lib/brood/server/dispatch.ex 58-91](https://github.com/dextermiguel/brood/blob/80bf262a625b252d7caeccc188e9af73909fa758/server/lib/brood/server/dispatch.ex#L58-L91); [server/lib/brood/server/dispatch.ex 588-609](https://github.com/dextermiguel/brood/blob/80bf262a625b252d7caeccc188e9af73909fa758/server/lib/brood/server/dispatch.ex#L588-L609)). Curator is an idle-time identity-memory process for an individual agent, not a project-level executive ([server/lib/brood/server/curator.ex](https://github.com/dextermiguel/brood/blob/80bf262a625b252d7caeccc188e9af73909fa758/server/lib/brood/server/curator.ex)).

## Operational model

An operational lane selects tool actions against its assigned task, with separate conversations and REPLs; independent implementer/researcher lanes can run concurrently. The orchestrator controls task-level resource commitments and cross-lane work allocation; branch isolation and runtime limits enforce, rather than choose, these decisions. A separate human-directed configuration allows the operator to directly create and manage project lanes. No external provider or maintainer authority is attributed to the runtime.

## S1 — Operations

- State: A
- Function: Execute assigned project coding/research work.
- Disturbance / variety regulated: Task-specific observations, tool results, errors and file changes.
- Decisive decision or feedback right: The model chooses operational actions and revises them after tool responses.
- Decision owner: Each operational lane's model.
- Supporting / enforcement mechanisms: Conversation inference, REPL, provider router, persisted transcripts, permission enforcement.
- Closure path: Lane conversation invokes inference and tool execution, observes results and continues toward an answer; child final result returns to parent.
- Boundary reachability: Native AgentWorker starts both Conversation and REPL; native templates and spawn start operational lanes without developer composition.
- Why this is / is not agent-owned: The model selects actions; supervision and limits are deterministic enforcement.
- Evidence: [server/lib/brood/server/agent_worker.ex 79-125](https://github.com/dextermiguel/brood/blob/80bf262a625b252d7caeccc188e9af73909fa758/server/lib/brood/server/agent_worker.ex#L79-L125); [server/lib/brood/server/conversation.ex 1510-1545](https://github.com/dextermiguel/brood/blob/80bf262a625b252d7caeccc188e9af73909fa758/server/lib/brood/server/conversation.ex#L1510-L1545); [server/lib/brood/server/agents.ex 881-958](https://github.com/dextermiguel/brood/blob/80bf262a625b252d7caeccc188e9af73909fa758/server/lib/brood/server/agents.ex#L881-L958); [server/lib/brood/server/agents.ex 1294-1327](https://github.com/dextermiguel/brood/blob/80bf262a625b252d7caeccc188e9af73909fa758/server/lib/brood/server/agents.ex#L1294-L1327).
- Basis: explicit
- Confidence: high
- Caveats: External provider behavior and actual runs not tested.

## S2 — Coordination

- State: A
- Function: Attenuate interference between simultaneous project lanes.
- Disturbance / variety regulated: Duplicate ownership of a domain, overlapping edits and unsafe parallel implementation.
- Decisive decision or feedback right: Select existing lane reuse, disjoint task scopes and isolated worktrees before dispatch; review/integrate returned branches.
- Decision owner: Native orchestrator model in orchestrator mode.
- Supporting / enforcement mechanisms: Project-scoped roster, unique lane names, worktree spawn, messages and child settlement relay.
- Closure path: Orchestrator checks roster, decides parallel scopes and isolation, spawns or messages lanes, then uses returned results/branches to revise integration and subsequent assignments.
- Boundary reachability: Native agents.create accepts orchestrator flag; inference injects orchestrator prompt, and native spawn API materializes worker and work root.
- Why this is / is not agent-owned: Prompt explicitly delegates collision-sensitive scope/isolation choices to model, rather than a fixed scheduler.
- Evidence: [server/priv/prompts/orchestrator.md](https://github.com/dextermiguel/brood/blob/80bf262a625b252d7caeccc188e9af73909fa758/server/priv/prompts/orchestrator.md); [server/priv/prompts/swarm.md](https://github.com/dextermiguel/brood/blob/80bf262a625b252d7caeccc188e9af73909fa758/server/priv/prompts/swarm.md); [server/lib/brood.ex 835-885](https://github.com/dextermiguel/brood/blob/80bf262a625b252d7caeccc188e9af73909fa758/server/lib/brood.ex#L835-L885); [server/lib/brood/server/agents.ex 881-958](https://github.com/dextermiguel/brood/blob/80bf262a625b252d7caeccc188e9af73909fa758/server/lib/brood/server/agents.ex#L881-L958); [server/lib/brood/server/agents.ex 1294-1327](https://github.com/dextermiguel/brood/blob/80bf262a625b252d7caeccc188e9af73909fa758/server/lib/brood/server/agents.ex#L1294-L1327); [server/lib/brood/server/dispatch.ex 495-513](https://github.com/dextermiguel/brood/blob/80bf262a625b252d7caeccc188e9af73909fa758/server/lib/brood/server/dispatch.ex#L495-L513).
- Basis: explicit
- Confidence: high
- Caveats: Worktrees are optional and do not by themselves guarantee safe integration.
- Distinct S1 units: Concurrent researcher and implementer lanes with individual model conversations and work roots.
- Inter-S1 disturbance: Concurrent edits to the same files or duplicate named/domain ownership.
- Attenuating coordination relation: Roster-based reuse and model-selected disjoint work, worktree isolation when overlap is possible.
- Feedback into subsequent S1 behaviour: Assignments and isolation constrain ensuing work; returned child outcomes/branches drive new assignments and integration.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The bundled orchestrator/swarm instructions explicitly choose isolation and disjoint work in response to interference between independent lanes.

## S3 — Inside-and-now control

- State: A(P)
- Function: Regulate the project's current tasks, commitments and worker allocation.
- Disturbance / variety regulated: Unfinished work, duplicate lanes, failed/blocked tasks, changing current priorities and finite live lane capacity.
- Decisive decision or feedback right: Allocate work to existing/new lanes, revise assignments from reports, stop or redirect work and integrate outcomes.
- Decision owner: Orchestrator model in delegated mode; human project operator in direct management mode.
- Supporting / enforcement mechanisms: Project roster and capacity, child lineage, native stop/reparent/send APIs, child relay and operator dispatch.
- Closure path: Autonomous: orchestrator observes roster and child results, chooses new briefs, work allocation and integration. Parent: project operator views roster and current conversations, chooses creation/closure or changes task commitment via conversation.send/steer, with resulting updated conversation and roster.
- Boundary reachability: Native orchestrator flag activates bundled instructions; ordinary native operator client dispatches roster, create, close, send and steer on the same project lanes.
- Why this is / is not agent-owned: A mode delegates actual scope and resource commitments to model; P mode retains those decisions with the project operator, not the stop/capacity implementation.
- Evidence: [server/priv/prompts/orchestrator.md](https://github.com/dextermiguel/brood/blob/80bf262a625b252d7caeccc188e9af73909fa758/server/priv/prompts/orchestrator.md); [server/lib/brood.ex 835-885](https://github.com/dextermiguel/brood/blob/80bf262a625b252d7caeccc188e9af73909fa758/server/lib/brood.ex#L835-L885); [server/lib/brood/server/agents.ex 881-958](https://github.com/dextermiguel/brood/blob/80bf262a625b252d7caeccc188e9af73909fa758/server/lib/brood/server/agents.ex#L881-L958); [server/lib/brood/server/agents.ex 1294-1327](https://github.com/dextermiguel/brood/blob/80bf262a625b252d7caeccc188e9af73909fa758/server/lib/brood/server/agents.ex#L1294-L1327); [server/lib/brood.ex 2010-2010](https://github.com/dextermiguel/brood/blob/80bf262a625b252d7caeccc188e9af73909fa758/server/lib/brood.ex#L2010-L2010); [server/lib/brood.ex 2282-2303](https://github.com/dextermiguel/brood/blob/80bf262a625b252d7caeccc188e9af73909fa758/server/lib/brood.ex#L2282-L2303); [server/lib/brood/server/dispatch.ex 58-91](https://github.com/dextermiguel/brood/blob/80bf262a625b252d7caeccc188e9af73909fa758/server/lib/brood/server/dispatch.ex#L58-L91); [server/lib/brood/server/dispatch.ex 440-477](https://github.com/dextermiguel/brood/blob/80bf262a625b252d7caeccc188e9af73909fa758/server/lib/brood/server/dispatch.ex#L440-L477); [server/lib/brood/server/dispatch.ex 495-513](https://github.com/dextermiguel/brood/blob/80bf262a625b252d7caeccc188e9af73909fa758/server/lib/brood/server/dispatch.ex#L495-L513); [server/lib/brood/server/dispatch.ex 588-609](https://github.com/dextermiguel/brood/blob/80bf262a625b252d7caeccc188e9af73909fa758/server/lib/brood/server/dispatch.ex#L588-L609).
- Basis: explicit
- Confidence: medium
- Caveats: No claim of daemon-wide autonomous governance or unlimited resource authority; human mode is direct project management, not approval of individual tool calls.
- Whole-system current view: Project-scoped named agent roster, capacity and current child reports; operator can inspect individual current conversations.
- Current-control decision scope: Current project assignment, reuse/spawn, closure/redirect, integration and priorities.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Orchestrator model | Current project task or returned worker outcome | Roster and reports inform updated assignment/integration via native calls | [server/priv/prompts/orchestrator.md](https://github.com/dextermiguel/brood/blob/80bf262a625b252d7caeccc188e9af73909fa758/server/priv/prompts/orchestrator.md); [server/lib/brood/server/agents.ex 881-958](https://github.com/dextermiguel/brood/blob/80bf262a625b252d7caeccc188e9af73909fa758/server/lib/brood/server/agents.ex#L881-L958); [server/lib/brood/server/agents.ex 1294-1327](https://github.com/dextermiguel/brood/blob/80bf262a625b252d7caeccc188e9af73909fa758/server/lib/brood/server/agents.ex#L1294-L1327) |
| Parent (`P`) | Project operator | Current project roster and work outcomes | Operator creates/closes lanes or changes assigned work; dispatch updates actual conversation and roster | [server/lib/brood/server/dispatch.ex 58-91](https://github.com/dextermiguel/brood/blob/80bf262a625b252d7caeccc188e9af73909fa758/server/lib/brood/server/dispatch.ex#L58-L91); [server/lib/brood/server/dispatch.ex 495-513](https://github.com/dextermiguel/brood/blob/80bf262a625b252d7caeccc188e9af73909fa758/server/lib/brood/server/dispatch.ex#L495-L513); [server/lib/brood/server/dispatch.ex 588-609](https://github.com/dextermiguel/brood/blob/80bf262a625b252d7caeccc188e9af73909fa758/server/lib/brood/server/dispatch.ex#L588-L609) |

## S3* — Complementary audit

- State: —
- Function: Independent complementary observation and judgment on current operational claims.
- Disturbance / variety regulated: Potential mismatch between reported and actual worker outcomes.
- Decisive decision or feedback right: No shipped project-level independent audit loop established.
- Decision owner: Not established.
- Supporting / enforcement mechanisms: Researcher template, branch inspection, implementer tests and orchestrator integration review.
- Closure path: No distinct independent audit finding-to-current-control loop established.
- Why this is / is not agent-owned: Ordinary controller review and worker testing are not independent auditing; generic persona creation is not an audit-specific constructor.
- Evidence: [orchestrator prompt](https://github.com/dextermiguel/brood/blob/80bf262a625b252d7caeccc188e9af73909fa758/server/priv/prompts/orchestrator.md); [templates](https://github.com/dextermiguel/brood/blob/80bf262a625b252d7caeccc188e9af73909fa758/server/lib/brood/server/template.ex); [template prompt](https://github.com/dextermiguel/brood/blob/80bf262a625b252d7caeccc188e9af73909fa758/server/priv/prompts/templates.md); [evaluator](https://github.com/dextermiguel/brood/blob/80bf262a625b252d7caeccc188e9af73909fa758/server/lib/brood/server/evaluator/engine.ex).
- Basis: structural
- Confidence: medium
- Caveats: A custom independent audit lane is possible but not credited.

### Absence scope

- Surfaces inspected: Native orchestrator/swarm prompts, built-in templates, template mutation, evaluator and child report flow.
- Plausible first-party paths checked: Read-only researcher, implementer tests, parent branch review and generic adversarial-reviewer template example.
- Why no material first-party path remains: No distinct complementary audit judgment and findings return separate from ordinary assignments and integration; evaluator executes code and the reviewer example requires composing the audit role.

## S4 — Outside-and-then intelligence

- State: —
- Function: Prospective environmental intelligence changing future swarm capability.
- Disturbance / variety regulated: Future environmental changes and capability needs.
- Decisive decision or feedback right: No material prospective adaptation loop established.
- Decision owner: Not established.
- Supporting / enforcement mechanisms: Skills, template changes, model selection, curator and scheduler.
- Closure path: Template and skill changes affect later work, but no shipped prospective external-distinction-to-adaptation decision loop established.
- Why this is / is not agent-owned: Saving lessons or user-specified templates is not prospective environmental judgment.
- Evidence: [template prompt](https://github.com/dextermiguel/brood/blob/80bf262a625b252d7caeccc188e9af73909fa758/server/priv/prompts/templates.md); [templates](https://github.com/dextermiguel/brood/blob/80bf262a625b252d7caeccc188e9af73909fa758/server/lib/brood/server/template.ex); [skills](https://github.com/dextermiguel/brood/blob/80bf262a625b252d7caeccc188e9af73909fa758/server/lib/brood/server/skill.ex); [curator](https://github.com/dextermiguel/brood/blob/80bf262a625b252d7caeccc188e9af73909fa758/server/lib/brood/server/curator.ex); [native API](https://github.com/dextermiguel/brood/blob/80bf262a625b252d7caeccc188e9af73909fa758/server/lib/brood.ex).
- Basis: structural
- Confidence: medium
- Caveats: These mechanisms could support a composed adaptation process.

### Absence scope

- Surfaces inspected: Skill/template registries, prompts, curator, model selection and scheduler.
- Plausible first-party paths checked: Template/provider edits, durable lessons, external watches, research lanes and operator-directed capability changes.
- Why no material first-party path remains: Current-task observation, monitoring and generic configuration do not supply a prospective environmental assessment and adaptation judgment/return process at project recursion.

## S5 — Policy and identity

- State: —
- Function: Resolve ultimate project-swarm identity/policy questions and return binding decisions.
- Disturbance / variety regulated: Conflicts among purposes, priorities or standing constraints.
- Decisive decision or feedback right: No material first-party project-level ultimate policy decision loop established.
- Decision owner: Not established at assessed recursion.
- Supporting / enforcement mechanisms: Global/project rules, lane identity notice, templates, curator-maintained SOUL.
- Closure path: Rules and lane memory affect later prompts; project-level policy issue-to-authoritative-resolution loop not established.
- Why this is / is not agent-owned: Lane self-identification and identity memory do not establish authority over the entire project swarm.
- Evidence: [system prompt](https://github.com/dextermiguel/brood/blob/80bf262a625b252d7caeccc188e9af73909fa758/server/priv/prompts/system.md); [identity](https://github.com/dextermiguel/brood/blob/80bf262a625b252d7caeccc188e9af73909fa758/server/lib/brood/server/identity.ex); [curator](https://github.com/dextermiguel/brood/blob/80bf262a625b252d7caeccc188e9af73909fa758/server/lib/brood/server/curator.ex); [SOUL](https://github.com/dextermiguel/brood/blob/80bf262a625b252d7caeccc188e9af73909fa758/server/lib/brood/server/soul.ex); [conversation](https://github.com/dextermiguel/brood/blob/80bf262a625b252d7caeccc188e9af73909fa758/server/lib/brood/server/conversation.ex).
- Basis: structural
- Confidence: medium
- Caveats: Curator autonomously revises individual SOUL's curated fence, a material lower-recursion identity mechanism; human-written content outside fence is preserved.

### Absence scope

- Surfaces inspected: Rule precedence, identity notice, SOUL, curator, template registry.
- Plausible first-party paths checked: Lane role/name selection, curator identity lessons and user correction, global/project rules, operator template changes and question API.
- Why no material first-party path remains: Local identity persistence and input constraints do not establish a project-level ultimate-policy issue, authoritative decision and binding return loop.

## Recursion

Assessed boundary is one project swarm. Individual persistent lanes have distinct identity, transcript and tool loops; per-lane curator operates at lower recursion. Other projects and external channels are outside the project's authority.

## Variety and escalation

Named scope reuse and isolated work roots attenuate concurrent interference. Orchestrator changes commitments from child reports; direct operator mode can revise allocation and selected conversations. Permission, capacity and supervision bound execution but do not own these decisions.

## Evidence gaps

Pinned static source inspection only; no live provider calls, independent assessment, actual multi-lane conflict experiment or operator walkthrough. No claim about external deployments or lower-recursion S5 grade.
