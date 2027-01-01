---
harness_id: agent-harness-markreveley
project_name: Agent Harness (markreveley)
repository: https://github.com/markreveley/agent-harness
review_ref: 08cea9ff970e822cd4112f5e5c8a7cfa2778bd2d
reviewed_at: 2027-01-01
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

# Agent Harness (markreveley)

## Review boundary

- System in focus: The repository's first-party trace collector, normalizer, reports and export CLI.
- Purpose and identity: Derive local operational traces from different coding runtimes' existing logs and make them inspectable.
- Relevant environment: Public fixture logs, operator-supplied log sources and optional user-invoked OTLP endpoint.
- Standard-distribution boundary: Tracked traces modules, CLI and repository-specific setup instructions. External Pi and Rex are separate runtime products.
- Credited operating / distribution surfaces: Standalone collect/import/build/report/show and optional export, plus documented integration with external tools.
- Adjacent first-party surfaces excluded from ownership: Agent/provider behavior in Pi, Rex and the other log-producing products. No personal logs were opened.
- First-party operating / deployment modes considered: Local fixture collector and CLI at the pin; reviewed operator-described Mac integration as its own external operating arrangement.
- Recursion level: One evidence transformation toolkit supporting multiple external agent sessions.
- Reviewed revision: 08cea9ff970e822cd4112f5e5c8a7cfa2778bd2d
- Observation date: 2027-01-01
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.10
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.10

## Repository architecture

The entry CLI copies logs, imports exports, builds a SQLite projection, and reports or exports traces. Reader implementations parse separate products' formats; the repository describes a Pi/Rex environment assembled by the operator. [bin/traces](https://github.com/markreveley/agent-harness/blob/08cea9ff970e822cd4112f5e5c8a7cfa2778bd2d/bin/traces), [traces/cli.py](https://github.com/markreveley/agent-harness/blob/08cea9ff970e822cd4112f5e5c8a7cfa2778bd2d/traces/cli.py#L66-L114), [traces/collect.py](https://github.com/markreveley/agent-harness/blob/08cea9ff970e822cd4112f5e5c8a7cfa2778bd2d/traces/collect.py), [traces/store.py](https://github.com/markreveley/agent-harness/blob/08cea9ff970e822cd4112f5e5c8a7cfa2778bd2d/traces/store.py#L154-L186), [traces/export.py](https://github.com/markreveley/agent-harness/blob/08cea9ff970e822cd4112f5e5c8a7cfa2778bd2d/traces/export.py), [README.md](https://github.com/markreveley/agent-harness/blob/08cea9ff970e822cd4112f5e5c8a7cfa2778bd2d/README.md#L1-L17).

## Operational model

An operator invokes deterministic commands to collect records and materialize spans. Reports describe what external agents already did. The code does not invoke those agents or send its findings into their action loop.

## S1 — Operations

