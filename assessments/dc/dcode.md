---
harness_id: dcode
project_name: DCode
repository: https://github.com/dikaofcx/dcode
review_ref: a28f4c907ac4cf999aa24909f461d24e98bf2a91
reviewed_at: 2026-11-28
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: A
autonomy_s3: —
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---

# DCode

## Review boundary

- System in focus: A DCode workspace session, including native delegated workers and shipped CLI entry points for that workspace.
- Purpose and identity: Carry out software changes and investigations through a local coding agent.
- Relevant environment: The checkout, Git, model providers, tool processes, and the local operator.
- Standard-distribution boundary: Rust agent, CLI/TUI, SDK/daemon and integrated tool/worktree paths in the pinned workspace.
- Credited operating / distribution surfaces: The native session loop, tool observations, parallel read-only workers and isolated write-capable delegation. The review command, operator commands, and updater are inspected at their own boundaries.
- Adjacent first-party surfaces excluded from ownership: Scripted benchmark and CI are separate evaluation and development activities. External MCP/LSP servers and inference providers supply capabilities without owning the assessed loop.
- First-party operating / deployment modes considered: Terminal and headless workspace runs, optional model-directed delegation, and shipped CLI/daemon controls.
- Recursion level: One workspace coding session plus its delegated operating units.
- Reviewed revision: a28f4c907ac4cf999aa24909f461d24e98bf2a91
- Observation date: 2026-11-28
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The CLI composes a provider transport and Rust Agent. The agent sends conversation history and tool schemas, routes selected calls through policy and tools, then appends observations for the next model turn. Worker creation builds a separate agent with a narrowed tool surface. Scripted eval, local telemetry, and release maintenance have separate entry points.

## Operational model

The primary S1 produces workspace changes and explanations. A delegated worker can carry out a bounded investigation or a Git-worktree change with its own model loop. The originating session decides whether to delegate and how to use its result.

## S1 — Operations

