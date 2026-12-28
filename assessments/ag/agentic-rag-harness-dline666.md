---
harness_id: agentic-rag-harness-dline666
project_name: Agentic RAG Harness (Dline666)
repository: https://github.com/Dline666/agentic-rag-harness
review_ref: f28a6de9c9f92dd68b2081ff8579fb8ccbb4102e
reviewed_at: 2026-12-26
generated_profile_version: 0.2.4
generated_assessment_procedure_version: 0.3.8
profile_version: 0.2.4
assessment_procedure_version: 0.3.8
status: included
autonomy_s1: A
autonomy_s2: —
autonomy_s3: —
autonomy_s3_star: —
autonomy_s4: —
autonomy_s5: —
---

# Agentic RAG Harness (Dline666)

## Review boundary

- System in focus: Python Agentic RAG Harness launched by the checked-in run.sh and the module it invokes.
- Purpose and identity: Answer user questions with local knowledge-base excerpts, source labels and calculations when needed.
- Relevant environment: Terminal, OpenAI-compatible provider, locally populated SeekDB collections and a local embedding model.
- Standard-distribution boundary: Python package, shell launcher, model/chat loop, retrieval store adapter, tools, hooks and traces.
- Credited operating / distribution surfaces: Working module entry through run.sh. Packaged greeting entry inspected as a distinct non-operating surface.
- Adjacent first-party surfaces excluded from ownership: Standalone eval, document ingestion and data preparation outside the runtime loop. Provider, storage and embedding implementations are dependencies.
- First-party operating / deployment modes considered: Interactive launcher, installed greeting entry, offline ingestion and eval processes as adjacent modes.
- Recursion level: One answer-producing agent and its deterministic tool runtime.
- Reviewed revision: f28a6de9c9f92dd68b2081ff8579fb8ccbb4102e
- Observation date: 2026-12-26
- Generated Profile version: 0.2.4
- Generated Methodology version: 0.3.8
- Current Profile version: 0.2.4
- Current Methodology version: 0.3.8

## Repository architecture

The package's console-script metadata points to a greeting stub. In contrast run.sh uses the executable main module, which starts a trace and submits terminal turns to run_outer. The model adapter calls a configurable chat completion endpoint. run_inner exposes schemas, parses model requests, checks a deterministic hook, executes the calculator or retrieval and returns each result. Search uses a SeekDB vector query and optionally hybrid ranking; excerpts carry source metadata. The PDF importer targets the collection searched by default. The PPTX importer uses a different default collection. Separate eval runs its own recall probes and prints results.

