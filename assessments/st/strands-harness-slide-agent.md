---
harness_id: strands-harness-slide-agent
project_name: Strands Harness Slide Agent
repository: https://github.com/yuu551/strands-harness-slide-agent
review_ref: 92cc954cc03d5b0939fb07d4a205ece8cc83ce9f
reviewed_at: 2026-12-30
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.10
profile_version: 0.2.4
assessment_procedure_version: 0.3.10
status: proposed
autonomy_s1: A
autonomy_s2: —
autonomy_s3: —
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---

# Strands Harness Slide Agent

## Review boundary

- System in focus: Strands Harness Slide Agent as packaged for AWS AgentCore runtime and its companion CLI.
- Purpose and identity: Generate, inspect, revise and export illustrated slide decks for a user request.
- Relevant environment: AgentCore runtime/interpreter, configured Bedrock provider, bundled presentation kit, S3 and normal terminal caller.
- Standard-distribution boundary: First-party deployment recipe, app, prompt, slides tool, runner, invocation and result persistence.
- Credited operating / distribution surfaces: AgentCore HTTP request and CLI, optional documented web search and same-session follow-up.
- Adjacent first-party surfaces excluded from ownership: Third-party Strands, Bedrock, Marp or kit internals. No external deployment or retrospective attribution of earlier runs.
- First-party operating / deployment modes considered: Configured cloud mode with sequential tools, fresh and restored workspace, optional search and no-search modes.
- Recursion level: One slide-production agent per session. The renderer and interpreter provide operations for the same agent.
- Reviewed revision: 92cc954cc03d5b0939fb07d4a205ece8cc83ce9f
- Observation date: 2026-12-30
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.10
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.10

## Repository architecture

