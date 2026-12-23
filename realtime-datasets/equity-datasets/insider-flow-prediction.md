---
description: >-
  More than 60+ insider trading features helpful for machine learning, including
  a flow prediction value.
icon: user-ninja
---

# Insider Flow Prediction

<!-- BEGIN GENERATED: FACTS -->

| Dataset | History | Rows | Tickers | Rows with a SEID |
|---|---|--:|--:|--:|
| [`insider/trading`](../schema/insider-trading.md) | 2008-12-26 to 2026-12-18 | 3,911,282 | 8,875 | 99.1% |

**Publication lag.** 3 days at the last export: the week ending Friday 18 December 2026 was served on Monday 21 December. In November it was 19 days, because the source was late.

**Point-in-time.** Yes. Every number uses filings and prices dated up to its Friday, later splits change nothing, and the flow prediction is fitted only on returns that had ended by then. (Rebuilt with inputs cut at 2012-06-29, 2016-09-30 and 2022-07-15: no row up to those dates changed; rebuilt after a made-up later split of every company: no value changed.)

**How stable is the history?** History contains filings the vendor added later, and a small share of old values was corrected or removed. [How much changes](../../get-started/history-stability.md).

**Frequency.** Weekly rows, refreshed once a week.

Counted in the served files on 2026-12-23. Since 2026-12-23 there is no automatic refresh: the data is refreshed by hand, so check the last date before you rely on it.

<!-- END GENERATED: FACTS -->

`Tutorials` are the best documentation — [<mark style="color:blue;">`Insider Flow Prediction Tutorial`</mark>](https://colab.research.google.com/github/sovai-research/sovai-public/blob/main/notebooks/datasets/Insider%20Trading.ipynb)

<table data-column-title-hidden data-view="cards"><thead><tr><th>Category</th><th>Details</th></tr></thead><tbody><tr><td><strong>Input Datasets</strong></td><td>Insider Filings, Market Data</td></tr><tr><td><strong>Models Used</strong></td><td>Machine Learning (Gradient Boost)</td></tr><tr><td><strong>Model Outputs</strong></td><td>Percentile Outputs (Relative)</td></tr></tbody></table>

## Description

This dataset ranks companies by what their insiders did in the last 52 weeks: how much they acquired and disposed of, how large that was against the usual trade of the company's insiders, which insiders acted, and how that changed. Every column is a percentile rank among the companies of the same week, and is empty where the number is unknown.

It offers investors and regulators valuable insights into insider trading strategies, market effects, and potential signaling, enabling more informed decision-making and risk assessment in the context of insider activities.

## Data Access

#### Latest Data

```python
import sovai as sov
df_insider = sov.data("insider/trading")
```

<figure><img src="../../.gitbook/assets/insider_flow_prediction_1.png" alt=""><figcaption></figcaption></figure>

#### All Data

This data is around 1GB if you download the entire dataset.

```python
import sovai as sov
df_insider = sov.data("insider/trading", full_history=True)
```

<figure><img src="../../.gitbook/assets/insider_flow_prediction_1.png" alt=""><figcaption></figcaption></figure>

#### Filtered Dataset

```python
import sovai as sov
df_insider = sov.data("insider/trading", start_date="2020-01-03", tickers=["MSFT"])
```

## Plots

### Percentile Progression

```python
import sovai as sov
sov.plot("insider", chart_type="percentile", ticker="AAPL")
```

### Insider Flow Prediction

```python
import sovai as sov
sov.plot("insider", chart_type="prediction")
```

### Grouped Plot

```python
import sovai as sov
sov.plot("insider", chart_type="flows")
```

## Columns

<!-- BEGIN GENERATED: COLUMNS -->

Every column with its type, unit and meaning, what the date means, and when a row is known:

* [`insider/trading`](../schema/insider-trading.md): Insider trading signals, weekly (72 columns)

<!-- END GENERATED: COLUMNS -->

## Use Cases

This dataset provides a comprehensive analysis of insider trading behaviors, strategies, and portfolio dynamics. It covers various aspects like transaction ratios, market impact metrics, ownership dynamics, and more. The data is designed to assist investors and regulators in understanding insider trading patterns, evaluating the impact of insider transactions, and making informed decisions.Use

* Market Impact Analysis: Understand the impact of insider transactions on market prices and liquidity.
* Risk Assessment: Evaluate the risk profiles of different insider trading strategies and behaviors.
* Investment Decision Making: Utilize insider trading data to make informed investment decisions.

***