Primary architecture sources: [run.sh](https://github.com/Dline666/agentic-rag-harness/blob/f28a6de9c9f92dd68b2081ff8579fb8ccbb4102e/run.sh) · [pyproject.toml](https://github.com/Dline666/agentic-rag-harness/blob/f28a6de9c9f92dd68b2081ff8579fb8ccbb4102e/pyproject.toml) · [src/agentic_rag_harness/__init__.py](https://github.com/Dline666/agentic-rag-harness/blob/f28a6de9c9f92dd68b2081ff8579fb8ccbb4102e/src/agentic_rag_harness/__init__.py) · [src/agentic_rag_harness/main.py](https://github.com/Dline666/agentic-rag-harness/blob/f28a6de9c9f92dd68b2081ff8579fb8ccbb4102e/src/agentic_rag_harness/main.py) · [src/agentic_rag_harness/loop.py](https://github.com/Dline666/agentic-rag-harness/blob/f28a6de9c9f92dd68b2081ff8579fb8ccbb4102e/src/agentic_rag_harness/loop.py) · [src/agentic_rag_harness/model.py](https://github.com/Dline666/agentic-rag-harness/blob/f28a6de9c9f92dd68b2081ff8579fb8ccbb4102e/src/agentic_rag_harness/model.py) · [src/agentic_rag_harness/tools.py](https://github.com/Dline666/agentic-rag-harness/blob/f28a6de9c9f92dd68b2081ff8579fb8ccbb4102e/src/agentic_rag_harness/tools.py) · [src/agentic_rag_harness/rag.py](https://github.com/Dline666/agentic-rag-harness/blob/f28a6de9c9f92dd68b2081ff8579fb8ccbb4102e/src/agentic_rag_harness/rag.py) · [eval.py](https://github.com/Dline666/agentic-rag-harness/blob/f28a6de9c9f92dd68b2081ff8579fb8ccbb4102e/eval.py).

## Operational model

The model can decide what to retrieve, reformulate from feedback and produce a final answer. Hooks and lookup mechanics constrain tool calls. The standalone benchmark and corpus builders do not share an organizational regulator with the live loop.

## S1 — Operations

- State: A
- Function: Answer domain questions with source-labelled database retrieval and optional calculation.
- Disturbance / variety regulated: Variable user questions, relevance of passages, retrieval failures and local computations.
- Decisive decision or feedback right: Select and reformulate a retrieval query, choose a calculator call when needed, interpret outputs and compose the answer.
- Decision owner: The model called by the first-party chat loop.
- Supporting / enforcement mechanisms: Tool schemas, name dispatch, deterministic hooks and vector/hybrid search, bounded turn count and terminal I/O.
- Closure path: run.sh invokes main module, input enters run_outer/run_inner, chat supplies tool requests, tool results return to the conversation and the model returns the answer.
- Boundary reachability: The packaged source launcher run.sh reaches real main.py and provider adapter. The pyproject console entry reaches __init__.main and only prints a greeting.
- Why this is / is not agent-owned: Tool handlers and the database determine how to carry out calls; the model determines which query or operation to attempt and what answer to return.
- Evidence: [run.sh](https://github.com/Dline666/agentic-rag-harness/blob/f28a6de9c9f92dd68b2081ff8579fb8ccbb4102e/run.sh) · [pyproject.toml](https://github.com/Dline666/agentic-rag-harness/blob/f28a6de9c9f92dd68b2081ff8579fb8ccbb4102e/pyproject.toml) · [src/agentic_rag_harness/__init__.py](https://github.com/Dline666/agentic-rag-harness/blob/f28a6de9c9f92dd68b2081ff8579fb8ccbb4102e/src/agentic_rag_harness/__init__.py) · [src/agentic_rag_harness/main.py](https://github.com/Dline666/agentic-rag-harness/blob/f28a6de9c9f92dd68b2081ff8579fb8ccbb4102e/src/agentic_rag_harness/main.py) · [src/agentic_rag_harness/loop.py](https://github.com/Dline666/agentic-rag-harness/blob/f28a6de9c9f92dd68b2081ff8579fb8ccbb4102e/src/agentic_rag_harness/loop.py) · [src/agentic_rag_harness/model.py](https://github.com/Dline666/agentic-rag-harness/blob/f28a6de9c9f92dd68b2081ff8579fb8ccbb4102e/src/agentic_rag_harness/model.py) · [src/agentic_rag_harness/rag.py](https://github.com/Dline666/agentic-rag-harness/blob/f28a6de9c9f92dd68b2081ff8579fb8ccbb4102e/src/agentic_rag_harness/rag.py) · [src/agentic_rag_harness/tools.py](https://github.com/Dline666/agentic-rag-harness/blob/f28a6de9c9f92dd68b2081ff8579fb8ccbb4102e/src/agentic_rag_harness/tools.py)
- Basis: structural
- Confidence: high
- Caveats: Pinned source and shipping boundaries were inspected. Live provider behavior was not exercised.

## S2 — Coordination

- State: —
- Function: Potential regulation of interference among multiple S1 units.
- Disturbance / variety regulated: Reformulated retrieval queries or an interleaved user instruction can affect the same conversation.
- Decisive decision or feedback right: Prompt followups and steering are consumed locally. No cross-unit decision owner acts.
- Decision owner: One model conversation plus deterministic retrieval and calculation.
- Supporting / enforcement mechanisms: Sequential tool dispatch, global steering/followup list and busy indicator thread.
- Closure path: Results and any queued inputs re-enter one messages list.
- Boundary reachability: Shipped main processes terminal input and calls one outer loop. The queues are used by loop.py but have no producer in this entry path.
- Why this is / is not agent-owned: Hybrid retrieval and tool selection are internal operations. The corpus tooling is independently invoked by a human and has no inter-agent relationship.
- Evidence: [src/agentic_rag_harness/main.py](https://github.com/Dline666/agentic-rag-harness/blob/f28a6de9c9f92dd68b2081ff8579fb8ccbb4102e/src/agentic_rag_harness/main.py) · [src/agentic_rag_harness/loop.py](https://github.com/Dline666/agentic-rag-harness/blob/f28a6de9c9f92dd68b2081ff8579fb8ccbb4102e/src/agentic_rag_harness/loop.py) · [src/agentic_rag_harness/tools.py](https://github.com/Dline666/agentic-rag-harness/blob/f28a6de9c9f92dd68b2081ff8579fb8ccbb4102e/src/agentic_rag_harness/tools.py) · [src/agentic_rag_harness/rag.py](https://github.com/Dline666/agentic-rag-harness/blob/f28a6de9c9f92dd68b2081ff8579fb8ccbb4102e/src/agentic_rag_harness/rag.py) · [ingest_pdf.py](https://github.com/Dline666/agentic-rag-harness/blob/f28a6de9c9f92dd68b2081ff8579fb8ccbb4102e/ingest_pdf.py)
- Basis: structural
- Confidence: high
- Caveats: Pinned source and shipping boundaries were inspected. Live provider behavior was not exercised.

### Absence scope

- Surfaces inspected: Terminal main, inner/outer loops, both queues, tool handlers and ingestion scripts.
- Plausible first-party paths checked: Checked whether queued inputs or vector/hybrid lookup allocate or reconcile distinct operating units.
- Why no material first-party path remains: Only one live answer-producing model conversation and deterministic helper processes are wired.

## S3 — Inside-and-now control

- State: —
- Function: Potential current control of whole-system work, priorities or commitments.
- Disturbance / variety regulated: A query may have poor hits, a hook may deny a tool input or the loop may exhaust its turn limit.
- Decisive decision or feedback right: No system-level current commitment decision is returned. Hook filtering and caps apply configured decisions to each call.
- Decision owner: The user owns questions and exit. Model chooses S1 actions. The tool check is deterministic.
- Supporting / enforcement mechanisms: Input loop, steering lists, registered hook and turn limit.
- Closure path: Tool rejection or output goes to the current model, and a turn limit ends the attempt.
- Boundary reachability: main.py exposes a terminal question loop and quit, with no operator console for whole-current commitments.
- Why this is / is not agent-owned: Denials and tool retries regulate one call within operation, without a view or return governing the whole boundary.
- Evidence: [src/agentic_rag_harness/main.py](https://github.com/Dline666/agentic-rag-harness/blob/f28a6de9c9f92dd68b2081ff8579fb8ccbb4102e/src/agentic_rag_harness/main.py) · [src/agentic_rag_harness/loop.py](https://github.com/Dline666/agentic-rag-harness/blob/f28a6de9c9f92dd68b2081ff8579fb8ccbb4102e/src/agentic_rag_harness/loop.py) · [src/agentic_rag_harness/hooks.py](https://github.com/Dline666/agentic-rag-harness/blob/f28a6de9c9f92dd68b2081ff8579fb8ccbb4102e/src/agentic_rag_harness/hooks.py) · [src/agentic_rag_harness/trace.py](https://github.com/Dline666/agentic-rag-harness/blob/f28a6de9c9f92dd68b2081ff8579fb8ccbb4102e/src/agentic_rag_harness/trace.py)
- Basis: structural
- Confidence: high
- Caveats: Pinned source and shipping boundaries were inspected. Live provider behavior was not exercised.

### Absence scope

- Surfaces inspected: CLI, runtime queue consumption, hook registry and trace.
- Plausible first-party paths checked: Checked active steering and disallowed-call control for a distinct resource/commitment judgment owner.
- Why no material first-party path remains: These mechanisms accept user messages or enforce local input rules. No whole-current parent or agent decision path is supplied.

## S3* — Complementary audit

- State: —
- Function: Potential complementary audit of answer grounding or operational correctness.
- Disturbance / variety regulated: An answer may cite irrelevant or missing evidence; the retrieval reranker may underperform.
- Decisive decision or feedback right: No separate production audit owner reviews actual completed answers and returns corrective findings.
- Decision owner: The exploratory eval script measures retrieval hits. The live answer model validates its own tool feedback.
- Supporting / enforcement mechanisms: JSONL event history, static case set in eval.py and deterministic source-name matching.
- Closure path: Eval independently queries the collection and prints recall. The agent loop does not call the evaluation or consume results.
- Boundary reachability: The launcher calls main only. eval.py separately operates on test queries, and traces do not feed a validator back into runtime.
- Why this is / is not agent-owned: The eval script does not judge actual production answers or close an audit-to-correction path.
- Evidence: [eval.py](https://github.com/Dline666/agentic-rag-harness/blob/f28a6de9c9f92dd68b2081ff8579fb8ccbb4102e/eval.py) · [src/agentic_rag_harness/loop.py](https://github.com/Dline666/agentic-rag-harness/blob/f28a6de9c9f92dd68b2081ff8579fb8ccbb4102e/src/agentic_rag_harness/loop.py) · [src/agentic_rag_harness/trace.py](https://github.com/Dline666/agentic-rag-harness/blob/f28a6de9c9f92dd68b2081ff8579fb8ccbb4102e/src/agentic_rag_harness/trace.py) · [src/agentic_rag_harness/rag.py](https://github.com/Dline666/agentic-rag-harness/blob/f28a6de9c9f92dd68b2081ff8579fb8ccbb4102e/src/agentic_rag_harness/rag.py) · [run.sh](https://github.com/Dline666/agentic-rag-harness/blob/f28a6de9c9f92dd68b2081ff8579fb8ccbb4102e/run.sh)
- Basis: structural
- Confidence: high
- Caveats: Pinned source and shipping boundaries were inspected. Live provider behavior was not exercised.

### Absence scope

- Surfaces inspected: Standalone retrieval metric script, actual run traces, answer loop and search implementation.
- Plausible first-party paths checked: Checked raw retrieval access and optional model keyword rewrite for an independent review path affecting later control.
- Why no material first-party path remains: Evaluator creates its own queries and reports a fixed metric. No production artifact judgment and corrective return are wired.

## S4 — Outside-and-then intelligence

- State: —
- Function: Potential adaptation to future external knowledge or user demands.
- Disturbance / variety regulated: Changing knowledge-source materials and recurring relevance gaps.
- Decisive decision or feedback right: No prospective capability owner chooses an adaptation based on sensed distinctions and returns it to operation.
- Decision owner: Ingestion operator supplies documents. Model adjusts the current query.
- Supporting / enforcement mechanisms: Collection import and refresh, embeddings, thresholds and reranking.
- Closure path: User-provided files enter retrieval memory through offline ingestion. No live outcome selects new sources, retrieval policy or capability.
- Boundary reachability: PDF import can populate the collection used by live search, while the slide importer takes the different default collection.
- Why this is / is not agent-owned: Populating a knowledgebase and reformulating the current query are operational support, not a closed future adaptation judgment.
- Evidence: [ingest_pdf.py](https://github.com/Dline666/agentic-rag-harness/blob/f28a6de9c9f92dd68b2081ff8579fb8ccbb4102e/ingest_pdf.py) · [ingest_pptx.py](https://github.com/Dline666/agentic-rag-harness/blob/f28a6de9c9f92dd68b2081ff8579fb8ccbb4102e/ingest_pptx.py) · [src/agentic_rag_harness/rag.py](https://github.com/Dline666/agentic-rag-harness/blob/f28a6de9c9f92dd68b2081ff8579fb8ccbb4102e/src/agentic_rag_harness/rag.py) · [eval.py](https://github.com/Dline666/agentic-rag-harness/blob/f28a6de9c9f92dd68b2081ff8579fb8ccbb4102e/eval.py) · [src/agentic_rag_harness/main.py](https://github.com/Dline666/agentic-rag-harness/blob/f28a6de9c9f92dd68b2081ff8579fb8ccbb4102e/src/agentic_rag_harness/main.py)
- Basis: structural
- Confidence: high
- Caveats: Pinned source and shipping boundaries were inspected. Live provider behavior was not exercised.

### Absence scope

- Surfaces inspected: Document import scripts, collection selection, model-driven query, evaluation and search threshold.
- Plausible first-party paths checked: Checked whether eval output or query failures drive identification, selection and deployment of new capability.
- Why no material first-party path remains: Operator supplies inputs and runtime searches them. No adaptation option selection and adoption path is shipped.

## S5 — Policy and identity

- State: —
- Function: Potential resolution of the harness's identity or governing policy.
- Disturbance / variety regulated: Conflicting answer purpose, citation obligations or authorized operations.
- Decisive decision or feedback right: No policy issue is surfaced to an ultimate authority and returned as a governing decision.
- Decision owner: Developer defines the initial system message and hook behavior. User supplies ordinary input.
- Supporting / enforcement mechanisms: Hard-coded system message, operator terminal and pre-tool hook registration.
- Closure path: Initial instruction remains in the current history and tool feedback constrains actions with no policy escalation.
- Boundary reachability: Main and hook code contain the controls used at the reviewed boundary.
- Why this is / is not agent-owned: A fixed instruction and a tool filter set operating rules without actuating a policy authority.
- Evidence: [src/agentic_rag_harness/main.py](https://github.com/Dline666/agentic-rag-harness/blob/f28a6de9c9f92dd68b2081ff8579fb8ccbb4102e/src/agentic_rag_harness/main.py) · [src/agentic_rag_harness/loop.py](https://github.com/Dline666/agentic-rag-harness/blob/f28a6de9c9f92dd68b2081ff8579fb8ccbb4102e/src/agentic_rag_harness/loop.py) · [src/agentic_rag_harness/hooks.py](https://github.com/Dline666/agentic-rag-harness/blob/f28a6de9c9f92dd68b2081ff8579fb8ccbb4102e/src/agentic_rag_harness/hooks.py) · [src/agentic_rag_harness/tools.py](https://github.com/Dline666/agentic-rag-harness/blob/f28a6de9c9f92dd68b2081ff8579fb8ccbb4102e/src/agentic_rag_harness/tools.py)
- Basis: structural
- Confidence: high
- Caveats: Pinned source and shipping boundaries were inspected. Live provider behavior was not exercised.

### Absence scope

- Surfaces inspected: System message, terminal input, hook and tool definitions.
- Plausible first-party paths checked: Checked whether steering, hook refusal or an ordinary operator prompt reaches a first-party policy-resolution return.
- Why no material first-party path remains: The code only forwards task instructions or enforces fixed rules. No identity/policy adjudication is provided.

## Recursion

The QA model, tool handlers, embedding helper and benchmark do not constitute separate viable recursive organizations under one runtime controller.

## Variety and escalation

Model-controlled query reformulation handles different question language and retrieval outcomes. Turn caps and validation regulate scope mechanically. Trace records calls and block decisions, while no distinct escalation circuit is wired.

## Evidence gaps

Pinned source was used. No provider, database population or candidate runtime was executed, and the tracked environment file was not inspected. Source inventory has no tests or stated license. The terminal hook is not evidence of process isolation. Console-script release wiring and actual corpus contents were not validated by execution.
