---
description: >-
  A monthly ranking of US companies by the chance of bankruptcy or liquidation
  within the next 24 months.
icon: seal-exclamation
---

# Bankruptcy Predictions

<!-- BEGIN GENERATED: FACTS -->

| Dataset | History | Rows | Tickers | Rows with a SEID |
|---|---|--:|--:|--:|
| [`bankruptcy`](../schema/bankruptcy.md) | 1997-12-31 to 2026-11-30 | 1,840,715 | 14,464 | 98.9% |
| [`bankruptcy/shapleys`](../schema/bankruptcy-shapleys.md) | 1997-12-31 to 2026-11-30 | 1,856,930 | 14,705 | 99.7% |
| [`bankruptcy/description`](../schema/bankruptcy-description.md) | 1997-12-31 to 2026-11-30 | 1,840,715 | 14,464 | 98.9% |

**Publication lag.** 21 to 25 days after the month end at the last two exports, which ran late in the month. The pipeline can serve a month from about the 2nd of the next one; that has not been measured.

**Point-in-time.** Yes. Each month holds what had been filed by then, and each year is scored by models fitted only on outcomes known before it. The settings of the models were chosen years ago, with later years in view.

**How stable is the history?** History contains filings the vendor added later, and a small share of old values was corrected or removed. [How much changes](../../get-started/history-stability.md).

**Frequency.** Monthly rows, refreshed once a month.

Counted in the served files on 2026-12-23. Since 2026-12-23 there is no automatic refresh: the data is refreshed by hand, so check the last date before you rely on it.

<!-- END GENERATED: FACTS -->

<table data-view="cards" data-full-width="false"><thead><tr><th></th><th></th></tr></thead><tbody><tr><td><strong>Input Datasets</strong></td><td>SEC Bankruptcies, Delistings, Market Data, Financial Statements</td></tr><tr><td><strong>Models Used</strong></td><td>LightGBM, MiniRocket</td></tr><tr><td><strong>Model Outputs</strong></td><td>Monthly Ranking, Shapley Values</td></tr></tbody></table>

## Description

A monthly ranking of US companies by the chance of bankruptcy or liquidation within the next 24 months. Each year's scores come from models fitted only on outcomes known before that year.

**Use the order, not the percentage.** The percentage is not calibrated from year to year: in 2003 it said 6.4% on average and 3.2% failed, in 2007 it said 2.8% and 4.5% failed.

`probability` is the average of two models:

* **The boosting model** (`probability_light`): LightGBM on 143 inputs from prices and filings.
* **The rocket model** (`probability_rocket`): it reads the last 24 months of the same inputs as a time series. It needs 24 months of history, so a young company has the boosting score alone.

**What counts as a failure:** the first of two events, dated at its month end: the vendor's action "bankruptcy or liquidation" (3,347 companies, 1998 to 2026), or the bankruptcy filing in the UCLA-LoPucki register of large public bankruptcies (to 2022). From that month on a company has no more rows, also if it traded on or came out of bankruptcy.

A third model, `probability_fundamental`, sees only what the company filed. It is not part of the average.

The scores start in January 2001. Earlier months are empty, because no model could know them. `probability_convolution` and `probability_encoder` are always empty: those models were fitted once on all history and cannot be fitted on the past alone.

### How good is the ranking?

We took every month end from January 2001 to December 2020, with outcomes closed by the end of 2022, and asked which companies failed within the next 24 months: 866,536 company months of 9,032 companies, of which 1,651 failed. A result of 0.50 is a coin toss, 1.00 is perfect: it is the share of pairs, one company that failed and one that did not, in which the measure puts the failed one higher in the same month. All are compared on the same rows.

| Measure | Result, month ends 2001 to 2020 |
|---|--:|
| **`probability`** | **0.909** (95% interval 0.903 to 0.913) |
| Plain average of the six ranks below | 0.891 |
| Volatility of the last 63 days, high is risky | 0.838 |
| Market value, low is risky | 0.829 |
| Return of the last year, low is risky | 0.812 |
| Altman's z | 0.807 |
| Made a loss in the last year | 0.726 |
| Debt to assets, high is risky | 0.677 |

