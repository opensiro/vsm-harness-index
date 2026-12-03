---
harness_id: oxide-code
project_name: oxide-code
repository: https://github.com/hakulab/oxide-code
review_ref: 22c4a7dcc0e4dfac1b2b2e9e30fcb9492057107e
reviewed_at: 2026-12-03
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: —
autonomy_s3: P
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---

# oxide-code

## Review boundary

- System in focus: Native ox coding session and bounded delegated task group.
- Purpose and identity: Customizable coding agent with direct control over models and tools.
- Relevant environment: Owner, workspace, provider, optional tools and project configuration.
- Standard-distribution boundary: Rust core and native ox CLI/TUI/ACP, first-party hook, plugin, skill and memory facilities.
- Credited operating / distribution surfaces: Root agent, synchronous fresh delegation, file tools, event stream, steering and ACP cancel.
- Adjacent first-party surfaces excluded from ownership: Developer tests, CI and project-local TUI preview skill, archived v0.1 and custom extension actors.
- First-party operating / deployment modes considered: Native chat, run, ACP and first-party library subagent modes.
- Recursion level: One root coding session and bounded task group, not a fleet.
- Reviewed revision: 22c4a7dcc0e4dfac1b2b2e9e30fcb9492057107e
- Observation date: 2026-12-03
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Rust streaming agent loop, workspace registry, separate child context, serialized tool dispatch, file stamps, frontend steering, hooks and extensions. Native root registry mounts invoke_subagent. [Registry](https://github.com/hakulab/oxide-code/blob/22c4a7dcc0e4dfac1b2b2e9e30fcb9492057107e/crates/ox/src/workspace.rs#L230-L261).

## Operational model

Root model selects tools and optionally delegates a self-contained prompt with narrower allowed tools and limits; child final text returns as a tool result. Owner may steer or interrupt live work; project trust controls extension loading. [Delegate](https://github.com/hakulab/oxide-code/blob/22c4a7dcc0e4dfac1b2b2e9e30fcb9492057107e/crates/ox-core/src/subagent.rs#L329-L395).

## S1 — Operations

- State: A
- Function: Perform coding tasks with workspace tools and optional fresh delegation
- Disturbance / variety regulated: Uncertain workspace and execution state
- Decisive decision or feedback right: Select tools, child tasks and subsequent steps
- Decision owner: Root model and delegated operational model
- Supporting / enforcement mechanisms: Rust provider loop, registered tools, storage, hooks and budgets
- Closure path: Tool results and child final response return to model loop
- Boundary reachability: Native registry mounts invoke_subagent; agent runs tool loop in shipped frontends
- Why this is / is not agent-owned: Model selects operations, deterministic runtime transports and enforces
- Evidence: [crates/ox-core/src/agent.rs](https://github.com/hakulab/oxide-code/blob/22c4a7dcc0e4dfac1b2b2e9e30fcb9492057107e/crates/ox-core/src/agent.rs#L539-L658); [crates/ox/src/workspace.rs](https://github.com/hakulab/oxide-code/blob/22c4a7dcc0e4dfac1b2b2e9e30fcb9492057107e/crates/ox/src/workspace.rs#L230-L261); [crates/ox-core/src/subagent.rs](https://github.com/hakulab/oxide-code/blob/22c4a7dcc0e4dfac1b2b2e9e30fcb9492057107e/crates/ox-core/src/subagent.rs#L329-L395)
- Confidence: high
- Caveats: Static source inspection.
- Basis: structural

## S2 — Coordination

- State: —
- Function: No organizational coordination relation established
- Disturbance / variety regulated: Possible interference between root and delegated file operations
- Decisive decision or feedback right: No distinct inter-unit coordination right
- Decision owner: Not established
- Supporting / enforcement mechanisms: Sequential tool dispatch, per-context file stamps, read-before-edit and child tool restrictions
- Closure path: Not applicable
- Boundary reachability: Not applicable
- Why this is / is not agent-owned: Local stale-write rejection protects workspace operations without establishing a coordination actor or peer feedback relation
- Evidence: [crates/ox-core/src/subagent.rs](https://github.com/hakulab/oxide-code/blob/22c4a7dcc0e4dfac1b2b2e9e30fcb9492057107e/crates/ox-core/src/subagent.rs#L177-L203); [crates/ox-core/src/tools.rs](https://github.com/hakulab/oxide-code/blob/22c4a7dcc0e4dfac1b2b2e9e30fcb9492057107e/crates/ox-core/src/tools.rs#L75-L91); [crates/ox-core/src/tools/file_tracker.rs](https://github.com/hakulab/oxide-code/blob/22c4a7dcc0e4dfac1b2b2e9e30fcb9492057107e/crates/ox-core/src/tools/file_tracker.rs#L31-L64); [crates/ox-core/src/tools/edit.rs](https://github.com/hakulab/oxide-code/blob/22c4a7dcc0e4dfac1b2b2e9e30fcb9492057107e/crates/ox-core/src/tools/edit.rs#L57-L97)
- Confidence: medium
- Caveats: Root/child same-workspace stale-read case: local precondition rejects the next edit, requiring reread; it neither identifies nor coordinates peer commitments.
- Basis: structural

### Absence scope

- Surfaces inspected: Sequential tool dispatcher, fresh child same-cwd construction, per-context FileTracker, read/edit/write and allowlist inheritance.
- Plausible first-party paths checked: Delegation result, child tool restrictions, read-before-edit and stale-file error, hook mediation.
- Why no material first-party path remains: The stale-file guard returns a local operational precondition error, not a peer-specific coordination decision or feedback relation; generic delegation and hooks do not close inter-unit coordination.

## S3 — Inside-and-now control

- State: P
- Function: Supervise current session commitments and redirect or interrupt the active turn
- Disturbance / variety regulated: Stalled, unwanted or misdirected current action
- Decisive decision or feedback right: Operator chooses interrupt or new steering instruction based on current session stream
- Decision owner: Session owner as parent
- Supporting / enforcement mechanisms: TUI steering queue, cancellation and event/session persistence; ACP current prompt stream/cancel
- Closure path: New guidance inserted into model conversation; interrupt cancels current stream/tool batch before next turn
- Boundary reachability: Native TUI runs agent with steering; ACP provides streaming current state and cancellation
- Why this is / is not agent-owned: Root can choose child budgets before delegation but no separate whole-current autonomous decision/feedback loop established
- Evidence: [crates/ox-tui/src/app/dispatch.rs](https://github.com/hakulab/oxide-code/blob/22c4a7dcc0e4dfac1b2b2e9e30fcb9492057107e/crates/ox-tui/src/app/dispatch.rs#L430-L470); [crates/ox-tui/src/runner.rs](https://github.com/hakulab/oxide-code/blob/22c4a7dcc0e4dfac1b2b2e9e30fcb9492057107e/crates/ox-tui/src/runner.rs#L57-L105); [crates/ox-core/src/agent/steering.rs](https://github.com/hakulab/oxide-code/blob/22c4a7dcc0e4dfac1b2b2e9e30fcb9492057107e/crates/ox-core/src/agent/steering.rs#L101-L134); [docs/reference/extensions/acp.md](https://github.com/hakulab/oxide-code/blob/22c4a7dcc0e4dfac1b2b2e9e30fcb9492057107e/docs/reference/extensions/acp.md#L14-L41)
- Confidence: medium
- Caveats: Child execution is a synchronous outstanding tool call and child internals are not exposed as a fleet view.
- Basis: structural
- Whole-system current view: At one root-session recursion, foreground message/tool stream and active turn state, including the outstanding child call, are available to the operator; ACP exposes tool lifecycle and stream status.
- Current-control decision scope: Owner chooses redirection, immediate interrupt, or ACP cancellation. Steering is persisted and inserted into subsequent model input; interrupt cancels active work rather than merely logging the request.

## S3* — Complementary audit

- State: —
- Function: No function-specific complementary inspection of operational claim
- Disturbance / variety regulated: Potential gap between reported success and operational reality
- Decisive decision or feedback right: No specific independent audit owner or constructor established
- Decision owner: Not established
- Supporting / enforcement mechanisms: Lifecycle hooks, tool output, fresh generic subagent and skill metadata
- Closure path: Not applicable
- Boundary reachability: Not applicable
- Why this is / is not agent-owned: Generic fresh delegation and hook events do not supply a claim-relative independent audit construction
- Evidence: [crates/ox-core/src/subagent.rs](https://github.com/hakulab/oxide-code/blob/22c4a7dcc0e4dfac1b2b2e9e30fcb9492057107e/crates/ox-core/src/subagent.rs#L177-L255); [docs/reference/extensions/hooks.md](https://github.com/hakulab/oxide-code/blob/22c4a7dcc0e4dfac1b2b2e9e30fcb9492057107e/docs/reference/extensions/hooks.md#L26-L39); [docs/reference/extensions/skills.md](https://github.com/hakulab/oxide-code/blob/22c4a7dcc0e4dfac1b2b2e9e30fcb9492057107e/docs/reference/extensions/skills.md#L16-L55)
- Confidence: medium
- Caveats: Documented rust-review skill is a format example, not a shipped review role. User-authored custom audit hooks/plugins excluded.
- Basis: structural

### Absence scope

- Surfaces inspected: Native agent factory, fresh subagent execution, hook lifecycle and skill reference.
- Plausible first-party paths checked: Fresh child model with separate history, Pre/PostToolUse/Stop hooks, documented example review skill, extension plugins.
- Why no material first-party path remains: Child purpose is generic task delegation; hooks observe normal tool/loop events and Stop injection is ignored; the example review skill is not a standard-distribution audit workflow.

## S4 — Outside-and-then intelligence

- State: —
- Function: No established prospective external capability adaptation
- Disturbance / variety regulated: Changing user or environment needs
- Decisive decision or feedback right: No evidenced adaptation judgment and return loop
- Decision owner: Not established
- Supporting / enforcement mechanisms: Project memory, prompt refresh, package roots and skill registry
- Closure path: Not applicable
- Boundary reachability: Not applicable
- Why this is / is not agent-owned: Persistence, dynamic loading and extension packaging do not by themselves establish external prospective adaptation
- Evidence: [docs/reference/extensions/memory.md](https://github.com/hakulab/oxide-code/blob/22c4a7dcc0e4dfac1b2b2e9e30fcb9492057107e/docs/reference/extensions/memory.md#L45-L64); [crates/ox/src/workspace.rs](https://github.com/hakulab/oxide-code/blob/22c4a7dcc0e4dfac1b2b2e9e30fcb9492057107e/crates/ox/src/workspace.rs#L369-L419); [docs/reference/core/configuration.md](https://github.com/hakulab/oxide-code/blob/22c4a7dcc0e4dfac1b2b2e9e30fcb9492057107e/docs/reference/core/configuration.md#L3-L55)
- Confidence: medium
- Caveats: Future custom skills or plugins could implement it; no specific supplied adaptation actor or workflow identified.
- Basis: structural

### Absence scope

- Surfaces inspected: Project memory read/write/index injection, skill discovery and activation, prompt refresh, package roots.
- Plausible first-party paths checked: Durable memory, user skill installation and custom hooks/plugins, dynamically loaded prompt resources.
- Why no material first-party path remains: The runtime loads existing resources and preserves notes; no shipped external/future distinction-to-adaptation judgment workflow changing capability is established.

## S5 — Policy and identity

- State: —
- Function: No established identity or ultimate-policy issue resolution
- Disturbance / variety regulated: Potential conflict over purpose and governing constraints
- Decisive decision or feedback right: No function-specific ultimate authority feedback loop
- Decision owner: Not established
- Supporting / enforcement mechanisms: Trust decision, declarative read-only configuration, permission handlers and system prompt overrides
- Closure path: Not applicable
- Boundary reachability: Not applicable
- Why this is / is not agent-owned: Human-defined trust and prompt configuration select constraints; no identity-level dispute decision and return mechanism is supplied
- Evidence: [docs/reference/core/trust.md](https://github.com/hakulab/oxide-code/blob/22c4a7dcc0e4dfac1b2b2e9e30fcb9492057107e/docs/reference/core/trust.md#L29-L34); [crates/ox-core/src/agent/tools.rs](https://github.com/hakulab/oxide-code/blob/22c4a7dcc0e4dfac1b2b2e9e30fcb9492057107e/crates/ox-core/src/agent/tools.rs#L173-L222); [docs/reference/core/system-prompt.md](https://github.com/hakulab/oxide-code/blob/22c4a7dcc0e4dfac1b2b2e9e30fcb9492057107e/docs/reference/core/system-prompt.md#L5-L46)
- Confidence: medium
- Caveats: Trust changes determine extension eligibility, not independently established ultimate policy resolution.
- Basis: structural

### Absence scope

- Surfaces inspected: Trust store/gate, profile and config layers, system prompt assembly/overrides, PermissionRequest hooks and handler.
- Plausible first-party paths checked: Parent grants trust, chooses prompt/config, allows/denies actions, custom policy hooks.
- Why no material first-party path remains: These configure or enforce constraints; no first-party identity-level issue is raised and authoritatively resolved with returned operation governance as a distinct loop.

## Recursion

Library supports depth-limited nesting if invoke_subagent remains in the child registry, but native root spawner is built from base tools before adding root invoke_subagent; do not assume nested invocation in default CLI. [Workspace registry](https://github.com/hakulab/oxide-code/blob/22c4a7dcc0e4dfac1b2b2e9e30fcb9492057107e/crates/ox/src/workspace.rs#L230-L261); [Child registry](https://github.com/hakulab/oxide-code/blob/22c4a7dcc0e4dfac1b2b2e9e30fcb9492057107e/crates/ox-core/src/subagent.rs#L257-L297).

## Variety and escalation

Model turn limits, child allowlists, file drift guards, trust, permissions and owner steering/cancellation constrain execution. No separate algedonic channel evidenced.

## Evidence gaps

Pinned source and documentation only; no live provider call, runtime demonstration, independent secondary semantic review or installed user plugin inspection. External custom hooks and project-specific skills excluded.
