---
harness_id: broco
project_name: broco
repository: https://github.com/yanauto/broco
review_ref: 9a7caaa2f0fe887c3aad6ea79e3fb415b0de6439
reviewed_at: 2026-12-04
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: C
autonomy_s3: A(P)
autonomy_s3_star: A
autonomy_s4: P
autonomy_s5: —
---

# broco

## Review boundary

- System in focus: A broco-managed project crew consisting of a supported host agent, coordinator daemon and allowed native worker CLI sessions.
- Purpose and identity: Carry out delegated project tasks and independent reviews across local coding agents with distinct capabilities and quotas.
- Relevant environment: Local project/worktrees, operator, configured agent host, signed-in worker CLIs and providers.
- Standard-distribution boundary: Installed CLI/daemon, packaged host skill and optional L1 manager mode, worktree tools and local settings UI.
- Credited operating / distribution surfaces: On-demand and manager dispatch, named tickets, per-policy slot pools, reviewed worktree lane, quota/status, trial and configuration paths.
- Adjacent first-party surfaces excluded from ownership: Repository development tests/spikes, provider-internal organization, credentials and provider policies are environmental dependencies.
- First-party operating / deployment modes considered: L0 setup/on-demand crew, L1 governed project settings and manager mode, manual CLI/UI supervision, custom worker trial/adoption.
- Recursion level: One crew/project. Worker task sessions are subordinate operating units. Cross-project summaries contribute evidence where explicitly read.
- Reviewed revision: 9a7caaa2f0fe887c3aad6ea79e3fb415b0de6439
- Observation date: 2026-12-04
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The installed skill binds its host's orchestration calls to a daemon that owns project settings, ticket journals, worker adapters and slot pools. Worker CLIs use their native signed-in execution. The review route launches a fresh child in the writer's worktree and returns a separate ticket's result. [README.md](https://github.com/yanauto/broco/blob/9a7caaa2f0fe887c3aad6ea79e3fb415b0de6439/README.md#L82-L114); [lib/claude-md.mjs](https://github.com/yanauto/broco/blob/9a7caaa2f0fe887c3aad6ea79e3fb415b0de6439/lib/claude-md.mjs#L28-L45); [lib/crew.mjs](https://github.com/yanauto/broco/blob/9a7caaa2f0fe887c3aad6ea79e3fb415b0de6439/lib/crew.mjs#L664-L725); [lib/crew.mjs](https://github.com/yanauto/broco/blob/9a7caaa2f0fe887c3aad6ea79e3fb415b0de6439/lib/crew.mjs#L573-L617); [lib/runner-main.mjs](https://github.com/yanauto/broco/blob/9a7caaa2f0fe887c3aad6ea79e3fb415b0de6439/lib/runner-main.mjs#L285-L328)

## Operational model

Worker models carry out task work. The host can allocate, retry, steer, verify and close named assignments. The local operator can also choose these actions directly from the crew's current state. [skills/broco/SKILL.md](https://github.com/yanauto/broco/blob/9a7caaa2f0fe887c3aad6ea79e3fb415b0de6439/skills/broco/SKILL.md#L31-L63); [lib/claude-md.mjs](https://github.com/yanauto/broco/blob/9a7caaa2f0fe887c3aad6ea79e3fb415b0de6439/lib/claude-md.mjs#L28-L45); [README.md](https://github.com/yanauto/broco/blob/9a7caaa2f0fe887c3aad6ea79e3fb415b0de6439/README.md#L193-L210); [lib/runner-main.mjs](https://github.com/yanauto/broco/blob/9a7caaa2f0fe887c3aad6ea79e3fb415b0de6439/lib/runner-main.mjs#L285-L328)

## S1 — Operations

