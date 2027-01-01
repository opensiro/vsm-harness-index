# VSM Harness Index

VSM Harness Index is the evidence-backed corpus of real agent-harness assessments in the OpenSiro VSM ecosystem.

## I'm human

- **I don't understand any of this:** [Show me the visual map](https://opensiro.com/vsm.html) — a direct, illustrated introduction to the VSM approach.
- **Web overview:** [opensiro.com](https://opensiro.com)
- **Index introduction:** [VSM Harness Index](https://opensiro.com/vsm-index.html)
- **Browse harnesses (paginated):** [Harness Monitor](https://opensiro.com/harness-monitor.html)
- **Browse harnesses (full table):** [Server Edition](https://opensiro.com/harness-server.html)
- **Browse harnesses (Markdown):** [TLDR.md](TLDR.md)
- **Autonomy rankings:** [RANKINGS.md](RANKINGS.md)
- **Full-A assessments:** [FULL_A.md](FULL_A.md)
- **Repository statistics:** [Corpus metrics](METRICS.md)
- **Data provenance and licenses:** [Sources and attribution](SOURCES.md)
- **GitHub stars histogram:** [Popularity snapshot](analytics/github-stars.md) (external, non-canonical)
- **How do I contribute?** [Contribute to OpenSiro with AI](https://github.com/opensiro/vsm-oss-organization/blob/main/CONTRIBUTE_WITH_AI.md)

Browse assessments, compare autonomy signatures, and inspect evidence without first learning the OpenSiro control structure. The contribution guide provides a copy-paste route for working with an AI agent.

The [VSM Harness Profile](https://github.com/opensiro/vsm-harness-profile/blob/main/PROFILE.md) defines **S1** (operations), **S2** (coordination), **S3** (current control), **S3*** (direct audit), **S4** (adaptation), and **S5** (identity and policy). The [assessment Methodology](https://github.com/opensiro/vsm-harness-skills/blob/main/SYNTHESIS.md) explains the ownership states: `A` (agent-owned), `C` (constructor-composable), `P` (parent-assisted), optional parent paths `A(P)` / `C(P)`, `—` (no supplied path), and `?` (insufficient evidence). These are not product-quality or safety ratings.

**Follow the evidence:** [Henterprise](assessments/he/henterprise.md) illustrates Full-A coverage; [Onion Harness](assessments/on/onion-harness.md) illustrates mixed ownership. Each assessment records a pinned upstream `review_ref`, implementation evidence, and limitations. **Full-A** means agent-owned coverage across all six functions, not a certification of organizational viability.

## I'm AI

Treat this README as the public handoff surface, then continue with the current shared [`START_HERE.md`](https://github.com/opensiro/vsm-oss-organization/blob/main/START_HERE.md). For already tracked work use the shared [`TODO.md`](https://github.com/opensiro/vsm-oss-organization/blob/main/TODO.md); for new, unclassified, cross-repository, or authority-sensitive work use [`CONTRIBUTOR_START.md`](https://github.com/opensiro/vsm-oss-organization/blob/main/CONTRIBUTOR_START.md).

If the bootstrap resolves Index work to this repository, repository-local assessment instances, accepted corpus state, provenance, reassessment bookkeeping, generated views, validation, and admission remain authoritative here.

## Choosing work

If the request names a specific Index issue, assessment, file, or concrete change, work from that owning artifact.

If the request is open-ended — for example, “continue current work”, “pick up the next task”, or “find something useful to work on” — start with the shared [`OpenSiro VSM OSS TODO`](https://github.com/opensiro/vsm-oss-organization/blob/main/TODO.md), then follow the selected issue back to its owning repository. **Do not choose current work by scanning open issues or unfinished batches.**

For new, unclassified, or cross-repository work, use the [`OpenSiro VSM OSS contributor entry`](https://github.com/opensiro/vsm-oss-organization/blob/main/CONTRIBUTOR_START.md). The selected owning issue/repository remains authoritative for task scope, evidence, validation, and acceptance.

The ownership chain is intentionally split:

```text
vsm-harness-profile
    organizational semantics
        ↓
vsm-harness-skills
    assessment + classification + synthesis Methodology
        ↓
vsm-harness-index
    accepted corpus + provenance + generated views
```

The Index does **not** define VSM functions, publication-state semantics, or the assessment artifact format.

- [VSM Harness Profile](https://github.com/opensiro/vsm-harness-profile/blob/main/PROFILE.md) is authoritative for VSM semantics.
- [`assess-vsm-harness`](https://github.com/opensiro/vsm-harness-skills/tree/main/skills/assess-vsm-harness) is authoritative for standalone assessment procedure, format, and classification.
- [`vsm-harness-skills/SYNTHESIS.md`](https://github.com/opensiro/vsm-harness-skills/blob/main/SYNTHESIS.md) is authoritative for cohort-relative synthesis and deterministic ranking projection.
- [`docs/general-assessment.md`](docs/general-assessment.md) defines this repository's general-assessment scope and its boundary with future domain-specific indexes.
- [`INDEXING.md`](INDEXING.md) defines Index-local intake, provenance, reassessment bookkeeping, and publication/materialization rules; [`docs/assessment-lifecycle.md`](docs/assessment-lifecycle.md) owns the publication lifecycle.

The primary artifact flow is:

```text
repository @ pinned revision
        ↓
assessment produced under Profile + Methodology
        ↓
assessments/<harness_id[:2]>/<harness_id>.md
        ↓
        ├── cohort synthesis → data/signatures.psv → TLDR.md
        └── deterministic projection → RANKINGS.md / derived views
```

`data/catalog.psv` is deliberately separate. It is discovery/order/provenance infrastructure and contains no VSM classifications.

<!-- VSM INDEX METRICS:START -->
## Corpus snapshot

| Included | Catalog | Reassessments | Full-A |
| ---: | ---: | ---: | ---: |
| **1504** | 1623 | 102 | 2 |

Active semantic contract: **Profile 0.2.4 / Methodology 0.3.10**.

[Full metrics](METRICS.md) · [Machine-readable metrics](data/metrics.json)
<!-- VSM INDEX METRICS:END -->

## Assessments

`assessments/<first-two-slug-characters>/<harness_id>.md` contains accepted repository-relative findings at a pinned revision.

Adding another harness must not change an existing assessment merely because the comparison cohort changed.

The assessment body, required evidence fields, allowed publication notation, negative-state requirements, parent-mode rules, and function-specific decision tests are all owned by the active `vsm-harness-skills` Methodology rather than repeated here.

CI checks out the version-pinned active Skills release and runs its structural assessment contract checker before accepting active-version artifacts.

## Signatures

`data/signatures.psv` contains cohort-relative signatures generated by applying the Skills synthesis procedure to accepted standalone assessments in stable catalog order.

A signature may change when an earlier comparison item is admitted or corrected. It must never rewrite the underlying standalone assessment merely to make the row distinct.

`TLDR.md` is the materialized public view of those signatures.

## Rankings and derived views

For a non-canonical, date-inferred breakdown of ChatGPT Chat model eras used in assessment production, see [Assessment by model era](analytics/assessed-by-model.md). This is not per-run model attestation.

`RANKINGS.md`, `FULL_A.md`, metrics, and analytics are deterministic materializations from canonical Index data under the active Methodology projection rules.

They are not independent assessment layers and they do not own publication-state meaning.

The rendering code in this repository is a **consumer implementation** of `vsm-harness-skills/SYNTHESIS.md`. A future Methodology change may require an explicit consumer-compatibility update here before the new contract is activated or migrated through the corpus.

## Corrections and reassessments

Open an `[Assessment re-review]` issue when stronger primary evidence may change an accepted assessment or when a newer upstream revision materially changes the reviewed harness.

Index bookkeeping distinguishes:

- **same-ref correction / semantic revalidation** — the accepted `review_ref` remains fixed;
- **new-ref reassessment** — a newer upstream commit becomes the accepted review boundary.

How the repository is semantically reassessed comes from the applicable Skills Methodology. How the accepted boundary, freshness, history, signatures, and generated views are recorded is Index-local.

See [CONTRIBUTING.md](CONTRIBUTING.md), [INDEXING.md](INDEXING.md), and `reassessments/`.

## Continuous index

New candidates follow:

```text
discover → deduplicate → queue → pin → assess → admit → synthesize → regenerate → validate → reassess
```

`data/catalog.psv` owns discovery/order/provenance; `assessments/` stores accepted repository-relative research artifacts; `data/signatures.psv` stores cohort-relative synthesis results; generated Markdown and analytics are materialized views.

## Contributing and organization

Use this repository for harness discovery/intake, assessment instances, reassessment history, catalog/provenance maintenance, signatures, generated Index views, and Index-local tooling.

For **currently tracked work across the bounded VSM Harness OSS group**, start with the shared [`OpenSiro VSM OSS TODO`](https://github.com/opensiro/vsm-oss-organization/blob/main/TODO.md). When it selects an Index task, return to the linked Index issue: that issue remains authoritative for the batch/row, frozen `review_ref`, evidence boundary, validation and admission state.

Use `vsm-harness-skills` for changes to assessment format, classification procedure, publication states, synthesis semantics, and ranking projection.

Use `vsm-harness-profile` for changes to VSM semantics.

For questions about contributor authority, escalation, cross-repository coordination, current-work ordering, or the shared OpenSiro control plane, use [`opensiro/vsm-oss-organization`](https://github.com/opensiro/vsm-oss-organization).

## Validation

```bash
python scripts/validate_tldr.py
python scripts/render_tldr.py
python scripts/render_full_a.py --check
python scripts/render_metrics.py --check
python scripts/sync_metrics_readme.py --check
python scripts/check_index.py
python -m unittest discover -s tests -v
```

CI additionally validates active-version assessment structure using the version-pinned checker from `vsm-harness-skills`.

## License

Repository code and original documentation are licensed under [Apache License 2.0](LICENSE). The adapted discovery dataset and generated comparative views retain the licensing described in [SOURCES.md](SOURCES.md).