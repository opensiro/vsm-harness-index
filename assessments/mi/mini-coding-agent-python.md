---
harness_id: mini-coding-agent-python
project_name: Mini Coding Agent (Python)
repository: https://github.com/ARUNAGIRINATHAN-K/mini-coding-agent
review_ref: 7ae8081b14c839ff5b17d5cb607cd52f84b4bb8b
reviewed_at: 2026-11-30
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

# Mini Coding Agent (Python)

## Review boundary

- System in focus: One installed Mini Coding Agent CLI and its local repository workspace.
- Purpose and identity: Apply operator-supplied coding tasks with an Ollama-backed model, repository tools and resumable sessions.
- Relevant environment: Python 3.10+, the local filesystem, Git, Ollama and the invoking operator.
- Standard-distribution boundary: Packaged console launcher, MiniAgent, built-in tool manager, local context index, prompt composer and session store.
- Credited operating / distribution surfaces: Interactive and one-shot Ollama CLI, model-selected operational tools, read-only delegation, session persistence and operator permission modes.
- Adjacent first-party surfaces excluded from ownership: Tests, fake model client, teaching material, repository-maintainer workflows and Ollama internals.
- First-party operating / deployment modes considered: Interactive and one-shot turns, resumed sessions, ask/auto/never permission modes and the first-party bounded child.
- Recursion level: One coding workspace, with a subordinate read-only task invocation.
- Reviewed revision: 7ae8081b14c839ff5b17d5cb607cd52f84b4bb8b
- Observation date: 2026-11-30
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The console launcher constructs a workspace, JSON session store and Ollama client. MiniAgent builds a repository summary and prompt, parses model responses into tool calls or answers, dispatches tools, and saves each observation for subsequent turns. The delegate tool launches a bounded read-only child with its own session and returns its text to the root turn.

