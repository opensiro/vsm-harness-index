---
harness_id: aws-ai-pdlc-amazon-quick
project_name: AWS AI-PDLC (Amazon Quick)
repository: https://github.com/aws-samples/sample-AI-PDLC-using-AmazonQuick
review_ref: 0db571d7cf0d90fb2e808b5aeb6eceb84d03943d
reviewed_at: 2026-12-19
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

# AWS AI-PDLC (Amazon Quick)

## Review boundary

- System in focus: The repository's six Amazon Quick agent definitions and associated workflow contracts; not Amazon Quick itself.
- Purpose and identity: Guide human product teams from customer signals through requirements and prototype design.
- Relevant environment: Human product stakeholders, Quick workspace and connected enterprise sources; downstream engineering hosts.
- Standard-distribution boundary: JSON/Markdown instructions and static worked examples; Quick native agent picker, agent execution, tools, persistence and Kiro implementation remain external.
- Credited operating / distribution surfaces: Installable agent definitions, discovery/prioritize/working backwards/spec/design instructions, orchestrator protocol.
- Adjacent first-party surfaces excluded from ownership: Sample outputs, diagrams, external host execution/tool infrastructure and product-team decisions; no native code or runtime.
- First-party operating / deployment modes considered: Manual copy into Quick of five specialist and one orchestrator agents, interactive standalone and orchestrated headless generation.
- Recursion level: Repository-local method/definition package, not the composed Amazon Quick + product organization.
- Reviewed revision: 0db571d7cf0d90fb2e808b5aeb6eceb84d03943d
- Observation date: 2026-12-19
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The README explicitly says there is no runtime or application code to install. The full JSON is the installation source-of-truth. The orchestrator's prompt asks Quick to find named agents, read instructions, collect approvals, call start_task and read the returned artifact. Specialists ask Q&A or accept pre-filled briefs and instruct the external Quick runtime to save/upload. The documented example is a worked fictional product, not an instrumented runtime receipt. No host code or native feedback loop is shipped. [README.md](https://github.com/aws-samples/sample-AI-PDLC-using-AmazonQuick/blob/0db571d7cf0d90fb2e808b5aeb6eceb84d03943d/README.md); [agents/ai_pdlc_agents_full.json](https://github.com/aws-samples/sample-AI-PDLC-using-AmazonQuick/blob/0db571d7cf0d90fb2e808b5aeb6eceb84d03943d/agents/ai_pdlc_agents_full.json); [agents/orchestrator.md](https://github.com/aws-samples/sample-AI-PDLC-using-AmazonQuick/blob/0db571d7cf0d90fb2e808b5aeb6eceb84d03943d/agents/orchestrator.md); [docs/AI-PDLC-Overview.md](https://github.com/aws-samples/sample-AI-PDLC-using-AmazonQuick/blob/0db571d7cf0d90fb2e808b5aeb6eceb84d03943d/docs/AI-PDLC-Overview.md)

## Operational model

Human selects project and approves questions/routing/each gate; external Quick agent instances generate files using supplied prompt roles and host actions. The repository defines the process and artifact contracts, not an autonomous first-party action/observation loop. Excluded at this boundary, without denying agentic behavior of a configured Quick deployment.

## S1 — Operations

