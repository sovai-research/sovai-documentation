---
description: >-
  Daily ticket sales of films from 1997 to March 2026, with their distributor
  and the listed company that owned it on that day.
icon: camera-movie
---

# Box Office Stats

<!-- BEGIN GENERATED: FACTS -->

{% hint style="warning" %}
**Ends on 3 March 2026.** Our collection of the chart stopped on that day. Use this dataset as history only.
{% endhint %}

| Dataset | History | Rows | Tickers | Rows with a SEID |
|---|---|--:|--:|--:|
| [`movies/boxoffice`](../schema/movies-boxoffice.md) | 1997-07-01 to 2026-03-03 | 297,895 | 44 | 92.5% |

**Publication lag.** Not measured. Our collection of the chart stopped on 3 March 2026, before the run history begins.

**Point-in-time.** Partly. Figures are stored as first collected and cover the full day, so they were known the next day at the earliest, and the publication day is not stored. (Read from the pipeline code, not tested.)

**Frequency.** Daily rows. Not currently updated: our collection of the chart ended on 2026-03-03.

Counted in the served files on 2026-12-24. Since 2026-12-23 there is no automatic refresh: the data is refreshed by hand, so check the last date before you rely on it.

<!-- END GENERATED: FACTS -->

`Tutorials` are the best documentation — [<mark style="color:blue;">`Box Office Movie Analysis Tutorial`</mark>](https://colab.research.google.com/github/sovai-research/sovai-public/blob/main/notebooks/datasets/Movies%20Box%20Office.ipynb)

## Description

The daily box office chart, one row per film and day: ticket sales, number of theatres and days since release.

Each film is linked to its distributor, and the distributor to the listed company that owned it on that day. A studio that was sold therefore changes its ticker: Warner Bros. is under `TWX` in 2015 and under `WBD` in 2023. Films of private distributors are under `Private`. Where the owner is not known, `ticker` is empty and the film is still there.

## Data Access

#### Retrieving Data

```python
import sovai as sov 
df_movies = sov.data("movies/boxoffice")
```

#### Adding up ticket sales

Previews stand in the table twice, once on their own evening and once in the film's first day. Leave the rows with `days_in_release` = 0 out:

```python
days = df_movies[df_movies["days_in_release"] > 0]
days.groupby(["title", "release_date"])["gross"].sum().nlargest(5)     # by film
days.groupby("ticker")["gross"].sum().nlargest(5)                      # by owner on the day
```

The chart cuts long titles, so the five films of a series can all be called `Pirates of the Caribbean:…`. That is why the first line needs `release_date`.

<figure><img src="../../.gitbook/assets/box_office_stats_1 (2).png" alt=""><figcaption></figcaption></figure>

Pictures are from 2024 and show the layout, not today's values.

## Columns

<!-- BEGIN GENERATED: COLUMNS -->

Every column with its type, unit and meaning, what the date means, and when a row is known:

* [`movies/boxoffice`](../schema/movies-boxoffice.md): Box office, daily by film (16 columns)

<!-- END GENERATED: COLUMNS -->

Missing numbers are stored as 0, not as a blank.
