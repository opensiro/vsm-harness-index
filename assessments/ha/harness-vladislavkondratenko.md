---
harness_id: harness-vladislavkondratenko
project_name: Harness (VladislavKondratenko)
repository: https://github.com/VladislavKondratenko/Harness
review_ref: cead71ed303ab9aa9e2a9d8554d0a817e5434bb8
reviewed_at: 2026-12-30
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.10
profile_version: 0.2.4
assessment_procedure_version: 0.3.10
status: excluded-no-agentic-vsm
autonomy_s1: —
autonomy_s2: —
autonomy_s3: —
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---

# Harness (VladislavKondratenko)

## Review boundary

- System in focus: The shared Harness rules distribution, module synchronizer and local reporting tools.
- Purpose and identity: Render, distribute and maintain versioned Claude Code guidance and checks across registered projects.
- Relevant environment: Project files/worktrees, an operator, optional external Claude Code and local history exports.
- Standard-distribution boundary: Core templates, Python CLI, local usage analysis, shipped gates and Claude Code role/skill definitions.
- Credited operating / distribution surfaces: Registry-driven status, diff, seed and apply, test rendering, and external-host guidance artifacts.
- Adjacent first-party surfaces excluded from ownership: Claude Code's model and tool loop, actual downstream project work, and private project registries or logs.
- First-party operating / deployment modes considered: Standalone CLI, generated Claude configuration, and the documented downstream sync/review/optimization workflows as integration surfaces.
- Recursion level: One distribution/toolkit. Connected project runtimes and their hosts have a separate operational boundary.
- Reviewed revision: cead71ed303ab9aa9e2a9d8554d0a817e5434bb8
- Observation date: 2026-12-30
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.10
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.10

## Repository architecture

