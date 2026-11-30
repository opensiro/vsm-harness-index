---
harness_id: apinex-cli
project_name: APInex CLI
repository: https://github.com/Apinex-AI/APInex-CLI
review_ref: a12aa71e8baa867d68476824073d8330294283cb
reviewed_at: 2026-11-30
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: —
autonomy_s3: —
autonomy_s3_star: —
autonomy_s4: P
autonomy_s5: —
---

# APInex CLI

## Review boundary

- System in focus: One installed APInex CLI coding workspace and the package used by its operator.
- Purpose and identity: Use the APInex service to inspect, modify and test a local code workspace.
- Relevant environment: Node.js, terminal, workspace files, APInex OAuth and model service, and npm distribution.
- Standard-distribution boundary: npm launchers, shipped Node sources, the interactive coding loop, text-only pipe commands and package upgrade commands.
- Credited operating / distribution surfaces: Interactive TUI tool loop, persisted local sessions, provider model catalog, operator permission controls and the bundled updater.
- Adjacent first-party surfaces excluded from ownership: APInex provider internals, npm registry decisions, CI tests and project maintainers' workflows.
- First-party operating / deployment modes considered: Interactive and resumed coding turns, one-shot text service, and owner-initiated package upgrade.
- Recursion level: One CLI workspace and its installed runtime.
- Reviewed revision: a12aa71e8baa867d68476824073d8330294283cb
- Observation date: 2026-11-30
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The npm launcher enters main, which chooses a TUI or a text-only mode. The TUI streams model responses with a workspace tool schema, dispatches model-selected calls through the runtime and records outputs or errors for the next turn. The same process saves conversation state and shows account and version information.

