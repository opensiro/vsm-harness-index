---
harness_id: rookcode
project_name: rookcode
repository: https://github.com/tails1154/rookcode
review_ref: 434353aa10575952d10def691350d2e41fb691f1
reviewed_at: 2026-12-18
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
# rookcode

## Review boundary

- System in focus: One local rookcode installation's coding assistant/workspace and its shipped operational tools and operator surfaces.
- Purpose and identity: Local-first coding and interactive workspace assistance.
- Relevant environment: User tasks, model endpoints, local files/processes, remote tool services and available extension packages.
- Standard-distribution boundary: Rust CLI and web server, supported OpenAI-compatible/llama-server and Codex bridge modes, local persistent workspace, first-party plugins/skills/Store management interfaces.
- Credited operating / distribution surfaces: Native model/tool rounds, session/process manager, capability and config APIs, Store catalog and reviewed plugin installation; external models provide the operational choice via native integration.
- Adjacent first-party surfaces excluded from ownership: Repository contributor governance, CI/release/installer, external extension contents and the external Codex product's own organization; external MCP service behavior not assumed.
- First-party operating / deployment modes considered: Native CLI/web model loop; bridged Codex app-server turning off native Codex surfaces; configured plugins and operator management.
- Recursion level: One local assistant deployment. Multiple conversations do not by themselves establish interacting autonomous work units.
- Reviewed revision: 434353aa10575952d10def691350d2e41fb691f1
- Observation date: 2026-12-18
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Rust entrypoint implements native CLI/web model loop, an alternative Codex app-server bridge, persisted sessions, workspace and memory, process and extension management. Native model completion supplies structured tool calls; the dispatcher operates files, commands, persistent processes, memory and configured MCP/plugins. Workspace context and installed skills are loaded at turns. The web routes expose provider, sessions, direct process diagnostics, skills/plugins and external Store packages. Plugin manifests define enabled tools/channels; execution status is appended to a bounded metadata log. The shipped agent-specific plugin authoring skill describes user consent before install/enable. No external plugin's internal agents are credited.

## Operational model

One assistant performs requested coding/workspace operations: model selects calls, native runtime enforces file/shell policy and dispatches, returns tool outputs to the model for another decision, and stops on no calls or eight iterations. The user's deployment operator selects provider and extensions; live process actions are local operational controls. In the first-party Store mode, the operator can deliberately extend forthcoming tool capability through an external catalog and reviewed installation, independently of any one task.

## S1 — Operations

