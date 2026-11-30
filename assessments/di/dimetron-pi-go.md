---
harness_id: dimetron-pi-go
project_name: Pi Go
repository: https://github.com/dimetron/pi-go
review_ref: 660b916773cf40e96b384ac8fccaccaf5ae68e7c
reviewed_at: 2026-11-30
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: A
autonomy_s3: A
autonomy_s3_star: A
autonomy_s4: —
autonomy_s5: —
---

# Pi Go

## Review boundary

- System in focus: The shipped pi-go CLI/TUI coding runtime, including the planned /run workflow and its child processes.
- Purpose and identity: Investigate and implement repository changes with model-directed tools and bounded multi-agent delivery.
- Relevant environment: Local repository and Git worktrees, supported model providers, toolchain and optionally configured integrations.
- Standard-distribution boundary: Native CLI and TUI, ADK execution, native tools, bundled subagent roles and operator-invoked plan and run workflow.
- Credited operating / distribution surfaces: Normal CLI turns, TUI /run, role-specific process spawning, worktree and gate handling, memory and packaged skill commands.
- Adjacent first-party surfaces excluded from ownership: External model services, external child CLI internals, benchmarks, repository contributor and CI practices, and arbitrary extensions.
- First-party operating / deployment modes considered: Interactive and headless coding, ad hoc child delegation, and the TUI's bundled multi-slice /run path.
- Recursion level: One requested coding delivery run including its root/coordinator, worker slices and independent review.
- Reviewed revision: 660b916773cf40e96b384ac8fccaccaf5ae68e7c
- Observation date: 2026-11-30
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The Go CLI builds an ADK LLM agent and runner. The TUI can dispatch a coordinator with an implementation plan. The coordinator delegates slices to separate processes, reads results, and commissions a code reviewer. The run verifies worktree gates, completion and a reviewer verdict before merging or retrying. [ADK runner and configuration](https://github.com/dimetron/pi-go/blob/660b916773cf40e96b384ac8fccaccaf5ae68e7c/internal/agent/agent.go#L503-L560) · [Coordinator worker and reviewer roles](https://github.com/dimetron/pi-go/blob/660b916773cf40e96b384ac8fccaccaf5ae68e7c/internal/tui/run.go#L230-L296) · [Verdict-controlled return](https://github.com/dimetron/pi-go/blob/660b916773cf40e96b384ac8fccaccaf5ae68e7c/internal/tui/run.go#L953-L1007) · [Worker lifecycle](https://github.com/dimetron/pi-go/blob/660b916773cf40e96b384ac8fccaccaf5ae68e7c/internal/subagent/orchestrator.go#L417-L531)

## Operational model

Coding agents choose source reads, edits, checks and responses. In the planned delivery mode, each delegated slice has operational scope and a corrective return path. The UI, Git worktrees, role-specific tool bounds and test gates support those choices.

## S1 — Operations

- State: A
- Function: Produce and validate repository work using the model tool loop.
- Disturbance / variety regulated: Unknown source state and changing file/test observations.
- Decisive decision or feedback right: Select operational tools and next implementation steps from observations.
- Decision owner: The shipped coding model and, for a delegated slice, its worker model.
- Supporting / enforcement mechanisms: ADK runner, session service and first-party CLI tools.
- Closure path: Tool outcomes return to the runner and inform subsequent actions and the response.
- Boundary reachability: The installed runtime constructs the LLM agent with tools and the planned run invokes worker roles.
- Why this is / is not agent-owned: Models determine the work and its next actions.
- Evidence: [ADK runner and configuration](https://github.com/dimetron/pi-go/blob/660b916773cf40e96b384ac8fccaccaf5ae68e7c/internal/agent/agent.go#L503-L560) · [Coordinator worker and reviewer roles](https://github.com/dimetron/pi-go/blob/660b916773cf40e96b384ac8fccaccaf5ae68e7c/internal/tui/run.go#L230-L296) · [Run flow](https://github.com/dimetron/pi-go/blob/660b916773cf40e96b384ac8fccaccaf5ae68e7c/ARCHITECTURE.md#L181-L215)
- Basis: explicit
- Confidence: high
- Caveats: Actual results depend on configured model and tools.

## S2 — Coordination

- State: A
- Function: Keep multiple worker slices from interfering in a shared delivery run.
- Disturbance / variety regulated: Overlapping file edits and more concurrent child commitments than the process can execute.
- Decisive decision or feedback right: Choose which slices can overlap and split the actual file ownership and briefs accordingly.
- Decision owner: The run coordinator agent.
- Supporting / enforcement mechanisms: Plan annotations, process pool, scoped briefs and part-specific checks.
- Closure path: Dispatch order and scopes constrain each worker. Conflicts or failed checks return concrete fix briefs to later workers.
- Boundary reachability: The bundled /run coordinator receives these disjointness rules and can choose single or parallel dispatch.
- Why this is / is not agent-owned: The agent interprets scope and decides if concurrently executing teams would interfere.
- Evidence: [Coordinator worker and reviewer roles](https://github.com/dimetron/pi-go/blob/660b916773cf40e96b384ac8fccaccaf5ae68e7c/internal/tui/run.go#L230-L296) · [Child spawning modes](https://github.com/dimetron/pi-go/blob/660b916773cf40e96b384ac8fccaccaf5ae68e7c/internal/tools/subagent.go#L122-L142) · [Worker lifecycle](https://github.com/dimetron/pi-go/blob/660b916773cf40e96b384ac8fccaccaf5ae68e7c/internal/subagent/orchestrator.go#L417-L531)
- Basis: structural
- Confidence: moderate
- Caveats: The disjointness rule depends on the coordinator's interpretation and starts with a safe serial fallback.
- Distinct S1 units: Separate autonomous workers tasked with independently verified implementation slices.
- Inter-S1 disturbance: Shared-worktree concurrent writers may touch the same files, or child batches may exceed available concurrency.
- Attenuating coordination relation: The coordinator checks plan safety, disjoint file sets and process capacity, and scopes each worker brief or serializes dispatch.
- Feedback into subsequent S1 behaviour: Workers get the selected schedule and file boundaries. Verification failures are converted to targeted corrective briefs.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The run-specific dispatch decision explicitly regulates overlapping write scope and concurrent workload between distinct workers.

## S3 — Inside-and-now control

- State: A
- Function: Regulate current outstanding delivery commitments for the whole run.
- Disturbance / variety regulated: Failed slices, incomplete checklist, contradictory completion evidence and exhausted retries.
- Decisive decision or feedback right: Commit worker capacity to remaining slices or correction and decide whether work needs another corrective cycle.
- Decision owner: Coordinator agent for dispatch and corrective commitments, with the run state machine enforcing the integration contract.
- Supporting / enforcement mechanisms: Run transcript, plan checklist, gates and bounded retry/merge state machine.
- Closure path: The coordinator sends corrective briefs and changes work allocations. The state machine retries or blocks merging on unresolved completion evidence.
- Boundary reachability: The supported /run workflow injects the coordinator contract and consumes its verdict and checklist.
- Why this is / is not agent-owned: The coordinator owns allocation and what corrective work is commissioned. The TUI applies prespecified acceptance and retry thresholds.
- Evidence: [Coordinator worker and reviewer roles](https://github.com/dimetron/pi-go/blob/660b916773cf40e96b384ac8fccaccaf5ae68e7c/internal/tui/run.go#L230-L296) · [Verdict-controlled return](https://github.com/dimetron/pi-go/blob/660b916773cf40e96b384ac8fccaccaf5ae68e7c/internal/tui/run.go#L953-L1007)
- Basis: structural
- Confidence: moderate
- Caveats: This state is scoped to the planned run; user start and cancel controls do not establish a separate whole-run allocation mode.
- Whole-system current view: The coordinator uses the active plan with all slices, actual verification outcomes and the independent verdict. The run tracks remaining checklist items and retry state.
- Current-control decision scope: Dispatch, reassign corrective work, and resume unfinished run commitments before integration.

## S3* — Complementary audit

- State: A
- Function: Independently scrutinize the coordinator's claim of done work using the worktree diff and stated criteria.
- Disturbance / variety regulated: A build or ticked checklist can conceal missing or incomplete implementation.
- Decisive decision or feedback right: Judge each criterion directly and return a review verdict that governs rerun or landing.
- Decision owner: The separately spawned code-reviewer model owns the judgment.
- Supporting / enforcement mechanisms: Separate process/context, scoped review prompt, source/diff access and parsed verdict gate.
- Closure path: FAIL triggers correction and repeated review. PASS and a complete checklist allow the separate merge gate.
- Boundary reachability: The standard /run prompt dispatches the named code-reviewer role before the runtime accepts a pass.
- Why this is / is not agent-owned: The reviewer interprets direct worktree evidence and supplies a decision the controller acts on.
- Evidence: [Coordinator worker and reviewer roles](https://github.com/dimetron/pi-go/blob/660b916773cf40e96b384ac8fccaccaf5ae68e7c/internal/tui/run.go#L230-L296) · [Verdict-controlled return](https://github.com/dimetron/pi-go/blob/660b916773cf40e96b384ac8fccaccaf5ae68e7c/internal/tui/run.go#L953-L1007) · [Child spawning modes](https://github.com/dimetron/pi-go/blob/660b916773cf40e96b384ac8fccaccaf5ae68e7c/internal/tools/subagent.go#L122-L142)
- Basis: structural
- Confidence: moderate
- Caveats: The coordinator relays the reviewer verdict in text. The controller does not cryptographically attest that the verdict was relayed faithfully.
- Claim being audited: The implementation satisfies the run's independently stated Done Criteria.
- Ordinary reporting path: Worker reports, coordinator checklist and routine build/test output.
- Complementary access path: A reviewer reads the actual working-tree diff and nearby source under the explicit Done Criteria.
- Independence boundary: A dedicated reviewer child process with a separate task/context and evidence access, distinct from producing workers.
- Who acts on findings: Coordinator dispatches fixes and /run blocks merging or starts another cycle.

## S4 — Outside-and-then intelligence

- State: —
- Function: No material outside-and-then adaptation loop established.
- Disturbance / variety regulated: Prospective changes in project needs, model/tool capabilities and operating practices.
- Decisive decision or feedback right: No observed authority deciding among prospective system capability adaptations grounded in external change.
- Decision owner: No evidenced adaptation owner.
- Supporting / enforcement mechanisms: Project and conversation memory, skill authoring, current implementation planning and configurable models.
- Closure path: Retrieved context informs turns. An operator can request a skill, but the capability proposal is prompted locally.
- Boundary reachability: Palace and the interactive skill creator are shipped first-party operations.
- Why this is / is not agent-owned: Their evidenced paths preserve operational context or author a user-specified resource.
- Evidence: [Memory context lifecycle](https://github.com/dimetron/pi-go/blob/660b916773cf40e96b384ac8fccaccaf5ae68e7c/ARCHITECTURE.md#L802-L851) · [Shipped skill creation](https://github.com/dimetron/pi-go/blob/660b916773cf40e96b384ac8fccaccaf5ae68e7c/internal/tui/create_skill.go#L97-L223) · [Planning workflow](https://github.com/dimetron/pi-go/blob/660b916773cf40e96b384ac8fccaccaf5ae68e7c/internal/sop/pdd_default.go#L61-L103)
- Basis: structural
- Confidence: moderate
- Caveats: The generic skill authoring surface can support a future adaptation workflow.

### Absence scope

- Surfaces inspected: Palace memory, user-driven skill creation, provider/model controls and planning.
- Plausible first-party paths checked: Changing-environment sensing, prospective alternatives and return of the selected adaptation to current run control.
- Why no material first-party path remains: The reviewed paths supply context memory, commanded skill editing or work planning. A first-party external-future assessment and adoption loop was not traced.

## S5 — Policy and identity

- State: —
- Function: No material ultimate-policy closure at the coding run boundary.
- Disturbance / variety regulated: Identity-level conflict about purpose, acceptable modes or override authority.
- Decisive decision or feedback right: No traced dynamic return of an authoritative identity or ultimate-policy decision.
- Decision owner: No evidenced ultimate-policy loop.
- Supporting / enforcement mechanisms: Static role contracts, explicit user confirmations and bundled workflow rules.
- Closure path: They govern individual operations and the run's predefined integration path.
- Boundary reachability: TUI prompts and workflow constraints are shipped.
- Why this is / is not agent-owned: Task planning and gate authority are operationally scoped.
- Evidence: [Coordinator worker and reviewer roles](https://github.com/dimetron/pi-go/blob/660b916773cf40e96b384ac8fccaccaf5ae68e7c/internal/tui/run.go#L230-L296) · [Verdict-controlled return](https://github.com/dimetron/pi-go/blob/660b916773cf40e96b384ac8fccaccaf5ae68e7c/internal/tui/run.go#L953-L1007) · [Plan approval](https://github.com/dimetron/pi-go/blob/660b916773cf40e96b384ac8fccaccaf5ae68e7c/internal/sop/pdd_default.go#L6-L36)
- Basis: structural
- Confidence: moderate
- Caveats: Repository maintainers and host governance are external to the assessed run.

### Absence scope

- Surfaces inspected: Role prompt, approval gates, CLI/TUI and plan/run policies.
- Plausible first-party paths checked: Resolution of an identity-level tension, escalation to legitimate parent and decision returned to runtime governance.
- Why no material first-party path remains: The implemented gates close plans, tools and integration. They do not enact identity-level dispute resolution or policy replacement.

## Recursion

Worker and reviewer model processes operate below the selected delivery recursion. A standalone child or ordinary CLI turn is a narrower cell.

## Variety and escalation

Tool scope, worktrees, pool and gates bound predictable disturbances. The coordinator selects scoped corrective work, and an exhausted run preserves evidence and stops.

## Evidence gaps

Source inspection only. No live provider, worktree integration run or independently executed semantic audit was performed. Role-aligned prompts are evidence of an available path, while observed obedience and outcome reliability require execution evidence.
