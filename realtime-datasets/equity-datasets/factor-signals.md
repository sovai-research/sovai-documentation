---
description: >-
  A financial factor dataset for in-depth company analysis and investment
  strategies.
icon: wave-square
---

# Factor Signals

<!-- BEGIN GENERATED: FACTS -->

{% hint style="danger" %}
**Do not use: the columns are one place off.** Every factor column in `factors/coefficients`, `factors/standard_errors` and `factors/t_statistics` holds the figure of the next factor in the list. `coef_intercept` holds profitability, `coef_profitability` holds value, and so on; `coef_inflation_persistence` holds the intercept. The method is old as well and will be replaced. The groups behind a factor's weekly return were sorted with the scores of the end of the same week, so it is not the return of a portfolio that one could have held. Each fit has 36 weeks for 26 numbers, uses the old scores, and two of its inputs are identical. The standard errors are a rule of thumb, and the t-values rest on them. Do not combine these tables with the corrected scores in `factors/accounting`, `factors/alternative` and `factors/comprehensive`.
{% endhint %}

{% hint style="danger" %}
**Do not use: old method, will be replaced.** The column names in `factors/model_metrics` are right, but the values come from the same old fits as the factor loadings. The groups behind a factor's weekly return were sorted with the scores of the end of the same week, so it is not the return of a portfolio that one could have held. Each fit has 36 weeks for 26 numbers, uses the old scores, and two of its inputs are identical.
{% endhint %}

| Dataset | History | Rows | Tickers | Rows with a SEID |
|---|---|--:|--:|--:|
| [`factors/comprehensive`](../schema/factors-comprehensive.md) | 1998-01-09 to 2026-12-18 | 9,494,556 | 21,089 | 99.9% |
| [`factors/accounting`](../schema/factors-accounting.md) | 1998-01-09 to 2026-12-18 | 9,494,556 | 21,089 | 99.9% |
| [`factors/alternative`](../schema/factors-alternative.md) | 1998-01-09 to 2026-12-18 | 9,494,556 | 21,089 | 99.9% |
| [`factors/coefficients`](../schema/factors-coefficients.md) | 1998-09-11 to 2026-12-18 | 8,764,882 | 20,221 | 98.9% |
| [`factors/standard_errors`](../schema/factors-standard_errors.md) | 1998-09-11 to 2026-12-18 | 8,764,882 | 20,221 | 98.9% |
| [`factors/t_statistics`](../schema/factors-t_statistics.md) | 1998-09-11 to 2026-12-18 | 8,764,882 | 20,221 | 98.9% |
| [`factors/model_metrics`](../schema/factors-model_metrics.md) | 1999-05-14 to 2026-12-18 | 8,079,542 | 18,740 | 98.9% |

**Publication lag.** 3 days at the last export: the week ending Friday 18 December 2026 was served on Monday 21 December. An export in the middle of a week serves that week early, under its coming Friday.

**Point-in-time.** Yes, by filing date, for the 20 accounting and price scores: only what was filed and traded by that Friday. The three risk-index scores can change when a publisher revises the figures behind those indexes. History contains filings the vendor added later.

**How stable is the history?** History contains filings the vendor added later, and a small share of old values was corrected or removed. [How much changes](../../get-started/history-stability.md).

**Frequency.** Weekly rows, refreshed weekly.

Counted in the served files on 2026-12-23. Since 2026-12-23 there is no automatic refresh: the data is refreshed by hand, so check the last date before you rely on it.

<!-- END GENERATED: FACTS -->

