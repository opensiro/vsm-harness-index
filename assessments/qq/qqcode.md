---
harness_id: qqcode
project_name: QQcode
repository: https://github.com/qnguyen3/qqcode
review_ref: be6a96ce73998b00f12217255d612d907800fe7e
reviewed_at: 2026-11-30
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

# QQcode

## Review boundary

- System in focus: The QQcode 1.2.0 coding-session runtime at its own source revision, including CLI, ACP and the shipped single-session action wrapper.
- Purpose and identity: Let a model inspect and change a workspace while exposing distinct planning and execution supervision modes.
- Relevant environment: Local workspace, configured provider, terminal or ACP client, optional user tool servers, and project operator.
- Standard-distribution boundary: First-party qqcode and qqcode-acp entry points and their core libraries, as published from this checkout.
- Credited operating / distribution surfaces: Model loop, built-in tools and configuration, Textual and ACP plan callbacks, and the bundled action wrapper.
- Adjacent first-party surfaces excluded from ownership: Mistral Vibe outside this fork, arbitrary client or workflow logic, third-party plugin internals, contributor CI and release/test workflows.
- First-party operating / deployment modes considered: Interactive manual and auto-approve execution, interactive planning, ACP sessions, and headless invocation.
- Recursion level: One current workspace task/session. Separate ACP sessions and externally authored workflow jobs are outside the same controlled recursion.
- Reviewed revision: be6a96ce73998b00f12217255d612d907800fe7e
- Observation date: 2026-11-30
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The project's Python entry points instantiate the Vibe-derived Agent. It streams or requests model responses, resolves and invokes tool calls, persists interactions, and loops over the resulting tool messages. Terminal and ACP wire approval callbacks into the same core. The separately shipped composite action invokes headless CLI execution on its supplied task.

