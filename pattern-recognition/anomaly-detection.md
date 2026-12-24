---
icon: chart-scatter
description: >-
  It provides methods to detect global, local, and cluster anomalies in
  multivariate financial data
---

# Anomaly Detection

`Tutorials` are the best documentation — [<mark style="color:blue;">`Anomaly Detection Tutorial`</mark>](https://colab.research.google.com/github/sovai-research/sovai-public/blob/main/notebooks/computational/Anomaly%20Detection.ipynb)

### Key Features

1. Multiple anomaly detection methods:
   * Global anomalies: how far a value is from the middle of all values
   * Local anomalies: Detect outliers within local neighborhoods
   * Cluster anomalies: Find anomalies considering multi-dimensional data structure
2. Anomaly scoring: Compute anomaly scores for each data point
3. Feature-level anomaly analysis: Identify the most anomalous features for a given security

### Usage

Load the accounting factors data:

```python
import sovai as sov

sov.token_auth(token="your_token_here")
df_factors = sov.data("factors/accounting", start_date="2024-01-01")

# Each value's rank among all companies of the same date
df_last_3_years = df_factors.percentile()
```

### Anomaly Detection

This looks at all rows you pass, later dates included, so old values change when new dates come in. For a backtest pass only the rows known on the day.

Each call takes the company you name and those most like it. A score near 1 is the most unusual. `global` and `local` take `n_jobs=-1` to use every core.

#### Compute Anomaly Scores

<pre class="language-python"><code class="lang-python"><strong>df_anomaly_scores = df_last_3_years.anomalies("scores", ticker="TSLA")
</strong></code></pre>

<figure><img src="../.gitbook/assets/anomaly_detection_1 (2).png" alt=""><figcaption></figcaption></figure>

Pictures are from 2024 and show the layout, not today's values.

#### Local Anomalies

```python
df_local = df_last_3_years.anomalies("local", ticker="NVDA")
```

<figure><img src="../.gitbook/assets/anomaly_detection_2 (2).png" alt=""><figcaption></figcaption></figure>

#### Global Anomalies

```python
df_global = df_last_3_years.anomalies("global", ticker="NVDA")
```

```python
df_global.ticker("NVDA").tail(3)[["profitability", "value", "solvency", "cash_flow", "illiquidity", "anomaly_score"]]
```

| ticker | date       | profitability | value | solvency | cash_flow | illiquidity | anomaly_score |
| ------ | ---------- | ------------: | ----: | -------: | --------: | ----------: | ------------: |
| NVDA   | 2026-12-04 |         0.604 | 0.253 |    0.360 |     0.338 |       0.287 |         0.487 |
| NVDA   | 2026-12-11 |         0.628 | 0.368 |    0.361 |     0.529 |       0.565 |         0.506 |
| NVDA   | 2026-12-18 |         0.604 | 0.305 |    0.361 |     0.529 |       0.479 |         0.483 |

A usual value scores about 0.5.

#### Cluster Anomalies

```python
df_cluster = df_last_3_years.anomalies("cluster", ticker="NVDA")
```

<figure><img src="../.gitbook/assets/anomaly_detection_4 (2).png" alt=""><figcaption></figcaption></figure>

### Notes

* Anomaly detection methods can be applied to different time ranges and tickers. Adjust the parameters as needed for your analysis.
* The module provides flexibility in analyzing anomalies at both the overall and feature level. Experiment with different combinations of methods for comprehensive insights.
* When working with large datasets, be mindful of computational resources, especially when applying multiple anomaly detection methods or creating complex visualizations.
