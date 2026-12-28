---
harness_id: wombat-go
project_name: Wombat Go
repository: https://github.com/hoobean1996/wombat-go
review_ref: db1a77a525ce039a6427c7ab251641b8d62398a1
reviewed_at: 2026-12-03
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: —
autonomy_s3: P
autonomy_s3_star: A
autonomy_s4: —
autonomy_s5: —
---

# Wombat Go

## Review boundary

- System in focus: Native Wombat session, builder and optional researcher/reviewer/fixer task group.
- Purpose and identity: Persistent event-driven task execution and optional code review/repair.
- Relevant environment: User, workspace, providers, external events and tools.
- Standard-distribution boundary: Native Go daemon and core library; external engines excluded.
- Credited operating / distribution surfaces: Native model/tool loop, daemon, session API, configured delegation and review/fix.
- Adjacent first-party surfaces excluded from ownership: Developer CI, evals, examples and repository governance.
- First-party operating / deployment modes considered: Native chat/always-on session and configured build/review; read-only researcher and separate reviewer/fixer.
- Recursion level: One native session and its bounded task group, not unrelated sessions.
- Reviewed revision: db1a77a525ce039a6427c7ab251641b8d62398a1
- Observation date: 2026-12-03
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Go model/tool iterations, persisted daemon sessions, optional delegation, event tools and memory. Completion can include deterministic acceptance and independently composed reviewer/fixer rounds. [internal/wombatd/agent.go](https://github.com/hoobean1996/wombat-go/blob/db1a77a525ce039a6427c7ab251641b8d62398a1/internal/wombatd/agent.go#L185-L265); [pkg/core/run.go](https://github.com/hoobean1996/wombat-go/blob/db1a77a525ce039a6427c7ab251641b8d62398a1/pkg/core/run.go#L659-L695); [pkg/daemon/tools.go](https://github.com/hoobean1996/wombat-go/blob/db1a77a525ce039a6427c7ab251641b8d62398a1/pkg/daemon/tools.go#L61-L93); [internal/wombatd/done.go](https://github.com/hoobean1996/wombat-go/blob/db1a77a525ce039a6427c7ab251641b8d62398a1/internal/wombatd/done.go#L146-L204).

## Operational model

Builder performs user/event tasks; researcher returns read-only delegated findings; fixer performs bounded corrections. Operator supervises current session. Budget and permissions enforce constraints rather than own discretion. [internal/wombatd/agent.go](https://github.com/hoobean1996/wombat-go/blob/db1a77a525ce039a6427c7ab251641b8d62398a1/internal/wombatd/agent.go#L283-L305); [pkg/daemon/session.go](https://github.com/hoobean1996/wombat-go/blob/db1a77a525ce039a6427c7ab251641b8d62398a1/pkg/daemon/session.go#L500-L559); [pkg/core/review/run.go](https://github.com/hoobean1996/wombat-go/blob/db1a77a525ce039a6427c7ab251641b8d62398a1/pkg/core/review/run.go#L101-L183).

## S1 — Operations

- State: A
- Function: Execute event-driven workspace tasks
- Disturbance / variety regulated: Uncertain task state and tool observations
- Decisive decision or feedback right: Choose tool actions and subsequent steps
- Decision owner: Native builder agent
- Supporting / enforcement mechanisms: Iteration caps, dispatch, permission middleware and daemon persistence
- Closure path: Tool results feed successive model calls and task output
- Boundary reachability: Native configured builder and model/tool loop
- Why this is / is not agent-owned: Model owns task actions, not the executor
- Evidence: [internal/wombatd/agent.go](https://github.com/hoobean1996/wombat-go/blob/db1a77a525ce039a6427c7ab251641b8d62398a1/internal/wombatd/agent.go#L185-L265); [pkg/core/run.go](https://github.com/hoobean1996/wombat-go/blob/db1a77a525ce039a6427c7ab251641b8d62398a1/pkg/core/run.go#L659-L695); [pkg/core/run.go](https://github.com/hoobean1996/wombat-go/blob/db1a77a525ce039a6427c7ab251641b8d62398a1/pkg/core/run.go#L950-L1045)
- Confidence: high
- Caveats: No live run.
- Basis: structural


## S2 — Coordination

- State: —
- Function: No established inter-unit regulation
- Disturbance / variety regulated: Potential interference among builder/researcher/fixer
- Decisive decision or feedback right: No specific coordination right identified
- Decision owner: Not established
- Supporting / enforcement mechanisms: Read-only child and sequential review/repair
- Closure path: Not applicable
- Boundary reachability: Not applicable
- Why this is / is not agent-owned: Delegation and sequencing alone do not establish S2
- Evidence: [internal/wombatd/agent.go](https://github.com/hoobean1996/wombat-go/blob/db1a77a525ce039a6427c7ab251641b8d62398a1/internal/wombatd/agent.go#L283-L305); [internal/wombatd/done.go](https://github.com/hoobean1996/wombat-go/blob/db1a77a525ce039a6427c7ab251641b8d62398a1/internal/wombatd/done.go#L146-L204); [pkg/core/review/run.go](https://github.com/hoobean1996/wombat-go/blob/db1a77a525ce039a6427c7ab251641b8d62398a1/pkg/core/review/run.go#L101-L183)
- Confidence: medium
- Caveats: Read-only child is access separation rather than a demonstrated interference-feedback relation.
- Basis: structural

### Absence scope

- Surfaces inspected: Native role factory, researcher, completion review and daemon tools.
- Plausible first-party paths checked: Read-only delegation, tool parallelism, sequential reviewer/fixer and event timers.
- Why no material first-party path remains: These restrict access or execute sequential tasks; no specific conflict attenuation feedback between distinct S1 units is supplied.


## S3 — Inside-and-now control

- State: P
- Function: Supervise current session commitments
- Disturbance / variety regulated: Stalled or misaligned session work
- Decisive decision or feedback right: Redirect or cancel the active turn and adjust constraints
- Decision owner: Session operator, parent at the declared session recursion
- Supporting / enforcement mechanisms: Current session and approval/event state, steer/cancel API
- Closure path: Steering enters next model call; cancellation ends current turn; changed permissions affect following turn
- Boundary reachability: Native session API and core steering loop
- Why this is / is not agent-owned: No autonomous whole-session discretionary control shown; resource caps enforce preset decisions
- Evidence: [pkg/daemon/session.go](https://github.com/hoobean1996/wombat-go/blob/db1a77a525ce039a6427c7ab251641b8d62398a1/pkg/daemon/session.go#L500-L559); [pkg/httpapi/api.go](https://github.com/hoobean1996/wombat-go/blob/db1a77a525ce039a6427c7ab251641b8d62398a1/pkg/httpapi/api.go#L721-L795); [pkg/core/run.go](https://github.com/hoobean1996/wombat-go/blob/db1a77a525ce039a6427c7ab251641b8d62398a1/pkg/core/run.go#L728-L739); [pkg/httpapi/api.go](https://github.com/hoobean1996/wombat-go/blob/db1a77a525ce039a6427c7ab251641b8d62398a1/pkg/httpapi/api.go#L916-L952)
- Confidence: medium
- Caveats: Only one bounded session, not daemon fleet; generic approval alone is not credited.
- Basis: structural
- Whole-system current view: Session status, pending approvals and tool/event state within the bounded session.
- Current-control decision scope: Operator steers or stops active work and adjusts subsequent permissions; steering returns to model input.


## S3* — Complementary audit

- State: A
- Function: Challenge builder completion with independent defect evidence
- Disturbance / variety regulated: Defects missed by ordinary model completion
- Decisive decision or feedback right: Fresh reviewer chooses failure hypotheses and test cases
- Decision owner: Separate reviewer agent
- Supporting / enforcement mechanisms: Reviewer factory, test execution, report, optional fixer
- Closure path: Outstanding findings sent to fixer; same tests rerun and report emitted
- Boundary reachability: Configured native completion/review mode instantiates fresh reviewer and fixer
- Why this is / is not agent-owned: Agent owns audit search and test selection; deterministic execution verifies witness
- Evidence: [internal/wombatd/done.go](https://github.com/hoobean1996/wombat-go/blob/db1a77a525ce039a6427c7ab251641b8d62398a1/internal/wombatd/done.go#L146-L204); [pkg/core/review/run.go](https://github.com/hoobean1996/wombat-go/blob/db1a77a525ce039a6427c7ab251641b8d62398a1/pkg/core/review/run.go#L101-L183); [pkg/core/review/sweep.go](https://github.com/hoobean1996/wombat-go/blob/db1a77a525ce039a6427c7ab251641b8d62398a1/pkg/core/review/sweep.go#L94-L112)
- Confidence: high
- Caveats: Review/fix configurable; report itself does not necessarily block completion.
- Basis: structural
- Claim being audited: Builder completion and correctness.
- Ordinary reporting path: Model completion and deterministic acceptance checks.
- Complementary access path: Fresh reviewer reads workspace and independently writes tests which are executed.
- Independence boundary: Fresh agent rather than continuation of builder conversation, shared workspace/provider.
- Who acts on findings: Configured separate fixer receives outstanding defects; same tests rerun.


## S4 — Outside-and-then intelligence

- State: —
- Function: No established prospective external adaptation
- Disturbance / variety regulated: Changing environment and capability needs
- Decisive decision or feedback right: No evidenced adaptation right
- Decision owner: Not established
- Supporting / enforcement mechanisms: Timers, notes, regression promotion, plugins
- Closure path: Not applicable
- Boundary reachability: Not applicable
- Why this is / is not agent-owned: Current defect retention and event reaction are not external prospective adaptation
- Evidence: [pkg/daemon/tools.go](https://github.com/hoobean1996/wombat-go/blob/db1a77a525ce039a6427c7ab251641b8d62398a1/pkg/daemon/tools.go#L61-L93); [internal/wombatd/agent.go](https://github.com/hoobean1996/wombat-go/blob/db1a77a525ce039a6427c7ab251641b8d62398a1/internal/wombatd/agent.go#L357-L385); [internal/wombatd/done.go](https://github.com/hoobean1996/wombat-go/blob/db1a77a525ce039a6427c7ab251641b8d62398a1/internal/wombatd/done.go#L146-L204)
- Confidence: medium
- Caveats: Custom future adaptation could be constructed, but no specific shipped loop identified.
- Basis: structural

### Absence scope

- Surfaces inspected: Daemon event tools, memory injection, regression promotion, role configuration.
- Plausible first-party paths checked: Self-set timers, external events, memory, regression ledger and plugin configuration.
- Why no material first-party path remains: These serve ongoing operations, defect retention and configured extensions; no supplied prospective external capability decision and return loop.


## S5 — Policy and identity

- State: —
- Function: No established ultimate-policy decision loop
- Disturbance / variety regulated: Potential identity or ultimate-policy issue
- Decisive decision or feedback right: No function-specific ultimate authority feedback
- Decision owner: Not established
- Supporting / enforcement mechanisms: Session permissions, rules and configuration
- Closure path: Not applicable
- Boundary reachability: Not applicable
- Why this is / is not agent-owned: Tool permissions are operating constraints, not identity closure
- Evidence: [pkg/httpapi/api.go](https://github.com/hoobean1996/wombat-go/blob/db1a77a525ce039a6427c7ab251641b8d62398a1/pkg/httpapi/api.go#L721-L795); [pkg/rulebook/rulebook.go](https://github.com/hoobean1996/wombat-go/blob/db1a77a525ce039a6427c7ab251641b8d62398a1/pkg/rulebook/rulebook.go#L55-L133); [internal/wombatd/agent.go](https://github.com/hoobean1996/wombat-go/blob/db1a77a525ce039a6427c7ab251641b8d62398a1/internal/wombatd/agent.go#L185-L265)
- Confidence: medium
- Caveats: Project maintainership is outside the session boundary.
- Basis: structural

### Absence scope

- Surfaces inspected: Factory, rulebook, session permission patch.
- Plausible first-party paths checked: System prompt, permission rules, operator mode and repository governance boundary.
- Why no material first-party path remains: These enforce constraints or change current permission mode; no identity or ultimate-policy issue resolution loop at session recursion.

## Recursion

Researcher has no delegate tool; role nesting does not establish a repeated VSM. [internal/wombatd/agent.go](https://github.com/hoobean1996/wombat-go/blob/db1a77a525ce039a6427c7ab251641b8d62398a1/internal/wombatd/agent.go#L283-L305).

## Variety and escalation

Iteration budgets, permission gates, pending approvals, event persistence and operator intervention constrain variety. No separate algedonic channel inferred.

## Evidence gaps

Pinned source inspection only; no live deployment, model call, independent secondary semantic review or benchmark reproduction. External engine adapters and fleet-level organization excluded.
