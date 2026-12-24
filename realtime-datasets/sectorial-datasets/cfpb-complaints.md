---
description: >-
  This section covers the usage of the Consumer Financial Complaint
  ticker-mapped dataset.
icon: star-sharp-half-stroke
---

# CFPB Complaints

<!-- BEGIN GENERATED: FACTS -->

{% hint style="warning" %}
**The scores jump on 24 April 2017 and on 25 August 2023, and some large banks stand in the table of unlisted companies.** On these two days the CFPB changed its list of products and issues. The average `culpability_score` of TransUnion falls from 0.97 to 0.46 at the first and from 0.42 to 0.07 at the second (28 days before and after). `grievance_score` and `total_risk_rating` move too. The jumps come from the new list, not from the companies. Compare companies on the same day, not one company across these days. Huntington, BMO, TD Bank (to October 2024), Nationstar (to October 2018) and Rocket Mortgage (to 2021) are in `complaints/private`. Santander's US holding stands under `SOV` and GM Financial under `ACF`. The number of complaints is right.
{% endhint %}

| Dataset | History | Rows | Tickers | Rows with a SEID |
|---|---|--:|--:|--:|
| [`complaints/public`](../schema/complaints-public.md) | 2011-12-01 to 2026-12-20 | 18,282,161 | 403 | 100% |
| [`complaints/private`](../schema/complaints-private.md) | 2011-12-01 to 2026-12-19 | 1,718,213 | - | 96.4% |

**Publication lag.** 1 day for the first complaints of a day, about 15 days until nearly all are in. On 25 November 2026 the table held 39% of the complaints of the last 4 days, 68% of those 4 to 7 days old and 92% of those 8 to 14 days old.

**Point-in-time.** Partly. Rows are dated on the day the complaint arrived, but it is published later, and the company's answer and the risk scores are known later still.

**Frequency.** Daily events. Designed to refresh once a week, on Sunday.

Counted in the served files on 2026-12-23. Since 2026-12-23 there is no automatic refresh: the data is refreshed by hand, so check the last date before you rely on it.

<!-- END GENERATED: FACTS -->

`Tutorials` are the best documentation — [<mark style="color:blue;">`Consumer Financial Complaints Tutorial`</mark>](https://colab.research.google.com/github/sovai-research/sovai-public/blob/main/notebooks/datasets/Consumer%20Financial%20Complaints.ipynb)

<table data-column-title-hidden data-view="cards"><thead><tr><th>Category</th><th>Details</th></tr></thead><tbody><tr><td><strong>Input Datasets</strong></td><td>CFPB Filings</td></tr><tr><td><strong>Models Used</strong></td><td>LLMs, Parsing, Risk Scoring</td></tr><tr><td><strong>Model Outputs</strong></td><td>CFPB Risk Scores</td></tr></tbody></table>

## Description

This dataset provides detailed information on consumer complaints filed against financial institutions, mapped to company ticker symbols. It includes data on complaint types, company responses, and resolution status, along with derived risk scores.&#x20;

This data enables analysis of consumer sentiment, regulatory compliance, and potential risks across different financial companies and products.

## Data Access

```python
import sovai as sov
df_complaints = sov.data("complaints/public")
```

### Accessing Specific Tickers

You can also retrieve data for specific tickers. For example:

```python
df_ticker_complaints = sov.data("complaints/public", tickers=["WFC", "JPM"], start_date="2025-01-01")
```

Large companies have many complaints. Experian alone has about 5 million rows, so give a `start_date` when you ask for one of the credit bureaus.

## Columns

<!-- BEGIN GENERATED: COLUMNS -->

Every column with its type, unit and meaning, what the date means, and when a row is known:

* [`complaints/public`](../schema/complaints-public.md): Consumer complaints, listed companies (26 columns)
* [`complaints/private`](../schema/complaints-private.md): Consumer complaints, companies without a ticker (26 columns)

<!-- END GENERATED: COLUMNS -->

## Use Cases

1. Risk Assessment: Evaluate the risk profile of financial institutions based on complaint data.
2. Consumer Sentiment Analysis: Analyze consumer sentiment towards different financial products and companies.
3. Regulatory Compliance: Monitor compliance issues and identify potential regulatory risks.
4. Product Performance Evaluation: Assess the performance and issues related to specific financial products.
5. Competitive Analysis: Compare complaint profiles across different financial institutions.
6. Geographic Trend Analysis: Identify regional trends in financial complaints.
7. Customer Service Improvement: Identify areas for improvement in customer service based on complaint types and resolutions.
8. ESG Research: Incorporate complaint data into Environmental, Social, and Governance (ESG) assessments.
9. Fraud Detection: Identify patterns that might indicate fraudulent activities.
10. Policy Impact Assessment: Evaluate the impact of policy changes on consumer complaints over time.

The resulting dataset provides a comprehensive view of consumer complaints in the financial sector, enabling detailed analysis of company performance, consumer issues, and regulatory compliance.
