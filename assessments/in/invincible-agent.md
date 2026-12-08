---
harness_id: invincible-agent
project_name: Invincible Agent
repository: https://github.com/amiriteorg/invincible-agent
review_ref: 7b4dff90609f13e1225829cfadca229d31c0f072
reviewed_at: 2026-12-08
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: proposed
autonomy_s1: A
autonomy_s2: —
autonomy_s3: P
autonomy_s3_star: C
autonomy_s4: —
autonomy_s5: —
---
# Invincible Agent

## Review boundary

- System in focus: Invincible Agent coding-agent runtime.
- Purpose and identity: Execute repository tasks using a model-driven file, shell and plan loop.
- Relevant environment: Local workspace, model endpoints, optional MCP servers and ACP client.
- Standard-distribution boundary: Published headless CLI and ACP server; one persistent coding session as the operational recursion, including the shipped parent-control interface.
- Credited operating / distribution surfaces: src/headless.ts, src/acp.ts, src/agent, src/tools, src/providers and src/mcp.
- Adjacent first-party surfaces excluded from ownership: bench comparison and failure-mining docs; development tests and release workflows. External Invincible Wrangler is a separate system.
- First-party operating / deployment modes considered: Headless task; ACP session with persisted context, optional budget and permission modes, slash commands.
- Recursion level: Coding session, with caller as possible parent; no Wrangler-level orchestration credited.
- Reviewed revision: 7b4dff90609f13e1225829cfadca229d31c0f072
- Observation date: 2026-12-08
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The TypeScript CLI constructs an AgentSession with a provider, tool registry, file access, shell, permissions and event sink. ACP creates and persists sessions, reports plans, tool updates and usage, and offers caller-controlled budgets and permission modes. Native tools include file edits, shell, terminal and plan; optional MCP adds external tools. Model-call repair, retries, context compaction and stop nudges are runtime mechanisms. The benchmark suite compares agents outside the installed task loop. See [src/headless.ts](https://github.com/amiriteorg/invincible-agent/blob/7b4dff90609f13e1225829cfadca229d31c0f072/src/headless.ts), [src/agent/session.ts](https://github.com/amiriteorg/invincible-agent/blob/7b4dff90609f13e1225829cfadca229d31c0f072/src/agent/session.ts), [src/acp.ts](https://github.com/amiriteorg/invincible-agent/blob/7b4dff90609f13e1225829cfadca229d31c0f072/src/acp.ts), [README.md](https://github.com/amiriteorg/invincible-agent/blob/7b4dff90609f13e1225829cfadca229d31c0f072/README.md).

## Operational model

A session is the S1 cell producing a repository change or investigation result. The model decides actions and completion, with tool outcomes returned to it. The runtime applies ceilings and permission constraints. The ACP parent can regulate the whole persistent session budget through an explicit report/decision/return path. A separately commissioned review session is possible but not automatically composed. Multiple ACP sessions are exposed without an inter-session coordination mechanism. 
## S1 — Operations

- State: A
- Function: Produce repository changes and investigation results.
- Disturbance / variety regulated: Uncertain code, tool errors and task requirements.
- Decisive decision or feedback right: Choose tool actions and interpret results, decide next steps and completion.
- Decision owner: The session model.
- Supporting / enforcement mechanisms: AgentSession, shell, registry, file and plan tools, retries and stop nudges.
- Closure path: Tool results enter model history; revised actions continue until completion or an enforced stop.
- Boundary reachability: Headless and ACP construct and invoke AgentSession.run.
- Why this is / is not agent-owned: Removing model discretion removes task interpretation and action selection; runtime alone cannot solve tasks.
- Evidence: [src/agent/session.ts #L237-L453](https://github.com/amiriteorg/invincible-agent/blob/7b4dff90609f13e1225829cfadca229d31c0f072/src/agent/session.ts#L237-L453); [src/headless.ts](https://github.com/amiriteorg/invincible-agent/blob/7b4dff90609f13e1225829cfadca229d31c0f072/src/headless.ts); [src/tools/plan.ts](https://github.com/amiriteorg/invincible-agent/blob/7b4dff90609f13e1225829cfadca229d31c0f072/src/tools/plan.ts)
- Basis: Source-grounded implementation.
- Confidence: High
- Caveats: No live model execution performed.

## S2 — Coordination

- State: —
- Function: No established regulation of interference between distinct S1 cells.
- Disturbance / variety regulated: No shipped cross-session interference relation identified.
- Decisive decision or feedback right: None established.
- Decision owner: None established.
- Supporting / enforcement mechanisms: ACP session registry and per-session busy guard; read-only tool batching.
- Closure path: No cross-session feedback relation.
- Why this is / is not agent-owned: Per-session exclusion and tool ordering are internal scheduling, not inter-S1 coordination.
- Evidence: [src/acp.ts #L730-L895](https://github.com/amiriteorg/invincible-agent/blob/7b4dff90609f13e1225829cfadca229d31c0f072/src/acp.ts#L730-L895); [src/agent/session.ts #L671-L696](https://github.com/amiriteorg/invincible-agent/blob/7b4dff90609f13e1225829cfadca229d31c0f072/src/agent/session.ts#L671-L696)
- Basis: Bounded absence from source.
- Confidence: High
- Caveats: External orchestrators and custom MCP composition excluded.

### Absence scope

- Surfaces inspected: ACP lifecycle, session store, native tools and runCalls.
- Plausible first-party paths checked: Session concurrency, tool batching, MCP delegation, external Wrangler.
- Why no material first-party path remains: Separate session identities and local serialization do not detect or resolve shared-workspace conflicts between S1 cells.

## S3 — Inside-and-now control

- State: P
- Function: Regulate current resource commitments of a persistent ACP session by exception.
- Disturbance / variety regulated: Whole-session spend against the parent's authorized ceiling.
- Decisive decision or feedback right: Decide whether to revise the session-wide ceiling after cost reporting or a budget stop.
- Decision owner: ACP caller as legitimate budget-setting parent; not the coding model.
- Supporting / enforcement mechanisms: Usage accounting, budgetLeft, budgetStop and persisted session settings.
- Closure path: usage_update exposes spent and ceiling; a max_budget stop reports the constraint; a later prompt can return a new ceiling and the resumed run receives its remaining budget.
- Boundary reachability: Shipped ACP usage_update and session/prompt implement the complete parent path.
- Why this is / is not agent-owned: The parent selects the new commitment; runtime enforces it, while the model cannot authorize additional funds.
- Evidence: [src/acp.ts #L359-L378](https://github.com/amiriteorg/invincible-agent/blob/7b4dff90609f13e1225829cfadca229d31c0f072/src/acp.ts#L359-L378); [src/acp.ts #L824-L879](https://github.com/amiriteorg/invincible-agent/blob/7b4dff90609f13e1225829cfadca229d31c0f072/src/acp.ts#L824-L879); [README.md](https://github.com/amiriteorg/invincible-agent/blob/7b4dff90609f13e1225829cfadca229d31c0f072/README.md)
- Basis: Explicit protocol and implementation.
- Confidence: High
- Caveats: P concerns the session recursion, not aggregate management of a fleet. No autonomous S3 mode claimed.
- Whole-system current view: Cumulative session cost, authorized ceiling and prompt stop status, not just a single tool's expense.
- Current-control decision scope: Session-wide monetary commitment across prompts; parent can raise/revise it and continue.

## S3* — Complementary audit

- State: C
- Function: Commission an artifact-based review distinct from the producer's ordinary final report.
- Disturbance / variety regulated: Potentially incorrect coding claims and hidden defects.
- Decisive decision or feedback right: Review selected changed code and surrounding files; return findings for corrective work.
- Decision owner: A separately commissioned reviewing model when composed by the caller.
- Supporting / enforcement mechanisms: ACP /review request constructor, new session, file and read tools.
- Closure path: Review findings report file, line, defect and fix to caller; caller must compose fresh reviewer context and reinject findings into the producer.
- Boundary reachability: Shipped /review slash command and session/new provide a dedicated review path.
- Why this is / is not agent-owned: The review model can judge artifacts, but automatic independent assignment, isolation and repair closure are not established; ordinary finalCheck uses the producer itself.
- Evidence: [src/acp.ts #L75-L114](https://github.com/amiriteorg/invincible-agent/blob/7b4dff90609f13e1225829cfadca229d31c0f072/src/acp.ts#L75-L114); [src/acp.ts #L738-L746](https://github.com/amiriteorg/invincible-agent/blob/7b4dff90609f13e1225829cfadca229d31c0f072/src/acp.ts#L738-L746); [src/acp.ts #L848-L851](https://github.com/amiriteorg/invincible-agent/blob/7b4dff90609f13e1225829cfadca229d31c0f072/src/acp.ts#L848-L851); [src/agent/prompt.ts #L160-L176](https://github.com/amiriteorg/invincible-agent/blob/7b4dff90609f13e1225829cfadca229d31c0f072/src/agent/prompt.ts#L160-L176)
- Basis: Function-specific constructor, independence requires composition.
- Confidence: Medium
- Caveats: Review is instructed not to edit, not a dedicated enforced read-only sandbox; no independent automatic auditor credited.
- Claim being audited: Correctness and security of changed code rather than the producer's summary.
- Ordinary reporting path: Producer model tool results, plan, final summary and self-check.
- Complementary access path: Review request targets staged/unstaged changes or commits and reads code and context directly.
- Independence boundary: Caller must start a separate review session and arrange context/access independent of producing session; same-session /review alone is insufficient.
- Who acts on findings: Caller composes return to producer for correction.

## S4 — Outside-and-then intelligence

- State: —
- Function: No first-party prospective capability adaptation loop established.
- Disturbance / variety regulated: Changing providers, models and task environment.
- Decisive decision or feedback right: None established for outside-and-then adaptation.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Model configuration options, context compaction, provider retries, benchmark suite outside runtime.
- Closure path: No native sensed distinction to adaptation-option decision and capability return.
- Why this is / is not agent-owned: Model switching is a configuration right, not by itself a prospective decision loop.
- Evidence: [src/acp.ts #L787-L815](https://github.com/amiriteorg/invincible-agent/blob/7b4dff90609f13e1225829cfadca229d31c0f072/src/acp.ts#L787-L815); [src/agent/session.ts #L303-L334](https://github.com/amiriteorg/invincible-agent/blob/7b4dff90609f13e1225829cfadca229d31c0f072/src/agent/session.ts#L303-L334); [README.md](https://github.com/amiriteorg/invincible-agent/blob/7b4dff90609f13e1225829cfadca229d31c0f072/README.md); [bench/README.md](https://github.com/amiriteorg/invincible-agent/blob/7b4dff90609f13e1225829cfadca229d31c0f072/bench/README.md)
- Basis: Bounded absence from source.
- Confidence: High
- Caveats: The benchmark suite is development/evaluation evidence rather than runtime S4.

### Absence scope

- Surfaces inspected: ACP model switching, provider configuration and retries, context compaction, bench and docs.
- Plausible first-party paths checked: Check whether benchmarking or provider errors feed prospective option development and selected adaptation into the session.
- Why no material first-party path remains: Switching selects a preoffered model on caller request; recovery repairs current operation; benchmark results have no shipped runtime return path.

## S5 — Policy and identity

- State: —
- Function: No established ultimate-policy/identity decision loop.
- Disturbance / variety regulated: Tension between operation and ultimate policy not routed by a dedicated first-party path.
- Decisive decision or feedback right: None established.
- Decision owner: None established.
- Supporting / enforcement mechanisms: Instructions, ACP permission modes and approval, configuration.
- Closure path: Ordinary permission selection affects allowed actions but no identity-level matter/decision/return path.
- Why this is / is not agent-owned: A permission gate or /init instruction-file writing task is not ultimate-policy arbitration.
- Evidence: [src/acp.ts #L513-L546](https://github.com/amiriteorg/invincible-agent/blob/7b4dff90609f13e1225829cfadca229d31c0f072/src/acp.ts#L513-L546); [src/acp.ts #L817-L823](https://github.com/amiriteorg/invincible-agent/blob/7b4dff90609f13e1225829cfadca229d31c0f072/src/acp.ts#L817-L823); [src/agent/prompt.ts](https://github.com/amiriteorg/invincible-agent/blob/7b4dff90609f13e1225829cfadca229d31c0f072/src/agent/prompt.ts); [src/tools/approval.ts](https://github.com/amiriteorg/invincible-agent/blob/7b4dff90609f13e1225829cfadca229d31c0f072/src/tools/approval.ts)
- Basis: Bounded absence from source.
- Confidence: High
- Caveats: No maintainer or external parent identity closure imported.

### Absence scope

- Surfaces inspected: ACP modes and permission gate, /init, instructions, approval tools, config.
- Plausible first-party paths checked: Operator authorization, persistent mode changes, repository instructions and parent control.
- Why no material first-party path remains: These govern local permissions or create ordinary project instructions; no first-party escalation of identity/ultimate-policy conflict and returned authoritative resolution.

## Distributed OSS parent arrangement

Repository development and external orchestration are not part of the assessed session's organization.

## Self-hosted and non-human modes

Headless operation delegates ordinary coding actions to the model. ACP supplies operator permission and cumulative session resource control. There is no claimed autonomous fleet manager.

## Recursion

One persistent coding session is the operational recursion. An ACP client may act as its parent; no independent viable recursion is inferred from shell jobs or tool calls.

## Variety and escalation

Tool repairs, retries, context compaction and model nudges absorb local operational variety; resource exhaustion is surfaced to the caller, who can change the authorized ceiling. Permission escalations remain operational.

## Evidence gaps

Pinned source review only. No live model or ACP client experiment, independent reviewer run, or runtime benchmark reproduction. External MCP and Wrangler implementations are outside the boundary.