[package.json](https://github.com/Apinex-AI/APInex-CLI/blob/a12aa71e8baa867d68476824073d8330294283cb/package.json#L16-L22) · [bin/apinex.mjs](https://github.com/Apinex-AI/APInex-CLI/blob/a12aa71e8baa867d68476824073d8330294283cb/bin/apinex.mjs#L1-L13) · [src/index.mjs](https://github.com/Apinex-AI/APInex-CLI/blob/a12aa71e8baa867d68476824073d8330294283cb/src/index.mjs#L2347-L2360) · [src/index.mjs](https://github.com/Apinex-AI/APInex-CLI/blob/a12aa71e8baa867d68476824073d8330294283cb/src/index.mjs#L3822-L3929) · [src/index.mjs](https://github.com/Apinex-AI/APInex-CLI/blob/a12aa71e8baa867d68476824073d8330294283cb/src/index.mjs#L3977-L3989)

## Operational model

The model in the interactive TUI is the operational unit for code investigation and editing. The provider supplies inference and a model catalog. The operator retains account, tool-permission and installation authority. The one-shot pipe command sends text without a local tool loop.

## S1 — Operations

- State: A
- Function: Carry out a coding or repository investigation task in the interactive TUI.
- Disturbance / variety regulated: Unknown file state, tool errors, conversation context and unfinished work.
- Decisive decision or feedback right: Choose tool calls, react to their results and return a final response.
- Decision owner: The model working through the packaged APInex TUI.
- Supporting / enforcement mechanisms: Tool definitions, local execution and validation, permission prompts, streaming transport, turn limits and session persistence.
- Closure path: Tool outputs and errors enter history under their call IDs and are available to subsequent inference. The finished transcript is saved.
- Boundary reachability: The npm launcher enters the stock TUI, which passes AGENT_TOOLS to inference and executes returned tool calls.
- Why this is / is not agent-owned: The model supplies the operational choice. The Node runtime bounds and carries out the choice.
- Evidence: [src/index.mjs](https://github.com/Apinex-AI/APInex-CLI/blob/a12aa71e8baa867d68476824073d8330294283cb/src/index.mjs#L3822-L3882) · [src/index.mjs](https://github.com/Apinex-AI/APInex-CLI/blob/a12aa71e8baa867d68476824073d8330294283cb/src/index.mjs#L3903-L3929) · [src/index.mjs](https://github.com/Apinex-AI/APInex-CLI/blob/a12aa71e8baa867d68476824073d8330294283cb/src/index.mjs#L3931-L3989) · [package.json](https://github.com/Apinex-AI/APInex-CLI/blob/a12aa71e8baa867d68476824073d8330294283cb/package.json#L16-L22)
- Basis: structural
- Confidence: high
- Caveats: S1 is established by the interactive coding mode. The pipe mode sends a text-only request.

## S2 — Coordination

- State: —
- Function: No inter-S1 coordination function is supplied.
- Disturbance / variety regulated: More than one model response or tool result could be misread as an independent operational unit.
- Decisive decision or feedback right: No function-specific decisive path was established.
- Decision owner: No evidenced decision owner at this boundary.
- Supporting / enforcement mechanisms: Sequential tool dispatch and model-based context compression.
- Closure path: The process consumes calls through a single history. The stateless compression request summarizes that history and has no separate coding commitment or interference-disposition path.
- Boundary reachability: The cited code is part of the assessed source distribution.
- Why this is / is not agent-owned: The process consumes calls through a single history. The stateless compression request summarizes that history and has no separate coding commitment or interference-disposition path.
- Evidence: [src/index.mjs](https://github.com/Apinex-AI/APInex-CLI/blob/a12aa71e8baa867d68476824073d8330294283cb/src/index.mjs#L1648-L1768) · [src/index.mjs](https://github.com/Apinex-AI/APInex-CLI/blob/a12aa71e8baa867d68476824073d8330294283cb/src/index.mjs#L3726-L3770) · [src/index.mjs](https://github.com/Apinex-AI/APInex-CLI/blob/a12aa71e8baa867d68476824073d8330294283cb/src/index.mjs#L3822-L3929)
- Basis: structural
- Confidence: moderate
- Caveats: Source inspection at the pinned revision.

### Absence scope

- Surfaces inspected: Bundled tool registry, iterative TUI and context compaction.
- Plausible first-party paths checked: Delegated coding actors, peer scheduling and reconciliation among independently committed task owners.
- Why no material first-party path remains: The process consumes calls through a single history. The stateless compression request summarizes that history and has no separate coding commitment or interference-disposition path.

## S3 — Inside-and-now control

- State: —
- Function: No whole-workspace current-control loop is established.
- Disturbance / variety regulated: A live request can exceed limits, cost more than expected or need cancellation.
- Decisive decision or feedback right: No function-specific decisive path was established.
- Decision owner: No evidenced decision owner at this boundary.
- Supporting / enforcement mechanisms: Usage display, model selection, abort control, account queries and action permission prompts.
- Closure path: Controls change one request, a tool decision or the inference setting. The code reviewed supplies no whole-system view of multiple live commitments with returned priority or resource adjudication at this recursion.
- Boundary reachability: The cited code is part of the assessed source distribution.
- Why this is / is not agent-owned: Controls change one request, a tool decision or the inference setting. The code reviewed supplies no whole-system view of multiple live commitments with returned priority or resource adjudication at this recursion.
- Evidence: [src/index.mjs](https://github.com/Apinex-AI/APInex-CLI/blob/a12aa71e8baa867d68476824073d8330294283cb/src/index.mjs#L3649-L3683) · [src/index.mjs](https://github.com/Apinex-AI/APInex-CLI/blob/a12aa71e8baa867d68476824073d8330294283cb/src/index.mjs#L3822-L3860) · [src/index.mjs](https://github.com/Apinex-AI/APInex-CLI/blob/a12aa71e8baa867d68476824073d8330294283cb/src/index.mjs#L4110-L4250) · [src/index.mjs](https://github.com/Apinex-AI/APInex-CLI/blob/a12aa71e8baa867d68476824073d8330294283cb/src/index.mjs#L1979-L2007)
- Basis: structural
- Confidence: moderate
- Caveats: Source inspection at the pinned revision.

### Absence scope

- Surfaces inspected: Account refresh and picker, TUI loop, permission callback and interruption handler.
- Plausible first-party paths checked: Operator management of competing commitments and model-side whole-system control alongside local permissions.
- Why no material first-party path remains: Controls change one request, a tool decision or the inference setting. The code reviewed supplies no whole-system view of multiple live commitments with returned priority or resource adjudication at this recursion.

## S3* — Complementary audit

- State: —
- Function: No complementary audit finding loop is shipped.
- Disturbance / variety regulated: A completion transcript can omit errors or misrepresent changes.
- Decisive decision or feedback right: No function-specific decisive path was established.
- Decision owner: No evidenced decision owner at this boundary.
- Supporting / enforcement mechanisms: Raw tool results, visible diff rendering and normal tool-based testing.
- Closure path: The same coding actor receives tool results and reports completion. A separately mandated actor with complementary workspace evidence and a disposition path into control is absent in the shipped modes.
- Boundary reachability: The cited code is part of the assessed source distribution.
- Why this is / is not agent-owned: The same coding actor receives tool results and reports completion. A separately mandated actor with complementary workspace evidence and a disposition path into control is absent in the shipped modes.
- Evidence: [src/index.mjs](https://github.com/Apinex-AI/APInex-CLI/blob/a12aa71e8baa867d68476824073d8330294283cb/src/index.mjs#L2347-L2360) · [src/index.mjs](https://github.com/Apinex-AI/APInex-CLI/blob/a12aa71e8baa867d68476824073d8330294283cb/src/index.mjs#L2400-L2426) · [src/index.mjs](https://github.com/Apinex-AI/APInex-CLI/blob/a12aa71e8baa867d68476824073d8330294283cb/src/index.mjs#L3822-L3946)
- Basis: structural
- Confidence: moderate
- Caveats: Source inspection at the pinned revision.

### Absence scope

- Surfaces inspected: TUI tool schema, diff renderer, main loop and text-only stream.
- Plausible first-party paths checked: Independent source or test inspection with an audit decision returned to a workspace controller.
- Why no material first-party path remains: The same coding actor receives tool results and reports completion. A separately mandated actor with complementary workspace evidence and a disposition path into control is absent in the shipped modes.

## S4 — Outside-and-then intelligence

- State: P
- Function: Let the package operator choose a prospective operating capability revision when a new upstream release is offered.
- Disturbance / variety regulated: The external package distribution and service can publish a newer release or mark an update critical.
- Decisive decision or feedback right: Decide whether to apply the offered package update and restart the installed runtime.
- Decision owner: The operator of the installed CLI.
- Supporting / enforcement mechanisms: Cached and live npm/service lookups, version comparison, release notice and the bundled npm installation command.
- Closure path: The operator chooses the TUI or CLI update command after seeing the release notice. Successful installation is reported, and the next launch loads the installed release.
- Boundary reachability: The stock TUI triggers update notices and handles /update. The installed CLI also dispatches update directly.
- Why this is / is not agent-owned: Automation detects and installs the offered release when invoked. The operator decides whether and when the adaptation is applied.
- Evidence: [src/index.mjs](https://github.com/Apinex-AI/APInex-CLI/blob/a12aa71e8baa867d68476824073d8330294283cb/src/index.mjs#L948-L1027) · [src/index.mjs](https://github.com/Apinex-AI/APInex-CLI/blob/a12aa71e8baa867d68476824073d8330294283cb/src/index.mjs#L2525-L2549) · [src/index.mjs](https://github.com/Apinex-AI/APInex-CLI/blob/a12aa71e8baa867d68476824073d8330294283cb/src/index.mjs#L3486-L3512) · [src/index.mjs](https://github.com/Apinex-AI/APInex-CLI/blob/a12aa71e8baa867d68476824073d8330294283cb/src/index.mjs#L4960-L4975)
- Basis: structural
- Confidence: moderate
- Caveats: The install command fetches npm latest and does not pin the compared version. The finding concerns the bundled parent-controlled upgrade path, with no live installation test.
- External distinction: Registry and service release metadata, changelog and critical flag.
- Future / prospective distinction: A newer package revision is offered while the current installed process continues running.
- Adaptation option generated: The foreground notice offers the current-to-new release change and a native upgrade action.
- Path back into current capability / S3: Operator approval by invoking update causes package installation. Restart runs the new package.

## S5 — Policy and identity

- State: —
- Function: No runtime identity or ultimate-policy decision path is supplied.
- Disturbance / variety regulated: Project instructions can conflict with the shipped coding role or service policy.
- Decisive decision or feedback right: No function-specific decisive path was established.
- Decision owner: No evidenced decision owner at this boundary.
- Supporting / enforcement mechanisms: Startup project rules, fixed policy ordering, permission controls and fixed service origins.
- Closure path: Project rules influence task prompts within fixed invariants. The code does not escalate an identity-level disagreement and return a new standing mandate to the assessed CLI.
- Boundary reachability: The cited code is part of the assessed source distribution.
- Why this is / is not agent-owned: Project rules influence task prompts within fixed invariants. The code does not escalate an identity-level disagreement and return a new standing mandate to the assessed CLI.
- Evidence: [src/index.mjs](https://github.com/Apinex-AI/APInex-CLI/blob/a12aa71e8baa867d68476824073d8330294283cb/src/index.mjs#L125-L200) · [src/policy.mjs](https://github.com/Apinex-AI/APInex-CLI/blob/a12aa71e8baa867d68476824073d8330294283cb/src/policy.mjs#L1-L32) · [src/index.mjs](https://github.com/Apinex-AI/APInex-CLI/blob/a12aa71e8baa867d68476824073d8330294283cb/src/index.mjs#L1979-L1998)
- Basis: structural
- Confidence: moderate
- Caveats: Source inspection at the pinned revision.

### Absence scope

- Surfaces inspected: Project-rule lookup and prompt composition, service-origin restrictions, menu controls and local permission handling.
- Plausible first-party paths checked: A legitimate parent adjudication that can change the coding system's purpose or ultimate policy.
- Why no material first-party path remains: Project rules influence task prompts within fixed invariants. The code does not escalate an identity-level disagreement and return a new standing mandate to the assessed CLI.

## Distributed OSS parent arrangement

The workspace operator owns authorization and package adoption. Governance of the upstream repository and the external provider belongs to their own organizational recursions.

## Self-hosted and non-human modes

The public CLI distribution requires the APInex service in ordinary operation. The loopback origin branch is scoped to test fixtures. Text pipes and the TUI are both supplied first-party modes.

## Recursion

One active TUI turn holds a single operational coding context, with successive tools and model requests. The inference service is an external dependency.

## Variety and escalation

Tool schemas, fixed permission policy, bounded loops and context compression constrain operating variety. The CLI shows tool, model, account and release feedback to its operator.

## Evidence gaps

Static source inspection. No live provider request, OAuth, package update or tool test was executed. Backend model quality and package-version alignment were outside the evidence boundary.
