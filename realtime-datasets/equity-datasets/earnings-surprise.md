---
description: >-
  History to June 2026: the last earnings report our source holds for each week,
  with the result, the estimate and the difference, in dollars per share.
icon: users-between-lines
---

# Earnings Surprise

{% hint style="danger" %}
**Half of the companies that failed or were bought are missing. Do not test a strategy on this set.** We looked at the last Friday of June in 2017 to 2022. Of the companies that failed within the next three years, 47% are in the data, against 68% of companies of the same size that are still there. Of those bought it is 52%, against 83%.
{% endhint %}

{% hint style="danger" %}
**This dataset ends on 5 June 2026, because the source feed has stopped.** It is a history, not a current feed.
{% endhint %}

{% hint style="warning" %}
**Know this about the numbers:**

* **A row shows the last report our source holds, not always the last public one.** In 1.8% of the weeks (41,230 rows of 2,216 companies) the filing of a later quarter was already public.
* **A week without a row does not mean that the company had not reported.** It means that our source has no report from the 182 days before whose day a filing proves.
* **Results are the feed's adjusted figures, not the filed ones,** and can differ much: 13.9% by a factor of two or more, 9.6% even in sign.
* **A blank is no signal.** 78% of the rows with a blank result belong to companies that split their shares later, against 16% of all rows. Blanks are also more common at companies that ended: 3.7%
  of their rows, against 1.1% at the others. Whoever sorts on blanks looks into the future.
* **Some misses are false.** About 3% of the results are worked out from the financial statements instead of taken from the company's earnings release. They include one-off items
  that the estimate leaves out, so they miss the estimate more often: 54% of the time, against 32% for the other results.
* **Cap extreme surprises.** In 832 reports (0.5%) the surprise is larger than the share price. Some are real crashes, others stand in an older share (`ACON`, May 2025).
* **The source tells some losses as gains.** We leave those numbers blank. About 100 single estimates may still have the wrong sign.
* **A wrong share is possible.** About 2% of the numbers with a split between the report and our copy may still be in the wrong share (our estimate).
{% endhint %}

{% hint style="info" %}
2,269,781 rows of 6,474 tickers, Fridays from 9 January 2015 to 5 June 2026. The table is not part of the [Dataset Catalog](../dataset-catalog.md).
{% endhint %}

