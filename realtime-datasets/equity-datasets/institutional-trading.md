---
description: >-
  The dataset provides a comprehensive analysis of institutional investment
  behaviors, strategies, and portfolio dynamics assist professional investors in
  making informed decisions.
icon: piano-keyboard
---

# Institutional Trading

<!-- BEGIN GENERATED: FACTS -->

{% hint style="danger" %}
**Do not test a strategy over all companies with this table yet.** It holds about 5,000 tickers: those with the most holdings on record since 2013, out of the ones that funds reported in the last 180 days. Two groups are missing. Companies that nobody reports any more have no rows for any year, such as VMware, Celgene, Xilinx and Skechers. Most companies listed since 2024 are missing too: of the 106 that 200 or more funds held on 30 September 2026, 38 are in the table. Figma, Medline and Chime are not. A few companies that are gone run on instead, because a fund still names them: Time Warner (`TWX`), Twitter (`TWTR`) and Activision (`ATVI`) have rows up to 30 September 2026. A corrected history is being prepared.
{% endhint %}

| Dataset | History | Rows | Tickers | Rows with a SEID |
|---|---|--:|--:|--:|
| [`institutional/trading`](../schema/institutional-trading.md) | 2016-12-31 to 2026-09-30 | 187,374 | 4,999 | 99.5% |
| [`institutional/flow_prediction`](../schema/institutional-flow_prediction.md) | 2016-12-31 to 2026-09-30 | 187,374 | 4,999 | 99.5% |

**Publication lag.** 56 days after the quarter end (one export). A quarter holds what was filed with the SEC up to day 55 after it.

**Point-in-time.** No. Holdings carry the quarter-end date and are complete only from day 56 after it, and past flow predictions come from a model trained on the same history.

**How stable is the history?** History contains filings the vendor added later, and a small share of old values was corrected or removed. [How much changes](../../get-started/history-stability.md).

**Frequency.** Quarterly rows. Refreshed twice a quarter: on the 20th of the month in which filings are due (February, May, August, November) and again on the 20th of the next month to pick up late filings.

Counted in the served files on 2026-12-23. Since 2026-12-23 there is no automatic refresh: the data is refreshed by hand, so check the last date before you rely on it.

<!-- END GENERATED: FACTS -->

`Tutorials` are the best documentation — [<mark style="color:blue;">`Insitutional Trading Tutorial`</mark>](https://colab.research.google.com/github/sovai-research/sovai-public/blob/main/notebooks/datasets/Insitutional%20Holdings.ipynb)

<table data-column-title-hidden data-view="cards"><thead><tr><th>Category</th><th>Details</th></tr></thead><tbody><tr><td><strong>Input Datasets</strong></td><td>13F Filings, Market Data</td></tr><tr><td><strong>Models Used</strong></td><td>Simple Calculations, Aggregations</td></tr><tr><td><strong>Model Outputs</strong></td><td>Standardized Ratios</td></tr></tbody></table>

## Description

This dataset provides comprehensive analysis of institutional investment behaviors, including metrics on fund ratios, growth, derivative usage, and portfolio dynamics.

Use it to study what large holders own and how it changes.

## Data Access

#### Latest Data

```python
import sovai as sov
df_institute = sov.data("institutional/trading")
```

<figure><img src="../../.gitbook/assets/institutional_trading_1 (2).png" alt=""><figcaption></figcaption></figure>

Pictures are from 2024 and show the layout, not today's values.

#### All Data

This data is around 1GB if you download the entire dataset.

```python
import sovai as sov
df_institute = sov.data("institutional/trading", full_history=True)
```

#### Filtered Data

```python
import sovai as sov
df_institute = sov.data("institutional/trading", start_date="2004-04-30", tickers=["MSFT"])
```

## Reports

### Grouped ranking

```python
import sovai as sov
sov.report("institutional/flow_prediction", report_type="ranking")
```

<figure><img src="../../.gitbook/assets/institutional_trading_2 (3).png" alt=""><figcaption></figcaption></figure>

## Plots

### Institutional Flow Prediction

```python
import sovai as sov
sov.plot("institutional", chart_type="prediction")
```

<figure><img src="../../.gitbook/assets/institutional_trading_3 (2).png" alt=""><figcaption></figcaption></figure>

### Grouped Plot

```python
import sovai as sov
sov.plot("institutional", chart_type="flows")
```

<figure><img src="../../.gitbook/assets/institutional_trading_4 (2).png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/institutional_trading_5 (3).png" alt=""><figcaption></figcaption></figure>

## Columns

<!-- BEGIN GENERATED: COLUMNS -->

Every column with its type, unit and meaning, what the date means, and when a row is known:

* [`institutional/trading`](../schema/institutional-trading.md): Institutional trading signals (13F), quarterly (113 columns)
* [`institutional/flow_prediction`](../schema/institutional-flow_prediction.md): Institutional flow prediction (13F), quarterly (4 columns)

<!-- END GENERATED: COLUMNS -->

## Use Cases

This dataset provides a comprehensive analysis of institutional investment behaviors, strategies, and portfolio dynamics. It covers various aspects like fund ratios, growth metrics, derivative concentrations, shareholder dynamics, and more. The data is designed to assist professional investors in understanding market trends, evaluating investment strategies, and making informed decisions.

* **Market Trend Analysis:** Understand broad market trends by analyzing growth metrics and standard deviations.
* **Risk Assessment:** Evaluate the risk profiles of different funds and strategies using volatility and diversification metrics.
* **Strategy Evaluation:** Assess and compare the effectiveness of different investment strategies.
* **Investment Decision Making:** Utilize historical data and flow metrics to make informed investment decisions.

***
