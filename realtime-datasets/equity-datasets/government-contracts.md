---
description: >-
  The government spending data provides comprehensive information about
  government contracts, transactions, product specifications, entity details,
  locations, competition, and compensation.
icon: file-signature
---

# Government Contracts

<!-- BEGIN GENERATED: FACTS -->

| Dataset | History | Rows | Tickers | Rows with a SEID |
|---|---|--:|--:|--:|
| [`spending/awards`](../schema/spending-awards.md) | 2007-10-01 to 2026-12-21 | 73,821,562 | 6,167 | 95.9% |
| [`spending/transactions`](../schema/spending-transactions.md) | 2007-10-01 to 2026-12-21 | 95,450,399 | 6,253 | 95.2% |
| [`spending/contracts`](../schema/spending-contracts.md) | 2007-10-01 to 2026-12-21 | 81,539,534 | 6,241 | 95.6% |
| [`spending/product`](../schema/spending-product.md) | 2007-10-01 to 2026-12-21 | 81,539,534 | 6,241 | 95.6% |
| [`spending/entities`](../schema/spending-entities.md) | no date | 2,795,413 | 6,239 | 89.5% |
| [`spending/location`](../schema/spending-location.md) | 2007-10-01 to 2026-12-21 | 81,539,534 | 6,241 | 95.6% |
| [`spending/competition`](../schema/spending-competition.md) | 2007-10-01 to 2026-12-21 | 81,539,534 | 6,241 | 95.6% |
| [`spending/compensation`](../schema/spending-compensation.md) | 2007-10-01 to 2026-12-21 | 81,539,534 | 6,241 | 95.6% |

**Publication lag.** About 70% of the contract actions are the Defense Department's, and they come 90 days late. When a month ends, about 28% of its actions are public, one month later 30%, two months later 32%, three months later 98%. For the other agencies alone it is 91% when the month ends. Derived from each record's first-report day and the 90-day Defense rule. The newest action was 7 days old at the last export with new data, on 28 December 2026, and 22 days at the one before, on 26 November.

**Point-in-time.** Partly. Rows are dated on the day the contract was signed, not the day it became public, and that day is not stored.

**Frequency.** Built to refresh once a month, on the 21st. The source itself publishes about once a month.

Counted in the served files on 2026-12-28. Since 2026-12-23 there is no automatic refresh: the data is refreshed by hand, so check the last date before you rely on it.

<!-- END GENERATED: FACTS -->

