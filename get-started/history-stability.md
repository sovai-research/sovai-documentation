---
description: >-
  How much of the past changes in the vendor's files behind the price, filing and
  ownership datasets, measured on snapshots.
icon: clock-rotate-left
---

# How stable is the history

A filing from 2015 should read the same today as it did last year. Almost always it does. But the vendor whose
files are behind the price, filing and ownership datasets adds, corrects and removes a small share of old
rows. A backtest cannot see this: a row that was added last month carries its old date.

So we measured it. We took two older copies of the vendor's files and compared them, row by row, with the
copy of 21 December 2026. Only rows that both copies should hold were compared.

| Source file | Compared with | Changed | Blank then, filled now | Added later | Gone |
|---|---|--:|--:|--:|--:|
| Quarterly accounts | September 2024 | 0.41% | 0.36% | 2.59% | 1.34% |
| Annual accounts | September 2024 | 0.50% | 0.06% | 2.39% | 1.37% |
| Quarterly accounts | 8 October 2026 | 0.25% | 0.07% | 0.28% | 0.08% |
| Annual accounts | 8 October 2026 | 0.20% | 0.03% | 0.35% | 0.11% |
| Insider trades | 8 October 2026 | 0.00% | 0.00% | 0.11% | 0.03% |
| 13F holdings | 8 October 2026 | 0.80% | 0.00% | 0.03% | 0.02% |
| Prices as traded | 8 October 2026 | 0.07% | 0.00% | 0.20% | 0.06% |
| Prices adjusted for splits | 8 October 2026 | 1.08% | 0.00% | 0.26% | 0.12% |
| Market values | 8 October 2026 | 0.47% | 0.00% | 0.23% | 0.09% |
| Corporate actions | 8 October 2026 | 0.70% | 0.00% | 0.90% | 0.35% |

Measured on 2026-12-23.

## How to read it

* **Changed:** a number in the row differs by more than 1%. For accounts that is at least one of revenue, net income,
  operating cash flow, total assets and equity.
* **Blank then, filled now:** the older copy had no number there.
* **Added later:** the row is in the new copy only. The largest additions are whole companies, with 25 years of
  filings or more at once.
* **Gone:** the row is in the older copy only.
* A row that only got a new ticker counts as none of these.
* Insider trades, 13F holdings, prices and market values were measured on a sample: one in six insiders, one in 25
  investors, one in 40 trading days. The others were measured in full.

## What it means for you

* **History contains filings the vendor added later.** They carry the date on which they were filed, not the date on which
  they were added. A backtest that starts in 2010 can hold a company that this file did not have in 2010.
* **A share split changes the adjusted price of every earlier day.** That is how adjusted prices work: 1.08%
  changed since October, against 0.07% of the prices as traded. Returns stay the same, except for the rounding to 0.001 dollars, which matters for an old price of a few
  cents. For the price as it was on the day, use `closeunadj` in [`market/prices`](../realtime-datasets/schema/market-prices.md).
* **You can check it from October 2026.** We have kept every weekly or monthly snapshot of these files since 8 October 2026.

These numbers are about the source files. Datasets that SovAI calculates from them, such as rankings and model scores, can change for
other reasons too: each page says so under "Can history change?".
