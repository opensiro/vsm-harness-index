---
harness_id: kelos
project_name: Kelos
repository: https://github.com/kelos-dev/kelos
review_ref: a47fae03166104ecabda69d662645f474a681355
reviewed_at: 2026-11-30
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: C
autonomy_s3: P
autonomy_s3_star: C
autonomy_s4: —
autonomy_s5: —
---

# Kelos

## Review boundary

- System in focus: The installed Kelos Kubernetes namespace workload system, with its shipped controllers and supported bundled coding worker images.
- Purpose and identity: Run coding Tasks, interactive Sessions and configured agent pipelines with managed environments and workload state.
- Relevant environment: Kubernetes, selected repository workspaces, bundled provider CLI images and their upstream model services.
- Standard-distribution boundary: Kelos controllers, packaged worker image adapters, public workload APIs and supported pipeline/worker deployment surfaces.
- Credited operating / distribution surfaces: Task/Session and worker-pool modes, branch concurrency, namespace TaskBudget, and the documented first-party matrix pipeline construction path.
- Adjacent first-party surfaces excluded from ownership: External model and coding-client internals beyond the packaged entrypoint contract, repository-specific self-development deployments, CI, unmanaged custom image behavior.
- First-party operating / deployment modes considered: Packaged batch Tasks, WorkerPool assignments, interactive Sessions and operator-assembled pipeline stages.
- Recursion level: A single configured Kelos namespace portfolio with its task and session operations.
- Reviewed revision: a47fae03166104ecabda69d662645f474a681355
- Observation date: 2026-11-30
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Kelos reconciles Kubernetes workload objects into Jobs or persistent sessions using selected worker images. An agent receives a rendered prompt in a worktree and returns output and process results. Controllers reconcile budgets, branch conflicts, lifecycle and ordered/matrix stage outputs. [README.md](https://github.com/kelos-dev/kelos/blob/a47fae03166104ecabda69d662645f474a681355/README.md#L260-L302) · [internal/controller/agent_command.go](https://github.com/kelos-dev/kelos/blob/a47fae03166104ecabda69d662645f474a681355/internal/controller/agent_command.go#L5-L30) · [internal/workerrunner/runner.go](https://github.com/kelos-dev/kelos/blob/a47fae03166104ecabda69d662645f474a681355/internal/workerrunner/runner.go#L215-L292) · [internal/controller/taskpipeline_controller.go](https://github.com/kelos-dev/kelos/blob/a47fae03166104ecabda69d662645f474a681355/internal/controller/taskpipeline_controller.go#L68-L141) · [api/v1alpha2/taskbudget_types.go](https://github.com/kelos-dev/kelos/blob/a47fae03166104ecabda69d662645f474a681355/api/v1alpha2/taskbudget_types.go#L35-L106)

## Operational model

Configured coding agents make substantive decisions inside task workspaces. Kelos packages and invokes them, records their outcomes and constructs subsequent tasks from declared transitions. Namespace operators choose policies and budgets. Controllers apply these mechanically.

## S1 — Operations

- State: A
- Function: Do a bounded coding or analysis task inside the provisioned repository workspace.
- Disturbance / variety regulated: Unknown repository state, code and tool outcomes, and task-specific requirements.
- Decisive decision or feedback right: Select the next coding actions, observations and completion response once the Task prompt is issued.
- Decision owner: The configured supported coding agent in the shipped worker-image mode.
- Supporting / enforcement mechanisms: Workspace provisioning, first-party image entrypoint, permissions, resource limits and runner process supervision.
- Closure path: The model executes against the workspace and returns tool-informed changes or results; the runner records outcome and pipeline logic can pass results forward.
- Boundary reachability: The supported Task/WorkerPool modes invoke the standard installed entrypoint in a bundled Claude Code, Codex or other supported image.
- Why this is / is not agent-owned: Select the next coding actions, observations and completion response once the Task prompt is issued. Owner in the credited mode: The configured supported coding agent in the shipped worker-image mode.
- Evidence: [internal/controller/agent_command.go](https://github.com/kelos-dev/kelos/blob/a47fae03166104ecabda69d662645f474a681355/internal/controller/agent_command.go#L5-L30) · [internal/workerrunner/runner.go](https://github.com/kelos-dev/kelos/blob/a47fae03166104ecabda69d662645f474a681355/internal/workerrunner/runner.go#L215-L292) · [docs/agent-image-interface.md](https://github.com/kelos-dev/kelos/blob/a47fae03166104ecabda69d662645f474a681355/docs/agent-image-interface.md#L6-L56) · [internal/controller/job_builder.go](https://github.com/kelos-dev/kelos/blob/a47fae03166104ecabda69d662645f474a681355/internal/controller/job_builder.go#L233-L252)
- Basis: structural
- Confidence: moderate
- Caveats: Specific output quality and provider-dependent capabilities require runtime evidence.

## S2 — Coordination

- State: C
- Function: Suppress inter-task interference on shared branch ownership.
- Disturbance / variety regulated: Distinct active coding jobs can attempt to modify the same workspace branch concurrently.
- Decisive decision or feedback right: Compose the grouping and admission policy for jobs that conflict; use native waiting/owner feedback to control subsequent launch.
- Decision owner: The controller deterministically enforces the group; an autonomous coordinating actor or task authoring policy still requires composition.
- Supporting / enforcement mechanisms: Namespace-scoped concurrency keys, atomic branch lock, waiting reasons and requeue.
- Closure path: A conflicting task receives Waiting status and launches when the active conflicting task releases the group.
- Boundary reachability: The installed Task and TaskPipeline APIs expose a workspace-and-branch-specific coordination primitive and status feedback.
- Why this is / is not agent-owned: Compose the grouping and admission policy for jobs that conflict; use native waiting/owner feedback to control subsequent launch. Owner in the credited mode: The controller deterministically enforces the group; an autonomous coordinating actor or task authoring policy still requires composition.
- Evidence: [internal/controller/task_controller.go](https://github.com/kelos-dev/kelos/blob/a47fae03166104ecabda69d662645f474a681355/internal/controller/task_controller.go#L1192-L1284) · [internal/controller/branch_locker.go](https://github.com/kelos-dev/kelos/blob/a47fae03166104ecabda69d662645f474a681355/internal/controller/branch_locker.go#L5-L49) · [api/v1alpha2/taskpipeline_types.go](https://github.com/kelos-dev/kelos/blob/a47fae03166104ecabda69d662645f474a681355/api/v1alpha2/taskpipeline_types.go#L47-L78)
- Basis: structural
- Confidence: moderate
- Caveats: The default lock is deterministic. No autonomous owner is supplied for discretionary coordination across groups.
- Distinct S1 units: Independently launched Tasks with agent-owned coding work in a common namespace.
- Inter-S1 disturbance: Two live tasks against the same workspace and branch could conflict or overwrite a shared publication target.
- Attenuating coordination relation: Per-branch group lock and explicit group selection serialize conflicting tasks, with holder/queue status indicating why admission is deferred.
- Feedback into subsequent S1 behaviour: A held task cannot start its agent until the previous task releases the group; the constructor can choose groups and use Waiting state to adapt task submission.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The path checks actual common workspace/branch interference and gates competing task launch.

## S3 — Inside-and-now control

- State: P
- Function: Maintain current spending commitments across the namespace's workload portfolio.
- Disturbance / variety regulated: Observed cost and token usage by many completed tasks can constrain admission of further work.
- Decisive decision or feedback right: As the namespace operator, select or revise quota/resource commitments for the portfolio using observed spend and waiting admissions.
- Decision owner: Authorized Kubernetes namespace operator for decisions over TaskBudget policy.
- Supporting / enforcement mechanisms: TaskBudget reports measured usage and locations of blocked tasks; the controller reconciles quota against matching workload records.
- Closure path: The changed namespaced resource updates current admission for matching pending Tasks on reconcile.
- Boundary reachability: TaskBudget is an installed Kubernetes resource with a namespace-wide selector, summary usage, configurable limits and admission enforcement.
- Why this is / is not agent-owned: As the namespace operator, select or revise quota/resource commitments for the portfolio using observed spend and waiting admissions. Owner in the credited mode: Authorized Kubernetes namespace operator for decisions over TaskBudget policy.
- Evidence: [api/v1alpha2/taskbudget_types.go](https://github.com/kelos-dev/kelos/blob/a47fae03166104ecabda69d662645f474a681355/api/v1alpha2/taskbudget_types.go#L35-L106) · [internal/controller/task_budget_admission.go](https://github.com/kelos-dev/kelos/blob/a47fae03166104ecabda69d662645f474a681355/internal/controller/task_budget_admission.go#L40-L128) · [internal/controller/taskbudget_controller.go](https://github.com/kelos-dev/kelos/blob/a47fae03166104ecabda69d662645f474a681355/internal/controller/taskbudget_controller.go#L52-L92)
- Basis: structural
- Confidence: moderate
- Caveats: Budget measures observed completed work and is not a live per-task spend ceiling. Interactive sessions' admission differs.
- Whole-system current view: An empty selector covers the whole selected namespace Task portfolio, and the status shows current-period usage calculated from matching records. Live tasks expose the budget-blocked condition.
- Current-control decision scope: Allocate or revise observed-spend limits for that namespace's batch operations and return the decision into Task admission.

## S3* — Complementary audit

- State: C
- Function: Compose complementary source review using the first-party matrix review path.
- Disturbance / variety regulated: A producer's report may miss correctness or test gaps visible in the actual repository.
- Decisive decision or feedback right: Configure an independent reviewer workload and make received findings authoritative for correction or integration.
- Decision owner: Reviewer tasks judge source; the operator composes the claim, independent evidence boundary and consequential return.
- Supporting / enforcement mechanisms: The distributed matrix review manifest provisions separate tasks and passes their reports to a summarizer using pipeline results.
- Closure path: Source findings reach a prioritized report that a caller can feed back into later corrective work. Default controller success depends on process outcome, so binding corrective closure requires composition.
- Boundary reachability: First-party matrix review supplies a specific source-review and findings return path through normal TaskPipeline resources.
- Why this is / is not agent-owned: Configure an independent reviewer workload and make received findings authoritative for correction or integration. Owner in the credited mode: Reviewer tasks judge source; the operator composes the claim, independent evidence boundary and consequential return.
- Evidence: [examples/07-task-pipeline/matrix-pipeline.yaml](https://github.com/kelos-dev/kelos/blob/a47fae03166104ecabda69d662645f474a681355/examples/07-task-pipeline/matrix-pipeline.yaml#L1-L44) · [examples/07-task-pipeline/README.md](https://github.com/kelos-dev/kelos/blob/a47fae03166104ecabda69d662645f474a681355/examples/07-task-pipeline/README.md#L57-L71) · [internal/controller/taskpipeline_controller.go](https://github.com/kelos-dev/kelos/blob/a47fae03166104ecabda69d662645f474a681355/internal/controller/taskpipeline_controller.go#L68-L141)
- Basis: structural
- Confidence: moderate
- Caveats: The supplied example produces a report. Repository-specific self-development manifests are adjacent evidence and were not used as default runtime ownership.
- Claim being audited: Correctness and test coverage of selected source components relative to the integrator's intended source quality claims.
- Ordinary reporting path: Producing task's response, process success and exported artifacts.
- Complementary access path: Separately launched matrix reviewers get a repository workspace and inspect scoped components directly.
- Independence boundary: A separately authored review stage and worker context are available; independent reviewed artifact/revision and consequence must be configured.
- Who acts on findings: The separate summarizer reports findings and a deployment integrator supplies the corrective or admission decision.

## S4 — Outside-and-then intelligence

- State: —
- Function: No material prospective external capability-adaptation mode established.
- Disturbance / variety regulated: Changes in available providers, tools, inputs and future workload constraints.
- Decisive decision or feedback right: No evidenced route from future/environment analysis to choosing and adopting a change to the harness's capability.
- Decision owner: No evidenced owner.
- Supporting / enforcement mechanisms: GitHub event selection, task templates, swappable images and configuration reconciliation.
- Closure path: Events spawn current tasks; edited settings apply on future workload creation.
- Boundary reachability: Source/worker configuration and event-to-task paths are supported.
- Why this is / is not agent-owned: The inspected reachable paths do not supply the decisive loop described above.
- Evidence: [README.md](https://github.com/kelos-dev/kelos/blob/a47fae03166104ecabda69d662645f474a681355/README.md#L137-L203) · [docs/agent-image-interface.md](https://github.com/kelos-dev/kelos/blob/a47fae03166104ecabda69d662645f474a681355/docs/agent-image-interface.md#L6-L56) · [README.md](https://github.com/kelos-dev/kelos/blob/a47fae03166104ecabda69d662645f474a681355/README.md#L260-L302) · [internal/controller/taskpipeline_controller.go](https://github.com/kelos-dev/kelos/blob/a47fae03166104ecabda69d662645f474a681355/internal/controller/taskpipeline_controller.go#L68-L141)
- Basis: structural
- Confidence: moderate
- Caveats: An operator can replace images or settings, and can build a custom adaptation workflow.

### Absence scope

- Surfaces inspected: TaskSpawner discovery, provider worker configuration, matrix pipeline and cluster status/configuration.
- Plausible first-party paths checked: Change sensing, prospective choice among capability adaptations, and return to a current capability decision.
- Why no material first-party path remains: The reviewed shipment reconciles requested settings and tasks. Built-in event ingestion and ordinary coding plans do not carry a prospective environmental capability choice.

## S5 — Policy and identity

- State: —
- Function: No material identity or ultimate-policy decision closure established at namespace workload recursion.
- Disturbance / variety regulated: A conflict over system purpose, ultimate authority or constitutive policy.
- Decisive decision or feedback right: No traced ultimate-policy matter reaching a legitimate decision owner and returning as runtime governance.
- Decision owner: No evidenced owner.
- Supporting / enforcement mechanisms: Kubernetes authorization, resource policies, credentials and declared workload configuration.
- Closure path: Operators make routine setup and current budget changes and the controller enforces them.
- Boundary reachability: The operator configuration and lifecycle controls are shipped.
- Why this is / is not agent-owned: The inspected reachable paths do not supply the decisive loop described above.
- Evidence: [README.md](https://github.com/kelos-dev/kelos/blob/a47fae03166104ecabda69d662645f474a681355/README.md#L260-L302) · [api/v1alpha2/taskbudget_types.go](https://github.com/kelos-dev/kelos/blob/a47fae03166104ecabda69d662645f474a681355/api/v1alpha2/taskbudget_types.go#L35-L106) · [internal/controller/session_controller.go](https://github.com/kelos-dev/kelos/blob/a47fae03166104ecabda69d662645f474a681355/internal/controller/session_controller.go#L277-L371) · [docs/agent-image-interface.md](https://github.com/kelos-dev/kelos/blob/a47fae03166104ecabda69d662645f474a681355/docs/agent-image-interface.md#L6-L56)
- Basis: structural
- Confidence: moderate
- Caveats: Cluster-admin power is outside the selected workload recursion.

### Absence scope

- Surfaces inspected: Namespace resource policies, credentials/configuration, operator lifecycle control and task budgets.
- Plausible first-party paths checked: Runtime identity/policy adjudication, escalation to a legitimate parent and a returned authoritative constitutive decision.
- Why no material first-party path remains: They implement workload configuration, permission boundaries, and current control. No identity-level decision route is evidenced.

## Recursion

Each Task or Session may embed an autonomous model/tool unit. The namespace workload system provisions and coordinates those units. External upstream agent ecosystems and cluster governance remain outside this boundary.

## Variety and escalation

Namespace queues, branch locks, workload retries, budgets and result conditions manage predictable disturbances. Parent operators can intervene on current workload constraints.

## Evidence gaps

Source and shipped manifests were inspected at the pinned revision. No cluster or independent model execution was performed. A review pipeline must be connected to relevant claim and corrective control to realize an independent consequential audit.
