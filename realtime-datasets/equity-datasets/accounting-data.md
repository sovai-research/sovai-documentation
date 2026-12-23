---
description: >-
  Standardized financial accounting data across multiple US publicly traded
  firms.
icon: abacus
---

# Accounting Data

<!-- BEGIN GENERATED: FACTS -->

{% hint style="warning" %}
**Not point-in-time.** Between two filings the values are a straight line towards the next filing, so most weeks hold numbers nobody had yet. In `accounting/weekly`, revenue is more than 5% away from the last filing in 38% of rows and net income in 70% (measured 2026-12-23). Do not backtest on this table as if each row was known on its date.
{% endhint %}

| Dataset | History | Rows | Tickers | Rows with a SEID |
|---|---|--:|--:|--:|
| [`accounting/weekly`](../schema/accounting-weekly.md) | 1993-12-24 to 2026-12-18 | 8,529,644 | 17,121 | 98.8% |

**Publication lag.** 3 days at the last export: the week ending Friday 18 December 2026 was served on Monday 21 December. An export in the middle of a week serves that week early, under its coming Friday.

**Point-in-time.** No. Between two filings the values follow a straight line to the next filing, so most rows already hold part of a report that was not public yet.

**How stable is the history?** History contains filings the vendor added later, and a small share of old values was corrected or removed. [How much changes](../../get-started/history-stability.md).

**Frequency.** Weekly rows from quarterly filings, refreshed weekly.

Counted in the served files on 2026-12-23. Since 2026-12-23 there is no automatic refresh: the data is refreshed by hand, so check the last date before you rely on it.

<!-- END GENERATED: FACTS -->

`Tutorials` are the best documentation — [<mark style="color:blue;">`Accounting Data Tutorial`</mark>](https://colab.research.google.com/github/sovai-research/sovai-public/blob/main/notebooks/datasets/Accounting%20Data.ipynb)

<table data-column-title-hidden data-view="cards"><thead><tr><th>Category</th><th>Details</th></tr></thead><tbody><tr><td><strong>Input Datasets</strong></td><td>Quarterly fundamentals from company filings</td></tr><tr><td><strong>Models Used</strong></td><td>None: derived measures and a weekly grid</td></tr><tr><td><strong>Model Outputs</strong></td><td>Weekly accounting values</td></tr></tbody></table>

## Description

Balance sheet, income statement and cash flow values for US listed companies, spread from the quarterly filings onto a weekly grid.

Income and cash flow items cover a single quarter. A missing value is served as 0.

## Data Access

### Retrieving Data

#### Ticker Data

```python
import sovai as sov
df_accounting = sov.data("accounting/weekly", tickers=["MSFT", "TSLA", "META"])
```

<figure><img src="../../.gitbook/assets/accounting_data_1 (2).png" alt=""><figcaption></figcaption></figure>

#### Latest Data

```python
import sovai as sov
df_accounting = sov.data("accounting/weekly")
```

#### All Data

```python
import sovai as sov
df_accounting = sov.data("accounting/weekly", full_history=True)
```

## Reports

### Balance Sheet Report

```python
import sovai as sov
sov.report("accounting", report_type="balance_sheet", ticker="MSFT")
```

<figure><img src="../../.gitbook/assets/accounting_data_2 (2).png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/accounting_data_3 (3).png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/accounting_data_4 (2).png" alt=""><figcaption></figcaption></figure>

## Plots

### Tree Plot

```python
import sovai as sov
sov.plot("accounting", chart_type="balance", ticker="MSFT")
```

<figure><img src="../../.gitbook/assets/accounting_data_5 (2).png" alt=""><figcaption></figcaption></figure>

## Columns

<!-- BEGIN GENERATED: COLUMNS -->

Every column with its type, unit and meaning, what the date means, and when a row is known:

* [`accounting/weekly`](../schema/accounting-weekly.md): Accounting values, weekly (84 columns)

<!-- END GENERATED: COLUMNS -->

