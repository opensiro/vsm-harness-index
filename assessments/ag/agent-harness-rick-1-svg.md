---
harness_id: agent-harness-rick-1-svg
project_name: Agent Harness (Rick-1-svg)
repository: https://github.com/Rick-1-svg/agent-harness
review_ref: c6677c65abc16e7f43935df63a91667b08eb9e65
reviewed_at: 2027-01-01
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.10
profile_version: 0.2.4
assessment_procedure_version: 0.3.10
status: included
autonomy_s1: A
autonomy_s2: —
autonomy_s3: —
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---

# Agent Harness (Rick-1-svg)

## Review boundary

- System in focus: The repository's directly runnable v1 Python assistant.
- Purpose and identity: Answer a coding or technical question after optional file observations.
- Relevant environment: Local Ollama endpoint, terminal and a workspace with supplied inputs.
- Standard-distribution boundary: v1.py and its local tool functions; v0 and the packaging stub checked separately.
- Credited operating / distribution surfaces: Direct v1 terminal execution against a compatible tool-calling model.
- Adjacent first-party surfaces excluded from ownership: Ollama internals, third-party SDK internals and any unimplemented coding/repair capability.
- First-party operating / deployment modes considered: Direct v1, direct text-only v0, and the declared console command.
- Recursion level: One assistant per process and an independent two-inference workflow per question.
- Reviewed revision: c6677c65abc16e7f43935df63a91667b08eb9e65
- Observation date: 2027-01-01
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.10
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.10

## Repository architecture

