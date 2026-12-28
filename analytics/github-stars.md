# GitHub star distribution (non-canonical)

![Histogram of OpenSiro included harnesses by GitHub stars](github-stars.svg)

A **point-in-time external popularity snapshot**, not an autonomy score, quality
rating, VSM ownership measurement, or admission criterion. GitHub stars change,
and GitHub popularity is neither an assessment criterion nor evidence of S1–S5.

- Included-cohort boundary: `data/catalog.psv` joined to `data/signatures.psv`
  at commit `c74c6653d4843100479dc8b0ca9c2c3b854302ab`. Proposed and excluded rows are not counted.
- GitHub observation window (UTC): 2026-12-28T14:12:24Z to 2026-12-28T14:13:23Z.
- Included: **1 491**; observed: **1 454**;
  unavailable: **37** (shown as missing, *not* zero).
- Median: **29.5** stars; mean: **5 237** stars.
- Under 10: **549** (37.8%);
  under 100: **888** (61.1%);
  at least 10,000: **120** (8.3%).
- Unavailable repository: [proliferate](https://github.com/proliferate-ai/proliferate), [veritas](https://github.com/matiasrodlo/veritas), [korus](https://github.com/surefire-ai/korus), [surogates](https://github.com/invergent-ai/surogates), [polyphemus](https://github.com/polyphemus-ai/release-rehearsal), [agent-runtime-mattbusel](https://github.com/Mattbusel/agent-runtime), [codehamr](https://github.com/plaxtoris/codehamr), [few](https://github.com/moloo4ni/few), [visvoai](https://github.com/VisvoAI/visvoai), [shelracode](https://github.com/Shelra/ShelraCode), [qcode](https://github.com/fwtllh-png/QCode), [herd](https://github.com/NickGuAI/Herd), [gopi](https://github.com/cgund98/gopi), [ada](https://github.com/black141312/ada), [dtadpole-heddle](https://github.com/dtadpole/heddle), [setup-ai-core](https://github.com/kartalbas/setup-ai-core), [coding-orchestrator](https://github.com/davesheffer/coding-orchestrator), [agentworks](https://github.com/manishiitg/agentworks), [aris-agent](https://github.com/tauhb/aris-agent), [agent-harness-cmabery](https://github.com/CMABERY/agent-harness), [gifford](https://github.com/smellak/gifford), [nipus-harness](https://github.com/cUDGk/nipus-harness), [rubin-johnson-maestro](https://github.com/rubin-johnson/maestro), [agentwork](https://github.com/Sinkear/agentwork), [quickcode](https://github.com/devincii-io/QuickCode), [axi](https://github.com/devsohm/axi), [cuijiejie-open-agent-harness](https://github.com/cuijiejie/open-agent-harness), [piglet](https://github.com/mcpcpc/piglet), [beastron](https://github.com/baokhang83/beastron), [forge-debarshi29](https://github.com/debarshi29/forge), [dcode](https://github.com/dikaofcx/dcode), [hrn-lunateque](https://github.com/lunateque/hrn), [everpeace](https://github.com/VinceTree/Everpeace), [overseer](https://github.com/Ephasme/overseer), [wombat-go](https://github.com/hoobean1996/wombat-go), [jani](https://github.com/ifinsta/jani), [mini-harness-isostress](https://github.com/isostress/mini-harness).

## Histogram

| GitHub stars (bin) | Harnesses | Share of observed |
| --- | ---: | ---: |
| 0 | 199 | 13.7% |
| 1–4 | 227 | 15.6% |
| 5–9 | 123 | 8.5% |
| 10–24 | 150 | 10.3% |
| 25–49 | 94 | 6.5% |
| 50–99 | 95 | 6.5% |
| 100–249 | 126 | 8.7% |
| 250–499 | 83 | 5.7% |
| 500–999 | 81 | 5.6% |
| 1k–2.5k | 80 | 5.5% |
| 2.5k–5k | 32 | 2.2% |
| 5k–10k | 44 | 3.0% |
| 10k–25k | 48 | 3.3% |
| 25k–50k | 35 | 2.4% |
| 50k–100k | 19 | 1.3% |
| 100k+ | 18 | 1.2% |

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
