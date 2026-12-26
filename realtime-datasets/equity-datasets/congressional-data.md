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
| [`congress`](../schema/congress.md) | 2014-01-03 to 2026-12-22 | 119,574 | 5,202 | 94.7% |

**Publication lag.** 1 to 6 days after the report was filed (four exports). The trade itself is older: half are reported within 28 days, 1 in 10 only after 52 days.

**Point-in-time.** Partly. Rows are dated on the day the trade was reported, but `ExcessReturn`, `PriceChange` and `SPYChange` use later prices.

**Frequency.** Trades arrive as members file. Built to refresh daily.

Counted in the served files on 2026-12-26. Since 2026-12-23 there is no automatic refresh: the data is refreshed by hand, so check the last date before you rely on it.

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

Pictures are from 2024 and show the layout, not today's values.

#### Leave out the filings on paper

Nearly half of the rows come from filings that were handed in on paper and scanned, almost all of Ro Khanna and Michael McCaul. The ticker on such a row is read by machine and was wrong in 4.5% of the rows we checked. The company behind `seid` was wrong in 1.0%, so join on `seid`. Michael McCaul's filings are the most affected, often with a bond or a fund under a company's `seid`. The cases we found are corrected, pages we have not read can hold more. This line leaves the scans out:

```python
text_only = df_congress[~((df_congress["house"] == "Representatives") & df_congress["TickerType"].isna())]
```

It keeps 52,103 of 119,574 rows. It removes all 56,079 scanned rows, and with them 11,392 rows from filings in text form, 10,462 of them filed before 2018. No row of Khanna or McCaul is left, because they file on paper only.

#### Keep the repeats

Equal rows are real trades: the same trade in the account of the member, the spouse, a child or a trust. Do not remove them.

## Columns

<!-- BEGIN GENERATED: COLUMNS -->

Every column with its type, unit and meaning, what the date means, and when a row is known:

* [`congress`](../schema/congress.md): Congressional trading (18 columns)

<!-- END GENERATED: COLUMNS -->

## Use Cases

1. Investment Signal Generation: Utilize trading activities of congressional members to identify potential investment opportunities and market trends.
2. Insider Trading Detection: Monitor transactions by lawmakers to spot unusual trading patterns that may indicate insider information usage.
3. Sector Influence Analysis: Analyze which sectors are frequently traded by representatives to anticipate legislative support and its impact on those industries.
4. Portfolio Diversification: Incorporate insights from congressional trading data to diversify investments based on the financial behaviors of elected officials.

***