- State: —
- Function: No autonomous repository-owned operational agent loop.
- Disturbance / variety regulated: Product ambiguity, evidence synthesis and artifact generation.
- Decisive decision or feedback right: Interpret connected-source findings and decide substantive artifact output and next tool call.
- Decision owner: External Quick agent runtime; humans decide stage approval.
- Supporting / enforcement mechanisms: Definitions, headless delegation template and instructions to save/upload.
- Closure path: Host reads prompt, invokes its tools and generates artifact; external Quick receives feedback, not code distributed here.
- Why this is / is not agent-owned: Removing external Quick agents leaves six written instructions and examples, no executing decision/action loop.
- Evidence: [README.md](https://github.com/aws-samples/sample-AI-PDLC-using-AmazonQuick/blob/0db571d7cf0d90fb2e808b5aeb6eceb84d03943d/README.md); [agents/ai_pdlc_agents_full.json](https://github.com/aws-samples/sample-AI-PDLC-using-AmazonQuick/blob/0db571d7cf0d90fb2e808b5aeb6eceb84d03943d/agents/ai_pdlc_agents_full.json); [agents/orchestrator.md](https://github.com/aws-samples/sample-AI-PDLC-using-AmazonQuick/blob/0db571d7cf0d90fb2e808b5aeb6eceb84d03943d/agents/orchestrator.md); [agents/discovery.md](https://github.com/aws-samples/sample-AI-PDLC-using-AmazonQuick/blob/0db571d7cf0d90fb2e808b5aeb6eceb84d03943d/agents/discovery.md); [agents/spec_generator.md](https://github.com/aws-samples/sample-AI-PDLC-using-AmazonQuick/blob/0db571d7cf0d90fb2e808b5aeb6eceb84d03943d/agents/spec_generator.md)
- Basis: structural
- Confidence: high
- Caveats: Headless specialist tasks can be autonomous in Quick; that is a composed deployment, not native repository ownership.

### Absence scope

- Surfaces inspected: README.md, agents/ai_pdlc_agents_full.json, agents/orchestrator.md, agents/discovery.md, agents/spec_generator.md
- Plausible first-party paths checked: Manual specialist and orchestrator setup; headless mode, find/get/start_task and artifact return.
- Why no material first-party path remains: All action execution, observation and model recurrence require external Quick; the repository contains no native implementation.

## S2 — Coordination

- State: —
- Function: No first-party closed inter-S1 conflict regulation.
- Disturbance / variety regulated: Potential stage input disagreement and duplicate Q&A.
- Decisive decision or feedback right: Resolve interference and apply the result between operational units.
- Decision owner: Human gates and external orchestrator instruction consumer.
- Supporting / enforcement mechanisms: Seed context handoff, named-agent lookup and explicit skip-Q&A rule.
- Closure path: Stage results feed next phase only after human confirmation.
- Why this is / is not agent-owned: Sequential delegation and avoiding duplicated questions are not evidence of an autonomous first-party inter-S1 regulator.
- Evidence: [agents/orchestrator.md](https://github.com/aws-samples/sample-AI-PDLC-using-AmazonQuick/blob/0db571d7cf0d90fb2e808b5aeb6eceb84d03943d/agents/orchestrator.md); [agents/prioritize.md](https://github.com/aws-samples/sample-AI-PDLC-using-AmazonQuick/blob/0db571d7cf0d90fb2e808b5aeb6eceb84d03943d/agents/prioritize.md); [agents/ai_pdlc_agent_configs.json](https://github.com/aws-samples/sample-AI-PDLC-using-AmazonQuick/blob/0db571d7cf0d90fb2e808b5aeb6eceb84d03943d/agents/ai_pdlc_agent_configs.json)
- Basis: structural
- Confidence: high
- Caveats: Human resolution of competing use-case priorities is product work, not coordination between repository-local autonomous agents.

### Absence scope

- Surfaces inspected: agents/orchestrator.md, agents/prioritize.md, agents/ai_pdlc_agent_configs.json
- Plausible first-party paths checked: Single/multi solution routing, no repeated Q&A, shared audit and redo/skip paths.
- Why no material first-party path remains: No native operational units or enacted conflict-specific coordination loop; role handoffs are externally interpreted.

## S3 — Inside-and-now control

- State: —
- Function: No repository-owned whole-current control.
- Disturbance / variety regulated: Current product pipeline progress and competing product options.
- Decisive decision or feedback right: Decide operational resources/priorities across actual S1s.
- Decision owner: Human product stakeholders; no repository-level current owner.
- Supporting / enforcement mechanisms: Progress tracker and user approvals.
- Closure path: Agent reports stage completion; human authorizes next stage.
- Why this is / is not agent-owned: Stage scope and product ranking do not give a first-party agent authority over harness-wide resources.
- Evidence: [agents/orchestrator.md](https://github.com/aws-samples/sample-AI-PDLC-using-AmazonQuick/blob/0db571d7cf0d90fb2e808b5aeb6eceb84d03943d/agents/orchestrator.md); [agents/prioritize.md](https://github.com/aws-samples/sample-AI-PDLC-using-AmazonQuick/blob/0db571d7cf0d90fb2e808b5aeb6eceb84d03943d/agents/prioritize.md); [docs/AI-PDLC-Overview.md](https://github.com/aws-samples/sample-AI-PDLC-using-AmazonQuick/blob/0db571d7cf0d90fb2e808b5aeb6eceb84d03943d/docs/AI-PDLC-Overview.md)
- Basis: structural
- Confidence: high
- Caveats: Human product decisions may be organizational in the adopting enterprise, outside this system in focus.

### Absence scope

- Surfaces inspected: agents/orchestrator.md, agents/prioritize.md, docs/AI-PDLC-Overview.md
- Plausible first-party paths checked: Progress tracker, cancel, skip, prioritization and stakeholder scoring.
- Why no material first-party path remains: There is no native resource/commitment controller, and the ranked use cases are the operational deliverable.

## S3* — Complementary audit

- State: —
- Function: No independent first-party complementary audit.
- Disturbance / variety regulated: Potential erroneous specialist output and inaccurate traceability.
- Decisive decision or feedback right: Independently inspect reality and return adverse evidence to control.
- Decision owner: Specialists or external orchestrator log their own outputs; external coding reviewer is separate.
- Supporting / enforcement mechanisms: Shared audit.md format and upload confirmations.
- Closure path: Self-report entries are appended/reported; human may revise the artifact.
- Why this is / is not agent-owned: A trace or author-generated fallback entry is not independent audit judgment.
- Evidence: [agents/orchestrator.md](https://github.com/aws-samples/sample-AI-PDLC-using-AmazonQuick/blob/0db571d7cf0d90fb2e808b5aeb6eceb84d03943d/agents/orchestrator.md); [agents/spec_generator.md](https://github.com/aws-samples/sample-AI-PDLC-using-AmazonQuick/blob/0db571d7cf0d90fb2e808b5aeb6eceb84d03943d/agents/spec_generator.md); [outputs/audit.md](https://github.com/aws-samples/sample-AI-PDLC-using-AmazonQuick/blob/0db571d7cf0d90fb2e808b5aeb6eceb84d03943d/outputs/audit.md); [README.md](https://github.com/aws-samples/sample-AI-PDLC-using-AmazonQuick/blob/0db571d7cf0d90fb2e808b5aeb6eceb84d03943d/README.md)
- Basis: structural
- Confidence: high
- Caveats: Downstream review agents running Kiro are expressly outside the definition package.

### Absence scope

- Surfaces inspected: agents/orchestrator.md, agents/spec_generator.md, outputs/audit.md, README.md
- Plausible first-party paths checked: Shared audit construction, fallback log generation, user artifact revision and engineering handoff.
- Why no material first-party path remains: No first-party separate witness/independent finding return into runtime control; audit is a trace and engineering reviewer is external.

## S4 — Outside-and-then intelligence

- State: —
- Function: No prospective adaptation loop for the repository's operational capabilities.
- Disturbance / variety regulated: Changing market requirements and evidence about customer pain.
- Decisive decision or feedback right: Adapt the harness itself based on external/prospective distinctions.
- Decision owner: Human product stakeholder and external Quick agents produce product proposals.
- Supporting / enforcement mechanisms: Discovery and prioritization instructions; static process.
- Closure path: User approves new product specs for later engineering, not returned capability adaptation of this definition package.
- Why this is / is not agent-owned: Product discovery is the operational purpose; it is not itself S4 for the sample harness.
- Evidence: [agents/discovery.md](https://github.com/aws-samples/sample-AI-PDLC-using-AmazonQuick/blob/0db571d7cf0d90fb2e808b5aeb6eceb84d03943d/agents/discovery.md); [agents/prioritize.md](https://github.com/aws-samples/sample-AI-PDLC-using-AmazonQuick/blob/0db571d7cf0d90fb2e808b5aeb6eceb84d03943d/agents/prioritize.md); [docs/AI-PDLC-Overview.md](https://github.com/aws-samples/sample-AI-PDLC-using-AmazonQuick/blob/0db571d7cf0d90fb2e808b5aeb6eceb84d03943d/docs/AI-PDLC-Overview.md)
- Basis: structural
- Confidence: high
- Caveats: A product organization may use the method as input to its S4; no such higher-recursion ownership credited.

### Absence scope

- Surfaces inspected: agents/discovery.md, agents/prioritize.md, docs/AI-PDLC-Overview.md
- Plausible first-party paths checked: Customer research, solution ranking, PR/FAQ and revision paths.
- Why no material first-party path remains: These produce target-product artifacts; no shipped mechanism returns external intelligence into agent-package capability changes.

## S5 — Policy and identity

- State: —
- Function: No first-party identity or ultimate-policy closure.
- Disturbance / variety regulated: Potential override of product choices and workflow constraints.
- Decisive decision or feedback right: Resolve system identity or ultimate-policy matter; return authoritative decision.
- Decision owner: Human approves product outputs; instructions statically prescribe stage gates.
- Supporting / enforcement mechanisms: Behavioral rules, stage order, user escape hatch, audit logging.
- Closure path: Product approvals/overrides change artifacts, not the package's ultimate policy.
- Why this is / is not agent-owned: The user owns product preferences, not evidenced runtime S5 authority over the repository package.
- Evidence: [agents/orchestrator.md](https://github.com/aws-samples/sample-AI-PDLC-using-AmazonQuick/blob/0db571d7cf0d90fb2e808b5aeb6eceb84d03943d/agents/orchestrator.md); [agents/ai_pdlc_agents_full.json](https://github.com/aws-samples/sample-AI-PDLC-using-AmazonQuick/blob/0db571d7cf0d90fb2e808b5aeb6eceb84d03943d/agents/ai_pdlc_agents_full.json); [docs/AI-PDLC-Overview.md](https://github.com/aws-samples/sample-AI-PDLC-using-AmazonQuick/blob/0db571d7cf0d90fb2e808b5aeb6eceb84d03943d/docs/AI-PDLC-Overview.md)
- Basis: structural
- Confidence: high
- Caveats: No assumption about AWS governance or external tenant policy.

### Absence scope

- Surfaces inspected: agents/orchestrator.md, agents/ai_pdlc_agents_full.json, docs/AI-PDLC-Overview.md
- Plausible first-party paths checked: Static prompts, routing confirmation, user approval/override and contributor governance boundary.
- Why no material first-party path remains: No shipped policy issue-to-authority-to-operation loop at this boundary.

## Distributed OSS parent arrangement

Repo contributors and Amazon Quick product owners are separate organizations. User gate rights are part of the composed product workflow.

## Self-hosted and non-human modes

External Amazon Quick required in both supported modes; no self-hosted native execution distribution in the source tree.

## Recursion

Distinct named roles and stages do not establish VSM recursion.

## Variety and escalation

Deep/Fast question modes, confirmation, revisions and cancellation attenuate local workflow uncertainty; they do not prove metasystem ownership.

## Evidence gaps

Pinned source and all tracked root surfaces inspected; no Amazon Quick runtime or provider execution, no independent audit. Exclusion is repository-relative, not a judgment of the composed platform or methodology.
