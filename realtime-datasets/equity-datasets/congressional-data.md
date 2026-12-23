---
description: >-
  Stock trades that members of the US House and Senate report under the STOCK Act,
  with the trade day and the filing day.
icon: users-between-lines
---

# Congressional Data

<!-- BEGIN GENERATED: FACTS -->

| Dataset | History | Rows | Tickers | Rows with a SEID |
|---|---|--:|--:|--:|
| [`congress`](../schema/congress.md) | 2014-01-03 to 2026-12-17 | 104,722 | 5,174 | 99.1% |
| [`house/documents`](../schema/house-documents.md) | no date | 8,510 | - | - |
| [`house/hon`](../schema/house-hon.md) | no date | 531 | - | - |
| [`senators`](../schema/senators.md) | no date | 2,444 | - | - |
| [`senators/transactions/scanned`](../schema/senators-transactions-scanned.md) | no date | 605 | - | - |

**Frequency.** Trades arrive as members file. Built to refresh daily.

Counted in the served files on 2026-12-23. Since 2026-12-23 there is no automatic refresh: the data is refreshed by hand, so check the last date before you rely on it.

<!-- END GENERATED: FACTS -->

`Tutorials` are the best documentation — [<mark style="color:blue;">`Congressional Tutorial`</mark>](https://colab.research.google.com/github/sovai-research/sovai-public/blob/main/notebooks/datasets/Congressional%20Trading.ipynb)

<table data-column-title-hidden data-view="cards"><thead><tr><th>Category</th><th>Details</th></tr></thead><tbody><tr><td><strong>Input Datasets</strong></td><td>House and Senator Filings</td></tr><tr><td><strong>Models Used</strong></td><td>Parsing, Regex</td></tr><tr><td><strong>Model Outputs</strong></td><td>Standardized Rows</td></tr></tbody></table>

## Description

The Congressional Trading dataset offers comprehensive insights into the financial transactions of U.S. Congress members, encompassing both Senate and House representatives. This dataset includes detailed information on securities traded, transaction dates, types of transactions (e.g., purchases, sales), transaction amounts, political party affiliations, and pertinent biographical details of each legislator.

By providing transparency into the investment activities of elected officials, this data serves as a crucial tool for constituents, analysts, investors, and policymakers to monitor potential conflicts of interest, assess ethical compliance, and understand the financial behaviors of those in power.

## Data Access

The whole table is small, so load it once and filter it.

```python
import sovai as sov
df_congress = sov.data("congress")
```

<figure><img src="../../.gitbook/assets/congressional_data_1 (2).png" alt=""><figcaption></figcaption></figure>

## Columns

<!-- BEGIN GENERATED: COLUMNS -->

Every column with its type, unit and meaning, what the date means, and when a row is known:

* [`congress`](../schema/congress.md): Congressional trading (18 columns)
* [`house/documents`](../schema/house-documents.md): House trade filings (6 columns)
* [`house/hon`](../schema/house-hon.md): House filers (5 columns)
* [`senators`](../schema/senators.md): Senate trade filings (9 columns)
* [`senators/transactions/scanned`](../schema/senators-transactions-scanned.md): Senate paper filings (4 columns)

<!-- END GENERATED: COLUMNS -->

## Use Cases

1. Investment Signal Generation: Utilize trading activities of congressional members to identify potential investment opportunities and market trends.
2. Insider Trading Detection: Monitor transactions by lawmakers to spot unusual trading patterns that may indicate insider information usage.
3. Sector Influence Analysis: Analyze which sectors are frequently traded by representatives to anticipate legislative support and its impact on those industries.
4. Portfolio Diversification: Incorporate insights from congressional trading data to diversify investments based on the financial behaviors of elected officials.

***
