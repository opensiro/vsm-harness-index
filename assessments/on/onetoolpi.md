---
harness_id: onetoolpi
project_name: OneToolPi
repository: https://github.com/TheMrFishCommits/OneToolPi
review_ref: 35cce47ac5552272baba17ba12dbd72639c310e2
reviewed_at: 2026-12-09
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
# OneToolPi

## Review boundary

- System in focus: OneToolPi configured pi coding-agent extension, including supported child invocation.
- Purpose and identity: Model-directed coding with a minimal shell/media tool interface.
- Relevant environment: User tasks, source tree, local commands, provider and tool results.
- Standard-distribution boundary: Shipped extension, system prompt and pi configuration installer.
- Credited operating / distribution surfaces: Configured pi session with replacement bash, optional view_media, child invocation, guard and background registry.
- Adjacent first-party surfaces excluded from ownership: Comparative eval runner, fixtures, cost analysis scripts, tests and CI; underlying pi capabilities outside the configured extension not credited automatically.
- First-party operating / deployment modes considered: One-session launch and installed default configuration, interactive/noninteractive, model-selected shell delegation.
- Recursion level: Coding session and its child tasks, not the developer organization or evaluation experiment.
- Reviewed revision: 35cce47ac5552272baba17ba12dbd72639c310e2
- Observation date: 2026-12-09
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The installer configures the pi host to load the extension and minimal prompt. Registered bash executes the model's command, returns shaped output and status, and preserves background logs. Optional image input and a per-session guard are hooked into pi; child links support accounting. [README.md](https://github.com/TheMrFishCommits/OneToolPi/blob/35cce47ac5552272baba17ba12dbd72639c310e2/README.md); [scripts/onetool.mjs](https://github.com/TheMrFishCommits/OneToolPi/blob/35cce47ac5552272baba17ba12dbd72639c310e2/scripts/onetool.mjs); [extension/index.ts](https://github.com/TheMrFishCommits/OneToolPi/blob/35cce47ac5552272baba17ba12dbd72639c310e2/extension/index.ts); [extension/core.mjs](https://github.com/TheMrFishCommits/OneToolPi/blob/35cce47ac5552272baba17ba12dbd72639c310e2/extension/core.mjs).

## Operational model

The model reads, edits and checks artifacts via shell, can delegate a self-contained task to another pi invocation, and consumes results to continue. The host chooses configuration and approves destructive effects in interactive mode; the extension does not determine the model's task decisions.

## S1 — Operations

