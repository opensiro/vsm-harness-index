---
harness_id: vibeframe
project_name: VibeFrame
repository: https://github.com/vericontext/vibeframe
review_ref: 0eec94c3b44cf3290e28b963aa111ab699db3867
reviewed_at: 2026-11-29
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

# VibeFrame

## Review boundary

- System in focus: The standard VibeFrame CLI and MCP packages used to produce video.
- Purpose and identity: Generate, compose, inspect and render video assets under user-specified provider and spending constraints.
- Relevant environment: A local project folder, CLI or MCP client, optional inference/video service accounts, and the user's budget and media workflow.
- Standard-distribution boundary: Distributed CLI, MCP tools, first-party build pipeline and provider adapters.
- Credited operating / distribution surfaces: Storyboard planning, tool dispatch, cost enforcement, asset generation, verification measurements, retries and reports.
- Adjacent first-party surfaces excluded from ownership: The external coding-agent host that interprets tool results, demonstrations, contributor agent configurations, and provider-internal generation.
- First-party operating / deployment modes considered: Native deterministic batch composition, plan and direct one-shot tools, and MCP or agent-host mode with external composition decisions.
- Recursion level: One VibeFrame project build at the boundary of the supplied distribution.
- Reviewed revision: 0eec94c3b44cf3290e28b963aa111ab699db3867
- Observation date: 2026-11-29
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The application reads a storyboard or brief and supplies stage planning, cost calculations, provider calls, job recovery, clip inspection and rendering. The MCP server exposes those operations to a client. In agent mode, scene composition gaps are reported with prompts for the client agent, which authors the scene files and invokes the next tool. In batch mode, deterministic composition closes the requested pipeline.

## Operational model

VibeFrame is an operational production tool with model-assisted media transformations and deterministic stage execution. The autonomous task actor in the documented workflow is the host agent that chooses what to generate, change or retry. The standard distribution supplies command execution and recovery data for that actor. This boundary supports exclusion from the general Index admission criterion for an agent-owned S1 loop.

## S1 — Operations