* **Most of the skill comes from well-known measures.** A plain average of the six simple ranks reaches 0.891, so the model adds 0.017. From 2001 to 2005 it adds nothing to that average (0.893 against 0.890); from 2016 to 2020 it adds 0.037.
* **Among companies of the same size** it reaches 0.837 over the same months. The next best is the return of the last year with 0.748.
* **The worst tenth of each month** holds 65% of the failing company months in the same frame.

The pictures below were made before the history was built again. Your own charts show other numbers.

## Data Access

### **Monthly Probabilities**

**Specific Tickers**

```python
import sovai as sov
df_bankrupt = sov.data('bankruptcy', tickers=["MSFT","TSLA","META"])
```

<figure><img src="../../.gitbook/assets/bankruptcy_predictions_1 (2).png" alt=""><figcaption></figcaption></figure>

**Specific Dates**

```python
import sovai as sov
df_bankrupt = sov.data('bankruptcy', start_date="2017-01-03", tickers=["MSFT"])
```

**Latest Data**

```python
import sovai as sov
df_bankrupt = sov.data('bankruptcy')
```

**All Data**

```python
import sovai as sov
df_bankrupt = sov.data('bankruptcy', full_history=True)
```

### Daily Probabilities

{% hint style="warning" %}
Daily probabilities are no longer updated: `bankruptcy/daily` ends on 2025-10-13. The monthly probabilities, `sov.data('bankruptcy')`, are current through 2026-11-30.
{% endhint %}

```python
import sovai as sov
df_bankrupt = sov.data('bankruptcy/daily', tickers=["MSFT","TSLA","META"])
```

The daily probabilities are experimental, and have a very short history of just a couple of months.

### Feature Importance (Shapleys)

```python
import sovai as sov
df_importance = sov.data('bankruptcy/shapleys', tickers=["MSFT","TSLA","META"])
```

Feature Importance (Shapley Values) calculates the contribution of each input variable (features) such as Debt, Assets, and Revenue. The values explain the small model behind `multiplier`, on its own scale, not `probability` itself.

<figure><img src="../../.gitbook/assets/bankruptcy_predictions_2 (2).png" alt=""><figcaption></figcaption></figure>

## Reports

### Sorting and Filtering

```python
import sovai as sov
sov.report("bankruptcy", report_type="ranking")
```

<figure><img src="../../.gitbook/assets/bankruptcy_predictions_3 (2).png" alt=""><figcaption></figcaption></figure>

Filter the outputs based on the top by **Sector**, **Marketcap**, and **Revenue** and bankruptcy risk. You can also change <mark style="color:blue;">`ranking`</mark> to <mark style="color:blue;">`change`</mark> to investigate the month on month change.

```python
sov.report("bankruptcy", report_type="change")
```

## Plots

### Bankruptcy Comparison

```python
import sovai as sov
sov.plot('bankruptcy', chart_type='compare')
```

<figure><img src="../../.gitbook/assets/bankruptcy_predictions_4 (2).png" alt=""><figcaption></figcaption></figure>

### Timed Feature Importance

```python
import sovai as sov
df = sov.plot("bankruptcy", chart_type="shapley", tickers=["TSLA"])
```

<figure><img src="../../.gitbook/assets/bankruptcy_predictions_5 (2).png" alt=""><figcaption></figcaption></figure>

### Total Feature Importance

```python
import sovai as sov
sov.plot("bankruptcy", chart_type="stack", tickers=["DDD"])
```

<figure><img src="../../.gitbook/assets/bankruptcy_predictions_6 (2).png" alt=""><figcaption></figcaption></figure>

### Bankruptcy and Returns

```python
import sovai as sov
df= sov.plot("bankruptcy", chart_type="line", tickers=["DDD"])
```

<figure><img src="../../.gitbook/assets/bankruptcy_predictions_7 (2).png" alt=""><figcaption></figcaption></figure>

### **PCA Statistical Similarity**

```python
import sovai as sov
df= sov.plot("bankruptcy", chart_type="line", tickers=["DDD"])
```

<figure><img src="../../.gitbook/assets/bankruptcy_predictions_8 (2).png" alt=""><figcaption></figcaption></figure>

### Correlation Similarity