[pyproject.toml](https://github.com/ARUNAGIRINATHAN-K/mini-coding-agent/blob/7ae8081b14c839ff5b17d5cb607cd52f84b4bb8b/pyproject.toml#L6-L15) · [mini_coding_agent/cli.py](https://github.com/ARUNAGIRINATHAN-K/mini-coding-agent/blob/7ae8081b14c839ff5b17d5cb607cd52f84b4bb8b/mini_coding_agent/cli.py#L58-L98) · [mini_coding_agent/agent.py](https://github.com/ARUNAGIRINATHAN-K/mini-coding-agent/blob/7ae8081b14c839ff5b17d5cb607cd52f84b4bb8b/mini_coding_agent/agent.py#L145-L198) · [mini_coding_agent/tools.py](https://github.com/ARUNAGIRINATHAN-K/mini-coding-agent/blob/7ae8081b14c839ff5b17d5cb607cd52f84b4bb8b/mini_coding_agent/tools.py#L182-L193)

## Operational model

The root coding agent chooses how to investigate or modify the repository and when to report a result. Reading tools are available without an approval exchange. In auto mode, model-selected writes and commands can execute directly. In ask mode, the operator decides whether a specific risky action is allowed.

## S1 — Operations

- State: A
- Function: Produce a repository investigation or coding result from a workspace task.
- Disturbance / variety regulated: Unknown repository state and unexpected tool outputs or model responses.
- Decisive decision or feedback right: Choose the next tool or the final response.
- Decision owner: The model acting in MiniAgent, including the packaged auto-approval mode for coding changes.
- Supporting / enforcement mechanisms: Ollama adapter, schema and path validation, repository context, runtime budgets and local session storage.
- Closure path: A tool result is recorded in session history and the next model prompt consumes it. A final answer is saved and returned through the CLI.
- Boundary reachability: The console script constructs the same MiniAgent for one-shot and interactive execution, with the bundled tool manager.
- Why this is / is not agent-owned: The launcher and runtime execute the workflow. The model decides which operational action to take after observing the workspace.
- Evidence: [pyproject.toml](https://github.com/ARUNAGIRINATHAN-K/mini-coding-agent/blob/7ae8081b14c839ff5b17d5cb607cd52f84b4bb8b/pyproject.toml#L6-L15) · [mini_coding_agent/cli.py](https://github.com/ARUNAGIRINATHAN-K/mini-coding-agent/blob/7ae8081b14c839ff5b17d5cb607cd52f84b4bb8b/mini_coding_agent/cli.py#L58-L98) · [mini_coding_agent/agent.py](https://github.com/ARUNAGIRINATHAN-K/mini-coding-agent/blob/7ae8081b14c839ff5b17d5cb607cd52f84b4bb8b/mini_coding_agent/agent.py#L145-L198) · [mini_coding_agent/agent.py](https://github.com/ARUNAGIRINATHAN-K/mini-coding-agent/blob/7ae8081b14c839ff5b17d5cb607cd52f84b4bb8b/mini_coding_agent/agent.py#L220-L235) · [mini_coding_agent/tools.py](https://github.com/ARUNAGIRINATHAN-K/mini-coding-agent/blob/7ae8081b14c839ff5b17d5cb607cd52f84b4bb8b/mini_coding_agent/tools.py#L112-L135)
- Basis: structural
- Confidence: high
- Caveats: Source inspection at the pinned revision.

## S2 — Coordination

- State: —
- Function: No first-party inter-S1 coordination decision is supplied.
- Disturbance / variety regulated: Potential interference between a coding agent and its delegated repository investigation.
- Decisive decision or feedback right: No function-specific decisive path was established.
- Decision owner: No evidenced decision owner at this boundary.
- Supporting / enforcement mechanisms: Synchronous read-only child, fixed depth and shared workspace context.
- Closure path: The child finishes before control returns and cannot write. The shipped tool returns research text without a peer coordination or conflict-disposition loop.
- Boundary reachability: The cited code is part of the assessed source distribution.
- Why this is / is not agent-owned: The child finishes before control returns and cannot write. The shipped tool returns research text without a peer coordination or conflict-disposition loop.
- Evidence: [mini_coding_agent/tools.py](https://github.com/ARUNAGIRINATHAN-K/mini-coding-agent/blob/7ae8081b14c839ff5b17d5cb607cd52f84b4bb8b/mini_coding_agent/tools.py#L112-L135) · [mini_coding_agent/tools.py](https://github.com/ARUNAGIRINATHAN-K/mini-coding-agent/blob/7ae8081b14c839ff5b17d5cb607cd52f84b4bb8b/mini_coding_agent/tools.py#L182-L193) · [mini_coding_agent/agent.py](https://github.com/ARUNAGIRINATHAN-K/mini-coding-agent/blob/7ae8081b14c839ff5b17d5cb607cd52f84b4bb8b/mini_coding_agent/agent.py#L145-L198)
- Basis: structural
- Confidence: moderate
- Caveats: Source inspection at the pinned revision.

### Absence scope

- Surfaces inspected: CLI, root turn, ToolManager and child delegation.
- Plausible first-party paths checked: Overlapping writes, coordinated allocations across sibling workers and return of a peer conflict to an owner.
- Why no material first-party path remains: The child finishes before control returns and cannot write. The shipped tool returns research text without a peer coordination or conflict-disposition loop.

## S3 — Inside-and-now control

- State: —
- Function: No whole-workspace current-control mode is evidenced.
- Disturbance / variety regulated: A task can hit limits, fail, or request work beyond the operator's permission.
- Decisive decision or feedback right: No function-specific decisive path was established.
- Decision owner: No evidenced decision owner at this boundary.
- Supporting / enforcement mechanisms: Step and attempt limits, approval questions, session inspection and reset.
- Closure path: Runtime stops are fixed. The approval callback accepts or declines an individual action, with no parent control decision over a whole-workspace commitment informed by a current control view.
- Boundary reachability: The cited code is part of the assessed source distribution.
- Why this is / is not agent-owned: Runtime stops are fixed. The approval callback accepts or declines an individual action, with no parent control decision over a whole-workspace commitment informed by a current control view.
- Evidence: [mini_coding_agent/agent.py](https://github.com/ARUNAGIRINATHAN-K/mini-coding-agent/blob/7ae8081b14c839ff5b17d5cb607cd52f84b4bb8b/mini_coding_agent/agent.py#L145-L205) · [mini_coding_agent/agent.py](https://github.com/ARUNAGIRINATHAN-K/mini-coding-agent/blob/7ae8081b14c839ff5b17d5cb607cd52f84b4bb8b/mini_coding_agent/agent.py#L220-L235) · [mini_coding_agent/cli.py](https://github.com/ARUNAGIRINATHAN-K/mini-coding-agent/blob/7ae8081b14c839ff5b17d5cb607cd52f84b4bb8b/mini_coding_agent/cli.py#L84-L130)
- Basis: structural
- Confidence: moderate
- Caveats: Source inspection at the pinned revision.

### Absence scope

- Surfaces inspected: Agent run outcomes, approval callback and CLI session/context commands.
- Plausible first-party paths checked: Operator-mediated whole-workspace intervention, agent reprioritization of live commitments and runtime limits.
- Why no material first-party path remains: Runtime stops are fixed. The approval callback accepts or declines an individual action, with no parent control decision over a whole-workspace commitment informed by a current control view.

## S3* — Complementary audit

- State: —
- Function: No complementary audit loop with a returned finding is shipped.
- Disturbance / variety regulated: A completion report may differ from workspace artifacts.
- Decisive decision or feedback right: No function-specific decisive path was established.
- Decision owner: No evidenced decision owner at this boundary.
- Supporting / enforcement mechanisms: Tool events, workspace reads and isolated read-only child invocation.
- Closure path: The child receives an arbitrary operational subtask plus parent notes and returns ordinary free text. A separate audit mandate and finding-disposition path are not supplied.
- Boundary reachability: The cited code is part of the assessed source distribution.
- Why this is / is not agent-owned: The child receives an arbitrary operational subtask plus parent notes and returns ordinary free text. A separate audit mandate and finding-disposition path are not supplied.
- Evidence: [mini_coding_agent/tools.py](https://github.com/ARUNAGIRINATHAN-K/mini-coding-agent/blob/7ae8081b14c839ff5b17d5cb607cd52f84b4bb8b/mini_coding_agent/tools.py#L182-L193) · [mini_coding_agent/agent.py](https://github.com/ARUNAGIRINATHAN-K/mini-coding-agent/blob/7ae8081b14c839ff5b17d5cb607cd52f84b4bb8b/mini_coding_agent/agent.py#L145-L198) · [mini_coding_agent/events.py](https://github.com/ARUNAGIRINATHAN-K/mini-coding-agent/blob/7ae8081b14c839ff5b17d5cb607cd52f84b4bb8b/mini_coding_agent/events.py#L14-L58)
- Basis: structural
- Confidence: moderate
- Caveats: Source inspection at the pinned revision.

### Absence scope

- Surfaces inspected: Delegation, session events and model tool feedback.
- Plausible first-party paths checked: A function-specific independent examination of a completion claim with a remedy or escalation returned to control.
- Why no material first-party path remains: The child receives an arbitrary operational subtask plus parent notes and returns ordinary free text. A separate audit mandate and finding-disposition path are not supplied.

## S4 — Outside-and-then intelligence

- State: —
- Function: No prospective capability adaptation path is supplied.
- Disturbance / variety regulated: Future coding tasks can expose new operating needs.
- Decisive decision or feedback right: No function-specific decisive path was established.
- Decision owner: No evidenced decision owner at this boundary.
- Supporting / enforcement mechanisms: Repository index refresh, session notes, bounded history and prompt cache.
- Closure path: Repository and session changes update the inputs to subsequent tasks. No shipped external-signal assessment chooses a prospective change to operating capability and hands it back to the running harness.
- Boundary reachability: The cited code is part of the assessed source distribution.
- Why this is / is not agent-owned: Repository and session changes update the inputs to subsequent tasks. No shipped external-signal assessment chooses a prospective change to operating capability and hands it back to the running harness.
- Evidence: [mini_coding_agent/context.py](https://github.com/ARUNAGIRINATHAN-K/mini-coding-agent/blob/7ae8081b14c839ff5b17d5cb607cd52f84b4bb8b/mini_coding_agent/context.py#L279-L323) · [mini_coding_agent/prompting.py](https://github.com/ARUNAGIRINATHAN-K/mini-coding-agent/blob/7ae8081b14c839ff5b17d5cb607cd52f84b4bb8b/mini_coding_agent/prompting.py#L247-L295) · [mini_coding_agent/agent.py](https://github.com/ARUNAGIRINATHAN-K/mini-coding-agent/blob/7ae8081b14c839ff5b17d5cb607cd52f84b4bb8b/mini_coding_agent/agent.py#L145-L189) · [mini_coding_agent/cli.py](https://github.com/ARUNAGIRINATHAN-K/mini-coding-agent/blob/7ae8081b14c839ff5b17d5cb607cd52f84b4bb8b/mini_coding_agent/cli.py#L68-L82)
- Basis: structural
- Confidence: moderate
- Caveats: Source inspection at the pinned revision.

### Absence scope

- Surfaces inspected: Repository context, prompt composer, memory and startup options.
- Plausible first-party paths checked: Adaptation through retained experiences, manual reconfiguration or external evidence carried into a future capability change.
- Why no material first-party path remains: Repository and session changes update the inputs to subsequent tasks. No shipped external-signal assessment chooses a prospective change to operating capability and hands it back to the running harness.

## S5 — Policy and identity

- State: —
- Function: No operative identity or ultimate-policy loop is supplied.
- Disturbance / variety regulated: Competing requests may exceed the coding task or granted permissions.
- Decisive decision or feedback right: No function-specific decisive path was established.
- Decision owner: No evidenced decision owner at this boundary.
- Supporting / enforcement mechanisms: Fixed role prompt, launch-time permission modes and per-action approval.
- Closure path: The user chooses task and permissions before or during work. The shipped surface does not take an identity-level issue to an authority and return a governing decision into operation.
- Boundary reachability: The cited code is part of the assessed source distribution.
- Why this is / is not agent-owned: The user chooses task and permissions before or during work. The shipped surface does not take an identity-level issue to an authority and return a governing decision into operation.
- Evidence: [mini_coding_agent/prompting.py](https://github.com/ARUNAGIRINATHAN-K/mini-coding-agent/blob/7ae8081b14c839ff5b17d5cb607cd52f84b4bb8b/mini_coding_agent/prompting.py#L131-L165) · [mini_coding_agent/cli.py](https://github.com/ARUNAGIRINATHAN-K/mini-coding-agent/blob/7ae8081b14c839ff5b17d5cb607cd52f84b4bb8b/mini_coding_agent/cli.py#L68-L82) · [mini_coding_agent/agent.py](https://github.com/ARUNAGIRINATHAN-K/mini-coding-agent/blob/7ae8081b14c839ff5b17d5cb607cd52f84b4bb8b/mini_coding_agent/agent.py#L220-L235)
- Basis: structural
- Confidence: moderate
- Caveats: Source inspection at the pinned revision.

### Absence scope

- Surfaces inspected: System prompt, startup permission flags, approval callback and CLI dispatch.
- Plausible first-party paths checked: Escalation of purpose-level conflicts with the result establishing subsequent policy.
- Why no material first-party path remains: The user chooses task and permissions before or during work. The shipped surface does not take an identity-level issue to an authority and return a governing decision into operation.

## Distributed OSS parent arrangement

The end user governs their local tool grants. Repository maintainers and independent contributors operate outside this assessed workspace. Their development and release decisions supply no runtime parent loop here.

## Self-hosted and non-human modes

Ollama can be local or addressed at a configured host. The stock CLI supports operator-supervised per-tool decisions and an auto mode. No separate resident supervisor is supplied.

## Recursion

Delegation spawns a MiniAgent with its own session and a shorter bounded, read-only task. The caller retains the main change commitment and consumes the returned text.

## Variety and escalation

Model decisions absorb repository and tool-output variety. Bounded tool calls, duplicate-call checks, scoped tools, permission decisions and fixed attempt limits constrain operation. Failure and approval events are surfaced locally.

## Evidence gaps

Source-only assessment. No model-quality, permission-enforcement effectiveness or runtime behavior was measured. Generic delegation could carry reviewer instructions, while the shipped assessment boundary uses the generic delegate implementation.
