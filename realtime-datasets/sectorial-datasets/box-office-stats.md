---
description: >-
  Daily ticket sales of films from 1997 to March 2026, with their distributor.
  Whole studios are missing.
icon: camera-movie
---

# Box Office Stats

<!-- BEGIN GENERATED: FACTS -->

{% hint style="danger" %}
**Do not use this dataset for totals, or by company, until the repaired file is out.** Whole studios are missing, because films of a distributor that is not on our list were left out. The largest is Walt Disney itself: for 2019 `DIS` holds US$0.48 billion and lacks another US$3.94 billion, with Avengers: Endgame, Frozen II and Toy Story 4. In all, US$56.6 billion of ticket sales are missing next to the US$189.2 billion served (`gross` added up as served, previews twice), and only 60% of the chart of 2019 is there. The 28,600 Paramount rows (`PARA`) carry the `seid` of another company, the one that holds this symbol today, and so do the rows of about a dozen smaller symbols that were used again. The repair has started.
{% endhint %}

{% hint style="warning" %}
**Ends on 3 March 2026.** Our collection of the chart stopped on that day. Use this dataset as history only.
{% endhint %}

| Dataset | History | Rows | Tickers | Rows with a SEID |
|---|---|--:|--:|--:|
| [`movies/boxoffice`](../schema/movies-boxoffice.md) | 1997-07-01 to 2026-03-03 | 238,362 | 40 | 99.3% |

**Publication lag.** Not measured. Our collection of the chart stopped on 3 March 2026, before the run history begins.

**Point-in-time.** Partly. Figures are stored as first collected and cover the full day, so they were known the next day at the earliest, and the publication day is not stored. (Read from the pipeline code, not tested.)

**Frequency.** Daily rows. Not currently updated: our collection of the chart ended on 2026-03-03.

Counted in the served files on 2026-12-23. Since 2026-12-23 there is no automatic refresh: the data is refreshed by hand, so check the last date before you rely on it.

<!-- END GENERATED: FACTS -->

`Tutorials` are the best documentation — [<mark style="color:blue;">`Box Office Movie Analysis Tutorial`</mark>](https://colab.research.google.com/github/sovai-research/sovai-public/blob/main/notebooks/datasets/Movies%20Box%20Office.ipynb)

## Description

The daily box office chart, one row per film and day: ticket sales, number of theatres and days since release.

Each film is linked to its distributor, and the distributor to a parent company and its ticker. Films whose distributor is not on our list are left out, and some links are wrong (see the red box above).

## Data Access

#### Retrieving Data

```python
import sovai as sov 
df_movies = sov.data("movies/boxoffice")
```

<figure><img src="../../.gitbook/assets/box_office_stats_1 (2).png" alt=""><figcaption></figcaption></figure>

Pictures are from 2024 and show the layout, not today's values.

## Columns

<!-- BEGIN GENERATED: COLUMNS -->

Every column with its type, unit and meaning, what the date means, and when a row is known:

* [`movies/boxoffice`](../schema/movies-boxoffice.md): Box office, daily by film (16 columns)

<!-- END GENERATED: COLUMNS -->

Missing numbers are stored as 0, not as a blank.
