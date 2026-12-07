# GitHub star distribution (non-canonical)

![Histogram of OpenSiro included harnesses by GitHub stars](github-stars.svg)

A **point-in-time external popularity snapshot**, not an autonomy score, quality
rating, VSM ownership measurement, or admission criterion. GitHub stars change,
and GitHub popularity is neither an assessment criterion nor evidence of S1–S5.

- Included-cohort boundary: `data/catalog.psv` joined to `data/signatures.psv`
  at commit `a5009dfdbe160874094e958f4db73a1a2ae5301f`. Proposed and excluded rows are not counted.
- GitHub observation window (UTC): 2026-12-07T16:56:40Z to 2026-12-07T16:57:39Z.
- Included: **1 379**; observed: **1 353**;
  unavailable: **26** (shown as missing, *not* zero).
- Median: **39** stars; mean: **5 487** stars.
- Under 10: **489** (36.1%);
  under 100: **800** (59.1%);
  at least 10,000: **118** (8.7%).
- Unavailable repository: [proliferate](https://github.com/proliferate-ai/proliferate), [veritas](https://github.com/matiasrodlo/veritas), [korus](https://github.com/surefire-ai/korus), [surogates](https://github.com/invergent-ai/surogates), [polyphemus](https://github.com/polyphemus-ai/release-rehearsal), [harnessdesk](https://github.com/HarnessDesk/HarnessDesk), [codehamr](https://github.com/plaxtoris/codehamr), [few](https://github.com/moloo4ni/few), [visvoai](https://github.com/VisvoAI/visvoai), [shelracode](https://github.com/Shelra/ShelraCode), [qcode](https://github.com/fwtllh-png/QCode), [gopi](https://github.com/cgund98/gopi), [dtadpole-heddle](https://github.com/dtadpole/heddle), [setup-ai-core](https://github.com/kartalbas/setup-ai-core), [coding-orchestrator](https://github.com/davesheffer/coding-orchestrator), [agent-harness-cmabery](https://github.com/CMABERY/agent-harness), [herdsman](https://github.com/jirathip-dev/herdsman), [gifford](https://github.com/smellak/gifford), [nipus-harness](https://github.com/cUDGk/nipus-harness), [rubin-johnson-maestro](https://github.com/rubin-johnson/maestro), [quickcode](https://github.com/devincii-io/QuickCode), [axi](https://github.com/devsohm/axi), [beastron](https://github.com/baokhang83/beastron), [forge-debarshi29](https://github.com/debarshi29/forge), [overseer](https://github.com/Ephasme/overseer), [wombat-go](https://github.com/hoobean1996/wombat-go).

## Histogram

| GitHub stars (bin) | Harnesses | Share of observed |
| --- | ---: | ---: |
| 0 | 162 | 12.0% |
| 1–4 | 212 | 15.7% |
| 5–9 | 115 | 8.5% |
| 10–24 | 130 | 9.6% |
| 25–49 | 86 | 6.4% |
| 50–99 | 95 | 7.0% |
| 100–249 | 124 | 9.2% |
| 250–499 | 77 | 5.7% |
| 500–999 | 82 | 6.1% |
| 1k–2.5k | 78 | 5.8% |
| 2.5k–5k | 28 | 2.1% |
| 5k–10k | 46 | 3.4% |
| 10k–25k | 46 | 3.4% |
| 25k–50k | 35 | 2.6% |
| 50k–100k | 19 | 1.4% |
| 100k+ | 18 | 1.3% |

Bins are **unequal-width categories**; bars show the number of projects in
each category, not a density and not a continuous linear-scale histogram.
The external snapshot is machine-readable at
[`data/github-stars.json`](../data/github-stars.json).

## Refresh and validation

```bash
python scripts/github_stars.py refresh   # network required; uses GITHUB_TOKEN if set
python scripts/github_stars.py render    # offline, from committed snapshot
python scripts/github_stars.py check     # offline; fails if generated outputs drift
python -m unittest tests/test_github_stars.py
```

`refresh` uses GitHub REST API with `GITHUB_TOKEN`, otherwise public GitHub
repository pages. A 404 records `stars: null`, never zero; transient/API
errors **fail the refresh** rather than silently producing partial data.
The source revision and UTC observation window are pinned in the snapshot.
Scheduled refresh automation proposes a separate PR for review; it does not
edit canonical VSM assessments or the main branch directly.