The CLI resolves a project and renders selected modules with variables, classifies drift against a lock and applies eligible updates. Seed, test-render, gate and usage-report paths are separate. Markdown roles/skills describe workflows for a native host. [tools/harness.py](https://github.com/VladislavKondratenko/Harness/blob/cead71ed303ab9aa9e2a9d8554d0a817e5434bb8/tools/harness.py#L45-L193), [tools/harness.py](https://github.com/VladislavKondratenko/Harness/blob/cead71ed303ab9aa9e2a9d8554d0a817e5434bb8/tools/harness.py#L223-L287), [docs/harness-format.md](https://github.com/VladislavKondratenko/Harness/blob/cead71ed303ab9aa9e2a9d8554d0a817e5434bb8/docs/harness-format.md), [tools/session_usage.py](https://github.com/VladislavKondratenko/Harness/blob/cead71ed303ab9aa9e2a9d8554d0a817e5434bb8/tools/session_usage.py), [.claude/skills/harness-sync/SKILL.md](https://github.com/VladislavKondratenko/Harness/blob/cead71ed303ab9aa9e2a9d8554d0a817e5434bb8/.claude/skills/harness-sync/SKILL.md).

## Operational model

An operator invokes a deterministic CLI or uses a configured host to follow instructions. The distribution controls file reconciliation and emits status. External Claude Code owns model choices and tools when a role is run.

## S1 — Operations

- State: —
- Function: Model-directed operational execution for a task.
- Disturbance / variety regulated: Project drift, updates and task-specific action choices.
- Decisive decision or feedback right: No integrated model decision → tool action → observation → next model decision exists in the assessed toolkit.
- Decision owner: The CLI applies deterministic commands. A separately installed Claude Code instance may independently execute the role recipes.
- Supporting / enforcement mechanisms: Template renderer, source/location registry, lock state, native role files and shell tooling.
- Closure path: CLI command → file reconciliation → printed report or exit status; the agentic response loop is owned by the native host.
- Boundary reachability: Checked README entry, complete CLI dispatch, sync helpers and the role/skill handoff.
- Why this is / is not agent-owned: The distribution packages concrete instructions and helpers, with no first-party model/client execution binding in its own CLI.
- Evidence: [README.md](https://github.com/VladislavKondratenko/Harness/blob/cead71ed303ab9aa9e2a9d8554d0a817e5434bb8/README.md#L1-L39), [tools/harness.py](https://github.com/VladislavKondratenko/Harness/blob/cead71ed303ab9aa9e2a9d8554d0a817e5434bb8/tools/harness.py#L245-L287), [.claude/skills/harness-sync/SKILL.md](https://github.com/VladislavKondratenko/Harness/blob/cead71ed303ab9aa9e2a9d8554d0a817e5434bb8/.claude/skills/harness-sync/SKILL.md), [.claude/agents/harness-syncer.md](https://github.com/VladislavKondratenko/Harness/blob/cead71ed303ab9aa9e2a9d8554d0a817e5434bb8/.claude/agents/harness-syncer.md)
- Basis: structural
- Confidence: high
- Caveats: Exclusion is scoped to the distribution, not a joined external-host deployment.

### Absence scope

- Surfaces inspected: [README.md](https://github.com/VladislavKondratenko/Harness/blob/cead71ed303ab9aa9e2a9d8554d0a817e5434bb8/README.md#L1-L39), [tools/harness.py](https://github.com/VladislavKondratenko/Harness/blob/cead71ed303ab9aa9e2a9d8554d0a817e5434bb8/tools/harness.py#L245-L287), [.claude/skills/harness-sync/SKILL.md](https://github.com/VladislavKondratenko/Harness/blob/cead71ed303ab9aa9e2a9d8554d0a817e5434bb8/.claude/skills/harness-sync/SKILL.md), [.claude/agents/harness-syncer.md](https://github.com/VladislavKondratenko/Harness/blob/cead71ed303ab9aa9e2a9d8554d0a817e5434bb8/.claude/agents/harness-syncer.md)
- Plausible first-party paths checked: Checked README entry, complete CLI dispatch, sync helpers and the role/skill handoff.
- Why no material first-party path remains: The distribution packages concrete instructions and helpers, with no first-party model/client execution binding in its own CLI.

## S2 — Coordination

- State: —
- Function: Stabilization between distinct operational units.
- Disturbance / variety regulated: Connected project worktrees may collide and parallel builds may contend.
- Decisive decision or feedback right: The exported recipe constrains overlap, with no native independent S1 coordination and feedback controller in the toolkit.
- Decision owner: External coordinator and operator select worktree and build order; CLI handles one prescribed dispatch.
- Supporting / enforcement mechanisms: Separate worktrees, lock-based drift states and instructions to avoid parallel builds.
- Closure path: External workers can report skipped files and gate results to their coordinator.
- Boundary reachability: Checked sync skill and compiled project orchestration, plus the CLI loop over project roots.
- Why this is / is not agent-owned: Isolation and handoff are real design features. Their inter-agent decision/feedback depends on the external runtime rather than shipped agent coordination.
- Evidence: [.claude/skills/harness-sync/SKILL.md](https://github.com/VladislavKondratenko/Harness/blob/cead71ed303ab9aa9e2a9d8554d0a817e5434bb8/.claude/skills/harness-sync/SKILL.md), [core/base/sync/docs/engineering/orchestration.md](https://github.com/VladislavKondratenko/Harness/blob/cead71ed303ab9aa9e2a9d8554d0a817e5434bb8/core/base/sync/docs/engineering/orchestration.md), [tools/harness.py](https://github.com/VladislavKondratenko/Harness/blob/cead71ed303ab9aa9e2a9d8554d0a817e5434bb8/tools/harness.py#L245-L271)
- Basis: structural
- Confidence: high
- Caveats: A specific integrated downstream operation could be assessed separately.

### Absence scope

- Surfaces inspected: [.claude/skills/harness-sync/SKILL.md](https://github.com/VladislavKondratenko/Harness/blob/cead71ed303ab9aa9e2a9d8554d0a817e5434bb8/.claude/skills/harness-sync/SKILL.md), [core/base/sync/docs/engineering/orchestration.md](https://github.com/VladislavKondratenko/Harness/blob/cead71ed303ab9aa9e2a9d8554d0a817e5434bb8/core/base/sync/docs/engineering/orchestration.md), [tools/harness.py](https://github.com/VladislavKondratenko/Harness/blob/cead71ed303ab9aa9e2a9d8554d0a817e5434bb8/tools/harness.py#L245-L271)
- Plausible first-party paths checked: Checked sync skill and compiled project orchestration, plus the CLI loop over project roots.
- Why no material first-party path remains: Isolation and handoff are real design features. Their inter-agent decision/feedback depends on the external runtime rather than shipped agent coordination.

## S3 — Inside-and-now control

- State: —
- Function: Current control of operations across targets.
- Disturbance / variety regulated: Targets may be stale, diverged or busy.
- Decisive decision or feedback right: The CLI supplies a current configuration view without an autonomous whole-system intervention or allocated decision channel.
- Decision owner: Operator authorizes rollout and external coordinator submits and reports work.
- Supporting / enforcement mechanisms: Status, diff, lock comparison and once-authorized apply.
- Closure path: Synchronization reconciles a selected configuration or stops on conflict.
- Boundary reachability: Checked multi-project status/diff/apply and sync consent/gate flow.
- Why this is / is not agent-owned: These surfaces provide configuration maintenance. Ongoing current resource/priority decisions over actual agent work live in the separate host.
- Evidence: [tools/harness.py](https://github.com/VladislavKondratenko/Harness/blob/cead71ed303ab9aa9e2a9d8554d0a817e5434bb8/tools/harness.py#L114-L193), [tools/harness.py](https://github.com/VladislavKondratenko/Harness/blob/cead71ed303ab9aa9e2a9d8554d0a817e5434bb8/tools/harness.py#L245-L271), [.claude/skills/harness-sync/SKILL.md](https://github.com/VladislavKondratenko/Harness/blob/cead71ed303ab9aa9e2a9d8554d0a817e5434bb8/.claude/skills/harness-sync/SKILL.md)
- Basis: structural
- Confidence: high
- Caveats: Human release decisions are documented for downstream repositories.

### Absence scope

- Surfaces inspected: [tools/harness.py](https://github.com/VladislavKondratenko/Harness/blob/cead71ed303ab9aa9e2a9d8554d0a817e5434bb8/tools/harness.py#L114-L193), [tools/harness.py](https://github.com/VladislavKondratenko/Harness/blob/cead71ed303ab9aa9e2a9d8554d0a817e5434bb8/tools/harness.py#L245-L271), [.claude/skills/harness-sync/SKILL.md](https://github.com/VladislavKondratenko/Harness/blob/cead71ed303ab9aa9e2a9d8554d0a817e5434bb8/.claude/skills/harness-sync/SKILL.md)
- Plausible first-party paths checked: Checked multi-project status/diff/apply and sync consent/gate flow.
- Why no material first-party path remains: These surfaces provide configuration maintenance. Ongoing current resource/priority decisions over actual agent work live in the separate host.

## S3* — Complementary audit

- State: —
- Function: Complementary audit of operational claims.
- Disturbance / variety regulated: A report may miss stale rules, contradictory guidance, or misused capabilities.
- Decisive decision or feedback right: No audit judgment owner and control return are wired into the shipped toolkit runtime.
- Decision owner: Native-host auditor/reviewer can judge artifacts. Local analyzer computes usage from supplied logs.
- Supporting / enforcement mechanisms: Read-only role brief, after-gate review instructions and session usage reports.
- Closure path: Recipes instruct a host to use findings for fixes. The CLI itself has no audited operational control loop to receive them.
- Boundary reachability: Checked native reviewer skill, auditor role, log collector and post-gate findings.
- Why this is / is not agent-owned: The repository supplies an artifact-oriented audit procedure. Its autonomous actor and operating/control boundary are owned by the external configured host.
- Evidence: [.claude/agents/harness-auditor.md](https://github.com/VladislavKondratenko/Harness/blob/cead71ed303ab9aa9e2a9d8554d0a817e5434bb8/.claude/agents/harness-auditor.md), [core/base/sync/dot-claude/skills/@@prefix@@-review/SKILL.md](https://github.com/VladislavKondratenko/Harness/blob/cead71ed303ab9aa9e2a9d8554d0a817e5434bb8/core/base/sync/dot-claude/skills/@@prefix@@-review/SKILL.md), [tools/session_usage.py](https://github.com/VladislavKondratenko/Harness/blob/cead71ed303ab9aa9e2a9d8554d0a817e5434bb8/tools/session_usage.py)
- Basis: structural
- Confidence: high
- Caveats: Fixture tests corroborate usage aggregation, not live reviewer independence.

### Absence scope

- Surfaces inspected: [.claude/agents/harness-auditor.md](https://github.com/VladislavKondratenko/Harness/blob/cead71ed303ab9aa9e2a9d8554d0a817e5434bb8/.claude/agents/harness-auditor.md), [core/base/sync/dot-claude/skills/@@prefix@@-review/SKILL.md](https://github.com/VladislavKondratenko/Harness/blob/cead71ed303ab9aa9e2a9d8554d0a817e5434bb8/core/base/sync/dot-claude/skills/@@prefix@@-review/SKILL.md), [tools/session_usage.py](https://github.com/VladislavKondratenko/Harness/blob/cead71ed303ab9aa9e2a9d8554d0a817e5434bb8/tools/session_usage.py)
- Plausible first-party paths checked: Checked native reviewer skill, auditor role, log collector and post-gate findings.
- Why no material first-party path remains: The repository supplies an artifact-oriented audit procedure. Its autonomous actor and operating/control boundary are owned by the external configured host.

## S4 — Outside-and-then intelligence

- State: —
- Function: Prospective externally-informed adaptation of capability.
- Disturbance / variety regulated: Repeated downstream problems or unused capabilities can prompt rule changes.
- Decisive decision or feedback right: No in-distribution actor develops options for prospective system capability and returns its decision to ongoing operations.
- Decision owner: Maintainer or external host compares reports and chooses which rules to edit.
- Supporting / enforcement mechanisms: News/drift reporting, usage metrics and optimization/collection recipes.
- Closure path: Approved changes can be rendered into downstream projects in a subsequent operator/host run.
- Boundary reachability: Checked optimization, collection, session usage and sync return paths.
- Why this is / is not agent-owned: The tools provide inputs and deterministic distribution. Option generation and governing adaptation decisions occur in an adjacent configured operation.
- Evidence: [.claude/skills/harness-optimize/SKILL.md](https://github.com/VladislavKondratenko/Harness/blob/cead71ed303ab9aa9e2a9d8554d0a817e5434bb8/.claude/skills/harness-optimize/SKILL.md), [.claude/skills/harness-collect/SKILL.md](https://github.com/VladislavKondratenko/Harness/blob/cead71ed303ab9aa9e2a9d8554d0a817e5434bb8/.claude/skills/harness-collect/SKILL.md), [tools/session_usage.py](https://github.com/VladislavKondratenko/Harness/blob/cead71ed303ab9aa9e2a9d8554d0a817e5434bb8/tools/session_usage.py), [tools/harness.py](https://github.com/VladislavKondratenko/Harness/blob/cead71ed303ab9aa9e2a9d8554d0a817e5434bb8/tools/harness.py#L183-L201)
- Basis: structural
- Confidence: high
- Caveats: This boundary does not deny an organization can use those reports for adaptation.

### Absence scope

- Surfaces inspected: [.claude/skills/harness-optimize/SKILL.md](https://github.com/VladislavKondratenko/Harness/blob/cead71ed303ab9aa9e2a9d8554d0a817e5434bb8/.claude/skills/harness-optimize/SKILL.md), [.claude/skills/harness-collect/SKILL.md](https://github.com/VladislavKondratenko/Harness/blob/cead71ed303ab9aa9e2a9d8554d0a817e5434bb8/.claude/skills/harness-collect/SKILL.md), [tools/session_usage.py](https://github.com/VladislavKondratenko/Harness/blob/cead71ed303ab9aa9e2a9d8554d0a817e5434bb8/tools/session_usage.py), [tools/harness.py](https://github.com/VladislavKondratenko/Harness/blob/cead71ed303ab9aa9e2a9d8554d0a817e5434bb8/tools/harness.py#L183-L201)
- Plausible first-party paths checked: Checked optimization, collection, session usage and sync return paths.
- Why no material first-party path remains: The tools provide inputs and deterministic distribution. Option generation and governing adaptation decisions occur in an adjacent configured operation.

## S5 — Policy and identity

- State: —
- Function: Ultimate identity and policy decision of the toolkit.
- Disturbance / variety regulated: A core rule and a downstream supplement can disagree.
- Decisive decision or feedback right: No operative identity/ultimate policy settlement loop beyond static authoring and operator input.
- Decision owner: Maintainers and project owners edit their scopes and authorize disposition.
- Supporting / enforcement mechanisms: Rule precedence, managed-file lock and explicit take-core or host consent.
- Closure path: Approved edits flow through deterministic rendering and synchronization.
- Boundary reachability: Checked format precedence, conflict handling and scope of host rollout consent.
- Why this is / is not agent-owned: The repository records authorization and precedence but does not bind an identity-level question, accountable deciding actor, and return inside its operating runtime.
- Evidence: [docs/harness-format.md](https://github.com/VladislavKondratenko/Harness/blob/cead71ed303ab9aa9e2a9d8554d0a817e5434bb8/docs/harness-format.md), [tools/harness.py](https://github.com/VladislavKondratenko/Harness/blob/cead71ed303ab9aa9e2a9d8554d0a817e5434bb8/tools/harness.py#L114-L183), [.claude/skills/harness-collect/SKILL.md](https://github.com/VladislavKondratenko/Harness/blob/cead71ed303ab9aa9e2a9d8554d0a817e5434bb8/.claude/skills/harness-collect/SKILL.md), [.claude/skills/harness-sync/SKILL.md](https://github.com/VladislavKondratenko/Harness/blob/cead71ed303ab9aa9e2a9d8554d0a817e5434bb8/.claude/skills/harness-sync/SKILL.md)
- Basis: structural
- Confidence: high
- Caveats: Project governance is distinct from this CLI's behavior.

### Absence scope

- Surfaces inspected: [docs/harness-format.md](https://github.com/VladislavKondratenko/Harness/blob/cead71ed303ab9aa9e2a9d8554d0a817e5434bb8/docs/harness-format.md), [tools/harness.py](https://github.com/VladislavKondratenko/Harness/blob/cead71ed303ab9aa9e2a9d8554d0a817e5434bb8/tools/harness.py#L114-L183), [.claude/skills/harness-collect/SKILL.md](https://github.com/VladislavKondratenko/Harness/blob/cead71ed303ab9aa9e2a9d8554d0a817e5434bb8/.claude/skills/harness-collect/SKILL.md), [.claude/skills/harness-sync/SKILL.md](https://github.com/VladislavKondratenko/Harness/blob/cead71ed303ab9aa9e2a9d8554d0a817e5434bb8/.claude/skills/harness-sync/SKILL.md)
- Plausible first-party paths checked: Checked format precedence, conflict handling and scope of host rollout consent.
- Why no material first-party path remains: The repository records authorization and precedence but does not bind an identity-level question, accountable deciding actor, and return inside its operating runtime.

## Recursion

One distribution/toolkit. Connected project runtimes and their hosts have a separate operational boundary.

## Variety and escalation

The synchronizer detects unknown variables, uncommitted changes and project divergence, skips conflicting files, and returns a report. Recipes describe separate worktrees, review agents, user choices and convergence steps for the native host.

## Evidence gaps

Seventeen pinned native unittest cases passed: eleven synchronizer cases and six usage-log cases, using temporary or synthetic data. No live external coding session, private project log or registry was accessed.
