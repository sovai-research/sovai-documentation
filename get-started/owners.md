---
description: >-
  Which listed company a contract, visa, patent, trial, complaint or lobbying report belongs to,
  how far that follows takeovers, and what an empty owner means.
icon: building-circle-arrow-right
---

# Who owns a row

A contract, a visa application or a patent names a business, not a stock. SovAI adds the listed company behind it, in
`ticker`. A business often keeps its name when it is sold, so one name can belong to several companies over the years.
Where we know the dates, a row shows the owner **on the day of the row**, not the owner of today.

Hu-Friedy, a maker of dental instruments, is an example:

| Date of the row | `ticker` | Owner |
|---|---|---|
| up to 2019-09-30 | `PRIVATE` | no listed owner |
| 2019-10-01 to 2021-06-01 | `CMD` | Cantel Medical |
| 2021-06-02 to 2024-05-30 | `STE` | STERIS |
| from 2024-05-31 | `PRIVATE` | no listed owner |

## How far this goes

We do not know the dates for every business. SovAI keeps a list of names with their owners by date, and it is long for contracts and short for the
other datasets. Counted on 28 December 2026:

| Dataset | Names on the list | With a listed owner at some time | With two or more listed owners |
|---|--:|--:|--:|
| Government contracts | 14,590 | 8,693 | 1,666 |
| Patent applications and grants | 1,133 | 1,056 | 269 |
| Lobbying | 226 | 222 | 120 |
| Work visas, clinical trials, consumer complaints | 216 | 212 | 120 |

For every other name the company is the one that the name finds. For a subsidiary, the dates in SovAI's company list are used where it has them.
**So an old row can stand under a later owner, and a row of today under a former one.** In lobbying, Genentech stands under its own old ticker `DNA1` up to October 2026,
although Roche has owned all of it since 2009.

In contracts the column `owner_basis` tells you which rows rest on dates: `dated` stands on 10,908,637 of the 32,575,321 actions with a listed company, a third.
[What the other two values mean](../realtime-datasets/schema/spending-contracts.md). The other datasets have no such column.

## Who counts as the owner

* **The nearest listed company that controls the business** and includes it in its own accounts. International Motors, the former Navistar,
  belongs to TRATON (`8TRA.DE`) since 1 July 2021, not to Volkswagen, which stands above TRATON.
* **A listing abroad counts.** The owner can be a company in Frankfurt, London or Tokyo.
* **A private equity fund is not an owner.** When a fund holds the business, there is no listed owner, although the investment house can be listed itself.
  A listed holding that includes the business in its accounts, such as Berkshire Hathaway, is an owner.
* **Only while it is listed.** Before its first and after its last trading day a company is not a listed owner.

## `ticker` and `seid`

* **`ticker` is the listed owner.** Ask by `ticker` to get the whole group.
* **`seid` is that of the listed owner in most rows, and that of the business itself in the rest.** Hu-Friedy's contracts under `STE` carry the SEID of STERIS.
  Sikorsky's contracts under `LMT` carry Sikorsky's own.
* **A row without a listed owner has the ticker `PRIVATE`** (`private` in `complaints/private`). It carries the SEID of the business, where
  there is one, so you can still find it by [`seid`](seid.md).

For about 250,000 smaller organisations, a call for contracts by `seid` does not give the whole history yet.
[Which ones, and what to do](../realtime-datasets/equity-datasets/government-contracts.md#description).

## The day of a takeover

The new owner starts **on the day the deal was completed**, where a document gives that day. Otherwise it starts on the day after the last
trading day of the bought company. That day is compared with the date of the row:

| Dataset | Date that decides |
|---|---|
| [Government contracts](../realtime-datasets/schema/spending-contracts.md) | the day the agency signed the action; in [`spending/awards`](../realtime-datasets/schema/spending-awards.md) the day of the latest action |
| [Work visas](../realtime-datasets/schema/visas-h1b.md) | the day the department received the application |
| [Patent applications](../realtime-datasets/schema/patents-applications.md) and [grants](../realtime-datasets/schema/patents-grants.md) | the day of publication or grant, not the day of the invention |
| [Clinical trials](../realtime-datasets/schema/clinical-trials.md) | the day the trial was first submitted to the registry |
| [Consumer complaints](../realtime-datasets/schema/complaints-public.md) | the day the complaint was received |
| [Lobbying](../realtime-datasets/schema/lobbying.md) | the day the report was posted |

So an award that ran across a takeover stands under the later owner in `spending/awards`, while in `spending/transactions` each action stands under the owner of
its day.

The list is written with what we know today. It says who owned a business on a day, not what was public on that day.

## What an empty owner means

The datasets do not say why there is no owner. The owner list does, in the column `reason`:

| `reason` | What it means | Names |
|---|---|--:|
| `later owner not confirmed` | An earlier owner is known, but no source confirms who came after it. | 4,498 |
| `no source for this name` | Only a similar name is known, and nothing else ties the two. | 2,174 |
| `no listed owner` | A source says that the owner was not listed: a private owner, a fund or a state. | 1,705 |
| `not checked before this day` | The days before the first source that shows an owner. | 1,430 |
| `not confirmed` | A time that no source covers. | 1,356 |
| `buyer not in our master` | A buyer is known, but SovAI's company list has no listed company for it. Often it is a private equity fund. | 1,355 |
| `no buyer known` | The company left the exchange, and no source names a buyer. | 848 |
| `changed between two filings, day unknown` | One annual report lists the business, the next one does not, and no source gives the day. | 254 |
| `owner not in our master` | A listed company owned it, but SovAI's company list has no usable record of that company. | 169 |
| `changed in this month, day unknown` | The sources give only the month of the deal. | 51 |
| `two answers` | Two sources name different owners. | 9 |

**Only `no listed owner` says that there was none.** With all others, the owner is not known or not in SovAI's list. We leave it empty rather than fill in the owner
of today. One name can have several reasons, one for each period.

## Look the reason up

The owner list is one small file next to the company list. Your SovAI token opens it:

```python
import polars as pl
import pyarrow.parquet as pq
import sovai as sov
from sovai.tools.authentication import authentication

sov.token_auth(token="your_token_here")
files = authentication.get_s3_filesystem_json("r2", verbose=False)
owners = pl.from_arrow(pq.read_table("sovai-master-na/security_master/latest/owner_eras.parquet", filesystem=files))

owners.filter(pl.col("name").str.contains("(?i)hu-friedy")).select("company", "ticker", "valid_from", "valid_to", "reason")
```

One row is one period. `valid_from` and `valid_to` both belong to it, and an empty one means open. `datasets` is filled when a period holds only for
the datasets named there. On a day that no period covers, the row keeps the company that its name finds.
