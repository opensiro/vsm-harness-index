---
harness_id: ibexx
project_name: Ibexx
repository: https://github.com/aykk/ibexx
review_ref: edad880c6ae4277813f9f3228ed834381fc3f868
reviewed_at: 2026-12-12
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: A
autonomy_s3: P
autonomy_s3_star: A
autonomy_s4: —
autonomy_s5: —
---
# Ibexx

## Review boundary

- System in focus: One Ibexx project session, including editing helpers, optional goal/review control and the native desktop operator surface.
- Purpose and identity: Perform and check coding tasks or bounded code improvement experiments in a selected project.
- Relevant environment: The project workspace, operator goal and checks, model endpoints, language servers and optional external tools.
- Standard-distribution boundary: Shipped CLI and desktop front end over the same Rust turn, helper and goal mechanisms.
- Credited operating / distribution surfaces: Agent turn loop, isolated writable delegates, project snapshots/conflict checks, Basecamp and steering, and native fresh review.
- Adjacent first-party surfaces excluded from ownership: Development benchmarks, release publication and code changed as the customer's task output.
- First-party operating / deployment modes considered: Local interactive coding, multi-helper turn, checked CLI/desktop work and scored or judged climb.
- Recursion level: A coding effort in one project session, including its operational helpers. The user's wider organization is outside.
- Reviewed revision: edad880c6ae4277813f9f3228ed834381fc3f868
- Observation date: 2026-12-12
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The Rust Agent executes model and tool steps. In parallel delegation, helpers are separate agents editing snapshot copies. The turn loop reassembles results, and the optional GoalLoop can run an independent read-only review. Desktop Basecamp receives status from runtime events and can return operator notes. [src/agent.rs:1197-1289](https://github.com/aykk/ibexx/blob/edad880c6ae4277813f9f3228ed834381fc3f868/src/agent.rs#L1197-L1289) [src/delegate.rs:243-278](https://github.com/aykk/ibexx/blob/edad880c6ae4277813f9f3228ed834381fc3f868/src/delegate.rs#L243-L278) [src/delegate.rs:478-532](https://github.com/aykk/ibexx/blob/edad880c6ae4277813f9f3228ed834381fc3f868/src/delegate.rs#L478-L532) [src/goal.rs:479-520](https://github.com/aykk/ibexx/blob/edad880c6ae4277813f9f3228ed834381fc3f868/src/goal.rs#L479-L520) [app/src-tauri/src/work.rs:137-148](https://github.com/aykk/ibexx/blob/edad880c6ae4277813f9f3228ed834381fc3f868/app/src-tauri/src/work.rs#L137-L148) [app/src-tauri/src/talk.rs:228-263](https://github.com/aykk/ibexx/blob/edad880c6ae4277813f9f3228ed834381fc3f868/app/src-tauri/src/talk.rs#L228-L263)

## Operational model

The main model pursues the requested repository outcome. Writable helpers can each own a scoped change. The desktop user decides interventions within the project effort. If review is enabled, a separate reader decides whether the work meets the task.

## S1 — Operations

- State: A
- Function: Implement repository changes and investigate project tasks through model-selected actions.
- Disturbance / variety regulated: Changing requirements, code, diagnostics and tool observations.
- Decisive decision or feedback right: Choose workspace tools, interpretation and finish decision for ordinary work.
- Decision owner: The configured model in the main Agent or a scoped writable helper.
- Supporting / enforcement mechanisms: Loaded tool registry, saved sessions, policy, budget and stop conditions.
- Closure path: Model tool calls return actual results into the agent context. Main and helper turns produce workspace outputs and terminal receipts.
- Why this is / is not agent-owned: Agents select the ordinary operation and continue from returned results without a human designing each step.
- Boundary reachability: Native CLI and desktop build an Agent with the first-party tool registry. Delegation creates a separate Agent in the same supported tool path.
- Evidence: [src/agent.rs:1197-1289](https://github.com/aykk/ibexx/blob/edad880c6ae4277813f9f3228ed834381fc3f868/src/agent.rs#L1197-L1289) [src/agent.rs:1485-1494](https://github.com/aykk/ibexx/blob/edad880c6ae4277813f9f3228ed834381fc3f868/src/agent.rs#L1485-L1494) [src/delegate.rs:478-532](https://github.com/aykk/ibexx/blob/edad880c6ae4277813f9f3228ed834381fc3f868/src/delegate.rs#L478-L532) [app/src-tauri/src/work.rs:430-471](https://github.com/aykk/ibexx/blob/edad880c6ae4277813f9f3228ed834381fc3f868/app/src-tauri/src/work.rs#L430-L471)
- Basis: structural
- Confidence: high
- Caveats: Configured tools and effects can require operator approval. No live model was invoked.

## S2 — Coordination

- State: A
- Function: Keep concurrent scoped edits from interfering when helpers write back into the shared workspace.
- Disturbance / variety regulated: Two helpers can edit from the same preimage and propose incompatible writes to one path.
- Decisive decision or feedback right: Choose separately scoped work and adapt the subsequent edit or assignment when integration reports overlap.
- Decision owner: The invoking model controls work partition and follow-up. The supplied merge path enforces the returned conflict boundary.
- Supporting / enforcement mechanisms: Isolated snapshot copies, serialized merge-back, per-path preimage comparison, and structured textual feedback in tool results.
- Closure path: Helpers run independently. Only changes whose live preimages still match are written; collisions are held and named. The invoking agent receives that outcome in its tool context and can revise the next operation.
- Why this is / is not agent-owned: The main agent can both send parallel scopes and act on collision feedback. The filesystem mutex alone would not support the ownership claim.
- Distinct S1 units: Separate writable Agent instances each carry an assigned repository change in their own context and copy.
- Inter-S1 disturbance: Parallel helpers can finish different edits against one original version of the same workspace file.
- Attenuating coordination relation: Take per-helper snapshots, gate merge-back against the current preimage, preserve newer workspace changes and return blocked paths to the invoking model.
- Feedback into subsequent S1 behaviour: The invoking agent consumes applied/held/declined summaries as tool results when choosing its subsequent coding and delegation actions.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The native merge relation prevents incompatible shared-file updates and returns the specific overlap, rather than only forwarding messages.
- Boundary reachability: The native runtime registers writable delegation and executes same-turn delegate calls in parallel copies when permitted by the project policy.
- Evidence: [src/main.rs:1069-1080](https://github.com/aykk/ibexx/blob/edad880c6ae4277813f9f3228ed834381fc3f868/src/main.rs#L1069-L1080) [src/delegate.rs:146-214](https://github.com/aykk/ibexx/blob/edad880c6ae4277813f9f3228ed834381fc3f868/src/delegate.rs#L146-L214) [src/delegate.rs:217-278](https://github.com/aykk/ibexx/blob/edad880c6ae4277813f9f3228ed834381fc3f868/src/delegate.rs#L217-L278) [src/delegate.rs:311-367](https://github.com/aykk/ibexx/blob/edad880c6ae4277813f9f3228ed834381fc3f868/src/delegate.rs#L311-L367) [src/agent.rs:1258-1278](https://github.com/aykk/ibexx/blob/edad880c6ae4277813f9f3228ed834381fc3f868/src/agent.rs#L1258-L1278) [src/agent.rs:1604-1645](https://github.com/aykk/ibexx/blob/edad880c6ae4277813f9f3228ed834381fc3f868/src/agent.rs#L1604-L1645)
- Basis: structural
- Confidence: high
- Caveats: The per-file merge rule does not establish semantic compatibility between unrelated files. Individual write gates can still involve the operator.

## S3 — Inside-and-now control

- State: P
- Function: Supervise and adjust the current coding effort across its plan, active tools, helpers and allowance.
- Disturbance / variety regulated: A session can be off-plan, spend resources unexpectedly or continue on an obsolete goal.
- Decisive decision or feedback right: Choose whether to redirect the current work or stop the running commitment.
- Decision owner: The local user of the desktop project session.
- Supporting / enforcement mechanisms: Basecamp runtime plan/status, event stream, persisted notes and stop signal.
- Closure path: The user evaluates the current session, sends a steering note or stops the effort. The next tool/model cycle reads the note or yields to the stop signal.
- Why this is / is not agent-owned: UI summaries and stop flags implement the operator's decision instead of taking it.
- Whole-system current view: At the project-session boundary Basecamp compares the active plan to observed tool completion and shows current usage, changes and runtime events.
- Current-control decision scope: Redirect the running scope or terminate work in the tab, including helpers bound to the session signal.
- Boundary reachability: The desktop runtime uses the log/status tracker and sends operator notes to the actual in-flight agent inbox.
- Evidence: [README.md:28-37](https://github.com/aykk/ibexx/blob/edad880c6ae4277813f9f3228ed834381fc3f868/README.md#L28-L37) [app/src-tauri/src/work.rs:137-148](https://github.com/aykk/ibexx/blob/edad880c6ae4277813f9f3228ed834381fc3f868/app/src-tauri/src/work.rs#L137-L148) [app/src-tauri/src/talk.rs:228-263](https://github.com/aykk/ibexx/blob/edad880c6ae4277813f9f3228ed834381fc3f868/app/src-tauri/src/talk.rs#L228-L263) [src/agent.rs:1068-1085](https://github.com/aykk/ibexx/blob/edad880c6ae4277813f9f3228ed834381fc3f868/src/agent.rs#L1068-L1085) [src/agent.rs:1280-1297](https://github.com/aykk/ibexx/blob/edad880c6ae4277813f9f3228ed834381fc3f868/src/agent.rs#L1280-L1297) [src/delegate.rs:494-501](https://github.com/aykk/ibexx/blob/edad880c6ae4277813f9f3228ed834381fc3f868/src/delegate.rs#L494-L501)
- Basis: structural
- Confidence: high
- Caveats: Only the operator-owned project-session mode is credited. Automatic fixed budget, stop and model fallback rules do not supply separate autonomous current control.

## S3* — Complementary audit

- State: A
- Function: Independently verify whether the implementation meets the declared task.
- Disturbance / variety regulated: The coding model may report success although the implementation remains incomplete after checks.
- Decisive decision or feedback right: Return PASS or corrective FAIL after direct inspection of the changed workspace.
- Decision owner: A separate read-only reviewer agent in the native checked/review mode.
- Supporting / enforcement mechanisms: Fresh conversation and event log, workspace tools, diff, optional normal checks and parser/loop integration.
- Closure path: After ordinary completion and checks, a separate reviewer reads task and actual changes. A FAIL becomes a repair instruction to the coding agent. A PASS terminates the work successfully.
- Why this is / is not agent-owned: The reviewer model supplies the substantive judgment. Runtime merely processes its verdict and turns it into control feedback.
- Claim being audited: The working agent's completion of the given repository task.
- Ordinary reporting path: Coding-agent outcome on its own turn, plus normal check commands.
- Complementary access path: Read-only workspace tools and independent diff reconstruction from the project snapshot.
- Independence boundary: The reviewer starts a new conversation and separate event log. It receives the task and changes and can inspect files. A separate provider or model family is not required by the implementation.
- Who acts on findings: The goal loop closes a PASS or returns the reviewer findings to another coding round. An interrupted or absent verdict does not count as PASS.
- Boundary reachability: The native CLI checked run and desktop checked-work option wire the fresh reviewer into GoalLoop.
- Evidence: [src/main.rs:2346-2399](https://github.com/aykk/ibexx/blob/edad880c6ae4277813f9f3228ed834381fc3f868/src/main.rs#L2346-L2399) [app/src-tauri/src/work.rs:480-526](https://github.com/aykk/ibexx/blob/edad880c6ae4277813f9f3228ed834381fc3f868/app/src-tauri/src/work.rs#L480-L526) [src/goal.rs:345-410](https://github.com/aykk/ibexx/blob/edad880c6ae4277813f9f3228ed834381fc3f868/src/goal.rs#L345-L410) [src/goal.rs:410-420](https://github.com/aykk/ibexx/blob/edad880c6ae4277813f9f3228ed834381fc3f868/src/goal.rs#L410-L420) [src/goal.rs:479-551](https://github.com/aykk/ibexx/blob/edad880c6ae4277813f9f3228ed834381fc3f868/src/goal.rs#L479-L551) [src/goal.rs:569-598](https://github.com/aykk/ibexx/blob/edad880c6ae4277813f9f3228ed834381fc3f868/src/goal.rs#L569-L598)
- Basis: structural
- Confidence: high
- Caveats: This is a supported mode claim. It does not assert an independent review was executed for this Index artifact.

## S4 — Outside-and-then intelligence

- State: —
- Function: Use prospective information to change the harness's future operational capability.
- Disturbance / variety regulated: Continued task failures or changing provider/tool properties may require a new operating capability.
- Decisive decision or feedback right: Assess external alternatives and authorize the capability change back into the harness.
- Decision owner: No function-specific owner established at the assessed boundary.
- Supporting / enforcement mechanisms: Score/holdout and pair review for code climb, configured fallback, memory and a binary update path.
- Closure path: Climb selects a later version of the project artifact. The predefined fallback can change the model used for the current task. The release update replaces the binary from its release feed.
- Why this is / is not agent-owned: The model and reviewer select task-output changes. This does not establish a separate mechanism adapting the harness's own operating arrangement.
- Evidence: [src/climb.rs:1290-1373](https://github.com/aykk/ibexx/blob/edad880c6ae4277813f9f3228ed834381fc3f868/src/climb.rs#L1290-L1373) [src/goal.rs:410-420](https://github.com/aykk/ibexx/blob/edad880c6ae4277813f9f3228ed834381fc3f868/src/goal.rs#L410-L420) [src/settings.rs:210-239](https://github.com/aykk/ibexx/blob/edad880c6ae4277813f9f3228ed834381fc3f868/src/settings.rs#L210-L239) [src/update.rs:149-194](https://github.com/aykk/ibexx/blob/edad880c6ae4277813f9f3228ed834381fc3f868/src/update.rs#L149-L194)
- Basis: structural
- Confidence: high
- Caveats: Product artifact optimization is substantive S1 task work at this system boundary.

### Absence scope

- Surfaces inspected: Goal loop and fallback, scored and judged climb, settings/memory and binary update.
- Plausible first-party paths checked: Prospective variant choice, changing model coverage and release-based adaptation.
- Why no material first-party path remains: Variant evidence changes the task artifact. Fallback follows a preconfigured recovery condition and binary update follows published releases. No shipped loop judges and returns prospective harness capability changes.

## S5 — Policy and identity

- State: —
- Function: Resolve ultimate-purpose or governing authority questions for the operating project session.
- Disturbance / variety regulated: User intent, standing project rules and tool proposals may conflict.
- Decisive decision or feedback right: Decide an ultimate-policy or identity issue and return an authoritative ruling into operations.
- Decision owner: No first-party identity-level decision function established.
- Supporting / enforcement mechanisms: Project instructions, scoped persisted permissions, approval prompts and settings.
- Closure path: Operator responses can permit an individual tool or persist a recognized project grant under predefined limits.
- Why this is / is not agent-owned: The operator configures tool permissions and directs task goals. The runtime applies those choices inside a fixed authority model.
- Evidence: [src/standing.rs:118-169](https://github.com/aykk/ibexx/blob/edad880c6ae4277813f9f3228ed834381fc3f868/src/standing.rs#L118-L169) [src/effects.rs:141-192](https://github.com/aykk/ibexx/blob/edad880c6ae4277813f9f3228ed834381fc3f868/src/effects.rs#L141-L192) [src/allowed.rs:511-538](https://github.com/aykk/ibexx/blob/edad880c6ae4277813f9f3228ed834381fc3f868/src/allowed.rs#L511-L538) [app/src-tauri/src/work.rs:611-637](https://github.com/aykk/ibexx/blob/edad880c6ae4277813f9f3228ed834381fc3f868/app/src-tauri/src/work.rs#L611-L637)
- Basis: structural
- Confidence: high
- Caveats: Persistent project grants are real runtime policy configuration, but this boundary does not evidence an identity or ultimate-policy loop.

### Absence scope

- Surfaces inspected: Standing rules and project settings, tool effect permissions and persisted approval paths.
- Plausible first-party paths checked: Conflicting scope/authority, standing permission revision and return into later tasks.
- Why no material first-party path remains: Rules and persisted grants change specific tools under the existing permission semantics. No first-party process resolves the project's identity or ultimate-policy issue.

## Distributed OSS parent arrangement

The local operator owns the project effort and session interventions. Source maintainers and external endpoints are outside this governing recursion.

## Self-hosted and non-human modes

Local CLI/headless work can run with preconfigured permissions. The desktop mode adds a live parent control loop; the fresh reviewer can be enabled in either supported checked-work surface.

## Recursion

A session hosts a main coding unit and optional separate editing helpers or reviewer. The role and feedback of an editing helper differ from those of the audit reader.

## Variety and escalation

Model/provider choices, tool observations and workers extend operational variety. A failed gate returns relevant findings. The operator can steer and stop, and repeated failed checks can select a configured fallback.

## Evidence gaps

Static source review at the exact pin. No live model, sandbox, performance trial or independent auditor was run for this assessment.
