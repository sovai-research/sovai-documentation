---
description: >-
  Weekly score for the next earnings surprise, with reported and expected earnings
  per share.
icon: users-between-lines
---

# Earnings Surprise

{% hint style="danger" %}
**The earnings columns look ahead.** Every week before a report already holds the result of that report. In 93% of the rows, `date_pub` is later than `date`, so the reported earnings, the estimate and the surprise were not known yet (measured 2026-12-23). For a backtest, use a row's earnings columns only from `date_pub` on.

**Some losses are shown as gains.** At 13 companies, most of them no longer listed, the data source lost the minus sign, so a beat can show as a miss or the other way round. Do not use these tickers: `ACGN`, `APGN`, `CFMS`, `DBTX`, `KDNY`, `LMNL`, `PRDS`, `PRTK`, `RADI`, `RETA`, `RTL`, `STRYQ`, `SURF`. Example: Reata (`RETA`) lost $2.03 a share in the first quarter of 2022, against an expected loss of $2.26. The table shows a gain of 2.03 against 2.26, so the beat reads as a miss.

**Some estimates lost the minus sign too.** In reports from 27 February to 28 April 2023, some estimates of loss-making companies are shown without it, so a small beat can show as a large miss. Example: Ideal Power (`IPWR`) lost $0.31 a share in the fourth quarter of 2022, against an expected loss of $0.33. The table shows an expected gain of 0.33.
{% endhint %}

{% hint style="warning" %}
This dataset is not currently updated. Reads by ticker end on 2026-04-10; the default read (no tickers) ends on 2026-07-17.
{% endhint %}

{% hint style="info" %}
2,167,198 rows for 5,947 tickers, from 2016-12-30 to 2026-07-17 (counted on 2026-12-23). Only a read by ticker gives a `seid`. The table is not part of the [Dataset Catalog](../dataset-catalog.md).
{% endhint %}

`Tutorials` are the best documentation — [<mark style="color:blue;">`Earnings Surprise Tutorial`</mark>](https://colab.research.google.com/github/sovai-research/sovai-public/blob/main/notebooks/datasets/Earnings%20Surprise.ipynb)

<table data-column-title-hidden data-view="cards"><thead><tr><th>Category</th><th>Details</th></tr></thead><tbody><tr><td><strong>Input Datasets</strong></td><td>Public filings, news, analyst reports</td></tr><tr><td><strong>Models Used</strong></td><td>Parsing, Regex</td></tr><tr><td><strong>Model Outputs</strong></td><td>Standardized Rows</td></tr></tbody></table>

## Description

One row per company and week (dated on the Friday): the earnings report that comes next, with the reported and the expected earnings per share, and a model score for the surprise.

The score, `surprise_probability`, comes from two LightGBM models and compares companies within one week. Despite the name it is not a probability: it runs from about -0.51 to 0.51, and higher means that a positive surprise is more likely. The models are fitted again on the whole history at every run, so past scores are in-sample.

## Data Access

```python
import sovai as sov
df_earn_surp = sov.data("earnings/surprise", tickers=["AAPL", "MSFT"])
```

<figure><img src="../../.gitbook/assets/earnings_surprise_1 (2).png" alt=""><figcaption></figcaption></figure>

Pictures are from 2024 and show the layout, not today's values.

## Data Dictionary

| Column | Type | Meaning |
|---|---|---|
| `ticker` | text | Exchange ticker of the company. |
| `date` | datetime | Friday that ends the week. |
| `surprise_probability` | float64 | Score from about -0.51 to 0.51, compared with all companies in the same week. Higher means that a positive surprise is more likely. |
| `eps_surprise` | float64 | Reported minus expected earnings per share, in the report on `date_pub`. |
| `actual_earning_result` | float64 | Reported earnings per share, in the report on `date_pub`. |
| `estimated_earning` | float64 | Expected earnings per share before that report. |
| `date_pub` | text | Day of the report that the row describes. Usually later than `date`. |

A few rows hold impossible values (earnings per share in the millions). Filter them out before you calculate averages.

***

## Use Cases

* **Risk Management:** Assess the risk associated with investments by monitoring the frequency and magnitude of earnings surprises, identifying companies with unstable earnings.
* **Event-Driven Investment Strategies:** Develop strategies around earnings report dates.

***
