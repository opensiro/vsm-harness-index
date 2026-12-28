---
harness_id: gameright
project_name: GameRight
repository: https://github.com/ViraXVespa/GameRight
review_ref: 8f9a7ab348542f5cda8a2479cb6488cc8b1f3489
reviewed_at: 2026-12-08
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: excluded-no-agentic-vsm
autonomy_s1: —
autonomy_s2: —
autonomy_s3: —
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---

# GameRight

## Review boundary

- System in focus: The installed GameRight 0.1.x game-development toolsets and their standard CLI/generated tool definitions.
- Purpose and identity: Supply efficient project lookup, proof, evidence, documentation and game-production commands to an external caller.
- Relevant environment: Game repositories, project files and logs, Godot or generic toolchains, and human or external agent callers.
- Standard-distribution boundary: Core CLI and command registry, optional first-party command packages and metapackage, and generated protocol definitions.
- Credited operating / distribution surfaces: `gameright`/`gr` command dispatch, first-party discovery, proof, session summaries and design/tooling commands.
- Adjacent first-party surfaces excluded from ownership: External coding agent/benchmark hub, example game, downstream game drivers, maintainers and release CI.
- First-party operating / deployment modes considered: Core-only, generic toolset subset, all/Godot packages and externally consumed tool definitions.
- Recursion level: One installed tool suite invoked against one game project.
- Reviewed revision: 8f9a7ab348542f5cda8a2479cb6488cc8b1f3489
- Observation date: 2026-12-08
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The core constructs a registry from installed entry points, builds a CLI parser and invokes one handler selected by the caller. A result contract provides machine-readable statuses and overflows into command logs. Toolsets implement source queries, checks and production assists. Generated tool metadata describes external callable operations. The benchmark documentation separates agent dispatch from the suite. [README.md](https://github.com/ViraXVespa/GameRight/blob/8f9a7ab348542f5cda8a2479cb6488cc8b1f3489/README.md#L1-L76), [packages/gameright-core/src/gameright/core/cli.py](https://github.com/ViraXVespa/GameRight/blob/8f9a7ab348542f5cda8a2479cb6488cc8b1f3489/packages/gameright-core/src/gameright/core/cli.py#L93-L129), [packages/gameright-core/src/gameright/core/registry.py](https://github.com/ViraXVespa/GameRight/blob/8f9a7ab348542f5cda8a2479cb6488cc8b1f3489/packages/gameright-core/src/gameright/core/registry.py#L133-L173), [generated/mcp_tools.json](https://github.com/ViraXVespa/GameRight/blob/8f9a7ab348542f5cda8a2479cb6488cc8b1f3489/generated/mcp_tools.json), [benchmarks/runner/runner.py](https://github.com/ViraXVespa/GameRight/blob/8f9a7ab348542f5cda8a2479cb6488cc8b1f3489/benchmarks/runner/runner.py#L1-L15)

## Operational model

Canonical disposition: exclude from the agentic VSM corpus. GameRight commands do useful work and return evidence. The external user or coding agent owns which commands run, how to use their evidence and whether to perform further work. The frozen distribution contains no native agent decision/action loop at that boundary.

## S1 — Operations

- State: —
- Function: Perform bounded lookups, checks and authored actions inside individually invoked commands.
- Disturbance / variety regulated: Missing files, different game engines, tool availability and caller-supplied parameters.
- Decisive decision or feedback right: Choose the next game-development action and judge its tool observations.
- Decision owner: The human or external agent caller selects operations.
- Supporting / enforcement mechanisms: Federated registry, parser, first-party handlers, tool definitions and result/log contract.
- Closure path: One command returns a result and exits; the caller decides how to act next.
- Boundary reachability: CLI usage, installed packages, generated tool definitions and benchmark runner checked.
- Why this is / is not agent-owned: The shell/registry path calls the selected handler directly; no first-party agent takes over subsequent work.
- Evidence: [README.md](https://github.com/ViraXVespa/GameRight/blob/8f9a7ab348542f5cda8a2479cb6488cc8b1f3489/README.md#L115-L159), [packages/gameright-core/src/gameright/core/cli.py](https://github.com/ViraXVespa/GameRight/blob/8f9a7ab348542f5cda8a2479cb6488cc8b1f3489/packages/gameright-core/src/gameright/core/cli.py#L93-L129), [packages/gameright-core/src/gameright/core/registry.py](https://github.com/ViraXVespa/GameRight/blob/8f9a7ab348542f5cda8a2479cb6488cc8b1f3489/packages/gameright-core/src/gameright/core/registry.py#L133-L173), [benchmarks/runner/runner.py](https://github.com/ViraXVespa/GameRight/blob/8f9a7ab348542f5cda8a2479cb6488cc8b1f3489/benchmarks/runner/runner.py#L1-L15)
- Basis: structural
- Confidence: high
- Caveats: With an external agent, the suite can be part of a larger assessed harness.

### Absence scope

- Surfaces inspected: CLI parser/entry point, builtin registry, toolset packages, generated tool list and benchmark runner.
- Plausible first-party paths checked: Native planner or tool-loop dispatch, session follow-up from proof, and benchmark model control.
- Why no material first-party path remains: The shipped CLI is command-in/command-out. Summaries read run artifacts; benchmark model dispatch belongs to its external hub.

## S2 — Coordination

- State: —
- Function: No regulation among independent GameRight operating agents.
- Disturbance / variety regulated: Potential interference among tools or project edits by separate callers.
- Decisive decision or feedback right: No first-party inter-S1 mutual adjustment or arbitration.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Command registry, proof and explicit inputs.
- Closure path: Commands act and return on caller initiation.
- Boundary reachability: Registry and callable tool boundaries inspected.
- Why this is / is not agent-owned: Tool groups package commands; they do not own autonomous operational commitments.
- Evidence: [packages/gameright-core/src/gameright/core/registry.py](https://github.com/ViraXVespa/GameRight/blob/8f9a7ab348542f5cda8a2479cb6488cc8b1f3489/packages/gameright-core/src/gameright/core/registry.py), [packages/gameright-core/src/gameright/core/cli.py](https://github.com/ViraXVespa/GameRight/blob/8f9a7ab348542f5cda8a2479cb6488cc8b1f3489/packages/gameright-core/src/gameright/core/cli.py), [README.md](https://github.com/ViraXVespa/GameRight/blob/8f9a7ab348542f5cda8a2479cb6488cc8b1f3489/README.md#L45-L65)
- Basis: structural
- Confidence: high
- Caveats: Separate callers could coordinate their own work.

### Absence scope

- Surfaces inspected: Core federation and project-facing command groups.
- Plausible first-party paths checked: Conflict across handlers, between grouped commands and between concurrent callers.
- Why no material first-party path remains: The suite resolves command selection collisions at registry build and leaves runtime teamwork to the caller.

## S3 — Inside-and-now control

- State: —
- Function: No current-control actor over a whole collaborative run.
- Disturbance / variety regulated: Failed checks, unfinished work and varying resources.
- Decisive decision or feedback right: No run-wide discretionary resource or commitment decision.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Run log, summaries, proof gates and tool exit status.
- Closure path: A command returns evidence; caller handles all follow-up and priorities.
- Boundary reachability: CLI, session summary and proof surface traced.
- Why this is / is not agent-owned: Commands filter and report current evidence without making an organizational allocation.
- Evidence: [packages/gameright-core/src/gameright/core/session.py](https://github.com/ViraXVespa/GameRight/blob/8f9a7ab348542f5cda8a2479cb6488cc8b1f3489/packages/gameright-core/src/gameright/core/session.py), [packages/gameright-core/src/gameright/core/cli.py](https://github.com/ViraXVespa/GameRight/blob/8f9a7ab348542f5cda8a2479cb6488cc8b1f3489/packages/gameright-core/src/gameright/core/cli.py), [docs/prove.md](https://github.com/ViraXVespa/GameRight/blob/8f9a7ab348542f5cda8a2479cb6488cc8b1f3489/docs/prove.md)
- Basis: structural
- Confidence: high
- Caveats: Users may treat reports as input to their own regulatory loop.

### Absence scope

- Surfaces inspected: Session summaries, proof suite and command contract.
- Plausible first-party paths checked: Summary-to-commitment control, failure to a packaged operator control interface, and downstream enforcement.
- Why no material first-party path remains: No native managed work system accepts and enforces a whole-system returned decision.

## S3* — Complementary audit

- State: —
- Function: No complementary first-party organizational audit actor.
- Disturbance / variety regulated: Defects or inaccurate claims in game changes.
- Decisive decision or feedback right: Does a commanded proof/gate succeed on the selected artifact?
- Decision owner: Command rules make test verdicts; caller owns the resulting work decision.
- Supporting / enforcement mechanisms: Diff-driven checks, test runners, visual proof records and `RESULT` statuses.
- Closure path: Proof evidence is emitted to the caller, which owns disposition and correction.
- Boundary reachability: Proof toolsets and adjacent benchmarks inspected.
- Why this is / is not agent-owned: The suite provides audit evidence without pairing a separately owned operational and complementary audit loop.
- Evidence: [docs/prove.md](https://github.com/ViraXVespa/GameRight/blob/8f9a7ab348542f5cda8a2479cb6488cc8b1f3489/docs/prove.md), [packages/gameright-prove/src/gameright/prove/prove.py](https://github.com/ViraXVespa/GameRight/blob/8f9a7ab348542f5cda8a2479cb6488cc8b1f3489/packages/gameright-prove/src/gameright/prove/prove.py), [benchmarks/README.md](https://github.com/ViraXVespa/GameRight/blob/8f9a7ab348542f5cda8a2479cb6488cc8b1f3489/benchmarks/README.md)
- Basis: structural
- Confidence: high
- Caveats: Independent test execution can support audit in the external workflow.

### Absence scope

- Surfaces inspected: Proof umbrella, game gates, benchmark verification and operational logs.
- Plausible first-party paths checked: Proof of work against primary artifacts, independent benchmark evidence, and corrective ownership.
- Why no material first-party path remains: Checks and scripts are callable evidence tools. Agent decisions and remediation are owned outside the package.

## S4 — Outside-and-then intelligence

- State: —
- Function: No operational prospective adaptation loop.
- Disturbance / variety regulated: Changing engine requirements and tool ecosystem.
- Decisive decision or feedback right: No runtime judgment over future tool/mission options and adopted capability.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Plugin discovery, dependency diagnostics, docs and benchmark comparison.
- Closure path: A new install or package changes available commands; the caller authorizes the change externally.
- Boundary reachability: Registry and dependency/benchmark surfaces inspected.
- Why this is / is not agent-owned: The registry deterministically exposes installed packages.
- Evidence: [packages/gameright-core/src/gameright/core/registry.py](https://github.com/ViraXVespa/GameRight/blob/8f9a7ab348542f5cda8a2479cb6488cc8b1f3489/packages/gameright-core/src/gameright/core/registry.py#L133-L173), [packages/gameright-core/src/gameright/core/deps.py](https://github.com/ViraXVespa/GameRight/blob/8f9a7ab348542f5cda8a2479cb6488cc8b1f3489/packages/gameright-core/src/gameright/core/deps.py), [benchmarks/README.md](https://github.com/ViraXVespa/GameRight/blob/8f9a7ab348542f5cda8a2479cb6488cc8b1f3489/benchmarks/README.md)
- Basis: structural
- Confidence: high
- Caveats: Project adoption choices can be informed by benchmark reports.

### Absence scope

- Surfaces inspected: Entry points, dependency tooling, adoption docs and benchmark harness.
- Plausible first-party paths checked: Observed gaps leading to installed capability changes, and benchmark-driven promotion.
- Why no material first-party path remains: The suite lacks a packaged mechanism that turns these observations into prospective adaptation and applies the decision.

## S5 — Policy and identity

- State: —
- Function: No ultimate purpose or policy adjudication loop inside the suite.
- Disturbance / variety regulated: Tension over project conventions and intended changes.
- Decisive decision or feedback right: No identity-level decision flows to a legitimate product-run parent and back.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Adoption tiers, documented conventions and artifact validation.
- Closure path: Instructions and selected configuration bound individual commands.
- Boundary reachability: Docs and command surfaces examined.
- Why this is / is not agent-owned: Game/project owners choose mission and policy externally.
- Evidence: [README.md](https://github.com/ViraXVespa/GameRight/blob/8f9a7ab348542f5cda8a2479cb6488cc8b1f3489/README.md#L115-L159), [docs/adopting.md](https://github.com/ViraXVespa/GameRight/blob/8f9a7ab348542f5cda8a2479cb6488cc8b1f3489/docs/adopting.md), [packages/gameright-core/src/gameright/core/contract.py](https://github.com/ViraXVespa/GameRight/blob/8f9a7ab348542f5cda8a2479cb6488cc8b1f3489/packages/gameright-core/src/gameright/core/contract.py)
- Basis: structural
- Confidence: high
- Caveats: Repository maintainers govern releases outside the installed runtime.

### Absence scope

- Surfaces inspected: Adoption, package settings, CLI contract and benchmark controls.
- Plausible first-party paths checked: Project owner's full-adoption consent, command constraints and release governance.
- Why no material first-party path remains: Consent appears in instructions for external callers. The installed tools have no ultimate policy decision/feedback structure.

## Recursion

The packages are modular tool providers. They do not constitute nested agent organizations in the standard distribution.

## Variety and escalation

File/tool probes, output limits, and explicit proof results help the external caller handle technical variance.

## Evidence gaps

Source-first review at the pinned commit. No external game agents, benchmark hub, or provider were run. The finding is bounded to the published toolkit.

## TLDR

GameRight packages game-development lookup, proof and documentation as CLI commands and generated tool definitions. The game’s external coding agent or human selects commands and decides what to do with their results.