`Tutorials` are the best documentation — [<mark style="color:blue;">`Factor Signals Tutorial`</mark>](https://colab.research.google.com/github/sovai-research/sovai-public/blob/main/notebooks/datasets/Factor%20Model.ipynb)

<table data-column-title-hidden data-view="cards"><thead><tr><th>Category</th><th>Details</th></tr></thead><tbody><tr><td><strong>Input Datasets</strong></td><td>Filings, Financial Data</td></tr><tr><td><strong>Models Used</strong></td><td>OLS Regression</td></tr><tr><td><strong>Model Outputs</strong></td><td>Factors, Coefficients, Standard Errors</td></tr></tbody></table>

## Description

25 scores for every US listed company and week, and a regression of each company's returns on those factors.

* **A score is a place from 1 to 100** among all companies of the same date. High always means more of what the name says: `solvency` 100 is the least debt, `value` 100 the cheapest, `illiquidity` 100 the hardest to trade.
* **Only what was known by that date.** Company figures come from the newest filing, as first reported. Income and cash flow cover a year, by the same rule as in [Financial Ratios](financial-ratios.md).
* **Blank means unknown.** A score needs at least half of its inputs. Nothing stands in for a missing one.
* **Do not use the coefficients, standard errors, t-statistics and model metrics yet.** They still come from the old method, and the columns of the first three are one place off. They will be replaced.

***

## Data Access

#### Comprehensive Factors

Comprehensive Factors dataset is a merged set of both accounting and alternative financial metrics, providing a holistic view of a company's financial status.

```python
import sovai as sov
df_factor_comp = sov.data("factors/comprehensive",tickers=["MSFT","TSLA"])
```

<figure><img src="../../.gitbook/assets/factor_signals_1 (2).png" alt=""><figcaption></figcaption></figure>

Pictures are from 2024 and show the layout, not today's values.

#### Accounting Factors

The Accounting Factors dataset includes key financial metrics related to accounting for various companies.

```python
import sovai as sov
df_factor_actn = sov.data("factors/accounting",tickers=["MSFT","TSLA"])
```

#### Alternative Factors

This dataset contains alternative financial factors that are not typically found in standard financial statements.

```python
import sovai as sov
df_factor_alt = sov.data("factors/alternative",tickers=["MSFT","TSLA"])
```

#### Coefficients Factors

The loading of each company on each factor. The columns are one place off: see the box at the top of this page.

<pre class="language-python"><code class="lang-python">import sovai as sov
<strong>df_factor_coeff = sov.data("factors/coefficients",tickers=["MSFT","TSLA"])
</strong></code></pre>

#### Standard Errors Factors

A rough error for each loading. It is a rule of thumb, not a standard error of the fit, and the columns are one place off.

```python
import sovai as sov
df_factor_std_err = sov.data("factors/standard_errors",tickers=["MSFT","TSLA"])
```

#### T-Statistics Factors

Each loading divided by its rough error. It says nothing about significance, and the columns are one place off.

```python
import sovai as sov
df_factor_t_stat = sov.data("factors/t_statistics",tickers=["MSFT","TSLA"])
```

#### Model Metrics

How well the old fit describes each company's returns: R-squared, AIC, BIC and others.

```python
import sovai as sov
df_model_metrics = sov.data("factors/model_metrics",tickers=["MSFT","TSLA"])
```

***

This documentation provides a clear guide on how to access each dataset, and can be easily extended or modified as needed for additional datasets or details.

## Columns

<!-- BEGIN GENERATED: COLUMNS -->

Every column with its type, unit and meaning, what the date means, and when a row is known:

* [`factors/comprehensive`](../schema/factors-comprehensive.md): All factor scores with weekly returns (29 columns)
* [`factors/accounting`](../schema/factors-accounting.md): Accounting and price factor scores, weekly (23 columns)
* [`factors/alternative`](../schema/factors-alternative.md): Risk and inflation factor scores, weekly (8 columns)
* [`factors/coefficients`](../schema/factors-coefficients.md): Factor loadings per company, weekly (29 columns)
* [`factors/standard_errors`](../schema/factors-standard_errors.md): Approximate errors of the factor loadings, weekly (29 columns)
* [`factors/t_statistics`](../schema/factors-t_statistics.md): Approximate t-values of the factor loadings, weekly (29 columns)
* [`factors/model_metrics`](../schema/factors-model_metrics.md): Fit of the factor regressions, weekly (10 columns)

<!-- END GENERATED: COLUMNS -->

