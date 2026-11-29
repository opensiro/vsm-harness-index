---
harness_id: sigit-code
project_name: siGit Code
repository: https://github.com/getsigit/sigit
review_ref: a34c74e5279858972818a58d747d60d853f43557
reviewed_at: 2026-11-29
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

# siGit Code

## Review boundary

- System in focus: One siGit Code command-line or ACP coding session and its shipped subordinate tools.
- Purpose and identity: Resolve local coding work with on-device or configured cloud inference.
- Relevant environment: Developer workspace and terminal or an ACP editor client.
- Standard-distribution boundary: The shipped Rust CLI, including ACP transport and headless command. The SDK profile corroborates native tooling.
- Credited operating / distribution surfaces: Command-line distribution, local and cloud backends, native task and session tools, and operator controls in terminal and ACP.
- Adjacent first-party surfaces excluded from ownership: Separate desktop/mobile distributions, hosted Factory and Cloud service internals, contributor review configuration and CI.
- First-party operating / deployment modes considered: Interactive terminal, headless and ACP. Local and remotely hosted inference are interchangeable input providers at this boundary.
- Recursion level: One coding session within its workspace.
- Reviewed revision: a34c74e5279858972818a58d747d60d853f43557
- Observation date: 2026-11-29
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The executable runs an initial model request and then repeated rounds of workspace tool calls under the session permission mode. It persists session metadata and history and exposes terminal, headless and ACP entry points. The optional task tool starts a fresh, read-only research agent when a compatible backend is available.

## Operational model

The primary agent selects coding actions and consumes results. An eligible helper runs research operations through a constrained toolset and returns text. The operator can change the current session mode through the terminal or ACP.

## S1 — Operations

