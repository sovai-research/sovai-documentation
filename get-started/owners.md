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
* **Only while it is listed.** Before the first and after the last trading day of a company, it is not a listed owner. Its rows
  then go to the listed company that bought it, or to nobody.

## `ticker` and `seid`

`ticker` is the listed owner. `seid` is the owner's too, or that of the business itself when it has its own
[SEID](seid.md). For the listed company use `ticker`, for exactly one organisation use `seid`.

A row without a listed owner has the ticker `PRIVATE`, and you can still find it by `seid`. It holds the SEID of the business itself.
When the business was once listed, that is the SEID it had then. A spelling that no source knows can have a SEID of its own. In `complaints/private` the word is written
`private`. A few rows have no SEID at all: 4,205 of 71.2 million contract rows, 1,761 visa applications, 2,912 patent grants, 2,392 patent applications, 1,182 lobbying
reports and 58 trials.

## How the owner is found

The first of these that gives an answer decides:

1. **A reviewed list** of 247 names, checked one by one.
2. **Its own listing.** A business that was listed under this name on that day is its own owner.
3. **A dated source that names the owner,** mostly Exhibit 21, the list of subsidiaries in a company's annual report to the SEC.
4. **The chain of buyers.** When a listed company was bought, its business goes to the buyer, and from there to the buyer's buyer.
5. **Otherwise there is no listed owner in the row.** An owner that is not known is never filled with the owner of today, because
   that would bring later knowledge into the past.

**How long a proof lasts.** A list of subsidiaries proves the owner to the end of its year and two years more. A purchase that no later list confirms proves it for three
years. After that the owner counts as not known.

**When two names are one.** Only when they are the same apart from capitals, punctuation and the spelling of the same legal form (Inc and Incorporated). Another legal form or an
extra word, such as Holdings, Group or Technologies, needs a second fact.

## The day of a takeover

The new owner starts **on the day the deal was completed**, where a document gives that day. Otherwise it starts on the day after the last
trading day of the bought company, so the change can be up to three days off. For a spin-off it is the day the shares were handed out, for a
new listing the first trading day. That day is compared with the date of the row:

| Dataset | Date that decides |
|---|---|
| [Government contracts](../realtime-datasets/schema/spending-contracts.md) | the day the agency signed the action |
| [Work visas](../realtime-datasets/schema/visas-h1b.md) | the day the application was received |
| [Patent applications](../realtime-datasets/schema/patents-applications.md) and [grants](../realtime-datasets/schema/patents-grants.md) | the day of publication or grant, not the day of the invention |
| [Clinical trials](../realtime-datasets/schema/clinical-trials.md) | the day the trial was submitted to the registry |
| [Consumer complaints](../realtime-datasets/schema/complaints-public.md) | the day the complaint was received |
| [Lobbying](../realtime-datasets/schema/lobbying.md) | the day the filing was posted |

## How far this goes

The owner follows the date for **about 15,600 names**: every name in these six datasets that belongs to a company which was bought, delisted or
spun off, as far as SovAI's company list knows it. For all other names `ticker` is the company the name belongs to today. That includes a subsidiary that
was sold from one company to another and was never listed itself, unless it is on the reviewed list.

Share of rows with a listed owner:

| Dataset | Before | Now |
|---|---|---|
| Government contracts | 37.8% | 37.6% |
| Work visas | 37.8% | 37.3% |
| Patent applications | 58.2% | 58.3% |
| Patent grants | 59.0% | 59.1% |
| Clinical trials | 18.9% | 18.7% |

Lobbying and complaints have one table for listed companies and one for the others. There, rows move from one table to the other: 5.4% of the lobbying reports
of listed companies and 0.1% of their complaints lose the listed owner, and 1.4% of the complaints about the others get one.

Know these limits:

* **Some owners of today rest on an old proof.** Of the 1,498 periods that run to today, 216 have no proof from the last two years. 138 of them have rows, 104,198 in all.
* **New deals come with the next version of the list.** This one is of 24 December 2026.
* **Names are read by rule.** Two companies with nearly the same name can be taken for one. (To be filled in: the result of the last
  independent check.)

## What an empty owner means

The datasets do not say why there is no owner. The owner list does, in the column `reason`:

| `reason` | What it means | Names |
|---|---|---|
| `later owner not confirmed` | An earlier owner is known, but the last proof is too old, and no source names the next one. | 7,627 |
| `no source for this name` | Only a similar name is in the lists, and no second fact ties the two. | 4,515 |
| `buyer not in our master` | The buyer is known, but has no listed record in SovAI's company list. Often it is a private equity fund. | 2,828 |
| `no buyer known` | The company left the exchange, and no source names a buyer. For example after a bankruptcy. | 2,126 |
| `not checked before this day` | The days before the first proof, or before the owner was listed. | 1,180 |
| `no listed owner` | A source says that the owner was private, or the business stood alone. | 460 |
| `changed between two filings, day unknown` | One annual report lists the business, the next one does not, or lists it under somebody else. | 453 |
| `owner not in our master` | A listed company owned it, but SovAI's company list has no record of that company. | 107 |
| `two answers` | Two sources name different owners. | 22 |
| `changed in this month, day unknown` | The sources give only the month of the deal. | 17 |
| `not confirmed` | A later time for which no source was found. | 2 |

**Only `no listed owner` says that there was none.** All others mean that the owner is not known, or not in SovAI's list. A name can have several
of them, one per period.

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
where the dates come from, and `basis` which rule decided. `datasets` is filled when a period holds only for the datasets named there. On a
day that no period covers, which is rare, the rows stay with the company the name belongs to today.
