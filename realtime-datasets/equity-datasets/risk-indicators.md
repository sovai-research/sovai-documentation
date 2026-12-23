---
description: >-
  Here we develop three tables to develop a final score of corporate risk to US
  equities.
icon: shield-cross
---

# Risk Indicators

<!-- BEGIN GENERATED: FACTS -->

| Dataset | History | Rows | Tickers | Rows with a SEID |
|---|---|--:|--:|--:|
| [`corprisk/risks`](../schema/corprisk-risks.md) | 1998-01-02 to 2026-12-18 | 9,515,654 | 21,098 | 98.9% |
| [`corprisk/accounting`](../schema/corprisk-accounting.md) | 1998-01-02 to 2026-12-18 | 9,515,654 | 21,098 | 98.9% |
| [`corprisk/events`](../schema/corprisk-events.md) | 1993-11-12 to 2026-12-18 | 2,096,580 | 17,925 | 99.0% |
| [`corprisk/misstatements`](../schema/corprisk-misstatements.md) | 1998-01-02 to 2026-12-18 | 8,198,482 | 17,012 | 98.9% |

**Publication lag.** 3 to 5 days after the week ends (three exports).

**Point-in-time.** Partly. Filings enter in the week they were made, but every score is a rank against the whole history, later years included.

**Frequency.** Weekly rows, refreshed once a week on Saturday.

Counted in the served files on 2026-12-23. Since 2026-12-23 there is no automatic refresh: the data is refreshed by hand, so check the last date before you rely on it.

<!-- END GENERATED: FACTS -->

`Tutorials` are the best documentation — [<mark style="color:blue;">`Corporate Risk Indicators Tutorial`</mark>](https://colab.research.google.com/github/sovai-research/sovai-public/blob/main/notebooks/datasets/Corporate%20Risk%20Analysis.ipynb)

<table data-column-title-hidden data-view="cards"><thead><tr><th>Category</th><th>Details</th></tr></thead><tbody><tr><td><strong>Input Datasets</strong></td><td>SEC Filings, EDGAR API, Exchange Data.</td></tr><tr><td><strong>Models Used</strong></td><td>Transformations, Simple Maths</td></tr><tr><td><strong>Model Outputs</strong></td><td>Standardized Ratios</td></tr></tbody></table>

## Description

This dataset provides comprehensive corporate risk indicators for US equities, including accounting risk, financial event risk, and misstatement risk.

It combines various financial metrics and event data to generate standardized risk scores, enabling investors to assess and compare company risks across industries for more informed decision-making.

## Data Access

### Accounting Risk

**Accounting Table**: This table offers a snapshot of a company’s financial status based on standard accounting metrics. It is crucial for investors to assess a company's profitability, liquidity, and solvency.

```python
import sovai as sov
df_actg_risk = sov.data("corprisk/accounting")
```

<figure><img src="../../.gitbook/assets/risk_indicators_1 (2).png" alt=""><figcaption></figcaption></figure>

### Financial Event Risk

**Events Table**: Contains data on significant corporate events that could impact a company's financial status or investor perception. This includes mergers, acquisitions, executive changes, regulatory shifts, and other material events.

```python
import sovai as sov
df_events_risk = sov.data("corprisk/events")
```

<figure><img src="../../.gitbook/assets/risk_indicators_2 (2).png" alt=""><figcaption></figcaption></figure>

### Misstatement Risk

**Misstatement Table**: This table highlights the potential risks of financial misstatements in a company’s reporting. A higher score in this table indicates a greater risk or occurrence of financial misstatements, which can be a red flag for investors.

```python
import sovai as sov
df_miss_risk = sov.data("corprisk/misstatements")
```

<figure><img src="../../.gitbook/assets/risk_indicators_3 (2).png" alt=""><figcaption></figcaption></figure>

### Aggregated Risks

Accounting, Event, and Misstatement Risks combined together:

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
* [`corprisk/misstatements`](../schema/corprisk-misstatements.md): Restatement risk, weekly (28 columns)

<!-- END GENERATED: COLUMNS -->

## Use Cases

Understanding these tables is essential for investors:

* **Risk Assessment**: By analyzing the Misstatement and its industry-adjusted tables, investors can gauge the risk associated with a company's financial reporting.
* **Comparative Analysis**: The industry-adjusted tables enable investors to compare companies within the same sector on a like-for-like basis, making the analysis more relevant and accurate.
* **Informed Decision-Making**: Comprehensive data covering raw financials and industry-adjusted scores empowers investors to make well-informed investment decisions.

***
