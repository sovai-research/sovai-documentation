---
description: >-
  Which company a contract, visa, patent, trial, complaint or lobbying filing belongs to,
  what happens on the day of a takeover, and what an empty owner means.
icon: building-circle-arrow-right
---

# Who owns a row

A contract, a visa application or a patent names a business, not a stock. SovAI adds the listed company behind it, in
`ticker`. A business often keeps its name when it is sold, so one name can belong to several companies over the years.
The rows follow the owner **on the day of the row**, not the owner of today.

Hu-Friedy, a maker of dental instruments, is an example:

| Date of the row | `ticker` | Owner |
|---|---|---|
| up to 2019-09-30 | `PRIVATE` | no listed owner |
| 2019-10-01 to 2021-06-01 | `CMD` | Cantel Medical |
| 2021-06-02 to 2024-05-30 | `STE` | STERIS |
| from 2024-05-31 | `PRIVATE` | no listed owner |

## Who counts as the owner

* **The nearest listed company that controls the business** and includes it in its own accounts. International Motors, once
  part of Navistar, has belonged to TRATON since 1 July 2021, not to Volkswagen, which stands above TRATON.
* **A listing abroad counts.** The owner can be a company in Frankfurt, London or Tokyo.
* **A fund is not an owner.** When a fund of KKR, Blackstone, Carlyle or Apollo holds the business, there is no listed owner,
  although the investment house is listed itself. A listed holding that includes the business in its accounts, such as
  Berkshire Hathaway, is an owner.
* **Only while it is listed.** Before the first and after the last trading day of a company, it is not a listed owner.

`ticker` is the listed owner. `seid` is the owner's too, or that of the business itself when it has its own
[SEID](seid.md). For the listed company use `ticker`, for exactly one organisation use `seid`.

## The day of a takeover

The day on which the deal was completed belongs to the **buyer**. The last row of the seller is from the day before. For
a spin-off it is the day the shares were handed out, for a new listing the first trading day. Where only the last trading day of
the bought company is known, the buyer starts one day later. The day of a deal is compared with the date of the row:

| Dataset | Date that decides |
|---|---|
| [Government contracts](../realtime-datasets/schema/spending-contracts.md) | the day the agency signed the action |
| [Work visas](../realtime-datasets/schema/visas-h1b.md) | the day the application was received |
| [Patent applications](../realtime-datasets/schema/patents-applications.md) and [grants](../realtime-datasets/schema/patents-grants.md) | the day of publication or grant, not the day of the invention |
| [Clinical trials](../realtime-datasets/schema/clinical-trials.md) | the day the trial was submitted to the registry |
| [Consumer complaints](../realtime-datasets/schema/complaints-public.md) | the day the complaint was received |
| [Lobbying](../realtime-datasets/schema/lobbying.md) | the day the filing was posted |

## How far this goes

The owner follows the date for **165 businesses** that changed hands, each with a source for every date. For all other names
`ticker` is the company the name belongs to today, also in years when another company owned it. A company that was
bought can still be the owner of rows after its last trading day. An independent AI reviewer drew 40 of the periods at random and
found no wrong owner (95% interval: 0% to 8.8% wrong), one date that was three days off and one that could not be confirmed.

## What an empty owner means

When no listed company is the owner, `ticker` is `PRIVATE`. `seid` is then the ID of the business itself, or empty when it
has none. Complaints without a listed owner are in `complaints/private`, which has no `ticker`. The datasets do not say
why there is no owner. For the 165 businesses the owner list does, in the column `reason`:

| `reason` | What it means |
|---|---|
| `no listed owner` | A private company, a fund or a state owned the business, or its owner was not listed then. |
| `owner not in our master` | A listed company owned it, but SovAI's company list has no usable record of that company. `company` gives its name. |
| `changed in this month, day unknown` | The sources give only the month of the deal. The days in between have no owner. |
| `not checked before this day` | Earlier than the first day for which a source shows an owner. |
| `not confirmed` | A later time for which no source was found. |

Only the first one says that there was no listed owner. The other four mean **not known**. An unknown owner stays empty: it is never
filled with the owner of today, because that would bring later knowledge into the past.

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

One row is one period. `valid_from` and `valid_to` both belong to it, and an empty one means open. `source_from` and `source_to` say
where the dates come from. `datasets` is filled for five names that two companies share: those periods hold for the datasets named
there, and in the other datasets the rows stay as they were.
