---
description: >-
  A daily score from past prices for whether a US share will be higher in 56
  trading days.
icon: chart-line-up
---

# Price Breakout

<!-- BEGIN GENERATED: FACTS -->

{% hint style="danger" %}
**Do not test a strategy on this history.** The scores up to 7 April 2026 come from models that were taught on the same history. And companies that stopped trading later are mostly missing: of 6,101 common stocks that traded in the first week of July 2023 with enough price history, 1,144 (19%) have no row, and they have nearly all stopped trading since.
{% endhint %}

| Dataset | History | Rows | Tickers | Rows with a SEID |
|---|---|--:|--:|--:|
| [`breakout`](../schema/breakout.md) | 2022-01-14 to 2026-12-18 | 5,282,296 | 6,584 | 99.8% |

**Publication lag.** 1 day on a weekday, 3 over a weekend (three exports).

**Point-in-time.** Partly. Scores after 7 April 2026 are out of sample; earlier ones come from a model trained on that same history, and `target` and `future_returns` look ahead by design.

**How stable is the history?** History contains prices the vendor added later, and a share split changes the adjusted price of every earlier day. [How much changes](../../get-started/history-stability.md).

**Frequency.** Daily rows, refreshed after each trading day.

Counted in the served files on 2026-12-23. Since 2026-12-23 there is no automatic refresh: the data is refreshed by hand, so check the last date before you rely on it.

<!-- END GENERATED: FACTS -->

`Tutorials` are the best documentation — [<mark style="color:blue;">`Price Breakout Prediction Tutorial`</mark>](https://colab.research.google.com/github/sovai-research/sovai-public/blob/main/notebooks/datasets/Breakout%20Prediction.ipynb)

<table data-column-title-hidden data-view="cards"><thead><tr><th>Category</th><th>Details</th></tr></thead><tbody><tr><td>Input Datasets</td><td>Daily adjusted closing prices and share volume</td></tr><tr><td>Models Used</td><td>Eight sets of LightGBM models</td></tr><tr><td>Model Outputs</td><td>Scores, the spread between the models, outcomes</td></tr></tbody></table>

## Description

One row per company and trading day: a score for whether the price will be higher in 56 trading days.

The score ranks stocks; its level is too low to read as a probability. Treat the history as in-sample: the models were fitted once on past prices of the same companies and are not retrained.

The columns come from:

* **Eight LightGBM models**: `prediction` is their average score, and `standard_deviation` shows how far they disagree.
* **A conformal interval**: `bottom_conformal` and `top_conformal` give a 50% interval for the 0 or 1 outcome, not for the return.

## Data Access

### Retrieving Data

#### Latest Data

```python
import sovai as sov
df_breakout = sov.data("breakout")
```

<figure><img src="../../.gitbook/assets/price_breakout_1 (2).png" alt=""><figcaption></figcaption></figure>

Pictures are from 2024 and show the layout, not today's values.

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

### Prediction Accuracy

Compare the scores with what happened. Leave out the last 56 rows of the company first, because their outcome is not known yet, and remember that the older history is in-sample. Run it in a notebook: in a plain script it starts a small web server and waits until you stop it.

```python
sov.plot("breakout", chart_type="accuracy", df=df_msft)
```

## Columns

<!-- BEGIN GENERATED: COLUMNS -->

Every column with its type, unit and meaning, what the date means, and when a row is known:

* [`breakout`](../schema/breakout.md): Price breakout predictions, daily (12 columns)

<!-- END GENERATED: COLUMNS -->

## Use Case

* **Describe, don't predict:** the score sums up a share's own price history in one number. It is not offered as a forecast, and it is no basis for hedging or for timing the market.
* **Compare models:** `standard_deviation` shows for which shares the eight models disagree most.
