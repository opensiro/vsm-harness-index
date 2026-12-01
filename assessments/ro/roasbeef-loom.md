---
harness_id: roasbeef-loom
project_name: Loom
repository: https://github.com/Roasbeef/loom
review_ref: acbf853d0000171217d618e4b36b0b9693f02606
reviewed_at: 2026-12-01
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: —
autonomy_s3: A(P)
autonomy_s3_star: A
autonomy_s4: P
autonomy_s5: P
---

# Loom

## Review boundary

- System in focus: one installed Loom session/workspace with its primary model strand, child strands, optional advisor and native capability evolution surfaces.
- Purpose and identity: durable coding-agent work under the session owner's delegated execution and policy boundary.
- Relevant environment: repository, tools, external model services, user objectives, model/tool changes, runtime capability needs.
- Standard-distribution boundary: daemon, TUI/web clients, Gleam runtime, agent/typed code-mode capabilities, advisor, goal and governed evolution.
- Credited operating / distribution surfaces: installed source-session runtime and child agency, owner/operator controls, advisor, memory proposals and evolution selection.
- Adjacent first-party surfaces excluded from ownership: repository-development work, benchmark and conformance fixtures, standalone eval infrastructure not wired into the runtime, upstream maintainer/release organization.
- First-party operating / deployment modes considered: local and distributed sessions, explicit peer links, optional advisor/goal, source-session evolution, owner/operator multiplayer.
- Recursion level: session/workspace harness and its direct operational strands, not all daemon-hosted sessions or the upstream organization.
- Reviewed revision: acbf853d0000171217d618e4b36b0b9693f02606
- Observation date: 2026-12-01
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Gleam/BEAM strand drivers enact provider and tool effects over an append-only SQLite conversation tree. Agency starts independent child strands, including remote delegates; the broker and sandbox enforce grants. Named workflow steps recover child results. Advisor is a separately created strand with one-way review feed. Goal state persists objective, budget, check and reviewer verdicts. The installed evolution plane admits candidate programs, extensions and model profiles, evidence and owner-selected versions. See [packages/runtime/src/runtime/strand_runtime.gleam](https://github.com/Roasbeef/loom/blob/acbf853d0000171217d618e4b36b0b9693f02606/packages/runtime/src/runtime/strand_runtime.gleam), [packages/client/src/client/agency.gleam](https://github.com/Roasbeef/loom/blob/acbf853d0000171217d618e4b36b0b9693f02606/packages/client/src/client/agency.gleam), [docs/architecture/advisor.md](https://github.com/Roasbeef/loom/blob/acbf853d0000171217d618e4b36b0b9693f02606/docs/architecture/advisor.md), [docs/architecture/evolution.md](https://github.com/Roasbeef/loom/blob/acbf853d0000171217d618e4b36b0b9693f02606/docs/architecture/evolution.md).

## Operational model

Primary and delegated strands perform model-directed coding work; advisor judges the primary's operational evidence and continuation. Operator sets current objectives and constraints. Capability evolution and standing rule approval retain decisive selection in the owner/operator. Runtime authorization, persistence, replay and transaction enforcement are not agent discretion.

## S1 — Operations

- State: A
- Function: Execute coding work in a durable model/tool loop.
- Disturbance / variety regulated: Repository and tool state, model results, retries.
- Decisive decision or feedback right: Select actions and revise work against tool observations.
- Decision owner: Primary and admitted child models.
- Supporting / enforcement mechanisms: Strand driver, provider/tool effects, session writer, broker and sandbox.
- Closure path: Provider/tool settlements become durable observations for next steps, with recovery after interrupted effects.
- Boundary reachability: Installed runtime creates and drives strands; agency spawns children without custom loop construction.
- Why this is / is not agent-owned: Removing model leaves effects machinery without work selection.
- Evidence: [packages/runtime/src/runtime/strand_runtime.gleam](https://github.com/Roasbeef/loom/blob/acbf853d0000171217d618e4b36b0b9693f02606/packages/runtime/src/runtime/strand_runtime.gleam); [packages/client/src/client/agency.gleam](https://github.com/Roasbeef/loom/blob/acbf853d0000171217d618e4b36b0b9693f02606/packages/client/src/client/agency.gleam); [README.md](https://github.com/Roasbeef/loom/blob/acbf853d0000171217d618e4b36b0b9693f02606/README.md).
- Basis: structural.
- Confidence: medium.
- Caveats: Credentials and policies constrain operational work.

## S2 — Coordination

- State: —
- Function: No supplied inter-S1 conflict-specific coordination loop established.
- Disturbance / variety regulated: Parallel child and code-mode workspace mutations.
- Decisive decision or feedback right: No shipped actor/path for selecting and closing conflict-specific mutual adjustment found.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Directional peer grants, named workflow custody, per-strand facts, writer serialization and capability restrictions.
- Closure path: Not applicable.
- Why this is / is not agent-owned: Generic messaging and durable execution custody do not determine file-conflict resolution.
- Evidence: [packages/client/src/client/agency.gleam](https://github.com/Roasbeef/loom/blob/acbf853d0000171217d618e4b36b0b9693f02606/packages/client/src/client/agency.gleam); [packages/cap/src/cap/workflow.gleam](https://github.com/Roasbeef/loom/blob/acbf853d0000171217d618e4b36b0b9693f02606/packages/cap/src/cap/workflow.gleam); [packages/cap/src/cap/peer.gleam](https://github.com/Roasbeef/loom/blob/acbf853d0000171217d618e4b36b0b9693f02606/packages/cap/src/cap/peer.gleam); [docs/architecture/async-collaboration.md](https://github.com/Roasbeef/loom/blob/acbf853d0000171217d618e4b36b0b9693f02606/docs/architecture/async-collaboration.md).
- Basis: structural.
- Confidence: medium.
- Caveats: Documented concurrent workspace effects require application-level coordination.

### Absence scope

- Surfaces inspected: agency spawn/roster/facts, named workflow step and peer collaboration, runtime writer and async collaboration documentation.
- Plausible first-party paths checked: parallel child work, peer grants and durable messages, exclusive invocation, fact CAS, overlapping code-mode programs.
- Why no material first-party path remains: exclusive invocation does not reserve workspace access across background programs; documentation explicitly leaves conflicting workspace changes to application protocol. CAS and peer delivery ensure storage/transport, not a supplied inter-S1 conflict-resolution decision loop.

## S3 — Inside-and-now control

- State: A(P)
- Function: Regulate the current session objective and ongoing operational commitments.
- Disturbance / variety regulated: Stalled, incomplete or misdirected work against pinned goal and current budget.
- Decisive decision or feedback right: Advisor chooses continue/complete and block/nudge; owner sets, pauses, resumes or clears current goal and controls its budget/check.
- Decision owner: Separate advisor model; legitimate operator in parent mode.
- Supporting / enforcement mechanisms: Durable goal state, run-boundary and step feed, optional real check, interrupt/steer, budget and progress guards.
- Closure path: Continue opens next primary run with review note, complete stops; owner goal mutation changes subsequent loop.
- Boundary reachability: Native advisor actor, goalcommand and goal state are wired in optional supported mode; operator uses built-in goal commands.
- Why this is / is not agent-owned: Model verdict is discretionary, not automatic budget/progress enforcement; alternate goal control remains operator-owned.
- Whole-system current view: at session objective recursion the advisor receives primary committed activity since cursor, check output and goal state including progress and budget; operator reads durable goal state and live session activity.
- Current-control decision scope: objective continuation, current corrective intervention and termination; operator revises current commitment and constraints.

| Mode | Decisive owner | Trigger | Closure | Evidence |
| --- | --- | --- | --- | --- |
| Base (`A`) | Advisor model | goal review, work divergence | continue/complete or block/nudge returned to primary | [packages/client/src/client/advisor.gleam](https://github.com/Roasbeef/loom/blob/acbf853d0000171217d618e4b36b0b9693f02606/packages/client/src/client/advisor.gleam) |
| Parent (`P`) | Operator | current goal, budget or pause/resume decision | goalcommand updates durable state and loop | [docs/architecture/goals.md](https://github.com/Roasbeef/loom/blob/acbf853d0000171217d618e4b36b0b9693f02606/docs/architecture/goals.md) |
- Evidence: [packages/client/src/client/advisor.gleam](https://github.com/Roasbeef/loom/blob/acbf853d0000171217d618e4b36b0b9693f02606/packages/client/src/client/advisor.gleam); [packages/client/src/client/goalloop.gleam](https://github.com/Roasbeef/loom/blob/acbf853d0000171217d618e4b36b0b9693f02606/packages/client/src/client/goalloop.gleam); [packages/client/src/client/goalcommand.gleam](https://github.com/Roasbeef/loom/blob/acbf853d0000171217d618e4b36b0b9693f02606/packages/client/src/client/goalcommand.gleam); [docs/architecture/goals.md](https://github.com/Roasbeef/loom/blob/acbf853d0000171217d618e4b36b0b9693f02606/docs/architecture/goals.md); [docs/architecture/advisor.md](https://github.com/Roasbeef/loom/blob/acbf853d0000171217d618e4b36b0b9693f02606/docs/architecture/advisor.md).
- Basis: structural.
- Confidence: medium.
- Caveats: Limited to the session objective; not fleet-wide resource governance, and reviewer feed is bounded.

## S3* — Complementary audit

- State: A
- Function: Challenge producer work with isolated advisor judgment and independent access to committed evidence/check results.
- Disturbance / variety regulated: Producer final claims or misleading progress.
- Decisive decision or feedback right: Advisor selects quiet/nudge/block or goal verdict from separate evidence feed.
- Decision owner: Advisor model strand, isolated from primary.
- Supporting / enforcement mechanisms: Direct storage scan, one-way rendering, separate model context, configured inspection tools and sandbox check.
- Closure path: Verdict guard admits bounded steering or blocking; goal verdict changes subsequent run.
- Boundary reachability: Native advisor seeded outside Agency with at: None and no lineage; owner config enables it without custom wiring.
- Why this is / is not agent-owned: Reviewer judgment would disappear if advisor model removed even though feed and enforcement remain.
- Claim being audited: whether ongoing work meets goal and whether primary's proposed completion is justified.
- Ordinary reporting path: primary's conversational output and routine tool results.
- Complementary access path: harness directly scans durable entries; reviewer has independent context and configured inspection tools, optionally sandbox check independent of final claim.
- Independence boundary: no lineage or message path from primary; distinct model configuration and one-way feed.
- Who acts on findings: primary receives advice/steering, and goal loop opens another run or ends.
- Evidence: [packages/client/src/client/advisor.gleam#L3708-L3733](https://github.com/Roasbeef/loom/blob/acbf853d0000171217d618e4b36b0b9693f02606/packages/client/src/client/advisor.gleam#L3708-L3733); [packages/client/src/client/advisorslice.gleam](https://github.com/Roasbeef/loom/blob/acbf853d0000171217d618e4b36b0b9693f02606/packages/client/src/client/advisorslice.gleam); [packages/client/src/client/advisorguard.gleam](https://github.com/Roasbeef/loom/blob/acbf853d0000171217d618e4b36b0b9693f02606/packages/client/src/client/advisorguard.gleam); [docs/architecture/advisor.md](https://github.com/Roasbeef/loom/blob/acbf853d0000171217d618e4b36b0b9693f02606/docs/architecture/advisor.md); [docs/architecture/goals.md](https://github.com/Roasbeef/loom/blob/acbf853d0000171217d618e4b36b0b9693f02606/docs/architecture/goals.md).
- Basis: structural.
- Confidence: medium.
- Caveats: Cadence, bounded scans and reviewer configuration limit coverage; no claim of perfect audit.

## S4 — Outside-and-then intelligence

- State: P
- Function: Adapt prospective capability to changing external provider/model availability and recurring workspace needs.
- Disturbance / variety regulated: Retired model snapshots, future task requirements, changing capability needs.
- Decisive decision or feedback right: Agent proposes and tests future programs, extensions or model profiles; authorized owner/operator decides exact selection.
- Decision owner: Legitimate owner for workspace/profile; authenticated session operator for session extensions.
- Supporting / enforcement mechanisms: Native evolution candidate/evidence store, paired rollouts, approval and selection, transition queue; config/rule proposal path.
- Closure path: Selected version serves subsequent calls/sessions; approved config reopens idle sessions, or approved rules govern new sessions.
- Boundary reachability: Source session exposes cap/evolution in code mode; owner uses native evolution CLI/UI and proposal queue.
- Why this is / is not agent-owned: Agent proposes and tests, but candidate approval and selection are parent authority, not model-owned activation.
- External distinction: external provider/model versions and changing workspace needs, including the documented retired-model config proposal example.
- Future / prospective distinction: named capability versions and paired production rollouts for future use, rather than retrying one failed turn.
- Adaptation option generated: exact tested program/extension/profile candidate or replacement model configuration.
- Path back into current capability / S3: approved selection stages and activates exact version, configuration changes are loaded on reopen, later calls use selected generations.
- Evidence: [docs/architecture/evolution.md](https://github.com/Roasbeef/loom/blob/acbf853d0000171217d618e4b36b0b9693f02606/docs/architecture/evolution.md); [packages/client/src/client/evolution/store.gleam#L829-L850](https://github.com/Roasbeef/loom/blob/acbf853d0000171217d618e4b36b0b9693f02606/packages/client/src/client/evolution/store.gleam#L829-L850); [packages/client/src/client/evolution/rollout.gleam](https://github.com/Roasbeef/loom/blob/acbf853d0000171217d618e4b36b0b9693f02606/packages/client/src/client/evolution/rollout.gleam); [packages/client/src/client/serve.gleam](https://github.com/Roasbeef/loom/blob/acbf853d0000171217d618e4b36b0b9693f02606/packages/client/src/client/serve.gleam); [packages/tools/src/tools/propose.gleam#L154-L190](https://github.com/Roasbeef/loom/blob/acbf853d0000171217d618e4b36b0b9693f02606/packages/tools/src/tools/propose.gleam#L154-L190); [docs/architecture/memory.md](https://github.com/Roasbeef/loom/blob/acbf853d0000171217d618e4b36b0b9693f02606/docs/architecture/memory.md).
- Basis: structural.
- Confidence: medium.
- Caveats: Example is documentary, not an observed trial; no autonomous selection right attributed to authored code.

## S5 — Policy and identity

- State: P
- Function: Resolve standing operating-rule proposals and preserve legitimate ultimate authority over workspace behavior.
- Disturbance / variety regulated: Future binding constraints and conflicts between model-proposed rules and operator authority.
- Decisive decision or feedback right: Owner accepts or rejects durable rules and retains approval over scoped publication authority.
- Decision owner: Authenticated daemon owner.
- Supporting / enforcement mechanisms: propose tool, owner-only proposal decision, stale digest checks, durable approved rules and prompt guidance.
- Closure path: Approval writes loom-rules.md; subsequent sessions load approved rule under owner instructions; rejected proposals do not bind.
- Boundary reachability: Native propose tool and proposal admin path installed in source sessions.
- Why this is / is not agent-owned: Model can propose but cannot approve or write binding rule through the proposal path.
- Identity / ultimate-policy issue: standing rules and authority boundaries that govern future work, not a one-off tool approval.
- Ultimate authority in each claimed mode: authenticated owner; no internal autonomous ultimate-policy actor identified.
- Return-to-operation path: owner approval writes the rule file and new session prompt carries approved guidance.
- Evidence: [packages/tools/src/tools/propose.gleam#L154-L190](https://github.com/Roasbeef/loom/blob/acbf853d0000171217d618e4b36b0b9693f02606/packages/tools/src/tools/propose.gleam#L154-L190); [packages/client/src/client/proposals.gleam#L727-L828](https://github.com/Roasbeef/loom/blob/acbf853d0000171217d618e4b36b0b9693f02606/packages/client/src/client/proposals.gleam#L727-L828); [packages/client/src/client/proposals.gleam#L1271](https://github.com/Roasbeef/loom/blob/acbf853d0000171217d618e4b36b0b9693f02606/packages/client/src/client/proposals.gleam#L1271); [docs/architecture/memory.md](https://github.com/Roasbeef/loom/blob/acbf853d0000171217d618e4b36b0b9693f02606/docs/architecture/memory.md); [docs/architecture/evolution.md](https://github.com/Roasbeef/loom/blob/acbf853d0000171217d618e4b36b0b9693f02606/docs/architecture/evolution.md).
- Basis: structural.
- Confidence: medium.
- Caveats: Only genuinely standing policy changes count; ordinary note and goal commands do not.

## Recursion

Child strands can have descendants and remote custody; advisor is separate, not an S1 child. This does not demonstrate full viability at every recursion.

## Variety and escalation

Durable tools, bounded grants, model routes, reviewer verdicts and owner proposal decisions handle different disturbances. No separate algedonic claim.

## Evidence gaps

Static pinned source and documentation, not live provider, distributed contention, evolution rollout or independent secondary review. S2 excludes application-authored future coordination. S3 and S3* are optional advisor modes, S4/S5 are parent selection/standing-rule paths.
