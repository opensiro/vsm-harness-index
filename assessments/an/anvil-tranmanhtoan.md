---
harness_id: anvil-tranmanhtoan
project_name: Anvil (tranmanhtoan)
repository: https://github.com/tranmanhtoan/anvil
review_ref: ec42e28181cc8b247a8bb5656c3cbbcdb5d20f65
reviewed_at: 2026-12-09
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: excluded-no-agentic-vsm
autonomy_s1: —
autonomy_s2: —
autonomy_s3: —
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---
# Anvil (tranmanhtoan)

## Review boundary

- System in focus: Anvil Rust daemon, CLI, adapter registry, session store and worktree manager at Milestone 1.
- Purpose and identity: Local-first coding workspace intended to orchestrate multiple external agent engines.
- Relevant environment: User, target Git repository, potential model and external coding-agent providers.
- Standard-distribution boundary: Shipped Rust workspace and declarative adapter manifests at the exact reviewed revision.
- Credited operating / distribution surfaces: Actual daemon resolve_adapter/send_turn, CLI, session/event store, worktree and deterministic MockReplayAdapter.
- Adjacent first-party surfaces excluded from ownership: CI and tests, documentation of planned transports, external engines not executed by the daemon.
- First-party operating / deployment modes considered: Mock session turn, project/session registration, event snapshots, rewind and cross-engine fork; real transport execution checked against dispatch code.
- Recursion level: One Anvil workspace and its sessions, not a future implementation of adapter engines.
- Reviewed revision: ec42e28181cc8b247a8bb5656c3cbbcdb5d20f65
- Observation date: 2026-12-09
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The README describes Milestone 1: a Rust daemon/CLI, SQLite event and budget state, shadow Git checkpoints, worktrees, and registered engine manifests. AppState::resolve_adapter accepts only TransportKind::Mock; all other transports return AdapterError::NotYetImplemented, mapped to HTTP 501. MockReplayAdapter parses explicit write/delete directives or echoes input, with zero cost. Registration and cross-engine fork can create a session without proving an executable model turn. [README.md](https://github.com/tranmanhtoan/anvil/blob/ec42e28181cc8b247a8bb5656c3cbbcdb5d20f65/README.md); [crates/daemon/src/lib.rs](https://github.com/tranmanhtoan/anvil/blob/ec42e28181cc8b247a8bb5656c3cbbcdb5d20f65/crates/daemon/src/lib.rs); [crates/core-adapters/src/lib.rs](https://github.com/tranmanhtoan/anvil/blob/ec42e28181cc8b247a8bb5656c3cbbcdb5d20f65/crates/core-adapters/src/lib.rs); [docs/adapter-spec.md](https://github.com/tranmanhtoan/anvil/blob/ec42e28181cc8b247a8bb5656c3cbbcdb5d20f65/docs/adapter-spec.md).

## Operational model

The user creates a project/session and submits a prompt. The daemon checks the session budget, resolves the adapter, snapshots the worktree and records events. Only the deterministic mock is runnable. Neither a model-selected action nor model-driven observation/correction recurrence is implemented in this boundary. A native trait and manifests would allow future implementation but do not supply it. Canonical exclusion is warranted for absent agentic S1.

## S1 — Operations

- State: —
- Function: No autonomous operational agent loop is shipped.
- Disturbance / variety regulated: User-provided mock directives and deterministic file or echo operations.
- Decisive decision or feedback right: No model-owned choice of substantive action.
- Decision owner: Human supplies explicit directive; mock/runtime executes it.
- Supporting / enforcement mechanisms: EngineAdapter trait, registry, CLI, session store, snapshots.
- Closure path: send_turn resolves only Mock; mock parses input and emits events; non-mock returns NotYetImplemented.
- Why this is / is not agent-owned: The mock is deterministic and does not infer a task, select tools, observe and revise. No real external transport is wired.
- Evidence: [crates/daemon/src/lib.rs](https://github.com/tranmanhtoan/anvil/blob/ec42e28181cc8b247a8bb5656c3cbbcdb5d20f65/crates/daemon/src/lib.rs); [crates/core-adapters/src/lib.rs](https://github.com/tranmanhtoan/anvil/blob/ec42e28181cc8b247a8bb5656c3cbbcdb5d20f65/crates/core-adapters/src/lib.rs); [crates/cli/src/main.rs](https://github.com/tranmanhtoan/anvil/blob/ec42e28181cc8b247a8bb5656c3cbbcdb5d20f65/crates/cli/src/main.rs); [docs/adapter-spec.md](https://github.com/tranmanhtoan/anvil/blob/ec42e28181cc8b247a8bb5656c3cbbcdb5d20f65/docs/adapter-spec.md)
- Basis: structural
- Confidence: high
- Caveats: Exclusion at the frozen Milestone 1 revision, not a judgment of future releases.

### Absence scope

- Surfaces inspected: Complete crate layout, daemon dispatch, adapter implementations, transport manifests and mock tests.
- Plausible first-party paths checked: Native RPC, ACP, NDJSON, local inference, mock directives and session fork.
- Why no material first-party path remains: Dispatch fails closed for non-mock transport. The mock follows authored directives rather than owning discretionary work.

## S2 — Coordination

- State: —
- Function: No coordination among autonomous S1 units.
- Disturbance / variety regulated: Potential interference of sessions against a repository.
- Decisive decision or feedback right: None established.
- Decision owner: User chooses sessions and forks; worktree manager executes isolation.
- Supporting / enforcement mechanisms: Worktrees, session DAG and handoff packet.
- Closure path: Fork creates isolated child snapshot and metadata; no agent-controlled adjustment between autonomous units.
- Why this is / is not agent-owned: Worktree isolation and session lineage alone do not establish S2, and no autonomous S1 is runnable.
- Evidence: [crates/daemon/src/lib.rs](https://github.com/tranmanhtoan/anvil/blob/ec42e28181cc8b247a8bb5656c3cbbcdb5d20f65/crates/daemon/src/lib.rs); [crates/core-worktree/src/lib.rs](https://github.com/tranmanhtoan/anvil/blob/ec42e28181cc8b247a8bb5656c3cbbcdb5d20f65/crates/core-worktree/src/lib.rs); [crates/core-protocol/src/session.rs](https://github.com/tranmanhtoan/anvil/blob/ec42e28181cc8b247a8bb5656c3cbbcdb5d20f65/crates/core-protocol/src/session.rs)
- Basis: structural
- Confidence: high
- Caveats: Exclusion at the frozen Milestone 1 revision, not a judgment of future releases.

### Absence scope

- Surfaces inspected: Session create/fork, worktree manager and handoff protocol.
- Plausible first-party paths checked: Isolation, snapshot fork, session lineage and shared repository state.
- Why no material first-party path remains: No distinct runnable agent units or evidenced decision/feedback path regulating their conflict.

## S3 — Inside-and-now control

- State: —
- Function: No publishable autonomous-harness current-control organization.
- Disturbance / variety regulated: Session budget, status and worktree state.
- Decisive decision or feedback right: No whole-system agentic commitment regulation established.
- Decision owner: User chooses session budget and rewind/fork; runtime enforces threshold.
- Supporting / enforcement mechanisms: Session store, spend counter, state endpoint, budget circuit breaker.
- Closure path: User-selected limits constrain turn; rewind/fork alters local session state.
- Why this is / is not agent-owned: Current control primitives are real but no autonomous operational organization exists; no qualifying parent mode over such an organization.
- Evidence: [crates/daemon/src/lib.rs](https://github.com/tranmanhtoan/anvil/blob/ec42e28181cc8b247a8bb5656c3cbbcdb5d20f65/crates/daemon/src/lib.rs); [crates/core-store/src/lib.rs](https://github.com/tranmanhtoan/anvil/blob/ec42e28181cc8b247a8bb5656c3cbbcdb5d20f65/crates/core-store/src/lib.rs); [crates/cli/src/main.rs](https://github.com/tranmanhtoan/anvil/blob/ec42e28181cc8b247a8bb5656c3cbbcdb5d20f65/crates/cli/src/main.rs)
- Basis: structural
- Confidence: high
- Caveats: Exclusion at the frozen Milestone 1 revision, not a judgment of future releases.

### Absence scope

- Surfaces inspected: State endpoint, session status, budget check, CLI and worktree actions.
- Plausible first-party paths checked: Operator budget selection, status inspection, rewind and fork.
- Why no material first-party path remains: These manage deterministic sessions; no agentic S1 portfolio or function-specific autonomous/parent control loop over it exists.

## S3* — Complementary audit

- State: —
- Function: No agentic complementary audit established.
- Disturbance / variety regulated: Trace correctness, changed files and session events.
- Decisive decision or feedback right: None established.
- Decision owner: Runtime snapshots and reports its own actions.
- Supporting / enforcement mechanisms: Event store, shadow diff, mock integration tests.
- Closure path: Pre/post snapshot reports changed files; test verifies simulated behavior outside operating mode.
- Why this is / is not agent-owned: No distinct agent auditor judges operational claims and returns findings to control.
- Evidence: [crates/daemon/src/lib.rs](https://github.com/tranmanhtoan/anvil/blob/ec42e28181cc8b247a8bb5656c3cbbcdb5d20f65/crates/daemon/src/lib.rs); [crates/core-store/src/lib.rs](https://github.com/tranmanhtoan/anvil/blob/ec42e28181cc8b247a8bb5656c3cbbcdb5d20f65/crates/core-store/src/lib.rs); [crates/core-worktree/src/lib.rs](https://github.com/tranmanhtoan/anvil/blob/ec42e28181cc8b247a8bb5656c3cbbcdb5d20f65/crates/core-worktree/src/lib.rs)
- Basis: structural
- Confidence: high
- Caveats: Exclusion at the frozen Milestone 1 revision, not a judgment of future releases.

### Absence scope

- Surfaces inspected: Event/snapshot paths, daemon tests and worktree diff.
- Plausible first-party paths checked: Raw checkpoints, session events and mock E2E assertions.
- Why no material first-party path remains: Ordinary reporting and development tests do not supply independent agent audit of a shipped autonomous operation.

## S4 — Outside-and-then intelligence

- State: —
- Function: No prospective intelligence loop established.
- Disturbance / variety regulated: Potential changes in engine capabilities or future tasks.
- Decisive decision or feedback right: No external adaptation decision owner.
- Decision owner: Developer registers manifests; user chooses fork engine/goal.
- Supporting / enforcement mechanisms: Manifest registry, handoff packet and shadow snapshots.
- Closure path: User-directed fork carries context, but selected non-mock engine cannot execute.
- Why this is / is not agent-owned: Planned transport diversity and user-directed migration are not a prospective adaptation loop.
- Evidence: [crates/daemon/src/lib.rs](https://github.com/tranmanhtoan/anvil/blob/ec42e28181cc8b247a8bb5656c3cbbcdb5d20f65/crates/daemon/src/lib.rs); [crates/core-adapters/src/lib.rs](https://github.com/tranmanhtoan/anvil/blob/ec42e28181cc8b247a8bb5656c3cbbcdb5d20f65/crates/core-adapters/src/lib.rs); [docs/adapter-spec.md](https://github.com/tranmanhtoan/anvil/blob/ec42e28181cc8b247a8bb5656c3cbbcdb5d20f65/docs/adapter-spec.md)
- Basis: structural
- Confidence: high
- Caveats: Exclusion at the frozen Milestone 1 revision, not a judgment of future releases.

### Absence scope

- Surfaces inspected: Adapter manifests, registry, dispatch and fork path.
- Plausible first-party paths checked: Cross-engine fork, dead-end metadata, local engine and planned transports.
- Why no material first-party path remains: No sensing/option/decision loop returns into autonomous operational capability; real transport dispatch is unimplemented.

## S5 — Policy and identity

- State: —
- Function: No ultimate-policy closure established.
- Disturbance / variety regulated: Autonomy tier, session budgets and declared vendor/authentication rules.
- Decisive decision or feedback right: No identity-level issue escalation and returned decision path.
- Decision owner: User/developer sets static parameters.
- Supporting / enforcement mechanisms: Session metadata, budget gate, adapter specification.
- Closure path: Runtime enforces preselected budget; manifests describe intended transport/authentication.
- Why this is / is not agent-owned: Static configuration and policy documents are not an identity decision loop.
- Evidence: [crates/daemon/src/lib.rs](https://github.com/tranmanhtoan/anvil/blob/ec42e28181cc8b247a8bb5656c3cbbcdb5d20f65/crates/daemon/src/lib.rs); [crates/core-protocol/src/session.rs](https://github.com/tranmanhtoan/anvil/blob/ec42e28181cc8b247a8bb5656c3cbbcdb5d20f65/crates/core-protocol/src/session.rs); [docs/adapter-spec.md](https://github.com/tranmanhtoan/anvil/blob/ec42e28181cc8b247a8bb5656c3cbbcdb5d20f65/docs/adapter-spec.md)
- Basis: structural
- Confidence: high
- Caveats: Exclusion at the frozen Milestone 1 revision, not a judgment of future releases.

### Absence scope

- Surfaces inspected: Session creation, tier and budget fields, adapter specification and CLI.
- Plausible first-party paths checked: Operator autonomy tier, budget, declared vendor policy and fork inheritance.
- Why no material first-party path remains: No agentic organization or authoritative identity/policy dispute and return-to-operation path is supplied.

## Recursion

Session DAG and cross-engine fork are state-management mechanisms; no executable autonomous child exists at this revision.

## Variety and escalation

Budget refusal, adapter-not-implemented errors, event reporting and rewind provide deterministic handling. These do not establish agentic decision ownership.

## Evidence gaps

Static source inspection only. No live model call or mock execution performed. Future Milestone 2/3 implementation is explicitly not credited; reassess at a new pin if live agent execution is shipped.