`Tutorials` are the best documentation — [<mark style="color:blue;">`Earnings Surprise Tutorial`</mark>](https://colab.research.google.com/github/sovai-research/sovai-public/blob/main/notebooks/datasets/Earnings%20Surprise.ipynb)

## Description

One row per company and week, dated on the Friday: the last earnings report that our source holds and that a filing shows was out by then, with the result, the estimate and the difference between them.

* **When a report enters.** The feed gives no hour, so a report enters on the next trading day. A row holds a report only if it was public before that week's last trading day, so `date_pub`, the day of that filing, is always before `date`.
* **How long it stays.** A report counts for at most 182 days.
* **Which reports count.** Those for which a filing at the SEC shows within 100 days after the quarter that results were out: Form 8-K item 2.02, Form 10-Q or Form 10-K. 5,505 reports of 1,183 companies have no such filing and are left out.
* **Foreign companies are largely missing.** Most of them report on Form 6-K, which does not count here: 4,139 of the reports left out are of 425 foreign companies. Argenx (`ARGX`) and Centogene (`CNTG`) are not in the table at all. Nor is the US company Forbes Energy (`FLSS`).
* **Ten companies listed in the US are missing,** because we have no SEC figures for them: Ternium (`TX`), Tenaris (`TS`), Preferred Bank (`PFBC`), First Bank (`FRBA`), TowneBank (`TOWN`), BBVA Argentina (`BBAR`), Santander Mexico (`BSMX`), OFS Credit (`OCCI`), Harmony Gold (`HMY`) and IsoEnergy (`ISOU`).
* **Six companies start only with their new share.** After a bankruptcy or a merger there are no rows for the years before: Denbury (`DEN`, from February 2021), Parker Drilling (`PKDC`, from August 2019), Penn Virginia (`ROCC`), Midstates Petroleum (`AMPY`), Swift Energy (`SBOW`) and Mast Therapeutics (`SVRA`), the last four from 2017.

## Data Access

```python
import sovai as sov
df_earn_surp = sov.data("earnings/surprise", tickers=["AAPL", "MSFT"])
```

* **Use package 0.3.0 or later.** `seids=` works there, and a list of tickers finds every company: all 4,285 of the newest week (checked on 24 December 2026).
* **`seids=` misses 18 of these companies.** Ask for them by ticker: `AKTS`, `ARX`, `ATHR`, `BULL`, `CAI`, `CAST`, `CV`, `HMH`, `JCAP`, `KG`, `LGN`, `MAIR`, `MWH`, `NP`, `PS`, `RNA`, `SMA` and `VG`. The table has their ID, but the company list does not yet link the ID to the ticker.
* **With package 0.2.88** a call with a SEID returns nothing, and a list leaves out 364 of these companies without a word, mostly young or renamed ones such as `VMRK`. Update with `pip install -U sovai`.
* **Without tickers and without dates** you get the newest week only, 5 June 2026.

## Data Dictionary

| Column | Type | Meaning |
|---|---|---|
| `ticker` | text | The company's ticker today. |
| `date` | datetime | Friday that ends the week. |
| `surprise_probability` | float64 | Blank in every row. The score is no longer calculated, because a model taught on this feed learns from the companies that survived. |
| `eps_surprise` | float64 | Result less estimate, in dollars per share of that Friday. |
| `actual_earning_result` | float64 | Earnings per share in that report, in dollars per share of that Friday. |
| `estimated_earning` | float64 | The vendor's estimate for that report, in dollars per share of that Friday. See below. |
| `date_pub` | text | First day on which a filing shows that results were out. Always before `date`. |
| `seid` | text | Permanent ID of the company that holds the ticker today, the same on all rows of a ticker. See [Company IDs](../../get-started/seid.md). |

## Before you use it

* **Results worked out from the statements** often lie below the adjusted estimate. At companies without a later split you can tell them by more than two digits after the point.
* **Lost minus signs.** The data source lost the minus sign at some loss-making companies, most of which ended in 2023. We do not turn signs back, because the sign of an estimate cannot be
  proven. 467 reports of 117 companies are blank for this (0.26% of rows).
  * At 22 companies every number that the feed gives under the symbol concerned is blank, also the few that may be right: `ACGN`, `AMRSQ`, `APGN`, `CFMS`, `DBTX`, `DMKPQ`, `DNTH`, `DRTTF`,
    `ELUT`, `LMNL`, `LOV1`, `LOVLY`, `OIGBQ`, `PRDS`, `PRTK`, `RADI`, `RETA`, `RTL`, `SCNI`, `STRYQ`, `SUPA`, `SURF`. Eight of them also have
    reports from an earlier or later symbol, and those are not blank: `ACGN`, `DMKPQ`, `DNTH`, `ELUT`, `OIGBQ`, `RTL`, `SCNI`, `SUPA`.
  * At `CDP`, `KDNY` and `YELLQ` only the losses shown as gains are blank.
  * In reports from 27 February to 28 April 2023 the estimate alone is blank in 77 reports, so surprises of loss-making companies are thinner there. A few of these estimates may have been right.
  * In 102 other reports (0.06% of rows) a loss stands against an estimated gain of about the same size. Some of these estimates have surely lost their minus sign, others are real. We cannot tell
    them apart and left them in.
* **HeadHunter.** Ten of the eleven estimates of HeadHunter (`HHR`) are blank, because the feed gives them in rubles and the results in dollars.
* **The first weeks are thin.** The feed begins in January 2015, so a company enters with its first report. There are 27 companies on 9 January 2015 and about 3,200 from the summer on.
* **Rounded before a split.** A result from before a later share split is turned back from a figure that was rounded to the cent after the split, so it can be a little off: NVIDIA in May 2024 stands at 6.10, the release said $6.12.
* **The estimate is the vendor's figure in the first copy we kept,** not the estimate of that day.
* **Blanks.** Numbers are in dollars per share of that Friday. Where we cannot tell the share or the company, the number is blank: 1.7% of the results, 2.2% of the estimates and 2.3% of the surprises. The same holds where the source lost a minus sign.
* **Later filings are used for one thing,** to tell in which share a number is counted. Builds that ended on six earlier days, from September 2016 to November 2024, give another result in 0.2% to 0.6% of the rows, and in 1.5% for the earliest day. It is always a blank or a split factor, except `VAL` in October 2015.
* **Three companies with blanks by mistake.** The source has a result, the table does not: `MIC2` (November 2021 to April 2022), `UTSI` (June to November 2015) and `MAIR` (from May 2026), 52 rows.
* **Repeated reports.** Where a report only repeats the numbers of the one before and the filing says otherwise, it is blank (63 reports).
* **Late, never early.** 1.8% of the reports carry a day more than a week after the first filing with results.
* **Foreign companies.** About ten are counted per ordinary share, not per traded certificate, among them `API`, `LEGN`, `GPCR` and `RDHL`.
* **Brookfield.** Ten Brookfield (`BN`) reports from March 2023 to August 2025 are blank, nine of them because we cannot tell in which share the feed gives them.
* **Two symbols, one report.** Where the feed keeps a report under an old and a new symbol, we show the copy with the release's number. Where the signs of the two contradict each other, the number is blank (54 reports).

## Use Cases

* **Company profile:** how often, and by how much, a company missed or beat the estimate.
* **After a report:** put the result, the estimate and the day they were public beside prices, news or filings of the same company.

***
