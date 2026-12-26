---
description: >-
  A daily score from past prices only, for US listed companies.
icon: chart-line-up
---

# Price Breakout

<!-- BEGIN GENERATED: FACTS -->

| Dataset | History | Rows | Tickers | Rows with a SEID |
|---|---|--:|--:|--:|
| [`breakout`](../schema/breakout.md) | 2022-01-14 to 2026-12-18 | 6,551,919 | 7,412 | 100% |

**Publication lag.** 1 day on a weekday, 3 over a weekend (three exports).

**Point-in-time.** Yes. Every score comes from models fitted on outcomes that had closed before its quarter. `target` and `future_returns` are outcomes and look ahead by design.

**How stable is the history?** The models of past quarters are stored and never fitted again. The prices behind the scores can change a little, because the vendor adds and corrects old days. [How much changes](../../get-started/history-stability.md).

**Frequency.** Daily rows, refreshed after each trading day.

Counted in the served files on 2026-12-26. Since 2026-12-23 there is no automatic refresh: the data is refreshed by hand, so check the last date before you rely on it.

<!-- END GENERATED: FACTS -->

`Tutorials` are the best documentation — [<mark style="color:blue;">`Price Breakout Prediction Tutorial`</mark>](https://colab.research.google.com/github/sovai-research/sovai-public/blob/main/notebooks/datasets/Breakout%20Prediction.ipynb)

<table data-column-title-hidden data-view="cards"><thead><tr><th>Category</th><th>Details</th></tr></thead><tbody><tr><td>Input Datasets</td><td>Daily prices, share volume, splits and dividends</td></tr><tr><td>Models Used</td><td>Eight LightGBM models for each quarter</td></tr><tr><td>Model Outputs</td><td>Scores, the spread between the models, outcomes</td></tr></tbody></table>

## Description

A daily score from past prices only. It ranks shares by how likely the next 56 trading days are to be up.

**What it is worth.** The score is close to a low-volatility ranking (correlation 0.72), and plain low volatility (0.245) and last year's return (0.229) ranked the following 56 days better than it did (0.177) in the period tested, 14 January to 11 October 2022, which holds only about four independent periods. [The comparison](#how-it-compares-with-simple-measures).

For every quarter the models are fitted anew, on outcomes that had closed before the quarter began, and then kept.

The columns come from:

* **Eight LightGBM models**: `prediction` is their average score, and `standard_deviation` shows how far they disagree.
* **A band**: `bottom_conformal` and `top_conformal`. Said to hold 50% of outcomes, it held 59%. It is 0.91 wide on an outcome that is either 0 or 1, so it is of no practical use.

## Data Access

### Retrieving Data

#### Latest Data

```python
import sovai as sov
df_breakout = sov.data("breakout")
```

<figure><img src="../../.gitbook/assets/price_breakout_1 (2).png" alt=""><figcaption></figcaption></figure>

The first picture is from 26 December 2026. The other one is from 2024 and shows the layout, not today's values.

#### Full history

```python
import sovai as sov
df_breakout = sov.data("breakout", full_history=True)
```

#### Specific Ticker

```python
df_msft = sov.data("breakout", tickers=["MSFT"])
```

## Plots

### **Line Predictions**

```python
df_breakout.plot_line(tickers=["TSLA", "META", "NFLX"])
```

<figure><img src="../../.gitbook/assets/price_breakout_2 (2).png" alt=""><figcaption></figcaption></figure>

### Breakout Predictions

Visualize breakout predictions using the SDK's plotting capabilities:

```python
sov.plot("breakout", chart_type="predictions", df=df_msft)
```

### Scores and outcomes

Compare the scores with what happened. The outcome of the newest 56 trading days is not known yet, so those rows are empty. Run it in a notebook: in a plain script it starts a small web server and waits until you stop it.

```python
sov.plot("breakout", chart_type="accuracy", df=df_msft)
```

## Columns

<!-- BEGIN GENERATED: COLUMNS -->

Every column with its type, unit and meaning, what the date means, and when a row is known:

* [`breakout`](../schema/breakout.md): Price breakout scores, daily (12 columns)

<!-- END GENERATED: COLUMNS -->

## How it compares with simple measures

186 trading days from 14 January to 11 October 2022, with every outcome closed by the end of 2022. Outcomes of 56 days overlap, so this is about four independent periods.

| Measure, and the side that should rise | Rank correlation with the next 56 days | AUC for "up" |
|---|--:|--:|
| Volatility, low | 0.245 | 0.571 |
| Last year's return, high | 0.229 | 0.586 |
| **Breakout score, high** | **0.177** | **0.549** |
| Return of the last 6 months, high | 0.174 | 0.561 |
| Last month's return, low | -0.031 | 0.482 |

An AUC of 0.500 is a coin toss. The simple measures were written down before the score was read.

## What it is for

* **Describe, don't predict:** the score sums up a share's own price history in one number. It is not offered as a forecast, and it is no basis for hedging or for timing the market.
* **Compare models:** `standard_deviation` shows for which shares the eight models disagree most.
