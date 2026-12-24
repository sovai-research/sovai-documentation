---
description: >-
  Applications of US employers to hire foreign workers on H-1B, H-1B1 and E-3
  visas: job, place, pay and decision.
icon: users-between-lines
---

# Employee Visa

<!-- BEGIN GENERATED: FACTS -->

{% hint style="danger" %}
**Do not use `predicted_pay` and `wage_potential_increase` on rows where `wage_rate_of_pay_to` is 0.** There the employer gave no upper end, and both columns count it as zero: `predicted_pay` is half the pay offered and `wage_potential_increase` is minus the whole pay. That is so on 1,456,318 rows, 15% of all: 78% of those received in 2016 and 2017, 65% of 2018 and 15% of 2015. Use `wage_rate_of_pay_from` there. A corrected file is prepared.
{% endhint %}

| Dataset | History | Rows | Tickers | Rows with a SEID |
|---|---|--:|--:|--:|
| [`visas/h1b`](../schema/visas-h1b.md) | 2007-09-26 to 2026-09-30 | 9,701,162 | 9,112 | 98.6% |

**Publication lag.** About 4 months. For the newest file (decisions of July to September 2026) half of the applications were served within 115 days of being received and 1 in 10 only after 154 days; the newest took 57.

**Point-in-time.** Partly. The date is the day the Labor Department received the application, not the day it was published, and the publication day is not stored.

**Frequency.** The department publishes quarterly. Built to refresh once a month.

Counted in the served files on 2026-12-23. Since 2026-12-23 there is no automatic refresh: the data is refreshed by hand, so check the last date before you rely on it.

<!-- END GENERATED: FACTS -->

`Tutorials` are the best documentation — [<mark style="color:blue;">`Employee Visa Tutorial`</mark>](https://colab.research.google.com/github/sovai-research/sovai-public/blob/main/notebooks/datasets/Employee%20Visa.ipynb)

<table data-column-title-hidden data-view="cards"><thead><tr><th>Category</th><th>Details</th></tr></thead><tbody><tr><td><strong>Input Datasets</strong></td><td>Government Data</td></tr><tr><td><strong>Models Used</strong></td><td>Parsing, Regex</td></tr><tr><td><strong>Model Outputs</strong></td><td>Standardized Rows</td></tr></tbody></table>

## Description

One row per application, dated on the day the Department of Labor received it. All employers are in it, listed and private.

An application is a step before a visa. It is not a hire, and many never lead to one.

## Data Access

The files come out once a quarter; the rows are by day. Give tickers for listed companies, or `PRIVATE` for all other employers.

```python
import sovai as sov
df_visa = sov.data("visas/h1b", start_date="2010-01-01", tickers=["MSFT","TSLA"])
```

<figure><img src="../../.gitbook/assets/employee_visa_1 (2).png" alt=""><figcaption></figcaption></figure>

Pictures are from 2024 and show the layout, not today's values.

Pay is per `wage_unit_of_pay` (Hour, Week, Bi-Weekly, Month, Year). Never average it over different units.

## Columns

<!-- BEGIN GENERATED: COLUMNS -->

Every column with its type, unit and meaning, what the date means, and when a row is known:

* [`visas/h1b`](../schema/visas-h1b.md): Work visa applications (H-1B, H-1B1, E-3) (44 columns)

<!-- END GENERATED: COLUMNS -->

## Use Cases

* **Hiring plans**: which jobs a company wants to fill with foreign workers, where, and at what pay.
* **Pay offered**: compare `wage_rate_of_pay_from` across employers for the same occupation and `wage_unit_of_pay`.
* **Private employers**: `seid` identifies employers that are not listed, so you can follow them too.

***
