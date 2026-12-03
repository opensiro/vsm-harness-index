---
harness_id: zero-harness
project_name: zero-harness
repository: https://github.com/devinjones812/zero-harness
review_ref: 117b87986fff430e2c324da021d09b787cbb06c8
reviewed_at: 2026-12-03
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: A
autonomy_s3: P
autonomy_s3_star: A
autonomy_s4: P
autonomy_s5: —
---

# zero-harness

## Review boundary

- System in focus: One installed zero terminal harness, its main task session, child work and its supported self-repair session.
- Purpose and identity: Efficient and reliable coding-agent operation.
- Relevant environment: User, project workspace, external model APIs and capabilities, current harness failures.
- Standard-distribution boundary: Python CLI, local loop, model routing, tools, approval modes and commands; the documented editable installation is credited for self-repair. Model APIs and third-party skills remain external.
- Credited operating / distribution surfaces: Interactive loop, read-only and editing subagents, worktree merges, live steering, model tier selection and self-improve/reload.
- Adjacent first-party surfaces excluded from ownership: Upstream maintainer governance, arbitrary user skills, external browser harness.
- First-party operating / deployment modes considered: Installed interactive terminal, ask/auto-review/auto-max and editable self-repair mode.
- Recursion level: Current user-facing installed harness and its controlled work, including a separate diagnostic session for that installation.
- Reviewed revision: 117b87986fff430e2c324da021d09b787cbb06c8
- Observation date: 2026-12-03
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The terminal starts an agent loop and separate input loop. The model selects tool calls; results and live user messages re-enter history. Independent subagents can use their own worktree; conflict-aware merge planning protects other edits and returns the unresolved diff. User-invoked self-improve captures raw session evidence and opens a separate agent in the editable harness source; reload restarts into preserved history. [src/zero_harness/main.py L80-L109](https://github.com/devinjones812/zero-harness/blob/117b87986fff430e2c324da021d09b787cbb06c8/src/zero_harness/main.py#L80-L109); [src/zero_harness/main.py L161-L215](https://github.com/devinjones812/zero-harness/blob/117b87986fff430e2c324da021d09b787cbb06c8/src/zero_harness/main.py#L161-L215); [src/zero_harness/tools/subagent/tool.py L113-L126](https://github.com/devinjones812/zero-harness/blob/117b87986fff430e2c324da021d09b787cbb06c8/src/zero_harness/tools/subagent/tool.py#L113-L126); [src/zero_harness/tools/subagent/tool.py L169-L196](https://github.com/devinjones812/zero-harness/blob/117b87986fff430e2c324da021d09b787cbb06c8/src/zero_harness/tools/subagent/tool.py#L169-L196); [src/zero_harness/commands/self_improve.py L53-L80](https://github.com/devinjones812/zero-harness/blob/117b87986fff430e2c324da021d09b787cbb06c8/src/zero_harness/commands/self_improve.py#L53-L80).

## Operational model

Model-directed tool execution and parallel child work serve the current task. The root assigns nonoverlapping work and repairs remaining integration conflicts. User can stop the overall current commitment and confirm costly or risky changes. A separate diagnosis session can challenge the operation of zero itself; human approval is required before durable repairs and reload.

## S1 — Operations

- State: A
- Function: Execute coding work through selected tools.
- Disturbance / variety regulated: Variable code and research tasks, errors and workspace state.
- Decisive decision or feedback right: Choose reads, edits, commands and delegated work.
- Decision owner: Main and child model agents.
- Supporting / enforcement mechanisms: Interactive model/tool loop, tools, context, approval enforcement.
- Closure path: Model calls tools; their results return to history; child reports trigger or enter subsequent turns.
- Boundary reachability: Installed zero terminal starts native tool loop.
- Why this is / is not agent-owned: Model exercises task-specific discretion.
- Evidence: [src/zero_harness/main.py L161-L215](https://github.com/devinjones812/zero-harness/blob/117b87986fff430e2c324da021d09b787cbb06c8/src/zero_harness/main.py#L161-L215); [src/zero_harness/llm.py L11-L16](https://github.com/devinjones812/zero-harness/blob/117b87986fff430e2c324da021d09b787cbb06c8/src/zero_harness/llm.py#L11-L16); [src/zero_harness/tools/subagent/tool.py L138-L166](https://github.com/devinjones812/zero-harness/blob/117b87986fff430e2c324da021d09b787cbb06c8/src/zero_harness/tools/subagent/tool.py#L138-L166); [src/zero_harness/prompt.py L82-L109](https://github.com/devinjones812/zero-harness/blob/117b87986fff430e2c324da021d09b787cbb06c8/src/zero_harness/prompt.py#L82-L109).
- Basis: structural
- Confidence: High
- Caveats: Provider inference is external; no live model run.

## S2 — Coordination

- State: A
- Function: Prevent destructive overlap between main and editing child operations.
- Disturbance / variety regulated: Concurrent edits to the same paths after a snapshot.
- Decisive decision or feedback right: Choose disjoint assignments and resolve returned conflicting diffs.
- Decision owner: Main agent.
- Supporting / enforcement mechanisms: Isolated snapshot worktrees, serialized merge, three-way plan and explicit conflict report.
- Closure path: Child changes merge only when compatible and approved where required; conflicts return to root to reconcile.
- Boundary reachability: Editing subagent mode is supported when requested.
- Why this is / is not agent-owned: Root selects overlap attenuation and resolves retained incompatible edits; deterministic merge supports it.
- Evidence: [src/zero_harness/tools/subagent/tool.py L23-L32](https://github.com/devinjones812/zero-harness/blob/117b87986fff430e2c324da021d09b787cbb06c8/src/zero_harness/tools/subagent/tool.py#L23-L32); [src/zero_harness/tools/subagent/tool.py L113-L126](https://github.com/devinjones812/zero-harness/blob/117b87986fff430e2c324da021d09b787cbb06c8/src/zero_harness/tools/subagent/tool.py#L113-L126); [src/zero_harness/tools/subagent/tool.py L169-L196](https://github.com/devinjones812/zero-harness/blob/117b87986fff430e2c324da021d09b787cbb06c8/src/zero_harness/tools/subagent/tool.py#L169-L196); [src/zero_harness/tools/subagent/worktrees.py L79-L105](https://github.com/devinjones812/zero-harness/blob/117b87986fff430e2c324da021d09b787cbb06c8/src/zero_harness/tools/subagent/worktrees.py#L79-L105).
- Basis: structural
- Confidence: High
- Caveats: Parent approval concerns applying edits, not the inter-writer reconciliation judgment.
- Distinct S1 units: Main coding agent and independently executing editing subagents.
- Inter-S1 disturbance: Main or another child can modify the same path after snapshot.
- Attenuating coordination relation: Explicit disjoint-file brief, isolated worktrees, serialized merge and retained conflicting diff.
- Feedback into subsequent S1 behaviour: Root receives concrete conflicts and applies only what still fits.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: Native conflict detection and root correction attenuate concurrent writer interference.

## S3 — Current control

- State: P
- Function: Regulate the whole current session and outstanding child commitments.
- Disturbance / variety regulated: Active work that should stop, reload or use expensive model resources.
- Decisive decision or feedback right: Choose whether to cancel current turn/children, reload with active work or authorize expensive child.
- Decision owner: Human operator.
- Supporting / enforcement mechanisms: Live input, cancellation, reload prompt and smart-model approval.
- Closure path: Human interrupts turn or cancels child tasks; reload can terminate work; approval gates expensive child launch.
- Boundary reachability: Interactive input and reload paths inspect live work and enforce decisions.
- Why this is / is not agent-owned: No root-agent path to cancel or govern all active subagents is established; agent can kill its shell jobs only.
- Evidence: [src/zero_harness/main.py L130-L158](https://github.com/devinjones812/zero-harness/blob/117b87986fff430e2c324da021d09b787cbb06c8/src/zero_harness/main.py#L130-L158); [src/zero_harness/commands/reload.py L11-L23](https://github.com/devinjones812/zero-harness/blob/117b87986fff430e2c324da021d09b787cbb06c8/src/zero_harness/commands/reload.py#L11-L23); [src/zero_harness/tools/subagent/tool.py L129-L135](https://github.com/devinjones812/zero-harness/blob/117b87986fff430e2c324da021d09b787cbb06c8/src/zero_harness/tools/subagent/tool.py#L129-L135); [src/zero_harness/tools/subagent/tool.py L199-L204](https://github.com/devinjones812/zero-harness/blob/117b87986fff430e2c324da021d09b787cbb06c8/src/zero_harness/tools/subagent/tool.py#L199-L204); [src/zero_harness/tools/job.py L3-L26](https://github.com/devinjones812/zero-harness/blob/117b87986fff430e2c324da021d09b787cbb06c8/src/zero_harness/tools/job.py#L3-L26).
- Basis: structural
- Confidence: Medium
- Caveats: Native job status/kill is a partial local control mechanism; not credited as autonomous whole-session S3.
- Whole-system current view: User-visible live current turn, child status, outstanding jobs and reload count.
- Current-control decision scope: Interrupt root, cancel all children, authorize termination/reload or expensive subagent.

## S3* — Complementary audit

- State: A
- Function: Challenge the harness's current/previous execution when observed behavior falls short.
- Disturbance / variety regulated: A failed session or misleading ordinary operational response.
- Decisive decision or feedback right: Independently diagnose causes from actual transcript and source.
- Decision owner: Separate self-improve model session.
- Supporting / enforcement mechanisms: Captured screen and session JSON, source checkout, fresh diagnostic brief and proposed repair.
- Closure path: Diagnostic session reads raw evidence, proposes cause and fix; accepted fix is applied and tested after reload in original session.
- Boundary reachability: User invokes self-improve in editable installation; command opens new zero with concrete evidence paths.
- Why this is / is not agent-owned: Human initiates and accepts repair; separate model owns diagnostic judgment from primary artifacts.
- Evidence: [src/zero_harness/commands/self_improve.py L14-L43](https://github.com/devinjones812/zero-harness/blob/117b87986fff430e2c324da021d09b787cbb06c8/src/zero_harness/commands/self_improve.py#L14-L43); [src/zero_harness/commands/self_improve.py L53-L80](https://github.com/devinjones812/zero-harness/blob/117b87986fff430e2c324da021d09b787cbb06c8/src/zero_harness/commands/self_improve.py#L53-L80); [src/zero_harness/main.py L69-L92](https://github.com/devinjones812/zero-harness/blob/117b87986fff430e2c324da021d09b787cbb06c8/src/zero_harness/main.py#L69-L92).
- Basis: structural
- Confidence: Medium
- Caveats: Audit is failure-triggered and targets the harness itself, not every coding output. Auto-review of prospective command risk is not credited as S3*.
- Claim being audited: Adequacy of the actual zero harness behavior in a previous/current task session.
- Ordinary reporting path: Main task response and normal tool/terminal messages.
- Complementary access path: Separate diagnostic agent reads captured raw terminal evidence, model history and actual harness source; can search external alternatives.
- Independence boundary: Fresh zero session in harness checkout, not the operational session's continuation; diagnosis from primary artifacts.
- Who acts on findings: Diagnostic agent proposes and implements approved fixes; operator reloads and tests the actual original session.

## S4 — Adaptation

- State: P
- Function: Adapt durable model capability and installed harness for subsequent work.
- Disturbance / variety regulated: External model availability, price, context and tooling alternatives; observed capability failures.
- Decisive decision or feedback right: Select persisted model/tier or approve self-improve source revision.
- Decision owner: Human operator, supported by model suggestions and diagnostic agent.
- Supporting / enforcement mechanisms: Refreshed external catalog, account-aware model picker, tier suggestions and editable repair command.
- Closure path: Selected model/tier persists; owner-approved code repairs become active on reload, then tested in original session.
- Boundary reachability: Model/tier command works in normal installation; self-improve requires editable clone.
- Why this is / is not agent-owned: Selection and adoption of durable capability change are operator-owned.
- Evidence: [src/zero_harness/catalog.py L22-L71](https://github.com/devinjones812/zero-harness/blob/117b87986fff430e2c324da021d09b787cbb06c8/src/zero_harness/catalog.py#L22-L71); [src/zero_harness/models/tiers.py L24-L46](https://github.com/devinjones812/zero-harness/blob/117b87986fff430e2c324da021d09b787cbb06c8/src/zero_harness/models/tiers.py#L24-L46); [src/zero_harness/commands/model.py L18-L56](https://github.com/devinjones812/zero-harness/blob/117b87986fff430e2c324da021d09b787cbb06c8/src/zero_harness/commands/model.py#L18-L56); [src/zero_harness/commands/self_improve.py L16-L42](https://github.com/devinjones812/zero-harness/blob/117b87986fff430e2c324da021d09b787cbb06c8/src/zero_harness/commands/self_improve.py#L16-L42); [src/zero_harness/main.py L69-L92](https://github.com/devinjones812/zero-harness/blob/117b87986fff430e2c324da021d09b787cbb06c8/src/zero_harness/main.py#L69-L92).
- Basis: structural
- Confidence: High
- Caveats: Catalog refresh alone is sensing; optional external research and owner-approved fix path are not autonomous strategic selection.
- External distinction: models.dev capabilities, provider account list, model family, price and context; optional external search for alternative harness mechanisms.
- Future / prospective distinction: Persisted tier/model and approved source changes alter later runs rather than only current output.
- Adaptation option generated: Suggested available model/effort and proposed harness changes.
- Path back into current capability / S3: Saved config sets subsequent models; user-approved editable source changes apply by restart with retained history.

## S5 — Policy and identity

- State: —
- Function: No distinct identity/ultimate-policy resolution loop established.
- Disturbance / variety regulated: Risky commands, approval settings and failures.
- Decisive decision or feedback right: No identity-level authority path evidenced.
- Decision owner: Not established.
- Supporting / enforcement mechanisms: User rules, approval mode, command risk review and self-improve repair prompt.
- Closure path: Settings apply to subsequent work but no distinct identity/policy issue resolution loop.
- Boundary reachability: Not applicable.
- Why this is / is not agent-owned: Configuration, command authorization and approved local capability fixes are not sufficient for S5.
- Evidence: [src/zero_harness/commands/mode.py L16-L36](https://github.com/devinjones812/zero-harness/blob/117b87986fff430e2c324da021d09b787cbb06c8/src/zero_harness/commands/mode.py#L16-L36); [src/zero_harness/permissions.py L117-L140](https://github.com/devinjones812/zero-harness/blob/117b87986fff430e2c324da021d09b787cbb06c8/src/zero_harness/permissions.py#L117-L140); [src/zero_harness/prompt.py L18-L36](https://github.com/devinjones812/zero-harness/blob/117b87986fff430e2c324da021d09b787cbb06c8/src/zero_harness/prompt.py#L18-L36); [src/zero_harness/commands/self_improve.py L14-L43](https://github.com/devinjones812/zero-harness/blob/117b87986fff430e2c324da021d09b787cbb06c8/src/zero_harness/commands/self_improve.py#L14-L43).
- Basis: structural
- Confidence: Medium
- Caveats: No external project governance credited.

### Absence scope

- Surfaces inspected: Default rules, prompt assembly, approval mode, command reviewer and self-improve brief.
- Plausible first-party paths checked: Persistent mode changes, user rules editing, self-repair approval, risky command review.
- Why no material first-party path remains: These configure operational permissions or adapt code capability; no distinct issue of ultimate identity/policy reaches an authority through a specific returned policy decision path.

## Recursion

Child subagents cannot spawn further subagents. The separate repair session is a diagnostic role at the installed-harness boundary rather than a nested viable system.

## Variety and escalation

Worktree conflicts return with raw diffs. Risky actions and expensive subagent decisions reach the operator. Independent diagnosis may propose durable improvements when the harness falls short; operator approval, reload and test close adoption.

## Evidence gaps

Pinned source and documentation review only. No live paid model run, native integration tests or independent second semantic review performed. The diagnosis path is explicit prompt-based behavior, not a proof of successful repair or reviewer quality. Generic user-authored skills are outside the credited boundary.
