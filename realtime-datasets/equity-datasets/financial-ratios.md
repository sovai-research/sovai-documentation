---
description: >-
  More than 80+ financial ratios calculated from financial statement and market
  data.
icon: percent
---

# Financial Ratios

<!-- BEGIN GENERATED: FACTS -->

| Dataset | History | Rows | Tickers | Rows with a SEID |
|---|---|--:|--:|--:|
| [`ratios/normal`](../schema/ratios-normal.md) | 1998-01-02 to 2026-12-18 | 9,515,654 | 21,098 | 99.9% |
| [`ratios/relative`](../schema/ratios-relative.md) | 1998-01-02 to 2026-12-18 | 9,515,654 | 21,098 | 99.9% |

**Publication lag.** 3 days at the last export: the week ending Friday 18 December 2026 was served on Monday 21 December. An export in the middle of a week serves that week early, under its coming Friday.

**Point-in-time.** Yes, by filing date. Each row uses only what the company had filed by that Friday, as first reported, and the price of that week. History contains filings the vendor added later. One exception: the weeks before a merger with a blank-cheque company closes (see the notes).

**How stable is the history?** History contains filings the vendor added later, and a small share of old values was corrected or removed. [How much changes](../../get-started/history-stability.md).

**Frequency.** Weekly rows, refreshed weekly. The price moves every week, the company figures when the company files, usually once a quarter.

Counted in the served files on 2026-12-26. Since 2026-12-23 there is no automatic refresh: the data is refreshed by hand, so check the last date before you rely on it.

<!-- END GENERATED: FACTS -->

`Tutorials` are the best documentation — [<mark style="color:blue;">`Financial Ratio Analyis Tutorial`</mark>](https://colab.research.google.com/github/sovai-research/sovai-public/blob/main/notebooks/datasets/Financial%20Ratios.ipynb)

<table data-column-title-hidden data-view="cards"><thead><tr><th>Category</th><th>Details</th></tr></thead><tbody><tr><td><strong>Input Datasets</strong></td><td>Quarterly fundamentals, daily prices and valuations</td></tr><tr><td><strong>Models Used</strong></td><td>Transformations, Simple Maths</td></tr><tr><td><strong>Model Outputs</strong></td><td>Standardized Ratios</td></tr></tbody></table>

## Description

Diversified selection of ratios for factor development or bottom-up equity selection strategies. The Financial Ratios dataset offers over 80 standardized financial ratios calculated from financial statements and market data.

This comprehensive set of ratios, covering categories such as liquidity, profitability, efficiency, solvency, cash flow, and valuation, provides investors with crucial metrics for in-depth financial analysis, factor development, and bottom-up equity selection strategies.

## How the ratios are calculated

Each row takes the company's newest filing made by that Friday, as first reported, and the market value of that week.

**The year.** Income and cash flow always cover a year:

| The company's newest filing | The year in the ratio |
|---|---|
| Annual report | The annual figure in that report |
| Report during the year, company files quarters | The sum of the last four quarters, each as first reported. Blank if one is missing |
| Report during the year, no quarterly figures in it | The newest annual report, for at most 15 months after it was filed |

If a company that normally reports quarters leaves one quarter blank, its ratios use the last annual report for that filing. They then stay blank until four quarters are complete again, so you may see a step.

**The main ratios.** Averages are the mean of the last four quarter-ends.

| Ratio | Column | Formula |
|---|---|---|
| ROA | `return_on_assets` | Net income of the year / average total assets |
| ROE | `return_on_equity` | Net income to common shareholders of the year / average equity |
| ROIC | `return_on_invested_capital` | EBIT of the year / average invested capital |
| Asset turnover | `asset_turnover` | Revenue of the year / average total assets |
| P/E | `price_to_earnings` | Market value of the week / net income to common shareholders of the year |
| P/B | `price_to_book` | Market value of the week / equity in the newest filing |
| P/S | `price_to_sales` | Market value of the week / revenue of the year |
| EV/EBITDA | `enterprise_value_to_ebitda` | Enterprise value of the week / EBITDA of the year |
| Dividend yield | `dividend_yield` | Dividends per share of the year / last close of the week |

The formula of every other column is in [`ratios/normal`](../schema/ratios-normal.md). **Blank means unknown:** the filing did not state a number the ratio needs, or the ratio divides by zero.

**Share classes.** `GOOG` has the ratios of Alphabet, as `GOOGL` does. Keep one `ticker` per `seid` and `date` when you count companies. Tracking stocks such as `FWONA` have no market value in some years: see the notes on [`ratios/normal`](../schema/ratios-normal.md#before-you-use-it).

**Check it yourself.** Adding up the last four quarters in [`accounting/weekly`](../schema/accounting-weekly.md) gives the year in the ratio within 1% for 92% of all rows: 99% of the rows that rest on a report during the year, and about two thirds of those that rest on an annual report.

## Data Access

#### Latest Data

```python
import sovai as sov
df_ratios = sov.data("ratios/normal")
```

#### All Data

```python
import sovai as sov
df_ratios = sov.data("ratios/normal", full_history=True)
```

<figure><img src="../../.gitbook/assets/financial_ratios_1 (2).png" alt=""><figcaption></figcaption></figure>

The first picture is from 26 December 2026. The others are from 2024 and show the layout, not today's values.

#### Retrieve a Subsection

Filter by `ticker` or `date` to select ratios:

```python
import sovai as sov
df_ratios = sov.data("ratios/normal", start_date="2008-03-30", tickers=["AMZN","MMM"])
```

#### Relative data

`ratios/relative` ranks each company against all others on the same date.

```python
import sovai as sov
df_percentile = sov.data("ratios/relative", start_date="2018-01-01", tickers=["TSLA", "META"])
```

## Plots

### Benchmark Analysis

```python
import sovai as sov
sov.plot("ratios", chart_type="benchmark")
```

<figure><img src="../../.gitbook/assets/financial_ratios_2 (2).png" alt=""><figcaption></figcaption></figure>

### Dynamic Ratios

```python
import sovai as sov
sov.plot("ratios", chart_type="relative")
```

<figure><img src="../../.gitbook/assets/financial_ratios_3 (2).png" alt=""><figcaption></figcaption></figure>

## Columns

<!-- BEGIN GENERATED: COLUMNS -->

Every column with its type, unit and meaning, what the date means, and when a row is known:

* [`ratios/normal`](../schema/ratios-normal.md): Financial ratios, weekly (94 columns)
* [`ratios/relative`](../schema/ratios-relative.md): Financial ratios ranked across companies, weekly (94 columns)

<!-- END GENERATED: COLUMNS -->

