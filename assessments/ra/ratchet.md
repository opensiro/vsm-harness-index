---
harness_id: ratchet
project_name: Ratchet
repository: https://github.com/manobhisriram/Ratchet
review_ref: fc0bcf1ffba4c59163b22872d9b00edfcec6244b
reviewed_at: 2026-12-12
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: —
autonomy_s3: P
autonomy_s3_star: C
autonomy_s4: P
autonomy_s5: P
---
# Ratchet

## Review boundary

- System in focus: One Ratchet workspace with its Agent API, local operator CLI, versioned spec, journal and configured domain.
- Purpose and identity: Execute tool-bearing tasks with durable effects and change harness capability through evidence-backed spec versions.
- Relevant environment: Model provider, domain tasks and external effect stores, tool adapters and local operator.
- Standard-distribution boundary: Installed package and CLI, including domain hooks, effect recovery and the shipped improvement workflow.
- Credited operating / distribution surfaces: Agent.run/resume, status-check and effect resolution contracts, workspace operator CLI, validation and spec adoption.
- Adjacent first-party surfaces excluded from ownership: Benchmark result claims, CI and release controls. Sample domains illustrate adapter binding without proving production performance.
- First-party operating / deployment modes considered: Local SDK and native CLI, supervised recovery, comparative replay and parent-approved spec adoption.
- Recursion level: A workspace with its task runs. Domain services and governance beyond the workspace are external.
- Reviewed revision: fc0bcf1ffba4c59163b22872d9b00edfcec6244b
- Observation date: 2026-12-12
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Agent calls a selected model and executes registered tools through policy, bounded budgets and a durable journal. The CLI starts and resumes domain runs, exposes pending effects and approvals, and runs an offline evidence workflow that stores change proposals separately from the active spec. [src/ratchet/core/agent.py:238-307](https://github.com/manobhisriram/Ratchet/blob/fc0bcf1ffba4c59163b22872d9b00edfcec6244b/src/ratchet/core/agent.py#L238-L307) [src/ratchet/cli/main.py:220-239](https://github.com/manobhisriram/Ratchet/blob/fc0bcf1ffba4c59163b22872d9b00edfcec6244b/src/ratchet/cli/main.py#L220-L239) [src/ratchet/cli/main.py:242-278](https://github.com/manobhisriram/Ratchet/blob/fc0bcf1ffba4c59163b22872d9b00edfcec6244b/src/ratchet/cli/main.py#L242-L278) [src/ratchet/workspace.py:90-138](https://github.com/manobhisriram/Ratchet/blob/fc0bcf1ffba4c59163b22872d9b00edfcec6244b/src/ratchet/workspace.py#L90-L138) [src/ratchet/improve/loop.py:94-125](https://github.com/manobhisriram/Ratchet/blob/fc0bcf1ffba4c59163b22872d9b00edfcec6244b/src/ratchet/improve/loop.py#L94-L125)

## Operational model

Operational cells are individual runs. The model chooses ordinary domain operations while the harness enforces versions, resource limits and approval requirements. Ambiguous irreversible effects return through a separate status observation or operator resolution. New work consumes the active spec.

## S1 — Operations

- State: A
- Function: Complete configured domain tasks through model-directed tool actions.
- Disturbance / variety regulated: Task demand, domain state, failures and resumption after interruption.
- Decisive decision or feedback right: Select and parameterize the next registered action or return a task result.
- Decision owner: The model executing in Agent.
- Supporting / enforcement mechanisms: Tool schema and policy, budgets, recorded intents, idempotency and history.
- Closure path: Agent appends tool outcomes into message history and asks the model for its next decision. Durable terminal state survives interruption.
- Why this is / is not agent-owned: The model owns ordinary task decisions. Tool effects subject to policy can require separate approval.
- Boundary reachability: First-party Agent.run and Agent.resume are callable directly and wired to native task commands with configured domain tools.
- Evidence: [src/ratchet/cli/main.py:220-239](https://github.com/manobhisriram/Ratchet/blob/fc0bcf1ffba4c59163b22872d9b00edfcec6244b/src/ratchet/cli/main.py#L220-L239) [src/ratchet/core/agent.py:238-307](https://github.com/manobhisriram/Ratchet/blob/fc0bcf1ffba4c59163b22872d9b00edfcec6244b/src/ratchet/core/agent.py#L238-L307) [src/ratchet/core/agent.py:379-437](https://github.com/manobhisriram/Ratchet/blob/fc0bcf1ffba4c59163b22872d9b00edfcec6244b/src/ratchet/core/agent.py#L379-L437) [src/ratchet/core/agent.py:465-510](https://github.com/manobhisriram/Ratchet/blob/fc0bcf1ffba4c59163b22872d9b00edfcec6244b/src/ratchet/core/agent.py#L465-L510)
- Basis: structural
- Confidence: high
- Caveats: Implementation supports configurable models and domain adapters. No live provider or real domain service was used.

## S2 — Coordination

- State: —
- Function: Resolve interference among separately operating task runs.
- Disturbance / variety regulated: Independent runs may touch common domain resources, while one run may be interrupted during a tool effect.
- Decisive decision or feedback right: Choose a cross-run conflict resolution and route it into the affected runs.
- Decision owner: No coordination owner established.
- Supporting / enforcement mechanisms: SQLite journaling, run-local history and run/step-specific effect identity.
- Closure path: Effect reconciliation restarts or continues the affected run. It does not negotiate or reconcile work among runs.
- Why this is / is not agent-owned: Agent context and policy operate on one run at a time.
- Evidence: [src/ratchet/core/agent.py:238-247](https://github.com/manobhisriram/Ratchet/blob/fc0bcf1ffba4c59163b22872d9b00edfcec6244b/src/ratchet/core/agent.py#L238-L247) [src/ratchet/core/agent.py:432-471](https://github.com/manobhisriram/Ratchet/blob/fc0bcf1ffba4c59163b22872d9b00edfcec6244b/src/ratchet/core/agent.py#L432-L471) [src/ratchet/journal/store.py:326-355](https://github.com/manobhisriram/Ratchet/blob/fc0bcf1ffba4c59163b22872d9b00edfcec6244b/src/ratchet/journal/store.py#L326-L355) [src/ratchet/cli/main.py:228-237](https://github.com/manobhisriram/Ratchet/blob/fc0bcf1ffba4c59163b22872d9b00edfcec6244b/src/ratchet/cli/main.py#L228-L237)
- Basis: structural
- Confidence: high
- Caveats: Domain service rules can independently serialize business changes outside the Ratchet coordination boundary.

### Absence scope

- Surfaces inspected: Run model, effect intents, domain initialization and workspace run records.
- Plausible first-party paths checked: Cross-run collisions, effect identity and database constraint mechanisms.
- Why no material first-party path remains: The ledger distinguishes retries of one intent. No supplied relation coordinates competing operational commitments between runs.

## S3 — Inside-and-now control

- State: P
- Function: Supervise interrupted and pending commitments across the workspace.
- Disturbance / variety regulated: Paused work, unresolved domain effects and runs needing recovery compete for operator attention.
- Decisive decision or feedback right: Select which pending commitment to release, deny or resume after reviewing the state of the workspace.
- Decision owner: The workspace operator.
- Supporting / enforcement mechanisms: Run inventory, pending approval and effect queues, stored decisions, pinned resume state and status receipts.
- Closure path: The operator inspects runs and outstanding commitments, returns a decision and selects the run to resume. A pending action stays paused until the captured decision permits continuation or returns a rejection result.
- Why this is / is not agent-owned: The model decides ordinary steps, while the parent can resolve current commitments across the workspace.
- Whole-system current view: The run list reports current status, pinned spec, task and reason across the workspace. Its operator can inspect all pending approvals and recorded effects.
- Current-control decision scope: Decide which interrupted or paused work to authorize and resume, with control over whether the original proposed domain action remains live.
- Boundary reachability: The native CLI shares the same journal with the task runner and resume path.
- Evidence: [src/ratchet/cli/main.py:242-297](https://github.com/manobhisriram/Ratchet/blob/fc0bcf1ffba4c59163b22872d9b00edfcec6244b/src/ratchet/cli/main.py#L242-L297) [src/ratchet/cli/main.py:301-359](https://github.com/manobhisriram/Ratchet/blob/fc0bcf1ffba4c59163b22872d9b00edfcec6244b/src/ratchet/cli/main.py#L301-L359) [src/ratchet/cli/main.py:362-403](https://github.com/manobhisriram/Ratchet/blob/fc0bcf1ffba4c59163b22872d9b00edfcec6244b/src/ratchet/cli/main.py#L362-L403) [src/ratchet/core/agent.py:411-430](https://github.com/manobhisriram/Ratchet/blob/fc0bcf1ffba4c59163b22872d9b00edfcec6244b/src/ratchet/core/agent.py#L411-L430) [src/ratchet/core/agent.py:473-510](https://github.com/manobhisriram/Ratchet/blob/fc0bcf1ffba4c59163b22872d9b00edfcec6244b/src/ratchet/core/agent.py#L473-L510)
- Basis: structural
- Confidence: high
- Caveats: The decisive parent step is supervision and resumption across the workspace. A per-tool limit or automatic retry is not counted.

## S3* — Complementary audit

- State: C
- Function: Verify an interrupted irreversible effect through complementary access to the actual domain state.
- Disturbance / variety regulated: The ordinary effect ledger records intent but has no trustworthy completed result.
- Decisive decision or feedback right: Determine whether the keyed effect actually happened before deciding how the run can continue.
- Decision owner: A configured domain status checker supplies the direct observation. Without it, an operator checks the domain and records the finding.
- Supporting / enforcement mechanisms: A status-check contract tied to the effect key, independent read from the domain, escalated unknown state and resume handling.
- Closure path: A verified completed effect returns the recorded domain result to the task. A verified absent effect permits re-execution. Unknown observations can escalate.
- Why this is / is not agent-owned: The native recovery path calls a function-specific adapter. The ordinary task model cannot declare an ambiguous effect completed.
- Claim being audited: Whether the external irreversible operation keyed by the journal intent already took effect.
- Ordinary reporting path: The tool invocation and journaled tool result, which may be interrupted after the external write.
- Complementary access path: A separately invoked status lookup in the domain's actual effect data using the stored effect key, or the explicit operator external check on escalation.
- Independence boundary: The finding is acquired from external state through the status reader or the operator. It is not inferred from the task model's text or the intent record.
- Who acts on findings: The resumed runtime consumes the finding and confirms prior action or permits a fresh attempt. The operator owns exceptional resolutions without a checker.
- Boundary reachability: Agent.resume reaches the effect-specific callback. Status-check binding is part of the tool contract, with first-party domain examples and a built-in fallback decision route.
- Evidence: [src/ratchet/core/agent.py:473-510](https://github.com/manobhisriram/Ratchet/blob/fc0bcf1ffba4c59163b22872d9b00edfcec6244b/src/ratchet/core/agent.py#L473-L510) [src/ratchet/tools/base.py:112-136](https://github.com/manobhisriram/Ratchet/blob/fc0bcf1ffba4c59163b22872d9b00edfcec6244b/src/ratchet/tools/base.py#L112-L136) [src/ratchet/examples/shopdesk/tools.py:93-117](https://github.com/manobhisriram/Ratchet/blob/fc0bcf1ffba4c59163b22872d9b00edfcec6244b/src/ratchet/examples/shopdesk/tools.py#L93-L117) [src/ratchet/examples/shopdesk/tools.py:159-178](https://github.com/manobhisriram/Ratchet/blob/fc0bcf1ffba4c59163b22872d9b00edfcec6244b/src/ratchet/examples/shopdesk/tools.py#L159-L178) [src/ratchet/cli/main.py:380-403](https://github.com/manobhisriram/Ratchet/blob/fc0bcf1ffba4c59163b22872d9b00edfcec6244b/src/ratchet/cli/main.py#L380-L403)
- Basis: structural
- Confidence: high
- Caveats: The claim covers uncertain irreversible effects. General task-quality audit and a production deployment of each adapter are outside this evidence.

## S4 — Outside-and-then intelligence

- State: P
- Function: Adapt a workspace's future task capability with tested changes to its declarative harness spec.
- Disturbance / variety regulated: A domain task distribution yields failures or operational costs under the current version.
- Decisive decision or feedback right: Choose which validated alternative spec to adopt for future runs.
- Decision owner: The human operator who reads evidence and approves or rejects the candidate.
- Supporting / enforcement mechanisms: Failure clustering, proposer, replay comparison, safety lint, regression checks and versioned spec store.
- Closure path: Validated proposals return to the operator. Approval commits a new current version loaded by subsequent starts.
- Why this is / is not agent-owned: The model can propose and the gates can reject candidates. The return into capability requires a distinct parent decision.
- External distinction: Domain benchmark tasks and recorded environment responses represent demand and effects outside the decision loop.
- Future / prospective distinction: Train failures generate alternatives that are tested on a separate validation split before affecting future operation.
- Adaptation option generated: A typed policy, instructions or execution spec change plus measured candidate comparison.
- Path back into current capability / S3: Approval commits the selected spec and changes the version chosen by future native runs. Existing resumed runs keep their original spec.
- Boundary reachability: Native improve, review and approve work over workspace spec/proposal storage used by the task CLI.
- Evidence: [src/ratchet/improve/loop.py:94-125](https://github.com/manobhisriram/Ratchet/blob/fc0bcf1ffba4c59163b22872d9b00edfcec6244b/src/ratchet/improve/loop.py#L94-L125) [src/ratchet/improve/validate.py:130-181](https://github.com/manobhisriram/Ratchet/blob/fc0bcf1ffba4c59163b22872d9b00edfcec6244b/src/ratchet/improve/validate.py#L130-L181) [src/ratchet/improve/loop.py:174-221](https://github.com/manobhisriram/Ratchet/blob/fc0bcf1ffba4c59163b22872d9b00edfcec6244b/src/ratchet/improve/loop.py#L174-L221) [src/ratchet/cli/main.py:608-683](https://github.com/manobhisriram/Ratchet/blob/fc0bcf1ffba4c59163b22872d9b00edfcec6244b/src/ratchet/cli/main.py#L608-L683) [src/ratchet/cli/main.py:707-770](https://github.com/manobhisriram/Ratchet/blob/fc0bcf1ffba4c59163b22872d9b00edfcec6244b/src/ratchet/cli/main.py#L707-L770) [src/ratchet/workspace.py:133-138](https://github.com/manobhisriram/Ratchet/blob/fc0bcf1ffba4c59163b22872d9b00edfcec6244b/src/ratchet/workspace.py#L133-L138) [src/ratchet/cli/main.py:220-235](https://github.com/manobhisriram/Ratchet/blob/fc0bcf1ffba4c59163b22872d9b00edfcec6244b/src/ratchet/cli/main.py#L220-L235)
- Basis: structural
- Confidence: high
- Caveats: Replay validation estimates the declared task distribution. Held-out results are reports rather than an adoption criterion.

## S5 — Policy and identity

- State: P
- Function: Decide ultimate authority over what kinds of domain effects the workspace may commit and under which approval boundary.
- Disturbance / variety regulated: A proposed new operating policy can weaken the limits that the current workspace treats as mandatory.
- Decisive decision or feedback right: Resolve a contested policy change, including the reserved override of an automatically rejected policy change.
- Decision owner: The local workspace owner acting through the human approval/override route.
- Supporting / enforcement mechanisms: Typed policy proposals, safety linter, explicit override reason, immutable spec versions and policy enforcement.
- Closure path: A contested policy change is rejected by default. The operator may decide it using the explicit recorded override path, which commits a current spec enforced on subsequent runs.
- Why this is / is not agent-owned: The task model and proposer cannot activate policy. The first-party contract explicitly returns ultimate policy choice to the local workspace operator.
- Identity / ultimate-policy issue: Determine whether otherwise restricted tool effects are within the workspace's authority, rather than decide on a single action under existing rules.
- Ultimate authority in each claimed mode: The workspace owner controlling the approval CLI and spec store, with an explicit attributed reason for overriding the protective policy judgment.
- Return-to-operation path: The new version is made current. New runs load it and check each requested tool against its policy.
- Boundary reachability: SetPolicy is an actual supported typed change. The approval path re-lints and commits it, and the task runtime reads the workspace's current spec.
- Evidence: [src/ratchet/spec/changes.py:79-129](https://github.com/manobhisriram/Ratchet/blob/fc0bcf1ffba4c59163b22872d9b00edfcec6244b/src/ratchet/spec/changes.py#L79-L129) [src/ratchet/improve/loop.py:174-221](https://github.com/manobhisriram/Ratchet/blob/fc0bcf1ffba4c59163b22872d9b00edfcec6244b/src/ratchet/improve/loop.py#L174-L221) [src/ratchet/cli/main.py:737-770](https://github.com/manobhisriram/Ratchet/blob/fc0bcf1ffba4c59163b22872d9b00edfcec6244b/src/ratchet/cli/main.py#L737-L770) [src/ratchet/spec/store.py:58-85](https://github.com/manobhisriram/Ratchet/blob/fc0bcf1ffba4c59163b22872d9b00edfcec6244b/src/ratchet/spec/store.py#L58-L85) [src/ratchet/workspace.py:133-138](https://github.com/manobhisriram/Ratchet/blob/fc0bcf1ffba4c59163b22872d9b00edfcec6244b/src/ratchet/workspace.py#L133-L138) [src/ratchet/core/agent.py:395-430](https://github.com/manobhisriram/Ratchet/blob/fc0bcf1ffba4c59163b22872d9b00edfcec6244b/src/ratchet/core/agent.py#L395-L430)
- Basis: structural
- Confidence: high
- Caveats: This is local whole-workspace authority. The implementation attributes the operator's decision but does not establish a separate multi-user governance identity system.

## Distributed OSS parent arrangement

The operator holds local control, adoption and ultimate policy rights for a workspace. Repository maintainers are outside the assessed parent arrangement.

## Self-hosted and non-human modes

Normal run loops may run agent-owned inside configured policy. Current interventions and global policy/spec changes use the installed operator path.

## Recursion

A workspace contains task runs and versioned common capability. Individual retry decisions remain local to the run.

## Variety and escalation

Domain tools, persistent state and replay provide response variety. Ambiguous effects can escalate for external inspection, and proposed capability changes reach the operator with validation evidence.

## Evidence gaps

This is a static pinned-source assessment. Benchmark claims, production adapter behavior and separate reviewer independence were not empirically tested.
