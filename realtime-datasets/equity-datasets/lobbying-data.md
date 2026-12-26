---
description: >-
  A ticker matched lobbying data to see fine-grained corporate lobbying
  behaviour.
icon: microblog
---

# Lobbying Data

<!-- BEGIN GENERATED: FACTS -->

{% hint style="danger" %}
**Do not add up `spend` by company yet.** Some large companies stand under an old symbol or under `PRIVATE`. T-Mobile USA's 1,067 reports are under `VSTR1`, United Airlines' 638 under `CAL1`, Pacific Gas and Electric's 434 under `PCG6.F`, and 1,361 of the 1,831 reports of Altria are under `PRIVATE`. The reports of SanDisk and SailPoint since their new listing in 2025 are under the old symbols `SNDK1` and `SAIL1`. A corrected list of owners is being prepared.
{% endhint %}

| Dataset | History | Rows | Tickers | Rows with a SEID |
|---|---|--:|--:|--:|
| [`lobbying`](../schema/lobbying.md) | 2007-07-20 to 2026-12-20 | 1,536,439 | 4,382 | 97.8% |

**Publication lag.** 0 to 2 days after the filing was posted (two exports).

**Point-in-time.** Yes. The date is the day the filing was posted, so it was public that day; the link to a company follows today's company list.

**Frequency.** Filings bunch around the quarterly deadlines, with amendments in between. Built to refresh daily.

Counted in the served files on 2026-12-23. Since 2026-12-23 there is no automatic refresh: the data is refreshed by hand, so check the last date before you rely on it.

<!-- END GENERATED: FACTS -->

