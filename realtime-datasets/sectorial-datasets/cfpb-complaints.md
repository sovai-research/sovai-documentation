---
description: >-
  This section covers the usage of the Consumer Financial Complaint
  ticker-mapped dataset.
icon: star-sharp-half-stroke
---

# CFPB Complaints

<!-- BEGIN GENERATED: FACTS -->

{% hint style="warning" %}
**Some large banks stand in the table of unlisted companies.** Huntington, BMO, BBVA USA, TD Bank (to October 2024), Nationstar (to October 2018), LexisNexis (to 2022) and Rocket Mortgage (to 2021) are in `complaints/private`. Santander's US holding stands under `SOV` and GM Financial under `ACF`. CoreLogic, Discover, Santander Consumer and Mr. Cooper keep their symbol after they were bought. Together that is about 0.6% of the rows. The number of complaints is right.
{% endhint %}

| Dataset | History | Rows | Tickers | Rows with a SEID |
|---|---|--:|--:|--:|
| [`complaints/public`](../schema/complaints-public.md) | 2011-12-01 to 2026-12-20 | 18,282,017 | 405 | 100% |
| [`complaints/private`](../schema/complaints-private.md) | 2011-12-01 to 2026-12-19 | 1,718,357 | - | 96.4% |

**Publication lag.** 1 day for the first complaints of a day, about 15 days until nearly all are in. On 25 November 2026 the table held 39% of the complaints of the last 4 days, 68% of those 4 to 7 days old and 92% of those 8 to 14 days old.

**Point-in-time.** Partly. Rows are dated on the day the complaint arrived, but it is published later, and the company's answer is known later still.

**Frequency.** Daily events. Designed to refresh once a week, on Sunday.

Counted in the served files on 2026-12-26. Since 2026-12-23 there is no automatic refresh: the data is refreshed by hand, so check the last date before you rely on it.

<!-- END GENERATED: FACTS -->

`Tutorials` are the best documentation — [<mark style="color:blue;">`Consumer Financial Complaints Tutorial`</mark>](https://colab.research.google.com/github/sovai-research/sovai-public/blob/main/notebooks/datasets/Consumer%20Financial%20Complaints.ipynb)

<table data-column-title-hidden data-view="cards"><thead><tr><th>Category</th><th>Details</th></tr></thead><tbody><tr><td><strong>Input Datasets</strong></td><td>CFPB Filings</td></tr><tr><td><strong>Models Used</strong></td><td>LLMs, Parsing, Risk Scoring</td></tr><tr><td><strong>Model Outputs</strong></td><td>CFPB Risk Scores</td></tr></tbody></table>

## Description

This dataset provides detailed information on consumer complaints filed against financial institutions, mapped to company ticker symbols. It includes data on complaint types, company responses, and resolution status, along with derived risk scores.&#x20;

This data enables analysis of consumer sentiment, regulatory compliance, and potential risks across different financial companies and products.

### The four scores

* **`culpability_score`:** the chance that a complaint ends badly for the company: it pays money, answers late, closes without a word, or says in public that it made a mistake. Each year is scored by a model that saw only complaints received more than 120 days before that year, and never the answer to the row's own complaint. It is blank for 2011 and 2012, because there was no earlier year to learn from. The number is on a stretched scale (the chance to the power 0.2), so use it to rank complaints and not as a percentage.
* **`grievance_score`:** how severe the product and the issue named in the row sound. All complaints about the same product and issue have the same value.
* **`complaint_score`:** how severe the consumer's own text sounds. It is blank where there is no text, which is 90% of the rows for listed companies. The CFPB no longer publishes the texts, so new complaints have none.
* **`total_risk_rating`:** the average of `culpability_score` and `grievance_score`. Do not compare it with ratings from before the export of 26 December 2026: those counted a missing text as 0.

`complaint_score` comes from a language model that compares the first 400 characters of the text with 30 example sentences written by us, 15 severe and 15 less severe. Texts with the same first 400 characters always get the same score. `grievance_score` does the same with the product and the issue. Neither learns from how complaints ended.

**`culpability_score` says nothing about relief without money.** It is made for money paid, late answers, closes without a word and admitted faults. There it tells bad endings from the others better every time we looked: 0.68 in 2013, 0.78 in 2015, 0.91 in 2020 and 0.94 in 2022, where 0.5 is guessing and 1 is perfect. For relief of any kind it was no better than guessing in 2018 (0.50) and pointed the wrong way in 2022 (0.25).

**Compare companies on one date, not one company over the years.** Each year has its own model, so the level of `culpability_score` and `total_risk_rating` steps on 1 January. The same kind of complaint scored 0.74 in December 2013 and 0.52 in January 2014.

**A small look ahead is left in `culpability_score`.** The model of a year learns from complaints received more than 120 days before 1 January, but a company may add its public statement up to 180 days after the complaint. In the worst case that moves a score by 0.010 on average in 2016, 0.014 in 2018 and 0.007 in 2021, and the average of a year by 0.002 at most. The answer to the row's own complaint is never used.

**Does a severe text mean money back?** No, it is the other way round:

| Year | Paid money, most severe fifth of the texts | Paid money, least severe fifth |
|---|--:|--:|
| 2015 | 2.8% | 15.1% |
| 2022 | 0.9% | 7.0% |

Most of that comes from what the complaint is about: inside one product almost no link is left. Read it as a measure of how a text sounds, not as a forecast.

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

**Do not remove repeats when you count complaints.** Rows can be equal in every column, and each is a complaint with its own number at the CFPB. That is 12.9% of the rows in `complaints/public` and 1.7% in `complaints/private`. None of them has a text.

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
