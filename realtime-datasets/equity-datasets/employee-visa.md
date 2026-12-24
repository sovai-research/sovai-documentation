---
description: >-
  The H1B dataset offers quarterly insights into foreign hiring trends, job
  details, and wages for informed decision-making.
icon: users-between-lines
---

# Employee Visa

<!-- BEGIN GENERATED: FACTS -->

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

The Employee Visa dataset provides quarterly insights into foreign hiring trends among U.S. companies, offering detailed information on job positions, wages, and visa applications across various temporary work visa categories.

This data can serve as a valuable tool for investors to analyze labor market trends, assess company growth strategies, and gauge the impact of immigration policies on different sectors and businesses.

## Data Access

**H1B Table**: This table offers quarterly data to track foreign hiring patterns for publicly traded companies.

```python
import sovai as sov
df_visa = sov.data("visas/h1b", start_date="2010-01-01", tickers=["MSFT","TSLA"])
```

<figure><img src="../../.gitbook/assets/employee_visa_1 (2).png" alt=""><figcaption></figcaption></figure>

Pictures are from 2024 and show the layout, not today's values.

This dataset encompasses detailed records from labor condition applications, which are indicative of employment patterns within companies that hire foreign workers under various temporary visa categories in the United States. It provides a comprehensive view of job positions, wages, and employment periods.

To compare or average pay, use `yearly_pay`. The other pay columns are in the unit that the filer named, from an hour to a year.

## Columns

<!-- BEGIN GENERATED: COLUMNS -->

Every column with its type, unit and meaning, what the date means, and when a row is known:

* [`visas/h1b`](../schema/visas-h1b.md): Work visa applications (H-1B, H-1B1, E-3) (45 columns)

<!-- END GENERATED: COLUMNS -->

## Use Cases

1. **Labor Market Analysis**: Investors can identify trends in employment such as demand for specific roles or average wages offered across sectors, informing investment strategies.
2. **Compliance Monitoring**: Companies can ensure their wage offerings are competitive and compliant with prevailing wage standards for different visa categories.
3. **Immigration Impact Assessment**: Policy analysts can evaluate the effects of visa policies on workforce composition and availability in various industries.
4. **Strategic Planning**: Businesses can plan recruitment strategies based on the availability of talent within certain visa classes and adjust their workforce accordingly.
5. **Investment Decision Making**: Investors can gauge the health and growth potential of sectors by analyzing the number of new and continuing employment positions.

***