- State: A
- Function: Model-directed execution of local coding work.
- Disturbance / variety regulated: Changing workspace state, tool errors and incomplete task results.
- Decisive decision or feedback right: Choose the next workspace action and decide when to finish the response.
- Decision owner: The session agent under configured restrictions.
- Supporting / enforcement mechanisms: Native agent loop, approval hooks, tool registry and workspace context.
- Closure path: Tool outcomes enter conversation history by call ID; inference resumes or returns a final response.
- Boundary reachability: The CLI constructs Agent with an HTTP transport and invokes the same run loop used by worker agents.
- Why this is / is not agent-owned: The provider supplies inference, while the shipped session selects and closes the operational action loop.
- Evidence: [src/main.rs](https://github.com/dikaofcx/dcode/blob/a28f4c907ac4cf999aa24909f461d24e98bf2a91/src/main.rs#L726-L741), [crates/dcode-agent/src/lib.rs](https://github.com/dikaofcx/dcode/blob/a28f4c907ac4cf999aa24909f461d24e98bf2a91/crates/dcode-agent/src/lib.rs#L618-L651), [crates/dcode-agent/src/lib.rs](https://github.com/dikaofcx/dcode/blob/a28f4c907ac4cf999aa24909f461d24e98bf2a91/crates/dcode-agent/src/lib.rs#L701-L734)
- Basis: Structural inspection of the frozen first-party source.
- Confidence: high
- Caveats: Configured permission and approval can prevent particular actions.

## S2 — Coordination

- State: A
- Function: Limit inter-agent workspace interference during delegated coding.
- Disturbance / variety regulated: A delegated worker's changes in the originating workspace could overwrite or mix with the primary agent's work.
- Decisive decision or feedback right: The primary agent chooses shared read-only investigation or isolated write-capable work, then decides how to use the returned diff.
- Decision owner: The primary session's model.
- Supporting / enforcement mechanisms: A narrowed child tool profile and Git worktree, with synchronous result collection.
- Closure path: The worktree, branch, diff and outcome enter the originating agent's tool history. The main workspace is left available for subsequent parent actions.
- Boundary reachability: The run loop publishes and dispatches delegate, creating a real child agent on the selected mode.
- Why this is / is not agent-owned: The mode choice and interpretation of the result are model-owned. Worktree creation and tool gating enforce the selected boundary.
- Evidence: [crates/dcode-agent/src/lib.rs](https://github.com/dikaofcx/dcode/blob/a28f4c907ac4cf999aa24909f461d24e98bf2a91/crates/dcode-agent/src/lib.rs#L718-L734), [crates/dcode-agent/src/lib.rs](https://github.com/dikaofcx/dcode/blob/a28f4c907ac4cf999aa24909f461d24e98bf2a91/crates/dcode-agent/src/lib.rs#L744-L780), [crates/dcode-agent/src/lib.rs](https://github.com/dikaofcx/dcode/blob/a28f4c907ac4cf999aa24909f461d24e98bf2a91/crates/dcode-agent/src/lib.rs#L820-L885)
- Basis: Structural inspection of the frozen first-party source.
- Confidence: medium
- Caveats: This applies to the shipped delegate/worktree mode. Ordinary parallel investigations use the restricted shared workspace path.
- Distinct S1 units: The primary workspace coding agent and its separately instantiated delegated coding worker.
- Inter-S1 disturbance: Changes from a child that can write could mix with the parent workspace's pending changes.
- Attenuating coordination relation: Shared-workspace children are read-only by default. The isolation option puts write-capable work in its own worktree and returns a separate diff.
- Feedback into subsequent S1 behaviour: The parent sees that isolated worktree and diff in subsequent model input before choosing further actions.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The delegated unit's write authority depends on separation of Git workspaces, which contains the specific editing conflict.

## S3 — Inside-and-now control

- State: —
- Function: Whole-session current control.
- Disturbance / variety regulated: Current worker commitments and resource contention.
- Decisive decision or feedback right: No distinct portfolio-level current-control right identified.
- Decision owner: The originating agent owns local task decomposition. The operator controls its session and individual approvals.
- Supporting / enforcement mechanisms: Bounded child steps, chunked parallel dispatch, cancellation and local policy.
- Closure path: Worker summaries return at completion to the requesting operation.
- Boundary reachability: The inspected run and delegation paths are standard shipped features.
- Why this is / is not agent-owned: The owner chooses individual delegation and tool actions, with no current whole-worker intervention path shown.
- Evidence: [crates/dcode-agent/src/lib.rs](https://github.com/dikaofcx/dcode/blob/a28f4c907ac4cf999aa24909f461d24e98bf2a91/crates/dcode-agent/src/lib.rs#L744-L780), [crates/dcode-agent/src/lib.rs](https://github.com/dikaofcx/dcode/blob/a28f4c907ac4cf999aa24909f461d24e98bf2a91/crates/dcode-agent/src/lib.rs#L888-L935), [crates/dcode-agent/src/lib.rs](https://github.com/dikaofcx/dcode/blob/a28f4c907ac4cf999aa24909f461d24e98bf2a91/crates/dcode-agent/src/lib.rs#L985-L1013)
- Basis: Structural inspection of the frozen first-party source.
- Confidence: medium
- Caveats: No independent worker portfolio or standing governance arrangement is credited.

### Absence scope

- Surfaces inspected: Native delegate and parallel branches, worker restrictions and session intervention.
- Plausible first-party paths checked: Live worker inventory and authority to reallocate, replace or reprioritize ongoing work across the session's agents.
- Why no material first-party path remains: The parent blocks awaiting a delegated result or batch, while operator approvals and interrupts apply to the session's ordinary operation.

## S3* — Complementary audit

- State: —
- Function: Complementary audit of an operational outcome.
- Disturbance / variety regulated: A success report can diverge from the actual checkout.
- Decisive decision or feedback right: No closed audit-to-corrective-control path identified.
- Decision owner: An operator may explicitly start a fresh diff review. The productive session owns its ordinary tests and tool results.
- Supporting / enforcement mechanisms: The review subcommand reads a Git diff and runs a fresh CLI agent. The scripted harness executes supplied evaluation suites.
- Closure path: The standalone report prints to its caller. The producer loop does not dispatch, receive or act on the review as an installed audit relation.
- Boundary reachability: The review and evaluation entry points are shipped but are separate from the coding run.
- Why this is / is not agent-owned: The audit candidate has complementary raw input. A decision and corrective return at the declared session recursion are unestablished.
- Evidence: [src/main.rs](https://github.com/dikaofcx/dcode/blob/a28f4c907ac4cf999aa24909f461d24e98bf2a91/src/main.rs#L708-L746), [src/main.rs](https://github.com/dikaofcx/dcode/blob/a28f4c907ac4cf999aa24909f461d24e98bf2a91/src/main.rs#L831-L869), [crates/dcode-agent/src/lib.rs](https://github.com/dikaofcx/dcode/blob/a28f4c907ac4cf999aa24909f461d24e98bf2a91/crates/dcode-agent/src/lib.rs#L718-L734)
- Basis: Structural inspection of the frozen first-party source.
- Confidence: medium
- Caveats: An external process could use the CLI output in a separately designed audit workflow.

### Absence scope

- Surfaces inspected: Diff review subcommand, scripted harness and ordinary tool feedback.
- Plausible first-party paths checked: Fresh reviewer using raw artifacts whose judgment is tied to the originating run and returned to its operational control.
- Why no material first-party path remains: The shipped review prints an independently requested response, while evaluation reports concern separate scripted runs. Neither closes follow-up control in the assessed session.

## S4 — Outside-and-then intelligence

- State: —
- Function: Prospective adaptation of operational capability.
- Disturbance / variety regulated: Changes in models, dependencies or software releases.
- Decisive decision or feedback right: No runtime path identified that evaluates prospective options for the session and closes an adaptation choice.
- Decision owner: An operator can change the model or install an upstream release.
- Supporting / enforcement mechanisms: Provider switch, local configuration, release lookup and binary installer.
- Closure path: A provider choice reconfigures model use. Binary maintenance replaces the installed program through its own command.
- Boundary reachability: Both surfaces are accessible through the shipped CLI.
- Why this is / is not agent-owned: Selecting a named provider and installing a version implement a choice; the runtime does not develop or assess options against future operational needs.
- Evidence: [src/main.rs](https://github.com/dikaofcx/dcode/blob/a28f4c907ac4cf999aa24909f461d24e98bf2a91/src/main.rs#L457-L485), [src/main.rs](https://github.com/dikaofcx/dcode/blob/a28f4c907ac4cf999aa24909f461d24e98bf2a91/src/main.rs#L795-L829), [crates/dcode-update/src/lib.rs](https://github.com/dikaofcx/dcode/blob/a28f4c907ac4cf999aa24909f461d24e98bf2a91/crates/dcode-update/src/lib.rs#L123-L151)
- Basis: Structural inspection of the frozen first-party source.
- Confidence: medium
- Caveats: Operator reasoning outside the product is beyond this workspace recursion.

### Absence scope

- Surfaces inspected: Model switch, release check/install and session planning.
- Plausible first-party paths checked: External sensing followed by adaptation alternatives and feedback into current operational capability.
- Why no material first-party path remains: Local planning optimizes the immediate task. Model choice is supplied by the caller, while binary maintenance compares versions and installs the requested release.

## S5 — Policy and identity

- State: —
- Function: Identity and ultimate policy.
- Disturbance / variety regulated: Conflict over the workspace harness's governing purpose or ultimate authority.
- Decisive decision or feedback right: No identity-level decision and return path identified.
- Decision owner: The operator and software maintainers choose configuration and product defaults outside the session's decision structure.
- Supporting / enforcement mechanisms: Tool policy, approvals, instruction context and repository maintenance.
- Closure path: The agent is governed by supplied settings and decisions for individual calls.
- Boundary reachability: Local policy enforcement is shipped within the agent.
- Why this is / is not agent-owned: Agent discretion concerns workspace actions. Approval affects action scope without settling an ultimate-policy question.
- Evidence: [crates/dcode-agent/src/lib.rs](https://github.com/dikaofcx/dcode/blob/a28f4c907ac4cf999aa24909f461d24e98bf2a91/crates/dcode-agent/src/lib.rs#L808-L818), [crates/dcode-agent/src/lib.rs](https://github.com/dikaofcx/dcode/blob/a28f4c907ac4cf999aa24909f461d24e98bf2a91/crates/dcode-agent/src/lib.rs#L985-L1013), [src/main.rs](https://github.com/dikaofcx/dcode/blob/a28f4c907ac4cf999aa24909f461d24e98bf2a91/src/main.rs#L818-L829)
- Basis: Structural inspection of the frozen first-party source.
- Confidence: medium
- Caveats: Project governance is a separate recursion.

### Absence scope

- Surfaces inspected: Tool permission resolution, per-action approval and model/configuration controls.
- Plausible first-party paths checked: A function-specific route that escalates an actual identity or ultimate-policy matter to legitimate authority and applies its disposition.
- Why no material first-party path remains: These paths supply ordinary execution constraints and settings. The inspected runtime has no such governance dialogue.

## Recursion

Assessment stays at the workspace session and its native children. External providers and the project maintenance organization are outside this recursion.

## Variety and escalation

Errors and denied actions return to the originating model. An operator may allow or reject a gated operation. Worker limits and workspace isolation bound changes an individual agent can introduce.

## Evidence gaps

Static review at the frozen SHA. No model-backed runtime trace was performed. The coordination claim concerns the installed isolation mode and does not require external merge automation.
