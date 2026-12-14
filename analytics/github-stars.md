# GitHub star distribution (non-canonical)

![Histogram of OpenSiro included harnesses by GitHub stars](github-stars.svg)

A **point-in-time external popularity snapshot**, not an autonomy score, quality
rating, VSM ownership measurement, or admission criterion. GitHub stars change,
and GitHub popularity is neither an assessment criterion nor evidence of S1–S5.

- Included-cohort boundary: `data/catalog.psv` joined to `data/signatures.psv`
  at commit `9da02f9a6af86d595fbec18980e33a0b19f3b8c6`. Proposed and excluded rows are not counted.
- GitHub observation window (UTC): 2026-12-14T22:31:20Z to 2026-12-14T22:32:41Z.
- Included: **1 443**; observed: **1 416**;
  unavailable: **27** (shown as missing, *not* zero).
- Median: **32.0** stars; mean: **5 295** stars.
- Under 10: **524** (37.0%);
  under 100: **853** (60.2%);
  at least 10,000: **120** (8.5%).
- Unavailable repository: [proliferate](https://github.com/proliferate-ai/proliferate), [veritas](https://github.com/matiasrodlo/veritas), [korus](https://github.com/surefire-ai/korus), [surogates](https://github.com/invergent-ai/surogates), [polyphemus](https://github.com/polyphemus-ai/release-rehearsal), [codehamr](https://github.com/plaxtoris/codehamr), [few](https://github.com/moloo4ni/few), [visvoai](https://github.com/VisvoAI/visvoai), [shelracode](https://github.com/Shelra/ShelraCode), [qcode](https://github.com/fwtllh-png/QCode), [gopi](https://github.com/cgund98/gopi), [dtadpole-heddle](https://github.com/dtadpole/heddle), [setup-ai-core](https://github.com/kartalbas/setup-ai-core), [coding-orchestrator](https://github.com/davesheffer/coding-orchestrator), [agent-harness-cmabery](https://github.com/CMABERY/agent-harness), [gifford](https://github.com/smellak/gifford), [nipus-harness](https://github.com/cUDGk/nipus-harness), [rubin-johnson-maestro](https://github.com/rubin-johnson/maestro), [quickcode](https://github.com/devincii-io/QuickCode), [axi](https://github.com/devsohm/axi), [cuijiejie-open-agent-harness](https://github.com/cuijiejie/open-agent-harness), [piglet](https://github.com/mcpcpc/piglet), [beastron](https://github.com/baokhang83/beastron), [forge-debarshi29](https://github.com/debarshi29/forge), [overseer](https://github.com/Ephasme/overseer), [wombat-go](https://github.com/hoobean1996/wombat-go), [jani](https://github.com/ifinsta/jani).

## Histogram

| GitHub stars (bin) | Harnesses | Share of observed |
| --- | ---: | ---: |
| 0 | 178 | 12.6% |
| 1–4 | 223 | 15.7% |
| 5–9 | 123 | 8.7% |
| 10–24 | 146 | 10.3% |
| 25–49 | 87 | 6.1% |
| 50–99 | 96 | 6.8% |
| 100–249 | 130 | 9.2% |
| 250–499 | 79 | 5.6% |
| 500–999 | 80 | 5.6% |
| 1k–2.5k | 82 | 5.8% |
| 2.5k–5k | 29 | 2.0% |
| 5k–10k | 43 | 3.0% |
| 10k–25k | 48 | 3.4% |
| 25k–50k | 35 | 2.5% |
| 50k–100k | 19 | 1.3% |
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
