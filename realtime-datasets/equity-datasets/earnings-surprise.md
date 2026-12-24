---
description: >-
  History to June 2026: the last earnings report that was public in each week,
  with the result, the estimate and the difference, in dollars per share.
icon: users-between-lines
---

# Earnings Surprise

{% hint style="danger" %}
**This dataset ends on 5 June 2026, because the source feed has stopped.** It is a history, not a current feed.
{% endhint %}

{% hint style="danger" %}
**Half of the companies that later failed or were bought are missing, because the vendor's feed lacks them. Do not test a strategy on this set.** Three years before the event, 48% of the companies that failed are here, against 67% of similar companies that are still listed. For companies that were bought it is 53% against 81%.
{% endhint %}

{% hint style="info" %}
2,269,961 rows of 6,477 companies, Fridays from 9 January 2015 to 5 June 2026. The table is not part of the [Dataset Catalog](../dataset-catalog.md).
{% endhint %}

`Tutorials` are the best documentation — [<mark style="color:blue;">`Earnings Surprise Tutorial`</mark>](https://colab.research.google.com/github/sovai-research/sovai-public/blob/main/notebooks/datasets/Earnings%20Surprise.ipynb)

## Description

One row per company and week, dated on the Friday: the last earnings report that was public by then, with the result, the estimate and the difference between them.

* **When a report enters.** The feed gives no hour, so a report enters on the next trading day. A row holds the last report that was public before that week's last trading day, so `date_pub`, the day of that filing, is always before `date`.
* **How long it stays.** A report counts for at most 182 days.
* **Which reports count.** Those for which a filing at the SEC shows within 100 days after the quarter that results were out: Form 8-K item 2.02, Form 10-Q or Form 10-K. 5,493 reports of 1,191 companies have no such filing and are left out.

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
| `surprise_probability` | float64 | Blank in every row. The score is no longer calculated, because a model taught on this feed learns from the companies that survived. |
| `eps_surprise` | float64 | Result less estimate, in dollars per share of that Friday. |
| `actual_earning_result` | float64 | Earnings per share in the last public report, in dollars per share of that Friday. |
| `estimated_earning` | float64 | The vendor's estimate for that report, in dollars per share of that Friday. See below. |
| `date_pub` | text | First day on which a filing shows that results were out. Always before `date`. |
| `seid` | text | Permanent ID of the security on that Friday. See [Company IDs](../../get-started/seid.md). |

## Before you use it

* **The estimate is not always the one of that day.** It is the vendor's figure as we first copied it. For reports before April 2026 that is not the estimate of the day. Of 135,162 past estimates, 608 changed between April and July 2026.
* **Blanks.** The result is blank on 1.11% of the rows, the estimate on 1.49% and the surprise on 1.56%. A blank result belongs nine times in ten to a company that split its shares later, so do not use the blank as a signal.
* **Later splits are used for one thing only:** to tell in which share an old number is counted. Built again with nothing later than 21 December 2018, 24 June 2022 or 14 November 2025, the surprise differs on 0.27%, 0.13% and 0.001% of the rows.
* **A surprise of exactly 0 is real.** The estimate was met to the cent on 6.1% of the rows.

## Use Cases

* **Company profile:** how often, and by how much, a company missed or beat the estimate.
* **After a report:** put the result, the estimate and the day they were public beside prices, news or filings of the same company.

***