- State: A
- Function: Complete coding tasks via model-chosen shell actions.
- Disturbance / variety regulated: Task and workspace variation, command output/errors and tests.
- Decisive decision or feedback right: Choose commands, arguments, delegation and corrections until task completion.
- Decision owner: Configured pi model.
- Supporting / enforcement mechanisms: Extension tools, shell executor, logs, guard, host agent loop.
- Closure path: Model requests bash/media; executor returns evidence and status; model reads results and chooses further actions or final answer.
- Why this is / is not agent-owned: The prompt explicitly assigns discretionary coding and verification to the model; deterministic shell only executes.
- Evidence: [prompts/SYSTEM.md](https://github.com/TheMrFishCommits/OneToolPi/blob/35cce47ac5552272baba17ba12dbd72639c310e2/prompts/SYSTEM.md); [extension/index.ts](https://github.com/TheMrFishCommits/OneToolPi/blob/35cce47ac5552272baba17ba12dbd72639c310e2/extension/index.ts); [extension/core.mjs](https://github.com/TheMrFishCommits/OneToolPi/blob/35cce47ac5552272baba17ba12dbd72639c310e2/extension/core.mjs); [README.md](https://github.com/TheMrFishCommits/OneToolPi/blob/35cce47ac5552272baba17ba12dbd72639c310e2/README.md)
- Basis: structural
- Confidence: high
- Caveats: Static inspection of the pinned distribution; no live provider run.
- Boundary reachability: Documented launch and installer enable the registered tools in an actual pi session.


## S2 — Coordination

- State: —
- Function: No inter-S1 conflict regulation established.
- Disturbance / variety regulated: Possible overlapping parent/child edits; no explicit cross-unit collision witness and regulation.
- Decisive decision or feedback right: None established.
- Decision owner: Parent model delegates local tasks; runtime caps nesting.
- Supporting / enforcement mechanisms: Child links, notes, process registry and depth limit.
- Closure path: Child output can return to parent; no specific coordination response to incompatible operational actions.
- Why this is / is not agent-owned: Delegation, output return and accounting are not S2.
- Evidence: [prompts/SYSTEM.md](https://github.com/TheMrFishCommits/OneToolPi/blob/35cce47ac5552272baba17ba12dbd72639c310e2/prompts/SYSTEM.md); [extension/index.ts](https://github.com/TheMrFishCommits/OneToolPi/blob/35cce47ac5552272baba17ba12dbd72639c310e2/extension/index.ts); [extension/core.mjs](https://github.com/TheMrFishCommits/OneToolPi/blob/35cce47ac5552272baba17ba12dbd72639c310e2/extension/core.mjs); [tools/trace-summary.mjs](https://github.com/TheMrFishCommits/OneToolPi/blob/35cce47ac5552272baba17ba12dbd72639c310e2/tools/trace-summary.mjs)
- Basis: structural
- Confidence: medium
- Caveats: Static inspection of the pinned distribution; no live provider run.

### Absence scope

- Surfaces inspected: Prompt, child environment and session hooks, registry, accounting.
- Plausible first-party paths checked: Child task dispatch, parent links, background process tracking and note files.
- Why no material first-party path remains: No shipped reservation, negotiation or conflict-specific feedback into multiple distinct work units.

## S3 — Inside-and-now control

- State: —
- Function: No whole-system current regulation established.
- Disturbance / variety regulated: Local background process activity, nesting and destructive effect requests.
- Decisive decision or feedback right: No whole-system allocation/reprioritization decision.
- Decision owner: Model chooses local commands; human can stop commands and approve effects.
- Supporting / enforcement mechanisms: Registry, depth limit, /bg, guard, cost summaries.
- Closure path: Stop/allow decisions affect a local process or call, not a portfolio of operational commitments.
- Why this is / is not agent-owned: Local supervision and task decomposition do not establish S3 or parent S3.
- Evidence: [extension/index.ts](https://github.com/TheMrFishCommits/OneToolPi/blob/35cce47ac5552272baba17ba12dbd72639c310e2/extension/index.ts); [extension/core.mjs](https://github.com/TheMrFishCommits/OneToolPi/blob/35cce47ac5552272baba17ba12dbd72639c310e2/extension/core.mjs); [tools/trace-summary.mjs](https://github.com/TheMrFishCommits/OneToolPi/blob/35cce47ac5552272baba17ba12dbd72639c310e2/tools/trace-summary.mjs); [prompts/SYSTEM.md](https://github.com/TheMrFishCommits/OneToolPi/blob/35cce47ac5552272baba17ba12dbd72639c310e2/prompts/SYSTEM.md)
- Basis: structural
- Confidence: medium
- Caveats: Static inspection of the pinned distribution; no live provider run.

### Absence scope

- Surfaces inspected: Session hooks, registry, /bg, guard, child accounting and prompt.
- Plausible first-party paths checked: Background listing/kill, child depth limits and token rollup as possible current-control paths.
- Why no material first-party path remains: No function-specific resource bargaining, commitment allocation or whole-system intervention loop with returned decision; controls concern local tool execution.

## S3* — Complementary audit

- State: —
- Function: No distinct complementary audit loop in coding mode.
- Disturbance / variety regulated: Risk of incorrect task completion.
- Decisive decision or feedback right: Model performs its ordinary tests and self-checks.
- Decision owner: Operational model; external eval verifier in separate experiment.
- Supporting / enforcement mechanisms: Tests, logs, trace summaries, fixture verifiers.
- Closure path: Normal verification informs the same task; eval results report experimental outcomes.
- Why this is / is not agent-owned: Separate benchmark verifier is outside the configured coding mode; no operational complementary audit is wired back.
- Evidence: [prompts/SYSTEM.md](https://github.com/TheMrFishCommits/OneToolPi/blob/35cce47ac5552272baba17ba12dbd72639c310e2/prompts/SYSTEM.md); [README.md](https://github.com/TheMrFishCommits/OneToolPi/blob/35cce47ac5552272baba17ba12dbd72639c310e2/README.md); [eval/run-lanes.mjs](https://github.com/TheMrFishCommits/OneToolPi/blob/35cce47ac5552272baba17ba12dbd72639c310e2/eval/run-lanes.mjs); [tools/trace-summary.mjs](https://github.com/TheMrFishCommits/OneToolPi/blob/35cce47ac5552272baba17ba12dbd72639c310e2/tools/trace-summary.mjs)
- Basis: structural
- Confidence: medium
- Caveats: Static inspection of the pinned distribution; no live provider run.

### Absence scope

- Surfaces inspected: Prompt, extension, trace analyzer and comparative eval runner.
- Plausible first-party paths checked: Self-tests, child delegation, benchmark verifier and raw log inspection.
- Why no material first-party path remains: Ordinary self-checks are not independent; external comparative experiment does not control subsequent coding sessions.

## S4 — Outside-and-then intelligence

- State: —
- Function: No prospective adaptation loop in configured coding mode.
- Disturbance / variety regulated: Model capability differences and shell behavior.
- Decisive decision or feedback right: No agent or parent adaptation judgment returned by a shipped runtime loop.
- Decision owner: Operator selects model/configuration; extension adjusts tool visibility mechanically.
- Supporting / enforcement mechanisms: Model_select hook, installer, eval lanes and token summaries.
- Closure path: Image tool visibility responds to present capability; experimental comparisons report results separately.
- Why this is / is not agent-owned: Reactive capability checking and optional benchmarks do not establish prospective S4 closure.
- Evidence: [extension/index.ts](https://github.com/TheMrFishCommits/OneToolPi/blob/35cce47ac5552272baba17ba12dbd72639c310e2/extension/index.ts); [scripts/onetool.mjs](https://github.com/TheMrFishCommits/OneToolPi/blob/35cce47ac5552272baba17ba12dbd72639c310e2/scripts/onetool.mjs); [eval/run-lanes.mjs](https://github.com/TheMrFishCommits/OneToolPi/blob/35cce47ac5552272baba17ba12dbd72639c310e2/eval/run-lanes.mjs); [README.md](https://github.com/TheMrFishCommits/OneToolPi/blob/35cce47ac5552272baba17ba12dbd72639c310e2/README.md)
- Basis: structural
- Confidence: medium
- Caveats: Static inspection of the pinned distribution; no live provider run.

### Absence scope

- Surfaces inspected: Model selection hooks, installer, eval lanes and analysis docs.
- Plausible first-party paths checked: Media capability change, prompt variant experiments and manually chosen configuration.
- Why no material first-party path remains: No in-boundary prospective option-generation and decision loop is wired from external evidence into ongoing capability.

## S5 — Policy and identity

- State: —
- Function: No identity-level decision path established.
- Disturbance / variety regulated: Destructive commands and tool scope.
- Decisive decision or feedback right: No ultimate-policy adjudication loop.
- Decision owner: Operator configures guard and prompt; approves individual calls.
- Supporting / enforcement mechanisms: Guard hook, settings, apply/revert installer.
- Closure path: Local permission decision returns to command execution.
- Why this is / is not agent-owned: Guard approval and static prompt are not ultimate policy closure.
- Evidence: [extension/index.ts](https://github.com/TheMrFishCommits/OneToolPi/blob/35cce47ac5552272baba17ba12dbd72639c310e2/extension/index.ts); [extension/core.mjs](https://github.com/TheMrFishCommits/OneToolPi/blob/35cce47ac5552272baba17ba12dbd72639c310e2/extension/core.mjs); [scripts/onetool.mjs](https://github.com/TheMrFishCommits/OneToolPi/blob/35cce47ac5552272baba17ba12dbd72639c310e2/scripts/onetool.mjs); [prompts/SYSTEM.md](https://github.com/TheMrFishCommits/OneToolPi/blob/35cce47ac5552272baba17ba12dbd72639c310e2/prompts/SYSTEM.md)
- Basis: structural
- Confidence: medium
- Caveats: Static inspection of the pinned distribution; no live provider run.

### Absence scope

- Surfaces inspected: Guard, system prompt, installer and interactive approval.
- Plausible first-party paths checked: Guard disable/approval, default tools and prompt replacement.
- Why no material first-party path remains: No shipped identity/ultimate-policy issue escalation and authoritative return path; all identified choices are configuration or local effects.

## Recursion

Child invocations provide bounded delegation and accounting, not proven recursively viable units.

## Variety and escalation

Command outcomes and logs feed the model, while destructive-call prompts, aborts and nesting limits constrain local operation. No distinct metasystem escalation is established.

## Evidence gaps

No live model execution, independent semantic review, or reproduction of the comparison benchmark; the configured pi host is a declared dependency.

