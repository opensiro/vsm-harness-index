---
harness_id: airlock
project_name: Airlock
repository: https://github.com/lemonadesaltbagel/airlock
review_ref: 4cb5ee82a1cd194b4280ebdaef33d4b09cc9b758
reviewed_at: 2026-12-06
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: —
autonomy_s3: —
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---

# Airlock

## Review boundary

- System in focus: One Airlock coding session operated against one local project.
- Purpose and identity: Apply local model-led coding changes with operator-controlled external consults and runtime constraints.
- Relevant environment: Workspace, host OS, operator, configured model endpoints and optional external consultant.
- Standard-distribution boundary: The source-distributed CLI, local agent process, parent process, gateway, sandbox and ledger.
- Credited operating / distribution surfaces: Native coding tools, completion follow-up, consult tool, gateway, egress decisions, ledger and operator diagnostics.
- Adjacent first-party surfaces excluded from ownership: Development CI and test fixtures, provider internals and repository maintainer governance.
- First-party operating / deployment modes considered: Default sandboxed local run, consult disabled or enabled with supported approval modes, quality role selected at startup, diagnostic and log commands, and dev-cloud and unsandboxed test modes checked for alternate paths.
- Recursion level: One project coding session. The consultation is a supporting service within that session.
- Reviewed revision: 4cb5ee82a1cd194b4280ebdaef33d4b09cc9b758
- Observation date: 2026-12-06
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The CLI runs one model-facing child process and a trusted parent hosting the gateway, execution guards, and log. It mounts coding tools and optionally a consult tool in the child. The parent records decision and session events. [apps/airlock/src/main.ts](https://github.com/lemonadesaltbagel/airlock/blob/4cb5ee82a1cd194b4280ebdaef33d4b09cc9b758/apps/airlock/src/main.ts#L51-L99), [apps/airlock/src/session.ts](https://github.com/lemonadesaltbagel/airlock/blob/4cb5ee82a1cd194b4280ebdaef33d4b09cc9b758/apps/airlock/src/session.ts#L140-L199), [apps/airlock/src/agent-main.ts](https://github.com/lemonadesaltbagel/airlock/blob/4cb5ee82a1cd194b4280ebdaef33d4b09cc9b758/apps/airlock/src/agent-main.ts#L26-L65), [apps/airlock/src/session.ts](https://github.com/lemonadesaltbagel/airlock/blob/4cb5ee82a1cd194b4280ebdaef33d4b09cc9b758/apps/airlock/src/session.ts#L233-L289)

## Operational model

The local task model chooses edits, tests and tool calls in a project. A consultant can return advice on a single stuck point. The operator owns explicit permission responses, which the broker applies to individual requests. [packages/agent/src/create-agent.ts](https://github.com/lemonadesaltbagel/airlock/blob/4cb5ee82a1cd194b4280ebdaef33d4b09cc9b758/packages/agent/src/create-agent.ts#L60-L104), [apps/airlock/src/session.ts](https://github.com/lemonadesaltbagel/airlock/blob/4cb5ee82a1cd194b4280ebdaef33d4b09cc9b758/apps/airlock/src/session.ts#L98-L120), [packages/consult/src/service.ts](https://github.com/lemonadesaltbagel/airlock/blob/4cb5ee82a1cd194b4280ebdaef33d4b09cc9b758/packages/consult/src/service.ts#L162-L204)

## S1 — Operations

- State: A
- Function: Perform a requested coding task and verify the resulting workspace changes.
- Disturbance / variety regulated: Task requirements, file contents, command outputs and failed checks.
- Decisive decision or feedback right: Select which code and checks to run and how to continue after tool observations.
- Decision owner: The configured coding model in the native agent loop.
- Supporting / enforcement mechanisms: Workspace tools, OS constraints, gateway, stuck detector and a one-time completion prompt.
- Closure path: The task model consumes tool outcomes and can revise the workspace before returning a result.
- Boundary reachability: The CLI starts the model-facing child with the packaged tools and prompts the given task through that runtime.
- Why this is / is not agent-owned: The model drives task choices within a supplied action/observation loop.
- Evidence: [apps/airlock/src/agent-main.ts](https://github.com/lemonadesaltbagel/airlock/blob/4cb5ee82a1cd194b4280ebdaef33d4b09cc9b758/apps/airlock/src/agent-main.ts#L26-L67), [packages/agent/src/create-agent.ts](https://github.com/lemonadesaltbagel/airlock/blob/4cb5ee82a1cd194b4280ebdaef33d4b09cc9b758/packages/agent/src/create-agent.ts#L60-L104), [packages/agent/src/completion-check.ts](https://github.com/lemonadesaltbagel/airlock/blob/4cb5ee82a1cd194b4280ebdaef33d4b09cc9b758/packages/agent/src/completion-check.ts#L8-L19)
- Basis: structural
- Confidence: high
- Caveats: A working configured model endpoint is required. This is static reachability evidence.

## S2 — Coordination

- State: —
- Function: No supplied inter-unit coordination function established at the reviewed recursion.
- Disturbance / variety regulated: The checked candidate was interference between a coding worker and another operating worker.
- Decisive decision or feedback right: No first-party right allocates or revises coordination between peers.
- Decision owner: Only a single coding work owner is active per CLI session.
- Supporting / enforcement mechanisms: Role selection, consult request transport and a sandbox.
- Closure path: The consultant replies to the active worker as an advisory tool.
- Boundary reachability: One role is selected per invocation. Consult is optional.
- Why this is / is not agent-owned: The consulting model answers a bounded request and lacks a separate project-operating unit with overlapping autonomy.
- Evidence: [apps/airlock/src/main.ts](https://github.com/lemonadesaltbagel/airlock/blob/4cb5ee82a1cd194b4280ebdaef33d4b09cc9b758/apps/airlock/src/main.ts#L55-L95), [apps/airlock/src/agent-main.ts](https://github.com/lemonadesaltbagel/airlock/blob/4cb5ee82a1cd194b4280ebdaef33d4b09cc9b758/apps/airlock/src/agent-main.ts#L26-L44), [packages/consult/src/service.ts](https://github.com/lemonadesaltbagel/airlock/blob/4cb5ee82a1cd194b4280ebdaef33d4b09cc9b758/packages/consult/src/service.ts#L162-L204)
- Basis: structural
- Confidence: medium
- Caveats: Separate users can independently launch multiple CLI sessions.

### Absence scope

- Surfaces inspected: CLI launch and role bindings, consult handling and workspace/sandbox wiring.
- Plausible first-party paths checked: Loop versus quality role coexistence, model consultation as a potential separate operation, and independent invocations sharing a project.
- Why no material first-party path remains: A normal session instantiates one coding role. Consult replies feed that worker, and the CLI supplies no cross-session work-conflict feedback.

## S3 — Inside-and-now control

- State: —
- Function: No supplied discretionary whole-current session control loop established.
- Disturbance / variety regulated: Repeated failing checks, spend of the current attempt, egress requests and session interruption.
- Decisive decision or feedback right: The reviewed steering and permission decisions apply to local triggers and requests.
- Decision owner: Worker handles task actions; operator decides individual permission and interruption requests.
- Supporting / enforcement mechanisms: Stuck detector, single-request permissions, execution cap and post-run ledger.
- Closure path: A failed-test trigger calls for consultation; a permission decision gates the requested action.
- Boundary reachability: Permission and interruption paths are available in the normal CLI.
- Why this is / is not agent-owned: The readout and interrupts supply operator involvement without a whole-current commitment view and decision loop.
- Evidence: [packages/agent/src/stuck.ts](https://github.com/lemonadesaltbagel/airlock/blob/4cb5ee82a1cd194b4280ebdaef33d4b09cc9b758/packages/agent/src/stuck.ts#L44-L80), [apps/airlock/src/session.ts](https://github.com/lemonadesaltbagel/airlock/blob/4cb5ee82a1cd194b4280ebdaef33d4b09cc9b758/apps/airlock/src/session.ts#L98-L124), [apps/airlock/src/session.ts](https://github.com/lemonadesaltbagel/airlock/blob/4cb5ee82a1cd194b4280ebdaef33d4b09cc9b758/apps/airlock/src/session.ts#L258-L289), [apps/airlock/src/main.ts](https://github.com/lemonadesaltbagel/airlock/blob/4cb5ee82a1cd194b4280ebdaef33d4b09cc9b758/apps/airlock/src/main.ts#L102-L135)
- Basis: structural
- Confidence: medium
- Caveats: An operator may supervise through tools outside Airlock.

### Absence scope

- Surfaces inspected: CLI run/approval/egress controls, event stream, ledger reader, termination and stuck recovery.
- Plausible first-party paths checked: Operator supervision, repeated-test steering, consult budget and ledger-driven intervention.
- Why no material first-party path remains: The packaged paths cover single request approval, session stop and mechanical steering. No unified current-control decision path over commitments and feedback is supplied.

## S3* — Complementary audit

- State: —
- Function: No supplied agentic complementary audit with corrective closure established.
- Disturbance / variety regulated: False completion claims and divergence from sandbox constraints.
- Decisive decision or feedback right: No separate audit judgment over operational evidence is bound to rework or a control disposition.
- Decision owner: The producing model performs the completion check. The operator reads diagnostics.
- Supporting / enforcement mechanisms: Diagnostic canaries, verified ledger, host-side autorun snapshot and comparison.
- Closure path: Completion results go back through the producer; host diagnostics and autorun findings are reported.
- Boundary reachability: The CLI ships doctor and log commands, and the run wrapper checks for autorun changes after exit.
- Why this is / is not agent-owned: Diagnostics directly observe infrastructure and changed autorun files, but no audit actor and corrective return are wired for those observations.
- Evidence: [apps/airlock/src/agent-main.ts](https://github.com/lemonadesaltbagel/airlock/blob/4cb5ee82a1cd194b4280ebdaef33d4b09cc9b758/apps/airlock/src/agent-main.ts#L39-L45), [packages/agent/src/completion-check.ts](https://github.com/lemonadesaltbagel/airlock/blob/4cb5ee82a1cd194b4280ebdaef33d4b09cc9b758/packages/agent/src/completion-check.ts#L8-L19), [apps/airlock/src/main.ts](https://github.com/lemonadesaltbagel/airlock/blob/4cb5ee82a1cd194b4280ebdaef33d4b09cc9b758/apps/airlock/src/main.ts#L102-L153), [apps/airlock/src/session.ts](https://github.com/lemonadesaltbagel/airlock/blob/4cb5ee82a1cd194b4280ebdaef33d4b09cc9b758/apps/airlock/src/session.ts#L266-L284)
- Basis: structural
- Confidence: medium
- Caveats: The doctor command tests a concrete control claim and is separate from task self-checking.

### Absence scope

- Surfaces inspected: Completion follow-up, quality role, consultant, doctor, log and post-run autorun comparison.
- Plausible first-party paths checked: Independent quality role auditing a producer, external consultation on work claims, and canary/autorun findings driving a control response.
- Why no material first-party path remains: Quality is a separately selected task role. The consultant supplies advice. Diagnostics report to the operator without an audit-specific correction or decision return in the supported workflow.

## S4 — Outside-and-then intelligence

- State: —
- Function: No supplied prospective operating-capability adaptation loop established.
- Disturbance / variety regulated: Provider policy changes and recurring task failure are plausible inputs.
- Decisive decision or feedback right: No shipped actor evaluates and adopts a durable capability change from those inputs.
- Decision owner: Operator chooses a packaged profile and the task model consumes current-task advice.
- Supporting / enforcement mechanisms: Static provider policies, profile configuration and the consult gateway.
- Closure path: Consultation replies go to the current task. Policy summaries are displayed.
- Boundary reachability: Profile, policy lookup and consult paths are exposed by the CLI.
- Why this is / is not agent-owned: The examined feedback guides the current repair or informs the operator about existing options.
- Evidence: [apps/airlock/src/session.ts](https://github.com/lemonadesaltbagel/airlock/blob/4cb5ee82a1cd194b4280ebdaef33d4b09cc9b758/apps/airlock/src/session.ts#L201-L212), [apps/airlock/src/main.ts](https://github.com/lemonadesaltbagel/airlock/blob/4cb5ee82a1cd194b4280ebdaef33d4b09cc9b758/apps/airlock/src/main.ts#L207-L229), [packages/agent/src/profiles.ts](https://github.com/lemonadesaltbagel/airlock/blob/4cb5ee82a1cd194b4280ebdaef33d4b09cc9b758/packages/agent/src/profiles.ts#L58-L86), [packages/consult/src/service.ts](https://github.com/lemonadesaltbagel/airlock/blob/4cb5ee82a1cd194b4280ebdaef33d4b09cc9b758/packages/consult/src/service.ts#L190-L204), [README.md](https://github.com/lemonadesaltbagel/airlock/blob/4cb5ee82a1cd194b4280ebdaef33d4b09cc9b758/README.md#L79-L93)
- Basis: structural
- Confidence: medium
- Caveats: The project roadmap concerns future developer work.

### Absence scope

- Surfaces inspected: Provider disclosures and profiles, consult path, ledger persistence and published roadmap.
- Plausible first-party paths checked: Consult advice as reusable capability, provider-policy drift as a prospectively evaluated change, and cumulative ledger feedback.
- Why no material first-party path remains: Advice is current-task input, provider data is displayed, and the installed runtime has no closed adoption pipeline.

## S5 — Policy and identity

- State: —
- Function: No supplied ultimate-purpose or policy adjudication route established.
- Disturbance / variety regulated: Potential conflict between privacy constraints and external assistance.
- Decisive decision or feedback right: The supported decisions select available settings or approve individual actions under preset policy.
- Decision owner: Operator owns configuration and specific grants; no policy-resolution actor is supplied.
- Supporting / enforcement mechanisms: Profiles, allow lists, project policy files and consult approval modes.
- Closure path: Selected options constrain later tool or outbound requests in the session.
- Boundary reachability: The CLI exposes the settings and passes approval and host constraints into the session.
- Why this is / is not agent-owned: The decision paths enforce or configure declared boundaries without adjudicating an ultimate mandate.
- Evidence: [apps/airlock/src/main.ts](https://github.com/lemonadesaltbagel/airlock/blob/4cb5ee82a1cd194b4280ebdaef33d4b09cc9b758/apps/airlock/src/main.ts#L51-L99), [apps/airlock/src/main.ts](https://github.com/lemonadesaltbagel/airlock/blob/4cb5ee82a1cd194b4280ebdaef33d4b09cc9b758/apps/airlock/src/main.ts#L173-L205), [apps/airlock/src/session.ts](https://github.com/lemonadesaltbagel/airlock/blob/4cb5ee82a1cd194b4280ebdaef33d4b09cc9b758/apps/airlock/src/session.ts#L98-L124), [packages/consult/src/service.ts](https://github.com/lemonadesaltbagel/airlock/blob/4cb5ee82a1cd194b4280ebdaef33d4b09cc9b758/packages/consult/src/service.ts#L162-L179)
- Basis: structural
- Confidence: medium
- Caveats: Local project owners can set policy externally.

### Absence scope

- Surfaces inspected: Profile checks, initialization, per-project consult settings, human prompts and operating limits.
- Plausible first-party paths checked: Consult approval as parent identity policy, profile selection as mandate adjudication, and escalation of protected-resource conflicts.
- Why no material first-party path remains: The reviewed paths apply preset constraints or scoped permissions. No identity/policy dispute goes to an authority and returns as adjudicated ongoing policy.

## Recursion

The coding model, tool execution, host broker and consultant form one session around an operator's workspace. Repository governance and model-service institutions sit outside that recursion.

## Variety and escalation

Workspace outcomes and diagnostics return through tool responses. Repeated failures can trigger an optional consultation, and an operator response resolves permission requests inside the shipped session wrapper.

## Evidence gaps

Pinned source and documentation only. No live model or sandbox run was performed. The assessment makes no claim about the security or privacy effectiveness of the controls.
