---
description: >-
  A look at some of the largest firms and their daily wikipedia page views and
  trends.
icon: wikipedia-w
---

# Wikipedia Views

<!-- BEGIN GENERATED: FACTS -->

{% hint style="warning" %}
**Companies that no longer trade are often missing, or stand under another company.** In June 2018 only about half of the largest companies that were bought later have a row, against more than nine in ten of those that still trade. Where a symbol was used again, the old company's views can stand under its new holder: Anadarko's page is under ARKO Petroleum (`APC`). For 80 tickers the views of two companies' pages are added up, for example Citigroup and Chrysler under `C`. Do not test a strategy on companies that failed or were bought with this table. Five of the 200 largest companies of today have no row either: SK hynix, Sony, Spotify, PDD and Trane. PayPal and Ferrari are missing too. For a few companies the table counts a page that only forwards to the article, so their views are far too low: Interactive Brokers (`IBKR`) has about 10 a day, its article about 550; Banco Santander (`SAN`) has 90, its article about 430.
{% endhint %}

| Dataset | History | Rows | Tickers | Rows with a SEID |
|---|---|--:|--:|--:|
| [`wikipedia/views`](../schema/wikipedia-views.md) | 2015-07-31 to 2026-12-19 | 14,672,847 | 3,689 | 99.4% |

**Publication lag.** 1 to 2 days (two exports).

**Point-in-time.** Partly. View counts are those of the day, but past ranks are calculated again on every run with today's list of companies. (Read from the pipeline code, not tested.)

**Frequency.** Daily rows, refreshed once a week on Friday.

Counted in the served files on 2026-12-23. Since 2026-12-23 there is no automatic refresh: the data is refreshed by hand, so check the last date before you rely on it.

<!-- END GENERATED: FACTS -->

`Tutorials` are the best documentation — [<mark style="color:blue;">`Wikipedia Views Tutorial`</mark>](https://colab.research.google.com/github/sovai-research/sovai-public/blob/main/notebooks/datasets/Wikipedia.ipynb)

<table data-column-title-hidden data-view="cards"><thead><tr><th>Category</th><th>Details</th></tr></thead><tbody><tr><td><strong>Input Datasets</strong></td><td>Wikimedia page views, Wikidata</td></tr><tr><td><strong>Models Used</strong></td><td>None: ranks and moving averages</td></tr><tr><td><strong>Model Outputs</strong></td><td>Views and Trends</td></tr></tbody></table>

## Description

Daily views of each company's English Wikipedia article, how that ranks against other companies, and whether attention is rising or fading.

It includes metrics on view counts, relative views, and derived alpha/beta proxies to help investors gauge short-term and long-term trends in public attention towards specific stocks.

## Data Access

#### Latest Data

```python
import sovai as sov
df_news = sov.data("wikipedia/views")
```

#### All Data

This data is around 1GB if you download the entire dataset.

```python
import sovai as sov
df_news = sov.data("wikipedia/views", full_history=True)
```

<figure><img src="../../.gitbook/assets/wikipedia_views_1 (2).png" alt=""><figcaption></figcaption></figure>

Pictures are from 2024 and show the layout, not today's values.

#### Filtered Dataset

```python
import sovai as sov
df_news = sov.data("wikipedia/views", start_date="2017-03-30", tickers=["MSFT","TSLA"])
```

## Columns

<!-- BEGIN GENERATED: COLUMNS -->

Every column with its type, unit and meaning, what the date means, and when a row is known:

* [`wikipedia/views`](../schema/wikipedia-views.md): Wikipedia attention, daily (12 columns)

<!-- END GENERATED: COLUMNS -->

## Use Cases

This dataset is designed to provide investors with a detailed analysis of market interest and sentiment towards various financial entities, as reflected in Wikipedia page views. By analyzing page view trends and volatility, investors can gain insights into public interest and market sentiment, which are crucial factors in investment decision-making.

This dataset can be leveraged by investors for various purposes:

* **Market Sentiment Analysis:** By analyzing trends and volatility in page views, investors can gauge public interest and sentiment towards specific tickers.
* **Investment Decision Support:** Insights from the dataset can support buy, hold, or sell decisions based on the perceived interest and sentiment dynamics.
* **Risk Assessment:** Variability in page views, as indicated by beta proxies, can aid in assessing the market's perception of risk associated with certain tickers.
* **Trend Identification:** Alpha proxies provide a means to identify emerging trends in investor interest, which can be precursors to market movements.
* **Comparative Analysis:** Comparing alpha and beta metrics across different tickers can help identify outperformers or underperformers in terms of market interest.

***
