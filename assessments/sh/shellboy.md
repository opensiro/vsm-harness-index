---
harness_id: shellboy
project_name: Shellboy
repository: https://github.com/tya5/shellboy
review_ref: 19d498ef9029e9a1b938a34fd8cd5fcef5aad668
reviewed_at: 2026-12-06
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: A
autonomy_s3: A(P)
autonomy_s3_star: C
autonomy_s4: P
autonomy_s5: —
---

# Shellboy

## Review boundary

- System in focus: One Shellboy Core data directory and a root Thread family with its native CLI/TUI operator.
- Purpose and identity: Run and resume shell-backed project work, with durable delegation and exact intervention.
- Relevant environment: Project working directories, separate dependent tasks, human input, shell executions and model connections.
- Standard-distribution boundary: Rust Core, native CLI/TUI, SQLite-backed Thread/Run/Turn objects and operating tools.
- Credited operating / distribution surfaces: Shell tool loop, durable ask/reply, held-delivery observation, run controls, Thread watch and Docs/instruction layers.
- Adjacent first-party surfaces excluded from ownership: Contributor CI, provider internals, external studio/services, and instructions supplied by an individual project.
- First-party operating / deployment modes considered: Interactive and headless root/child execution, CLI model management, and TUI supervision.
- Recursion level: A root Thread family within one local Core, with child Threads as subordinate operating units.
- Reviewed revision: 19d498ef9029e9a1b938a34fd8cd5fcef5aad668
- Observation date: 2026-12-06
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The Core persists provenance across Threads, Runs and Turns. The model executes a native shell tool and can invoke the same Core CLI for bounded delegation and readback. The TUI exposes active and settled descendant state. [README.md](https://github.com/tya5/shellboy/blob/19d498ef9029e9a1b938a34fd8cd5fcef5aad668/README.md#L5-L21), [docs/guides/agent-guide.md](https://github.com/tya5/shellboy/blob/19d498ef9029e9a1b938a34fd8cd5fcef5aad668/docs/guides/agent-guide.md#L127-L170), [docs/guides/user-guide.md](https://github.com/tya5/shellboy/blob/19d498ef9029e9a1b938a34fd8cd5fcef5aad668/docs/guides/user-guide.md#L291-L325), [src/control/driver.rs](https://github.com/tya5/shellboy/blob/19d498ef9029e9a1b938a34fd8cd5fcef5aad668/src/control/driver.rs#L298-L335)

## Operational model

Each child Thread handles a distinct brief in its own conversation. An accepted Ask creates a specific reply duty, with independent identifiers for delivery and subsequent response. Control operations change live work only for the addressed targets. [docs/guides/delegation.md](https://github.com/tya5/shellboy/blob/19d498ef9029e9a1b938a34fd8cd5fcef5aad668/docs/guides/delegation.md#L16-L53), [docs/guides/delegation.md](https://github.com/tya5/shellboy/blob/19d498ef9029e9a1b938a34fd8cd5fcef5aad668/docs/guides/delegation.md#L57-L81), [docs/guides/delegation.md](https://github.com/tya5/shellboy/blob/19d498ef9029e9a1b938a34fd8cd5fcef5aad668/docs/guides/delegation.md#L119-L136)

## S1 — Operations

- State: A
- Function: Investigate, edit or run project-local tasks in a root or child Thread.
- Disturbance / variety regulated: Project changes, shell outcomes and new inputs during the task.
- Decisive decision or feedback right: Select the next shell-backed action or final result.
- Decision owner: The configured model running the Thread.
- Supporting / enforcement mechanisms: Core tool dispatch, persistent Run/Turn execution, shell child management and saved provenance.
- Closure path: Tool output and delivered messages become inputs to subsequent model requests in the Thread.
- Boundary reachability: The native executable gives root and child models the same shell and durable request path.
- Why this is / is not agent-owned: The model chooses the action. The runtime records and executes its selected call.
- Evidence: [README.md](https://github.com/tya5/shellboy/blob/19d498ef9029e9a1b938a34fd8cd5fcef5aad668/README.md#L5-L21), [docs/guides/agent-guide.md](https://github.com/tya5/shellboy/blob/19d498ef9029e9a1b938a34fd8cd5fcef5aad668/docs/guides/agent-guide.md#L127-L170), [src/control/driver.rs](https://github.com/tya5/shellboy/blob/19d498ef9029e9a1b938a34fd8cd5fcef5aad668/src/control/driver.rs#L298-L335)
- Basis: structural
- Confidence: medium
- Caveats: Source evidence establishes control flow with ordinary configured models.

## S2 — Coordination

- State: A
- Function: Coordinate a leader's changed instructions with a worker still occupied by foreground work.
- Disturbance / variety regulated: A new instruction cannot reach the worker while its active foreground command holds the message.
- Decisive decision or feedback right: Decide whether the exact held worker execution should be backgrounded so the revised instruction can take effect.
- Decision owner: The model acting as the requesting or coordinating Thread in the documented cross-Thread workflow.
- Supporting / enforcement mechanisms: Per-message receipt, recorded hold reason, targeted shell foreground control and delivery observation.
- Closure path: The background request releases that foreground boundary. The receiver sees the newly admitted message and can continue or stop the exact command based on the instruction and readback.
- Boundary reachability: The shipped CLI is callable by model shells and documents the observer/intervention workflow across Threads.
- Why this is / is not agent-owned: The leader model interprets the hold and chooses intervention against a particular execution. The runtime enforces the target identity.
- Evidence: [docs/guides/delegation.md](https://github.com/tya5/shellboy/blob/19d498ef9029e9a1b938a34fd8cd5fcef5aad668/docs/guides/delegation.md#L40-L53), [docs/guides/agent-guide.md](https://github.com/tya5/shellboy/blob/19d498ef9029e9a1b938a34fd8cd5fcef5aad668/docs/guides/agent-guide.md#L943-L989), [src/control/foreground.rs](https://github.com/tya5/shellboy/blob/19d498ef9029e9a1b938a34fd8cd5fcef5aad668/src/control/foreground.rs#L14-L58)
- Basis: structural
- Confidence: medium
- Caveats: The coordination witness concerns control-message interference with foreground work. Separate agents can still contend for project files.

- Distinct S1 units: A coordinating model Thread and a distinct operating Thread with its own shell execution.
- Inter-S1 disturbance: The worker's foreground execution delays application of the leader's revised assignment.
- Attenuating coordination relation: Read the exact hold, selectively release that foreground boundary and verify message application.
- Feedback into subsequent S1 behaviour: The worker receives the revised instruction and decides what to do with the still-owned shell.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The intervention depends on an observable cross-unit blockage and changes how the receiving unit handles its current work.

## S3 — Inside-and-now control

- State: A(P)
- Function: Control current task commitments across active and stalled work within a Thread family.
- Disturbance / variety regulated: Child work may fail, become obsolete, or wait indefinitely despite open commitments.
- Decisive decision or feedback right: Select whether to retry, stop, or redirect work after reviewing actual Run and reply state.
- Decision owner: The leader model acts on child work in the agent mode. The local operator acts through the descendant Watch and native controls in the human mode.
- Supporting / enforcement mechanisms: Thread/Run views, typed recovery state, stop/retry transitions and retained request identities.
- Closure path: Retry reprepares interrupted work. Stop ends the exact Run and handles owned work and outstanding message outcomes.
- Boundary reachability: The model-visible CLI exposes current Thread/Run state and exact interventions. Interactive users get descendant state and explicit confirmation controls.
- Why this is / is not agent-owned: The leader or human chooses the current disposition. The Core performs the corresponding persisted transition.
- Evidence: [docs/guides/delegation.md](https://github.com/tya5/shellboy/blob/19d498ef9029e9a1b938a34fd8cd5fcef5aad668/docs/guides/delegation.md#L119-L165), [docs/guides/delegation.md](https://github.com/tya5/shellboy/blob/19d498ef9029e9a1b938a34fd8cd5fcef5aad668/docs/guides/delegation.md#L174-L191), [docs/guides/user-guide.md](https://github.com/tya5/shellboy/blob/19d498ef9029e9a1b938a34fd8cd5fcef5aad668/docs/guides/user-guide.md#L291-L325), [src/control/db.rs](https://github.com/tya5/shellboy/blob/19d498ef9029e9a1b938a34fd8cd5fcef5aad668/src/control/db.rs#L3532-L3585)
- Basis: structural
- Confidence: medium
- Caveats: The scope is the defined local Thread family. Individual Run operations preserve separate execution ownership.

- Whole-system current view: The leader can inspect assigned tasks, explicit reply states and corresponding live/recovery Runs. The operator can view root and descendant work in Watch.
- Current-control decision scope: Discretionary recovery, termination and cancellation decisions on current family commitments.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Leader model | A delegated commitment is stalled, obsolete or recovery-waiting | The leader selects retry or stop, changing the named Run and what subsequent work can occur | [docs/guides/delegation.md](https://github.com/tya5/shellboy/blob/19d498ef9029e9a1b938a34fd8cd5fcef5aad668/docs/guides/delegation.md#L119-L136), [docs/guides/delegation.md](https://github.com/tya5/shellboy/blob/19d498ef9029e9a1b938a34fd8cd5fcef5aad668/docs/guides/delegation.md#L174-L191) |
| Parent (`P`) | Interactive operator | Active or recovery-waiting descendant work is visible in Watch | The operator confirms stop or retry against the selected Run | [docs/guides/user-guide.md](https://github.com/tya5/shellboy/blob/19d498ef9029e9a1b938a34fd8cd5fcef5aad668/docs/guides/user-guide.md#L291-L325), [src/control/db.rs](https://github.com/tya5/shellboy/blob/19d498ef9029e9a1b938a34fd8cd5fcef5aad668/src/control/db.rs#L3532-L3585) |

## S3* — Complementary audit

- State: C
- Function: Construct a complementary audit of the actual repository work by a separately tasked Thread.
- Disturbance / variety regulated: The producer's answer can omit defects or fail to represent the project files.
- Decisive decision or feedback right: Choose the scope and complementary evidence requirements, and turn the returned evidence into a repair or disposition decision.
- Decision owner: The requesting actor supplies the audit mandate. A separately tasked model performs the review and returns the evidence.
- Supporting / enforcement mechanisms: Fresh child Thread with separate history, project cwd, explicit Ask/Reply and stored provenance.
- Closure path: Findings enter the requesting Thread as a linked reply. A requester can inspect evidence and assign repair based on that finding.
- Boundary reachability: The packaged delegation guide specifies a read-only audit assignment and native evidence-bearing return.
- Why this is / is not agent-owned: A distinct model can inspect evidence independently. The operator or leader composes the scope and correction policy.
- Evidence: [docs/guides/delegation.md](https://github.com/tya5/shellboy/blob/19d498ef9029e9a1b938a34fd8cd5fcef5aad668/docs/guides/delegation.md#L16-L46), [docs/guides/delegation.md](https://github.com/tya5/shellboy/blob/19d498ef9029e9a1b938a34fd8cd5fcef5aad668/docs/guides/delegation.md#L48-L78), [docs/guides/delegation.md](https://github.com/tya5/shellboy/blob/19d498ef9029e9a1b938a34fd8cd5fcef5aad668/docs/guides/delegation.md#L174-L191), [docs/guides/agent-guide.md](https://github.com/tya5/shellboy/blob/19d498ef9029e9a1b938a34fd8cd5fcef5aad668/docs/guides/agent-guide.md#L193-L202)
- Basis: structural
- Confidence: medium
- Caveats: The read-only instruction is a scoped role instruction. Shellboy does not enforce a separate read-only shell sandbox.

- Claim being audited: A concrete project artifact or portion of it satisfies the requester's scoped work claim.
- Ordinary reporting path: The producer sends its own summary or completion report.
- Complementary access path: A separate child receives a read-only audit brief, reaches the actual project sources from its working directory and returns evidence.
- Independence boundary: The child runs a separate Thread with no automatic transfer of the full producer history.
- Who acts on findings: The requester receives the keyed reply and chooses how to address the findings.

## S4 — Outside-and-then intelligence

- State: P
- Function: Adopt reusable external procedures or instructions for future Turns.
- Disturbance / variety regulated: Project or team procedures available outside a Thread change over time.
- Decisive decision or feedback right: Choose external procedures to register and decide whether to activate a durable global or Thread instruction layer.
- Decision owner: The local owner responsible for Core configuration or the project workspace.
- Supporting / enforcement mechanisms: Docs registry, persistent source files, scoped instruction layers and new-Turn snapshots.
- Closure path: Registered procedures become searchable, and activated layer contents enter new Turns at the chosen scope.
- Boundary reachability: The shipped CLI registers Docs sources and attaches optional layers consumed at new-Turn construction.
- Why this is / is not agent-owned: The operator chooses what to import and adopt. Native discovery and snapshotting return that choice into later work.
- Evidence: [docs/guides/user-guide.md](https://github.com/tya5/shellboy/blob/19d498ef9029e9a1b938a34fd8cd5fcef5aad668/docs/guides/user-guide.md#L552-L576), [docs/guides/agent-guide.md](https://github.com/tya5/shellboy/blob/19d498ef9029e9a1b938a34fd8cd5fcef5aad668/docs/guides/agent-guide.md#L204-L248), [src/control/driver.rs](https://github.com/tya5/shellboy/blob/19d498ef9029e9a1b938a34fd8cd5fcef5aad668/src/control/driver.rs#L310-L335)
- Basis: structural
- Confidence: medium
- Caveats: Context trimming and transient recovery are outside this prospective procedure-adoption witness.

- External distinction: Procedures and skills sourced from another repository, archive or team directory.
- Future / prospective distinction: The selected resources persist for later work across Turns or Threads.
- Adaptation option generated: Register reusable material and optionally publish a scoped index or guidance layer for future work.
- Path back into current capability / S3: New Turns use the configured layers, and agents can retrieve the registered procedure on demand.

## S5 — Policy and identity

- State: —
- Function: No supplied ultimate-purpose adjudication loop at the assessed Thread-family recursion.
- Disturbance / variety regulated: A dispute about the deployment's identity or ultimate policy.
- Decisive decision or feedback right: No native path that routes ultimate-policy issues and binds a returned authoritative judgment.
- Decision owner: No first-party owner established for this function.
- Supporting / enforcement mechanisms: Instruction precedence, typed human questions and CLI ownership delimit operating decisions.
- Closure path: No demonstrated issue-to-authority loop for ultimate policy.
- Boundary reachability: Checked working instructions, structured questions, setting rights and receipt provenance.
- Why this is / is not agent-owned: The Core applies a configured purpose and rules. The documented conflict workflow covers working instructions and permissions.
- Evidence: [README.md](https://github.com/tya5/shellboy/blob/19d498ef9029e9a1b938a34fd8cd5fcef5aad668/README.md#L23-L42), [docs/guides/agent-guide.md](https://github.com/tya5/shellboy/blob/19d498ef9029e9a1b938a34fd8cd5fcef5aad668/docs/guides/agent-guide.md#L193-L248), [docs/guides/agent-guide.md](https://github.com/tya5/shellboy/blob/19d498ef9029e9a1b938a34fd8cd5fcef5aad668/docs/guides/agent-guide.md#L320-L342), [docs/guides/delegation.md](https://github.com/tya5/shellboy/blob/19d498ef9029e9a1b938a34fd8cd5fcef5aad668/docs/guides/delegation.md#L28-L38)
- Basis: structural
- Confidence: medium
- Caveats: User edit rights over task guidance alone do not establish an ultimate-purpose mechanism.

### Absence scope

- Surfaces inspected: Thread roles and instruction selection, human questions, provenance and layer/settings controls.
- Plausible first-party paths checked: Checked the working-instruction conflict workflow and ask/reply channel for a binding ultimate-identity adjudication mode.
- Why no material first-party path remains: These paths resolve work choices and determine next-Turn inputs. The assessed deployment receives its identity and authority boundary from its operator.

## Recursion

Each Thread owns separate conversation state and Runs. The assessed root family is held within one Core, and child lifetime and reply obligations follow distinct paths.

## Variety and escalation

Typed receipt and hold evidence distinguishes input acceptance, application, open duty and response. Live interventions preserve target identity and explicit operator control.

## Evidence gaps

Assessment is based on the frozen source and bundled guides. External services and alternate client implementations were outside the credited evidence.
