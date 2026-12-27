# Index operations

`vsm-harness-index` is the evidence-backed **general assessment corpus and publication layer** for VSM Harness assessments. It does **not** define VSM semantics or the assessment/classification Methodology.

See [`docs/general-assessment.md`](docs/general-assessment.md) for the boundary between this canonical general corpus and future domain-specific assessment indexes. The adjacent [`docs/assessment-lifecycle.md`](docs/assessment-lifecycle.md) owns Index-local publication-state transitions.

The source-of-truth chain is:

```text
vsm-harness-profile
    VSM organizational semantics
        ↓
vsm-harness-skills
    general assessment format + classification + synthesis procedure
        ↓
vsm-harness-index
    general corpus instances + provenance + generated views
```

Use the upstream owners directly:

- [VSM Harness Profile](https://github.com/opensiro/vsm-harness-profile/blob/main/PROFILE.md) — S1, S2, S3, S3*, S4, S5, recursion, autonomy, variety, closure, authority, and organizational semantics;
- [`assess-vsm-harness`](https://github.com/opensiro/vsm-harness-skills/tree/main/skills/assess-vsm-harness) — general evidence collection, standalone assessment procedure, artifact format, and publication-state classification;
- [`vsm-harness-skills/SYNTHESIS.md`](https://github.com/opensiro/vsm-harness-skills/blob/main/SYNTHESIS.md) — general cohort-relative signature synthesis and deterministic ranking projection.

This document owns only Index-local publication, intake, provenance, reassessment bookkeeping, and materialization rules for the general corpus.

## Artifact separation

The Index keeps the following artifacts separate.

### Canonical general assessment

`assessments/<first-two-slug-characters>/<harness_id>.md` is a repository-relative, revision-relative **general VSM assessment** produced under a recorded Profile/Methodology contract.

The **format and semantic validity of the assessment are owned by `vsm-harness-skills`**. The Index stores the accepted instance and its provenance.

Adding another harness must not change an existing standalone assessment merely because the cohort changed.

A domain-specific assessment of the same upstream system belongs to its own assessment/index contract and must not overwrite this artifact.

### Catalog

`data/catalog.psv` is discovery/order/provenance infrastructure. It stores repository identity, chronology, source membership, `review_ref`, and `pinned_at`.

It is not a second assessment database and must not carry VSM classifications.

### Signature

`data/signatures.psv` is cohort-relative. It materializes the signature produced by applying the active general Methodology synthesis procedure to accepted standalone assessments in catalog order.

A signature may change when the earlier comparison cohort changes. It must not change an assessment state or introduce a repository claim absent from the canonical general assessment.

### Generated views

`TLDR.md`, `RANKINGS.md`, `FULL_A.md`, metrics, and analytics are materialized projections. Their semantics come from the active general Methodology; their exact checked-in output identity is the Index Git revision.

Index renderer code is a **consumer implementation** of the Methodology projection contract. It is not an independent semantic definition.

## Active contract

`data/active-contract.psv` records the Profile/Methodology pair expected for new general Index work.

It is configuration/provenance infrastructure, not a semantic specification. Changing the active pair does not retroactively rewrite historical assessment provenance.

CI checks out the version-pinned `vsm-harness-skills` release and runs its assessment structural checker on assessments using the active Methodology.

## Continuous indexing lifecycle

New candidates follow:

```text
discover
→ deduplicate
→ queue
→ pin
→ assess
→ admit
→ synthesize
→ regenerate
→ validate
→ reassess
```

The responsibilities are deliberately split:

- discovery, queueing, pinning, admission, and publication state live in this repository;
- general assessment meaning and artifact requirements come from Skills;
- VSM semantics and independent Profile versions come from Profile.

## New assessment batch cardinality

For an unqualified maintainer command such as `start a batch assessment`, `оформи новый batch assessment`, or `continue` after a completed batch when a **new** intake is explicitly authorized, freeze **exactly five distinct candidate repositories** in one new discovery intake. Five is the required candidate count, **not** a target for five included assessments. Each identity must be source-verified, pinned to an exact revision, deduplicated against the catalog and overlapping frozen issues/PRs, and plausible for an Index general assessment; its eventual inclusion/exclusion remains source-first.

An agent may not reduce the intake to two, three, or four merely for convenience, tool/context budget, concurrency, or a thematic shortlist. A different positive integer is allowed only when the maintainer **explicitly specifies that number for the new batch**. Continuing an already-frozen assessment controller uses its existing immutable row count regardless of this prospective rule.

If fewer than five eligible distinct candidates can be verified after a bounded fresh search, **do not** freeze a partial standard intake or create its execution controller. Report `BLOCKED_INSUFFICIENT_ELIGIBLE_CANDIDATES`, the search and deduplication evidence, and the missing count; offer broader discovery or ask for an explicit alternate count. Do not pad the five with duplicates, speculative filler, or unverified repositories. Once a batch is frozen, do not append, repin, resize, or rewrite it to satisfy this rule. Existing historical and currently frozen batches are unaffected.

## Admission lifecycle

Assessment intake can temporarily use `status: proposed` as an Index-local workflow state. Proposed artifacts are review surfaces, not admitted general corpus facts.

Canonical admission resolves the proposal to the status allowed by the active assessment contract and updates Index-owned registry/projection artifacts atomically as needed.

See [`docs/assessment-lifecycle.md`](docs/assessment-lifecycle.md) for the Index-local lifecycle.

Admission may be sparse relative to `catalog_position`. An unresolved earlier candidate does not block later candidates from becoming canonical.

## Ordered synthesis application

The semantic synthesis procedure is defined only in `vsm-harness-skills/SYNTHESIS.md`.

Index-local rules are operational:

1. preserve immutable `catalog_position` as discovery/comparison order;
2. apply the active synthesis procedure to accepted standalone general assessments;
3. store the resulting cohort-relative signature in `data/signatures.psv`;
4. if an earlier assessment is admitted or corrected, revisit later signatures whose comparison basis may have changed;
5. never modify a standalone assessment solely to produce a different signature;
6. regenerate derived views after accepted source data changes.

Public display order may differ from synthesis order. Display ordering is presentation metadata and does not change assessment meaning or catalog ancestry.

## Re-review and reassessment routing

The assessment itself must always be re-evaluated under the applicable Skills Methodology. The Index owns the longitudinal bookkeeping around that review.

Two repository-boundary cases are recorded:

- **same-ref correction / semantic revalidation** — the accepted upstream `review_ref` stays fixed while stronger evidence or a newer Methodology changes or confirms the assessment;
- **new-ref reassessment** — a newer upstream commit becomes the accepted assessment boundary.

A newer upstream commit does not by itself force an assessment rewrite. First inspect whether it materially changes the evidence relevant to the current assessment under the applicable Methodology.

### Single-target re-assessment (no frozen round)

An explicitly requested re-review of **one already canonical harness** can be accepted
without manufacturing a batch or longitudinal round. Apply the active Skills Methodology,
pin the upstream revision, collect source-first six-function evidence, and submit a
reviewable Index PR. Preserve the immutable `generated_*` origin pair and reconcile the
accepted assessment, `data/catalog.psv` and dependent deterministic projections.

Upon accepted new-ref re-review, append the outcome to the **existing append-only**
`data/reassessment-history.psv` with the compatibility `round_id` value
**`S<Index issue number>`**, for example `S3230`. The original field name is retained
to avoid breaking the PSV schema: an `S` event is **not** a reassessment round
and needs no `reassessments/R*.md` file. A single-target event must have a
real owning Index issue, an accepted Index PR and a successful outcome
(`reassessed-unchanged`, `reassessed-changed` or `same-ref-correction`).
A blocked issue is not a successful ledger event and cannot advance canonical
freshness; the same issue cannot produce two accepted `S` events.

The validator checks previous → checked → accepted source-ref continuity,
dates, active assessment Profile/Methodology pair and latest accepted `review_ref`
for both `R` and `S` events. For an accepted **new ref**, `reviewed_at` equals the
event `checked_at`. The `last_checked_ref`, `last_checked_at` and
`last_reassessment_round` trio is deliberately **round-only**. Never write it
just for `S`; if a harness had previous successful rounds, retain their last
round values even when a later one-off review advances the canonical boundary.

A re-review based on pinned documentation and source inspection does **not**
claim live agent integration tests or **independent secondary** semantic agreement.
Record the limitation; route a distinct fresh-context audit when independently
reproducing a sensitive positive/negative claim is necessary.

### Deprecated universal Profile-impact routing

Historical general-Index releases and frozen reassessment rounds may rely on the Profile's legacy `assessment_impact` / selector facade. Preserve that provenance and do not rewrite those historical contracts.

For future architecture, however, treating Profile-owned impact metadata as a **universal reassessment instruction** is deprecated.

The forward responsibility split is:

```text
Profile version
    → records normative model changes

Skills assessment specification
    → decides how those changes affect its evidence / classification contract

Index
    → applies and records the resulting general-corpus migration or reassessment
```

A future domain-specific assessment may track the same Profile version and legitimately use a different reassessment policy.

## Reassessment rounds

Longitudinal checks are grouped into dated rounds under `reassessments/`.

A round freezes:

- round identifier;
- open/cutoff dates;
- harness scope;
- Profile version;
- Methodology version.

Harnesses admitted after the cutoff enter a later round rather than extending the frozen scope.

Round outcomes and accepted single-target S<issue-number> events share the append-only `data/reassessment-history.psv` ledger. The outcome vocabulary is an Index-local workflow contract because it describes longitudinal bookkeeping, not VSM classification.

A completed successful check records how far upstream was inspected, when it was inspected, under which Profile/Methodology pair it was judged, and whether the canonical general assessment changed.

A blocked check remains in history but does not advance accepted freshness or assessment provenance.

## Freshness and provenance

The canonical general assessment carries the currently accepted boundary and latest successful freshness metadata. Reassessment history remains append-only.

Important distinctions:

- `review_ref` / `reviewed_at` — accepted assessment boundary;
- `profile_version` / `assessment_procedure_version` — contract under which the current assessment was successfully produced or revalidated;
- `generated_profile_version` / `generated_assessment_procedure_version` — immutable generation provenance when known;
- `last_checked_ref` / `last_checked_at` — newest successfully inspected upstream state;
- `assessment_changed_at` — most recent material canonical-assessment change;
- `last_reassessment_round` — latest successful longitudinal round.

`last_checked_ref` may be newer than `review_ref` when later upstream was inspected and found not to require a new accepted assessment boundary.

Do not guess missing legacy generation provenance.

## Longitudinal history

`data/reassessment-history.psv` is append-only. Updating a canonical assessment must not erase earlier review events.

The history connects each actual round or accepted single-target event to its previous accepted boundary, inspected boundary, resulting accepted boundary, review contract, outcome, and evidence reference. The legacy PSV header `round_id` accepts `R<number>` for real frozen rounds and `S<Index issue number>` for accepted one-off re-reviews; it does not imply every row has a round file.

Round-level scope and progress live under `reassessments/`.

## Consumer implementation boundary

The Index contains parsers, validators, and renderers because it must materialize and protect a concrete general corpus revision.

Those implementations may encode compatibility with currently supported Methodology releases, but they do not own the meaning of a publication state or the assessment body contract.

When a Methodology release changes those semantics, the order of work is:

```text
release Methodology in vsm-harness-skills
        ↓
update Index consumer compatibility if required
        ↓
activate the released contract for new work
        ↓
explicitly migrate/revalidate affected general assessments
        ↓
regenerate Index projections
```

A consumer parser accepting or rejecting a token is therefore a compatibility gate, not a competing definition of the Methodology.

## Validation

Repository-level validation includes Index-owned invariants and the version-pinned Skills structural checker.

```bash
python scripts/validate_tldr.py
python scripts/render_tldr.py
python scripts/render_full_a.py --check
python scripts/render_metrics.py --check
python scripts/sync_metrics_readme.py --check
python scripts/check_index.py
python -m unittest discover -s tests -v
```

CI additionally checks the active `vsm-harness-skills` release and validates active-version assessment structure using its `scripts/check_assessment_contract.py`.

## Boundary summary

```text
Profile says what VSM means and versions that model independently.
Skills says what a valid general or domain-specific assessment means.
Index stores accepted general assessment instances and materializes the general corpus.
Domain-specific indexes own their own additional assessment conclusions.
```

## Assessment-directory sharding (Index #55)

Canonical assessment records are stored at `assessments/<slug[:2]>/<slug>.md`, where `slug` is the exact existing assessment filename stem (the stable `harness_id`). The shallow directory sharding avoids exceeding GitHub Contents API's 1,000-entry listing ceiling in one directory. Readers, CI, and preflight accept legacy flat records only to support historical and transitional trees; new assessments belong in the deterministic shard. A mis-sharded path, duplicate ID, or unexpected nested Markdown assessment fails closed.

This is **only a storage-location migration**, not a source revision, VSM re-assessment, contract change, new admission or change to `data/catalog.psv`, `data/signatures.psv`, provenance metadata, or synthesis. The audit and source-byte checks for the physical migration belong to [#55](https://github.com/opensiro/vsm-harness-index/issues/55). Existing external links pointing to old default-branch file paths need consumer updates; old commit-pinned paths continue to resolve historically.

## Assessment identity

Before deriving a path from a project label, `scripts/assessment_preflight.py` checks the existing flat and sharded assessment headers. The same harness in the same repository keeps one history. Forks with distinct GitHub repository IDs have separate identities even when the name, parent or pinned commit is shared. For a new fork the command prefixes the filename with the repository owner immediately, even when the plain project slug is free. Existing files retain their paths.

### Separate identity review

Preflight checks the project, repository and frozen revision against the explicitly linked intake when present. It reads stable IDs by exact project label (ignoring case). Some intakes record only part of the batch, so row position cannot identify a repository. If a recorded ID conflicts with the public repository, stop for review. Even when no ID was recorded, preflight must confirm the complete pinned commit through the current numeric repository ID. It never substitutes the latest revision.

The command reads the public GitHub repository for the frozen row. A redirect, a matching creation time in the catalog or a matching title or revision for an uncataloged proposal can identify an earlier address to check. Only matching GitHub repository IDs can link different addresses. A change of subject still requires review. The date, label and commit alone never establish identity.

The command returns `identity-review` (exit 3) when the source, linked intake or pinned revision cannot be confirmed, an address appears to have changed hands, multiple assessments match, the project label differs or no safe filename is available. The report keeps the batch, row, repository and frozen revision. It lists relevant assessment IDs and the recorded and current GitHub identities when known. It supplies no assessment path.

1. Keep this row under separate consideration. Verify the source, GitHub ID and scope against the frozen evidence. A 404 alone establishes neither deletion nor a new project.
2. Resolve the specific discrepancy through the owning Index process, then run preflight again. Preserve the existing assessment and its history in the meantime.
3. Independent work can continue. Within a sequential board, keep the same `NEXT` row until the existing workflow allows advancement. The report never edits the board, changes a grade, creates an issue or requests an audit.

Ordinary tasks return exit 0. Malformed boards, invalid contracts and transient API failures return exit 2. Local path checks without a GitHub client cannot verify transfers or source availability.

The queue check (`scripts/check_discovery_queues.py`) lists HTTP 404 responses and conflicts with IDs recorded directly in an active issue under `REVIEW`. The rows still count toward queue occupancy and duplicate checks. Duplicate identities across independent queues still fail validation. A successful queue check leaves linked intake and commit verification to preflight for the selected row.
