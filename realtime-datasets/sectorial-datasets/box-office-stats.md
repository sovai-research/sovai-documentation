---
description: >-
  This dataset contains information about movie producers, their movies, and the
  corresponding box office performance.
icon: camera-movie
---

# Box Office Stats

<!-- BEGIN GENERATED: FACTS -->

| Dataset | History | Rows | Tickers | Rows with a SEID |
|---|---|--:|--:|--:|
| [`movies/boxoffice`](../schema/movies-boxoffice.md) | 1997-07-01 to 2026-03-03 | 238,362 | 40 | 99.3% |

**Publication lag.** Not measured. The source stopped on 3 March 2026, before the run history begins.

**Point-in-time.** Partly. Figures are stored as first collected and cover the full day, so they were known the next day at the earliest, and the publication day is not stored. (Read from the pipeline code, not tested.)

**Frequency.** Daily rows. Not currently updated: the source has published nothing since 2026-03-03.

Counted in the served files on 2026-12-23. Since 2026-12-23 there is no automatic refresh: the data is refreshed by hand, so check the last date before you rely on it.

<!-- END GENERATED: FACTS -->

{% hint style="warning" %}
This dataset is not currently updated: the data ends on 2026-03-03 because the source stopped publishing.
{% endhint %}

`Tutorials` are the best documentation — [<mark style="color:blue;">`Box Office Movie Analysis Tutorial`</mark>](https://colab.research.google.com/github/sovai-research/sovai-public/blob/main/notebooks/datasets/Movies%20Box%20Office.ipynb)

## Description

This dataset provides detailed box office performance data for movies, including daily revenue, theater counts, and distributor information.

It links movies to their producer companies via ticker symbols, enabling analysis of box office success across different production studios and distributors over time.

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

### Dataset Structure

The dataset is organized as a table with 228,484 rows and 15 columns. Each row represents a specific movie's box office performance on a particular date.

### Data Types

The dataset contains the following data types:

* String: ticker, title, distributor, parent\_company, distributor\_address, distributor\_website
* Date: date, release\_date
* Integer: gross, theaters, total\_gross, days\_in\_release
* Float: percent\_yd, percent\_lw, per\_theater

### Missing Values

If a movie does not have any data for a particular column on a specific date, the corresponding cell may contain missing values.

### Example Rows

Here are a few example rows from the dataset:

| ticker | date       | title             | distributor   | gross  | percent\_yd | percent\_lw | theaters | per\_theater | total\_gross | days\_in\_release | parent\_company                       | distributor\_address                              | distributor\_website        | release\_date |
| ------ | ---------- | ----------------- | ------------- | ------ | ----------- | ----------- | -------- | ------------ | ------------ | ----------------- | ------------------------------------- | ------------------------------------------------- | --------------------------- | ------------- |
| 600579 | 2011-02-11 | Raymond Did It    | Plastic Age … | 2999   | 0.0         | 0.0         | 1.0      | 2999.0       | 2999         | 1                 | KraussMaffei Group                    | 7295 Tellier St, Montreal, Quebec H1N 3S9, CA     | https://plastic-age.com/en/ | 2011-02-10    |
| 600579 | 2011-02-12 | Raymond Did It    | Plastic Age … | 193    | -0.94       | 0.0         | 1.0      | 193.0        | 3192         | 2                 | KraussMaffei Group                    | 7295 Tellier St, Montreal, Quebec H1N 3S9, CA     | https://plastic-age.com/en/ | 2011-02-10    |
| ZEEL   | 2022-03-18 | The Kashmir Files | Zee Studios   | 413000 | 0.0         | 0.0         | 230.0    | 1796.0       | 413000       | 1                 | Zee Entertainment Enterprises Limited | Laxmi Industrial Estate, Off New Link Road, An... | https://www.zee.com/        | 2022-03-17    |

This data dictionary provides an overview of the movie producer and movie dataset, including the column descriptions, data types, examples, and sample rows.
