---
harness_id: mishmeret
project_name: Mishmeret
repository: https://github.com/esafern/mishmeret
review_ref: b7dd451c4cd2f6df96aa636a61e7f8afc7980730
reviewed_at: 2026-12-07
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: A
autonomy_s3: P
autonomy_s3_star: A
autonomy_s4: —
autonomy_s5: —
---

# Mishmeret

## Review boundary

- System in focus: One full Mishmeret-configured software project with separate builder, verifier and operator roles, Board and landing procedure.
- Purpose and identity: Sustain role-separated coding, verification and controlled delivery for the project's human reviewer.
- Relevant environment: Project source, Git remotes, runner providers, external projects and human reviewer.
- Standard-distribution boundary: Shipped Python and shell modules, role/ref guards, Board, project setup, landing and linked skills, with Claude Code or pi as external model-loop runners.
- Credited operating / distribution surfaces: Full configured project deployment, role-isolated worktrees, Board, landing and verifier skills.
- Adjacent first-party surfaces excluded from ownership: The repository's own project-specific agent briefs, development notes and tests as independent runtime capabilities; optional future changes and external runner internals.
- First-party operating / deployment modes considered: Full configured team on supported macOS session scripts; guard-only mode is a reduced configuration, not the basis for positive team functions.
- Recursion level: One configured project team with separate operational roles; external projects remain separate.
- Reviewed revision: b7dd451c4cd2f6df96aa636a61e7f8afc7980730
- Observation date: 2026-12-07
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

Mishmeret launches roles in separate worktrees and binds each role to the project's pinned guard. The Board persists statuses, questions, answers and coordination records; landing serializes and checks Git changes. The installed skills provide review, landing, sessions, status and pin procedures. [README.md](https://github.com/esafern/mishmeret/blob/b7dd451c4cd2f6df96aa636a61e7f8afc7980730/README.md#L1-L39), [README.md](https://github.com/esafern/mishmeret/blob/b7dd451c4cd2f6df96aa636a61e7f8afc7980730/README.md#L48-L99), [README.md](https://github.com/esafern/mishmeret/blob/b7dd451c4cd2f6df96aa636a61e7f8afc7980730/README.md#L147-L204), [mishmeret/link_skills.py](https://github.com/esafern/mishmeret/blob/b7dd451c4cd2f6df96aa636a61e7f8afc7980730/mishmeret/link_skills.py#L1-L34)

## Operational model

