---
harness_id: karox
project_name: KaroX
repository: https://github.com/kar0777/KaroX
review_ref: 46fe2d69a284d8e73b1cd926104c60a6e1f916b2
reviewed_at: 2026-12-06
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: C
autonomy_s3: P
autonomy_s3_star: A
autonomy_s4: C(P)
autonomy_s5: —
---

# KaroX

## Review boundary

- System in focus: One KaroX installation and its standard CLI/MCP runtime, with the managed workspace and run set.
- Purpose and identity: Perform model-driven coding tasks and expose controllable project runs to a local operator or MCP client.
- Relevant environment: Project files, model/provider capability feedback, reusable plugin sources and host decisions.
- Standard-distribution boundary: Installed karox6 CLI and session loop, native tools, MCP RunManager, optional review and packaged model/plugin configuration.
- Credited operating / distribution surfaces: Interactive and headless tool loop, MCP managed runs, built-in experimental independent review, and persistent provider facts/plugin loader.
- Adjacent first-party surfaces excluded from ownership: Benchmark drivers and blind patch evaluation, development CI, provider internals, and code in external plugins.
- First-party operating / deployment modes considered: Standard terminal and headless modes, MCP-managed runs, explicitly enabled review and subagents, and plugin adoption.
- Recursion level: One local installed runtime and managed MCP run set, with coding and helper sessions as nested units.
- Reviewed revision: 46fe2d69a284d8e73b1cd926104c60a6e1f916b2
- Observation date: 2026-12-06
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The CLI instantiates provider-backed sessions that execute native tools and retain session records. The same runtime is hosted behind an MCP manager with observable, individually controlled runs. An optional separate model session can review changes before the primary run closes. [README.md](https://github.com/kar0777/KaroX/blob/46fe2d69a284d8e73b1cd926104c60a6e1f916b2/README.md#L182-L198), [docs/guide.md](https://github.com/kar0777/KaroX/blob/46fe2d69a284d8e73b1cd926104c60a6e1f916b2/docs/guide.md#L202-L216), [docs/guide.md](https://github.com/kar0777/KaroX/blob/46fe2d69a284d8e73b1cd926104c60a6e1f916b2/docs/guide.md#L333-L360), [src/karox6/core/session.py](https://github.com/kar0777/KaroX/blob/46fe2d69a284d8e73b1cd926104c60a6e1f916b2/src/karox6/core/session.py#L445-L494), [src/karox6/mcp/runs.py](https://github.com/kar0777/KaroX/blob/46fe2d69a284d8e73b1cd926104c60a6e1f916b2/src/karox6/mcp/runs.py#L139-L190)

## Operational model

Each main session owns its repository task, with optional children asked to investigate. The MCP manager enforces same-workspace admission and exposes run-level decisions to the client. The reviewer operates on actual changes with a separate prompt. [src/karox6/core/session.py](https://github.com/kar0777/KaroX/blob/46fe2d69a284d8e73b1cd926104c60a6e1f916b2/src/karox6/core/session.py#L1165-L1228), [src/karox6/mcp/runs.py](https://github.com/kar0777/KaroX/blob/46fe2d69a284d8e73b1cd926104c60a6e1f916b2/src/karox6/mcp/runs.py#L139-L189), [src/karox6/core/session.py](https://github.com/kar0777/KaroX/blob/46fe2d69a284d8e73b1cd926104c60a6e1f916b2/src/karox6/core/session.py#L1232-L1277)

## S1 — Operations

- State: A
- Function: Investigate, edit and test a project through the configured coding session.
- Disturbance / variety regulated: Changing repository evidence, tool output and provider responses during a run.
- Decisive decision or feedback right: Select the next model action, tool invocation, corrective step or result.
- Decision owner: The configured coding model.
- Supporting / enforcement mechanisms: Shipped session loop, native tools, provider adapter, permissions and event persistence.
- Closure path: Tool execution outcomes feed the next model request and may prompt further work.
- Boundary reachability: The standard CLI and MCP manager instantiate the native session around a configured model.
- Why this is / is not agent-owned: The runtime applies the model's calls. The model chooses the substantive task actions.
- Evidence: [docs/guide.md](https://github.com/kar0777/KaroX/blob/46fe2d69a284d8e73b1cd926104c60a6e1f916b2/docs/guide.md#L178-L216), [src/karox6/core/session.py](https://github.com/kar0777/KaroX/blob/46fe2d69a284d8e73b1cd926104c60a6e1f916b2/src/karox6/core/session.py#L445-L494), [src/karox6/core/session.py](https://github.com/kar0777/KaroX/blob/46fe2d69a284d8e73b1cd926104c60a6e1f916b2/src/karox6/core/session.py#L525-L556), [src/karox6/mcp/runs.py](https://github.com/kar0777/KaroX/blob/46fe2d69a284d8e73b1cd926104c60a6e1f916b2/src/karox6/mcp/runs.py#L174-L190)
- Basis: structural
- Confidence: medium
- Caveats: The source establishes the action loop across the assessed supported modes.

## S2 — Coordination

- State: C
- Function: Coordinate independently requested runs that target the same workspace through one MCP runtime.
- Disturbance / variety regulated: Two live model runs against the same workspace could overwrite shared files or invalidate each other's assumptions.
- Decisive decision or feedback right: Refuse the later launch while that workspace has an active run, and communicate the exact competing run to the client.
- Decision owner: The native RunManager applies a fixed workspace policy to client-selected run requests.
- Supporting / enforcement mechanisms: Canonical workspace resolution, running-state lookup, admission refusal and client run status.
- Closure path: The refused client can wait, redirect or cancel the incumbent. A later request re-evaluates the workspace against the current run set.
- Boundary reachability: The packaged MCP path calls the RunManager for native sessions.
- Why this is / is not agent-owned: The inter-run control rule is fixed. It supplies concrete coordination without delegating the decisive policy to a model.
- Evidence: [docs/guide.md](https://github.com/kar0777/KaroX/blob/46fe2d69a284d8e73b1cd926104c60a6e1f916b2/docs/guide.md#L333-L360), [src/karox6/mcp/runs.py](https://github.com/kar0777/KaroX/blob/46fe2d69a284d8e73b1cd926104c60a6e1f916b2/src/karox6/mcp/runs.py#L139-L190), [src/karox6/mcp/runs.py](https://github.com/kar0777/KaroX/blob/46fe2d69a284d8e73b1cd926104c60a6e1f916b2/src/karox6/mcp/runs.py#L284-L291), [src/karox6/mcp/runs.py](https://github.com/kar0777/KaroX/blob/46fe2d69a284d8e73b1cd926104c60a6e1f916b2/src/karox6/mcp/runs.py#L335-L349)
- Basis: structural
- Confidence: medium
- Caveats: The lock scope is the same resolved workspace within one RunManager. Independent CLI processes are outside this witness.

- Distinct S1 units: Independently requested model runs, each with a separate session when admitted.
- Inter-S1 disturbance: Their operations could interleave against the same working directory.
- Attenuating coordination relation: The manager declines the later launch and returns the occupied workspace and incumbent run identity.
- Feedback into subsequent S1 behaviour: The client can respond to the specific hold and retry once the current state permits it.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The decision depends on another live operating unit's workspace occupancy and controls access to the shared work surface.

## S3 — Inside-and-now control

- State: P
- Function: Review and change current MCP run commitments from the managing client.
- Disturbance / variety regulated: Active or waiting runs may be blocked on approvals, overlap a desired commitment, or become obsolete.
- Decisive decision or feedback right: Determine which existing run should continue, be denied further approval or be cancelled.
- Decision owner: The operator or client acting as parent over its KaroX run set.
- Supporting / enforcement mechanisms: Complete manager run list, per-run action status, pending approvals and cancellation primitives.
- Closure path: An approval decision settles the selected pending action. Cancellation reaches the worker and changes its execution state.
- Boundary reachability: The bundled MCP management API returns the run set and supports those interventions.
- Why this is / is not agent-owned: The manager exposes and applies controls. The parent chooses the disposition.
- Evidence: [docs/guide.md](https://github.com/kar0777/KaroX/blob/46fe2d69a284d8e73b1cd926104c60a6e1f916b2/docs/guide.md#L333-L360), [src/karox6/mcp/runs.py](https://github.com/kar0777/KaroX/blob/46fe2d69a284d8e73b1cd926104c60a6e1f916b2/src/karox6/mcp/runs.py#L93-L103), [src/karox6/mcp/runs.py](https://github.com/kar0777/KaroX/blob/46fe2d69a284d8e73b1cd926104c60a6e1f916b2/src/karox6/mcp/runs.py#L265-L291), [src/karox6/mcp/runs.py](https://github.com/kar0777/KaroX/blob/46fe2d69a284d8e73b1cd926104c60a6e1f916b2/src/karox6/mcp/runs.py#L335-L349)
- Basis: structural
- Confidence: medium
- Caveats: This witness is scoped to the current managed run set in one live MCP server.

- Whole-system current view: The manager's run list gives current status, tasks, workspaces, timing and pending approvals for its known runs.
- Current-control decision scope: The client can stop an active commitment or allow/refuse a pending action based on its wider view.

## S3* — Complementary audit

- State: A
- Function: Independently inspect the implementation against the task and return corroborated findings before completion.
- Disturbance / variety regulated: A primary session can finish without detecting a mismatch between its changes and the requested behavior.
- Decisive decision or feedback right: Choose what to inspect and which evidenced mismatches warrant a finding.
- Decision owner: The separately started reviewer model in the native enabled review mode.
- Supporting / enforcement mechanisms: Actual changed files and diff, dedicated finding reporter, evidence matching and workspace guard.
- Closure path: Verified findings are made visible to the original session, which is returned to its tool/model loop for corrective work.
- Boundary reachability: The shipped CLI passes the experimental review flag into the runtime, which starts a bounded review before final completion.
- Why this is / is not agent-owned: The review model chooses the substantive tests and findings. The runtime checks for cited output and enforces the return path.
- Evidence: [src/karox6/cli.py](https://github.com/kar0777/KaroX/blob/46fe2d69a284d8e73b1cd926104c60a6e1f916b2/src/karox6/cli.py#L419-L429), [src/karox6/cli.py](https://github.com/kar0777/KaroX/blob/46fe2d69a284d8e73b1cd926104c60a6e1f916b2/src/karox6/cli.py#L1117-L1127), [src/karox6/core/session.py](https://github.com/kar0777/KaroX/blob/46fe2d69a284d8e73b1cd926104c60a6e1f916b2/src/karox6/core/session.py#L482-L504), [src/karox6/core/session.py](https://github.com/kar0777/KaroX/blob/46fe2d69a284d8e73b1cd926104c60a6e1f916b2/src/karox6/core/session.py#L1232-L1304), [src/karox6/core/review.py](https://github.com/kar0777/KaroX/blob/46fe2d69a284d8e73b1cd926104c60a6e1f916b2/src/karox6/core/review.py#L129-L177)
- Basis: structural
- Confidence: medium
- Caveats: The mode is opt-in and budget-dependent. Evidence matching corroborates the recorded checks in the review session. A second review after correction was not established.

- Claim being audited: The changed implementation meets the actual user task.
- Ordinary reporting path: The primary session supplies its ordinary final response.
- Complementary access path: Review starts separately with task text, changed files, diff and direct inspection tools.
- Independence boundary: The reviewer has a separate session and does not rely on the producing model's completion claim.
- Who acts on findings: The primary agent receives verified findings and another opportunity to act before finishing.

## S4 — Outside-and-then intelligence

- State: C(P)
- Function: Change reusable operational capability in response to provider evidence or an operator-selected plugin.
- Disturbance / variety regulated: Providers can differ in accepted inputs, while externally available integrations and reusable skills change.
- Decisive decision or feedback right: Persist and apply a learned provider-capability restriction, or choose and activate an external plugin for subsequent work.
- Decision owner: A fixed first-party learner applies provider feedback in the base mode. The installation owner selects plugin adoption in the parent mode.
- Supporting / enforcement mechanisms: Error interpretation, provider/model scoped facts, local persistence, plugin registry and enabled-resource loaders.
- Closure path: Later sessions consult stored provider facts. Subsequent chats discover the enabled plugin's tools and skills.
- Boundary reachability: The native session handles provider refusals and reads saved facts. The installed CLI manages plugin adoption and native discovery.
- Why this is / is not agent-owned: The provider state update follows an implemented rule. The operator owns the separate adoption judgment.
- Evidence: [docs/guide.md](https://github.com/kar0777/KaroX/blob/46fe2d69a284d8e73b1cd926104c60a6e1f916b2/docs/guide.md#L100-L123), [docs/guide.md](https://github.com/kar0777/KaroX/blob/46fe2d69a284d8e73b1cd926104c60a6e1f916b2/docs/guide.md#L244-L285), [src/karox6/core/session.py](https://github.com/kar0777/KaroX/blob/46fe2d69a284d8e73b1cd926104c60a6e1f916b2/src/karox6/core/session.py#L1365-L1386), [src/karox6/core/session.py](https://github.com/kar0777/KaroX/blob/46fe2d69a284d8e73b1cd926104c60a6e1f916b2/src/karox6/core/session.py#L1558-L1573), [src/karox6/models.py](https://github.com/kar0777/KaroX/blob/46fe2d69a284d8e73b1cd926104c60a6e1f916b2/src/karox6/models.py#L146-L195), [src/karox6/plugins.py](https://github.com/kar0777/KaroX/blob/46fe2d69a284d8e73b1cd926104c60a6e1f916b2/src/karox6/plugins.py#L104-L130), [src/karox6/plugins.py](https://github.com/kar0777/KaroX/blob/46fe2d69a284d8e73b1cd926104c60a6e1f916b2/src/karox6/plugins.py#L155-L195)
- Basis: structural
- Confidence: medium
- Caveats: The base witness is server-specific image capability adaptation. It does not imply discretionary model or provider policy ownership.

- External distinction: Concrete response behavior of an external model endpoint and reusable plugin resources from outside the session.
- Future / prospective distinction: The learned capability and adopted resources affect later sessions on that installation.
- Adaptation option generated: Switch request assembly to the route's supported input without images, or adopt a new work capability by enabling a selected plugin.
- Path back into current capability / S3: Later sessions read the durable provider record, and configured enabled plugin resources enter subsequent chats.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`C`) | Fixed provider-response learning rule | An external model route refuses image inputs | Save the route-scoped fact and use it to shape later model inputs | [src/karox6/core/session.py](https://github.com/kar0777/KaroX/blob/46fe2d69a284d8e73b1cd926104c60a6e1f916b2/src/karox6/core/session.py#L1365-L1386), [src/karox6/models.py](https://github.com/kar0777/KaroX/blob/46fe2d69a284d8e73b1cd926104c60a6e1f916b2/src/karox6/models.py#L146-L195) |
| Parent (`P`) | Installation operator | An external plugin offers a capability needed for future work | Install or enable the selected package and consume its available resources in subsequent chats | [docs/guide.md](https://github.com/kar0777/KaroX/blob/46fe2d69a284d8e73b1cd926104c60a6e1f916b2/docs/guide.md#L244-L285), [src/karox6/plugins.py](https://github.com/kar0777/KaroX/blob/46fe2d69a284d8e73b1cd926104c60a6e1f916b2/src/karox6/plugins.py#L104-L130), [src/karox6/plugins.py](https://github.com/kar0777/KaroX/blob/46fe2d69a284d8e73b1cd926104c60a6e1f916b2/src/karox6/plugins.py#L155-L195) |

## S5 — Policy and identity

- State: —
- Function: No supplied loop for adjudicating ultimate policy or deployment identity.
- Disturbance / variety regulated: Conflicting ultimate missions or identity-defining policies.
- Decisive decision or feedback right: No native path that forwards that issue to a legitimate authority and returns a binding decision.
- Decision owner: No first-party owner established for this function.
- Supporting / enforcement mechanisms: Tool approval settings, client run controls and plugin options scope particular operational decisions.
- Closure path: No demonstrated ultimate-policy return path.
- Boundary reachability: Checked shipped settings, MCP management, tool approval and capability installation modes.
- Why this is / is not agent-owned: The deployed runtime applies a task and operator-defined configuration. Operational controls remain scoped to those choices.
- Evidence: [docs/guide.md](https://github.com/kar0777/KaroX/blob/46fe2d69a284d8e73b1cd926104c60a6e1f916b2/docs/guide.md#L202-L216), [docs/guide.md](https://github.com/kar0777/KaroX/blob/46fe2d69a284d8e73b1cd926104c60a6e1f916b2/docs/guide.md#L244-L285), [docs/guide.md](https://github.com/kar0777/KaroX/blob/46fe2d69a284d8e73b1cd926104c60a6e1f916b2/docs/guide.md#L333-L360), [src/karox6/mcp/runs.py](https://github.com/kar0777/KaroX/blob/46fe2d69a284d8e73b1cd926104c60a6e1f916b2/src/karox6/mcp/runs.py#L265-L291)
- Basis: structural
- Confidence: medium
- Caveats: Benchmark and maintainer governance are outside the installed runtime boundary.

### Absence scope

- Surfaces inspected: Standard CLI and manager operation, task/approval control, plugin management and provider configuration.
- Plausible first-party paths checked: Checked approval and plugin modes for an issue-specific escalation and feedback path governing deployment identity.
- Why no material first-party path remains: MCP controls settle current runs. Plugin and model settings change operating capabilities. Neither surface supplies an ultimate-policy adjudication loop.

## Recursion

The MCP host manages distinct primary task runs. An opted-in review session is specifically tasked with checking a primary session's product at the run recursion.

## Variety and escalation

Same-workspace admission, run approvals and cancellation regulate current interference and commitments. Provider facts and installed resources return observed or selected changes into subsequent sessions.

## Evidence gaps

Assessment used the frozen first-party source and documented modes. Benchmarks and live provider execution were outside the review.
