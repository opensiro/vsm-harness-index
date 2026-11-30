---
harness_id: jobharness
project_name: jobharness
repository: https://github.com/bblurock/jobharness
review_ref: 27c09af6b6640184b07837192eb32307412eb75a
reviewed_at: 2026-11-30
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: —
autonomy_s3: P
autonomy_s3_star: A
autonomy_s4: —
autonomy_s5: —
---

# jobharness

## Review boundary

- System in focus: The jobharness local workspace, native task-agent runtime, SQLite lifecycle and dashboard/CLI control paths.
- Purpose and identity: Research roles and prepare candidate-owned application materials with traceable evidence and decisions.
- Relevant environment: Job postings, company sources, candidate records, local artifact store and configured model providers.
- Standard-distribution boundary: First-party queue, agent and judge roles, versioned local artifacts, role-level owner controls, and model/tool feedback.
- Credited operating / distribution surfaces: Python API model loop, tool manifests, research, angle, tailoring and writing agents, plus dashboard and CLI state changes.
- Adjacent first-party surfaces excluded from ownership: Demo data, maintainer workflow, external provider infrastructure and application submission outside the product. Optional CLI provider engines retain their own loop implementation.
- First-party operating / deployment modes considered: Native provider operation, background jobs, resumed native runs, and human-controlled document/application workflow. Optional external CLI path reviewed as a separate dependency.
- Recursion level: One local installation with a portfolio of hiring opportunities and role-scoped agents.
- Reviewed revision: 27c09af6b6640184b07837192eb32307412eb75a
- Observation date: 2026-11-30
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Distinct role agents read registered postings and evidence, then produce brief, CV and letter artifacts. The native loop exchanges model actions and guarded tool results with a persistent run record. Queue workers apply shared prerequisites via SQLite, and judge outcomes can block document approval. The owner changes application stages and controls commitment to specific artifacts. [src/jobharness/harness/loop.py#L42][src-1] · [src/jobharness/harness/queue.py#L52][src-2] · [src/jobharness/harness/queue.py#L120][src-3] · [src/jobharness/harness/context.py#L17][src-4] · [src/jobharness/agents/tailor.py#L118][src-5] · [src/jobharness/cv/approve.py#L24][src-6] · [src/jobharness/lifecycle/stages.py#L83][src-7]

## Operational model

The native research and drafting agents choose work steps and local outputs. The owner selects present application commitments. The distinct judge examines claims against inventoried original sources, with deterministic validation and gates around the judgment.

## S1 — Operations

- State: A
- Function: Research a role or draft evidence-linked materials for a posting.
- Disturbance / variety regulated: Incomplete role and company information, disallowed or unavailable claims, and differing agent missions.
- Decisive decision or feedback right: Choose research or drafting operations and which local artifact content to submit.
- Decision owner: The first-party researcher, angle, tailoring or writing model agent in native mode.
- Supporting / enforcement mechanisms: Budget ceilings, model adapters, tool registry, run transcripts and artifact versioning.
- Closure path: The native loop feeds allowed tool results and denials to the agent. Accepted saves drive first-party artifact finalization.
- Why this is / is not agent-owned: The guards constrain effects. The role model still chooses the searches, claim construction and proposed output.
- Evidence: [src/jobharness/harness/loop.py#L42][src-1] · [src/jobharness/harness/loop.py#L72][src-8] · [src/jobharness/harness/loop.py#L99][src-9] · [src/jobharness/harness/queue.py#L70][src-10] · [src/jobharness/agents/tailor.py#L60][src-11] · [src/jobharness/agents/writer.py#L71][src-12]
- Basis: Structural, from the pinned first-party source.
- Confidence: High for the bounded source claim.
- Caveats: Source inspection. Live provider behavior was outside this review.
- Boundary reachability: CLI/API run paths and queue workers start shipped agents that use the native model/tool loop with an API provider configured.

## S2 — Coordination

- State: —
- Function: Regulate interference among agents responsible for separate role-specific products.
- Disturbance / variety regulated: Research, angle and writing roles depend on related artifacts and can encounter shared throughput limits.
- Decisive decision or feedback right: No qualifying function-specific decision is shipped in the reviewed mode.
- Decision owner: No qualifying decision owner identified at this boundary.
- Supporting / enforcement mechanisms: Role prerequisites, queue claims, fixed worker cap and rate-limit retry policy.
- Closure path: Later workers can read completed briefs and user intent. The queue marks missing prerequisites or temporarily delays a rate-limited job.
- Why this is / is not agent-owned: The queue enforces ordering and capacity, and the context pack supplies inputs. The reviewed surfaces provide no process for units to resolve conflicting outputs, commitments or allocation.
- Evidence: [src/jobharness/harness/queue.py#L52][src-2] · [src/jobharness/harness/queue.py#L70][src-10] · [src/jobharness/harness/queue.py#L95][src-13] · [src/jobharness/harness/queue.py#L120][src-3] · [src/jobharness/harness/context.py#L38][src-14] · [src/jobharness/agents/writer.py#L60][src-15]
- Basis: Structural, from the pinned first-party source.
- Confidence: High for the bounded source claim.
- Caveats: Source inspection. Live provider behavior was outside this review.

### Absence scope

- Surfaces inspected: Queue, per-posting prerequisites, role context, tool policy and artifact registry.
- Plausible first-party paths checked: Producer-consumer prerequisites, competing worker starts, provider rate limits and cross-agent context reuse.
- Why no material first-party path remains: The specific waits and handoffs satisfy dependencies or enforce fixed backoff. A shipped inter-S1 conflict and returned coordination decision is not established.

## S3 — Inside-and-now control

- State: P
- Function: Control the current opportunity portfolio and the commitment of a concrete document to an application.
- Disturbance / variety regulated: Multiple live postings, draft versions, open next actions and potentially premature or conflicting application transitions.
- Decisive decision or feedback right: Decide which role commitments advance, which evidence and document version support a move, and which agent proposal is confirmed.
- Decision owner: The candidate owner, as local parent of the application preparation agents.
- Supporting / enforcement mechanisms: Board, role context pack, attributed decisions, stage transition checks and content-addressed artifacts.
- Closure path: The dashboard/CLI writes the owner's decision and stage into SQLite. Applied status freezes recorded artifacts, and later role/agent context reads stage, next action and decision history.
- Why this is / is not agent-owned: The stage machine and storage enforce accepted transitions. The owner judges and commits the application decision. Agent drafts only drive bounded preparatory transitions.
- Evidence: [src/jobharness/api/app.py#L63][src-16] · [src/jobharness/api/app.py#L252][src-17] · [src/jobharness/decisions.py#L36][src-18] · [src/jobharness/lifecycle/stages.py#L83][src-7] · [src/jobharness/lifecycle/stages.py#L115][src-19] · [src/jobharness/harness/context.py#L56][src-20] · [src/jobharness/agents/tailor.py#L210][src-21]
- Basis: Structural, from the pinned first-party source.
- Confidence: High for the bounded source claim.
- Caveats: The applied transition records a human action and freezes evidence. It does not execute an external submission.
- Boundary reachability: Shipped board, role view, decision/transition endpoints and context provider are wired to the same installation state.
- Whole-system current view: The dashboard board exposes the active opportunity portfolio. A role view adds stage, artifacts, proposal and decision history for the selected commitment.
- Current-control decision scope: Choose and update current opportunity commitments and their evidence, including withdrawal, next action and the owner-bound applied transition.

## S3* — Complementary audit

- State: A
- Function: Audit agent-prepared document claims against primary candidate evidence.
- Disturbance / variety regulated: A draft may introduce an unsupported inference, fabricated accomplishment, or claim beyond the cited original text.
- Decisive decision or feedback right: Judge whether each non-verbatim claim is supported, a stretch, or unsupported and return reasons.
- Decision owner: The separate configured judge model role in the authoring finalizer.
- Supporting / enforcement mechanisms: Claim IDs, inventory of source observations, deterministic checks and audit metadata persisted with the artifact.
- Closure path: The finalizer records line verdicts and blockers. Approval refuses blockers and requires the owner to explicitly accept stretch lines before the artifact can become approved.
- Why this is / is not agent-owned: The draft producer does not decide its own evidence verdict. The model judge independently supplies judgments that the approval gate consumes.
- Evidence: [src/jobharness/agents/tailor.py#L118][src-5] · [src/jobharness/agents/tailor.py#L139][src-22] · [src/jobharness/agents/tailor.py#L161][src-23] · [src/jobharness/agents/tailor.py#L195][src-24] · [src/jobharness/cv/factcheck.py#L217][src-25] · [src/jobharness/agents/writer.py#L111][src-26] · [src/jobharness/cv/approve.py#L24][src-6]
- Basis: Structural, from the pinned first-party source.
- Confidence: High for the bounded source claim.
- Caveats: Source inspection. Live provider behavior was outside this review.
- Boundary reachability: First-party tailoring and writing commands call their judge after the ordinary agent loop and then expose the findings through the document approval path.
- Claim being audited: Each substantive line of a proposed application document is supported by its cited evidence.
- Ordinary reporting path: The producer returns an accepted structured draft through its save tool and run event stream.
- Complementary access path: A separate judge call views candidate source text from the claim inventory alongside the rendered claim and citation mode.
- Independence boundary: Separate prompt, input and judge role. Provider identity may be shared. The authoring transcript is not the judge's source record.
- Who acts on findings: The finalizer installs blockers and per-line caveats. The owner must correct/re-draft or resolve permitted stretch before approval.

## S4 — Outside-and-then intelligence

- State: —
- Function: Adapt the job-search installation's operating capability to changes in its external environment.
- Disturbance / variety regulated: Changing hiring profiles, technology expectations and job-market conditions.
- Decisive decision or feedback right: No qualifying function-specific decision is shipped in the reviewed mode.
- Decision owner: No qualifying decision owner identified at this boundary.
- Supporting / enforcement mechanisms: Role research, thematic angle briefs, user intent inputs and model/profile settings.
- Closure path: Prospective role options inform the owner-authored intent for the corresponding draft.
- Why this is / is not agent-owned: The angle brief has outside and future evidence. Its concrete return is direction for the current posting's materials.
- Evidence: [src/jobharness/agents/angle.py#L152][src-27] · [src/jobharness/agents/angle.py#L223][src-28] · [src/jobharness/api/app.py#L196][src-29] · [src/jobharness/agents/writer.py#L60][src-15] · [src/jobharness/config.py#L16][src-30]
- Basis: Structural, from the pinned first-party source.
- Confidence: High for the bounded source claim.
- Caveats: Source inspection. Live provider behavior was outside this review.

### Absence scope

- Surfaces inspected: Research and angle agents, brief persistence, intent, writer prerequisites and profile configuration.
- Plausible first-party paths checked: Environmental market observations, future directions, alternative positioning and model-setting changes.
- Why no material first-party path remains: The reviewed path applies to per-posting operational output. No first-party return from those distinctions changes future job-search process or installed capability beyond the current application commitment.

## S5 — Policy and identity

- State: —
- Function: Adjudicate installation-level policy or operating identity conflicts.
- Disturbance / variety regulated: Conflicts among governing claim rules, local permission policies or ultimate job-search mandates.
- Decisive decision or feedback right: No qualifying function-specific decision is shipped in the reviewed mode.
- Decision owner: No qualifying decision owner identified at this boundary.
- Supporting / enforcement mechanisms: Candidate profile files, claims policy, role manifests and an append-only decision register.
- Closure path: Configured policy is loaded into checkers. Posting decisions enter role context.
- Why this is / is not agent-owned: The register can record system or profile decisions, and locally supplied settings constrain the runtime. Neither shows a governed system-policy decision returning to enforcement.
- Evidence: [src/jobharness/decisions.py#L14][src-31] · [src/jobharness/decisions.py#L21][src-32] · [src/jobharness/harness/context.py#L56][src-20] · [src/jobharness/config.py#L16][src-30] · [src/jobharness/cv/factcheck.py#L104][src-33] · [src/jobharness/harness/tools.py][src-34]
- Basis: Structural, from the pinned first-party source.
- Confidence: High for the bounded source claim.
- Caveats: Source inspection. Live provider behavior was outside this review.

### Absence scope

- Surfaces inspected: Decision subjects and resolution, profile/claims configuration, manifests and artifact/application approvals.
- Plausible first-party paths checked: System/profile records, conflicting claim/permission policies, and enforcement after document or stage approval.
- Why no material first-party path remains: The effective policies come from supplied code and operator files. No installed path resolves an ultimate-policy conflict and applies the resulting policy to subsequent operation.

## Distributed OSS parent arrangement

The candidate owner governs current local application commitments and artifact approval. This is local to one installation, with project-maintainer governance outside the assessed recursion.

## Self-hosted and non-human modes

The shipped local service can use the supported model backends and an optional external CLI adapter. Native operation supplies the positive S1 witness.

## Recursion

A portfolio contains distinct role-level preparation jobs and assessor/approver roles. External submission remains outside the runtime boundary.

## Variety and escalation

Budget stops, tool denials, judge blockers and stage constraints surface exceptions. The parent exercises the specified review and commitment paths.

## Evidence gaps

Pinned source inspection. No application, provider call or model assessment was executed. The degree of factual checking varies by configured model and checks.

[src-1]: https://github.com/bblurock/jobharness/blob/27c09af6b6640184b07837192eb32307412eb75a/src/jobharness/harness/loop.py#L42
[src-2]: https://github.com/bblurock/jobharness/blob/27c09af6b6640184b07837192eb32307412eb75a/src/jobharness/harness/queue.py#L52
[src-3]: https://github.com/bblurock/jobharness/blob/27c09af6b6640184b07837192eb32307412eb75a/src/jobharness/harness/queue.py#L120
[src-4]: https://github.com/bblurock/jobharness/blob/27c09af6b6640184b07837192eb32307412eb75a/src/jobharness/harness/context.py#L17
[src-5]: https://github.com/bblurock/jobharness/blob/27c09af6b6640184b07837192eb32307412eb75a/src/jobharness/agents/tailor.py#L118
[src-6]: https://github.com/bblurock/jobharness/blob/27c09af6b6640184b07837192eb32307412eb75a/src/jobharness/cv/approve.py#L24
[src-7]: https://github.com/bblurock/jobharness/blob/27c09af6b6640184b07837192eb32307412eb75a/src/jobharness/lifecycle/stages.py#L83
[src-8]: https://github.com/bblurock/jobharness/blob/27c09af6b6640184b07837192eb32307412eb75a/src/jobharness/harness/loop.py#L72
[src-9]: https://github.com/bblurock/jobharness/blob/27c09af6b6640184b07837192eb32307412eb75a/src/jobharness/harness/loop.py#L99
[src-10]: https://github.com/bblurock/jobharness/blob/27c09af6b6640184b07837192eb32307412eb75a/src/jobharness/harness/queue.py#L70
[src-11]: https://github.com/bblurock/jobharness/blob/27c09af6b6640184b07837192eb32307412eb75a/src/jobharness/agents/tailor.py#L60
[src-12]: https://github.com/bblurock/jobharness/blob/27c09af6b6640184b07837192eb32307412eb75a/src/jobharness/agents/writer.py#L71
[src-13]: https://github.com/bblurock/jobharness/blob/27c09af6b6640184b07837192eb32307412eb75a/src/jobharness/harness/queue.py#L95
[src-14]: https://github.com/bblurock/jobharness/blob/27c09af6b6640184b07837192eb32307412eb75a/src/jobharness/harness/context.py#L38
[src-15]: https://github.com/bblurock/jobharness/blob/27c09af6b6640184b07837192eb32307412eb75a/src/jobharness/agents/writer.py#L60
[src-16]: https://github.com/bblurock/jobharness/blob/27c09af6b6640184b07837192eb32307412eb75a/src/jobharness/api/app.py#L63
[src-17]: https://github.com/bblurock/jobharness/blob/27c09af6b6640184b07837192eb32307412eb75a/src/jobharness/api/app.py#L252
[src-18]: https://github.com/bblurock/jobharness/blob/27c09af6b6640184b07837192eb32307412eb75a/src/jobharness/decisions.py#L36
[src-19]: https://github.com/bblurock/jobharness/blob/27c09af6b6640184b07837192eb32307412eb75a/src/jobharness/lifecycle/stages.py#L115
[src-20]: https://github.com/bblurock/jobharness/blob/27c09af6b6640184b07837192eb32307412eb75a/src/jobharness/harness/context.py#L56
[src-21]: https://github.com/bblurock/jobharness/blob/27c09af6b6640184b07837192eb32307412eb75a/src/jobharness/agents/tailor.py#L210
[src-22]: https://github.com/bblurock/jobharness/blob/27c09af6b6640184b07837192eb32307412eb75a/src/jobharness/agents/tailor.py#L139
[src-23]: https://github.com/bblurock/jobharness/blob/27c09af6b6640184b07837192eb32307412eb75a/src/jobharness/agents/tailor.py#L161
[src-24]: https://github.com/bblurock/jobharness/blob/27c09af6b6640184b07837192eb32307412eb75a/src/jobharness/agents/tailor.py#L195
[src-25]: https://github.com/bblurock/jobharness/blob/27c09af6b6640184b07837192eb32307412eb75a/src/jobharness/cv/factcheck.py#L217
[src-26]: https://github.com/bblurock/jobharness/blob/27c09af6b6640184b07837192eb32307412eb75a/src/jobharness/agents/writer.py#L111
[src-27]: https://github.com/bblurock/jobharness/blob/27c09af6b6640184b07837192eb32307412eb75a/src/jobharness/agents/angle.py#L152
[src-28]: https://github.com/bblurock/jobharness/blob/27c09af6b6640184b07837192eb32307412eb75a/src/jobharness/agents/angle.py#L223
[src-29]: https://github.com/bblurock/jobharness/blob/27c09af6b6640184b07837192eb32307412eb75a/src/jobharness/api/app.py#L196
[src-30]: https://github.com/bblurock/jobharness/blob/27c09af6b6640184b07837192eb32307412eb75a/src/jobharness/config.py#L16
[src-31]: https://github.com/bblurock/jobharness/blob/27c09af6b6640184b07837192eb32307412eb75a/src/jobharness/decisions.py#L14
[src-32]: https://github.com/bblurock/jobharness/blob/27c09af6b6640184b07837192eb32307412eb75a/src/jobharness/decisions.py#L21
[src-33]: https://github.com/bblurock/jobharness/blob/27c09af6b6640184b07837192eb32307412eb75a/src/jobharness/cv/factcheck.py#L104
[src-34]: https://github.com/bblurock/jobharness/blob/27c09af6b6640184b07837192eb32307412eb75a/src/jobharness/harness/tools.py
