---
harness_id: jeito
project_name: jeito
repository: https://github.com/alehdezp/jeito
review_ref: e6f58bd673d5e48c6271ea9dca4473ea314ee413
reviewed_at: 2026-12-07
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: C
autonomy_s3: P
autonomy_s3_star: C
autonomy_s4: P
autonomy_s5: —
---

# jeito

## Review boundary

- System in focus: One supported jeito aggregate extension installation in a stock Pi coding-agent host, including its loaded skills and explicitly supported optional host adapters.
- Purpose and identity: Evidence-first coding through model-driven source inspection, controlled mutation, shell and tool execution, and persistent task intent.
- Relevant environment: User project source, tools, providers, external packages and operator.
- Standard-distribution boundary: Aggregate Pi package, launcher, first-party extensions, shipped skills and configuration/setup procedures. Pi supplies the underlying external model loop.
- Credited operating / distribution surfaces: Registered source and shell tools, guidepin and goal-management skill, host-specific delegation constructor and setup/verified-successor procedure.
- Adjacent first-party surfaces excluded from ownership: CI, development benchmarks, optional independently installed companion implementations and external host internals. No credit for their autonomous actors merely because recommended.
- First-party operating / deployment modes considered: Prepared aggregate package on stock Pi, explicit user-guided setup/reconfiguration, optional supported delegation adapters when separately installed.
- Recursion level: One installed coding harness and its current undertaking; host-managed teammates are conditional nested operational units.
- Reviewed revision: e6f58bd673d5e48c6271ea9dca4473ea314ee413
- Observation date: 2026-12-07
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The launcher locates and executes the external Pi CLI. The aggregate manifest registers first-party navigation, mutation, shell, context and recovery tools and skills. Codeweave registers read/edit/write/validation tools; shell exposes jobs and process control. Guidepin adds persistent guidance, and goal-management and subagent-mastery provide task and conditional delegation procedures. [package.json](https://github.com/alehdezp/jeito/blob/e6f58bd673d5e48c6271ea9dca4473ea314ee413/package.json#L26-L46), [bin/pi](https://github.com/alehdezp/jeito/blob/e6f58bd673d5e48c6271ea9dca4473ea314ee413/bin/pi#L95-L110), [extensions/codeweave-pi/index.ts](https://github.com/alehdezp/jeito/blob/e6f58bd673d5e48c6271ea9dca4473ea314ee413/extensions/codeweave-pi/index.ts#L789-L816), [extensions/shell/index.ts](https://github.com/alehdezp/jeito/blob/e6f58bd673d5e48c6271ea9dca4473ea314ee413/extensions/shell/index.ts#L2181-L2206), [extensions/guidepin/README.md](https://github.com/alehdezp/jeito/blob/e6f58bd673d5e48c6271ea9dca4473ea314ee413/extensions/guidepin/README.md), [skills/subagent-mastery/SKILL.md](https://github.com/alehdezp/jeito/blob/e6f58bd673d5e48c6271ea9dca4473ea314ee413/skills/subagent-mastery/SKILL.md#L36-L50)

## Operational model

The external Pi host runs the configured model; the installed suite supplies the actual read, edit and shell capabilities and returns their results. Delegated workers require separate host capability. The operator owns changes to consequential goal commitments and explicit host configuration. [extensions/codeweave-pi/src/tools/edit.ts](https://github.com/alehdezp/jeito/blob/e6f58bd673d5e48c6271ea9dca4473ea314ee413/extensions/codeweave-pi/src/tools/edit.ts#L561-L606), [extensions/guidepin/skills/goal-management/SKILL.md](https://github.com/alehdezp/jeito/blob/e6f58bd673d5e48c6271ea9dca4473ea314ee413/extensions/guidepin/skills/goal-management/SKILL.md#L26-L45), [skills/subagent-mastery/SKILL.md](https://github.com/alehdezp/jeito/blob/e6f58bd673d5e48c6271ea9dca4473ea314ee413/skills/subagent-mastery/SKILL.md#L36-L50), [skills/jeito-setup/SKILL.md](https://github.com/alehdezp/jeito/blob/e6f58bd673d5e48c6271ea9dca4473ea314ee413/skills/jeito-setup/SKILL.md#L12-L30)

## S1 — Operations

- State: A
- Function: Investigate and modify the project through model-selected source and shell operations.
- Disturbance / variety regulated: Changing source bytes, validation errors and tool outcomes.
- Decisive decision or feedback right: Choose the next source read, edit, shell action or task response.
- Decision owner: Configured model through the supported Pi extension interface.
- Supporting / enforcement mechanisms: Registered tools, hash-based edit preconditions, shell and job runtime; external Pi transports calls/results.
- Closure path: The model receives source/tool outcomes and selects subsequent operations, including retry on stale edit evidence.
- Boundary reachability: The aggregate manifest registers the first-party tools in the documented stock Pi host.
- Why this is / is not agent-owned: The host supplies execution of the model loop, but the model selects substantive work through jeito's shipped operational tools; no host-only metasystem credited.
- Evidence: [package.json](https://github.com/alehdezp/jeito/blob/e6f58bd673d5e48c6271ea9dca4473ea314ee413/package.json#L26-L46), [extensions/codeweave-pi/index.ts](https://github.com/alehdezp/jeito/blob/e6f58bd673d5e48c6271ea9dca4473ea314ee413/extensions/codeweave-pi/index.ts#L789-L816), [extensions/codeweave-pi/src/tools/edit.ts](https://github.com/alehdezp/jeito/blob/e6f58bd673d5e48c6271ea9dca4473ea314ee413/extensions/codeweave-pi/src/tools/edit.ts#L549-L572), [extensions/shell/index.ts](https://github.com/alehdezp/jeito/blob/e6f58bd673d5e48c6271ea9dca4473ea314ee413/extensions/shell/index.ts#L2181-L2206)
- Caveats: Requires external Pi and configured provider; no live execution.
- Basis: structural
- Confidence: medium

## S2 — Coordination

- State: C
- Function: Construct disjoint write zones and reconcile overlapping or stale teammate work.
- Disturbance / variety regulated: Parallel code writers can collide on shared source; late findings can conflict with current intent.
- Decisive decision or feedback right: Choose disjoint writable boundaries, host isolation and reconcile late returns before incorporation.
- Decision owner: First-party prescribed coordination procedure; operator/developer must supply supported host delegation capability and its actual closure.
- Supporting / enforcement mechanisms: Subagent-mastery skill, TeammateCapsule ledger, explicit disjoint zones and worktrees; shell loadout adds delegation-specific guidance.
- Closure path: The coordinator receives findings, validates current state, reconciles conflicts and updates the assigned branch/intent before further work.
- Boundary reachability: The aggregate installs subagent-mastery; shell integrates delegation guidance when host tools exist.
- Why this is / is not agent-owned: Specific coordination path is supplied, but execution/authority depends on externally composed Herdr or T3 host; no autonomous S2 closure claimed for stock-only mode.
- Evidence: [skills/subagent-mastery/SKILL.md](https://github.com/alehdezp/jeito/blob/e6f58bd673d5e48c6271ea9dca4473ea314ee413/skills/subagent-mastery/SKILL.md#L19-L50), [skills/subagent-mastery/SKILL.md](https://github.com/alehdezp/jeito/blob/e6f58bd673d5e48c6271ea9dca4473ea314ee413/skills/subagent-mastery/SKILL.md#L52-L96), [extensions/shell/index.ts](https://github.com/alehdezp/jeito/blob/e6f58bd673d5e48c6271ea9dca4473ea314ee413/extensions/shell/index.ts#L2043-L2062), [extensions/guidepin/skills/goal-management/SKILL.md](https://github.com/alehdezp/jeito/blob/e6f58bd673d5e48c6271ea9dca4473ea314ee413/extensions/guidepin/skills/goal-management/SKILL.md#L57-L61)
- Caveats: Conditional constructor, not native independent agent launcher.
- Basis: structural
- Confidence: medium

- Distinct S1 units: Separate zone-writing teammates, each assigned a distinct subtree/worktree.
- Inter-S1 disturbance: Concurrent edits to the same files or late findings inconsistent with updated parent intent.
- Attenuating coordination relation: Explicit disjoint write zones, host worktree isolation and coordinator reconciliation of late returns.
- Feedback into subsequent S1 behaviour: Teammate findings and current capsule/goal state determine the revised assignment or incorporation.
- Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation: The shipped skill specifically prescribes disjoint paths so parallel writers do not collide and reconciles stale results, not merely task routing.

## S3 — Inside-and-now control

- State: P
- Function: Govern current undertaking scope and commitments across its unresolved branches.
- Disturbance / variety regulated: Branch discovery can invalidate the agreed undertaking, scope or appetite.
- Decisive decision or feedback right: Decide whether a consequential revised commitment may replace the current one.
- Decision owner: User as parent authority over current undertaking.
- Supporting / enforcement mechanisms: Goal-management skill, goal/work/decision records, branch briefs and guidepin reminders.
- Closure path: A user-selected reframe or commitment updates the governing records and subsequent work; silence is not consent.
- Boundary reachability: The installed goal-management skill specifies the record ownership and return to later work.
- Why this is / is not agent-owned: The agent proposes and decomposes within scope; the parent authorizes consequential changes rather than merely approving individual tools.
- Evidence: [extensions/guidepin/skills/goal-management/SKILL.md](https://github.com/alehdezp/jeito/blob/e6f58bd673d5e48c6271ea9dca4473ea314ee413/extensions/guidepin/skills/goal-management/SKILL.md#L12-L45), [extensions/guidepin/skills/goal-management/SKILL.md](https://github.com/alehdezp/jeito/blob/e6f58bd673d5e48c6271ea9dca4473ea314ee413/extensions/guidepin/skills/goal-management/SKILL.md#L49-L61), [extensions/guidepin/README.md](https://github.com/alehdezp/jeito/blob/e6f58bd673d5e48c6271ea9dca4473ea314ee413/extensions/guidepin/README.md)
- Caveats: Limited to persistent undertaking mode, not a whole-fleet manager.
- Basis: structural
- Confidence: medium

- Whole-system current view: Goal owns selected undertaking/authority, work owns unresolved outcomes, decisions owns binding choices; together they represent current commitment at this recursion.
- Current-control decision scope: User may narrow, revise or reject consequential undertaking changes and boundaries; updated records govern later branches and resumption.

## S3* — Complementary audit

- State: C
- Function: Construct blind independent review of a builder's reported completion.
- Disturbance / variety regulated: Builder can report success or inherit confirmation bias while the actual artifact is wrong.
- Decisive decision or feedback right: Independent reviewer chooses defects against exact target and acceptance criteria; coordinator acts on evidence.
- Decision owner: First-party audit-specific procedure requiring separate host reviewer/model composition.
- Supporting / enforcement mechanisms: Subagent-mastery specifies cold zero-context reviewers, raw artifact/diff handles, omitted author commentary, exact verdict and defect evidence.
- Closure path: Parent inspects real diff/gate output and receives independent verdict for corrective decisions.
- Boundary reachability: The aggregate ships the skill and shell loadout supplies blind validation instructions for loaded delegation tools.
- Why this is / is not agent-owned: Independence and return are explicitly constructed but external reviewer execution is not supplied by stock-only jeito.
- Evidence: [skills/subagent-mastery/SKILL.md](https://github.com/alehdezp/jeito/blob/e6f58bd673d5e48c6271ea9dca4473ea314ee413/skills/subagent-mastery/SKILL.md#L11-L25), [skills/subagent-mastery/SKILL.md](https://github.com/alehdezp/jeito/blob/e6f58bd673d5e48c6271ea9dca4473ea314ee413/skills/subagent-mastery/SKILL.md#L99-L122), [extensions/shell/index.ts](https://github.com/alehdezp/jeito/blob/e6f58bd673d5e48c6271ea9dca4473ea314ee413/extensions/shell/index.ts#L2053-L2062)
- Caveats: No evidence of universally instantiated independent reviewer in the core package.
- Basis: structural
- Confidence: medium

- Claim being audited: Builder's claimed completion or implementation correctness.
- Ordinary reporting path: Builder's returned summary.
- Complementary access path: Cold reviewer receives original prompt and exact artifact/diff, without builder rationale; inspect real bytes and gate outputs.
- Independence boundary: Different fresh session or model family, no author hypotheses or prior reviews.
- Who acts on findings: Parent coordinator uses exact path/line defects and gate evidence to revise or correct work.

## S4 — Outside-and-then intelligence

- State: P
- Function: Select and prepare verified successor extension configuration for future harness operation.
- Disturbance / variety regulated: Changing upstream package/host contracts, prerequisites and compatibility.
- Decisive decision or feedback right: Approve selected package/extension scope or successor host configuration after evidence and preview.
- Decision owner: Local operator as legitimate parent of the installation.
- Supporting / enforcement mechanisms: Setup skill checks external host capabilities, active registration and current package contracts; previews exact change and rollback, prepares successor and verifies new launch.
- Closure path: Approved registration/configuration is applied to future launch and read back; loaded process is not falsely treated as reloaded.
- Boundary reachability: Aggregate explicitly registers setup skill and documents supported future-launch setup path.
- Why this is / is not agent-owned: The operator selects prospective capability and approves configuration; diagnostic agent prepares options.
- Evidence: [skills/jeito-setup/SKILL.md](https://github.com/alehdezp/jeito/blob/e6f58bd673d5e48c6271ea9dca4473ea314ee413/skills/jeito-setup/SKILL.md#L12-L30), [skills/jeito-setup/SKILL.md](https://github.com/alehdezp/jeito/blob/e6f58bd673d5e48c6271ea9dca4473ea314ee413/skills/jeito-setup/SKILL.md#L33-L62), [skills/jeito-setup/SKILL.md](https://github.com/alehdezp/jeito/blob/e6f58bd673d5e48c6271ea9dca4473ea314ee413/skills/jeito-setup/SKILL.md#L71-L108), [skills/jeito-upstream-sync/SKILL.md](https://github.com/alehdezp/jeito/blob/e6f58bd673d5e48c6271ea9dca4473ea314ee413/skills/jeito-upstream-sync/SKILL.md#L8-L46), [package.json](https://github.com/alehdezp/jeito/blob/e6f58bd673d5e48c6271ea9dca4473ea314ee413/package.json#L32-L46)
- Caveats: Narrow owner-selected installed-capability change. Companion fork maintenance is not credited as an autonomous loop.
- Basis: structural
- Confidence: medium

- External distinction: Observed host version/registration and current extension package contracts; upstream companion updates can be checked separately.
- Future / prospective distinction: Prepare and route a verified successor or changed extension configuration for future processes rather than patching live loaded code.
- Adaptation option generated: Selected aggregate or extension set, registration scope, prepared successor and rollback path.
- Path back into current capability / S3: Explicit approval of host-file change, preparation/registration, restart or new launch, and actual path verification.

## S5 — Policy and identity

- State: —
- Function: No distinct runtime ultimate-purpose adjudication supplied.
- Disturbance / variety regulated: Possible conflicts between coding identity and adaptation/current constraints.
- Decisive decision or feedback right: No separate ultimate-policy decision path established.
- Decision owner: Not established.
- Supporting / enforcement mechanisms: Versioned guidance, blocklist, goal scope and setup consent.
- Closure path: These govern tasks and settings, not a distinct identity-level issue return.
- Why this is / is not agent-owned: Operator authority over tasks and host configuration is not itself an ultimate-purpose mechanism.
- Evidence: [extensions/guidepin/skills/goal-management/SKILL.md](https://github.com/alehdezp/jeito/blob/e6f58bd673d5e48c6271ea9dca4473ea314ee413/extensions/guidepin/skills/goal-management/SKILL.md#L26-L45), [extensions/guidepin/README.md](https://github.com/alehdezp/jeito/blob/e6f58bd673d5e48c6271ea9dca4473ea314ee413/extensions/guidepin/README.md), [extensions/blocklist/index.ts](https://github.com/alehdezp/jeito/blob/e6f58bd673d5e48c6271ea9dca4473ea314ee413/extensions/blocklist/index.ts#L180-L200), [skills/jeito-setup/SKILL.md](https://github.com/alehdezp/jeito/blob/e6f58bd673d5e48c6271ea9dca4473ea314ee413/skills/jeito-setup/SKILL.md#L12-L30), [config/SYSTEM.md](https://github.com/alehdezp/jeito/blob/e6f58bd673d5e48c6271ea9dca4473ea314ee413/config/SYSTEM.md)
- Caveats: Bounded to installed harness, not maintainer governance.
- Basis: structural
- Confidence: medium

### Absence scope

- Surfaces inspected: Guidepin, goal records, setup procedure, system guidance and blocklist.
- Plausible first-party paths checked: Identity-level issue escalation, ultimate purpose change and return to runtime.
- Why no material first-party path remains: The reviewed paths set or revise task commitments and capability configuration, not an explicit identity-level choice or governing policy dispute.

## Recursion

Conditional delegated teammates are nested operational cells; no full recursive viable system established.

## Variety and escalation

Hash authority, tool failures, explicit scope and independent review constructors constrain variety. Recovery hooks and job controls enforce local constraints, not separate metasystem ownership by themselves.

## Evidence gaps

Static source review only; no live Pi/provider run, host delegation execution, or independent semantic review. S2 and S3* are conditional constructors. The required Pi host supplies model-loop machinery, not credited independent metasystem actors.
