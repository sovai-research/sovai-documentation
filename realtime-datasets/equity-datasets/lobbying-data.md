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

This documentation provides a clear guide on how to access the dataset, and can be easily extended or modified as needed for additional details.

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
