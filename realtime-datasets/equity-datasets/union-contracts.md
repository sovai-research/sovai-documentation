---
description: >-
  Which US employers have a union contract that ends soon, and how many workers
  it covers.
icon: handshake
---

# Union Contracts

<!-- BEGIN GENERATED: FACTS -->

| Dataset | History | Rows | Tickers | Rows with a SEID |
|---|---|--:|--:|--:|
| [`union/contracts`](../schema/union-contracts.md) | 2017-10-02 to 2026-11-30 | 156,480 | 1,449 | 32.3% |

**Publication lag.** 26 days after the newest notice was recorded (one export). The agency publishes once a month.

**Point-in-time.** Partly. The date is the day the agency recorded the notice, not the day it was public. `posted_date` is that day; it is empty before August 2021. (From the upload dates of the agency's files.)

**Frequency.** Monthly files. Refreshed by hand for now.

Counted in the served files on 2026-12-26. Since 2026-12-23 there is no automatic refresh: the data is refreshed by hand, so check the last date before you rely on it.

<!-- END GENERATED: FACTS -->

## Description

Before a US labour contract ends or is reopened, a notice goes to the Federal Mediation and Conciliation Service. The agency publishes the notices once a month. This dataset links each employer to the listed company that owned it on that day, so that you can see which companies have labour talks ahead, with which union and for how many workers.

It is a record, not a trading signal. In our tests a notice did not predict returns, volatility or cash flow. Operating margins are about 1 point lower after a company's first notice, but most of that fall had begun before it.

## Data Access

#### Filtered Dataset

```python
import sovai as sov
df_union = sov.data("union/contracts", tickers=["UPS", "KR"], start_date="2023-01-01")
```

#### Contracts that end in the next months

```python
import pandas as pd
import sovai as sov
df_union = sov.data("union/contracts", tickers=["UPS", "KR", "ACI"], start_date="2025-01-01").reset_index()
end = pd.to_datetime(df_union["expiration_date"])
df_union[end > pd.Timestamp.today()].sort_values("expiration_date")[["ticker", "union_name", "location_state", "expiration_date", "workers"]]
```

#### All Data

```python
import sovai as sov
df_union = sov.data("union/contracts", full_history=True)
```

## Columns

<!-- BEGIN GENERATED: COLUMNS -->

Every column with its type, unit and meaning, what the date means, and when a row is known:

* [`union/contracts`](../schema/union-contracts.md): US union contract notices (22 columns)

<!-- END GENERATED: COLUMNS -->

## Use Cases

* **Labour calendar:** contracts that end soon, by company, state and union.
* **Event studies:** use `posted_date`, the day the public could know, not `date`.
* **Exposure:** which companies have many union contracts, and where.

***
