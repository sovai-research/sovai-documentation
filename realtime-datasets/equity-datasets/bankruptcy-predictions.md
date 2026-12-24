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
| [`bankruptcy`](../schema/bankruptcy.md) | 1998-02-28 to 2026-11-30 | 1,871,339 | 17,058 | 100% |
| [`bankruptcy/shapleys`](../schema/bankruptcy-shapleys.md) | 1998-02-28 to 2026-11-30 | 1,871,339 | 17,058 | 100% |
| [`bankruptcy/description`](../schema/bankruptcy-description.md) | 1998-02-28 to 2026-11-30 | 1,871,339 | 17,058 | 100% |

**Publication lag.** 21 to 25 days after the month end at the last two exports, which ran late in the month. The pipeline can serve a month from about the 2nd of the next one; that has not been measured.

**Point-in-time.** Yes. Each month holds what had been filed by then, and each year is scored by models fitted only on outcomes known before it. The settings of the models were chosen years ago, with later years in view.

**How stable is the history?** History contains filings the vendor added later, and a small share of old values was corrected or removed. [How much changes](../../get-started/history-stability.md).

**Frequency.** Monthly rows, refreshed once a month.

Counted in the served files on 2026-12-24. Since 2026-12-23 there is no automatic refresh: the data is refreshed by hand, so check the last date before you rely on it.

<!-- END GENERATED: FACTS -->

<table data-view="cards" data-full-width="false"><thead><tr><th></th><th></th></tr></thead><tbody><tr><td><strong>Input Datasets</strong></td><td>SEC Bankruptcies, Delistings, Market Data, Financial Statements</td></tr><tr><td><strong>Models Used</strong></td><td>LightGBM, MiniRocket</td></tr><tr><td><strong>Model Outputs</strong></td><td>Monthly Ranking, Shapley Values</td></tr></tbody></table>

## Description

A monthly ranking of US companies by the chance of bankruptcy or liquidation within the next 24 months. Each year's scores come from models fitted only on outcomes known before that year.

**Use the order, not the percentage.** The percentage is not calibrated from year to year: of all scored company months of 2003 it said 5.6% on average and 2.8% failed (68,010 rows); of 2007 it said 2.8% and 4.4% failed (65,298 rows).

`probability` is the average of two models:

* **The boosting model** (`probability_light`): LightGBM on 143 inputs from prices and filings.
* **The rocket model** (`probability_rocket`): it reads the last 24 months of the same inputs as a time series. It needs 24 months of history, so a young company has the boosting score alone.

**What counts as a failure:** the first of two events, dated at its month end: the vendor's action "bankruptcy or liquidation" (3,347 companies, 1998 to 2026), or the bankruptcy filing in the UCLA-LoPucki register of large public bankruptcies (to 2022). From the month of the failure on a company has no more rows, also if it traded on or came out of bankruptcy. Known gaps: 65 companies of the court register (770 rows; UAL 2002, Delta and Northwest 2005, Calpine 2005) stand as safe although they had filed, and Ameren (since December 2016) and PG&E (since April 2001) have no rows because a subsidiary filed.

**Failures are dated late.** The vendor dates a failure on the day the share is struck off. Against 513 court filings that is 3 months later in the middle and 20 months or more for one in ten (Enron 35, UAL 38, Kodak 20), so some of a company's last rows show a company already in bankruptcy.

**Some companies have no score.** Scores are blank for companies without revenue, research spending and property, mostly blank-cheque companies (SPACs). A blank means that there is no business to judge, not that the company is safe. The row stays, with ticker, date and SEID. This concerns 34,051 company months of 1,785 companies (2.1% of all months since 2001, 11% in 2022, 5% in 2026) and 324 of the 5,397 companies of November 2026. A few ordinary companies are among them, for example NovaGold and Kinder Morgan Management, and 27 of the 1,990 that failed by 2020. The models of 2023 to 2026 do not learn from these companies either; for the older ones they were at most 1.4% of the failing months.

**Before a merger.** A blank-cheque company gets a score from the month in which our market data vendor dates its merger. The vendor adds the accounts of the bought business to the past afterwards; these are not used. Exception: 17 companies whose merger the vendor dates 15 months to 8 years late, such as Vantage Drilling, are scored on their accounts.

A third model, `probability_fundamental`, sees only what the company filed. It is not part of the average.

The scores start in January 2001. Earlier months are empty, because no model could know them. `probability_convolution` and `probability_encoder` are always empty: those models were fitted once on all history and cannot be fitted on the past alone.

### How good is the ranking?

We took every month end from January 2001 to December 2020, with outcomes closed by the end of 2022, and asked which companies failed within the next 24 months: 863,139 company months of 8,938 companies, of which 1,622 failed. The later months, January 2021 to November 2022, stand beside them, with failures counted to 31 December 2022: 84,695 company months, 79 companies failed. Only rows with a score count. A result of 0.50 is a coin toss, 1.00 is perfect: it is the share of pairs, one company that failed and one that did not, in which the measure puts the failed one higher in the same month. All are compared on the same rows, those where all seven measures are known.

