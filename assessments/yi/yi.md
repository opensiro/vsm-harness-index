---
harness_id: yi
project_name: Yi
repository: https://github.com/jackmaxwil/yi
review_ref: 72a3841cf9541fc49987bf0676dca776c88ac523
reviewed_at: 2026-12-06
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: A
autonomy_s3: A(P)
autonomy_s3_star: C
autonomy_s4: P
autonomy_s5: —
---

# Yi

## Review boundary

- System in focus: A Yi coding session and its plan-owned child sessions on one repository.
- Purpose and identity: Execute repository work with isolated delegation and verifiable task completion.
- Relevant environment: Repository changes, developer briefs, operator interventions, and model endpoints.
- Standard-distribution boundary: The Rust Yi executable, embedded Python bridge and native session/plan storage. Desktop and ACP can attach to the same runtime.
- Credited operating / distribution surfaces: Kernel tool dispatch, scoped children, plan engine, worktree handback, verifier, optional advisor and its promotion command.
- Adjacent first-party surfaces excluded from ownership: Maintainer workflows, eval suites, dogfood settings and external plugin/model internals.
- First-party operating / deployment modes considered: Terminal and headless root sessions, plan-owned workers and optional configured advisor/operator modes.
- Recursion level: Root session family with child sessions as nested operating units.
- Reviewed revision: 72a3841cf9541fc49987bf0676dca776c88ac523
- Observation date: 2026-12-06
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The embedded Python kernel connects model-authored cells to first-party tools. Plans declare transitions and checks. Children can work on isolated copies, and the plan journal tracks state across tool calls. [docs/guide/how-yi-works.md](https://github.com/jackmaxwil/yi/blob/72a3841cf9541fc49987bf0676dca776c88ac523/docs/guide/how-yi-works.md#L3-L23), [docs/guide/how-yi-works.md](https://github.com/jackmaxwil/yi/blob/72a3841cf9541fc49987bf0676dca776c88ac523/docs/guide/how-yi-works.md#L26-L79), [crates/runtime/src/wiring.rs](https://github.com/jackmaxwil/yi/blob/72a3841cf9541fc49987bf0676dca776c88ac523/crates/runtime/src/wiring.rs#L449-L484)

## Operational model

The root and delegated workers can investigate or change a repository. The model chooses next actions or work dispositions, while the runtime owns isolation, state transitions and proof enforcement. The human confirmation path can return a separate plan decision. [docs/guide/lanes.md](https://github.com/jackmaxwil/yi/blob/72a3841cf9541fc49987bf0676dca776c88ac523/docs/guide/lanes.md#L21-L43), [docs/guide/recipes-and-supervisors.md](https://github.com/jackmaxwil/yi/blob/72a3841cf9541fc49987bf0676dca776c88ac523/docs/guide/recipes-and-supervisors.md#L36-L53), [crates/runtime/src/plan/authority.rs](https://github.com/jackmaxwil/yi/blob/72a3841cf9541fc49987bf0676dca776c88ac523/crates/runtime/src/plan/authority.rs#L94-L165)

## S1 — Operations

- State: A
- Function: Investigate or modify repository artifacts within the supplied assignment.
- Disturbance / variety regulated: Changing tool results, repository evidence and constraints during a run.
- Decisive decision or feedback right: Select the next analysis, edit, or worktree action in a bounded coding task.
- Decision owner: The configured root or worker model.
- Supporting / enforcement mechanisms: Embedded Python, first-party runtime dispatch and worktree isolation.
- Closure path: The next model turn receives tool outcomes, and the run returns its answer or patch.
- Boundary reachability: The documented root and worker roles invoke the shipped kernel and native host.
- Why this is / is not agent-owned: Removing the model leaves dispatch and persistence but removes discretionary action selection.
- Evidence: [docs/guide/how-yi-works.md](https://github.com/jackmaxwil/yi/blob/72a3841cf9541fc49987bf0676dca776c88ac523/docs/guide/how-yi-works.md#L3-L23), [docs/guide/how-yi-works.md](https://github.com/jackmaxwil/yi/blob/72a3841cf9541fc49987bf0676dca776c88ac523/docs/guide/how-yi-works.md#L71-L80), [docs/guide/recipes-and-supervisors.md](https://github.com/jackmaxwil/yi/blob/72a3841cf9541fc49987bf0676dca776c88ac523/docs/guide/recipes-and-supervisors.md#L8-L17), [crates/runtime/src/wiring.rs](https://github.com/jackmaxwil/yi/blob/72a3841cf9541fc49987bf0676dca776c88ac523/crates/runtime/src/wiring.rs#L797-L809)
- Basis: structural
- Confidence: medium
- Caveats: Source evidence establishes reachable control flow. Runtime performance was outside the review.

## S2 — Coordination

- State: A
- Function: Coordinate separately delegated repository changes when child patches touch overlapping work.
- Disturbance / variety regulated: A child's patch can conflict with the parent tree after other work has landed.
- Decisive decision or feedback right: Choose whether to integrate or discard each isolated child's contribution after the handback result.
- Decision owner: The owning session model in the documented kernel subagent mode.
- Supporting / enforcement mechanisms: Isolated worktrees, checked merges, conflict provenance and retained branches.
- Closure path: Each accepted patch changes the parent tree used by future handbacks. A conflict leaves that tree intact and returns provenance and a retained candidate for disposition.
- Boundary reachability: The packaged kernel exposes worktree spawning and handback to the parent actor.
- Why this is / is not agent-owned: The integration judgment remains with the parent model. Git checks enforce compatibility.
- Evidence: [docs/guide/lanes.md](https://github.com/jackmaxwil/yi/blob/72a3841cf9541fc49987bf0676dca776c88ac523/docs/guide/lanes.md#L21-L43), [crates/runtime/src/lane/handback.rs](https://github.com/jackmaxwil/yi/blob/72a3841cf9541fc49987bf0676dca776c88ac523/crates/runtime/src/lane/handback.rs#L179-L215), [crates/runtime/src/lane/handback.rs](https://github.com/jackmaxwil/yi/blob/72a3841cf9541fc49987bf0676dca776c88ac523/crates/runtime/src/lane/handback.rs#L273-L347)
- Basis: structural
- Confidence: medium
- Caveats: This witness is scoped to explicit worktree-child handbacks, outside independent top-level sessions.

- Distinct S1 units: Separately dispatched worker sessions operating on isolated copies.
- Inter-S1 disturbance: An earlier handback can change a file subsequently touched by a second child's candidate.
- Attenuating coordination relation: Reconcile each candidate against the actual parent tree and retain conflicting work without altering the accepted tree.
- Feedback into subsequent S1 behaviour: The parent receives conflict provenance and retained work. Accepted changes become the parent state against which subsequent handbacks are attempted.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The closure reacts to concrete shared-repository interference and reports it to the actor that owns patch disposition.

## S3 — Inside-and-now control

- State: A(P)
- Function: Control current commitments across a root-owned plan and its delegated rows.
- Disturbance / variety regulated: Blocked or failed rows can hold an active plan and consume attempts without earning acceptance.
- Decisive decision or feedback right: Rescope or split blocked commitments within the plan, or confirm an eligible escalated resolution in operator mode.
- Decision owner: The root model owns discretionary plan revisions. The legitimate session operator owns confirmed exception decisions.
- Supporting / enforcement mechanisms: Plan frontier, persistent journal, refusal ladder and confirmed user authority.
- Closure path: Plan resolution writes to the journal and changes which commitments can run or close.
- Boundary reachability: The first-party kernel serves the plan engine. The attached operator can inspect the plan and return confirmed decisions.
- Why this is / is not agent-owned: The model chooses a plan repair. The runtime binds and enforces the confirmed operator's decision in the distinct operator mode.
- Evidence: [docs/guide/how-yi-works.md](https://github.com/jackmaxwil/yi/blob/72a3841cf9541fc49987bf0676dca776c88ac523/docs/guide/how-yi-works.md#L26-L69), [crates/runtime/src/plan/ladder.rs](https://github.com/jackmaxwil/yi/blob/72a3841cf9541fc49987bf0676dca776c88ac523/crates/runtime/src/plan/ladder.rs#L30-L72), [crates/runtime/src/plan/authority.rs](https://github.com/jackmaxwil/yi/blob/72a3841cf9541fc49987bf0676dca776c88ac523/crates/runtime/src/plan/authority.rs#L166-L254), [crates/runtime/src/wiring.rs](https://github.com/jackmaxwil/yi/blob/72a3841cf9541fc49987bf0676dca776c88ac523/crates/runtime/src/wiring.rs#L449-L484)
- Basis: structural
- Confidence: medium
- Caveats: The current view spans the selected root plan, within its session family.

- Whole-system current view: The persisted plan includes its rows, blocked/check state, dependencies and next work.
- Current-control decision scope: Change the current scope and order of commitments by splitting a failed row, or settle a blocked commitment through a confirmed parent decision.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Root plan-owning model | A contracted row is refused and requires a changed decomposition | The recorded split changes live row state and downstream commitments | [docs/guide/how-yi-works.md](https://github.com/jackmaxwil/yi/blob/72a3841cf9541fc49987bf0676dca776c88ac523/docs/guide/how-yi-works.md#L43-L69), [crates/runtime/src/plan/ladder.rs](https://github.com/jackmaxwil/yi/blob/72a3841cf9541fc49987bf0676dca776c88ac523/crates/runtime/src/plan/ladder.rs#L173-L216) |
| Parent (`P`) | Operator holding the attached confirmation channel | Current plan reaches an operator-only acceptance or resolution | A confirmed plan operation is bound to the exact plan revision and applied to the journal | [crates/runtime/src/plan/authority.rs](https://github.com/jackmaxwil/yi/blob/72a3841cf9541fc49987bf0676dca776c88ac523/crates/runtime/src/plan/authority.rs#L166-L254), [docs/guide/how-yi-works.md](https://github.com/jackmaxwil/yi/blob/72a3841cf9541fc49987bf0676dca776c88ac523/docs/guide/how-yi-works.md#L43-L69) |

## S3* — Complementary audit

- State: C
- Function: Audit the concrete product behind a claim of task completion.
- Disturbance / variety regulated: A model can claim completion even when the candidate tree fails the configured acceptance check.
- Decisive decision or feedback right: Specify and apply the acceptance contract to the frozen product independently from the producer's report.
- Decision owner: The plan author supplies the check and the verifier evaluates it against the captured product.
- Supporting / enforcement mechanisms: Separate snapshot/staging, contract verifier and journaled verdict.
- Closure path: The plan engine refuses failed verdicts and keeps the row open for corrective work or escalation.
- Boundary reachability: The first-party plan engine installs the verifier and uses it when an applicable contracted row is closed.
- Why this is / is not agent-owned: The decisive audit test is composed in the plan. The checker applies it without taking the model's completion report as the verdict.
- Evidence: [docs/guide/how-yi-works.md](https://github.com/jackmaxwil/yi/blob/72a3841cf9541fc49987bf0676dca776c88ac523/docs/guide/how-yi-works.md#L26-L53), [crates/runtime/src/wiring.rs](https://github.com/jackmaxwil/yi/blob/72a3841cf9541fc49987bf0676dca776c88ac523/crates/runtime/src/wiring.rs#L449-L484), [crates/runtime/src/plan/done.rs](https://github.com/jackmaxwil/yi/blob/72a3841cf9541fc49987bf0676dca776c88ac523/crates/runtime/src/plan/done.rs#L115-L145), [crates/runtime/src/plan/done.rs](https://github.com/jackmaxwil/yi/blob/72a3841cf9541fc49987bf0676dca776c88ac523/crates/runtime/src/plan/done.rs#L522-L655)
- Basis: structural
- Confidence: medium
- Caveats: This claim concerns verifier-backed completion, rather than every todo or arbitrary correctness.

- Claim being audited: A contracted todo's actual product meets its acceptance test.
- Ordinary reporting path: The producing model requests completion.
- Complementary access path: The verifier evaluates a staged or snapshot-backed product against the contract.
- Independence boundary: A separate runtime path obtains and tests the actual product.
- Who acts on findings: The plan engine records refusal and keeps the claim from closing. The owning agent can repair or rescope.

## S4 — Outside-and-then intelligence

- State: P
- Function: Adopt a reusable operating rule for later coding sessions from a project constraint raised during advisor review.
- Disturbance / variety regulated: Repository-specific scope limits and stakeholder conventions recur across work after the current turn.
- Decisive decision or feedback right: Select an advisor finding that merits a standing rule.
- Decision owner: The attached project operator chooses whether to promote the finding.
- Supporting / enforcement mechanisms: Optional advisor, finding IDs, rule file persistence and runtime rule loading.
- Closure path: Promotion saves the selected rule and the shipped runtime applies discovered rules in later sessions.
- Boundary reachability: The configured advisor and explicit operator slash command are first-party surfaces.
- Why this is / is not agent-owned: The advisor proposes a scoped response. The operator owns durable adoption.
- Evidence: [docs/guide/advisor.md](https://github.com/jackmaxwil/yi/blob/72a3841cf9541fc49987bf0676dca776c88ac523/docs/guide/advisor.md#L17-L44), [crates/runtime/src/advisor/mod.rs](https://github.com/jackmaxwil/yi/blob/72a3841cf9541fc49987bf0676dca776c88ac523/crates/runtime/src/advisor/mod.rs#L425-L458), [crates/runtime/src/wiring.rs](https://github.com/jackmaxwil/yi/blob/72a3841cf9541fc49987bf0676dca776c88ac523/crates/runtime/src/wiring.rs#L809-L831)
- Basis: structural
- Confidence: medium
- Caveats: General session memory is distinct from this evidenced adoption path.

- External distinction: Project-level scope limits and conventions supplied outside the acting model turn.
- Future / prospective distinction: A finding is selected for later sessions across the repository.
- Adaptation option generated: Convert an advisor finding into a standing rule for its target.
- Path back into current capability / S3: The loaded rule is attached to work in subsequent sessions.

## S5 — Policy and identity

- State: —
- Function: No supplied ultimate-purpose adjudication at the session-family recursion.
- Disturbance / variety regulated: Changes to the family's identity or ultimate mission.
- Decisive decision or feedback right: No native issue-to-authority loop for ultimate policy was evidenced.
- Decision owner: No first-party owner established for this function.
- Supporting / enforcement mechanisms: Role configuration, tool permissions and owner plan confirmation cover narrower decisions.
- Closure path: No demonstrated return for an ultimate policy decision.
- Boundary reachability: The supported surfaces cover current work, permissions and rule adoption.
- Why this is / is not agent-owned: Model decisions operate within the given project identity.
- Evidence: [README.md](https://github.com/jackmaxwil/yi/blob/72a3841cf9541fc49987bf0676dca776c88ac523/README.md#L24-L44), [docs/guide/how-yi-works.md](https://github.com/jackmaxwil/yi/blob/72a3841cf9541fc49987bf0676dca776c88ac523/docs/guide/how-yi-works.md#L26-L69), [docs/guide/advisor.md](https://github.com/jackmaxwil/yi/blob/72a3841cf9541fc49987bf0676dca776c88ac523/docs/guide/advisor.md#L17-L44), [crates/runtime/src/plan/authority.rs](https://github.com/jackmaxwil/yi/blob/72a3841cf9541fc49987bf0676dca776c88ac523/crates/runtime/src/plan/authority.rs#L94-L165)
- Basis: structural
- Confidence: medium
- Caveats: The conclusion is scoped to the session family and supplied distribution.

### Absence scope

- Surfaces inspected: Runtime role selection, plan confirmation, project rules, advisor promotion, terminal and programmatic modes.
- Plausible first-party paths checked: Checked plan authority and durable rules for a path that refers a foundational purpose/policy conflict to a legitimate owner and binds the returned resolution.
- Why no material first-party path remains: The named paths govern particular plan commitments and tool-level rules. Project membership and ultimate purpose come from the deployment and its operator.

## Recursion

The family contains a root session, isolated workers, optional supervisory children and an advisory model. Repository maintainer governance is outside the deployment recursion.

## Variety and escalation

Worktree isolation attenuates concurrent interference. Contract failures first return to the plan owner and can invoke a distinct operator-confirmation path after bounded refusal.

## Evidence gaps

Evidence is static and pinned. No provider, external plugin or live run was used.
