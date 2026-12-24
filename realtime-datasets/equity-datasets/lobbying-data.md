---
description: >-
  A ticker matched lobbying data to see fine-grained corporate lobbying
  behaviour.
icon: microblog
---

# Lobbying Data

<!-- BEGIN GENERATED: FACTS -->

{% hint style="danger" %}
**Do not add up `spend` by company yet.** Some large companies stand under an old symbol or under `PRIVATE`, and some symbols return other organisations. T-Mobile USA's 1,067 reports are under `VSTR1`, United Airlines' 638 under `CAL1`, Pacific Gas and Electric's 434 under `PCG6.F`, and 1,361 of the 1,831 reports of Altria are under `PRIVATE`. `BKNG` returns 611 reports, and 509 of them are of other clients: check the `client` column. Before January 2022 every report says `lobbying_income` in `transaction_type`, also where an organisation paid for its own lobbying (156,349 reports). For those years use `performing_own_lobbying`. A corrected file is being prepared.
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

`spend` is what each report states. A plain sum is wrong in three ways, so take these steps first.

1. **An amendment replaces the earlier report.** Both are in the data.
2. **A company's own report includes what it paid its lobbying firms.** The firms report the same fees again as their income. Where a company's own report for a quarter states an amount, count only that.
3. **A blank means "less than $5,000".** The filer ticked a box instead of giving an amount. It is unknown and small, not zero. Show how many there are and what they could add at most.

```python
import sovai as sov

df = sov.data("lobbying", tickers=["WFC", "MSFT", "PFE"], start_date="2023-01-01").reset_index()

# 1. Drop a report when a later amendment covers the same client, filer and quarter.
key = ["client_id", "registrant_id", "quarter"]
amended = df["date_time"].where(df["filing_type"].str.contains("Amendment"))
last_amendment = amended.groupby([df[k] for k in key]).transform("max")
df = df[~(df["date_time"] < last_amendment)]

# 2. Where the company states an amount in its own report, leave out its firms' fees.
own = df["transaction_type"] != "lobbying_income"
stated = own & df["spend"].notna()
has_own = stated.groupby([df["ticker"], df["quarter"]]).transform("any")
df = df[own | ~has_own]

# 3. Blanks are unknown amounts below $5,000. Count them, do not call them zero.
spend = df.groupby(["ticker", "quarter"])["spend"].agg(
    reported="sum", blanks=lambda x: x.isna().sum())
spend["at_most"] = spend["reported"] + 5000 * spend["blanks"]
spend.tail()
```

`reported` is the sum of the stated amounts, and `at_most` adds $5,000 for every blank. On the listed companies of 2020 and 2021 the three steps turn a plain sum of $3.65 billion into $2.67 billion.

* **It is still an estimate.** Filers round to the nearest $10,000. A subsidiary may file its own report while the parent's firms report for the whole group; step 2 works on `ticker`, so it then leaves out too much.
* **An own report without an amount does not replace the fees.** In the third quarter of 2022 ZTE's own report said "No Activity" while a firm reported fees of
  $410,000. Step 2 keeps the fees.
* **For a backtest, first keep the rows with `date_time` up to that day,** then take the steps. An amendment or an own report can come later than the report it replaces.
* **Very large amounts can be typing errors.** One filer wrote $999,999,999 and corrected it to $200,000 the next day; step 1 handles that. An error that nobody corrected
  stays in the table as filed.
* **Private organisations** all have the ticker `PRIVATE`. Use `seid` in place of `ticker` in steps 2 and 3.
* **The half-year forms of 2008** have no `quarter`, so the steps leave them out. A blank there means "less than $10,000".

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