The package script points to a print-only main. In contrast, the tracked v1 script wires a local provider, two read-oriented functions, and a single tool-response batch followed by a final inference. [pyproject.toml](https://github.com/Rick-1-svg/agent-harness/blob/c6677c65abc16e7f43935df63a91667b08eb9e65/pyproject.toml), [src/agent_harness/__init__.py](https://github.com/Rick-1-svg/agent-harness/blob/c6677c65abc16e7f43935df63a91667b08eb9e65/src/agent_harness/__init__.py), [v0.py](https://github.com/Rick-1-svg/agent-harness/blob/c6677c65abc16e7f43935df63a91667b08eb9e65/v0.py), [v1.py](https://github.com/Rick-1-svg/agent-harness/blob/c6677c65abc16e7f43935df63a91667b08eb9e65/v1.py#L1-L92).

## Operational model

The model can choose a list/read operation with arguments or answer immediately. Requested results are appended as model tool messages. The second inference uses those observations to determine the terminal answer.

## S1 — Operations

- State: A
- Function: Answer a question about local workspace inputs.
- Disturbance / variety regulated: Uncertain content and the choice of whether to list/read or answer.
- Decisive decision or feedback right: Choose supported workspace observations and use returned results to select a terminal answer.
- Decision owner: Local Ollama-compatible model invoked by v1.py.
- Supporting / enforcement mechanisms: Function descriptions, host dispatch and tool-call IDs in the message history.
- Closure path: Question → model tool request → returned file or listing → second model inference → reply.
- Boundary reachability: v1.py directly invokes the provider and binds bundled read operations. Running the package console main does not exercise this path.
- Why this is / is not agent-owned: The model selects actions and answer content from actual observations; the runtime implements a deliberately narrow one-batch completion.
- Evidence: [v1.py](https://github.com/Rick-1-svg/agent-harness/blob/c6677c65abc16e7f43935df63a91667b08eb9e65/v1.py#L8-L25), [v1.py](https://github.com/Rick-1-svg/agent-harness/blob/c6677c65abc16e7f43935df63a91667b08eb9e65/v1.py#L52-L92), [pyproject.toml](https://github.com/Rick-1-svg/agent-harness/blob/c6677c65abc16e7f43935df63a91667b08eb9e65/pyproject.toml#L17-L22), [src/agent_harness/__init__.py](https://github.com/Rick-1-svg/agent-harness/blob/c6677c65abc16e7f43935df63a91667b08eb9e65/src/agent_harness/__init__.py)
- Basis: structural
- Confidence: high
- Caveats: The second request supplies no tool schemas. Additional adaptive tool rounds and cross-turn persistence are outside this conclusion.

## S2 — Coordination

- State: —
- Function: Stabilization between distinct operational units.
- Disturbance / variety regulated: Multiple requested actions may share input files.
- Decisive decision or feedback right: No cross-unit coordination choice and feedback route.
- Decision owner: One model selects a list of operations and one loop dispatches them.
- Supporting / enforcement mechanisms: Simple serial handling of calls and one response sequence.
- Closure path: Results return to the same model question.
- Boundary reachability: Checked v1 tool batch and terminal loop and compared v0.
- Why this is / is not agent-owned: The tools execute within one assistant operation. There are no independent units or inter-unit feedback mechanisms.
- Evidence: [v1.py](https://github.com/Rick-1-svg/agent-harness/blob/c6677c65abc16e7f43935df63a91667b08eb9e65/v1.py#L52-L92), [v0.py](https://github.com/Rick-1-svg/agent-harness/blob/c6677c65abc16e7f43935df63a91667b08eb9e65/v0.py)
- Basis: structural
- Confidence: high
- Caveats: Concurrent hosts would need their own coordination.

### Absence scope

- Surfaces inspected: [v1.py](https://github.com/Rick-1-svg/agent-harness/blob/c6677c65abc16e7f43935df63a91667b08eb9e65/v1.py#L52-L92), [v0.py](https://github.com/Rick-1-svg/agent-harness/blob/c6677c65abc16e7f43935df63a91667b08eb9e65/v0.py)
- Plausible first-party paths checked: Checked v1 tool batch and terminal loop and compared v0.
- Why no material first-party path remains: The tools execute within one assistant operation. There are no independent units or inter-unit feedback mechanisms.

## S3 — Inside-and-now control

- State: —
- Function: Current control across the deployed whole.
- Disturbance / variety regulated: Current resource use, priorities and cross-task commitments.
- Decisive decision or feedback right: No whole-system decision and intervention path.
- Decision owner: User chooses questions; developer fixes model and flow.
- Supporting / enforcement mechanisms: One terminal loop and two-stage request flow.
- Closure path: Every question runs independently and returns an answer.
- Boundary reachability: Checked both CLI loops and package launch point.
- Why this is / is not agent-owned: Fixed call structure and model selection do not provide an authoritative aggregate current operating view or resource-allocation feedback.
- Evidence: [v1.py](https://github.com/Rick-1-svg/agent-harness/blob/c6677c65abc16e7f43935df63a91667b08eb9e65/v1.py#L52-L92), [v0.py](https://github.com/Rick-1-svg/agent-harness/blob/c6677c65abc16e7f43935df63a91667b08eb9e65/v0.py), [src/agent_harness/__init__.py](https://github.com/Rick-1-svg/agent-harness/blob/c6677c65abc16e7f43935df63a91667b08eb9e65/src/agent_harness/__init__.py)
- Basis: structural
- Confidence: high
- Caveats: The runtime exposes one task boundary.

### Absence scope

- Surfaces inspected: [v1.py](https://github.com/Rick-1-svg/agent-harness/blob/c6677c65abc16e7f43935df63a91667b08eb9e65/v1.py#L52-L92), [v0.py](https://github.com/Rick-1-svg/agent-harness/blob/c6677c65abc16e7f43935df63a91667b08eb9e65/v0.py), [src/agent_harness/__init__.py](https://github.com/Rick-1-svg/agent-harness/blob/c6677c65abc16e7f43935df63a91667b08eb9e65/src/agent_harness/__init__.py)
- Plausible first-party paths checked: Checked both CLI loops and package launch point.
- Why no material first-party path remains: Fixed call structure and model selection do not provide an authoritative aggregate current operating view or resource-allocation feedback.

## S3* — Complementary audit

- State: —
- Function: Complementary audit of an operational claim.
- Disturbance / variety regulated: A model reply may diverge from the observed workspace.
- Decisive decision or feedback right: No separate evidence collection with a decisive independent review verdict and control return.
- Decision owner: Runtime displays tool calls and executes the original list/read functions.
- Supporting / enforcement mechanisms: Tool transcript and model observations.
- Closure path: Tool output returns as ordinary task feedback.
- Boundary reachability: Checked task dispatch and reply production, including the final inference.
- Why this is / is not agent-owned: No distinct verifier role or complementary evidence channel is wired into the runtime.
- Evidence: [v1.py](https://github.com/Rick-1-svg/agent-harness/blob/c6677c65abc16e7f43935df63a91667b08eb9e65/v1.py#L52-L92), [v0.py](https://github.com/Rick-1-svg/agent-harness/blob/c6677c65abc16e7f43935df63a91667b08eb9e65/v0.py)
- Basis: structural
- Confidence: high
- Caveats: A user can inspect output manually.

### Absence scope

- Surfaces inspected: [v1.py](https://github.com/Rick-1-svg/agent-harness/blob/c6677c65abc16e7f43935df63a91667b08eb9e65/v1.py#L52-L92), [v0.py](https://github.com/Rick-1-svg/agent-harness/blob/c6677c65abc16e7f43935df63a91667b08eb9e65/v0.py)
- Plausible first-party paths checked: Checked task dispatch and reply production, including the final inference.
- Why no material first-party path remains: No distinct verifier role or complementary evidence channel is wired into the runtime.

## S4 — Outside-and-then intelligence

- State: —
- Function: Prospective external adaptation of the harness.
- Disturbance / variety regulated: A later model, tool or workspace condition could differ.
- Decisive decision or feedback right: No prospective capability option/choice and return path.
- Decision owner: Developer selects model and operations.
- Supporting / enforcement mechanisms: Static tool schemas and current file observations.
- Closure path: File observations affect only the question reply.
- Boundary reachability: Checked provider creation and both runnable scripts.
- Why this is / is not agent-owned: The system reads present task inputs and offers no external/future intelligence loop for changes to its own capability.
- Evidence: [v1.py](https://github.com/Rick-1-svg/agent-harness/blob/c6677c65abc16e7f43935df63a91667b08eb9e65/v1.py#L8-L50), [v1.py](https://github.com/Rick-1-svg/agent-harness/blob/c6677c65abc16e7f43935df63a91667b08eb9e65/v1.py#L52-L92), [v0.py](https://github.com/Rick-1-svg/agent-harness/blob/c6677c65abc16e7f43935df63a91667b08eb9e65/v0.py)
- Basis: structural
- Confidence: high
- Caveats: The scripts can be changed externally.

### Absence scope

- Surfaces inspected: [v1.py](https://github.com/Rick-1-svg/agent-harness/blob/c6677c65abc16e7f43935df63a91667b08eb9e65/v1.py#L8-L50), [v1.py](https://github.com/Rick-1-svg/agent-harness/blob/c6677c65abc16e7f43935df63a91667b08eb9e65/v1.py#L52-L92), [v0.py](https://github.com/Rick-1-svg/agent-harness/blob/c6677c65abc16e7f43935df63a91667b08eb9e65/v0.py)
- Plausible first-party paths checked: Checked provider creation and both runnable scripts.
- Why no material first-party path remains: The system reads present task inputs and offers no external/future intelligence loop for changes to its own capability.

## S5 — Policy and identity

- State: —
- Function: Ultimate identity and policy decision of the assistant.
- Disturbance / variety regulated: A user may supply questions outside its declared purpose.
- Decisive decision or feedback right: No first-party policy issue settlement and return channel.
- Decision owner: Developer supplies fixed persona and declared tools.
- Supporting / enforcement mechanisms: System role content and static registry.
- Closure path: Current input and produced response remain within the declared loop.
- Boundary reachability: Checked system messages and all execution entrypoints.
- Why this is / is not agent-owned: The shipped paths apply preset configuration and cannot resolve a governance or mandate change.
- Evidence: [v1.py](https://github.com/Rick-1-svg/agent-harness/blob/c6677c65abc16e7f43935df63a91667b08eb9e65/v1.py#L24-L60), [v0.py](https://github.com/Rick-1-svg/agent-harness/blob/c6677c65abc16e7f43935df63a91667b08eb9e65/v0.py), [pyproject.toml](https://github.com/Rick-1-svg/agent-harness/blob/c6677c65abc16e7f43935df63a91667b08eb9e65/pyproject.toml)
- Basis: structural
- Confidence: high
- Caveats: Maintainer decisions are outside the running v1 script.

### Absence scope

- Surfaces inspected: [v1.py](https://github.com/Rick-1-svg/agent-harness/blob/c6677c65abc16e7f43935df63a91667b08eb9e65/v1.py#L24-L60), [v0.py](https://github.com/Rick-1-svg/agent-harness/blob/c6677c65abc16e7f43935df63a91667b08eb9e65/v0.py), [pyproject.toml](https://github.com/Rick-1-svg/agent-harness/blob/c6677c65abc16e7f43935df63a91667b08eb9e65/pyproject.toml)
- Plausible first-party paths checked: Checked system messages and all execution entrypoints.
- Why no material first-party path remains: The shipped paths apply preset configuration and cannot resolve a governance or mandate change.

## Recursion

One assistant per process and an independent two-inference workflow per question.

## Variety and escalation

The runtime bounds the supported tool path structurally to one dispatch batch and a final inference. An unknown tool or bad arguments may raise an exception. The process has no distributed control plane.

## Evidence gaps

Pinned Python files parsed and a scripted SDK fixture passed one normal read-fixture/tool-result/answer round-trip in a temporary workspace. No live Ollama call or full release SDK test was performed. GitHub SPDX metadata is NOASSERTION.