Model-driven role sessions implement work in their own lanes; roles hand off findings and land changes according to the shared procedure. The configured verifier independently checks a final commit on a copy. Human reviewer resolves project decisions through the Board and authorizes pushes. [mishmeret/skills/mishmeret-landing/SKILL.md](https://github.com/esafern/mishmeret/blob/b7dd451c4cd2f6df96aa636a61e7f8afc7980730/mishmeret/skills/mishmeret-landing/SKILL.md#L10-L37), [mishmeret/skills/mishmeret-review/SKILL.md](https://github.com/esafern/mishmeret/blob/b7dd451c4cd2f6df96aa636a61e7f8afc7980730/mishmeret/skills/mishmeret-review/SKILL.md#L10-L41), [mishmeret/skills/mishmeret-push-and-pin/SKILL.md](https://github.com/esafern/mishmeret/blob/b7dd451c4cd2f6df96aa636a61e7f8afc7980730/mishmeret/skills/mishmeret-push-and-pin/SKILL.md#L9-L14), [README.md](https://github.com/esafern/mishmeret/blob/b7dd451c4cd2f6df96aa636a61e7f8afc7980730/README.md#L69-L88)

## S1 — Operations

- State: A
- Function: Carry out project code and documentation changes in assigned role lanes.
- Disturbance / variety regulated: Changing project evidence, tests and worktree conflicts.
- Decisive decision or feedback right: Select implementation, checks and substantive repair of owned work.
- Decision owner: Configured builder and other operational model roles.
- Supporting / enforcement mechanisms: External model runners, first-party role guard, worktree setup and landing procedure.
- Closure path: Role makes changes, runs checks, responds to failures and produces a landable commit.
- Boundary reachability: Full project starts role sessions with linked skills and role-specific tools.
- Why this is / is not agent-owned: The model decides substantive changes; hooks restrict actions but do not choose implementation.
- Evidence: [README.md](https://github.com/esafern/mishmeret/blob/b7dd451c4cd2f6df96aa636a61e7f8afc7980730/README.md#L1-L39), [mishmeret/skills/mishmeret-landing/SKILL.md](https://github.com/esafern/mishmeret/blob/b7dd451c4cd2f6df96aa636a61e7f8afc7980730/mishmeret/skills/mishmeret-landing/SKILL.md#L10-L29), [README.md](https://github.com/esafern/mishmeret/blob/b7dd451c4cd2f6df96aa636a61e7f8afc7980730/README.md#L459-L476)
- Caveats: Requires configured external runner, provider and project-specific lane/gate scripts.
- Basis: structural
- Confidence: medium

## S2 — Coordination

- State: A
- Function: Reconcile interference among independently operating roles on the common branch and worktree changes.
- Disturbance / variety regulated: Concurrent role landings can change the common tip or conflict at rebase; out-of-lane work interferes with another role.
- Decisive decision or feedback right: Resolve conflicting changes in the role's own branch, send the corrective round to verifier, or wait for current holder.
- Decision owner: Landing role model, with other role and verifier feedback; parent owns lane exceptions.
- Supporting / enforcement mechanisms: Board hold tied to session, lock, role-specific worktrees, rebase replay checking and fast-forward guard.
- Closure path: Role receives exact conflict or changed-tip refusal, resolves and checks each file, replays and lands again; verifier findings return to responsible role.
- Boundary reachability: The full deployment ships and links landing and review skills and their executable Board/land commands.
- Why this is / is not agent-owned: Agent resolves substantive conflicting code versions; mutual exclusion itself is only fixed enforcement.
- Evidence: [mishmeret/skills/mishmeret-landing/SKILL.md](https://github.com/esafern/mishmeret/blob/b7dd451c4cd2f6df96aa636a61e7f8afc7980730/mishmeret/skills/mishmeret-landing/SKILL.md#L10-L37), [mishmeret/land.py](https://github.com/esafern/mishmeret/blob/b7dd451c4cd2f6df96aa636a61e7f8afc7980730/mishmeret/land.py#L394-L451), [mishmeret/board.py](https://github.com/esafern/mishmeret/blob/b7dd451c4cd2f6df96aa636a61e7f8afc7980730/mishmeret/board.py#L346-L379), [mishmeret/skills/mishmeret-review/SKILL.md](https://github.com/esafern/mishmeret/blob/b7dd451c4cd2f6df96aa636a61e7f8afc7980730/mishmeret/skills/mishmeret-review/SKILL.md#L25-L30)
- Caveats: Restricted to common-project worktree/landing coordination; no autonomous policy exception credited.
- Basis: structural
- Confidence: medium

- Distinct S1 units: Separate role sessions with their own worktree and assigned implementation or maintenance responsibilities.
- Inter-S1 disturbance: Concurrent edits and landings can conflict or invalidate a prior main tip.
- Attenuating coordination relation: Session-specific hold and main lock serialize integration; role resolves conflicting replays and verifier checks the resulting round.
- Feedback into subsequent S1 behaviour: Specific conflicting files or moved-tip refusal returns to landing role; it reconciles changes and retries under current main.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The feedback directly corrects incompatible changes by separate role worktrees to the same project.

## S3 — Inside-and-now control

- State: P
- Function: Govern current project-wide work and resolve cross-role commitments or blockers through a human reviewer.
- Disturbance / variety regulated: Open pieces, role dependencies, outstanding findings and decisions can obstruct delivery.
- Decisive decision or feedback right: Decide among role-proposed options concerning current work, scope and release; authorize departures from lanes.
- Decision owner: Human project reviewer as parent.
- Supporting / enforcement mechanisms: Whole-project status-report skill, Board role corners and plans, durable questions with options/recommendation, answer delivery and wake.
- Closure path: Human answer recorded on Board returns to waiting role; next work/start follows decision; owner authorizes push or explicit lane exception.
- Boundary reachability: Full deployment exposes Board and status-report skill, and on-call watch responds to answers.
- Why this is / is not agent-owned: Role agents propose and report, but the project reviewer decides material cross-role commitments; fixed budget notices and holds do not establish agent S3.
- Evidence: [mishmeret/skills/mishmeret-status-report/SKILL.md](https://github.com/esafern/mishmeret/blob/b7dd451c4cd2f6df96aa636a61e7f8afc7980730/mishmeret/skills/mishmeret-status-report/SKILL.md#L9-L38), [mishmeret/board.py](https://github.com/esafern/mishmeret/blob/b7dd451c4cd2f6df96aa636a61e7f8afc7980730/mishmeret/board.py#L137-L181), [mishmeret/board.py](https://github.com/esafern/mishmeret/blob/b7dd451c4cd2f6df96aa636a61e7f8afc7980730/mishmeret/board.py#L409-L470), [README.md](https://github.com/esafern/mishmeret/blob/b7dd451c4cd2f6df96aa636a61e7f8afc7980730/README.md#L391-L411), [mishmeret/skills/mishmeret-landing/SKILL.md](https://github.com/esafern/mishmeret/blob/b7dd451c4cd2f6df96aa636a61e7f8afc7980730/mishmeret/skills/mishmeret-landing/SKILL.md#L20-L21), [LESSONS.md](https://github.com/esafern/mishmeret/blob/b7dd451c4cd2f6df96aa636a61e7f8afc7980730/LESSONS.md#L281-L287)
- Caveats: Narrow to configured parent review mode, not a fully autonomous lead.
- Basis: structural
- Confidence: medium

- Whole-system current view: Status-report combines every role's state, open findings, pieces, waits, branch/worktree counts and Board decisions.
- Current-control decision scope: Reviewer answers project-level options, releases waiting roles and authorizes consequential current changes and delivery.

## S3* — Complementary audit

- State: A
- Function: Challenge builder's plan and final-build claims with independently read actual artifacts, records and reproduced cases.
- Disturbance / variety regulated: Builder may report a passing result, nonexistent case or incomplete coverage.
- Decisive decision or feedback right: Verifier selects probes and judges findings independently; returns evidence rather than fixing the artifact.
- Decision owner: Separate configured verifier model.
- Supporting / enforcement mechanisms: Shipped review skill, exact final commit copy, real record counts, gate re-run, mutation procedures and Board messages.
- Closure path: Findings go to their owner for correction; plan readiness and final round reviewed before delivery; verifier does not implement fixes.
- Boundary reachability: Review skill is shipped and linked before launch; non-verifier invocation sends request to verifier instead.
- Why this is / is not agent-owned: Verifier selects substantive independent probes and verdicts, including case existence and raw record claims, beyond ordinary builder test reporting.
- Evidence: [mishmeret/skills/mishmeret-review/SKILL.md](https://github.com/esafern/mishmeret/blob/b7dd451c4cd2f6df96aa636a61e7f8afc7980730/mishmeret/skills/mishmeret-review/SKILL.md#L10-L41), [mishmeret/skills/mishmeret-review/SKILL.md](https://github.com/esafern/mishmeret/blob/b7dd451c4cd2f6df96aa636a61e7f8afc7980730/mishmeret/skills/mishmeret-review/SKILL.md#L44-L72), [mishmeret/skills/mishmeret-review/SKILL.md](https://github.com/esafern/mishmeret/blob/b7dd451c4cd2f6df96aa636a61e7f8afc7980730/mishmeret/skills/mishmeret-review/SKILL.md#L74-L117), [mishmeret/skills/mishmeret-landing/SKILL.md](https://github.com/esafern/mishmeret/blob/b7dd451c4cd2f6df96aa636a61e7f8afc7980730/mishmeret/skills/mishmeret-landing/SKILL.md#L35-L37), [mishmeret/link_skills.py](https://github.com/esafern/mishmeret/blob/b7dd451c4cd2f6df96aa636a61e7f8afc7980730/mishmeret/link_skills.py#L23-L34)
- Caveats: Role independence is procedural, not hardened isolation from the same OS user.
- Basis: structural
- Confidence: medium

- Claim being audited: Builder's actual case, counts, coverage and final build correctness.
- Ordinary reporting path: Builder plan, stated measures and test/landing report.
- Complementary access path: Verifier reads exact committed plan, makes separate pinned copy, reruns real case/measure and checks whole record rather than author prose.
- Independence boundary: Only configured verifier runs review; author worktree is excluded, verifier does not fix findings, architect and verifier read independently before folding results.
- Who acts on findings: Responsible role corrects and returns round; reviewer receives not-to-build or readiness verdict.

## S4 — Outside-and-then intelligence

- State: —
- Function: No materially complete prospective adaptation decision loop established in the shipped team process.
- Disturbance / variety regulated: External expiry, new pins, cross-project requests and changing workload are observed.
- Decisive decision or feedback right: No evidenced actor selects future capability alternatives from an external forecast and closes the adaptation loop.
- Decision owner: Not established.
- Supporting / enforcement mechanisms: Expiry calendar, learned on-call interval, pin migration and status estimates.
- Closure path: Expiry date reread and pin update procedure support maintenance; no distinct prospective capability selection is established.
- Why this is / is not agent-owned: Calendar reminders and deterministic demand statistics do not select an adaptive policy; verified pin migration applies a chosen version without demonstrating a distinct prospective decision.
- Evidence: [mishmeret/expiring.py](https://github.com/esafern/mishmeret/blob/b7dd451c4cd2f6df96aa636a61e7f8afc7980730/mishmeret/expiring.py#L1-L20), [mishmeret/board.py](https://github.com/esafern/mishmeret/blob/b7dd451c4cd2f6df96aa636a61e7f8afc7980730/mishmeret/board.py#L702-L733), [README.md](https://github.com/esafern/mishmeret/blob/b7dd451c4cd2f6df96aa636a61e7f8afc7980730/README.md#L391-L430), [mishmeret/skills/mishmeret-push-and-pin/SKILL.md](https://github.com/esafern/mishmeret/blob/b7dd451c4cd2f6df96aa636a61e7f8afc7980730/mishmeret/skills/mishmeret-push-and-pin/SKILL.md#L16-L38)
- Caveats: Bounded to the reusable distribution, not repository maintainers' own redesign.
- Basis: structural
- Confidence: medium

### Absence scope

- Surfaces inspected: Expiry feed, on-call means, external-project requests, status estimates, push-and-pin and review skills.
- Plausible first-party paths checked: External sensing and future decision alternatives; agent or parent selection of adaptation and return into operational capability.
- Why no material first-party path remains: Expiry and historical mean automate monitoring/availability, external messages are work requests, and pin procedures execute a selected change; no explicit prospective strategy/capability decision beyond these maintenance paths.

## S5 — Policy and identity

- State: —
- Function: No explicit ultimate-policy adjudication loop established.
- Disturbance / variety regulated: Role policy or project purpose could conflict with current operational needs.
- Decisive decision or feedback right: No distinct identity-level choice or governing policy dispute path supplied.
- Decision owner: Not established.
- Supporting / enforcement mechanisms: Pinned config, role/ref guard, lessons, owner Board and lane exceptions.
- Closure path: These enforce current policy and convey current decisions; no demonstrated identity-level issue-to-authority-to-runtime process.
- Why this is / is not agent-owned: A legitimate human project reviewer is present, but ordinary lane exceptions and release approval do not establish ultimate policy governance.
- Evidence: [README.md](https://github.com/esafern/mishmeret/blob/b7dd451c4cd2f6df96aa636a61e7f8afc7980730/README.md#L147-L204), [README.md](https://github.com/esafern/mishmeret/blob/b7dd451c4cd2f6df96aa636a61e7f8afc7980730/README.md#L48-L75), [mishmeret/skills/mishmeret-landing/SKILL.md](https://github.com/esafern/mishmeret/blob/b7dd451c4cd2f6df96aa636a61e7f8afc7980730/mishmeret/skills/mishmeret-landing/SKILL.md#L20-L21), [LESSONS.md](https://github.com/esafern/mishmeret/blob/b7dd451c4cd2f6df96aa636a61e7f8afc7980730/LESSONS.md#L274-L287), [mishmeret/skills/mishmeret-push-and-pin/SKILL.md](https://github.com/esafern/mishmeret/blob/b7dd451c4cd2f6df96aa636a61e7f8afc7980730/mishmeret/skills/mishmeret-push-and-pin/SKILL.md#L16-L38)
- Caveats: Project-specific governance and maintainers' internal design notes excluded.
- Basis: structural
- Confidence: medium

### Absence scope

- Surfaces inspected: Project configuration, shipped review/landing/pin skills, Board questions, lessons and role guards.
- Plausible first-party paths checked: Reserved ultimate-purpose conflicts, explicit policy precedence or revision with binding feedback to runtime.
- Why no material first-party path remains: The reviewed paths implement configured authority, project work choices and pinned changes, but do not prescribe a distinct ultimate-policy adjudication for the reusable harness.

## Recursion

Distinct roles are nested operating cells, not demonstrated complete viable systems. Cross-project messages remain external requests.

## Variety and escalation

Role and reference guards constrain action, landing holds and conflict recovery coordinate common source, independent verification challenges claims, and Board answers return parent decisions to waiting roles.

## Evidence gaps

Static pinned source only. No live Claude/pi deployment, integration execution or independent semantic audit. Full team configuration is required for credited positive team functions. Guard is not a security sandbox; external runner and platform constraints remain.