The HTTP service calls run on a session ID, creates a Bedrock model and first-party Strands harness, binds a slides tool, and drives the agent. The tool invokes task-scoped interpreter operations and returns outputs or images. The CLI retrieves write-once S3 receipts and the runner restores a workspace from an archive. [cdk/app.cjs](https://github.com/yuu551/strands-harness-slide-agent/blob/92cc954cc03d5b0939fb07d4a205ece8cc83ce9f/cdk/app.cjs#L69-L83), [app.py](https://github.com/yuu551/strands-harness-slide-agent/blob/92cc954cc03d5b0939fb07d4a205ece8cc83ce9f/app.py#L186-L243), [app.py](https://github.com/yuu551/strands-harness-slide-agent/blob/92cc954cc03d5b0939fb07d4a205ece8cc83ce9f/app.py#L246-L352), [runner.py](https://github.com/yuu551/strands-harness-slide-agent/blob/92cc954cc03d5b0939fb07d4a205ece8cc83ce9f/runner.py#L223-L256), [results.py](https://github.com/yuu551/strands-harness-slide-agent/blob/92cc954cc03d5b0939fb07d4a205ece8cc83ce9f/results.py), [invoke.py](https://github.com/yuu551/strands-harness-slide-agent/blob/92cc954cc03d5b0939fb07d4a205ece8cc83ce9f/invoke.py).

## Operational model

A model activates the packaged skill, investigates the topic where configured, authors the draft and figure inputs, runs checks, and can request rendered screenshots to decide revisions. The build returns artifacts only after the current draft has passed the rendered checks.

## S1 — Operations

- State: A
- Function: Produce a user-directed slide draft and revise it from observed rendered artifacts.
- Disturbance / variety regulated: Different topics and structural, visual or renderer issues.
- Decisive decision or feedback right: Choose research, figures, drafting, check/view, revisions and build attempts.
- Decision owner: The configured Bedrock model in the shipped Strands-powered app.
- Supporting / enforcement mechanisms: Named slides tool, sequential executor, bounded runner and current-draft build gate.
- Closure path: Runtime request → model tool choice → interpreter check/view or result → image/text fed back → revised draft and build.
- Boundary reachability: The deployed entrypoint creates the real provider and first-party tools and invokes the resulting agent with the user request.
- Why this is / is not agent-owned: The model owns which artifacts to inspect and how to revise. The runner supplies actual observation and enforces export eligibility.
- Evidence: [cdk/app.cjs](https://github.com/yuu551/strands-harness-slide-agent/blob/92cc954cc03d5b0939fb07d4a205ece8cc83ce9f/cdk/app.cjs#L69-L78), [app.py](https://github.com/yuu551/strands-harness-slide-agent/blob/92cc954cc03d5b0939fb07d4a205ece8cc83ce9f/app.py#L186-L243), [app.py](https://github.com/yuu551/strands-harness-slide-agent/blob/92cc954cc03d5b0939fb07d4a205ece8cc83ce9f/app.py#L283-L326), [runner.py](https://github.com/yuu551/strands-harness-slide-agent/blob/92cc954cc03d5b0939fb07d4a205ece8cc83ce9f/runner.py#L86-L221), [prompt.txt](https://github.com/yuu551/strands-harness-slide-agent/blob/92cc954cc03d5b0939fb07d4a205ece8cc83ce9f/prompt.txt)
- Basis: structural
- Confidence: high
- Caveats: Successful build is conditional on a clean current-draft check.

## S2 — Coordination

- State: —
- Function: Stabilization between operational units.
- Disturbance / variety regulated: Multiple calls or requests may conflict for a runtime workspace.
- Decisive decision or feedback right: No first-party coordination judgment over distinct S1 units or cross-session feedback loop.
- Decision owner: One agent chooses sequential tool actions. The process-level handler and executor enforce serial use.
- Supporting / enforcement mechanisms: Sequential executor and global busy response with one active workspace per runtime instance.
- Closure path: An occupied runtime returns an error to the caller. Tool results feed only the originating session.
- Boundary reachability: Checked HTTP admission, workspace reuse and tool executor.
- Why this is / is not agent-owned: Fixed mutual exclusion and task sequencing do not expose adjustment among distinct operational decision owners.
- Evidence: [app.py](https://github.com/yuu551/strands-harness-slide-agent/blob/92cc954cc03d5b0939fb07d4a205ece8cc83ce9f/app.py#L229-L276), [app.py](https://github.com/yuu551/strands-harness-slide-agent/blob/92cc954cc03d5b0939fb07d4a205ece8cc83ce9f/app.py#L334-L352), [runner.py](https://github.com/yuu551/strands-harness-slide-agent/blob/92cc954cc03d5b0939fb07d4a205ece8cc83ce9f/runner.py#L223-L256)
- Basis: structural
- Confidence: high
- Caveats: Hosted session infrastructure is outside review of ownership.

### Absence scope

- Surfaces inspected: [app.py](https://github.com/yuu551/strands-harness-slide-agent/blob/92cc954cc03d5b0939fb07d4a205ece8cc83ce9f/app.py#L229-L276), [app.py](https://github.com/yuu551/strands-harness-slide-agent/blob/92cc954cc03d5b0939fb07d4a205ece8cc83ce9f/app.py#L334-L352), [runner.py](https://github.com/yuu551/strands-harness-slide-agent/blob/92cc954cc03d5b0939fb07d4a205ece8cc83ce9f/runner.py#L223-L256)
- Plausible first-party paths checked: Checked HTTP admission, workspace reuse and tool executor.
- Why no material first-party path remains: Fixed mutual exclusion and task sequencing do not expose adjustment among distinct operational decision owners.

## S3 — Inside-and-now control

- State: —
- Function: Current control across an operational whole.
- Disturbance / variety regulated: A slide request may exceed resource limits or fail to build.
- Decisive decision or feedback right: No current whole-system discretionary resource or priority intervention.
- Decision owner: Caller chooses task/model. Fixed runtime hooks enforce caps.
- Supporting / enforcement mechanisms: Busy lock, per-run counters, elapsed limits, S3 receipts.
- Closure path: Limits stop or curtail one turn and an operator can submit a later request.
- Boundary reachability: Checked hooks, receipt status, model carryover and HTTP control.
- Why this is / is not agent-owned: The returned controls affect one production task without aggregate decision authority over the organization of operations.
- Evidence: [app.py](https://github.com/yuu551/strands-harness-slide-agent/blob/92cc954cc03d5b0939fb07d4a205ece8cc83ce9f/app.py#L21-L97), [app.py](https://github.com/yuu551/strands-harness-slide-agent/blob/92cc954cc03d5b0939fb07d4a205ece8cc83ce9f/app.py#L283-L352), [results.py](https://github.com/yuu551/strands-harness-slide-agent/blob/92cc954cc03d5b0939fb07d4a205ece8cc83ce9f/results.py#L20-L41)
- Basis: structural
- Confidence: high
- Caveats: A first-party runtime might be deployed in multiple cloud sessions.

### Absence scope

- Surfaces inspected: [app.py](https://github.com/yuu551/strands-harness-slide-agent/blob/92cc954cc03d5b0939fb07d4a205ece8cc83ce9f/app.py#L21-L97), [app.py](https://github.com/yuu551/strands-harness-slide-agent/blob/92cc954cc03d5b0939fb07d4a205ece8cc83ce9f/app.py#L283-L352), [results.py](https://github.com/yuu551/strands-harness-slide-agent/blob/92cc954cc03d5b0939fb07d4a205ece8cc83ce9f/results.py#L20-L41)
- Plausible first-party paths checked: Checked hooks, receipt status, model carryover and HTTP control.
- Why no material first-party path remains: The returned controls affect one production task without aggregate decision authority over the organization of operations.

## S3* — Complementary audit

- State: —
- Function: Complementary audit of operational claims.
- Disturbance / variety regulated: A generated draft may look broken or render with errors despite its textual content.
- Decisive decision or feedback right: No separate independent audit actor and return into operational control.
- Decision owner: The producer model views output and judges revisions. Renderer checks apply fixed conditions.
- Supporting / enforcement mechanisms: Rendered PNGs, checker report and build gate.
- Closure path: The same model receives the view and can revise the draft. The deterministic check blocks export.
- Boundary reachability: Checked view/build and report path for genuinely separate evidence and decision ownership.
- Why this is / is not agent-owned: Rendered images give valuable direct observations, but they are routine feedback to the actor responsible for the draft, with no autonomous complementary judgement external to that unit.
- Evidence: [app.py](https://github.com/yuu551/strands-harness-slide-agent/blob/92cc954cc03d5b0939fb07d4a205ece8cc83ce9f/app.py#L186-L227), [runner.py](https://github.com/yuu551/strands-harness-slide-agent/blob/92cc954cc03d5b0939fb07d4a205ece8cc83ce9f/runner.py#L154-L221), [prompt.txt](https://github.com/yuu551/strands-harness-slide-agent/blob/92cc954cc03d5b0939fb07d4a205ece8cc83ce9f/prompt.txt)
- Basis: structural
- Confidence: high
- Caveats: No separate review session is supplied.

### Absence scope

- Surfaces inspected: [app.py](https://github.com/yuu551/strands-harness-slide-agent/blob/92cc954cc03d5b0939fb07d4a205ece8cc83ce9f/app.py#L186-L227), [runner.py](https://github.com/yuu551/strands-harness-slide-agent/blob/92cc954cc03d5b0939fb07d4a205ece8cc83ce9f/runner.py#L154-L221), [prompt.txt](https://github.com/yuu551/strands-harness-slide-agent/blob/92cc954cc03d5b0939fb07d4a205ece8cc83ce9f/prompt.txt)
- Plausible first-party paths checked: Checked view/build and report path for genuinely separate evidence and decision ownership.
- Why no material first-party path remains: Rendered images give valuable direct observations, but they are routine feedback to the actor responsible for the draft, with no autonomous complementary judgement external to that unit.

## S4 — Outside-and-then intelligence

- State: —
- Function: Externally informed prospective capability adaptation.
- Disturbance / variety regulated: Official materials and emerging technical information can change.
- Decisive decision or feedback right: No future capability choice and returned adoption loop is wired.
- Decision owner: Operator configures model and enabled search. Model decides research for the current deck.
- Supporting / enforcement mechanisms: Optional search, allowlisted fetch and dated source receipts.
- Closure path: External information changes slide content within the request.
- Boundary reachability: Checked search configuration, provenance fetch and same-session recovery.
- Why this is / is not agent-owned: The harness researches its subject to produce an artifact. Those paths do not formulate and decide a prospective change in its capability.
- Evidence: [app.py](https://github.com/yuu551/strands-harness-slide-agent/blob/92cc954cc03d5b0939fb07d4a205ece8cc83ce9f/app.py#L229-L243), [app.py](https://github.com/yuu551/strands-harness-slide-agent/blob/92cc954cc03d5b0939fb07d4a205ece8cc83ce9f/app.py#L283-L326), [fetch.py](https://github.com/yuu551/strands-harness-slide-agent/blob/92cc954cc03d5b0939fb07d4a205ece8cc83ce9f/fetch.py), [runner.py](https://github.com/yuu551/strands-harness-slide-agent/blob/92cc954cc03d5b0939fb07d4a205ece8cc83ce9f/runner.py#L226-L256)
- Basis: structural
- Confidence: high
- Caveats: A caller can request a new deck or continue an existing task.

### Absence scope

- Surfaces inspected: [app.py](https://github.com/yuu551/strands-harness-slide-agent/blob/92cc954cc03d5b0939fb07d4a205ece8cc83ce9f/app.py#L229-L243), [app.py](https://github.com/yuu551/strands-harness-slide-agent/blob/92cc954cc03d5b0939fb07d4a205ece8cc83ce9f/app.py#L283-L326), [fetch.py](https://github.com/yuu551/strands-harness-slide-agent/blob/92cc954cc03d5b0939fb07d4a205ece8cc83ce9f/fetch.py), [runner.py](https://github.com/yuu551/strands-harness-slide-agent/blob/92cc954cc03d5b0939fb07d4a205ece8cc83ce9f/runner.py#L226-L256)
- Plausible first-party paths checked: Checked search configuration, provenance fetch and same-session recovery.
- Why no material first-party path remains: The harness researches its subject to produce an artifact. Those paths do not formulate and decide a prospective change in its capability.

## S5 — Policy and identity

- State: —
- Function: Ultimate identity and policy decision of the slide operation.
- Disturbance / variety regulated: A user may request work outside skill and build constraints.
- Decisive decision or feedback right: No in-distribution process resolves a change of mandate and returns policy to operations.
- Decision owner: Maintainer sets the deployment and policy; user chooses prompt and model.
- Supporting / enforcement mechanisms: Structured tool operations, configured role and constraints, build rules.
- Closure path: Constraints block or allow a requested operation; the model adjusts its task execution.
- Boundary reachability: Checked prompt, model selection, runtime configuration and tool/build gates.
- Why this is / is not agent-owned: The shipped paths enforce established rules. They supply no operative question settlement and adoption at the identity or ultimate-policy level.
- Evidence: [prompt.txt](https://github.com/yuu551/strands-harness-slide-agent/blob/92cc954cc03d5b0939fb07d4a205ece8cc83ce9f/prompt.txt), [app.py](https://github.com/yuu551/strands-harness-slide-agent/blob/92cc954cc03d5b0939fb07d4a205ece8cc83ce9f/app.py#L186-L227), [app.py](https://github.com/yuu551/strands-harness-slide-agent/blob/92cc954cc03d5b0939fb07d4a205ece8cc83ce9f/app.py#L283-L312), [cdk/app.cjs](https://github.com/yuu551/strands-harness-slide-agent/blob/92cc954cc03d5b0939fb07d4a205ece8cc83ce9f/cdk/app.cjs#L69-L81)
- Basis: structural
- Confidence: high
- Caveats: Cloud deployment policy changes are externally governed.

### Absence scope

- Surfaces inspected: [prompt.txt](https://github.com/yuu551/strands-harness-slide-agent/blob/92cc954cc03d5b0939fb07d4a205ece8cc83ce9f/prompt.txt), [app.py](https://github.com/yuu551/strands-harness-slide-agent/blob/92cc954cc03d5b0939fb07d4a205ece8cc83ce9f/app.py#L186-L227), [app.py](https://github.com/yuu551/strands-harness-slide-agent/blob/92cc954cc03d5b0939fb07d4a205ece8cc83ce9f/app.py#L283-L312), [cdk/app.cjs](https://github.com/yuu551/strands-harness-slide-agent/blob/92cc954cc03d5b0939fb07d4a205ece8cc83ce9f/cdk/app.cjs#L69-L81)
- Plausible first-party paths checked: Checked prompt, model selection, runtime configuration and tool/build gates.
- Why no material first-party path remains: The shipped paths enforce established rules. They supply no operative question settlement and adoption at the identity or ultimate-policy level.

## Recursion

One slide-production agent per session. The renderer and interpreter provide operations for the same agent.

## Variety and escalation

Runtime hooks bound model, tool and elapsed work. The runner caps revisions and views, and blocks builds when a check is red. Archive/session persistence separates previous artifacts from the next turn. Receipt states distinguish generation from artifact collection failure.

## Evidence gaps

Two pinned tests passed against an in-memory AWS simulation with AWS SDK import stubs: session follow-up and persistence with workspace restoration. Bedrock, AgentCore, the cloud deployment and end-to-end deck rendering were outside execution.
