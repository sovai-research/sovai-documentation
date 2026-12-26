---
description: >-
  The dataset provides a comprehensive analysis of institutional investment
  behaviors, strategies, and portfolio dynamics assist professional investors in
  making informed decisions.
icon: piano-keyboard
---

# Institutional Trading

<!-- BEGIN GENERATED: FACTS -->

| Dataset | History | Rows | Tickers | Rows with a SEID |
|---|---|--:|--:|--:|
| [`institutional/trading`](../schema/institutional-trading.md) | 2016-12-31 to 2026-09-30 | 318,677 | 14,051 | 100% |
| [`institutional/flow_prediction`](../schema/institutional-flow_prediction.md) | 2016-12-31 to 2026-09-30 | 318,677 | 14,051 | 100% |

**Publication lag.** At least 56 days after the quarter end (one export), to the day in `public_date`: 83 days for 2026-09-30 and 175 for 2026-06-30. A quarter holds what was filed with the SEC up to day 55 after it.

**Point-in-time.** Yes, from the day in `public_date`: day 56 after the quarter end up to 2026-03-31, and 22 December 2026 for 2026-06-30 and 2026-09-30. Reports that the SEC's index shows to be later do not change a closed quarter. For a few reports we cannot tell: at most 0.021% of a quarter's holdings where we could check. Each flow prediction comes from a model that saw only outcomes known by then.

**How stable is the history?** History contains filings the vendor added later, and a small share of old values was corrected or removed. [How much changes](../../get-started/history-stability.md).

**Frequency.** Quarterly rows, refreshed once a quarter from day 56 after its end (late February, May, August and November).

Counted in the served files on 2026-12-26. Since 2026-12-23 there is no automatic refresh: the data is refreshed by hand, so check the last date before you rely on it.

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

The first picture is from 26 December 2026. The others are from 2024 and show the layout, not today's values.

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

#### Only what was known on a day

`date` is the end of the quarter, about eight weeks before anyone could know the row. For a backtest, keep the rows whose `public_date` has come:

```python
import sovai as sov
df_institute = sov.data("institutional/trading", tickers=["MSFT"], full_history=True)
known = df_institute[df_institute["public_date"] <= "2026-11-01"]
```

The newest quarter in `known` is then 31 March 2026.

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

* [`institutional/trading`](../schema/institutional-trading.md): Institutional trading signals (13F), quarterly (114 columns)
* [`institutional/flow_prediction`](../schema/institutional-flow_prediction.md): Institutional flow prediction (13F), quarterly (5 columns)

<!-- END GENERATED: COLUMNS -->

## Use Cases

This dataset provides a comprehensive analysis of institutional investment behaviors, strategies, and portfolio dynamics. It covers various aspects like fund ratios, growth metrics, derivative concentrations, shareholder dynamics, and more. The data is designed to assist professional investors in understanding market trends, evaluating investment strategies, and making informed decisions.

* **Market Trend Analysis:** Understand broad market trends by analyzing growth metrics and standard deviations.
* **Risk Assessment:** Evaluate the risk profiles of different funds and strategies using volatility and diversification metrics.
* **Strategy Evaluation:** Assess and compare the effectiveness of different investment strategies.
* **Investment Decision Making:** Utilize historical data and flow metrics to make informed investment decisions.

***