- State: —
- Function: Own successive decisions and closure over a media-production task.
- Disturbance / variety regulated: Brief ambiguity, unavailable providers, bad clips and refused spending require choices beyond executing a declared stage.
- Decisive decision or feedback right: The caller chooses the brief, stage, remediation and whether to issue another tool call.
- Decision owner: User or external coding agent for the task loop. CLI executors apply supplied stage rules.
- Supporting / enforcement mechanisms: MCP dispatcher, build executor, generation adapters, structured recovery actions and renderer.
- Closure path: The pipeline reports results, missing composition files or failed jobs. The caller chooses the next action and invokes it.
- Boundary reachability: The packages directly supply media commands. The native agent mode directs composition and follow-up to its host.
- Why this is / is not agent-owned: The decisive residual task loop is operated by the external client.
- Evidence: [AGENTS.md](https://github.com/vericontext/vibeframe/blob/0eec94c3b44cf3290e28b963aa111ab699db3867/AGENTS.md#L56-L69), [packages/cli/src/commands/_shared/scene-build.ts](https://github.com/vericontext/vibeframe/blob/0eec94c3b44cf3290e28b963aa111ab699db3867/packages/cli/src/commands/_shared/scene-build.ts#L260-L275), [packages/cli/src/commands/_shared/scene-build.ts](https://github.com/vericontext/vibeframe/blob/0eec94c3b44cf3290e28b963aa111ab699db3867/packages/cli/src/commands/_shared/scene-build.ts#L1013-L1046), [packages/cli/src/commands/build.ts](https://github.com/vericontext/vibeframe/blob/0eec94c3b44cf3290e28b963aa111ab699db3867/packages/cli/src/commands/build.ts#L293-L344), [packages/mcp-server/src/index.ts](https://github.com/vericontext/vibeframe/blob/0eec94c3b44cf3290e28b963aa111ab699db3867/packages/mcp-server/src/index.ts#L65-L85), [packages/ai-providers/src/openai/openai-storyboard.ts](https://github.com/vericontext/vibeframe/blob/0eec94c3b44cf3290e28b963aa111ab699db3867/packages/ai-providers/src/openai/openai-storyboard.ts#L14-L43)
- Basis: structural
- Confidence: medium
- Caveats: Media generation and storyboard inference are supplied as bounded provider operations.

### Absence scope

- Surfaces inspected: Package manifests, CLI dispatch, MCP request handler, agent and batch build modes, storyboard provider and recovery reporting.
- Plausible first-party paths checked: A bundled agent action loop that interprets results, selects the next materially discretionary production step and reconverges on the user's task.
- Why no material first-party path remains: Agent mode hands the remaining scene decisions back to the external host. Batch mode composes and renders with its selected fixed rules.

## S2 — Coordination

- State: —
- Function: Attenuate interference between independent operating agent units.
- Disturbance / variety regulated: Provider jobs can contend for service capacity and build stages share assets and cost reservations.
- Decisive decision or feedback right: Runtime limits submissions and selects eligible scripted stage work.
- Decision owner: Build executor and configured provider constraints.
- Supporting / enforcement mechanisms: Concurrency parameters, budget ledger and stage dependencies.
- Closure path: Provider results update the same build and stage report.
- Boundary reachability: These are native build-process controls.
- Why this is / is not agent-owned: The concurrent jobs belong to one deterministic pipeline.
- Evidence: [packages/cli/src/commands/build.ts](https://github.com/vericontext/vibeframe/blob/0eec94c3b44cf3290e28b963aa111ab699db3867/packages/cli/src/commands/build.ts#L293-L328), [packages/cli/src/commands/_shared/build-budget.ts](https://github.com/vericontext/vibeframe/blob/0eec94c3b44cf3290e28b963aa111ab699db3867/packages/cli/src/commands/_shared/build-budget.ts#L44-L84), [packages/cli/src/commands/_shared/scene-build.ts](https://github.com/vericontext/vibeframe/blob/0eec94c3b44cf3290e28b963aa111ab699db3867/packages/cli/src/commands/_shared/scene-build.ts#L145-L181)
- Basis: structural
- Confidence: medium
- Caveats: Parallel remote jobs are execution resources of one build.

### Absence scope

- Surfaces inspected: Stage execution, video concurrency, build budget reservations and MCP tool invocation.
- Plausible first-party paths checked: Distinct agent-owned units with shared interference and feedback changing each unit's subsequent behaviour.
- Why no material first-party path remains: The reviewed concurrency applies to media jobs and depends on the orchestration rules of one build process.

## S3 — Inside-and-now control

- State: —
- Function: Regulate current organizational obligations and resource choices.
- Disturbance / variety regulated: Stage estimates, actual model charges and remaining budget diverge.
- Decisive decision or feedback right: The executor stops upcoming submissions under a set ceiling and returns recovery choices.
- Decision owner: The caller sets the ceiling and selects any discretionary plan change. Budget code enforces the selected limit.
- Supporting / enforcement mechanisms: Spend reservations, local reports, and cost-cap error output.
- Closure path: The build refuses or reports the constraint. Subsequent scope changes arrive from new caller invocations.
- Boundary reachability: The budget constraint and plan data ship with the command tools.
- Why this is / is not agent-owned: Current control of the task's scope remains in the client or user's selection.
- Evidence: [packages/cli/src/commands/_shared/build-budget.ts](https://github.com/vericontext/vibeframe/blob/0eec94c3b44cf3290e28b963aa111ab699db3867/packages/cli/src/commands/_shared/build-budget.ts#L44-L95), [packages/cli/src/commands/output.ts](https://github.com/vericontext/vibeframe/blob/0eec94c3b44cf3290e28b963aa111ab699db3867/packages/cli/src/commands/output.ts#L174-L197), [packages/cli/src/commands/build.ts](https://github.com/vericontext/vibeframe/blob/0eec94c3b44cf3290e28b963aa111ab699db3867/packages/cli/src/commands/build.ts#L330-L344)
- Basis: structural
- Confidence: medium
- Caveats: An external host can use these surfaces to regulate its own task.

### Absence scope

- Surfaces inspected: Build stages, budget refusal, resume/retry paths and user or host-supplied constraints.
- Plausible first-party paths checked: Portfolio-level or build-wide discretionary resource reallocation from a current view by an in-boundary controlling actor.
- Why no material first-party path remains: The standard runtime applies agreed task and budget parameters and feeds eligible next choices outward.

## S3* — Complementary audit

- State: —
- Function: Route an independent finding about operating claims to an authority that can change subsequent operation.
- Disturbance / variety regulated: Rendered or generated clips can be short, unreadable, black or static.
- Decisive decision or feedback right: The shipped clip check computes observations and marks the build artifact or report.
- Decision owner: The pipeline runs fixed inspection and the caller chooses what to do with the results.
- Supporting / enforcement mechanisms: Video measurement, error reports, takes and recovery commands.
- Closure path: Measurement and findings appear in reports for caller action.
- Boundary reachability: The clip measurement is a native pipeline step.
- Why this is / is not agent-owned: This evidence shows production quality control with findings returned to the requester.
- Evidence: [packages/cli/src/commands/_shared/clip-check.ts](https://github.com/vericontext/vibeframe/blob/0eec94c3b44cf3290e28b963aa111ab699db3867/packages/cli/src/commands/_shared/clip-check.ts#L24-L105), [packages/cli/src/commands/_shared/scene-build.ts](https://github.com/vericontext/vibeframe/blob/0eec94c3b44cf3290e28b963aa111ab699db3867/packages/cli/src/commands/_shared/scene-build.ts#L1471-L1508), [README.md](https://github.com/vericontext/vibeframe/blob/0eec94c3b44cf3290e28b963aa111ab699db3867/README.md#L96-L103)
- Basis: structural
- Confidence: medium
- Caveats: No inference is made about an audit arrangement the caller supplies.

### Absence scope

- Surfaces inspected: Clip checks, build and review reports, provider output and take records.
- Plausible first-party paths checked: A first-party complementary audit of an operational actor's distinct claims whose result reaches an in-boundary regulatory decision.
- Why no material first-party path remains: The observed checks measure output as part of the requested build. The external caller owns interpretation and corrective choice.

## S4 — Outside-and-then intelligence

- State: —
- Function: Generate and adopt adaptation options for changing external conditions and future operating capability.
- Disturbance / variety regulated: Providers, models and costs can vary and users can choose new production configurations.
- Decisive decision or feedback right: Select stated providers and price current plans under supplied rules.
- Decision owner: The caller selects future production changes. The tool generates estimates and applies selected configuration.
- Supporting / enforcement mechanisms: Provider catalog, cost estimators, draft/final selection and repair suggestions.
- Closure path: A later command or changed configuration enters the existing build workflow.
- Boundary reachability: Provider selection and dry-run planning are installed product features.
- Why this is / is not agent-owned: These paths expose planning information and implement chosen settings.
- Evidence: [packages/cli/src/commands/_shared/build-plan.ts](https://github.com/vericontext/vibeframe/blob/0eec94c3b44cf3290e28b963aa111ab699db3867/packages/cli/src/commands/_shared/build-plan.ts#L297-L319), [README.md](https://github.com/vericontext/vibeframe/blob/0eec94c3b44cf3290e28b963aa111ab699db3867/README.md#L74-L102), [AGENTS.md](https://github.com/vericontext/vibeframe/blob/0eec94c3b44cf3290e28b963aa111ab699db3867/AGENTS.md#L94-L125)
- Basis: structural
- Confidence: medium
- Caveats: The caller can compare options using the supplied estimates.

### Absence scope

- Surfaces inspected: Provider catalog, dry-run planning, alternative models and draft/final settings.
- Plausible first-party paths checked: An in-boundary actor that researches possible future conditions and develops and returns a capability change into current regulation.
- Why no material first-party path remains: The observed native paths price and realize project production plans. Provider and capability evolution is owned by the caller or repository development.

## S5 — Policy and identity

- State: —
- Function: Own the identity and ultimate policy of the production organization.
- Disturbance / variety regulated: Provider use and spending require limits and explicit user choices.
- Decisive decision or feedback right: The command applies configured gates and the host/user authorizes relevant changes.
- Decision owner: User or host owns operating choices. Repository maintainers own product identity outside the installed task runtime.
- Supporting / enforcement mechanisms: Config, cost ceilings, host instructions and external provider credentials.
- Closure path: Caller-set restrictions govern later requests and staged execution.
- Boundary reachability: Config and enforcement are available in the standard installed tools.
- Why this is / is not agent-owned: The native modules apply the supplied command and configuration authority.
- Evidence: [AGENTS.md](https://github.com/vericontext/vibeframe/blob/0eec94c3b44cf3290e28b963aa111ab699db3867/AGENTS.md#L56-L72), [packages/cli/src/commands/_shared/build-budget.ts](https://github.com/vericontext/vibeframe/blob/0eec94c3b44cf3290e28b963aa111ab699db3867/packages/cli/src/commands/_shared/build-budget.ts#L99-L110), [README.md](https://github.com/vericontext/vibeframe/blob/0eec94c3b44cf3290e28b963aa111ab699db3867/README.md#L21-L49), [packages/mcp-server/src/index.ts](https://github.com/vericontext/vibeframe/blob/0eec94c3b44cf3290e28b963aa111ab699db3867/packages/mcp-server/src/index.ts#L50-L62)
- Basis: structural
- Confidence: medium
- Caveats: The exclusion is specific to the declared CLI/MCP package boundary.

### Absence scope

- Surfaces inspected: Config and invocation options, costs, hosting instructions and product governance surfaces.
- Plausible first-party paths checked: An identity-level adjudication path with legitimate authority and returned policy inside the assessed workflow.
- Why no material first-party path remains: The source establishes product defaults and enforcement of caller choices in the same media workflow.

## Recursion

The standard pipeline contains stages, media takes and provider jobs. Its documented paired mode places it under an independently supplied outer agent loop.

## Variety and escalation

Cost caps, provider failures and output problems generate typed reports and possible recovery actions. The calling host or operator chooses whether and how to act on those reports.

## Evidence gaps

Static review of the frozen CLI/MCP source and distribution manifests. No paid request, provider job, host agent or video render was executed. A configured external host plus these tools can be studied as a separate composite system.
