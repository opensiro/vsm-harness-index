---
harness_id: mash
project_name: mash
repository: https://github.com/diffen/mash-harness
review_ref: 9ff8e4a77cdacd983fa73990f1dcf824536ce869
reviewed_at: 2026-12-02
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

# mash

## Review boundary

- System in focus: One mash-managed paired workspace task.
- Purpose and identity: Deliver requested workspace changes with peer review.
- Relevant environment: User, workspace, external coding-agent providers and models.
- Standard-distribution boundary: Installed Python CLI and paired agent runtime, prompts, logs and operator controls; provider internals are external.
- Credited operating / distribution surfaces: Paired CLI, role replacement, model discovery and persistent defaults.
- Adjacent first-party surfaces excluded from ownership: Test provider, development scripts, repository maintainer governance.
- First-party operating / deployment modes considered: Paired task, transition from single-agent chat to paired review, user-controlled role selection.
- Recursion level: One workspace task.
- Reviewed revision: 9ff8e4a77cdacd983fa73990f1dcf824536ce869
- Observation date: 2026-12-02
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The CLI creates a conversation with two provider roles, starts separate sessions and drives a turn loop. Canonical logs and state are stored outside the workspace while assigned files exchange accepted reports. The engine validates role output and switches to the next role; reviewer verdict determines whether work returns or ends. [mash/cli.py L319-L383](https://github.com/diffen/mash-harness/blob/9ff8e4a77cdacd983fa73990f1dcf824536ce869/mash/cli.py#L319-L383); [mash/engine.py L455-L578](https://github.com/diffen/mash-harness/blob/9ff8e4a77cdacd983fa73990f1dcf824536ce869/mash/engine.py#L455-L578); [mash/state.py L429-L537](https://github.com/diffen/mash-harness/blob/9ff8e4a77cdacd983fa73990f1dcf824536ce869/mash/state.py#L429-L537).

## Operational model

Implementation and review are distinct peer work contributions. Implementer owns edits; reviewer owns findings; human owns unresolved disputes and continuation. Review has complementary evidence beyond log exchange. No role is an autonomous whole-task resource allocator.

## S1 — Operations

- State: A
- Function: Implement requested workspace changes.
- Disturbance / variety regulated: Variable requirements and failures.
- Decisive decision or feedback right: Choose edits and checks.
- Decision owner: Implementer agent.
- Supporting / enforcement mechanisms: Provider host, role prompt and workspace.
- Closure path: Agent edits/tests, submits log; engine accepts and dispatches reviewer.
- Boundary reachability: Installed paired CLI starts implementer.
- Why this is / is not agent-owned: Agent chooses actual work.
- Evidence: [mash/cli.py L319-L335](https://github.com/diffen/mash-harness/blob/9ff8e4a77cdacd983fa73990f1dcf824536ce869/mash/cli.py#L319-L335); [mash/templates/prompts.txt L45-L78](https://github.com/diffen/mash-harness/blob/9ff8e4a77cdacd983fa73990f1dcf824536ce869/mash/templates/prompts.txt#L45-L78); [mash/engine.py L455-L578](https://github.com/diffen/mash-harness/blob/9ff8e4a77cdacd983fa73990f1dcf824536ce869/mash/engine.py#L455-L578).
- Basis: structural
- Confidence: High
- Caveats: External provider supplies inference.

## S2 — Coordination

- State: A
- Function: Resolve conflicting judgments between implementation and review.
- Disturbance / variety regulated: Disputed blockers and repeated rework.
- Decisive decision or feedback right: Accept, contest or revise finding.
- Decision owner: Implementer and reviewer agents as peers.
- Supporting / enforcement mechanisms: Role turns, finding IDs, logs and question relay.
- Closure path: Implementer fixes or gives reasons; reviewer reevaluates or escalates.
- Boundary reachability: Paired loop injects role protocol and routes logs.
- Why this is / is not agent-owned: Both agents exercise discretion over disagreement, not merely turn order.
- Evidence: [mash/templates/prompts.txt L1-L23](https://github.com/diffen/mash-harness/blob/9ff8e4a77cdacd983fa73990f1dcf824536ce869/mash/templates/prompts.txt#L1-L23); [mash/templates/prompts.txt L45-L117](https://github.com/diffen/mash-harness/blob/9ff8e4a77cdacd983fa73990f1dcf824536ce869/mash/templates/prompts.txt#L45-L117); [mash/templates/turn-prompts.txt L84-L128](https://github.com/diffen/mash-harness/blob/9ff8e4a77cdacd983fa73990f1dcf824536ce869/mash/templates/turn-prompts.txt#L84-L128).
- Basis: structural
- Confidence: Medium
- Caveats: Parent decides disputes peers cannot settle.
- Distinct S1 units: Implementer and peer reviewer, with distinct outputs and sessions.
- Inter-S1 disturbance: Incompatible blocker judgments and repeated disputed findings prevent coherent delivery.
- Attenuating coordination relation: Peer reason exchange, stable IDs, repair or disagreement and escalation.
- Feedback into subsequent S1 behaviour: Accepted reviews and replies alter subsequent edits or reviewer judgments.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: Protocol explicitly resolves conflicting work judgments, not just ordering role turns.

## S3 — Current control

- State: P
- Function: Control current paired task commitment.
- Disturbance / variety regulated: Unresolved blockers at review limit.
- Decisive decision or feedback right: Authorize extra rounds, accept unresolved result, abort or replace role.
- Decision owner: Human operator.
- Supporting / enforcement mechanisms: Review limit, task state and UI.
- Closure path: Limit pauses work; operator changes cap or terminal status.
- Boundary reachability: Engine invokes resolution on actual limit.
- Why this is / is not agent-owned: No agent has whole-task budget or override authority.
- Evidence: [mash/engine.py L340-L355](https://github.com/diffen/mash-harness/blob/9ff8e4a77cdacd983fa73990f1dcf824536ce869/mash/engine.py#L340-L355); [mash/state.py L487-L537](https://github.com/diffen/mash-harness/blob/9ff8e4a77cdacd983fa73990f1dcf824536ce869/mash/state.py#L487-L537); [mash/state.py L782-L795](https://github.com/diffen/mash-harness/blob/9ff8e4a77cdacd983fa73990f1dcf824536ce869/mash/state.py#L782-L795); [mash/cli.py L283-L310](https://github.com/diffen/mash-harness/blob/9ff8e4a77cdacd983fa73990f1dcf824536ce869/mash/cli.py#L283-L310).
- Basis: structural
- Confidence: High
- Caveats: Reviewer verdict is quality input, not general resource discretion.
- Whole-system current view: Conversation state includes both roles and completion/blocker status.
- Current-control decision scope: Continue, expand review commitment, terminate or replace provider role.

## S3* — Complementary audit

- State: A
- Function: Challenge implementer report through direct inspection.
- Disturbance / variety regulated: False completion and missed defects.
- Decisive decision or feedback right: Judge whether observed defect blocks delivery.
- Decision owner: Separate reviewer agent.
- Supporting / enforcement mechanisms: Separate context, workspace access, reviewer prompt, validated blocker verdict.
- Closure path: Findings return to implementer; no-blocker review completes task.
- Boundary reachability: Paired mode invokes reviewer after implementer log.
- Why this is / is not agent-owned: Reviewer forms judgments from primary artifacts rather than repeating report.
- Evidence: [mash/templates/prompts.txt L25-L43](https://github.com/diffen/mash-harness/blob/9ff8e4a77cdacd983fa73990f1dcf824536ce869/mash/templates/prompts.txt#L25-L43); [mash/templates/prompts.txt L80-L126](https://github.com/diffen/mash-harness/blob/9ff8e4a77cdacd983fa73990f1dcf824536ce869/mash/templates/prompts.txt#L80-L126); [mash/state.py L429-L537](https://github.com/diffen/mash-harness/blob/9ff8e4a77cdacd983fa73990f1dcf824536ce869/mash/state.py#L429-L537).
- Basis: structural
- Confidence: High
- Caveats: Reviewer may temporarily edit for tests and must undo; same vendor possible.
- Claim being audited: Implementer completion and correctness claims.
- Ordinary reporting path: Accepted implementation log.
- Complementary access path: Reviewer reads changed workspace and may execute checks.
- Independence boundary: Separate agent session and role; reviewer cannot retain implementation edits.
- Who acts on findings: Implementer addresses blockers; engine returns work or completes based on reviewer verdict.

## S4 — Adaptation

- State: P
- Function: Adjust reusable role capabilities to external model availability.
- Disturbance / variety regulated: Changing provider model and effort choices.
- Decisive decision or feedback right: Choose and retain role model/provider/effort assignments.
- Decision owner: Human operator.
- Supporting / enforcement mechanisms: Live discovery, role selection and save-defaults path.
- Closure path: Selection applies to new tasks and can be saved for future runs.
- Boundary reachability: Supported CLI role configuration.
- Why this is / is not agent-owned: Discovery is mechanical; operator owns prospective capability selection.
- Evidence: [mash/cli.py L220-L310](https://github.com/diffen/mash-harness/blob/9ff8e4a77cdacd983fa73990f1dcf824536ce869/mash/cli.py#L220-L310); [mash/config.py L30-L65](https://github.com/diffen/mash-harness/blob/9ff8e4a77cdacd983fa73990f1dcf824536ce869/mash/config.py#L30-L65); [mash/config.py L87-L100](https://github.com/diffen/mash-harness/blob/9ff8e4a77cdacd983fa73990f1dcf824536ce869/mash/config.py#L87-L100).
- Basis: structural
- Confidence: Medium
- Caveats: Only model capability adaptation credited; no autonomous strategic research.
- External distinction: Provider-reported model and reasoning-effort options.
- Future / prospective distinction: Saved role choices affect later tasks and runs.
- Adaptation option generated: Alternative provider/model/effort assignments.
- Path back into current capability / S3: Apply roles, stop replaced host, start new provider session and save defaults.

## S5 — Policy and identity

- State: —
- Function: No material identity/policy decision loop established.
- Disturbance / variety regulated: Task disputes and permissions handled locally.
- Decisive decision or feedback right: No distinct identity-level right observed.
- Decision owner: Not established.
- Supporting / enforcement mechanisms: Fixed peer authority protocol and permission relay.
- Closure path: No evidenced identity-policy return path.
- Boundary reachability: Not applicable.
- Why this is / is not agent-owned: Local permission and task adjudication do not establish S5.
- Evidence: [mash/templates/prompts.txt L1-L23](https://github.com/diffen/mash-harness/blob/9ff8e4a77cdacd983fa73990f1dcf824536ce869/mash/templates/prompts.txt#L1-L23); [mash/config.py L30-L65](https://github.com/diffen/mash-harness/blob/9ff8e4a77cdacd983fa73990f1dcf824536ce869/mash/config.py#L30-L65); [mash/engine.py L216-L287](https://github.com/diffen/mash-harness/blob/9ff8e4a77cdacd983fa73990f1dcf824536ce869/mash/engine.py#L216-L287).
- Basis: structural
- Confidence: Medium
- Caveats: Bounded to workspace task, not repository governance.

### Absence scope

- Surfaces inspected: Role protocol, permission relay, CLI commands and configuration.
- Plausible first-party paths checked: Dispute adjudication, role selection, task reopening and permissions.
- Why no material first-party path remains: These change local task work or operational configuration; no distinct identity-level issue, policy judgment and returned governing change is established.

## Recursion

Separate provider sessions and role division do not establish nested viable systems.

## Variety and escalation

Review-loop corrections handle ordinary defects; unresolved peer disputes and review-limit exhaustion return to the human. Provider failure interrupts the turn rather than accepting completion.

## Evidence gaps

Pinned source inspection only. No live model/provider run, upstream test execution or independent semantic audit was performed. No ownership inferred from external provider internals.