- State: A
- Function: Complete delegated project tasks in worker CLI sessions.
- Disturbance / variety regulated: Task variety, workspace evidence, errors and differing supported modalities.
- Decisive decision or feedback right: Choose task-specific tool actions and continue or submit a result.
- Decision owner: Allowed native worker agent, with task selection delegated by the host agent.
- Supporting / enforcement mechanisms: Broco ticket/context setup, provider runner, local workspace/worktree and result journal.
- Closure path: The dispatcher launches the selected task in its assigned location. The worker acts and returns the output as a named ticket result the host can read or continue.
- Boundary reachability: Setup installs the host skill and binds allowed local native CLIs. Single and batch worker launches are ordinary installed flows.
- Why this is / is not agent-owned: Removing worker discretion leaves a dispatcher and result store without the means to do the delegated work.
- Evidence: [README.md](https://github.com/yanauto/broco/blob/9a7caaa2f0fe887c3aad6ea79e3fb415b0de6439/README.md#L82-L114); [skills/broco/SKILL.md](https://github.com/yanauto/broco/blob/9a7caaa2f0fe887c3aad6ea79e3fb415b0de6439/skills/broco/SKILL.md#L33-L46); [lib/crew.mjs](https://github.com/yanauto/broco/blob/9a7caaa2f0fe887c3aad6ea79e3fb415b0de6439/lib/crew.mjs#L664-L725); [lib/crew.mjs](https://github.com/yanauto/broco/blob/9a7caaa2f0fe887c3aad6ea79e3fb415b0de6439/lib/crew.mjs#L995-L1004)
- Basis: structural
- Confidence: medium
- Caveats: An available signed-in native worker is required. Its provider's separate ownership is outside the crew.

## S2 — Coordination

- State: C
- Function: Coordinate independently executing project shards around a shared worker-capacity limit.
- Disturbance / variety regulated: Concurrent agents launched against the same project pool can contend for locally bounded worker process capacity.
- Decisive decision or feedback right: Choose to compose separately assigned runs under one common limit so they cannot all claim the constrained resource at once.
- Decision owner: Host or project constructor selects the shared policy scope; the daemon enforces slot occupancy and feedback.
- Supporting / enforcement mechanisms: Named task/shard dispatch, scope-keyed FIFO queue, release and queue-position feedback.
- Closure path: When a slot is occupied the next independent turn queues. The prior turn's release returns capacity and wakes the exact eligible queued turn for dispatch.
- Boundary reachability: First-party map creates task tickets, and L1 project policy sets their common effective concurrency boundary.
- Why this is / is not agent-owned: The project intentionally composes distinct units around a shared pool. The queue's enforcement is deterministic.
- Evidence: [README.md](https://github.com/yanauto/broco/blob/9a7caaa2f0fe887c3aad6ea79e3fb415b0de6439/README.md#L164-L189); [lib/map.mjs](https://github.com/yanauto/broco/blob/9a7caaa2f0fe887c3aad6ea79e3fb415b0de6439/lib/map.mjs#L119-L196); [lib/slots.mjs](https://github.com/yanauto/broco/blob/9a7caaa2f0fe887c3aad6ea79e3fb415b0de6439/lib/slots.mjs#L26-L75); [lib/slots.mjs](https://github.com/yanauto/broco/blob/9a7caaa2f0fe887c3aad6ea79e3fb415b0de6439/lib/slots.mjs#L104-L168)
- Basis: structural
- Confidence: medium
- Caveats: Scope is the project's worker capacity. Isolated Git worktrees alone do not account for inter-S1 feedback.
- Distinct S1 units: Separate named task sessions for different work shards in a common project crew.
- Inter-S1 disturbance: Concurrent units require the same bounded execution capacity and would otherwise run simultaneously beyond the project's supported occupancy.
- Attenuating coordination relation: Compose their launches under one project-scope FIFO slot pool and shared capacity limit.
- Feedback into subsequent S1 behaviour: Release drains the queue and dispatches the next still-valid turn. Queued units receive position feedback and cannot execute before a slot becomes available.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The same project's independently acting shards are bound to a concrete shared resource; admitted execution responds to occupancy released by other units, rather than only to an ordered message list.

## S3 — Inside-and-now control

- State: A(P)
- Function: Regulate current work across the managed crew as provider headroom, queued commitments and task results change.
- Disturbance / variety regulated: One native provider can be saturated, a turn can fail or need cancellation, and a pending task may need rerouting.
- Decisive decision or feedback right: Select action on the current portfolio: retry with a different eligible worker, stop or steer an active ticket, change crew occupancy, or accept/rework from results.
- Decision owner: Host manager agent under packaged manager instructions, and human project operator in the separate manual supervision mode.
- Supporting / enforcement mechanisms: Roster and quota probes, status/queue/turn records, audit-backed settings and daemon control calls.
- Closure path: Rerouting or a different concurrency choice takes effect on dispatch. Stop reaches the running worker and records settlement. Done/rework updates the task record and the caller decides subsequent allocation.
- Boundary reachability: L1 manager guidance gives the installed host paths for current decisions. An operator can drive the same project from the ordinary local board and CLI without a host manager.
- Why this is / is not agent-owned: The agent or operator makes discretionary current-resource and commitment decisions in its own mode. The queue, probes and process controls enforce the outcome.
- Evidence: [skills/broco/SKILL.md](https://github.com/yanauto/broco/blob/9a7caaa2f0fe887c3aad6ea79e3fb415b0de6439/skills/broco/SKILL.md#L31-L63); [lib/claude-md.mjs](https://github.com/yanauto/broco/blob/9a7caaa2f0fe887c3aad6ea79e3fb415b0de6439/lib/claude-md.mjs#L28-L45); [README.md](https://github.com/yanauto/broco/blob/9a7caaa2f0fe887c3aad6ea79e3fb415b0de6439/README.md#L193-L210); [lib/runner-main.mjs](https://github.com/yanauto/broco/blob/9a7caaa2f0fe887c3aad6ea79e3fb415b0de6439/lib/runner-main.mjs#L285-L328); [lib/crew.mjs](https://github.com/yanauto/broco/blob/9a7caaa2f0fe887c3aad6ea79e3fb415b0de6439/lib/crew.mjs#L1006-L1028); [lib/slots.mjs](https://github.com/yanauto/broco/blob/9a7caaa2f0fe887c3aad6ea79e3fb415b0de6439/lib/slots.mjs#L48-L61)
- Basis: structural
- Confidence: medium
- Caveats: No claim over provider budget ownership. The controls apply to current crew execution.
- Whole-system current view: Project status and active/queued ticket list, worktree/task context, live model roster and quota, outcome and follow-up records.
- Current-control decision scope: Crew-level selection, retry or stopping of commitments, and current worker capacity across several operating tasks.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Packaged-guidance host manager | Active/queued work and quota, result or recoverability changes | Host selects another worker, steers/retries, changes the project cap or stops a worker; daemon returns settled/queued state for subsequent choices. | [lib/claude-md.mjs](https://github.com/yanauto/broco/blob/9a7caaa2f0fe887c3aad6ea79e3fb415b0de6439/lib/claude-md.mjs#L28-L45); [skills/broco/SKILL.md](https://github.com/yanauto/broco/blob/9a7caaa2f0fe887c3aad6ea79e3fb415b0de6439/skills/broco/SKILL.md#L31-L63); [lib/runner-main.mjs](https://github.com/yanauto/broco/blob/9a7caaa2f0fe887c3aad6ea79e3fb415b0de6439/lib/runner-main.mjs#L285-L328) |
| Parent (`P`) | Local project operator | Operator inspects the active crew using first-party UI and CLI | Manually choose which current worker commitment to stop, retry or continue and set the capacity affecting later dispatch. | [README.md](https://github.com/yanauto/broco/blob/9a7caaa2f0fe887c3aad6ea79e3fb415b0de6439/README.md#L193-L210); [README.md](https://github.com/yanauto/broco/blob/9a7caaa2f0fe887c3aad6ea79e3fb415b0de6439/README.md#L129-L162); [lib/runner-main.mjs](https://github.com/yanauto/broco/blob/9a7caaa2f0fe887c3aad6ea79e3fb415b0de6439/lib/runner-main.mjs#L285-L328) |

## S3* — Complementary audit

- State: A
- Function: Independently verify a completed writer's actual worktree changes against its task.
- Disturbance / variety regulated: The writer can claim completion even when the diff has defects or misses acceptance criteria.
- Decisive decision or feedback right: Judge compliance and gaps from the independently accessed actual files and diff.
- Decision owner: A separately prompted reviewer worker, selected from permitted workers and normally another vendor.
- Supporting / enforcement mechanisms: Frozen writer turn/base and original instructions, actual shared worktree, blind default, separate reviewer ticket and CLI feedback.
- Closure path: Review returns separate findings to the host. The host can retain, rework or close the writer and reviewer tasks separately; follow-up sends the next corrective brief.
- Boundary reachability: The installed skill invokes the first-party review command directly after a writer turn. The daemon instantiates a distinct reviewer session in the target working directory.
- Why this is / is not agent-owned: The reviewer model decides findings; the daemon selects and launches it and the host manager applies the results.
- Evidence: [lib/crew.mjs](https://github.com/yanauto/broco/blob/9a7caaa2f0fe887c3aad6ea79e3fb415b0de6439/lib/crew.mjs#L573-L617); [README.md](https://github.com/yanauto/broco/blob/9a7caaa2f0fe887c3aad6ea79e3fb415b0de6439/README.md#L139-L162); [skills/broco/SKILL.md](https://github.com/yanauto/broco/blob/9a7caaa2f0fe887c3aad6ea79e3fb415b0de6439/skills/broco/SKILL.md#L31-L63); [lib/runner-main.mjs](https://github.com/yanauto/broco/blob/9a7caaa2f0fe887c3aad6ea79e3fb415b0de6439/lib/runner-main.mjs#L285-L328); [lib/worktree.mjs](https://github.com/yanauto/broco/blob/9a7caaa2f0fe887c3aad6ea79e3fb415b0de6439/lib/worktree.mjs#L133-L170)
- Basis: structural
- Confidence: medium
- Caveats: The instruction asks the reviewer to remain read-only. Source here establishes context independence, not a separate filesystem sandbox. An automated rewrite is not required for the host to act on findings.
- Claim being audited: The writer's completed turn satisfies its original requested changes and acceptance criteria.
- Ordinary reporting path: Writer reply and completion status recorded in the writer ticket.
- Complementary access path: Fresh reviewer ticket based in the writer's worktree with base commit and original brief, checking actual diff/files. The writer reply is withheld by default.
- Independence boundary: Separate ticket and context. Normal selection looks for another vendor and rejects known same-vendor pairing, while preserving the original brief.
- Who acts on findings: The host manager reads the reviewer result, decides pass/rework and returns a follow-up to the writer where required.

## S4 — Outside-and-then intelligence

- State: P
- Function: Bring an external custom CLI integration into future crew operation after prospective validation.
- Disturbance / variety regulated: An externally available CLI may use a different session and resume protocol or cannot reliably support continued tasks.
- Decisive decision or feedback right: Select a proposed adapter template and decide whether to promote and allow it after observing new/resumed session trials.
- Decision owner: Local crew owner uses the supported settings workflow and chooses admission to future use.
- Supporting / enforcement mechanisms: Template test runner, externally installed CLI, actual session binding and exact resume check, fingerprint-scoped trial result, settings persistence and allowlist.
- Closure path: Only a trialed template can be saved through the settings path. The operator chooses adoption and allows it. Later dispatch resolves the saved template and invokes it for new work.
- Boundary reachability: The installed local settings UI offers trial and save. Ordinary worker dispatch consumes saved custom entries when allowed.
- Why this is / is not agent-owned: The runtime runs the trial and enforces the result; installation/admission of the new capability is an operator decision. The quota fallback path alone is current control.
- Evidence: [lib/roster.mjs](https://github.com/yanauto/broco/blob/9a7caaa2f0fe887c3aad6ea79e3fb415b0de6439/lib/roster.mjs#L198-L223); [lib/roster.mjs](https://github.com/yanauto/broco/blob/9a7caaa2f0fe887c3aad6ea79e3fb415b0de6439/lib/roster.mjs#L820-L857); [ui/src/components/Settings.svelte](https://github.com/yanauto/broco/blob/9a7caaa2f0fe887c3aad6ea79e3fb415b0de6439/ui/src/components/Settings.svelte#L234-L293); [lib/crew.mjs](https://github.com/yanauto/broco/blob/9a7caaa2f0fe887c3aad6ea79e3fb415b0de6439/lib/crew.mjs#L664-L725); [lib/crew.mjs](https://github.com/yanauto/broco/blob/9a7caaa2f0fe887c3aad6ea79e3fb415b0de6439/lib/crew.mjs#L759-L776)
- Basis: structural
- Confidence: medium
- Caveats: This positive mode concerns prospective compatibility and operational adoption of custom worker capability, not a claim that the project autonomously evolves.
- External distinction: A locally available third-party CLI has a model and continuation surface outside the native adapters.
- Future / prospective distinction: Whether this candidate can open and resume a real ticket with continuity in future crew tasks.
- Adaptation option generated: A named CLI command/resume template tested against the runtime's required continuation behavior.
- Path back into current capability / S3: Owner saves the tested configuration, chooses its eligibility, and later project dispatch consumes the resulting custom worker template.

## S5 — Policy and identity

- State: —
- Function: No supplied runtime adjudication of ultimate identity or mission policy demonstrated.
- Disturbance / variety regulated: A project may dispute its trust boundary or enduring mandate.
- Decisive decision or feedback right: No separate ultimate-policy case/decision contract was evidenced around runtime refusals.
- Decision owner: No evidenced S5 owner in scope.
- Supporting / enforcement mechanisms: Confirmed setup allowlist, project overrides, dispatch refusal, settings log/undo and agent guidance.
- Closure path: An allowlist amendment affects eligibility for subsequent dispatch. Refusals stay at the worker-selection level.
- Boundary reachability: Setup and CLI enforce configuration and expose direct edits. The runtime has no distinct ultimate-policy dispute channel in the assessed scope.
- Why this is / is not agent-owned: The same configuration interfaces support local staffing and eligibility; they do not evidence an identity-level authority decision.
- Evidence: [README.md](https://github.com/yanauto/broco/blob/9a7caaa2f0fe887c3aad6ea79e3fb415b0de6439/README.md#L82-L97); [README.md](https://github.com/yanauto/broco/blob/9a7caaa2f0fe887c3aad6ea79e3fb415b0de6439/README.md#L179-L207); [skills/broco/SKILL.md](https://github.com/yanauto/broco/blob/9a7caaa2f0fe887c3aad6ea79e3fb415b0de6439/skills/broco/SKILL.md#L51-L63); [lib/crew.mjs](https://github.com/yanauto/broco/blob/9a7caaa2f0fe887c3aad6ea79e3fb415b0de6439/lib/crew.mjs#L755-L790); [lib/runner-main.mjs](https://github.com/yanauto/broco/blob/9a7caaa2f0fe887c3aad6ea79e3fb415b0de6439/lib/runner-main.mjs#L254-L279)
- Basis: structural
- Confidence: medium
- Caveats: Operator authority over configuration and external data-sharing decisions is real. Civic or provider-policy authority is outside the crew boundary.

### Absence scope

- Surfaces inspected: Setup, project registration, roster/settings rules and proposal route, worker refusal and manager guidance.
- Plausible first-party paths checked: New provider allowance, rule changes, blocked worker admission and operator-confirmed default changes.
- Why no material first-party path remains: The paths return setup choices, capability options and local eligibility. They do not route an identity or ultimate-policy issue as such and adopt an adjudicated binding resolution at the crew recursion.

## Recursion

Broco's managed crew contains independent operational tickets. By default nesting inside a spawned worker is blocked. Separate writer/reviewer tickets support claim-relative independence at the crew recursion.

## Variety and escalation

Quota and problem receipts inform reroute decisions. A failed or stopped turn stays visible for retry or terminal reporting. Host guidance routes missing authentication back to the operator.

## Evidence gaps

Static source inspection only. No signed-in worker, custom trial, or live multi-vendor review was run. Reported ownership is conditional on the corresponding supported mode and allowed configured workers.