- State: A
- Function: Perform workspace coding from a user request.
- Disturbance / variety regulated: Task ambiguity, codebase state and execution results.
- Decisive decision or feedback right: Choose tools and continue or finish using their observations.
- Decision owner: Main siGit model-driven session.
- Supporting / enforcement mechanisms: Native tool dispatcher, permissions, persistence and inference backends.
- Closure path: Tool results are recorded and returned to the backend until a terminal response or bounded stop.
- Boundary reachability: The standard terminal, ACP and headless entry points invoke this loop.
- Why this is / is not agent-owned: The packaged agent selects concrete actions without constructor wiring.
- Evidence: [crates/cli/src/main.rs](https://github.com/getsigit/sigit/blob/a34c74e5279858972818a58d747d60d853f43557/crates/cli/src/main.rs#L3690-L3740), [crates/cli/src/main.rs](https://github.com/getsigit/sigit/blob/a34c74e5279858972818a58d747d60d853f43557/crates/cli/src/main.rs#L3824-L3853), [crates/cli/src/main.rs](https://github.com/getsigit/sigit/blob/a34c74e5279858972818a58d747d60d853f43557/crates/cli/src/main.rs#L4082-L4142), [crates/cli/src/headless.rs](https://github.com/getsigit/sigit/blob/a34c74e5279858972818a58d747d60d853f43557/crates/cli/src/headless.rs#L470-L594).
- Basis: structural
- Confidence: high
- Caveats: Some execution rights require operator permission or configured grants.

## S2 — Coordination

- State: —
- Function: Attenuate interference among distinct operational units.
- Disturbance / variety regulated: Possible overlap between main editing work and delegated research.
- Decisive decision or feedback right: Change scopes or schedules in response to interference.
- Decision owner: No function-specific owner established.
- Supporting / enforcement mechanisms: Read-only subagent tools, request/reply and separate ACP session state.
- Closure path: Each task returns its result to the requesting session.
- Boundary reachability: The optional task tool is wired for eligible backends.
- Why this is / is not agent-owned: The child cannot mutate the workspace and no inter-unit contention decision is exposed.
- Evidence: [crates/cli/src/tools.rs](https://github.com/getsigit/sigit/blob/a34c74e5279858972818a58d747d60d853f43557/crates/cli/src/tools.rs#L729-L781), [crates/cli/src/tools.rs](https://github.com/getsigit/sigit/blob/a34c74e5279858972818a58d747d60d853f43557/crates/cli/src/tools.rs#L936-L1013), [crates/cli/src/main.rs](https://github.com/getsigit/sigit/blob/a34c74e5279858972818a58d747d60d853f43557/crates/cli/src/main.rs#L1300-L1352).
- Basis: structural
- Confidence: medium
- Caveats: Static source review.

### Absence scope

- Surfaces inspected: Subagent definitions, dispatch, read-only allow-list and ACP session isolation.
- Plausible first-party paths checked: Whether task restrictions or session bookkeeping expose a feedback decision over conflicting operational units.
- Why no material first-party path remains: The helper is a read-only request/reply path. Separate session isolation is support for independent requests.

## S3 — Inside-and-now control

- State: P
- Function: Control the live session's operating constraints or interrupt its current commitment.
- Disturbance / variety regulated: A session can be editing when the operator needs it to return to research or stop.
- Decisive decision or feedback right: Switch the whole session to Plan, Manual or Auto, or cancel the current turn from the live session state.
- Decision owner: Session operator through the editor client or terminal.
- Supporting / enforcement mechanisms: ACP session updates, mode state, permission checks and a cancellation registry.
- Closure path: A mid-turn mode change returns current options and governs the subsequent permissions path. Cancellation wakes the active turn and ends it.
- Boundary reachability: Standard ACP session events and permission configuration are packaged with the executable.
- Why this is / is not agent-owned: The operator decides the operating constraint. The model and client do not acquire that supervisory permission right.
- Evidence: [docs/acp.md](https://github.com/getsigit/sigit/blob/a34c74e5279858972818a58d747d60d853f43557/docs/acp.md#L16-L27), [crates/cli/src/main.rs](https://github.com/getsigit/sigit/blob/a34c74e5279858972818a58d747d60d853f43557/crates/cli/src/main.rs#L3218-L3240), [crates/cli/src/main.rs](https://github.com/getsigit/sigit/blob/a34c74e5279858972818a58d747d60d853f43557/crates/cli/src/main.rs#L3824-L3915), [crates/cli/src/main.rs](https://github.com/getsigit/sigit/blob/a34c74e5279858972818a58d747d60d853f43557/crates/cli/src/main.rs#L4684-L4725).
- Basis: structural
- Confidence: medium
- Caveats: Per-tool approvals alone are insufficient. The claimed path changes the whole current session's action envelope.
- Whole-system current view: The ACP client receives plan, tool and turn updates scoped to the active coding session.
- Current-control decision scope: Change the active session's mutation boundary or stop its current execution.

## S3* — Complementary audit

- State: —
- Function: Independently audit operational claims at the reviewed boundary.
- Disturbance / variety regulated: Session reports can diverge from actual worktree contents.
- Decisive decision or feedback right: Commission an independent outcome judgment and return the finding.
- Decision owner: No function-specific owner established.
- Supporting / enforcement mechanisms: Read-only task subagents, tool result previews and the adjacent reviewer configuration.
- Closure path: The generic research result is returned as text.
- Boundary reachability: A caller can select a configured subagent type in eligible modes.
- Why this is / is not agent-owned: The shipped CLI task is generic research. The repository's reviewer configuration is for a separate workflow.
- Evidence: [crates/cli/src/subagents.rs](https://github.com/getsigit/sigit/blob/a34c74e5279858972818a58d747d60d853f43557/crates/cli/src/subagents.rs#L1-L36), [crates/cli/src/tools.rs](https://github.com/getsigit/sigit/blob/a34c74e5279858972818a58d747d60d853f43557/crates/cli/src/tools.rs#L936-L1013), [.sigit/code-review/config.toml](https://github.com/getsigit/sigit/blob/a34c74e5279858972818a58d747d60d853f43557/.sigit/code-review/config.toml), [docs/hooks.md](https://github.com/getsigit/sigit/blob/a34c74e5279858972818a58d747d60d853f43557/docs/hooks.md).
- Basis: structural
- Confidence: medium
- Caveats: Static source review.

### Absence scope

- Surfaces inspected: Subagent factory, tools, configurable reviewer type example, hooks and repository reviewer configuration.
- Plausible first-party paths checked: Whether a dedicated review claim, triggering path and independent result are wired into the shipped loop.
- Why no material first-party path remains: The product requires the caller to supply the research prompt. The example and repository review config do not wire a first-party operational audit into a standard session.

## S4 — Outside-and-then intelligence

- State: —
- Function: Adapt the operating capability to prospective environmental change.
- Disturbance / variety regulated: Future provider or workspace capability needs.
- Decisive decision or feedback right: Generate and accept a prospective adaptation option based on external information.
- Decision owner: No function-specific owner established.
- Supporting / enforcement mechanisms: On-device/cloud picker, hooks, skills and MCP configuration.
- Closure path: The selected provider or configuration shapes subsequent inference.
- Boundary reachability: Provider selection and extensions are supported setup and session surfaces.
- Why this is / is not agent-owned: These controls install operator choices without a prospective adaptation judgment path.
- Evidence: [README.md](https://github.com/getsigit/sigit/blob/a34c74e5279858972818a58d747d60d853f43557/README.md#L25-L32), [docs/headless.md](https://github.com/getsigit/sigit/blob/a34c74e5279858972818a58d747d60d853f43557/docs/headless.md#L34-L47), [crates/cli/src/main.rs](https://github.com/getsigit/sigit/blob/a34c74e5279858972818a58d747d60d853f43557/crates/cli/src/main.rs#L4727-L4755), [docs/mcp.md](https://github.com/getsigit/sigit/blob/a34c74e5279858972818a58d747d60d853f43557/docs/mcp.md).
- Basis: structural
- Confidence: medium
- Caveats: Static source review.

### Absence scope

- Surfaces inspected: Provider selection, backend modes, hooks, skills and MCP configuration.
- Plausible first-party paths checked: Whether external capability signals are analyzed into future options and implemented by an accountable owner.
- Why no material first-party path remains: The product routes or applies current operator selections. A wider planning and return loop is absent from the reviewed session.

## S5 — Policy and identity

- State: —
- Function: Set organizational identity or ultimate policy.
- Disturbance / variety regulated: A conflict over the session's standing mission or legitimate authority.
- Decisive decision or feedback right: Resolve the conflict and return an authoritative standing decision.
- Decision owner: No function-specific owner established.
- Supporting / enforcement mechanisms: Product prompt, user instructions, current permission settings.
- Closure path: Tool permission mode gates the current session.
- Boundary reachability: The shipped session includes these controls.
- Why this is / is not agent-owned: Current tool rights and repository instructions do not establish an ultimate-policy decision loop.
- Evidence: [crates/sigit-agent/src/profile.rs](https://github.com/getsigit/sigit/blob/a34c74e5279858972818a58d747d60d853f43557/crates/sigit-agent/src/profile.rs#L172-L210), [crates/cli/src/main.rs](https://github.com/getsigit/sigit/blob/a34c74e5279858972818a58d747d60d853f43557/crates/cli/src/main.rs#L4684-L4725), [docs/acp.md](https://github.com/getsigit/sigit/blob/a34c74e5279858972818a58d747d60d853f43557/docs/acp.md#L16-L27).
- Basis: structural
- Confidence: medium
- Caveats: Static source review.

### Absence scope

- Surfaces inspected: Shipped profile and instructions, session mode path and permission controls.
- Plausible first-party paths checked: Whether session control is also standing purpose or ultimate authority change.
- Why no material first-party path remains: The system exposes operational constraints and instruction inputs. No process resolves and returns an identity or ultimate-policy conflict.

## Distributed OSS parent arrangement

The parent in the current-control path is the local session operator. Hosted and contributor organization governance are outside this session boundary.

## Self-hosted and non-human modes

Headless follows explicit tool grants. The interactive terminal and ACP modes expose the active session and its operator controls.

## Recursion

The research helper has its own inference context and restricted operations. No separate viable-system recursion was established.

## Variety and escalation

Tool denials and execution failures become observations. The client can constrain or cancel active work. The ACP loop supports multiple session identities with scoped state.

## Evidence gaps

Static first-party source review. No inference providers, editor clients or cloud services were executed for this assessment.
