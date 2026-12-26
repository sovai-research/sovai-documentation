---
description: >-
  Three tables of risk scores for US listed companies, and one that combines
  them.
icon: shield-cross
---

# Risk Indicators

<!-- BEGIN GENERATED: FACTS -->

| Dataset | History | Rows | Tickers | Rows with a SEID |
|---|---|--:|--:|--:|
| [`corprisk/risks`](../schema/corprisk-risks.md) | 1998-01-02 to 2026-12-18 | 8,647,281 | 17,909 | 100% |
| [`corprisk/accounting`](../schema/corprisk-accounting.md) | 1998-01-02 to 2026-12-18 | 8,375,536 | 17,884 | 100% |
| [`corprisk/events`](../schema/corprisk-events.md) | 1993-11-12 to 2026-12-18 | 2,096,580 | 17,925 | 99.9% |
| [`corprisk/misstatements`](../schema/corprisk-misstatements.md) | 1998-01-02 to 2026-12-18 | 7,572,392 | 16,375 | 100% |

**Publication lag.** 3 to 5 days after the week ends (three exports).

**Point-in-time.** Partly. The accounting and event scores use only what was filed by that Friday, and every score is a place within its own week. The score for changed numbers uses the newest number the vendor has for an old quarter, counted from the filing one year later, so it can hold a later change. The sector is today's.

**How stable is the history?** History contains filings the vendor added later, and a small share of old values was corrected or removed. [How much changes](../../get-started/history-stability.md).

**Frequency.** Weekly rows, refreshed once a week on Saturday.

Counted in the served files on 2026-12-23. Since 2026-12-23 there is no automatic refresh: the data is refreshed by hand, so check the last date before you rely on it.

<!-- END GENERATED: FACTS -->

