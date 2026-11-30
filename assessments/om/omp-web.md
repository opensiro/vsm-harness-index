---
harness_id: omp-web
project_name: OMP Web
repository: https://github.com/ompweb-dev/ompweb
review_ref: b377b0d221c5605860d65634f00c5da68a3666bb
reviewed_at: 2026-11-30
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: A
autonomy_s3: P
autonomy_s3_star: C
autonomy_s4: P
autonomy_s5: —
---

# OMP Web

## Review boundary

- System in focus: OMP Web's installed browser/server/host distribution paired with the forked agent runner pinned by the package.
- Purpose and identity: Host browser-accessible, persistent coding sessions and optionally distribute them across managed worker hosts.
- Relevant environment: Local and linked hosts, Git projects and worktrees, browser operator, model providers and the release registry.
- Standard-distribution boundary: Published npm/binary OMP Web, host brokers, packaged runner distribution selected in omp-runner.json, and built-in session/host management.
- Credited operating / distribution surfaces: Web/API prompt and queue paths, the exact selected runner's RPC and bundled tool/agent modes, and coordinated pool maintenance.
- Adjacent first-party surfaces excluded from ownership: Arbitrary OMP_WEB_OMP_BIN overrides, upstream stock Pi/OMP deployments, external plugins/model service internals, developer release CI and arbitrary operator extensions.
- First-party operating / deployment modes considered: Single-host installed default, optional pooled hosts, optional runner async task/peer mode, and supported operator upgrade mode.
- Recursion level: One OMP Web installation including its hosted sessions, nested child runs and approved linked workers.
- Reviewed revision: b377b0d221c5605860d65634f00c5da68a3666bb
- Observation date: 2026-11-30
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The browser issues prompts and commands to the web server. The server routes to a host-backed runner session and receives event and settlement frames. The package bootstraps the selected official fork binary using the release checksum manifest. The manifest selects release v18.22.0-int.202611172157.ga645f02, whose public tag and release target resolved to a645f02a7e5050dc72321c306ba37e138cc41714. The web host pool supplies capacity-based placement and supports coordinated installation cutover. [README.md](https://github.com/ompweb-dev/ompweb/blob/b377b0d221c5605860d65634f00c5da68a3666bb/README.md#L22-L42) · [package.json](https://github.com/ompweb-dev/ompweb/blob/b377b0d221c5605860d65634f00c5da68a3666bb/package.json#L17-L45) · [omp-runner.json](https://github.com/ompweb-dev/ompweb/blob/b377b0d221c5605860d65634f00c5da68a3666bb/omp-runner.json#L1-L4) · [lib/omp/runner-fetch.ts](https://github.com/ompweb-dev/ompweb/blob/b377b0d221c5605860d65634f00c5da68a3666bb/lib/omp/runner-fetch.ts#L52-L121) · [app/api/agent/new/route.ts](https://github.com/ompweb-dev/ompweb/blob/b377b0d221c5605860d65634f00c5da68a3666bb/app/api/agent/new/route.ts#L32-L99) · [Runner prompt dispatch](https://github.com/ompweb-dev/oh-my-pi/blob/a645f02a7e5050dc72321c306ba37e138cc41714/packages/coding-agent/src/modes/rpc/rpc-mode.ts#L2054-L2082) · [Runner agent events](https://github.com/ompweb-dev/oh-my-pi/blob/a645f02a7e5050dc72321c306ba37e138cc41714/packages/coding-agent/src/modes/rpc/rpc-mode.ts#L1819-L1828) · [lib/hosts/pool-starts.ts](https://github.com/ompweb-dev/ompweb/blob/b377b0d221c5605860d65634f00c5da68a3666bb/lib/hosts/pool-starts.ts#L316-L346)

## Operational model

The packaged model runner selects actions and returns operational evidence. When optional task and peer modes are enabled, the parent model can steer nested workers and settle shared write ownership. The web runtime mediates host selection, sessions, maintenance and release coordination. The operator makes the decisive upgrade and current interruption choices.

## S1 — Operations

- State: A
- Function: Complete a coding or investigation turn with an autonomous model in the packaged runtime.
- Disturbance / variety regulated: Uncertain source state and observations from tools, prompts and queued operational inputs.
- Decisive decision or feedback right: Choose tools, response and next model step from observations within a hosted coding session.
- Decision owner: The model agent reached in the package-selected fork runner.
- Supporting / enforcement mechanisms: Web routes, RPC prompt dispatch, hosted workspace, runtime model/provider config and stream transport.
- Closure path: The runner performs a model/tool turn, forwards agent and settlement events to the web surface and allows subsequent turns to consume persisted state.
- Boundary reachability: The package ships the selection manifest and downloader and creates RPC sessions that reach the selected runner.
- Why this is / is not agent-owned: Choose tools, response and next model step from observations within a hosted coding session. Owner in the credited mode: The model agent reached in the package-selected fork runner.
- Evidence: [README.md](https://github.com/ompweb-dev/ompweb/blob/b377b0d221c5605860d65634f00c5da68a3666bb/README.md#L22-L42) · [omp-runner.json](https://github.com/ompweb-dev/ompweb/blob/b377b0d221c5605860d65634f00c5da68a3666bb/omp-runner.json#L1-L4) · [lib/omp/runner-fetch.ts](https://github.com/ompweb-dev/ompweb/blob/b377b0d221c5605860d65634f00c5da68a3666bb/lib/omp/runner-fetch.ts#L52-L121) · [app/api/agent/new/route.ts](https://github.com/ompweb-dev/ompweb/blob/b377b0d221c5605860d65634f00c5da68a3666bb/app/api/agent/new/route.ts#L32-L99) · [Runner prompt dispatch](https://github.com/ompweb-dev/oh-my-pi/blob/a645f02a7e5050dc72321c306ba37e138cc41714/packages/coding-agent/src/modes/rpc/rpc-mode.ts#L2054-L2082) · [Runner session prompt](https://github.com/ompweb-dev/oh-my-pi/blob/a645f02a7e5050dc72321c306ba37e138cc41714/packages/coding-agent/src/session/agent-session.ts#L9124-L9195) · [Runner agent events](https://github.com/ompweb-dev/oh-my-pi/blob/a645f02a7e5050dc72321c306ba37e138cc41714/packages/coding-agent/src/modes/rpc/rpc-mode.ts#L1819-L1828)
- Basis: structural
- Confidence: moderate
- Caveats: Credit applies to the pinned distribution. Alternate runtime binaries require separate evidence.

## S2 — Coordination

- State: A
- Function: Regulate interference between concurrent nested coding workers sharing an operational workspace.
- Disturbance / variety regulated: Two live sibling workers may touch overlapping files and block each other's changes.
- Decisive decision or feedback right: Recognize actual overlap and assign each file to one live sibling, then send corrective steering to the affected workers.
- Decision owner: The spawning model in the shipped async task and peer messaging mode.
- Supporting / enforcement mechanisms: Bundled task system surfaces pending children, coordination prompt, live peer messaging, process state and optional separate pooled worktrees.
- Closure path: Workers receive the changed ownership/steering over their live peer channel. The parent checks running jobs and can issue follow-up instructions.
- Boundary reachability: The exact packaged runner includes the async sibling coordination advisory and direct peer writes; OMP Web launches that runner and can also relay steering into hosted sessions.
- Why this is / is not agent-owned: Recognize actual overlap and assign each file to one live sibling, then send corrective steering to the affected workers. Owner in the credited mode: The spawning model in the shipped async task and peer messaging mode.
- Evidence: [omp-runner.json](https://github.com/ompweb-dev/ompweb/blob/b377b0d221c5605860d65634f00c5da68a3666bb/omp-runner.json#L1-L4) · [Bundled sibling coordination](https://github.com/ompweb-dev/oh-my-pi/blob/a645f02a7e5050dc72321c306ba37e138cc41714/packages/coding-agent/src/task/index.ts#L569-L609) · [Resolve shared-file conflicts](https://github.com/ompweb-dev/oh-my-pi/blob/a645f02a7e5050dc72321c306ba37e138cc41714/packages/coding-agent/src/prompts/tools/task-coordination-advisory.md#L1) · [Bundled task discovery](https://github.com/ompweb-dev/oh-my-pi/blob/a645f02a7e5050dc72321c306ba37e138cc41714/packages/coding-agent/src/task/index.ts#L5-L18) · [lib/agent-tools.ts](https://github.com/ompweb-dev/ompweb/blob/b377b0d221c5605860d65634f00c5da68a3666bb/lib/agent-tools.ts#L26-L78) · [lib/hosts/pools.ts](https://github.com/ompweb-dev/ompweb/blob/b377b0d221c5605860d65634f00c5da68a3666bb/lib/hosts/pools.ts#L172-L204)
- Basis: structural
- Confidence: moderate
- Caveats: Requires supported async/peer configuration. Deterministic host selection alone does not establish agent ownership.
- Distinct S1 units: Two or more live sibling coding agents with distinct delegated tasks.
- Inter-S1 disturbance: Parallel edits can contend for the same files and prevent a clean combined result.
- Attenuating coordination relation: The bundled task feedback instructs the model spawner to give each overlapping file one owner and communicate only what unblocks siblings.
- Feedback into subsequent S1 behaviour: Live peer writes carry the selected ownership scopes to running siblings, and process state lets the spawner see ongoing work.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The first-party advisory is triggered by live parallel siblings and specifies exclusive write ownership for the concrete overlapping-file disturbance.

## S3 — Inside-and-now control

- State: P
- Function: Regulate current installation-wide commitments during host/server maintenance.
- Disturbance / variety regulated: A proposed cutover can interrupt ongoing turns and subagents or detach incompatible host capacity.
- Decisive decision or feedback right: Choose whether live work may be interrupted, which upgrade can proceed, or whether work retention warrants waiting.
- Decision owner: Authenticated installation operator acting as parent of the hosted session system.
- Supporting / enforcement mechanisms: Compatibility inventory, active-turn and process counts, staged plans, preflight reservations and a separate force approval.
- Closure path: Approved plan and interruption permission return to host maintenance and start/stop enforcement. Unapproved or blocked plans preserve ongoing operation.
- Boundary reachability: The supported web deployment exposes the coordinated preflight and commit endpoint backed by inventory of the installation and linked hosts.
- Why this is / is not agent-owned: Choose whether live work may be interrupted, which upgrade can proceed, or whether work retention warrants waiting. Owner in the credited mode: Authenticated installation operator acting as parent of the hosted session system.
- Evidence: [README.md](https://github.com/ompweb-dev/ompweb/blob/b377b0d221c5605860d65634f00c5da68a3666bb/README.md#L256-L296) · [lib/upgrade-plan.ts](https://github.com/ompweb-dev/ompweb/blob/b377b0d221c5605860d65634f00c5da68a3666bb/lib/upgrade-plan.ts#L177-L231) · [app/api/app-update/route.ts](https://github.com/ompweb-dev/ompweb/blob/b377b0d221c5605860d65634f00c5da68a3666bb/app/api/app-update/route.ts#L26-L68) · [lib/hosts/pool-starts.ts](https://github.com/ompweb-dev/ompweb/blob/b377b0d221c5605860d65634f00c5da68a3666bb/lib/hosts/pool-starts.ts#L316-L346)
- Basis: structural
- Confidence: moderate
- Caveats: The credited control mode is maintenance. Ordinary per-turn steer/cancel and deterministic scheduling are distinct operational controls.
- Whole-system current view: Prepared plan inventories local/linked hosts, compatibility, session-process and active-turn counts, with explicit blockers; web state additionally exposes placement availability.
- Current-control decision scope: Intervene across hosts over ongoing session commitments and availability during maintenance, including an explicit return to operation.

## S3* — Complementary audit

- State: C
- Function: Set up separately executed direct review of an original coding session's source claim.
- Disturbance / variety regulated: Routine tool and task results can miss differences between the claimed result and actual source behavior.
- Decisive decision or feedback right: Invoke a distinct evidence-reading reviewer and compose corrective authority for its findings.
- Decision owner: The bundled reviewer model produces a verdict. Its invoker supplies independence of assignment and integration consequences.
- Supporting / enforcement mechanisms: Packaged task role discovery, dedicated reviewer prompt, source tools and structured correctness/findings output.
- Closure path: Reviewer findings return via the task result. The operator or root can turn them into correction or integration gating when composed for the delivery process.
- Boundary reachability: The code review role is shipped in the exact packaged runner and is reachable through its task-tool agent discovery.
- Why this is / is not agent-owned: Invoke a distinct evidence-reading reviewer and compose corrective authority for its findings. Owner in the credited mode: The bundled reviewer model produces a verdict. Its invoker supplies independence of assignment and integration consequences.
- Evidence: [omp-runner.json](https://github.com/ompweb-dev/ompweb/blob/b377b0d221c5605860d65634f00c5da68a3666bb/omp-runner.json#L1-L4) · [Bundled task discovery](https://github.com/ompweb-dev/oh-my-pi/blob/a645f02a7e5050dc72321c306ba37e138cc41714/packages/coding-agent/src/task/index.ts#L5-L18) · [Bundled evidence-review role](https://github.com/ompweb-dev/oh-my-pi/blob/a645f02a7e5050dc72321c306ba37e138cc41714/packages/coding-agent/src/prompts/agents/reviewer.md#L1-L48) · [lib/agent-tools.ts](https://github.com/ompweb-dev/ompweb/blob/b377b0d221c5605860d65634f00c5da68a3666bb/lib/agent-tools.ts#L26-L78)
- Basis: structural
- Confidence: moderate
- Caveats: A role named reviewer is insufficient by itself; the credited evidence is the direct inspection and structured return supported by the pinned task runtime.
- Claim being audited: Whether the source change is correct and supports the implementation claim.
- Ordinary reporting path: Producing session's response, tool results and completion statement.
- Complementary access path: Separate reviewer can inspect actual diff and read surrounding code and direct tool evidence.
- Independence boundary: Separate task and reviewer context is available; selecting a distinct reviewer and fixed evidence boundary requires invocation/composition.
- Who acts on findings: The invoking model or designated integrator; a blocking corrective gate requires further composition.

## S4 — Outside-and-then intelligence

- State: P
- Function: Evaluate and adopt a prospective capability change across a running installation.
- Disturbance / variety regulated: A candidate release brings different supported host protocol capabilities and risks incompatible or unavailable future execution hosts.
- Decisive decision or feedback right: Choose whether and when to adopt the candidate environment and compatibility plan, or hold current capability until blockers clear.
- Decision owner: Authorized installation operator choosing and approving the prepared target.
- Supporting / enforcement mechanisms: External release discovery, candidate protocol extraction, current host inventory, staged plan and signed-off cutover with revalidation.
- Closure path: Approved pinned release is prepared across required participants, installed and checked against expected connection/protocol. Failures can restore current capability or enter recovery.
- Boundary reachability: The shipped update UI/API show externally derived version/compatibility options and drive the approved cross-host cutover.
- Why this is / is not agent-owned: Choose whether and when to adopt the candidate environment and compatibility plan, or hold current capability until blockers clear. Owner in the credited mode: Authorized installation operator choosing and approving the prepared target.
- Evidence: [README.md](https://github.com/ompweb-dev/ompweb/blob/b377b0d221c5605860d65634f00c5da68a3666bb/README.md#L256-L296) · [lib/upgrade-plan.ts](https://github.com/ompweb-dev/ompweb/blob/b377b0d221c5605860d65634f00c5da68a3666bb/lib/upgrade-plan.ts#L177-L231) · [app/api/app-update/route.ts](https://github.com/ompweb-dev/ompweb/blob/b377b0d221c5605860d65634f00c5da68a3666bb/app/api/app-update/route.ts#L26-L68) · [lib/upgrade-plan.ts](https://github.com/ompweb-dev/ompweb/blob/b377b0d221c5605860d65634f00c5da68a3666bb/lib/upgrade-plan.ts#L27-L75)
- Basis: structural
- Confidence: moderate
- Caveats: Adaptation evidence is specific to release and protocol capability changes and a human decision. Routine version notifications alone were insufficient.
- External distinction: A published candidate server/host release and its supported host protocol range, established independently of internal runtime state.
- Future / prospective distinction: Which currently registered workers, active work and protocols would remain available after hypothetical adoption.
- Adaptation option generated: Preserve compatible hosts, include required worker upgrade participants, defer adoption, or approve a separately authorized interruption where the plan is recoverable.
- Path back into current capability / S3: Selected release and plan are pinned at approval, followed by coordinated verification, actual host/server installation and expected capability/connection readback.

## S5 — Policy and identity

- State: —
- Function: No material identity or ultimate-policy decision loop in the shipped installation.
- Disturbance / variety regulated: An unresolved dispute over purpose or ultimate authority beyond ordinary administration.
- Decisive decision or feedback right: No traced shipped mechanism to decide constitutive system rules and return an authoritative runtime policy.
- Decision owner: No evidenced decision owner for a distinct identity loop.
- Supporting / enforcement mechanisms: Authentication, packaged runner selection, agent settings, tool configurable constraints and update approval.
- Closure path: Settings and approved operational plan changes affect runtime capabilities and controls.
- Boundary reachability: The documented settings and host/admin approval surfaces are shipped, with bounded operational scope.
- Why this is / is not agent-owned: The inspected reachable paths do not supply the decisive loop described above.
- Evidence: [README.md](https://github.com/ompweb-dev/ompweb/blob/b377b0d221c5605860d65634f00c5da68a3666bb/README.md#L393-L418) · [lib/agent-tools.ts](https://github.com/ompweb-dev/ompweb/blob/b377b0d221c5605860d65634f00c5da68a3666bb/lib/agent-tools.ts#L26-L78) · [app/api/app-update/route.ts](https://github.com/ompweb-dev/ompweb/blob/b377b0d221c5605860d65634f00c5da68a3666bb/app/api/app-update/route.ts#L26-L68) · [README.md](https://github.com/ompweb-dev/ompweb/blob/b377b0d221c5605860d65634f00c5da68a3666bb/README.md#L256-L296)
- Basis: structural
- Confidence: moderate
- Caveats: The installation operator has bounded control rights. Repository governance is external to this assessment's runtime boundary.

### Absence scope

- Surfaces inspected: Host permissions and updates, agent settings and tool controls, and packaged runner/role selection.
- Plausible first-party paths checked: An identity/ultimate-policy matter reaching a legitimate final authority and returning to govern operations as a constitutive decision.
- Why no material first-party path remains: Inspected settings and approvals apply operational permissions, resources and compatibility choices rather than supplying that governance process.

## Recursion

Hosted coding sessions are operational units under the installation. The bundled runner may instantiate a narrower parent-and-worker recursion. The credited S2 path is in that shipped nested work mode.

## Variety and escalation

Capacity sampling, launch reservations, queue handling, bounded peer routing and staged upgrades regulate ordinary load and compatibility. Which current sessions can be interrupted remains an explicit operator decision.

## Evidence gaps

Pinned source and public release identity were inspected. No browser/runner execution, install replay, byte-level supply-chain audit or independent secondary semantic assessment was performed. Source evidence credits only the package-selected release.