`Tutorials` are the best documentation — [<mark style="color:blue;">`Government Contracts Tutorial`</mark>](https://colab.research.google.com/github/sovai-research/sovai-public/blob/main/notebooks/datasets/Government%20Spending.ipynb)

<table data-column-title-hidden data-view="cards"><thead><tr><th>Category</th><th>Details</th></tr></thead><tbody><tr><td><strong>Input Datasets</strong></td><td>Governmental Filings</td></tr><tr><td><strong>Models Used</strong></td><td>Parsing, Regex, Entity Recognition</td></tr><tr><td><strong>Model Outputs</strong></td><td>Standardized Contracts</td></tr></tbody></table>

## Description

{% hint style="warning" %}
**`seids=` is complete for every company that is or was listed, and for the 7,000 other organisations where the most dollars were missing. For the rest it is not yet.** For about 250,000 other organisations (private firms, universities, hospitals, local governments) `seids=` still gives the history from before 28 December 2026. Together 5.2 million actions and $252 billion are missing there. Calls by ticker and by date are complete for everybody.

To get such an organisation now, load the days and filter:

```python
df = sov.data("spending/transactions", start_date="2025-03-03", end_date="2025-03-07").reset_index()
df = df[df["seid"] == "SEID_0ZZ8EH1593NFGG"]
```

For example Midwestern University: 435 actions by `seids=`, 914 in the full data.
{% endhint %}

{% hint style="info" %}
**By `seid` you get the legal entity, by `ticker` the whole group.** Since the history was built again, a subsidiary has a SEID of its own and the ticker of its listed parent. Northrop Grumman had 114,059 actions under both. Now it has 89,035 by its SEID, those of the parent itself, and 259,018 by ticker (`NOC`).

To get the whole group from a SEID, ask by its ticker:

```python
df = sov.data("spending/transactions", tickers=list(sov.entities("SEID_E1E4V18HKFT5GX")["ticker"]))
```
{% endhint %}

Every contract action and every order under a contract that [USAspending](https://www.usaspending.gov/) publishes, from 1 October 2007 on, linked to the company that received it. A US fiscal year runs from October to September: fiscal year 2008 began on 1 October 2007. Grants and loans are not included.

### Which table to use

* **`spending/transactions` for amounts.** It is the only table with every action. Use it for sums per company, per month or per year.
* **`spending/awards`** has one row per contract, in its latest state.
* **`spending/entities`** is a list of companies and the recipients linked to them, without dates.
* **The other five** have one row per contract and fiscal year, in its latest state of that year. They tell you which agency bought what, where and how.

### Before you add up amounts

* **Keep the negative amounts.** They are money taken back. Fiscal year 2025 has 268,935 such rows, together minus $53.3 billion.
* **Amounts are obligations on the day of the action.** That is money committed, not money paid.
* **`date` is the day of the contract action,** not the day it was published. The publication day is not in the data.
* **The newest three months are too low.** The Defense Department publishes 90 days late, and it signs about 70% of all contract actions. When a month ends, about 28% of its actions are public; one month later about 30%, two months later 32%, three months later 98%, four months later 99%. In dollars it is 35%, 39%, 41%, 98% and 99%. Single months differ. Do not read the drop at the end as a fall in spending.
* **Past totals keep moving.** Agencies correct old actions for years.
* **The key of an action can change.** `contract_transaction_unique_key` comes from USAspending, which sometimes gives an action a new running number at the end of its key, or takes the action back. If you store keys, match them again after a history update. In the update of 28 December 2026, 29,978 of the 78.7 million old keys went: 24,772 of those actions have a new key at USAspending; the others were changed or taken out there.
* **`naics_code` in [`spending/product`](../schema/spending-product.md) is written without a decimal point now:** `453210`, before the rebuild `453210.0`. Change saved filters.
* **Typing errors that were taken back.** A few very large amounts are typing errors that the agency reversed days later. Both entries are in the data, so check single days above
  $5 billion. For example $344.7 billion on 26 September 2013 and the same amount with a minus on the 27th, or $116.1 billion for Fluor on 24 August 2009, taken back on the 27th. Months and
  years come out right.

### Names and owners

* **`ticker` and `seid` name the company of that day,** as far as it is known.
* **`owner_basis` says how sure the owner of that day is.** `dated`: a record with dates says that the listed company owned the business on that day. `name`: the company that the name finds, whose earlier owners nobody has checked, so an old row can stand under a later owner. `parent`: neither of the two gave a company, so it is the listed parent that USAspending reports for the action. This is weaker than `dated`: nobody checked the owner, and USAspending sometimes fills that field in later. With `dated` the start of the ownership is certain; when nobody recorded its end, the row stays with that owner until today. For a backtest that must not look ahead, keep the rows with `dated`. The column is filled only for listed owners; the file of a private organisation may not have it yet.
* **A joint venture stands under one partner, with the whole amount.** It is the partner with the largest share, or the one that leads the contract when the shares are equal. If no source names it, it is the listed parent that USAspending reports; without one the row is `PRIVATE`.
* **`recipient_name` and `recipient_parent_name` are the names of today.** USAspending writes a new name or parent back to a recipient's first award. MicroPact, for example, stands as Tyler Federal in 2008, although Tyler Technologies bought it in 2019.
* **`PRIVATE` means that no listed company was found, or that nobody could confirm who owned the business on that day.** Some early rows may have belonged to one, but the business is known only under a later owner or name. We do not guess. Such a row can be without a `seid` as well, when the business has no SEID of its own; you find it by date and `recipient_name`.
* **Some contracts lost the right company, and some show a wrong one.** See [Not yet right](#not-yet-right).
* **A ticker without rows gives a misleading error.** Some tickers have no rows any more, for example `MUFG`. Packages 0.3.0 and 0.3.1 then stop with "has no tickers: its rows are not about companies". It only means that this ticker has no rows.
* **The reported name is not always the name of that day either.** An old contract carries the name that stood on the record at its last change. A business that was sold can go on reporting the seller's name for years and then stands under the seller: for example the former hearing-aid business of Siemens (today WS Audiology) under Siemens after January 2015.
* **A row of [`spending/awards`](../schema/spending-awards.md) is a whole contract, and its company is the owner on the day of its last action.** Money that an earlier owner earned stands under the later one there. For history by owner use [`spending/transactions`](../schema/spending-transactions.md).

### Not yet right

Counted by contract, with the company of its last action. Of $5,904 billion that had a listed company before, $5,033 billion keep it, $603 billion have another one now, and $268 billion have none. Contracts worth $480 billion had none before and have one now. Of the changes that we read, about nine in ten are better. What is still wrong:

* **About $9 billion of contracts had the right company before and now have none or another one** (estimate, $7 to $11 billion; $3 billion of it was read name by name).
* **About $6 billion of contracts show a company that is not right** (estimate; $3 billion read name by name). No single name is above $1 billion.
* **At least $9 billion more have no company, or a wrong one, although we know the right one.** The data before had it wrong or empty too. The largest: Johnson Controls Building Automation ($0.8 billion), Carelon Health Federal Services ($0.6 billion), GE Renewables ($0.4 billion).
* **Joint ventures and some foreign-owned firms have no listed company** (`PRIVATE`), for example United Launch Services ($30.4 billion), Austal USA ($14.5 billion) and the Patriot Team ($8.6 billion). They had none before either.

The ten largest names that were right before:

| Recipient | Right company, as before | Last action of the contracts | Contracts | $ million | What you see now |
|---|---|---|--:|--:|---|
| Leidos, Inc. (one contract, reported as Leidos Innovations) | `LMT` | 20 April 2016 | 1 | 349 | `PRIVATE` |
| Johnson Controls (the company before the merger with Tyco) | `0Y7S.L` | to 2 September 2016 | 5,538 | 339 | `PRIVATE` |
| L3 Technologies, Inc., older units | `LLL1`, from 29 June 2019 `LHX` | October 2007 to July 2023 | 703 | 316 | mostly `PRIVATE` |
| Vital Link, Inc. | none, a private firm | May 2017 to September 2026 | 174 | 233 | `ATCN` |
| BlueHalo, LLC | `AVAV` | from May 2025 | 34 | 114 | `PRIVATE` |
| Aerostar International, LLC | `RAVN` | October 2007 to October 2021 | 317 | 103 | `PRIVATE` |
| Nova Research, Inc. | `TDY` | from October 2011 | 47 | 89 | `PRIVATE` |
| Cerner Federal Solutions LLC | `CERN` | October 2019 to June 2021 | 5 | 87 | `PRIVATE` |
| Curtiss-Wright DS, Inc. | `CW` | October 2007 to July 2025 | 330 | 85 | `PRIVATE` |
| DT Global, contracts reported as Emerging Markets Group (Cardno) | `CDD.AX` | to November 2021 | 32 | 82 | `PRIVATE` |

**Until they are repaired,** take these contracts by name. The names are right, only the company is missing or wrong:

```python
df = sov.data("spending/awards", start_date="2016-04-19", end_date="2016-04-21").reset_index()
df = df[df["recipient_name"].str.contains("LEIDOS", na=False) & (df["ticker"] == "PRIVATE")]
```

### Every year against USAspending

Counted on 23 December 2026 over all contract actions, before they are split by company. A second, independent count on a sample found every month within 0.3% on actions and 0.7% on dollars, and six whole years within 0.02% and 0.24%. The small surplus is most likely corrections that the website has already taken out; we have not checked it row by row. The row of 2026 is provisional: the Defense Department publishes the last week of that year, 24 to 30 September, by 29 December.

| Fiscal year | Actions here | Actions at USAspending | $ billion here | $ billion at USAspending | Difference in $ |
|---|--:|--:|--:|--:|--:|
| 2008 | 4,505,731 | 4,505,619 | 541.90 | 541.71 | +0.04% |
| 2009 | 3,497,696 | 3,497,568 | 540.84 | 540.28 | +0.10% |
| 2010 | 3,543,907 | 3,543,502 | 561.22 | 560.27 | +0.17% |
| 2011 | 3,408,506 | 3,407,914 | 539.91 | 538.61 | +0.24% |
| 2012 | 3,129,635 | 3,129,000 | 520.84 | 520.26 | +0.11% |
| 2013 | 2,515,098 | 2,514,273 | 463.61 | 463.18 | +0.09% |
| 2014 | 2,528,560 | 2,526,933 | 446.31 | 445.66 | +0.15% |
| 2015 | 4,375,344 | 4,372,563 | 439.99 | 438.56 | +0.33% |
| 2016 | 4,821,998 | 4,817,966 | 475.38 | 472.86 | +0.53% |
| 2017 | 4,913,401 | 4,906,660 | 510.44 | 506.76 | +0.73% |
| 2018 | 5,619,747 | 5,616,573 | 556.04 | 554.12 | +0.35% |
| 2019 | 6,488,982 | 6,487,514 | 589.77 | 587.91 | +0.32% |
| 2020 | 6,306,723 | 6,305,402 | 671.43 | 669.89 | +0.23% |
| 2021 | 6,405,618 | 6,404,106 | 645.43 | 644.27 | +0.18% |
| 2022 | 6,668,148 | 6,667,193 | 694.72 | 694.17 | +0.08% |
| 2023 | 6,693,910 | 6,693,181 | 760.33 | 760.04 | +0.04% |
| 2024 | 6,692,927 | 6,692,265 | 755.94 | 755.71 | +0.03% |
| 2025 | 6,640,150 | 6,639,697 | 793.55 | 792.95 | +0.08% |
| 2026 (provisional) | 6,314,965 | 6,312,161 | 896.63 | 894.04 | +0.29% |
| 2027 (October to December) | 379,353 | 379,353 | 45.24 | 45.24 | 0.00% |

## Data Access

#### Contracts Data

Which agency bought, how the contract was put out to offers, how it is priced and what type it is. One row per contract and fiscal year.

```python
import sovai as sov
df_contracts = sov.data("spending/contracts", tickers=["MSFT","TSLA"])
```

<figure><img src="../../.gitbook/assets/government_contracts_1 (2).png" alt=""><figcaption></figcaption></figure>

Pictures are from 2024 and show the layout, not today's values.

#### Transactions Data:

Every contract action: the money it committed or took back, what it is for, and when the record was last changed.

```python
import sovai as sov
df_transactions = sov.data("spending/transactions", tickers=["MSFT","TSLA"])
```

#### Product Specifications

Data about the products or services associated with contracts, such as product or service code descriptions, NAICS codes and descriptions, country of origin, and sustainability information.

```python
import sovai as sov
df_product = sov.data("spending/product", tickers=["MSFT","TSLA"])
```

<figure><img src="../../.gitbook/assets/government_contracts_3 (2).png" alt=""><figcaption></figcaption></figure>

#### Entity Specification

Data about the entities involved in contracts, such as recipient unique identifiers, recipient names, parent company and how sure the match is.

```python
import sovai as sov
df_entities = sov.data("spending/entities", tickers=["MSFT","TSLA"])
```

#### Location Data

Data about the geographical locations associated with contracts, such as recipient country, address, city, county, state, and zip code, as well as the primary place of performance details.

```python
import sovai as sov
df_location = sov.data("spending/location", tickers=["MSFT","TSLA"])
```

#### Competition Data:

Data related to the competition aspect of contracts, such as the extent of competition, number of offers received, and solicitation procedures.

```python
import sovai as sov
df_competition = sov.data("spending/competition", tickers=["MSFT","TSLA"])
```

#### Compensation Data

Data about the compensation of highly compensated officers in recipient organization, where the recipient reports it; few do.

```python
import sovai as sov
df_compensation = sov.data("spending/compensation", tickers=["LMT"])
```

## Columns

<!-- BEGIN GENERATED: COLUMNS -->

Every column with its type, unit and meaning, what the date means, and when a row is known:

* [`spending/awards`](../schema/spending-awards.md): Government contract awards (25 columns)
* [`spending/transactions`](../schema/spending-transactions.md): Government contract actions (10 columns)
* [`spending/contracts`](../schema/spending-contracts.md): Government contract terms (14 columns)
* [`spending/product`](../schema/spending-product.md): Government contract products (13 columns)
* [`spending/entities`](../schema/spending-entities.md): Government contract recipients (11 columns)
* [`spending/location`](../schema/spending-location.md): Government contract locations (20 columns)
* [`spending/competition`](../schema/spending-competition.md): Government contract competition (9 columns)
* [`spending/compensation`](../schema/spending-compensation.md): Pay of contractors' top officers (18 columns)

<!-- END GENERATED: COLUMNS -->

## Use Cases

* **Agencies**: see which agencies buy from a company.
* **New awards**: follow award dates and amounts by company or by agency.
* **Competition**: see how many offers a contract drew.
* **Private suppliers**: `seid` identifies contractors that are not listed, so you can follow them by name change and owner.

***