```python
import sovai as sov
sov.plot("bankruptcy", chart_type="similar", tickers=["DDD"])
```

<figure><img src="../../.gitbook/assets/bankruptcy_predictions_9 (2).png" alt=""><figcaption></figcaption></figure>

### Trend Similarity

```python
import sovai as sov
sov.plot("bankruptcy", chart_type="facet", tickers=["DDD"])
```

<figure><img src="../../.gitbook/assets/bankruptcy_predictions_10 (2).png" alt=""><figcaption></figcaption></figure>

## Model Performance

### **Confusion Matrix**

```python
import sovai as sov
sov.plot("bankruptcy", chart_type="confusion_global")
```

<figure><img src="../../.gitbook/assets/bankruptcy_predictions_11 (2).png" alt=""><figcaption></figcaption></figure>

### **Threshold Plots**

```python
import sovai as sov
sov.plot("bankruptcy", chart_type="classification_global")
```

<figure><img src="../../.gitbook/assets/bankruptcy_predictions_12 (3).png" alt=""><figcaption></figcaption></figure>

### **Lift Curve**

```python
import sovai as sov
sov.plot("bankruptcy", chart_type="lift_global")
```

<figure><img src="../../.gitbook/assets/bankruptcy_predictions_13 (2).png" alt=""><figcaption></figcaption></figure>

### Global Explainability

```python
import sovai as sov
sov.plot("bankruptcy", chart_type="time_global")
```

<figure><img src="../../.gitbook/assets/bankruptcy_predictions_14 (2).png" alt=""><figcaption></figcaption></figure>

## Computations

Leverage advanced computational tools for deeper analysis. Every SovAI DataFrame carries them:

```python
import sovai as sov
df_bankrupt = sov.data("bankruptcy", start_date="2020-01-01", tickers=["MSFT", "TSLA", "META", "AAPL", "NVDA"])
```

*   **Distance Matrix:**

    ```python
    df_bankrupt.distance(orient="time-series")
    ```

    Assess the similarity between companies based on how their probabilities moved.
*   **Percentile Calculation:**

    ```python
    df_bankrupt.percentile(on="date")
    ```

    Calculate the relative standing of each company on each date.
*   **Feature Mapping:**

    ```python
    df_importance = sov.data("bankruptcy/shapleys", tickers=["MSFT", "TSLA", "META"])
    sov.compute("map-accounting-features", df=df_importance)
    ```

    Map the model's accounting features to broader categories.
*   **PCA Calculation:**

    ```python
    df_bankrupt.reduce_dimensions(method="pca", n_components=3)
    ```

    Perform principal component analysis for dimensionality reduction.

**For more advanced applications, see the tutotrial.**

## Columns

<!-- BEGIN GENERATED: COLUMNS -->

Every column with its type, unit and meaning, what the date means, and when a row is known:

* [`bankruptcy`](../schema/bankruptcy.md): Bankruptcy probability, monthly (13 columns)
* [`bankruptcy/shapleys`](../schema/bankruptcy-shapleys.md): Bankruptcy model explanations (SHAP), monthly (148 columns)
* [`bankruptcy/description`](../schema/bankruptcy-description.md): Bankruptcy training labels, monthly (5 columns)

<!-- END GENERATED: COLUMNS -->

## Use Cases

1. **Bankruptcy Prediction Analysis**: Offer insights into predicted corporate bankruptcies and identify key factors, clarifying main drivers across different cycles.
2. **Variable Impact Breakdown**: Analyze how each individual variable affects bankruptcy predictions, providing in-depth feature contribution insights.
3. **Temporal Feature Distribution Analysis**: Reveal how variables contribute to predictions over time, emphasizing key features in forecasting models.
4. **Correlation Discovery**: Identify stocks with similar bankruptcy probability trends, revealing correlated market behaviors.
5. **Probability Shift Overview**: Showcase changes in bankruptcy probabilities among correlated stocks, providing a comprehensive market perspective.
6. **Sentiment Inversion Analysis**: Convert bankruptcy predictions into positive sentiment indicators to gauge potential impacts on stock returns.
7. **Behavioral Similarity Mapping**: Locate stocks with similar behaviors to a selected reference, based on bankruptcy trends and PCA feature analysis.
