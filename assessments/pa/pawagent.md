---
harness_id: pawagent
project_name: PawAgent
repository: https://github.com/Phoeehnn/PawAgent
review_ref: f4af5f7c6bd6eead33d455ff8cc6a89d4436490f
reviewed_at: 2026-12-01
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: —
autonomy_s3: —
autonomy_s3_star: —
autonomy_s4: P
autonomy_s5: —
---

# PawAgent

## Review boundary

- System in focus: One installed PawAgent project-facing Python harness.
- Purpose and identity: Long-horizon task execution with reusable task skills.
- Relevant environment: User tasks, local files, model providers and project feedback.
- Standard-distribution boundary: CLI and web runtime, agent loop, child agents and online skill lifecycle.
- Credited operating / distribution surfaces: Interactive execution, skill extraction, replay evaluation and explicit publication.
- Adjacent first-party surfaces excluded from ownership: Offline benchmark, receipt-planner training experiments, repository CI.
- First-party operating / deployment modes considered: CLI, web, local child tasks and staged skill evolution.
- Recursion level: One project-facing runtime.
- Reviewed revision: f4af5f7c6bd6eead33d455ff8cc6a89d4436490f
- Observation date: 2026-12-01
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The runtime loops over model responses and tool receipts; feedback from subsequent user turns enters a separate skill candidate pipeline. [agents/agent.py L524-L563](https://github.com/Phoeehnn/PawAgent/blob/f4af5f7c6bd6eead33d455ff8cc6a89d4436490f/agents/agent.py#L524-L563); [agents/agent.py L1695-L1754](https://github.com/Phoeehnn/PawAgent/blob/f4af5f7c6bd6eead33d455ff8cc6a89d4436490f/agents/agent.py#L1695-L1754); [agents/background_jobs.py L14-L35](https://github.com/Phoeehnn/PawAgent/blob/f4af5f7c6bd6eead33d455ff8cc6a89d4436490f/agents/background_jobs.py#L14-L35).

## Operational model

Root model and delegated child loops perform local tasks. A separately managed project skill set can be revised for later tasks.


## S1 — Operations

- State: A
- Function: Execute user tasks in the workspace.
- Disturbance / variety regulated: Changing instructions, artifacts and tool results.
- Decisive decision or feedback right: Choose actions and termination.
- Decision owner: Root and child models.
- Supporting / enforcement mechanisms: Tool dispatch, fixed budget checks and context management.
- Closure path: Tool results enter the subsequent provider turn.
- Boundary reachability: CLI and web share Agent; child runner invokes run_once.
- Why this is / is not agent-owned: Model selects the tools and uses their results.
- Evidence: [agents/agent.py L1695-L1754](https://github.com/Phoeehnn/PawAgent/blob/f4af5f7c6bd6eead33d455ff8cc6a89d4436490f/agents/agent.py#L1695-L1754); [agents/agent.py L1778-L1828](https://github.com/Phoeehnn/PawAgent/blob/f4af5f7c6bd6eead33d455ff8cc6a89d4436490f/agents/agent.py#L1778-L1828); [agents/agent.py L1435-L1456](https://github.com/Phoeehnn/PawAgent/blob/f4af5f7c6bd6eead33d455ff8cc6a89d4436490f/agents/agent.py#L1435-L1456)
- Basis: source trace
- Confidence: High
- Caveats: No provider-backed run.


## S2 — Coordination

- State: —
- Function: No qualifying regulation among distinct operating units established.
- Disturbance / variety regulated: Potential shared workspace interference.
- Decisive decision or feedback right: No model-owned or composable inter-unit settlement evidenced.
- Decision owner: Not established.
- Supporting / enforcement mechanisms: Serial child invocation, read-only tool batching, state locks.
- Closure path: Tools are batched by fixed safety classification; child results return to parent.
- Boundary reachability: Native delegation and tool batching inspected.
- Why this is / is not agent-owned: Sequencing and parent delegation alone do not close inter-unit coordination.
- Evidence: [agents/tools.py L25-L30](https://github.com/Phoeehnn/PawAgent/blob/f4af5f7c6bd6eead33d455ff8cc6a89d4436490f/agents/tools.py#L25-L30); [agents/agent.py L1380-L1395](https://github.com/Phoeehnn/PawAgent/blob/f4af5f7c6bd6eead33d455ff8cc6a89d4436490f/agents/agent.py#L1380-L1395); [agents/agent.py L1435-L1472](https://github.com/Phoeehnn/PawAgent/blob/f4af5f7c6bd6eead33d455ff8cc6a89d4436490f/agents/agent.py#L1435-L1472); [agents/agent.py L1767-L1805](https://github.com/Phoeehnn/PawAgent/blob/f4af5f7c6bd6eead33d455ff8cc6a89d4436490f/agents/agent.py#L1767-L1805)
- Basis: bounded source inspection
- Confidence: Medium
- Caveats: No claim of universal absence in custom agent compositions.

### Absence scope

- Surfaces inspected: Child invocation, tool batching, active children accounting and candidate state locks.
- Plausible first-party paths checked: Shared workspace writes, simultaneous reads and worker dispatch.
- Why no material first-party path remains: Fixed tool scheduling does not supply distinct inter-S1 conflict settlement.


## S3 — Inside-and-now control

- State: —
- Function: No discretionary whole-system intervention established.
- Disturbance / variety regulated: Child usage and aggregate cost or turn exhaustion.
- Decisive decision or feedback right: No evidenced actor revising aggregate commitments or priorities in a closed control mode.
- Decision owner: Not established.
- Supporting / enforcement mechanisms: Inherited fixed limits, parent accounting, plan mode.
- Closure path: Budget excess stops requests; plan decisions govern the immediate task.
- Boundary reachability: Agent and child accounting plus plan mode inspected.
- Why this is / is not agent-owned: Static inherited budgets and approval of one task plan do not transfer whole-system control discretion.
- Evidence: [agents/agent.py L901-L921](https://github.com/Phoeehnn/PawAgent/blob/f4af5f7c6bd6eead33d455ff8cc6a89d4436490f/agents/agent.py#L901-L921); [agents/agent.py L1392-L1428](https://github.com/Phoeehnn/PawAgent/blob/f4af5f7c6bd6eead33d455ff8cc6a89d4436490f/agents/agent.py#L1392-L1428); [agents/agent.py L1460-L1472](https://github.com/Phoeehnn/PawAgent/blob/f4af5f7c6bd6eead33d455ff8cc6a89d4436490f/agents/agent.py#L1460-L1472); [agents/agent.py L1280-L1344](https://github.com/Phoeehnn/PawAgent/blob/f4af5f7c6bd6eead33d455ff8cc6a89d4436490f/agents/agent.py#L1280-L1344)
- Basis: bounded source inspection
- Confidence: Medium
- Caveats: Fixed budget enforcement is real; no discretionary reallocation claimed.

### Absence scope

- Surfaces inspected: Budget checks, child lifecycle, interactive plan decisions.
- Plausible first-party paths checked: Aggregate usage caps, abort, plan revision.
- Why no material first-party path remains: No supplied whole-current commitment reallocation beyond task-local steering and preselected limits.


## S3* — Complementary audit

- State: —
- Function: No complementary audit of current operational reality established.
- Disturbance / variety regulated: Possible incorrect delivery claims.
- Decisive decision or feedback right: No independent current artifact judgment returning to control demonstrated.
- Decision owner: Not established.
- Supporting / enforcement mechanisms: Replay evaluator and usage judge.
- Closure path: Replay comparison informs future skill publication; usage judgments inspect interaction text.
- Boundary reachability: Online evaluation is shipped, but targets adaptation candidates.
- Why this is / is not agent-owned: Separate model evaluation alone is not S3* when it assesses future skill variants, not independent current operational reality.
- Evidence: [agents/agent.py L840-L862](https://github.com/Phoeehnn/PawAgent/blob/f4af5f7c6bd6eead33d455ff8cc6a89d4436490f/agents/agent.py#L840-L862); [agents/online_skill_eval.py L366-L425](https://github.com/Phoeehnn/PawAgent/blob/f4af5f7c6bd6eead33d455ff8cc6a89d4436490f/agents/online_skill_eval.py#L366-L425); [agents/online_skill_eval.py L475-L524](https://github.com/Phoeehnn/PawAgent/blob/f4af5f7c6bd6eead33d455ff8cc6a89d4436490f/agents/online_skill_eval.py#L475-L524); [agents/main.py L319-L326](https://github.com/Phoeehnn/PawAgent/blob/f4af5f7c6bd6eead33d455ff8cc6a89d4436490f/agents/main.py#L319-L326)
- Basis: bounded source inspection
- Confidence: Medium
- Caveats: Offline experiments excluded.

### Absence scope

- Surfaces inspected: Usage tracking, replay evaluator, CLI evaluation command and task loop.
- Plausible first-party paths checked: Separate judge, regenerated task outputs, rule checks.
- Why no material first-party path remains: The evaluated variants are future skills and usage judgments rely on ordinary response text; no current complementary audit loop established.


## S4 — Outside-and-then intelligence

- State: P
- Function: Adapt reusable skills to future user tasks based on user feedback.
- Disturbance / variety regulated: External user corrections and recurring task requirements.
- Decisive decision or feedback right: Select and publish a new or revised active skill.
- Decision owner: Operator owns publication; models propose and evaluate variants.
- Supporting / enforcement mechanisms: Feedback outbox, candidate staging, paired replay, champion record and snapshot check.
- Closure path: Explicit publication updates active skill and refreshes the runtime prompt; later retrieval uses it.
- Boundary reachability: CLI and web expose skill-eval and skill-apply; native feedback triggers staged extraction.
- Why this is / is not agent-owned: Model-generated options and evaluated champions are not themselves active capability; publication is operator initiated.
- Evidence: [agents/background_jobs.py L14-L35](https://github.com/Phoeehnn/PawAgent/blob/f4af5f7c6bd6eead33d455ff8cc6a89d4436490f/agents/background_jobs.py#L14-L35); [agents/agent.py L803-L835](https://github.com/Phoeehnn/PawAgent/blob/f4af5f7c6bd6eead33d455ff8cc6a89d4436490f/agents/agent.py#L803-L835); [agents/online_skill_evolution.py L143-L205](https://github.com/Phoeehnn/PawAgent/blob/f4af5f7c6bd6eead33d455ff8cc6a89d4436490f/agents/online_skill_evolution.py#L143-L205); [agents/online_skill_eval.py L475-L524](https://github.com/Phoeehnn/PawAgent/blob/f4af5f7c6bd6eead33d455ff8cc6a89d4436490f/agents/online_skill_eval.py#L475-L524); [agents/skill_candidates.py L120-L156](https://github.com/Phoeehnn/PawAgent/blob/f4af5f7c6bd6eead33d455ff8cc6a89d4436490f/agents/skill_candidates.py#L120-L156); [agents/main.py L281-L298](https://github.com/Phoeehnn/PawAgent/blob/f4af5f7c6bd6eead33d455ff8cc6a89d4436490f/agents/main.py#L281-L298); [agents/agent.py L654-L665](https://github.com/Phoeehnn/PawAgent/blob/f4af5f7c6bd6eead33d455ff8cc6a89d4436490f/agents/agent.py#L654-L665)
- Basis: source trace
- Confidence: High
- Caveats: Promotion evaluates reviewed regression sources, not unseen generalization. Optional usage-based pruning uses fixed thresholds.
- External distinction: User corrections and recurring demand.
- Future / prospective distinction: Subsequent tasks using revised reusable instructions.
- Adaptation option generated: Model proposes add/merge/discard and replay evaluates variants.
- Path back into current capability / S3: Explicit apply writes active skill, resets cache and refreshes prompt.


## S5 — Policy and identity

- State: —
- Function: No ultimate identity decision path established.
- Disturbance / variety regulated: Possible tension between current task and future skill set.
- Decisive decision or feedback right: No evidenced ultimate-policy adjudication.
- Decision owner: Not established.
- Supporting / enforcement mechanisms: Project trust, task plan approval and skill publication.
- Closure path: These controls change scoped actions or capability, not identity closure.
- Boundary reachability: Native plan and skill paths inspected.
- Why this is / is not agent-owned: A task authorization or skill adoption does not decide ultimate purpose.
- Evidence: [agents/agent.py L1301-L1344](https://github.com/Phoeehnn/PawAgent/blob/f4af5f7c6bd6eead33d455ff8cc6a89d4436490f/agents/agent.py#L1301-L1344); [agents/main.py L281-L298](https://github.com/Phoeehnn/PawAgent/blob/f4af5f7c6bd6eead33d455ff8cc6a89d4436490f/agents/main.py#L281-L298); [agents/project_trust.py L15-L34](https://github.com/Phoeehnn/PawAgent/blob/f4af5f7c6bd6eead33d455ff8cc6a89d4436490f/agents/project_trust.py#L15-L34)
- Basis: bounded source inspection
- Confidence: Medium
- Caveats: Human organization outside runtime.

### Absence scope

- Surfaces inspected: Plan mode, project trust and skill publication.
- Plausible first-party paths checked: User task approval, project trust and skill adoption.
- Why no material first-party path remains: No specific ultimate-policy question and return path established.


## Recursion

Child execution does not establish a viable recursive organization.

## Variety and escalation

Tool errors, resource limits and user feedback are handled by distinct runtime paths.

## Evidence gaps

Static source inspection only. No live model or upstream tests executed. Skill replay is prospective regression evidence, not proof of generalized improvement.