[pyproject.toml](https://github.com/qnguyen3/qqcode/blob/be6a96ce73998b00f12217255d612d907800fe7e/pyproject.toml#L65-L71) · [vibe/core/agent.py](https://github.com/qnguyen3/qqcode/blob/be6a96ce73998b00f12217255d612d907800fe7e/vibe/core/agent.py#L313-L370) · [vibe/core/agent.py](https://github.com/qnguyen3/qqcode/blob/be6a96ce73998b00f12217255d612d907800fe7e/vibe/core/agent.py#L380-L410) · [vibe/core/agent.py](https://github.com/qnguyen3/qqcode/blob/be6a96ce73998b00f12217255d612d907800fe7e/vibe/core/agent.py#L609-L651) · [action.yml](https://github.com/qnguyen3/qqcode/blob/be6a96ce73998b00f12217255d612d907800fe7e/action.yml#L49-L64) · [vibe/core/prompts/plan_mode.md](https://github.com/qnguyen3/qqcode/blob/be6a96ce73998b00f12217255d612d907800fe7e/vibe/core/prompts/plan_mode.md#L31-L52) · [vibe/core/agent.py](https://github.com/qnguyen3/qqcode/blob/be6a96ce73998b00f12217255d612d907800fe7e/vibe/core/agent.py#L616-L675)

## Operational model

A session is the operational unit. The model decides the action sequence for the current coding task. In the first-party planning mode the project operator chooses whether the structured implementation plan may run and which execution approval regime applies.

## S1 — Operations

- State: A
- Function: Carry out a coding or investigation task using feedback from workspace tools.
- Disturbance / variety regulated: Uncertain source state, rejected or failed tool actions and model responses.
- Decisive decision or feedback right: Select tools, interpret results and choose subsequent actions until the task settles.
- Decision owner: The model in the packaged QQcode Agent loop.
- Supporting / enforcement mechanisms: Tool registry, configured inference backend, interaction history, permissions and middleware limits.
- Closure path: The Agent invokes selected tools, adds tool outputs to the conversation and advances model turns until completion or a defined interruption.
- Boundary reachability: The distributed CLI and ACP commands reach the first-party loop, and the action wrapper uses the same installed CLI in headless mode.
- Why this is / is not agent-owned: The model chooses the work. The host runtime and operator constrain tool permissions in supervised modes.
- Evidence: [pyproject.toml](https://github.com/qnguyen3/qqcode/blob/be6a96ce73998b00f12217255d612d907800fe7e/pyproject.toml#L65-L71) · [vibe/core/agent.py](https://github.com/qnguyen3/qqcode/blob/be6a96ce73998b00f12217255d612d907800fe7e/vibe/core/agent.py#L313-L370) · [vibe/core/agent.py](https://github.com/qnguyen3/qqcode/blob/be6a96ce73998b00f12217255d612d907800fe7e/vibe/core/agent.py#L380-L410) · [vibe/core/agent.py](https://github.com/qnguyen3/qqcode/blob/be6a96ce73998b00f12217255d612d907800fe7e/vibe/core/agent.py#L609-L651) · [action.yml](https://github.com/qnguyen3/qqcode/blob/be6a96ce73998b00f12217255d612d907800fe7e/action.yml#L49-L64)
- Basis: structural
- Confidence: high
- Caveats: The headless action adds workflow hosting around one Agent and does not control other workflow jobs.

## S2 — Coordination

- State: —
- Function: No shipped coordination loop between distinct operational agents was established.
- Disturbance / variety regulated: Independent coding sessions or CI jobs could produce conflicting workspace changes.
- Decisive decision or feedback right: The reviewed QQcode execution boundary supplies no inter-session negotiation, conflict disposition or coordination return path.
- Decision owner: No evidenced owner for this function within the assessed shipped mode.
- Supporting / enforcement mechanisms: Multiple ACP session IDs, a serial tool loop and externally composed action and skills.
- Closure path: Each ACP prompt addresses one Agent. The supplied action runs one CLI, and inter-job or inter-session coordination would have to be authored separately.
- Boundary reachability: The cited runtime and configuration surfaces are shipped.
- Why this is / is not agent-owned: The scope checks trace the material alternatives at the declared recursion.
- Evidence: [vibe/acp/acp_agent.py](https://github.com/qnguyen3/qqcode/blob/be6a96ce73998b00f12217255d612d907800fe7e/vibe/acp/acp_agent.py#L156-L201) · [vibe/acp/acp_agent.py](https://github.com/qnguyen3/qqcode/blob/be6a96ce73998b00f12217255d612d907800fe7e/vibe/acp/acp_agent.py#L338-L424) · [vibe/core/agent.py](https://github.com/qnguyen3/qqcode/blob/be6a96ce73998b00f12217255d612d907800fe7e/vibe/core/agent.py#L551-L613) · [action.yml](https://github.com/qnguyen3/qqcode/blob/be6a96ce73998b00f12217255d612d907800fe7e/action.yml#L49-L64) · [README.md](https://github.com/qnguyen3/qqcode/blob/be6a96ce73998b00f12217255d612d907800fe7e/README.md#L140-L155)
- Basis: structural
- Confidence: moderate
- Caveats: The finding is bounded to the reviewed source and declared distribution.

### Absence scope

- Surfaces inspected: ACP session construction, core tool execution, available extension surfaces and composite action.
- Plausible first-party paths checked: A workflow or multi-session construction with two substantive S1 units and a concrete collision decision communicated back to them.
- Why no material first-party path remains: Each ACP prompt addresses one Agent. The supplied action runs one CLI, and inter-job or inter-session coordination would have to be authored separately.

## S3 — Inside-and-now control

- State: P
- Function: Exercise project-operator control over the current workspace-task commitment and execution authority.
- Disturbance / variety regulated: A proposed implementation may have unacceptable change scope or require closer intervention during execution.
- Decisive decision or feedback right: Decide whether the implementation scope can proceed under auto-approval, proceed with supervised calls, or return for revision in read-only planning.
- Decision owner: The project operator in the terminal or ACP plan flow.
- Supporting / enforcement mechanisms: Read-only planning mode, complete plan submission, approval UI and returned mode event.
- Closure path: Operator choice returns as a tool result into the same model conversation. Approval changes execution privileges and prompts, while revision keeps the agent in planning with feedback.
- Boundary reachability: Textual and ACP supply actual approval callbacks. The core consumes their returned decision and changes mode.
- Why this is / is not agent-owned: The model determines a proposed implementation. The operator owns the decision on the entire task commitment and permission regime.
- Evidence: [vibe/core/prompts/plan_mode.md](https://github.com/qnguyen3/qqcode/blob/be6a96ce73998b00f12217255d612d907800fe7e/vibe/core/prompts/plan_mode.md#L31-L52) · [vibe/core/agent.py](https://github.com/qnguyen3/qqcode/blob/be6a96ce73998b00f12217255d612d907800fe7e/vibe/core/agent.py#L616-L675) · [vibe/cli/textual_ui/app.py](https://github.com/qnguyen3/qqcode/blob/be6a96ce73998b00f12217255d612d907800fe7e/vibe/cli/textual_ui/app.py#L269-L315) · [vibe/acp/acp_agent.py](https://github.com/qnguyen3/qqcode/blob/be6a96ce73998b00f12217255d612d907800fe7e/vibe/acp/acp_agent.py#L266-L324)
- Basis: structural
- Confidence: moderate
- Caveats: The parent path is current session-level control, and ordinary per-call approval alone supplies weaker evidence.
- Whole-system current view: The submitted implementation plan names the whole current scope, affected files, sequence and risks; the parent sees it before granting execution.
- Current-control decision scope: Release that work commitment with the chosen automation constraint, or revise the scope while keeping writes blocked.

## S3* — Complementary audit

- State: —
- Function: No complementary audit owner with a returned disposition was found in the supported runtime.
- Disturbance / variety regulated: The model's completion summary could miss failure to deliver a workspace change.
- Decisive decision or feedback right: The shipped session supplies ordinary verification but no independently wired evaluator access and correction loop.
- Decision owner: No evidenced owner for this function within the assessed shipped mode.
- Supporting / enforcement mechanisms: Built-in file and shell tools, session logs, operator plan review and external tool/skill registration.
- Closure path: The same producing loop owns its inspection and ordinary verification. The operator review governs a proposed commitment, and extensions need a distinct independently supplied audit flow.
- Boundary reachability: The cited runtime and configuration surfaces are shipped.
- Why this is / is not agent-owned: The scope checks trace the material alternatives at the declared recursion.
- Evidence: [vibe/core/agent.py](https://github.com/qnguyen3/qqcode/blob/be6a96ce73998b00f12217255d612d907800fe7e/vibe/core/agent.py#L313-L370) · [vibe/core/tools/manager.py](https://github.com/qnguyen3/qqcode/blob/be6a96ce73998b00f12217255d612d907800fe7e/vibe/core/tools/manager.py#L122-L168) · [vibe/core/prompts/plan_mode.md](https://github.com/qnguyen3/qqcode/blob/be6a96ce73998b00f12217255d612d907800fe7e/vibe/core/prompts/plan_mode.md#L31-L52) · [action.yml](https://github.com/qnguyen3/qqcode/blob/be6a96ce73998b00f12217255d612d907800fe7e/action.yml#L49-L64)
- Basis: structural
- Confidence: moderate
- Caveats: The finding is bounded to the reviewed source and declared distribution.

### Absence scope

- Surfaces inspected: Standard tool/skill registration, conversation and execution wrapper, and the operator plan view.
- Plausible first-party paths checked: An independent authority challenges a routine claim using direct operational evidence and sends a corrective disposition into control.
- Why no material first-party path remains: The same producing loop owns its inspection and ordinary verification. The operator review governs a proposed commitment, and extensions need a distinct independently supplied audit flow.

## S4 — Outside-and-then intelligence

- State: —
- Function: No complete prospective capability-adaptation loop was found.
- Disturbance / variety regulated: New model or harness releases can change the feasible operating envelope.
- Decisive decision or feedback right: The notifier does not produce environment-sensitive options and return an adopted capability change to operations.
- Decision owner: No evidenced owner for this function within the assessed shipped mode.
- Supporting / enforcement mechanisms: Version notifications, model/provider settings, custom skill and current plan procedures.
- Closure path: The notifier compares version strings and offers a manual upgrade instruction, without capability evaluation or an adoption transaction. Model selection and task planning are separate operating controls.
- Boundary reachability: The cited runtime and configuration surfaces are shipped.
- Why this is / is not agent-owned: The scope checks trace the material alternatives at the declared recursion.
- Evidence: [vibe/cli/textual_ui/app.py](https://github.com/qnguyen3/qqcode/blob/be6a96ce73998b00f12217255d612d907800fe7e/vibe/cli/textual_ui/app.py#L1425-L1451) · [vibe/cli/update_notifier/version_update.py](https://github.com/qnguyen3/qqcode/blob/be6a96ce73998b00f12217255d612d907800fe7e/vibe/cli/update_notifier/version_update.py#L40-L57) · [vibe/acp/acp_agent.py](https://github.com/qnguyen3/qqcode/blob/be6a96ce73998b00f12217255d612d907800fe7e/vibe/acp/acp_agent.py#L363-L384) · [vibe/core/prompts/plan_mode.md](https://github.com/qnguyen3/qqcode/blob/be6a96ce73998b00f12217255d612d907800fe7e/vibe/core/prompts/plan_mode.md#L31-L52)
- Basis: structural
- Confidence: moderate
- Caveats: The finding is bounded to the reviewed source and declared distribution.

### Absence scope

- Surfaces inspected: GitHub version check, model switching, extension settings and task planning.
- Plausible first-party paths checked: Turning external release/model information into an assessed future operating option selected and recorded back into runtime capability.
- Why no material first-party path remains: The notifier compares version strings and offers a manual upgrade instruction, without capability evaluation or an adoption transaction. Model selection and task planning are separate operating controls.

## S5 — Policy and identity

- State: —
- Function: No shipped constitutive policy or identity loop was established.
- Disturbance / variety regulated: A conflict over purpose or ultimate authority can exceed execution scope and tool permissions.
- Decisive decision or feedback right: The assessed runtime has no distinct unresolved ultimate-policy matter, legitimate decision and return binding the system identity.
- Decision owner: No evidenced owner for this function within the assessed shipped mode.
- Supporting / enforcement mechanisms: Tool permissions, effective prompt injection, operator mode controls and per-agent settings.
- Closure path: Those paths select a role or capability envelope and resolve bounded task permissions. They do not close a constitutive policy dispute.
- Boundary reachability: The cited runtime and configuration surfaces are shipped.
- Why this is / is not agent-owned: The scope checks trace the material alternatives at the declared recursion.
- Evidence: [README.md](https://github.com/qnguyen3/qqcode/blob/be6a96ce73998b00f12217255d612d907800fe7e/README.md#L206-L232) · [vibe/core/agent.py](https://github.com/qnguyen3/qqcode/blob/be6a96ce73998b00f12217255d612d907800fe7e/vibe/core/agent.py#L889-L952) · [vibe/core/agent.py](https://github.com/qnguyen3/qqcode/blob/be6a96ce73998b00f12217255d612d907800fe7e/vibe/core/agent.py#L1134-L1147) · [vibe/acp/acp_agent.py](https://github.com/qnguyen3/qqcode/blob/be6a96ce73998b00f12217255d612d907800fe7e/vibe/acp/acp_agent.py#L348-L362)
- Basis: structural
- Confidence: moderate
- Caveats: The finding is bounded to the reviewed source and declared distribution.

### Absence scope

- Surfaces inspected: CLI/ACP mode and account-facing configuration, system prompt regeneration, and tool privilege checks.
- Plausible first-party paths checked: An ultimate-policy issue reaching an owner who adjudicates it and returns an authoritative operating rule.
- Why no material first-party path remains: Those paths select a role or capability envelope and resolve bounded task permissions. They do not close a constitutive policy dispute.

## Recursion

An ACP connection may host several independent session objects. The credited parent-mode relation is the project operator supervising one current session. A provider or external workflow does not supply governance of the assessed unit.

## Variety and escalation

The model handles task and tool-result variety. Middleware and configured permissions bound turn, cost and tool use. A disputed implementation scope can be returned to planning through the built-in operator approval path.

## Evidence gaps

Pinned source and documentation were inspected. No external model, GitHub action invocation, ACP editor run or secondary semantic review was performed.