- State: A
- Function: Perform requested coding/workspace tasks.
- Disturbance / variety regulated: Varying goals, file states, command outcomes and tool selection.
- Decisive decision or feedback right: Select tool, arguments and whether to continue or finish.
- Decision owner: Configured model via rookcode native API loop.
- Supporting / enforcement mechanisms: Typed tool definitions, path and shell policy, process manager, eight-step cap, session/memory storage.
- Closure path: User task → model tool choice → actual dispatcher result → tool-role message → next completion or terminal response.
- Why this is / is not agent-owned: Without the model the dispatcher has no discretionary tool sequence or answer; the model owns local operation.
- Evidence: [src/main.rs#L2567-L2642](https://github.com/tails1154/rookcode/blob/434353aa10575952d10def691350d2e41fb691f1/src/main.rs#L2567-L2642); [src/main.rs#L3444-L3495](https://github.com/tails1154/rookcode/blob/434353aa10575952d10def691350d2e41fb691f1/src/main.rs#L3444-L3495); [src/main.rs#L4122-L4149](https://github.com/tails1154/rookcode/blob/434353aa10575952d10def691350d2e41fb691f1/src/main.rs#L4122-L4149); [src/main.rs#L4186-L4263](https://github.com/tails1154/rookcode/blob/434353aa10575952d10def691350d2e41fb691f1/src/main.rs#L4186-L4263); [src/main.rs#L4337-L4425](https://github.com/tails1154/rookcode/blob/434353aa10575952d10def691350d2e41fb691f1/src/main.rs#L4337-L4425)
- Basis: structural
- Confidence: high
- Caveats: No model-provider run was executed; bridge behavior is not used to credit Codex-internal functions.
- Boundary reachability: Native run_agent and run_web_agent both explicitly run the request/response/tool loop; registered plugin and MCP calls are routed to their native handlers.

## S2 — Coordination

- State: —
- Function: Attenuation of conflicting independent S1 operational units.
- Disturbance / variety regulated: Potential simultaneous conversations or process use.
- Decisive decision or feedback right: No shipped S2-specific discretionary owner evidenced.
- Decision owner: Single assistant per turn, deterministic runtime synchronization.
- Supporting / enforcement mechanisms: Shared web process-manager mutex; per-session conversation; process identifiers; CLI local process manager.
- Closure path: A browser session calls the same loop and serializes access to its shared process manager; no coordination decision/feedback among distinct operating units.
- Why this is / is not agent-owned: Mutex prevents concurrent infrastructure access, not an organizational agent coordination judgment.
- Evidence: [src/main.rs#L1944-L2020](https://github.com/tails1154/rookcode/blob/434353aa10575952d10def691350d2e41fb691f1/src/main.rs#L1944-L2020); [src/main.rs#L2567-L2642](https://github.com/tails1154/rookcode/blob/434353aa10575952d10def691350d2e41fb691f1/src/main.rs#L2567-L2642); [src/main.rs#L3444-L3495](https://github.com/tails1154/rookcode/blob/434353aa10575952d10def691350d2e41fb691f1/src/main.rs#L3444-L3495); [src/process.rs#L36-L130](https://github.com/tails1154/rookcode/blob/434353aa10575952d10def691350d2e41fb691f1/src/process.rs#L36-L130)
- Basis: structural
- Confidence: high
- Caveats: Independent incoming channels and generic plugin extensions are not a supplied S1 coordination organization.

### Absence scope

- Surfaces inspected: WebSocket and channel entrypoints, native CLI/web loops, manager and plugin channels.
- Plausible first-party paths checked: Multiple sessions, shared lock, independently started processes, plugin channels and external Codex branch.
- Why no material first-party path remains: No shipped distinct autonomous work-cell relationship in which S1 conflict is identified and an S2 response returns to both operations.

## S3 — Inside-and-now control

- State: —
- Function: Current regulation of whole installation commitments and resources.
- Disturbance / variety regulated: Task exceptions, long-lived processes, configuration and security constraints.
- Decisive decision or feedback right: No whole-system commitment/allocation decision path beyond task-level control and static host policy.
- Decision owner: Requesting user controls process actions; runtime enforces caps, profile and security checks.
- Supporting / enforcement mechanisms: Process list, output, stop/write endpoints, step limits and config update.
- Closure path: Process view → operator writes/terminates a selected process; task loop acts within fixed bounds.
- Why this is / is not agent-owned: Direct command intervention or settings change does not establish a whole-system current-control relation.
- Evidence: [src/main.rs#L1425-L1502](https://github.com/tails1154/rookcode/blob/434353aa10575952d10def691350d2e41fb691f1/src/main.rs#L1425-L1502); [src/main.rs#L1700-L1779](https://github.com/tails1154/rookcode/blob/434353aa10575952d10def691350d2e41fb691f1/src/main.rs#L1700-L1779); [src/main.rs#L3079-L3111](https://github.com/tails1154/rookcode/blob/434353aa10575952d10def691350d2e41fb691f1/src/main.rs#L3079-L3111); [src/main.rs#L3444-L3495](https://github.com/tails1154/rookcode/blob/434353aa10575952d10def691350d2e41fb691f1/src/main.rs#L3444-L3495); [src/main.rs#L4337-L4382](https://github.com/tails1154/rookcode/blob/434353aa10575952d10def691350d2e41fb691f1/src/main.rs#L4337-L4382)
- Basis: structural
- Confidence: high
- Caveats: The operator has real process control; no broader commitment bargain, cross-operation priority or accountability feedback is supplied.

### Absence scope

- Surfaces inspected: Process dashboard/API, session manager, config/security policy, native and bridge task execution.
- Plausible first-party paths checked: Process intervention, global configuration, approval and hard step caps; considered parent mode.
- Why no material first-party path remains: The observed endpoints target individual tools or configuration and do not supply a current whole-system resource/commitment decision feedback loop.

## S3* — Complementary audit

- State: —
- Function: Complementary independent judgment about operation claims.
- Disturbance / variety regulated: Possibility of misleading ordinary model/tool report.
- Decisive decision or feedback right: No independent audit judgment/returned correction owner.
- Decision owner: Same task agent and operator; metadata recorder is deterministic.
- Supporting / enforcement mechanisms: Process output, plugin test and bounded audit-log metadata.
- Closure path: Plugin invocations append success/time/size metadata; user can view and test a tool without a supplied separate audit judgment/feedback channel.
- Why this is / is not agent-owned: Execution telemetry and testing tools are not a distinct audit owner.
- Evidence: [README.md#L126-L139](https://github.com/tails1154/rookcode/blob/434353aa10575952d10def691350d2e41fb691f1/README.md#L126-L139); [src/main.rs#L1170-L1190](https://github.com/tails1154/rookcode/blob/434353aa10575952d10def691350d2e41fb691f1/src/main.rs#L1170-L1190); [src/plugin.rs#L483-L536](https://github.com/tails1154/rookcode/blob/434353aa10575952d10def691350d2e41fb691f1/src/plugin.rs#L483-L536); [src/main.rs#L1425-L1447](https://github.com/tails1154/rookcode/blob/434353aa10575952d10def691350d2e41fb691f1/src/main.rs#L1425-L1447)
- Basis: structural
- Confidence: high
- Caveats: The direct test endpoint provides an alternative probe but no function-specific independent audit judgment and feedback to current control.

### Absence scope

- Surfaces inspected: Plugin test and logs, process dashboard, native execution feedback, developer tests.
- Plausible first-party paths checked: Direct tool invocation versus normal agent call, raw process output and metadata log.
- Why no material first-party path remains: No supplied independent claim-based audit owner with a correction path; tests/CI sit outside runtime ownership.

## S4 — Outside-and-then intelligence

- State: P
- Function: Extend the installation capability for future work by selecting external plugin/channel options.
- Disturbance / variety regulated: Externally evolving available tools and extensions versus current capabilities/trust needs.
- Decisive decision or feedback right: Select which proposed external extension may be installed or enabled for subsequent work.
- Decision owner: Local deployment user/operator; first-party agent can recommend and prepare extensions but consent is reserved to the user.
- Supporting / enforcement mechanisms: Store catalog, review/approval workflow, repository/ref selection, manifest validation, native plugin loading and tool registration.
- Closure path: Fetch public Store catalog → inspect named option → operator chooses reviewed installation → copy validated plugin bundle → enabled plugin registered on later model requests.
- Why this is / is not agent-owned: Removing operator consent leaves no legitimate selection/installation decision in that supplied mode; agent authorship or tool execution is not autonomous capability authority.
- Evidence: [README.md#L116-L153](https://github.com/tails1154/rookcode/blob/434353aa10575952d10def691350d2e41fb691f1/README.md#L116-L153); [src/store.rs#L13-L53](https://github.com/tails1154/rookcode/blob/434353aa10575952d10def691350d2e41fb691f1/src/store.rs#L13-L53); [src/main.rs#L1054-L1079](https://github.com/tails1154/rookcode/blob/434353aa10575952d10def691350d2e41fb691f1/src/main.rs#L1054-L1079); [src/main.rs#L5562-L5607](https://github.com/tails1154/rookcode/blob/434353aa10575952d10def691350d2e41fb691f1/src/main.rs#L5562-L5607); [src/plugin.rs#L149-L195](https://github.com/tails1154/rookcode/blob/434353aa10575952d10def691350d2e41fb691f1/src/plugin.rs#L149-L195); [src/plugin.rs#L251-L273](https://github.com/tails1154/rookcode/blob/434353aa10575952d10def691350d2e41fb691f1/src/plugin.rs#L251-L273); [src/main.rs#L4122-L4147](https://github.com/tails1154/rookcode/blob/434353aa10575952d10def691350d2e41fb691f1/src/main.rs#L4122-L4147); [src/main.rs#L6023-L6079](https://github.com/tails1154/rookcode/blob/434353aa10575952d10def691350d2e41fb691f1/src/main.rs#L6023-L6079)
- Basis: structural
- Confidence: high
- Caveats: Credit the explicit parent-managed plugin capability path only; not generic memory, automatic learning, autonomous install, or verified external package quality. No external package was executed.
- Boundary reachability: Shipped Store API exposes catalog and named installation; install_store_item invokes plugin::install, and request_agent_completion discovers enabled plugin tools in the same distribution.
- External distinction: Live public extension metadata with repository/ref, path, kind, description and version, distinct from current local enabled tools.
- Future / prospective distinction: Operator chooses a new capability before its later use in tasks.
- Adaptation option generated: Named catalog plugin/channel or agent-prepared reviewed plugin; explicit approval-gated installation.
- Path back into current capability / S3: Install copies validated bundle into local plugin registry; enabled tools become model-callable under runtime policy on subsequent requests.

## S5 — Policy and identity

- State: —
- Function: Closure of ultimate deployment purpose/policy questions.
- Disturbance / variety regulated: User preferences, persona selection and persistent operating constraints.
- Decisive decision or feedback right: No supplied path resolving ultimate purpose or policy tension; bootstrap sets display identity/persona and preferences.
- Decision owner: User selects name/vibe and security config; host applies static policy; agent writes supplied files.
- Supporting / enforcement mechanisms: Bootstrap conversation, identity/soul files, config security profile and loaded context.
- Closure path: User chooses name/vibe → files persist → context reload; settings modify fixed security/provider configuration.
- Why this is / is not agent-owned: The bootstrap is a genuine persona-feedback loop but does not establish authority for revising the deployment purpose or resolving an ultimate policy matter.
- Evidence: [src/main.rs#L1944-L2020](https://github.com/tails1154/rookcode/blob/434353aa10575952d10def691350d2e41fb691f1/src/main.rs#L1944-L2020); [src/main.rs#L4630-L4656](https://github.com/tails1154/rookcode/blob/434353aa10575952d10def691350d2e41fb691f1/src/main.rs#L4630-L4656); [src/main.rs#L5984-L6015](https://github.com/tails1154/rookcode/blob/434353aa10575952d10def691350d2e41fb691f1/src/main.rs#L5984-L6015); [src/main.rs#L6082-L6152](https://github.com/tails1154/rookcode/blob/434353aa10575952d10def691350d2e41fb691f1/src/main.rs#L6082-L6152); [src/main.rs#L1721-L1779](https://github.com/tails1154/rookcode/blob/434353aa10575952d10def691350d2e41fb691f1/src/main.rs#L1721-L1779); [src/main.rs#L3079-L3111](https://github.com/tails1154/rookcode/blob/434353aa10575952d10def691350d2e41fb691f1/src/main.rs#L3079-L3111)
- Basis: structural
- Confidence: high
- Caveats: The user has local authority over presentation and setup; no positive S5 claim from identity-labeled files alone.

### Absence scope

- Surfaces inspected: Bootstrap and agent templates, workspace context, settings and security profiles, plugin consent, file tools.
- Plausible first-party paths checked: Name/vibe user response and durable files, security profile choice, extension approval, generic editable workspace.
- Why no material first-party path remains: Observed changes are persona, operating preferences and capability/permission configuration, not a supplied identity/ultimate-purpose decision and return path; arbitrary file editing is not a governance constructor.

## Recursion

No viable nested operational organization established: processes and tool services perform supporting execution; independent conversations do not establish recursive metasystems.

## Variety and escalation

Model absorbs local goal and tool-outcome variation; bounded calls, policy and process timeouts attenuate operating variety. User can manage persistent processes or approve plugin acquisition. No distinct algedonic channel or organizational escalation claim.

## Evidence gaps

Pinned source review only; no live provider, installation or multi-session fault-injection test. External Store item internals, Codex internal implementation and third-party MCP behavior are not credited. Negative states are bounded by shipped first-party modes, not future extensibility.
