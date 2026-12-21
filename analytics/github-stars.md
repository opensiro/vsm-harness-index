# GitHub star distribution (non-canonical)

![Histogram of OpenSiro included harnesses by GitHub stars](github-stars.svg)

A **point-in-time external popularity snapshot**, not an autonomy score, quality
rating, VSM ownership measurement, or admission criterion. GitHub stars change,
and GitHub popularity is neither an assessment criterion nor evidence of S1–S5.

- Included-cohort boundary: `data/catalog.psv` joined to `data/signatures.psv`
  at commit `ad425ffc80d388abc94cdad8f979586d3a18d043`. Proposed and excluded rows are not counted.
- GitHub observation window (UTC): 2026-12-21T12:55:54Z to 2026-12-21T12:57:06Z.
- Included: **1 466**; observed: **1 437**;
  unavailable: **29** (shown as missing, *not* zero).
- Median: **30** stars; mean: **5 257** stars.
- Under 10: **535** (37.2%);
  under 100: **875** (60.9%);
  at least 10,000: **120** (8.4%).
- Unavailable repository: [proliferate](https://github.com/proliferate-ai/proliferate), [veritas](https://github.com/matiasrodlo/veritas), [korus](https://github.com/surefire-ai/korus), [surogates](https://github.com/invergent-ai/surogates), [polyphemus](https://github.com/polyphemus-ai/release-rehearsal), [codehamr](https://github.com/plaxtoris/codehamr), [few](https://github.com/moloo4ni/few), [visvoai](https://github.com/VisvoAI/visvoai), [shelracode](https://github.com/Shelra/ShelraCode), [qcode](https://github.com/fwtllh-png/QCode), [gopi](https://github.com/cgund98/gopi), [dtadpole-heddle](https://github.com/dtadpole/heddle), [setup-ai-core](https://github.com/kartalbas/setup-ai-core), [coding-orchestrator](https://github.com/davesheffer/coding-orchestrator), [agent-harness-cmabery](https://github.com/CMABERY/agent-harness), [gifford](https://github.com/smellak/gifford), [nipus-harness](https://github.com/cUDGk/nipus-harness), [rubin-johnson-maestro](https://github.com/rubin-johnson/maestro), [agentwork](https://github.com/Sinkear/agentwork), [quickcode](https://github.com/devincii-io/QuickCode), [axi](https://github.com/devsohm/axi), [cuijiejie-open-agent-harness](https://github.com/cuijiejie/open-agent-harness), [piglet](https://github.com/mcpcpc/piglet), [beastron](https://github.com/baokhang83/beastron), [forge-debarshi29](https://github.com/debarshi29/forge), [dcode](https://github.com/dikaofcx/dcode), [overseer](https://github.com/Ephasme/overseer), [wombat-go](https://github.com/hoobean1996/wombat-go), [jani](https://github.com/ifinsta/jani).

## Histogram

| GitHub stars (bin) | Harnesses | Share of observed |
| --- | ---: | ---: |
| 0 | 185 | 12.9% |
| 1–4 | 229 | 15.9% |
| 5–9 | 121 | 8.4% |
| 10–24 | 150 | 10.4% |
| 25–49 | 92 | 6.4% |
| 50–99 | 98 | 6.8% |
| 100–249 | 124 | 8.6% |
| 250–499 | 83 | 5.8% |
| 500–999 | 80 | 5.6% |
| 1k–2.5k | 81 | 5.6% |
| 2.5k–5k | 31 | 2.2% |
| 5k–10k | 43 | 3.0% |
| 10k–25k | 48 | 3.3% |
| 25k–50k | 35 | 2.4% |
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
