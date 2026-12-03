---
harness_id: litemiyu
project_name: LiteMiyu
repository: https://github.com/miyu-agent/litemiyu
review_ref: e20509e243b55aac807b7d7ed0d45cde60262d66
reviewed_at: 2026-12-02
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: —
autonomy_s3: A(P)
autonomy_s3_star: —
autonomy_s4: P
autonomy_s5: —
---

# LiteMiyu

## Review boundary

- System in focus: One full-feature LiteMiyu terminal session and its owned child-job tree.
- Purpose and identity: Model-directed software work with local tools and resumable sessions.
- Relevant environment: User tasks, workspace, model-provider capabilities, shell, local skill files and external MCP servers.
- Standard-distribution boundary: Shipped Rust CLI/TUI, engine, kernel, built-in tools and skill; provider models and separately installed MCP servers are dependencies.
- Credited operating / distribution surfaces: Full-feature local session, subagents, job controls, model selection, skill loading and scheduling.
- Adjacent first-party surfaces excluded from ownership: Benchmarks, test model/provider, release machinery and the separate Miyu repository.
- First-party operating / deployment modes considered: Full-feature terminal sessions with optional subagents and human operator; bare, rescue and one-shot modes are narrower.
- Recursion level: Session with its child jobs; cross-window peer messaging is inspected but separate user sessions are not treated as one centrally controlled organization.
- Reviewed revision: e20509e243b55aac807b7d7ed0d45cde60262d66
- Observation date: 2026-12-02
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The engine actor dispatches model requests and tool actions. Tool execution receives actual session-bound child, job, message, schedule and settings ports. Local logs preserve session state. Subagents inherit the current model, either from a fresh prompt or a fork of the parent conversation; they report back. The default full preset exposes all built-in tools. [crates/lm-engine/src/session/actor.rs L330-L405](https://github.com/miyu-agent/litemiyu/blob/e20509e243b55aac807b7d7ed0d45cde60262d66/crates/lm-engine/src/session/actor.rs#L330-L405); [crates/lm-engine/src/session/tools.rs L234-L283](https://github.com/miyu-agent/litemiyu/blob/e20509e243b55aac807b7d7ed0d45cde60262d66/crates/lm-engine/src/session/tools.rs#L234-L283); [docs/en/guide/sessions.md L14-L44](https://github.com/miyu-agent/litemiyu/blob/e20509e243b55aac807b7d7ed0d45cde60262d66/docs/en/guide/sessions.md#L14-L44); [docs/en/guide/agents.md L27-L54](https://github.com/miyu-agent/litemiyu/blob/e20509e243b55aac807b7d7ed0d45cde60262d66/docs/en/guide/agents.md#L27-L54).

## Operational model

The main model selects work and tool actions; child sessions independently execute delegated work. The root can inspect and stop its child commitments. The operator chooses model capabilities and may stop operations. Closed windows do not keep running scheduled work.

## S1 — Operations

- State: A
- Function: Execute workspace tasks through model-selected tools.
- Disturbance / variety regulated: Task-specific code, file, command and recovery decisions.
- Decisive decision or feedback right: Choose and execute edits, reads and commands.
- Decision owner: Main agent and optional subagent.
- Supporting / enforcement mechanisms: Engine actor, session tools, persistence, confirmation guard.
- Closure path: Model request produces tools; results and reports return to model until response.
- Boundary reachability: Full preset exposes built-in tools; tool runner binds live ports.
- Why this is / is not agent-owned: Model makes discretionary operational decisions.
- Evidence: [docs/en/guide/tools.md L7-L40](https://github.com/miyu-agent/litemiyu/blob/e20509e243b55aac807b7d7ed0d45cde60262d66/docs/en/guide/tools.md#L7-L40); [crates/lm-engine/src/session/actor.rs L358-L405](https://github.com/miyu-agent/litemiyu/blob/e20509e243b55aac807b7d7ed0d45cde60262d66/crates/lm-engine/src/session/actor.rs#L358-L405); [crates/lm-engine/src/session/tools.rs L234-L330](https://github.com/miyu-agent/litemiyu/blob/e20509e243b55aac807b7d7ed0d45cde60262d66/crates/lm-engine/src/session/tools.rs#L234-L330); [crates/lm-engine/src/basesystem/subagent.rs L76-L112](https://github.com/miyu-agent/litemiyu/blob/e20509e243b55aac807b7d7ed0d45cde60262d66/crates/lm-engine/src/basesystem/subagent.rs#L76-L112).
- Basis: structural
- Confidence: High
- Caveats: No provider-backed run performed.

## S2 — Coordination

- State: —
- Function: No specific inter-S1 disturbance regulation beyond generic messaging established.
- Disturbance / variety regulated: Potential overlapping work across child sessions and peers.
- Decisive decision or feedback right: No distinct shipped coordination decision path.
- Decision owner: Not established.
- Supporting / enforcement mechanisms: Message transport, fork, task dispatch and idle notifications.
- Closure path: Messages and task results return but no supplied conflict-specific response loop.
- Boundary reachability: Not applicable.
- Why this is / is not agent-owned: Generic messaging does not establish S2.
- Evidence: [docs/en/guide/agents.md L27-L54](https://github.com/miyu-agent/litemiyu/blob/e20509e243b55aac807b7d7ed0d45cde60262d66/docs/en/guide/agents.md#L27-L54); [docs/en/guide/agents.md L97-L112](https://github.com/miyu-agent/litemiyu/blob/e20509e243b55aac807b7d7ed0d45cde60262d66/docs/en/guide/agents.md#L97-L112); [crates/lm-engine/src/basesystem/send_message.rs L1-L20](https://github.com/miyu-agent/litemiyu/blob/e20509e243b55aac807b7d7ed0d45cde60262d66/crates/lm-engine/src/basesystem/send_message.rs#L1-L20).
- Basis: structural
- Confidence: Medium
- Caveats: The API-change example is user-authored coordination, not a bundled conflict controller.

### Absence scope

- Surfaces inspected: Subagent dispatch, cross-window peer messaging, idle watch, default tools and documented example.
- Plausible first-party paths checked: Parallel task dispatch, parent/child messages, cross-session coordination and shared-file editing.
- Why no material first-party path remains: No specific shipped conflict attenuation beyond generic message/sequence/delegation. Edit overlap check concerns edits in one call, not inter-unit interference.

## S3 — Current control

- State: A(P)
- Function: Regulate the root session's concurrent child commitments.
- Disturbance / variety regulated: Stalled, obsolete or no-longer-needed background work.
- Decisive decision or feedback right: Inspect job states and selectively stop commitments.
- Decision owner: Root agent in autonomous mode; user in operator mode.
- Supporting / enforcement mechanisms: Job roster, output, stop port, child session interrupt, UI and reports.
- Closure path: Agent chooses job to stop and receives result; operator can stop jobs or entire session tree.
- Boundary reachability: Full preset includes jobs tool and actual port; terminal exposes job panel and stop command.
- Why this is / is not agent-owned: Root chooses which active job to discontinue; user has a distinct operative stop path.
- Evidence: [crates/lm-engine/src/basesystem/jobs.rs L45-L164](https://github.com/miyu-agent/litemiyu/blob/e20509e243b55aac807b7d7ed0d45cde60262d66/crates/lm-engine/src/basesystem/jobs.rs#L45-L164); [crates/lm-engine/src/session/table.rs L333-L349](https://github.com/miyu-agent/litemiyu/blob/e20509e243b55aac807b7d7ed0d45cde60262d66/crates/lm-engine/src/session/table.rs#L333-L349); [crates/litemiyu/src/app/jobs.rs L231-L259](https://github.com/miyu-agent/litemiyu/blob/e20509e243b55aac807b7d7ed0d45cde60262d66/crates/litemiyu/src/app/jobs.rs#L231-L259); [crates/litemiyu/src/app/jobs.rs L316-L325](https://github.com/miyu-agent/litemiyu/blob/e20509e243b55aac807b7d7ed0d45cde60262d66/crates/litemiyu/src/app/jobs.rs#L316-L325); [docs/en/guide/agents.md L7-L54](https://github.com/miyu-agent/litemiyu/blob/e20509e243b55aac807b7d7ed0d45cde60262d66/docs/en/guide/agents.md#L7-L54).
- Basis: structural
- Confidence: Medium
- Caveats: Scope is root-owned session tree, not all user windows; no general budget optimization claimed.
- Whole-system current view: Root-owned child roster shows job status, identity, elapsed time and output.
- Current-control decision scope: Choose to stop a current commitment or all active children rather than merely start a subtask.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Root agent | Current job list/output and changing task commitment | Select job and call stop; child is interrupted | [crates/lm-engine/src/basesystem/jobs.rs L93-L138](https://github.com/miyu-agent/litemiyu/blob/e20509e243b55aac807b7d7ed0d45cde60262d66/crates/lm-engine/src/basesystem/jobs.rs#L93-L138); [crates/lm-engine/src/session/table.rs L333-L349](https://github.com/miyu-agent/litemiyu/blob/e20509e243b55aac807b7d7ed0d45cde60262d66/crates/lm-engine/src/session/table.rs#L333-L349) |
| Parent (`P`) | User operator | Current job panel, visible child state or task intervention | Stop selected job or session tree | [crates/litemiyu/src/app/jobs.rs L231-L259](https://github.com/miyu-agent/litemiyu/blob/e20509e243b55aac807b7d7ed0d45cde60262d66/crates/litemiyu/src/app/jobs.rs#L231-L259); [crates/litemiyu/src/app/jobs.rs L316-L325](https://github.com/miyu-agent/litemiyu/blob/e20509e243b55aac807b7d7ed0d45cde60262d66/crates/litemiyu/src/app/jobs.rs#L316-L325); [docs/en/guide/agents.md L44-L54](https://github.com/miyu-agent/litemiyu/blob/e20509e243b55aac807b7d7ed0d45cde60262d66/docs/en/guide/agents.md#L44-L54) |

## S3* — Complementary audit

- State: —
- Function: No material packaged complementary audit path.
- Disturbance / variety regulated: Child self-report might omit defects.
- Decisive decision or feedback right: No dedicated independent audit judgment/return established.
- Decision owner: Not established.
- Supporting / enforcement mechanisms: Logs, history, file reads, generic subagents.
- Closure path: Generic results return to parent but no first-party audit-specific loop.
- Boundary reachability: Not applicable.
- Why this is / is not agent-owned: A clean-context child can be instructed to review, but no such specific role/path is supplied.
- Evidence: [docs/en/guide/agents.md L27-L54](https://github.com/miyu-agent/litemiyu/blob/e20509e243b55aac807b7d7ed0d45cde60262d66/docs/en/guide/agents.md#L27-L54); [docs/en/guide/tools.md L7-L40](https://github.com/miyu-agent/litemiyu/blob/e20509e243b55aac807b7d7ed0d45cde60262d66/docs/en/guide/tools.md#L7-L40); [crates/lm-engine/src/basesystem/subagent.rs L44-L112](https://github.com/miyu-agent/litemiyu/blob/e20509e243b55aac807b7d7ed0d45cde60262d66/crates/lm-engine/src/basesystem/subagent.rs#L44-L112); [resources/skills/skill-creator/SKILL.md L1-L48](https://github.com/miyu-agent/litemiyu/blob/e20509e243b55aac807b7d7ed0d45cde60262d66/resources/skills/skill-creator/SKILL.md#L1-L48).
- Basis: structural
- Confidence: Medium
- Caveats: User-defined external reviewers and arbitrary prompts are not credited.

### Absence scope

- Surfaces inspected: Built-in tools, child spawn, role prompts, history and sole shipped skill.
- Plausible first-party paths checked: Fresh and forked subagents, raw file/history access, normal tool results and job outputs.
- Why no material first-party path remains: No audit-specific role, invocation or independent judgment returned to corrective control in supported distribution.

## S4 — Adaptation

- State: P
- Function: Adapt future session model capability to changing external provider offerings.
- Disturbance / variety regulated: Provider adds or removes models and capability metadata changes.
- Decisive decision or feedback right: Choose replacement model and persist default.
- Decision owner: Human operator.
- Supporting / enforcement mechanisms: Provider-list refresh and model catalog; model picker and default setting.
- Closure path: Operator selects model; configure and default commands change subsequent requests and new sessions.
- Boundary reachability: Full terminal model picker handles actual provider availability.
- Why this is / is not agent-owned: Catalog refresh is sensing; human chooses capability change.
- Evidence: [docs/en/guide/models.md L93-L110](https://github.com/miyu-agent/litemiyu/blob/e20509e243b55aac807b7d7ed0d45cde60262d66/docs/en/guide/models.md#L93-L110); [crates/litemiyu/src/app/models.rs L130-L154](https://github.com/miyu-agent/litemiyu/blob/e20509e243b55aac807b7d7ed0d45cde60262d66/crates/litemiyu/src/app/models.rs#L130-L154); [docs/en/guide/skills-mcp.md L56-L79](https://github.com/miyu-agent/litemiyu/blob/e20509e243b55aac807b7d7ed0d45cde60262d66/docs/en/guide/skills-mcp.md#L56-L79); [crates/lm-engine/src/skills/watch.rs L84-L123](https://github.com/miyu-agent/litemiyu/blob/e20509e243b55aac807b7d7ed0d45cde60262d66/crates/lm-engine/src/skills/watch.rs#L84-L123).
- Basis: structural
- Confidence: Medium
- Caveats: Skill-creator is explicit requested skill authoring; no separately evidenced autonomous external prospective choice to adapt capability is inferred merely from writing a skill or memory.
- External distinction: Actual provider model lists and catalog details; removed models no longer offered.
- Future / prospective distinction: Model/default selection determines later requests and future sessions.
- Adaptation option generated: Available replacement provider/model from refreshed catalog and provider lists.
- Path back into current capability / S3: Configure current model and ChatDefault; subsequent requests and sessions use selection.

## S5 — Policy and identity

- State: —
- Function: No distinct identity-level arbitration loop.
- Disturbance / variety regulated: User may configure prompt, preset or individual dangerous commands.
- Decisive decision or feedback right: No identity-level issue-to-authority loop established.
- Decision owner: Not established.
- Supporting / enforcement mechanisms: Prompt file, project instructions, presets and tool confirmation.
- Closure path: Configuration bounds later operations but does not evidence returned ultimate-policy judgment.
- Boundary reachability: Not applicable.
- Why this is / is not agent-owned: Static configuration and ordinary tool permission are not S5.
- Evidence: [docs/en/guide/memory.md L7-L47](https://github.com/miyu-agent/litemiyu/blob/e20509e243b55aac807b7d7ed0d45cde60262d66/docs/en/guide/memory.md#L7-L47); [docs/en/guide/sessions.md L14-L27](https://github.com/miyu-agent/litemiyu/blob/e20509e243b55aac807b7d7ed0d45cde60262d66/docs/en/guide/sessions.md#L14-L27); [docs/en/guide/tools.md L42-L75](https://github.com/miyu-agent/litemiyu/blob/e20509e243b55aac807b7d7ed0d45cde60262d66/docs/en/guide/tools.md#L42-L75).
- Basis: structural
- Confidence: Medium
- Caveats: No repository maintainer governance credited.

### Absence scope

- Surfaces inspected: Prompt and project instructions, presets, confirmation and operator configuration.
- Plausible first-party paths checked: Identity prompt changes, setting changes, per-command approval and user questions.
- Why no material first-party path remains: No distinct identity/ultimate-policy issue raised and adjudicated with policy return; static constraints and generic controls do not establish it.

## Recursion

Fresh and forked child sessions are delegated work cells, not demonstrated recursively viable systems.

## Variety and escalation

The agent can inspect job progress and stop work; operator confirms dangerous commands and can intervene. Scheduling continues only while a window is open. Session logs and memory preserve local context, not independent audit or policy.

## Evidence gaps

Pinned source and documentation review only. No live model or native integration test run, and no independent second semantic review. Generic MCP and user-defined skills are not assumed to implement additional VSM functions.