`Tutorials` are the best documentation — [<mark style="color:blue;">`Corporate Risk Indicators Tutorial`</mark>](https://colab.research.google.com/github/sovai-research/sovai-public/blob/main/notebooks/datasets/Corporate%20Risk%20Analysis.ipynb)

<table data-column-title-hidden data-view="cards"><thead><tr><th>Category</th><th>Details</th></tr></thead><tbody><tr><td><strong>Input Datasets</strong></td><td>SEC Filings, EDGAR API, Exchange Data.</td></tr><tr><td><strong>Models Used</strong></td><td>Transformations, Simple Maths</td></tr><tr><td><strong>Model Outputs</strong></td><td>Standardized Ratios</td></tr></tbody></table>

## Description

Risk scores for US listed companies from three sources: accounting ratios, corporate events, and numbers the company later reported differently.

* **Every score is a place from 0 to 1 within its own week,** with a version against the company's own sector.
* **High is risky** in every average and every accounting flag. In the event columns a high value means many events of that kind, good or bad.
* **Accounting and event scores use only what was filed by that date,** as first reported. The score for changed numbers uses the newest number the vendor has for an old quarter, so it can hold a later change.
* **Blank means unknown.** A score needs at least half of its parts, and the overall risk two of its three.

**What it is good for.** The most useful part is the single filing measures: the 17 published accounting scores in [`corprisk/accounting`](../schema/corprisk-accounting.md) and the counts of company filings in [`corprisk/events`](../schema/corprisk-events.md). Each stands on the first Friday by which it was public, so you can feed them into your own model without knowing the future. The combined scores are a summary, not a signal.

## Data Access

### Accounting Risk

**Accounting Table**: This table offers a snapshot of a company’s financial status based on standard accounting metrics. It is crucial for investors to assess a company's profitability, liquidity, and solvency.

```python
import sovai as sov
df_actg_risk = sov.data("corprisk/accounting")
```

<figure><img src="../../.gitbook/assets/risk_indicators_1 (2).png" alt=""><figcaption></figcaption></figure>

The tables of events and of aggregated risks are from 26 December 2026. The other pictures are from 2024 and show the layout, not today's values.

### Financial Event Risk

**Events Table**: Contains data on significant corporate events that could impact a company's financial status or investor perception. This includes mergers, acquisitions, executive changes, regulatory shifts, and other material events.

```python
import sovai as sov
df_events_risk = sov.data("corprisk/events")
```

<figure><img src="../../.gitbook/assets/risk_indicators_2 (2).png" alt=""><figcaption></figcaption></figure>

### Changed Numbers

**Misstatements Table**: how far 21 figures of a past quarter differ from what the company first reported. The difference counts from the company's filing for the same quarter one year later, because that report shows the old quarter again. A higher score means the later numbers look worse than the first ones.

Most of it is ordinary re-reporting (a changed presentation, a sold division, a correction), not an admission of error. We compared the first with the newest number of about 370,000 quarters from 2005 to 2022. In about 80,000 of them revenue, net income, operating cash flow, assets or equity later changed by more than 1%, not counting numbers first reported as zero. About 13% of those were followed within 24 months by a filing that says the old accounts cannot be relied on (8-K item 4.02), and 3% of the quarters without such a change. It is not evidence that the company made a misstatement, whatever the table's name says.

```python
import sovai as sov
df_miss_risk = sov.data("corprisk/misstatements")
```

### Aggregated Risks

The three scores together, with their average:

```python
import sovai as sov
df_miss_risk = sov.data("corprisk/risks")
```

#### All Data

```python
import sovai as sov
df_miss_risk = sov.data("corprisk/risks", full_history=True)
```

<figure><img src="../../.gitbook/assets/risk_indicators_4 (1).png" alt=""><figcaption></figcaption></figure>

## What the scores say about failure

We took 44 weeks from January 2000 to 2021 and asked which companies went bankrupt or were removed from their exchange within a year. Of 10,341 companies, 2,111 did. A company counts once in each of the weeks in which its failure lay less than a year ahead, 3,923 times in all. A result of 0.50 is a coin toss, 1.00 is perfect: it is the share of pairs, one company that failed and one that did not, in which the measure puts the failed one higher. All six are compared on the same rows.

| Measure, risky side | All companies | Among companies of the same size | Same size, and the same on loss or no loss |
|---|--:|--:|--:|
| Market value, low | 0.867 | | |
| Last year's return, low | 0.835 | 0.766 | 0.743 |
| Altman's z, one of the 17 flags | 0.817 | 0.683 | 0.621 |
| **`average` in `corprisk/accounting`** | **0.801** | **0.701** | **0.636** |
| A loss in the last year | 0.730 | 0.616 | |
| Debt to assets, high | 0.654 | 0.659 | 0.654 |

Each figure is uncertain by about 0.01 either way. "Same size" means inside fifths by market value, made anew each week.

Among companies of the same size the accounting average separates later failures from survivors, better than a loss, the debt share or Altman's z alone; market value and last year's return rank them better over all companies. Use it next to size and return, not in their place.

The other scores, in a second test on all rows from 2000 to 2022, say less: `risk` 0.73, `events` 0.61, `misstatement` 0.50. Two of the 17 flags run the other way, `beneish_m_score` with 0.38 and `sloan_ratio` with 0.31. They show aggressive accounting, and failing companies have large losses and so low accruals.

**It misses well-known failures.** In the three months before the bankruptcy filing `risk` was 0.32 on average for Enron (`ENRNQ`, filed 2 December 2001) and 0.26 for Lehman Brothers (`LEHMQ`, 15 September 2008), both below the middle of the scale. A low score is no all-clear.

## Reports

```python
import sovai as sov
sov.plot("corprisk/risks",chart_type="line")
```

<figure><img src="../../.gitbook/assets/risk_indicators_5 (2).png" alt=""><figcaption></figcaption></figure>

## Columns

<!-- BEGIN GENERATED: COLUMNS -->

Every column with its type, unit and meaning, what the date means, and when a row is known:

* [`corprisk/risks`](../schema/corprisk-risks.md): Corporate risk scores, weekly (11 columns)
* [`corprisk/accounting`](../schema/corprisk-accounting.md): Accounting red flags, weekly (22 columns)
* [`corprisk/events`](../schema/corprisk-events.md): Corporate event risk, weekly (44 columns)
* [`corprisk/misstatements`](../schema/corprisk-misstatements.md): Numbers the company later reported differently, weekly (28 columns)

<!-- END GENERATED: COLUMNS -->

## Use Cases

Understanding these tables is essential for investors:

* **Risk Assessment**: See which companies have weak accounting scores, unusual events or numbers that changed after they were first reported.
* **Comparative Analysis**: The industry-adjusted tables enable investors to compare companies within the same sector on a like-for-like basis, making the analysis more relevant and accurate.
* **Informed Decision-Making**: Comprehensive data covering raw financials and industry-adjusted scores empowers investors to make well-informed investment decisions.

***
