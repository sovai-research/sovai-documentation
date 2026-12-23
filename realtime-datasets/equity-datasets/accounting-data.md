---
description: >-
  Standardized financial accounting data across multiple US publicly traded
  firms.
icon: abacus
---

# Accounting Data

<!-- BEGIN GENERATED: FACTS -->

| Dataset | History | Rows | Tickers | Rows with a SEID |
|---|---|--:|--:|--:|
| [`accounting/weekly`](../schema/accounting-weekly.md) | 1993-12-24 to 2026-12-18 | 8,529,644 | 17,121 | 98.8% |

**Publication lag.** 3 days at the last export: the week ending Friday 18 December 2026 was served on Monday 21 December. An export in the middle of a week serves that week early, under its coming Friday.

**Point-in-time.** Yes, by filing date. Each row holds only what the company had filed by that Friday, as first reported, and stays blank where the filing says nothing. History contains filings the vendor added later. (Read from the pipeline code, not tested.)

**How stable is the history?** History contains filings the vendor added later, and a small share of old values was corrected or removed. [How much changes](../../get-started/history-stability.md).

**Frequency.** Weekly rows, refreshed weekly. The numbers change when the company files, usually once a quarter.

Counted in the served files on 2026-12-23. Since 2026-12-23 there is no automatic refresh: the data is refreshed by hand, so check the last date before you rely on it.

<!-- END GENERATED: FACTS -->

`Tutorials` are the best documentation — [<mark style="color:blue;">`Accounting Data Tutorial`</mark>](https://colab.research.google.com/github/sovai-research/sovai-public/blob/main/notebooks/datasets/Accounting%20Data.ipynb)

<table data-column-title-hidden data-view="cards"><thead><tr><th>Category</th><th>Details</th></tr></thead><tbody><tr><td><strong>Input Datasets</strong></td><td>Quarterly fundamentals from company filings</td></tr><tr><td><strong>Models Used</strong></td><td>None: derived measures and a weekly grid</td></tr><tr><td><strong>Model Outputs</strong></td><td>Weekly accounting values</td></tr></tbody></table>

## Description

Balance sheet, income statement and cash flow values for US listed companies, on a weekly grid. Each week shows the company's newest filing.

* **Only what the company had filed by that date, as first reported.** A filing counts from the first Friday on or after the day it was filed, until the next one. Later corrections do not reach back.
* **Blank means the filing did not state it.** We do not fill blanks. A 0 is a 0 at the vendor.
* **Income and cash flow items cover a single quarter.** The balance sheet is the one at the end of that quarter.
* Companies that report by half-years or once a year have a balance sheet here and blanks for income and cash flow. Their yearly figures are in [Financial Ratios](financial-ratios.md).
* **A late company has missing weeks.** Its rows stop 13 weeks after its next report was due and come back when it files.
* **At banks, revenue is after interest expense,** and at most of them also after the provision for loan losses.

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

