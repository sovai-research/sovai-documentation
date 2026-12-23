---
description: >-
  Weekly table of the last earnings report that was public: the result, the
  estimate and the difference, in dollars per share.
icon: users-between-lines
---

# Earnings Surprise

{% hint style="danger" %}
**About half of the companies that later failed or were bought are missing. Do not test a strategy on this set.** Three years before, 48% of those that failed are in the data against 67% of similar companies that are still there, and 53% against 81% for those that were bought.
{% endhint %}

{% hint style="warning" %}
**This dataset is not updated.** It ends on 5 June 2026, because our copies of the vendor's feed end there.
{% endhint %}

{% hint style="info" %}
2,271,364 rows of 6,483 companies, Fridays from 9 January 2015 to 5 June 2026. The table is not part of the [Dataset Catalog](../dataset-catalog.md).
{% endhint %}

`Tutorials` are the best documentation — [<mark style="color:blue;">`Earnings Surprise Tutorial`</mark>](https://colab.research.google.com/github/sovai-research/sovai-public/blob/main/notebooks/datasets/Earnings%20Surprise.ipynb)

## Description

One row per company and week, dated on the Friday: the last earnings report that was public by then, with the result, the estimate and the difference between them.

* **When a report enters.** The feed gives no hour, so a report enters on the next trading day. A row holds the last report that was public before that week's last trading day, so `date_pub` is always before `date`.
* **How long it stays.** A report counts for at most 182 days.
* **Which reports count.** Those for which a filing at the SEC shows within 100 days after the quarter that results were out: Form 8-K item 2.02, Form 10-Q or Form 10-K. 5,444 reports of 1,172 companies have no such filing and are left out.

## Data Access

```python
import sovai as sov
df_earn_surp = sov.data("earnings/surprise", tickers=["AAPL", "MSFT"])
```

## Data Dictionary

| Column | Type | Meaning |
|---|---|---|
| `ticker` | text | The company's ticker today. |
| `date` | datetime | Friday that ends the week. |
| `surprise_probability` | float64 | Blank in every row. The score is no longer calculated: it was taught on rows that looked ahead and on companies that survived. |
| `eps_surprise` | float64 | Result less estimate, in dollars per share of that Friday. |
| `actual_earning_result` | float64 | Earnings per share in the last public report, in dollars per share of that Friday. |
| `estimated_earning` | float64 | The vendor's estimate for that report, in dollars per share of that Friday. See below. |
| `date_pub` | text | First day on which a filing shows that results were out. Always before `date`. |
| `seid` | text | Permanent ID of the security on that Friday. See [Company IDs](../../get-started/seid.md). |

## Before you use it

* **The estimate is not the one of that day.** It is the vendor's figure in the first copy we kept. Of 135,162 past estimates, 608 changed between April and July 2026.
* **Blanks.** The result is blank on 1.05% of the rows, the estimate on 1.44% and the surprise on 1.51%. A blank result belongs nine times in ten to a company that split its shares later, so do not use the blank as a signal.
* **A surprise of exactly 0 is real.** The estimate was met to the cent on 6.1% of the rows.

## Use Cases

* **Company profile:** how often, and by how much, a company missed or beat the estimate.
* **After a report:** put the result, the estimate and the day they were public beside prices, news or filings of the same company.

***