- State: —
- Function: Model-directed task execution in a tool environment.
- Disturbance / variety regulated: Coding task and action/observation variety in external runtimes.
- Decisive decision or feedback right: No first-party model or tool loop in the trace program.
- Decision owner: Separate native agent runtimes own coding actions and inference; CLI is deterministic.
- Supporting / enforcement mechanisms: Collectors, readers, SQLite projection and reports.
- Closure path: External log → ingest/build → interpreted output to the operator.
- Boundary reachability: Checked tracked CLI dispatch, import/export, setup plan and first-party operator test report.
- Why this is / is not agent-owned: The shipped toolkit observes completed operations. Live provider and tool decisions run in separately installed Pi or other agents.
- Evidence: [README.md](https://github.com/markreveley/agent-harness/blob/08cea9ff970e822cd4112f5e5c8a7cfa2778bd2d/README.md#L1-L17), [bin/traces](https://github.com/markreveley/agent-harness/blob/08cea9ff970e822cd4112f5e5c8a7cfa2778bd2d/bin/traces), [traces/cli.py](https://github.com/markreveley/agent-harness/blob/08cea9ff970e822cd4112f5e5c8a7cfa2778bd2d/traces/cli.py#L66-L114), [md/governance/ARCHITECTURE.md](https://github.com/markreveley/agent-harness/blob/08cea9ff970e822cd4112f5e5c8a7cfa2778bd2d/md/governance/ARCHITECTURE.md#L34-L45), [md/tested/2026-12-30-2220-setup.md](https://github.com/markreveley/agent-harness/blob/08cea9ff970e822cd4112f5e5c8a7cfa2778bd2d/md/tested/2026-12-30-2220-setup.md)
- Basis: structural
- Confidence: high
- Caveats: The setup report corroborates an external Pi/Rex arrangement and is not an implementation of it in this repository.

### Absence scope

- Surfaces inspected: [README.md](https://github.com/markreveley/agent-harness/blob/08cea9ff970e822cd4112f5e5c8a7cfa2778bd2d/README.md#L1-L17), [bin/traces](https://github.com/markreveley/agent-harness/blob/08cea9ff970e822cd4112f5e5c8a7cfa2778bd2d/bin/traces), [traces/cli.py](https://github.com/markreveley/agent-harness/blob/08cea9ff970e822cd4112f5e5c8a7cfa2778bd2d/traces/cli.py#L66-L114), [md/governance/ARCHITECTURE.md](https://github.com/markreveley/agent-harness/blob/08cea9ff970e822cd4112f5e5c8a7cfa2778bd2d/md/governance/ARCHITECTURE.md#L34-L45), [md/tested/2026-12-30-2220-setup.md](https://github.com/markreveley/agent-harness/blob/08cea9ff970e822cd4112f5e5c8a7cfa2778bd2d/md/tested/2026-12-30-2220-setup.md)
- Plausible first-party paths checked: Checked tracked CLI dispatch, import/export, setup plan and first-party operator test report.
- Why no material first-party path remains: The shipped toolkit observes completed operations. Live provider and tool decisions run in separately installed Pi or other agents.

## S2 — Coordination

- State: —
- Function: Stabilization between distinct operational units.
- Disturbance / variety regulated: Multiple external agents may overlap or interfere.
- Decisive decision or feedback right: No in-distribution inter-agent coordination decision and feedback path.
- Decision owner: External operator and agent protocols own live interaction.
- Supporting / enforcement mechanisms: Trace identifiers, parent-child reconstruction and multiruntime display.
- Closure path: Grouping links recorded events after the fact. No result adjusts running units.
- Boundary reachability: Checked readers, parent inference and aggregate reporting.
- Why this is / is not agent-owned: A log hierarchy or joint query reconstructs evidence rather than regulating interaction among units.
- Evidence: [traces/store.py](https://github.com/markreveley/agent-harness/blob/08cea9ff970e822cd4112f5e5c8a7cfa2778bd2d/traces/store.py#L93-L153), [traces/report.py](https://github.com/markreveley/agent-harness/blob/08cea9ff970e822cd4112f5e5c8a7cfa2778bd2d/traces/report.py#L39-L106), [tests/test_traces.py](https://github.com/markreveley/agent-harness/blob/08cea9ff970e822cd4112f5e5c8a7cfa2778bd2d/tests/test_traces.py#L144-L166)
- Basis: structural
- Confidence: high
- Caveats: The documented local dashboard is an adjacent product.

### Absence scope

- Surfaces inspected: [traces/store.py](https://github.com/markreveley/agent-harness/blob/08cea9ff970e822cd4112f5e5c8a7cfa2778bd2d/traces/store.py#L93-L153), [traces/report.py](https://github.com/markreveley/agent-harness/blob/08cea9ff970e822cd4112f5e5c8a7cfa2778bd2d/traces/report.py#L39-L106), [tests/test_traces.py](https://github.com/markreveley/agent-harness/blob/08cea9ff970e822cd4112f5e5c8a7cfa2778bd2d/tests/test_traces.py#L144-L166)
- Plausible first-party paths checked: Checked readers, parent inference and aggregate reporting.
- Why no material first-party path remains: A log hierarchy or joint query reconstructs evidence rather than regulating interaction among units.

## S3 — Inside-and-now control

- State: —
- Function: Current control across active operations.
- Disturbance / variety regulated: Live priorities, permissions, and work commitments.
- Decisive decision or feedback right: No whole-system discretionary control and returned live decision in the toolkit.
- Decision owner: Operator and Rex own steering in the described setup.
- Supporting / enforcement mechanisms: Historic reports plus instructions for adjacent workload monitoring.
- Closure path: Reports end in terminal output/export. No handler changes live operations from results.
- Boundary reachability: Checked CLI commands, architecture assignment and current-state documentation.
- Why this is / is not agent-owned: The evidence library deliberately holds no live state or operative intervention channel.
- Evidence: [traces/cli.py](https://github.com/markreveley/agent-harness/blob/08cea9ff970e822cd4112f5e5c8a7cfa2778bd2d/traces/cli.py#L66-L106), [traces/report.py](https://github.com/markreveley/agent-harness/blob/08cea9ff970e822cd4112f5e5c8a7cfa2778bd2d/traces/report.py#L39-L106), [state.md](https://github.com/markreveley/agent-harness/blob/08cea9ff970e822cd4112f5e5c8a7cfa2778bd2d/state.md), [md/governance/ARCHITECTURE.md](https://github.com/markreveley/agent-harness/blob/08cea9ff970e822cd4112f5e5c8a7cfa2778bd2d/md/governance/ARCHITECTURE.md#L34-L45)
- Basis: structural
- Confidence: high
- Caveats: An operator may use reports for separate controls.

### Absence scope

- Surfaces inspected: [traces/cli.py](https://github.com/markreveley/agent-harness/blob/08cea9ff970e822cd4112f5e5c8a7cfa2778bd2d/traces/cli.py#L66-L106), [traces/report.py](https://github.com/markreveley/agent-harness/blob/08cea9ff970e822cd4112f5e5c8a7cfa2778bd2d/traces/report.py#L39-L106), [state.md](https://github.com/markreveley/agent-harness/blob/08cea9ff970e822cd4112f5e5c8a7cfa2778bd2d/state.md), [md/governance/ARCHITECTURE.md](https://github.com/markreveley/agent-harness/blob/08cea9ff970e822cd4112f5e5c8a7cfa2778bd2d/md/governance/ARCHITECTURE.md#L34-L45)
- Plausible first-party paths checked: Checked CLI commands, architecture assignment and current-state documentation.
- Why no material first-party path remains: The evidence library deliberately holds no live state or operative intervention channel.

## S3* — Complementary audit

- State: —
- Function: Complementary audit of an operational claim.
- Disturbance / variety regulated: A model's reported behavior may differ from logged actions.
- Decisive decision or feedback right: No operative audit verdict and control-return loop integrated in the trace program.
- Decision owner: Operator interprets reports; CLI derives spans from supplied records.
- Supporting / enforcement mechanisms: Alternate reading/normalization, reports and matched traces.
- Closure path: The CLI presents evidence for downstream interpretation. It cannot itself select and settle an audit or act on it.
- Boundary reachability: Checked the report, export and source-of-truth contract for independent access and feedback.
- Why this is / is not agent-owned: These tools can support audit, but no independently deciding reviewer and feedback to current control are bound here.
- Evidence: [traces/collect.py](https://github.com/markreveley/agent-harness/blob/08cea9ff970e822cd4112f5e5c8a7cfa2778bd2d/traces/collect.py), [traces/report.py](https://github.com/markreveley/agent-harness/blob/08cea9ff970e822cd4112f5e5c8a7cfa2778bd2d/traces/report.py), [traces/export.py](https://github.com/markreveley/agent-harness/blob/08cea9ff970e822cd4112f5e5c8a7cfa2778bd2d/traces/export.py), [openspec/specs/agent-traces/spec.md](https://github.com/markreveley/agent-harness/blob/08cea9ff970e822cd4112f5e5c8a7cfa2778bd2d/openspec/specs/agent-traces/spec.md), [state.md](https://github.com/markreveley/agent-harness/blob/08cea9ff970e822cd4112f5e5c8a7cfa2778bd2d/state.md)
- Basis: structural
- Confidence: high
- Caveats: No broader organizational audit is claimed.

### Absence scope

- Surfaces inspected: [traces/collect.py](https://github.com/markreveley/agent-harness/blob/08cea9ff970e822cd4112f5e5c8a7cfa2778bd2d/traces/collect.py), [traces/report.py](https://github.com/markreveley/agent-harness/blob/08cea9ff970e822cd4112f5e5c8a7cfa2778bd2d/traces/report.py), [traces/export.py](https://github.com/markreveley/agent-harness/blob/08cea9ff970e822cd4112f5e5c8a7cfa2778bd2d/traces/export.py), [openspec/specs/agent-traces/spec.md](https://github.com/markreveley/agent-harness/blob/08cea9ff970e822cd4112f5e5c8a7cfa2778bd2d/openspec/specs/agent-traces/spec.md), [state.md](https://github.com/markreveley/agent-harness/blob/08cea9ff970e822cd4112f5e5c8a7cfa2778bd2d/state.md)
- Plausible first-party paths checked: Checked the report, export and source-of-truth contract for independent access and feedback.
- Why no material first-party path remains: These tools can support audit, but no independently deciding reviewer and feedback to current control are bound here.

## S4 — Outside-and-then intelligence

- State: —
- Function: Prospective externally-informed capability adaptation.
- Disturbance / variety regulated: Reports may show slow tools, faults or changes in external logs.
- Decisive decision or feedback right: No prospective capability option decision and adoption in the executable program.
- Decision owner: Operator chooses any changes after reading reports.
- Supporting / enforcement mechanisms: Historical usage and proposed next operator work.
- Closure path: Reports inform planning outside the toolkit. No callback changes its execution or an agent's capabilities.
- Boundary reachability: Checked reporting and the documented learning plan.
- Why this is / is not agent-owned: Observed data and manual follow-up support future changes without a first-party agent-owned adaptation loop.
- Evidence: [traces/report.py](https://github.com/markreveley/agent-harness/blob/08cea9ff970e822cd4112f5e5c8a7cfa2778bd2d/traces/report.py#L39-L106), [next.md](https://github.com/markreveley/agent-harness/blob/08cea9ff970e822cd4112f5e5c8a7cfa2778bd2d/next.md), [state.md](https://github.com/markreveley/agent-harness/blob/08cea9ff970e822cd4112f5e5c8a7cfa2778bd2d/state.md), [md/plans/2026-12-30-rex-pi-setup/rex-pi-setup.md](https://github.com/markreveley/agent-harness/blob/08cea9ff970e822cd4112f5e5c8a7cfa2778bd2d/md/plans/2026-12-30-rex-pi-setup/rex-pi-setup.md)
- Basis: structural
- Confidence: high
- Caveats: Fixes reported by the maintainer are maintenance evidence.

### Absence scope

- Surfaces inspected: [traces/report.py](https://github.com/markreveley/agent-harness/blob/08cea9ff970e822cd4112f5e5c8a7cfa2778bd2d/traces/report.py#L39-L106), [next.md](https://github.com/markreveley/agent-harness/blob/08cea9ff970e822cd4112f5e5c8a7cfa2778bd2d/next.md), [state.md](https://github.com/markreveley/agent-harness/blob/08cea9ff970e822cd4112f5e5c8a7cfa2778bd2d/state.md), [md/plans/2026-12-30-rex-pi-setup/rex-pi-setup.md](https://github.com/markreveley/agent-harness/blob/08cea9ff970e822cd4112f5e5c8a7cfa2778bd2d/md/plans/2026-12-30-rex-pi-setup/rex-pi-setup.md)
- Plausible first-party paths checked: Checked reporting and the documented learning plan.
- Why no material first-party path remains: Observed data and manual follow-up support future changes without a first-party agent-owned adaptation loop.

## S5 — Policy and identity

- State: —
- Function: Ultimate identity and policy decision of the toolkit.
- Disturbance / variety regulated: Data sharing preferences could conflict with ordinary operation.
- Decisive decision or feedback right: No stateful ultimate-policy decision owner and return route.
- Decision owner: Operator chooses export flags or endpoint. Maintainers set policy defaults.
- Supporting / enforcement mechanisms: Explicit CLI export and content selection flags.
- Closure path: An option changes which current records are exported.
- Boundary reachability: Checked the configured flags, source record rule and exporter boundaries.
- Why this is / is not agent-owned: Export options enact operational preferences, without an operative policy-level resolution and adoption process.
- Evidence: [traces/cli.py](https://github.com/markreveley/agent-harness/blob/08cea9ff970e822cd4112f5e5c8a7cfa2778bd2d/traces/cli.py#L16-L43), [traces/cli.py](https://github.com/markreveley/agent-harness/blob/08cea9ff970e822cd4112f5e5c8a7cfa2778bd2d/traces/cli.py#L95-L106), [traces/export.py](https://github.com/markreveley/agent-harness/blob/08cea9ff970e822cd4112f5e5c8a7cfa2778bd2d/traces/export.py), [state.md](https://github.com/markreveley/agent-harness/blob/08cea9ff970e822cd4112f5e5c8a7cfa2778bd2d/state.md)
- Basis: structural
- Confidence: high
- Caveats: Affiliated agents have separate policies.

### Absence scope

- Surfaces inspected: [traces/cli.py](https://github.com/markreveley/agent-harness/blob/08cea9ff970e822cd4112f5e5c8a7cfa2778bd2d/traces/cli.py#L16-L43), [traces/cli.py](https://github.com/markreveley/agent-harness/blob/08cea9ff970e822cd4112f5e5c8a7cfa2778bd2d/traces/cli.py#L95-L106), [traces/export.py](https://github.com/markreveley/agent-harness/blob/08cea9ff970e822cd4112f5e5c8a7cfa2778bd2d/traces/export.py), [state.md](https://github.com/markreveley/agent-harness/blob/08cea9ff970e822cd4112f5e5c8a7cfa2778bd2d/state.md)
- Plausible first-party paths checked: Checked the configured flags, source record rule and exporter boundaries.
- Why no material first-party path remains: Export options enact operational preferences, without an operative policy-level resolution and adoption process.

## Recursion

One evidence transformation toolkit supporting multiple external agent sessions.

## Variety and escalation

File-copy and import logic preserve readable source records, scope sessions and avoid rebuilding duplicates. Export is invoked explicitly. Errors are surfaced to the caller. The documentation identifies the separation between live steering and historical evidence.

## Evidence gaps

Four pinned native tests passed with temporary homes/stores and synthetic or shipped fixture logs: single tool call, repeat build, subagent parent linkage and joint query over two sources. No operator data, live external agent, OTLP destination or private log was accessed. GitHub SPDX metadata is NOASSERTION.