`Tutorials` are the best documentation — [<mark style="color:blue;">`Lobbying Data Tutorial`</mark>](https://colab.research.google.com/github/sovai-research/sovai-public/blob/main/notebooks/datasets/Lobbying%20Analysis.ipynb)

<table data-column-title-hidden data-view="cards"><thead><tr><th>Category</th><th>Details</th></tr></thead><tbody><tr><td><strong>Input Datasets</strong></td><td>Lobbying Filings</td></tr><tr><td><strong>Models Used</strong></td><td>Parsing, Scraping</td></tr><tr><td><strong>Model Outputs</strong></td><td>Lobbying Data</td></tr></tbody></table>

## Description

This dataset provides detailed information on corporate lobbying activities, including spending amounts, issues lobbied, and involved entities for various companies.&#x20;

It offers investors, researchers, and policymakers valuable insights into corporate influence on policy-making, regulatory trends, and potential political risks, enabling more informed decision-making in areas like ESG investing, competitive analysis, and public policy research.

***

## Data Access

#### Lobbying Dataset

The Lobbying dataset provides detailed information on lobbying activities, including client information, spending, and lobbying issues for various companies.

<pre class="language-python"><code class="lang-python"><strong>import sovai as sov
</strong><strong>df_lobbying = sov.data("lobbying")
</strong></code></pre>

#### Accessing Specific Tickers

You can also retrieve data for specific tickers. For example:

```python
import sovai as sov
df_ticker_lobbying = sov.data("lobbying", tickers=["WFC", "EXPGY"])
```

## How to add up amounts

`spend` is what each report states. A plain sum counts money twice:

* **An amendment replaces the earlier report,** and both are in the data.
* **A company's own report includes what it paid its lobbying firms,** and the firms report the same fees again as their income.

The column `counts_until` solves both. It is the moment from which a report must no longer be added to its company's total. Blank means that it counts today.

```python
import sovai as sov

df = sov.data("lobbying", tickers=["WFC", "MSFT", "PFE"], start_date="2023-01-01").reset_index()

df = df[df["counts_until"].isna()]          # leave out what was replaced or is counted elsewhere
spend = df.groupby(["ticker", "quarter"])["spend"].agg(
    reported="sum", blanks=lambda x: x.isna().sum())
spend["at_most"] = spend["reported"] + 5000 * spend["blanks"]
spend.tail()
```

`reported` is the sum of the stated amounts. A blank `spend` means "less than $5,000": the filer ticked a box instead of giving an amount. It is unknown and small, not zero, so `at_most` adds $5,000 for each. On the listed companies of 2020 and 2021 the column turns a plain sum of $3.83 billion into $2.79 billion.

**For a backtest,** ask what was known on the day. An amendment or an own report can come later than the report it replaces:

```python
import pandas as pd

day = pd.Timestamp("2024-06-30", tz="UTC")
known = df_all[(df_all["date_time"] <= day)
               & (df_all["counts_until"].isna() | (df_all["counts_until"] > day))]
```

Here `df_all` is the table before the first filter.

* **When a report stops counting:** at a later amendment for the same client, filer and quarter; or, for the report of a lobbying firm, when the company posts its own report with an amount for that quarter. If the own report came first, `counts_until` is earlier than the firm's own `date_time`, and that report never counts.
* **It is still an estimate.** Filers round to the nearest $10,000. A subsidiary may file its own report while the parent's firms report for the whole group; the firms' fees are then left out although the own report does not hold them all.
* **Two plain reports for the same quarter count twice.** Neither is marked as an amendment, and often the second is the next quarter's report with the wrong label. There are 7,514 cases, $471 million at most.
* **A few fees are left out although the own report belongs to another part of the group.** A former company and today's can share a ticker with two `seid` values: 5,928 reports, $270 million.
* **An own report without an amount does not replace the fees.** In the third quarter of 2022 ZTE's own report said "No Activity" while a firm reported fees of $410,000. The fees count.
* **Very large amounts can be typing errors.** One filer wrote $999,999,999 and corrected it to $200,000 the next day; the column handles that. An error that nobody corrected stays in the table as filed.
* **Private organisations** all have the ticker `PRIVATE`. For them the company is the `seid`, so group by `seid`.
* **The half-year forms of 2008** have no `quarter` and are never marked. A blank there means "less than $10,000".

#### What the amount stands for

| `transaction_type` | Whose money it is |
|---|---|
| `lobbying_income` | Fees a lobbying firm received from the client. Also an own report that ticks the income box, or gives neither an amount nor a method |
| `direct_lobbying_expense` | The organisation's own expenses, by the definition of the Lobbying Disclosure Act (method A) |
| `ngo_lobbying_expense` | The organisation's own expenses, by the tax rules for charities (method B) |
| `indirect_lobbying_expense` | The organisation's own expenses, by the tax rules for lobbying costs that a business cannot deduct (method C) |
| `lobbying_expense` | The organisation's own expenses, with no method named in the report. Rare |

Methods B and C can include lobbying of states and of the public, so do not compare their amounts one to one with method A. If you join our rows to the LDA service itself: it writes the method letter small until December 2021 and as a capital since January 2022, so compare without regard to case.

## Columns

<!-- BEGIN GENERATED: COLUMNS -->

Every column with its type, unit and meaning, what the date means, and when a row is known:

* [`lobbying`](../schema/lobbying.md): US federal lobbying (40 columns)

<!-- END GENERATED: COLUMNS -->

## Use Cases

1. Corporate Influence Analysis: Examine how companies allocate resources to influence policy-making.
2. Sector Trends: Identify trends in lobbying activities across different sectors or industries.
3. Regulatory Impact Assessment: Analyze the relationship between lobbying efforts and regulatory outcomes.
4. ESG Research: Incorporate lobbying data into Environmental, Social, and Governance (ESG) assessments.
5. Political Risk Analysis: Evaluate potential political risks for companies based on their lobbying activities.
6. Corporate Strategy Insights: Gain insights into companies' strategic priorities by analyzing their lobbying focus areas.
7. Competitive Intelligence: Compare lobbying activities among competitors in the same industry.
8. Public Policy Research: Study the influence of corporate lobbying on public policy development.
9. Investor Due Diligence: Provide additional context for investor research and due diligence processes.
10. Transparency Reporting: Support corporate transparency initiatives by analyzing and reporting on lobbying activities.&#x20;

This dataset forms a comprehensive resource for analyzing corporate lobbying activities, enabling detailed examination of spending patterns, issue focus, and potential policy influences across different companies and sectors.

***