| Measure | 2001 to 2020 | January 2021 to November 2022 |
|---|--:|--:|
| **`probability`** | **0.910** (95% interval 0.905 to 0.915) | **0.885** (0.847 to 0.920) |
| Plain average of the six ranks below | 0.897 | 0.899 |
| Volatility of the last 63 days, high is risky | 0.845 | 0.819 |
| Market value, low is risky | 0.831 | 0.880 |
| Return of the last year, low is risky | 0.815 | 0.753 |
| Altman's z | 0.812 | 0.851 |
| Made a loss in the last year | 0.728 | 0.687 |
| Debt to assets, high is risky | 0.683 | 0.643 |

* **Most of the skill comes from well-known measures.** To 2020 the model adds 0.013 to the plain average of the six simple ranks (95% interval 0.008 to 0.017).
* **After 2020 no lead is shown.** The score is 0.005 above market value alone (-0.039 to +0.049), and the plain average of the six ranks does a little better. Only 79 companies failed.
* **The worst tenth of each month** holds 65% of the failing company months to 2020 and 63% after.

These three were counted on all companies, before the blanks came in (`probability` 0.909, plain average 0.891):

* From 2001 to 2005 the model adds nothing to the plain average (0.893 against 0.890); from 2016 to 2020 it adds 0.037.
* `probability_light` alone ranks a little better (0.917) than `probability`.
* Among companies of the same size `probability` reaches 0.837 over the same months. The next best is the return of the last year with 0.748.

**Single months can jump.** Among companies with both scores, Apple stood at place 66 of 100 in December 2015, 85 in January 2016 and 57 in February, only through the part of the score that reads the price history (`probability_rocket`). A jump of 15 places up that is gone the next month happens on 0.09% of their rows (1,184 of 1,283,093). One month alone says little; look at several.

## Data Access

### **Monthly Probabilities**

**Specific Tickers**

```python
import sovai as sov
df_bankrupt = sov.data('bankruptcy', tickers=["MSFT","TSLA","META"])
```

<figure><img src="../../.gitbook/assets/bankruptcy_predictions_1 (2).png" alt=""><figcaption></figcaption></figure>

Pictures are from 2024 and show the layout, not today's values.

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

### Feature Importance (Shapleys)

```python
import sovai as sov
df_importance = sov.data('bankruptcy/shapleys', tickers=["MSFT","TSLA","META"])
```

Feature Importance (Shapley Values) calculates the contribution of each input variable (features) such as Debt, Assets, and Revenue. The values explain the small model behind `multiplier`, on its own scale, not `probability` itself. To get from one to the other: (`base` plus the sum of the contributions) times `multiplier` times 100 is `probability`.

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

The charts are drawn from the rows of `bankruptcy` and `bankruptcy/shapleys`, for one company or for 1 to 20 tickers. They call `probability` a score, "not a percentage": the order of the companies holds, the level does not.

### Compare companies

```python
import sovai as sov
sov.plot('bankruptcy', chart_type='compare')
```

<figure><img src="../../.gitbook/assets/bankruptcy_predictions_4 (2).png" alt=""><figcaption></figcaption></figure>

### Score and stock

The score by month, beside what 1 dollar put into the stock has become.

```python
import sovai as sov
sov.plot("bankruptcy", chart_type="line", tickers=["DDD"])
```

### What moves the score, by month

What raises and lowers the score, by group of inputs and month.

```python
import sovai as sov
sov.plot("bankruptcy", chart_type="shapley", tickers=["TSLA"])
```

<figure><img src="../../.gitbook/assets/bankruptcy_predictions_5 (2).png" alt=""><figcaption></figcaption></figure>

### What moves the score now

A map of the inputs by how much they moved the score, on average over the last three months. Red raises it, green lowers it.

```python
import sovai as sov
sov.plot("bankruptcy", chart_type="stack", tickers=["DDD"])
```

<figure><img src="../../.gitbook/assets/bankruptcy_predictions_6 (2).png" alt=""><figcaption></figcaption></figure>

### Two more charts

```python
import sovai as sov
sov.plot("bankruptcy", chart_type="box", tickers=["DDD"])        # the seven inputs that raised the score most, last twelve months
sov.plot("bankruptcy", chart_type="waterfall", tickers=["DDD"])  # how the newest score comes about
```

## Computations

Leverage advanced computational tools for deeper analysis. Every SovAI DataFrame carries them:

```python
import sovai as sov
df_bankrupt = sov.data("bankruptcy", start_date="2020-01-01", tickers=["MSFT", "TSLA", "META", "AAPL", "NVDA"])
df_bankrupt = df_bankrupt.drop(columns=["probability_convolution", "probability_encoder"])  # always empty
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

    Calculate the relative standing of each company on each date. Leave out the rows without a score first (`df_bankrupt.dropna(subset=["probability"])`): in package 0.2.88 `percentile` puts a blank at 0.5, in the middle.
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

**For more advanced applications, see the tutorial.**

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
