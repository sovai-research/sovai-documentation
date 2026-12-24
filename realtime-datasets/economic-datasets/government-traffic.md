---
description: >-
  This dataset provides insights into web traffic patterns for various U.S.
  government agencies and domains.
icon: traffic-light-slow
---

# Government Traffic

<!-- BEGIN GENERATED: FACTS -->

| Dataset | History | Rows | Tickers | Rows with a SEID |
|---|---|--:|--:|--:|
| [`government/traffic/agencies`](../schema/government-traffic-agencies.md) | 2017-04-25 to 2026-12-20 | 3,518 | - | - |
| [`government/traffic/domains`](../schema/government-traffic-domains.md) | 2017-04-25 to 2026-12-20 | 3,518 | - | - |

**Publication lag.** 3 days (one export).

**Point-in-time.** Partly. Each value averages only the last 7 days, but sites that stop reporting lose their whole history.

**Frequency.** Daily rows. The refresh is started by hand, not on a schedule.

Counted in the served files on 2026-12-23. Since 2026-12-23 there is no automatic refresh: the data is refreshed by hand, so check the last date before you rely on it.

<!-- END GENERATED: FACTS -->

## Description

Visits to US government websites, by website and by agency. Every value is a **7-day average**, not the visits of that day, and the website table holds **surviving sites only**: a site that stops reporting loses its whole history. Studies of past traffic see only the survivors.

Use it to follow demand for public services such as tax filing, benefits, weather or travel.

## Data Access

```python
import sovai as sov

# Agency-level traffic data
df_agencies = sov.data("government/traffic/agencies")

# Domain-level traffic data
df_domains = sov.data("government/traffic/domains")
```

<figure><img src="../../.gitbook/assets/government_traffic_1 (2).png" alt=""><figcaption></figcaption></figure>

Pictures are from 2024 and show the layout, not today's values.

## Columns

<!-- BEGIN GENERATED: COLUMNS -->

Every column with its type, unit and meaning, what the date means, and when a row is known:

* [`government/traffic/agencies`](../schema/government-traffic-agencies.md): Government website traffic, by agency (76 columns)
* [`government/traffic/domains`](../schema/government-traffic-domains.md): Government website traffic, by website (2879 columns)

<!-- END GENERATED: COLUMNS -->

### Dataset Contents

1. **Agency Traffic (df\_agencies)**
   * Provides traffic data aggregated at the agency level.
   * Allows for high-level analysis of government agency website usage.
2. **Domain Traffic (df\_domains)**
   * Offers more granular data on traffic to specific government domains.
   * Enables analysis of individual website performance within agencies.

### Analysis Capabilities

* Time series analysis of traffic patterns
* Correlation analysis between different domains or agencies
* Calculation of statistical measures like coefficient of variation
* Filtering for specific types of domains (e.g., embassies)

### Example Analyses

1.  Plotting agency-level traffic:

    ```python
    df_agencies.plot()
    ```
2.  Analyzing embassy website traffic:

    ```python
    df_embassy = df_domains.loc[:, df_domains.columns.str.contains('embassy', case=False)]
    df_embassy.plot()
    ```
3.  Correlation analysis:

    ```python
    df_embassy.corr()
    ```
4.  Advanced statistics (e.g., coefficient of variation):

    ```python
    cv = df_embassy.std().div(df_embassy.mean()).sort_values()
    ```

This dataset is valuable for understanding government web presence, analyzing public engagement with government resources, and identifying trends in how citizens interact with government websites.
