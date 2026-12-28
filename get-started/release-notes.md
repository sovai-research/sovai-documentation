---
description: What changed in the data and in the sovai package.
---

# ⚒️ Release Notes

## Data

{% hint style="info" %}
**To get corrected numbers at once, add `purge_cache=True` to your call.** Package 0.2.88 keeps every answer for 12 hours in a folder `cache` where you run it, versions from 0.3.0 for one hour at most.
{% endhint %}

### **Who owns a row, and tables to load again if you use `seid`**

**Live since 28 December 2026**

* **A new page, [Who owns a row](owners.md),** says which listed company a contract, visa, patent, trial, complaint or lobbying report stands under when the business was sold, how many names have dated owners in each dataset, and what an empty owner means. The list of owners by date can be opened with your SovAI token.
* **The wrong company IDs are corrected.** Between 25 and 28 December the tables were written again, and rows from before a ticker changed hands carry the `seid` of the right company. If you joined on `seid` with older data, load the table again. [Which tables, and since when](seid.md#tables-to-load-again).
* **Not corrected yet:** fourteen pairs of merged companies, such as Tyco (`TYC`) and Johnson Controls (`JCI`), still share one `seid` for the years before their merger, and a few smaller cases remain. [The list, and what to do](seid.md#known-problems).

### **Full history: government contracts**

**Live since 28 December 2026**

All eight tables of [Government Contracts](../realtime-datasets/equity-datasets/government-contracts.md) were built again from 1 October 2007. One column is new, `owner_basis`; the others keep their names and types. Numbers you saved before this date will differ.

* **By `seid` you get the legal entity, by `ticker` the whole group.** A subsidiary now has a SEID of its own and the ticker of its listed parent. Northrop Grumman had 114,059 actions under both. Now it has 89,035 by its SEID, those of the parent itself, and 259,018 by ticker (`NOC`). For the whole group from a SEID: `sov.data("spending/transactions", tickers=list(sov.entities("SEID_E1E4V18HKFT5GX")["ticker"]))`.
* **`seids=` is not complete for every private organisation yet.** It is for every company that is or was listed and for the 7,000 other organisations where the most dollars were missing. For about 250,000 others it still gives the earlier history, with 5.2 million actions ($252 billion) missing. By ticker and by date everything is new. [How to get such an organisation](../realtime-datasets/equity-datasets/government-contracts.md#description).
* **Some rows lose their company.** Most of them belonged to a company that did not own the business on that day. For contracts worth about $9 billion (estimate) the old company was right, and contracts worth about $6 billion show a wrong one. [The ten largest names, and what to do until they are repaired](../realtime-datasets/equity-datasets/government-contracts.md#not-yet-right). A ticker that has no rows any more, for example `MUFG`, stops packages 0.3.0 and 0.3.1 with "has no tickers: its rows are not about companies"; it only means that there are no rows.
* **More rows without a SEID.** About 1.0 million contracts in [`spending/awards`](../realtime-datasets/schema/spending-awards.md) stood under a listed company before; now they show `PRIVATE` and have no `seid`: the company was not listed yet on that day (Booz Allen Hamilton until November 2010), did not own the business, or nobody could confirm it, and the business has no SEID of its own. You find them by date and `recipient_name`.
* **New column `owner_basis`.** `dated`: a record with dates says that the listed company owned the business on that day. `name`: the company that the name finds, whose earlier owners nobody has checked. `parent`: the listed parent that USAspending reports, used only when the other two give nothing; weaker than `dated`, because nobody checked it. The column is filled only for listed owners; the file of a private organisation may not have it yet.
* **Every contract action is in [`spending/transactions`](../realtime-datasets/schema/spending-transactions.md).** Before, only one action per contract and fiscal year was kept, so a fiscal year held 27% to 42% of the dollars that agencies report. Now each year is within 1% of USAspending, in actions and in dollars. The page has [the table of all years](../realtime-datasets/equity-datasets/government-contracts.md#every-year-against-usaspending).
* **More rows:** 95,450,399 actions, against 78,716,955 before.
* **The holes are filled:** 7 May to 30 September 2024, 8 to 30 September 2025 and the months from September 2026 on. Before, the months from May to September 2024 held 10% to 37% of their actions, and September 2025 held 39%. Now every month from October 2022 to November 2026 is within 0.3% of USAspending in actions and within 0.8% in dollars.
* **`naics_code` is six digits in every year.** Before, most years had it as "541330.0"; now it is "541330". If you filter on the old spelling, change it. `place_of_manufacture` and `recovered_materials_sustainability` carry the full text of the source in more rows.
* **`subsidiary` is now always empty.** It held the parent that the source reports.
* **The other tables keep one row per contract and fiscal year,** now in its latest state of that year. Before, it was the first action listed in the yearly file.
* **29,978 keys of actions are gone.** 24,772 of those actions have a new key at USAspending; the others were changed or taken out there.
* **`ticker` and `seid` follow the name reported at the time.** Before, a later name or owner could decide.

### **Work visas: offered pay corrected, and pay for a full year**

**Live since: 2026-12-26**

* **`predicted_pay` is now twice as high on 1.46 million filings, most of fiscal 2016 to 2018. Pay did not rise: our old figure was half the pay offered.** On these filings the employer named one figure and no upper end, and the government files write 0 for the upper end. `predicted_pay` is the middle of the two ends, so we had averaged the real figure with 0: an offer of 100,000 dollars showed as 50,000. Now it shows 100,000. The middle value of the pay filed by the year fell from 70,259 dollars in 2015 to 41,355 in 2016 and jumped from 55,000 in 2018 to 95,500 in 2019. That was this fault: it is 75,000, 77,000, 91,000 and 95,500 now.
* **`wage_potential_increase` was minus the whole pay on the same filings.** It is 0 there now, and `wage_rate_of_pay_to` is the one figure given instead of 0.
* **A new column, `yearly_pay`,** gives the middle of the offered pay range for a full year. It is the last column and is filled on about 94% of rows.
* **Unknown is blank.** Before, it was 0 or empty text. This concerns pay, the pay units, the industry code and the counts of workers.
* **`similarity` is blank where no comparison of names decided,** on 1,744,474 rows. Before, it said 1.0 there.
* **Some filings moved to another company.** 49,213 rows (0.5%) change `ticker` or `seid`. 34,040 of them stood under a listed company and no longer do, most of them (23,906) filings of UST Global, which is not UST Inc. (`UST1`).
* **Some old companies have a symbol of their own now,** because another company uses the old one today. The old SanDisk is `SNDK1`, the old Ultimate Software `ULTI1`, the old SailPoint `SAIL1`. The filings of the new SanDisk (from 24 February 2025) and the new SailPoint (from 13 February 2025) stay under `SNDK` and `SAIL`, now with the SEID of the new company.
* **T-Mobile US, United Airlines, PG&E and Altria have their filings under their own symbol.** 7,829 filings changed company: `TMUS` has 5,466 filings (before 25), `UAL` 503 (6), `PCG` 551 (1) and `MO` 184 (30). T-Mobile's filings up to 30 April 2013 stand under Deutsche Telekom (`DTEGF`), its owner until then.
* **71 filings of SanDisk from its years under Western Digital moved to `WDC`,** and 84 of SailPoint from its years as an unlisted company to `PRIVATE`.
* **106 symbols and 75 values of `seid` end.** They have no rows any more, because the filings stand under another symbol or under `PRIVATE`. Find the filings by the new symbol, or by the name in `employer_name`.
* **One spelling for each pay unit:** Year, Month, Bi-Weekly, Week and Hour. If you filter on the old spellings, change the filter.
* **Known fault that stays for now:** the filings of Altera Digital Health belong to Constellation Software (`CNSWF`) and stand under `PRIVATE`; 34 of them were right before.

### **Corporate risk: symbols that changed hands show the right company**

**Live since: 2026-12-26**

Only `seid` changed. All rows and all other columns are as before.

| Table | Rows with another `seid` | Tickers |
|---|--:|--:|
| [`corprisk/accounting`](../realtime-datasets/schema/corprisk-accounting.md) | 4,553 | 9 |
| [`corprisk/risks`](../realtime-datasets/schema/corprisk-risks.md) | 4,560 | 9 |
| [`corprisk/misstatements`](../realtime-datasets/schema/corprisk-misstatements.md) | 4,445 | 9 |
| [`corprisk/events`](../realtime-datasets/schema/corprisk-events.md) | 872 | 20 |

* **Most of these rows belong to `HZN`, `DCM` and `NORD`,** as in short selling, accounting and insider trading below.
* **27 rows of `corprisk/events` had no `seid`.** They have one now.
* If you joined one of these tables on `seid`, load the rows again and join again.

### **Corrected amounts: lobbying**

**Live since: 2026-12-26**

The reports in [`lobbying`](../realtime-datasets/schema/lobbying.md) are the same, and three are new. One column is new, `counts_until`; the others keep their names, types and order.

* **An amount the filer left blank is now blank.** The form lets a filer tick "less than $5,000" instead of giving an amount. Before, such rows showed 5,000 dollars, which nobody had reported: 376,301 rows, 14.3% of the rows of listed companies and 27.3% of the others. The 10,580 reports that really state $5,000 keep it.
* **New column `counts_until`:** a plain sum counts an amended report twice, and the fees of lobbying firms twice. Add only the rows where this column is blank. For the listed companies all years together come to $26.9 billion that way, against a plain sum of $39.6 billion. [How to add up amounts](../realtime-datasets/equity-datasets/lobbying-data.md#how-to-add-up-amounts).
* **Own reports are labelled as expenses in every year.** Before, `transaction_type` called all but one of the own reports of 2008 to 2021 `lobbying_income`; 153,000 reports have the right label now. New is a fifth value, `lobbying_expense`, for the 19 own reports that name no method.
* **`similarity` is blank where no company was matched.** Before, it was 1.0, which read as a perfect match.
* **More reports without asking for `source="private"`.** 17,227 reports of listed companies were kept with the private ones and came only when you asked for the ticker. They are in the main table now.
* **T-Mobile US, United Airlines, PG&E and Altria have their reports under their own symbol.** 3,674 reports changed company: `TMUS` has 1,622 reports (before 754), `UAL` 601 (33), `PCG` 511 (58) and `MO` 1,841 (470). T-Mobile's reports up to 30 April 2013 stand under Deutsche Telekom (`DTEGF`), its owner until then. 85 reports under United's name from before its merger with Continental on 1 October 2010 stay under `CAL1`; 20 of them were filed for Continental.
* **Fewer wrong companies.** About 4,100 reports of other organisations no longer stand under a listed company: `BKNG` has 102 reports, before 611, and `EBAY` 523, before 844. FCA US stands under `STLA`, Ricoh USA under `7752.T`, Smiths Detection under `SMGZY`.
* **46,888 reports of private organisations have an ID of their own.** Before, unlike organisations shared one `seid`.
* **26 symbols end, with 2,589 reports.** Ask with the new symbol, or with the `seid`. The old one gives an empty answer in most cases. Package 0.3.1 still finds `BAY` and the former listings by it, with a warning. A number at the end marks a former listing under that symbol.
  * New symbol: `VSTR1` is `TMUS`, `PCG6.F` is `PCG`, `RTPPF` is `RIO`, `BKH` is `HZN`, `OMEX` is `AOMC`, `FULC` is `SLTE`, `LAB` is `TRLN`, `GETY` is `GYI`, `AFE.V` is `ANLDF`, `TIGO` is `MICCF`.
  * Symbol with a number: `ANS1`, `APC1`, `APPX1`, `ATCX1`, `IFLO1`, `ITG1`, `LMNX1`, `NUTR1`, `NVRI1`, `SUPN1`, `ULTI1`.
  * Now under `PRIVATE`: `BAY` (British Airways), and `JOYY`, `MIDD`, `SFSL` and `WNDW`, whose reports were of other clients.
* **133 values of `seid` end too, with 3,367 reports.** They give an empty answer. Find the reports by ticker, or by the name in `client`.

### **Corrected scores: clinical trials**

**Live since: 2026-12-26**

The trials in [`clinical/trials`](../realtime-datasets/schema/clinical-trials.md) and the columns are the same. The four score columns change on every row, and 5,816 of the 672,669 rows change `ticker` or `seid`.

* **`success_prediction` knows only the past.** It is now the chance that a trial is completed and not stopped, from a model fitted on 1 January of the year of registration. Before, the model had been given the trial's current status and the reason it stopped, so it had seen the outcome. Example: study `NCT01739348`, registered in November 2012 and stopped in 2017, showed 0.06. From what was public before 2012 it is 0.91.
* **It is now blank** for trials registered before 2008, already over when they were registered, or without a study type: 19% of rows.
* **`duration_prediction`, `success_composite` and `economic_effect` are blank on every row.** From past information alone they said too little to be useful. `study_duration_days` still has the actual or planned length.
* **It is a weak signal now, and that is the honest figure.** It says a little about which trials will be stopped, and nothing about whether the drug works. The [table by year](../realtime-datasets/sectorial-datasets/pharma-clinical-trials.md#how-good-is-it) shows how little: 0.55 to 0.72, where 0.5 is guessing and 1 is perfect. The old score looked much better only because it had seen the outcome.
* **Do not compare scores from before and after.**
* **3,627 rows lose their ticker, nearly all because that company is not the sponsor,** such as Cleveland Clinic under `CYH` or Moffitt under `CEGE`. Some of these sponsors are listed companies that we do not link yet: Daiichi Sankyo (596 rows), GE Healthcare (342) and Becton Dickinson (91). Use the sponsor's name for them.
* **AstraZeneca has one symbol, `AZNCF`.** Its last 309 rows under `AZN` moved there; most were there before. A call with `tickers=["AZN"]` still gives them all.

### **Two new datasets: UK supplier payments and US union contracts**

**Live since: 2026-12-26**

Both hold what companies had to file. They are records, not trading signals.

| Dataset | One row | Rows | From | Listed companies |
|---|---|--:|---|--:|
| [`payment/practices`](../realtime-datasets/schema/payment-practices.md) | a half-year report of a large UK company on how it pays its suppliers | 117,456 | November 2017 | 1,714 |
| [`union/contracts`](../realtime-datasets/schema/union-contracts.md) | a notice that a US union contract is about to end or be negotiated | 156,480 | October 2017 | 1,448 |

* **Each row has the listed company that owned the business on that day**, in `ticker` and `seid`. `company_basis` says how it was found. Rows without a listed owner stay in under `PRIVATE`.
* **`date` in `union/contracts` is not the day the public knew.** For tests use `posted_date`.
* **How to get them:** `sov.data("payment/practices", tickers=["BP"])` and `sov.data("union/contracts", tickers=["KR"])`. You need no new version of the package.
* **Refreshed by hand for now.** The guides: [Supplier Payments](../realtime-datasets/equity-datasets/supplier-payments.md) and [Union Contracts](../realtime-datasets/equity-datasets/union-contracts.md).

### **Short selling: symbols that changed hands show the right company**

**Live since: 2026-12-26**

Only `seid` changed. All rows and all other columns are as before.

| Table | Rows with another `seid` | Tickers |
|---|--:|--:|
| [`short/over_shorted`](../realtime-datasets/schema/short-over_shorted.md) and [`short/maker`](../realtime-datasets/schema/short-maker.md) | 3,539 | 9 |
| [`short/volume`](../realtime-datasets/schema/short-volume.md) | 2,979 | 20 |

* **Most of these rows belong to `HZN`, `DCM` and `NORD`,** as in accounting and insider trading below.
* If you joined one of these tables on `seid`, load the rows again and join again.

### **Patents: subsidiaries under their owners**

**Live since: 2026-12-26 (applications) and 2026-12-27 (grants)**

All documents in [`patents/applications`](../realtime-datasets/schema/patents-applications.md) and [`patents/grants`](../realtime-datasets/schema/patents-grants.md) are the same. In about 7% of the rows of each the company changes: `ticker`, `seid`, `source` or `subsidiary`.

| Rows, all years since 2005 | Applications | Grants |
|---|--:|--:|
| From `PRIVATE` to a listed company | 289,148 | 274,872 |
| From one listed company to another | 58,585 | 59,668 |
| From a listed company to `PRIVATE` | 10,357 | 10,757 |
| Same ticker, or still `PRIVATE`: another `seid`, `source` or `subsidiary` | 72,023 | 65,616 |
| **All changed rows** | **430,113** | **410,913** |

* **Subsidiaries now count for the listed company that owned them on the publication date.** Dell Products is under `DELL`, Schlumberger Technology under `SLB`, Capital One Services under `COF`, NXP B.V. under `NXPI` and ASML Netherlands under `ASML`. Covidien is under `COV` until Medtronic bought it and under `MDT` after that.
* **Some large companies were missing and are now there,** such as Denso (`DNZOF`), Brother (`BRTHY`) and Konica Minolta (`4902.T`).
* **A purchase counts from the day it closed,** not from the day it was announced. For a few small companies, such as Barrx and GATR, we do not have that day: their earlier documents stand under the later owner too. The largest case we know is Sprint Spectrum, whose 2,024 documents of 2005 to March 2020 are under `TMUS`.
* **Part of this is catching up:** 122,606 rows of the applications and 109,957 of the grants change because our company list has been corrected since they were written, most of them only in `seid`.
* **If you count patents by company, load both tables again.** Older counts for these companies are too low.
* **Still open:** about 9,300 documents of smaller subsidiaries stay under `PRIVATE`, such as Michelin's and Cartier's, and about 9,900 of owners that we do not have in the list, such as Funai and Epistar. Paramount's patents are under `PARA` and `SKYD`, not `PSKY`. `SHERF` returns Sprint Communications, not Sherritt.
* **`description` can be read for every company again.** Until now a request for it failed for `ROSGQ` (Rosetta Genomics) in 2012 and for one unlisted company in 2019, because of very long gene sequences.

### **Patents: `grant_length` only where the document prints a term**

**Live since: 2026-12-26**

* **`grant_length` in [`patents/grants`](../realtime-datasets/schema/patents-grants.md) is now blank on every grant that is not a design patent,** about 91% of the rows. Before, it showed 20 there, which no document prints. Design patents keep their 14 or 15 years. Nothing else changes.

### **Institutional holdings (13F): the day from which a row can be used**

**Live since: 2026-12-26**

[`institutional/trading`](../realtime-datasets/schema/institutional-trading.md) and [`institutional/flow_prediction`](../realtime-datasets/schema/institutional-flow_prediction.md) have one new column at the end, `public_date`. All other columns and all rows are the same.

* **Use a row from its `public_date`.** `date` is the end of the quarter, about eight weeks before anyone could know the row.
* **For the two newest quarters it is later than we said.** On 25 December we wrote "from day 56" for every quarter. For 2026-06-30 and 2026-09-30 that was too early, the right day is 22 December 2026: our source took in reports of eight managers for 2026-06-30 after 25 November. All quarters before are at day 56.
* **A few reports in 13 older quarters may have come later than the day says,** at most 0.021% of a quarter's holdings. A few lines have the number of a later amendment, at most 0.006% of a quarter in the books we could test. The table's page has the amounts.
* **Update the package to 0.3.1.** In 0.3.0 and older many analysis tools (`importance`, `cluster`, `pca`, `distance`, `select_features` and others) stop with an error on a second date column, and `anomalies` gives other scores. Without the update, use `df.drop(columns="public_date")` first.

### **Corrected history: Wikipedia views**

**Live since: 2026-12-26**

The whole history of [`wikipedia/views`](../realtime-datasets/schema/wikipedia-views.md) was built again. Column names and types stay the same, and it still ends on 19 December 2026. Before, an article was linked to whoever holds its symbol today. Now the article itself decides.

| Views on one day | Day | Before | Now | What was wrong |
|---|---|--:|--:|---|
| Twitter (`TWTR`) | 15 June 2016 | 2 | 12,143 | counted under the side title "Twitter, Inc." |
| LinkedIn (`LNKD`) | 15 June 2016 | 2 | 23,752 | counted under the side title "LinkedIn Corporation" |
| Interactive Brokers (`IBKR`) | 18 December 2026 | 12 | 520 | counted under the side title "Interactive Brokers Group" |
| Citigroup (`C`) | 18 December 2026 | 1,141 | 974 | the views of Chrysler were added |
| Sony (`SONY`) | 18 December 2026 | no row | 2,663 | the company was missing |

* **Fewer rows, for good reason: 12,719,209, before 14,672,847.** 3,954,648 rows are gone and 2,001,010 are new. The rows that are gone:

| Rows | Why they are gone |
|--:|---|
| 2,003,364 | after the company was bought, merged, went bankrupt or was closed |
| 1,025,152 | under 255 symbols that no longer answer, see below |
| 555,393 | before the first trading day, or in the first 30 days |
| 164,460 | the symbol belonged to another company on that day |
| 107,473 | a second row for the same company and day |
| 48,031 | the article was not about that company on that day |
| 50,775 | smaller causes, for example days before the article was made |

* **More companies: 4,509 tickers, before 3,689.** 820 more, among them Sony, Spotify, PDD, Trane, PayPal, Ferrari and SK hynix. Many are companies that were bought or failed: each has its rows up to its end.
* **No rows before the listing.** Nobody could know the symbol then. Uber begins in June 2019 and Airbnb in January 2021, 30 days after each went public; both had rows from 2015 before. This concerns 404 symbols and 557,951 rows. The table above counts each row once, under its first cause, so its figure is a little lower.
* **A company that only left the US exchange goes on,** for example PetroChina, ABB, NTT and Orange.
* **Nearly all ranks changed slightly.** On 19 December 2026 the table has 3,001 companies, before 3,687, because those that ended are out. `relative_views` and the seven columns made from it rank against the companies of the day. Where the count of views is the same, `relative_views` moved by 0.011 in the middle case and by less than 0.042 in 95 of 100.
* **The view counts of 131 tickers changed,** because the page was another one's or several pages were added up. For all others the counts are the same on the days that both tables have.
* **Every company has one row a day.** Before, 127,235 rows were a second one. Rows without a `seid` fell from 91,283 to 26,759, all of eight companies.
* **Old symbols still answer.** `GOOG`, `SYMC`, `WAG` and `FEYE` give the rows of their company, now up to its end. For Facebook ask for `META`, also for 2015.
* **255 symbols give nothing any more.** No company that is still in the table has lost its symbol. The reasons:
  * 189: the share stopped trading before August 2015, when the table begins.
  * 45: the article was about another company, a brand or a part of the company.
  * 8: companies listed abroad that ended long before, for example `CHEUY` and `DKMR`.
  * 7: funds and indices, not companies: `ADX`, `DJI`, `NBI`, `PEO`, `QQQ`, `RUT` and `SOXX`.
  * 6: the article was made only after the share had stopped trading: `BSI`, `CSSE`, `DESP`, `HMNY`, `PGTI` and `XONE`.
* **Do not join old and new figures.** If you saved the old table, replace all of it.

Known faults that stay for now:

* **Four Chinese companies end with their buy-out in New York,** like every company that was bought: Mindray (`MR`), Ming Yang (`MY`), Qihoo 360 (`QIHU`) and JA Solar (`JASO`), 14,662 rows. Their businesses went on, but the later years are not in the table.
* **At least 7 small companies may end too early:** Ferrellgas, Pyxus, Qualstar, Westell, FalconStor, Nu Ride and Capstone, 11,487 rows. Our price data calls them bankrupt or closed, while Wikipedia still names a symbol over the counter.
* **`STRZ` and `WCN` begin with the change of symbol.** The earlier days are under `LGF.B` and `BIN`, or ask by `seid` for all of them.

### **Accounting and insider trading: symbols that changed hands show the right company**

**Live since: 2026-12-26**

Only `seid` changed. All rows and all other columns are as before.

| Table | Rows with another `seid` | Tickers |
|---|--:|--:|
| [`accounting/weekly`](../realtime-datasets/schema/accounting-weekly.md) | 6,054 | 39 |
| [`insider/trading`](../realtime-datasets/schema/insider-trading.md) | 1,377 | 4 |

* **Most of these rows belong to `HZN`, `DCM` and `NORD`.** `HZN` is Bright Horizon Energy, the former Black Hills. Its rows from before the change of ticker carried the `seid` of Horizon Global, which had the ticker until 2023.
* **278 rows of `accounting/weekly` had no `seid`.** They have one now.
* If you joined one of these tables on `seid`, load the rows again and join again.

### **Prices: symbols that changed hands show today's company**

**Live since: 2026-12-26**

This is about [`market/prices`](../realtime-datasets/schema/market-prices.md), [`market/closeadj`](../realtime-datasets/schema/market-closeadj.md) and `market/fundprices`. The whole tables keep all rows and all prices; only `seid` changed.

* **Eight tickers point to another company ID:** `DCM`, `HZN`, `LION`, `NORD`, `RAIN`, `STRRP`, `SUPN` and `ZYN`, 19,186 rows in each of the two price tables. `HZN` is Bright Horizon Energy, the former Black Hills; most of its rows carried the `seid` of Horizon Global. In `market/fundprices` it is seven tickers: `CHGX`, `DADS`, `ENDW`, `NVDW`, `OWNS`, `TSLW` and `XLKM`, 2,163 rows. If you joined on `seid`, load the rows again and join again.
* **`tickers="ANT"` gives the company that has the ticker today.** Until now the API answered with a former one, whose rows ended in 2006. The same holds for `HYAC.U`, `LEDRU` and `RAPT1`. The former rows are under `ANT1`, `HYAC` and `HYAC.U1`, `LEDR` and `RAPT2`.
* **Every ticker answers from its first day.** Until now the raw API needed about 30 trading days. This adds 42 tickers, `FBLL` and `AGXI` among them.
* **`tickers="BIP"` is up to date again and whole.** It ended in October and November 2026, because Brookfield Infrastructure has a new permanent record and with it a new `seid` since 23 November. You get all days since 2008 now, each with the `seid` of its day. The package gives no rows any more for `BIP1`, the vendor's name for the former line, and a warning names the `seid` to ask for: use `BIP`. The `closeadj` of the former days takes in the dividend of 30 November now, factor 0.990716.

### **Corrected scores: consumer complaints**

**Live since: 2026-12-26**

The complaints in [`complaints/public`](../realtime-datasets/schema/complaints-public.md) and [`complaints/private`](../realtime-datasets/schema/complaints-private.md) are the same. The scores change for every year. Column names and types stay the same.

* **`culpability_score` learns only from the past.** Each year is scored by a model that saw only complaints received more than 120 days before that year. Before, one model was fitted on all years, so a complaint of 2013 was scored with what happened up to 2026. `culpability_score` and `total_risk_rating` are now blank for 2011 and 2012 (67,158 complaints about listed companies and 7,746 others). Each year has its own model, so the level steps on 1 January. A small look ahead is left, because a company may add its public statement up to 180 days after a complaint: at worst 0.014 on a score on average.
* **Of a company's public statements, only an admitted mistake counts against it.** Before, every statement did, even "Company believes it acted appropriately". Money paid, a late answer and a close without a word still count.
* **`complaint_score` is blank where there is no text,** which is 90% of the rows of listed companies and 75% of the others. Before, it was 0, which read as "not severe".
* **`total_risk_rating` is the average of `culpability_score` and `grievance_score`.** Before, `complaint_score` was in it too, with the 0 for a missing text, which pulled most rows towards zero. The average on rows of listed companies is now 0.18, before 0.11. Do not compare ratings from before and after.
* **`consumer_consent_provided` and `consumer_disputed` are filled again,** on 51% and 3% of the rows of listed companies, consent for complaints received up to 5 December 2025, dispute up to 22 April 2017. Before, both were empty in every row, because the CFPB took them out of its file.
* **`similarity` in `complaints/private` is blank where no company was matched** (22% of the rows). Before, it showed the number of a candidate that had been turned down.
* **Why the averages moved.** On rows of listed companies `culpability_score` goes from 0.20 to 0.22 on average and `total_risk_rating` from 0.11 to 0.18. On rows of unlisted companies `culpability_score` goes from 0.88 to 0.51 and `total_risk_rating` stays at 0.34. The complaints did not change. The scores did, for the reasons above.
* **1,029 complaints stand under another company.** ID Analytics belonged to LifeLock and then to Gen before RELX bought it on 31 January 2020: 885 complaints move from `RELX` to `GEN` (855) and `LOCK` (30). 144 complaints about Duncan Solutions from the years before and after Navient owned it move from `NAVI` to `complaints/private`.

### **Corrected history: price breakout**

**Live since: 2026-12-26**

The whole history of [`breakout`](../realtime-datasets/schema/breakout.md) was built again. Column names and types stay the same. Numbers you saved before this date will differ.

* **Every score knows only its past.** Each quarter is scored by models that were fitted on outcomes closed before it. Before, models fitted on prices up to April 2026 scored all history, so they had seen the outcomes they were scored on.
* **Companies that stopped trading are in,** up to their last day.
* **`target` and `future_returns` are empty until the outcome is known.** Before, the newest 56 trading days said "up" and a return of 0.
* **More rows overall: 6,551,919 of 7,412 tickers, before 5,282,296 of 6,584.** But 476,914 of the old rows are not there any more under their symbol and day:
  * 290,010 are of shares with less than about two years of daily prices on that day. The score needs that much, so a company has no score in its first two years or so of prices. The first two years of `GEV`, `SNOW`, `COIN`, `ARM` and `PLTR` are not there any more.
  * 110,296 rows of 379 symbols stand under the company's present symbol now. In the whole table the `ticker` column holds today's symbol for all years, so filter by `seid` or by today's symbol: a filter on an old symbol such as `FULC` finds nothing, the rows are under `SLTE`. A call for the old symbol, `tickers=["FULC"]`, still brings them. Where two companies had a symbol one after the other, as with `BBBY`, each day shows the company that had it then, with its `seid`.
  * 73,662 are of warrants, rights, units, preferred shares and notes. These are no longer scored.
  * The other 2,946 are mostly days that our price file lacks.
* **These have no row any more:** OFS Credit (`OCCI`, 1,974 rows with its preferred shares `OCCIN` and `OCCIO`), Commercial National Financial (`CNAF`, 681), Diamondhead Casino (`DHCC`, 231), Northwest Biotherapeutics (`NWBO`, 201), CN Healthy Food Tech (`UCFI`, 79), the preferred shares `GGN-PB` (208), `TFINP` (113) and `ECF-PA` (90), and 425 warrants, units and rights.
* **The band is built anew.** `bottom_conformal` to `top_conformal` is sized on earlier outcomes. It is wide and of no practical use.
* **What the score is worth** is now [on the page](../realtime-datasets/equity-datasets/price-breakout.md#how-it-compares-with-simple-measures): plain low volatility and last year's return did better.

### **Factor scores: second share classes, tracking stocks and Biglari Holdings**

**Live since: 2026-12-26**

This is about [`factors/accounting`](../realtime-datasets/schema/factors-accounting.md) and [`factors/comprehensive`](../realtime-datasets/schema/factors-comprehensive.md). They get the changes that the ratios got on 26 December. Rows, column names and types stay the same.

* **Second share classes have their scores.** `GOOG`, `BRK.A`, `FOX`, `NWS` and 54 more had only the seven scores made from prices. They now have the 13 others too, which are those of their company. The company is ranked once. Keep one `ticker` per `seid` and `date` before you form portfolios.
* **Tracking stocks are blank in the years in which the vendor gave them the numbers of the whole company,** in up to seven scores, among them `value`, `profitability` and `small_size`; `FWONA` has no `low_depreciation_growth` until February 2028, because that score compares with two years before. [Which scores and why](../realtime-datasets/schema/factors-accounting.md#before-you-use-it).
* **Biglari Holdings (`BH`) is corrected since May 2018.** Its market value was 26% too low.

| Ticker and week | Of 20 scores | Before | Now |
|---|---|--:|--:|
| `GOOG`, 18 December 2026 | Scores with a number | 7 | 20 |
| | `profitability` | blank | 95 |
| `FWONA`, 10 January 2020 | Scores with a number | 19 | 13 |
| | `value` | 73 | blank |
| `BH`, 18 December 2026 | `value` | 44 | 36 |

* **`HZN`, `NORD`, `DCM`, `SUPN`, `RAIN`, `ZYN` and `LION` point to another company ID,** as in the ratios. With one row of `PTCHF` these are 3,973 rows in `factors/accounting`, `factors/alternative` and `factors/comprehensive`, and 3,342 in each of the four regression tables.
* **All other companies keep their scores.**

### **Ratios: second share classes, tracking stocks and Biglari Holdings**

**Live since: 2026-12-26**

This is about [`ratios/normal`](../realtime-datasets/schema/ratios-normal.md) and [`ratios/relative`](../realtime-datasets/schema/ratios-relative.md). Rows, column names and types stay the same.

* **Second share classes have their numbers.** `GOOG`, `BRK.A`, `FOX`, `NWS` and 54 more had little more than a price, because our vendor files the statements of a company under one ticker only. They now have the numbers of their company, 54,671 weeks in all.
* **Count a company once.** `GOOG` and `GOOGL` now show the same market value. Keep one `ticker` per `seid` and `date` before you rank, average or add up.
* **Tracking stocks are blank in the years in which the vendor gave them the numbers of the whole company.** A tracking stock follows one part of a company. `FWONA` had the market value of its Formula One part beside the statements of all of Liberty Media, SiriusXM and the Atlanta Braves included. For 20 companies the market value and all that is made from it are blank now in those years, 4,249 weeks. [The companies and years](../realtime-datasets/schema/ratios-normal.md#before-you-use-it).
* **Biglari Holdings (`BH`) is corrected since May 2018.** The vendor counts one class A share as one class B share, but it is worth five.

| Ticker and week | | Before | Now |
|---|---|--:|--:|
| `GOOG`, 18 December 2026 | Columns with a number in `ratios/normal`, of 91 | 2 | 90 |
| | Market value | blank | US$3,473 billion |
| | Price to earnings | blank | 14.8 |
| `FWONA`, 10 January 2020 | Columns with a number in `ratios/normal`, of 91 | 84 | 59 |
| | Market value | US$13.7 billion | blank |
| | Price to earnings | 123.5 | blank |
| `FWONA`, 18 December 2026 | Market value | US$26.6 billion | US$26.6 billion |
| `BH`, 18 December 2026 | Market value | US$1.03 billion | US$1.40 billion |
| | Earnings per share | -US$84.87 | -US$16.97 |

* **Eight symbols point to another company ID:** `DCM`, `HZN`, `LION`, `NORD`, `RAIN`, `STRRP`, `SUPN` and `ZYN`, and one row of `PTCHF`. These are 3,981 rows in each of the two tables. `HZN` is Bright Horizon Energy, the former Black Hills; most of its rows carried the `seid` of Horizon Global. If you joined these tables on `seid`, load them again and join again.
* **All other companies keep their ratios and ranks.**

### **Liquidity: one missing week is back, empty weeks are gone**

**Live since: 2026-12-26**

* **[`liquidity/market_opportunity`](../realtime-datasets/schema/liquidity-market_opportunity.md) has a row for 20 November 2026.** It comes from the window 9 to 13 November, so it holds three of that week's five trading days and the two before them. The numbers are of that time, taken from the Internet Archive, but we could not serve them before 26 December.
* **`rolling_daily_vol` and `buy_pressure_log` of `liquidity/market_opportunity` have new values** for the weeks 27 November to 18 December 2026, because both use an average over four rows and the found week enters it. About 10,500 rows changed in each of the first three weeks (median change 14%, 11% and 9%), 629 in the last. The other columns of these weeks stay the same.
* **The week of 25 December 2026 has new values in all columns of both tables.** The old ones were made before the week had ended.
* **A week is served only when it is complete,** in both tables.
* **The weeks 6 and 13 March 2026 are gone from [`liquidity/price_improvement`](../realtime-datasets/schema/liquidity-price_improvement.md).** They were 23,713 rows of zeros, because Cboe's files for these days are empty.
* **Symbols that changed hands point to the right company.** 40,635 rows of `liquidity/price_improvement` and 15,468 of `liquidity/market_opportunity` have another `seid`, for example `TOWN` (TowneBank), `RIO` (Rio Tinto plc) and `SNDK` (today's SanDisk).
* **A blank-cheque company (SPAC) and the business it became share one `seid`,** also in the years before the merger. 94 such companies (8,324 rows) had the shell's own ID until now.

### **Bankruptcy: no score for companies without a business**

**Live since: 2026-12-26**

* **Scores are blank for companies without revenue, research spending and property,** mostly blank-cheque companies (SPACs). They held 79 of the 100 highest scores of November 2026. 34,051 company months of 1,785 companies are blank now in [`bankruptcy`](../realtime-datasets/schema/bankruptcy.md) and [`bankruptcy/shapleys`](../realtime-datasets/schema/bankruptcy-shapleys.md), 324 of the 5,397 companies of November 2026 among them. The rows stay: 1,871,339, as before.
* **A blank does not mean safe.** It means that there is no business to judge.
* **The scores of 2023 to 2026 changed for all companies,** because the models of these years were fitted again without blank-cheque companies. In a month the order stays close (rank correlation 0.95 to 0.97); 4% of the scores move by more than 5 points and 1% by more than 10. That is as much as another random start of the same models moves them. Nearly all of it comes from `probability_rocket`; `probability_light` hardly moves (0.998).
* **Scores to December 2022 did not change,** apart from the blanks.
* **No look ahead before a merger any more.** A blank-cheque company gets a score from the month of its merger. Before, 612 company months read the accounts of the bought business too early.
* **Nine symbols point to another company ID** (1,041 rows): `DCM`, `HAXS`, `HZN`, `LION`, `NORD`, `PTCHF`, `RAIN`, `SUPN` and `ZYN`.

### **Congressional trading: more trades have their company**

**Live since: 2026-12-26**

* **561 trades in [`congress`](../realtime-datasets/schema/congress.md) that had no `seid` have one now, and 59 stand under another company.** 5.3% of the rows have no `seid`, before 5.6%. No other column changed.
* **Paper filings:** a scan can show a symbol that the company had given up by then or did not have yet. Where we have read the page, the name on the paper decides. `tickers="META"` gives 770 trades now, before 671, because `FB` after June 2022 is Meta too. Fiserv trades of 2017 to 2021 stood under Expro, and Willis Towers Watson trades of 2016 to 2018 under Weight Watchers.
* **Mergers:** 44 trades are dated up to seven days after the last trading day of a company, for example at the closing of a merger. They stand under that company, not under its successor.
* **174 trades lost their `seid`:** the paper shows a bond, a fund or another security, not the company with that symbol.
* **Still blank:** about 3,700 trades from paper filings with an old or misread symbol. We prefer a blank to a wrong company.

### **Corrected history: company news**

**Live since: 2026-12-25**

Every day of [`news/daily`](../realtime-datasets/schema/news-daily.md) and its 15 single-measure tables was matched again. Column names and types stay the same. The three tables by theme are unchanged.

* **Articles now stand under the company they name.** Before, about 5 of every 100 did. On a labelled sample it is now 93.4%, and 84.6% of the mentions are found.
* **Far fewer mentions, for good reason.** The table has 12,966,026 rows of 31,219 tickers and 191 million mentions, before 32,781,560 rows of 39,153 tickers and 2,321 million. The rest were false matches.
* **Do not join old and new figures.** If you saved the old table, replace all of it.
* **The break of 19 June 2026 is gone. There is one on 1 January 2019**, where the source of the names changes. From then on `sentiment` is a function of `tone` alone. Before this rebuild that was so only from 19 June 2026.
* **Every row has a `seid`,** before 87.5%. A company has one history under one ticker: Bank of Montreal (`BMO`) and Deutsche Bank (`DB`), which ended in June 2026, run to 23 December.

### **Corrected history: institutional holdings (13F)**

**Live since: 2026-12-25**

The history of [`institutional/trading`](../realtime-datasets/schema/institutional-trading.md) and [`institutional/flow_prediction`](../realtime-datasets/schema/institutional-flow_prediction.md) was built again. Column names and types stay the same, and it still ends on 30 September 2026.

* **Companies that left the market are in.** The tables have 318,677 rows of 14,051 tickers, before 187,374 rows of 4,999. A stock is in from the first quarter in which ten managers held it until it stops trading.
* **A quarter holds only what was filed by day 55 after its end.** Later reports and amendments no longer enter old quarters. Use a row from day 56.
* **The flow and return columns work.** Before, they carried no information, because every price was zero. Each position is now valued at the close of the quarter's last trading day.
* **`new_investments` and `divestments` now mean what they say.** Before, they were swapped.
* **Each flow prediction comes from a model that saw only outcomes known by then.** Before, the model had been fitted on the history it scored. Expect little: its rank correlation with the return of the second quarter after `date` was 0.120 on average over the 38 quarters from 2016 to 2026. The size of the institutional holding alone (`totalvalue`) gives 0.097.
* **Unknown is blank.** Before, gaps were filled. The put columns are blank where no manager holds options, and `overweight` is blank for funds.
* **11,076 old rows are gone.** 7,733 lay after the stock had stopped trading, 3,179 before ten managers held it, 160 belong to four symbols without a US exchange close, such as `TCEHY` and `RHHBY`, and 4 are single quarters.
* **Every row has a `seid`,** before 99.5%. Seven symbols moved to the right company, among them `RIO` (Rio Tinto plc) and `SNDK` (today's SanDisk).

### **Corrected history: box office**

**Live since: 2026-12-24**

The history of [`movies/boxoffice`](../realtime-datasets/schema/movies-boxoffice.md) was built again. Column names and types stay the same. It still ends on 3 March 2026.

* **No film is left out any more.** The table has 297,895 rows, before 238,362, and US$242.3 billion of ticket sales, before US$186.8 billion. Before, a film was dropped when its distributor was not on our list. Walt Disney, Fox Searchlight, DreamWorks, Focus Features and United Artists are back.
* **Disney in 2019:** US$4.18 billion, before 0.47. These sums leave out the preview rows (`days_in_release` = 0), because the first day holds them again. [How to add up](../realtime-datasets/sectorial-datasets/box-office-stats.md#adding-up-ticket-sales).
* **A film stands under the owner of its day.** Before, today's owner was applied to all years, which looks ahead in a backtest. Warner Bros. is now under `TWX1`, `TWX`, `T` and, since 8 April 2022, `WBD`. So `WBD` returns 2,545 rows, before 39,218: that is meant.
* **Paramount has its own `seid` again.** Before, 28,600 rows carried that of another company. Ask for `SKYD` and `VIAB`. `PSKY` returns nothing with package 0.2.88, and `PARA` nothing in any version for now.
* **Unknown owners stay empty.** 3,228 rows have no `ticker` and no `seid`, so 92.5% of the rows have a SEID, before 99.3%. The rows without an owner were simply missing before.
* **Accents are back** in the titles of more than 130 films.

### **Corrected history: earnings surprise**

**Live since: 2026-12-24**

[`earnings/surprise`](../realtime-datasets/equity-datasets/earnings-surprise.md) was built again. Column names and types stay the same.

* **A row holds only what was public on its Friday.** Before, 93% of the rows held the company's next report, half of them more than 52 days before it was out. In 1.8% of the weeks a later quarter was public already, but our source lacks it.
* **The newest week is 5 June 2026, no longer 17 July.** The last six weeks held no result, only estimates for reports to come. The source feed has stopped, so no new weeks follow.
* **`surprise_probability` is blank in every row.** The score was taught on those early rows, and on companies that survived.
* **`date_pub` is the first day on which a filing shows that results were out.** It differs from the feed's own report day for 11.1% of the reports, by 1 day in the median and by at most 48 days for 95% of them.
* **Later splits are out of the numbers.** Results above 1,000 dollars a share fell from 8,914 rows to 43, all of them losses.
* **417,427 rows are new.** 306,769 of them lie before 30 December 2016, where the old table began. The new one begins on 9 January 2015. 655 tickers are new.
* **289,104 rows up to 5 June 2026 are gone.** 99% of them showed a report that was not out yet. A row now needs a report from the 182 days before that a filing shows was out, and these weeks have none.
* **128 tickers are gone.** 90 of them are companies that now stand under the ticker they have today, with 23,941 of their 30,368 old rows: `EQR` under `VMRK`, `PLCE` under `PLCEQ`, `ANSS` under `ANSS1`, `GAMB` under `GRSD`. The other 38 are gone for good, because no filing that we count shows their reports, or the source's later copy lacks them: Argenx (`ARGX`, 17 results), Kubient (`KBNT`, 11) and Cyanotech (`CYAN`, 6) among them.
* **The time before a bankruptcy or merger is gone for a few companies,** such as Denbury, Parker Drilling, Penn Virginia, Midstates and Core Scientific.
* **In all** there are 2,269,781 rows of 6,474 tickers. Before, there were 2,167,198 rows of 5,947 tickers.
* **About half of the companies that later failed or were bought are missing.** Before, it was 63% of those that failed and 52% of those bought. Do not test a strategy on this set.

### **Congressional trading: trades that were dropped as repeats are back**

**Live since: 2026-12-24**

* **13,467 trades are back in [`congress`](../realtime-datasets/schema/congress.md)** that had been dropped as repeats, for filings from January 2014 on. They are one member's equal trades in several accounts.
* **Counts and sums per member or company go up,** most for Michael McCaul (7,925 more rows) and Ro Khanna (2,087 more).
* **The `seid` is left blank where it is not certain.** 5.6% of the rows have none, before 0.7%. 5,864 rows lost theirs, 5,730 of them read from scanned filings, and 178 rows have another company now.
* **The chamber comes from the House Clerk's own list.** It changed on 2,173 rows.
* **New filings came in too:** 3,039 trades filed from 18 to 22 December 2026. 2,929 of them are in filings of one member on one day and go back to 2019.
* **Do not drop equal rows yourself.** The source does not say which account a trade belongs to, so separate trades can look the same.

### **Corrected history: bankruptcy**

**Live since: 2026-12-24**

The whole history of [`bankruptcy`](../realtime-datasets/schema/bankruptcy.md), [`bankruptcy/shapleys`](../realtime-datasets/schema/bankruptcy-shapleys.md) and [`bankruptcy/description`](../realtime-datasets/schema/bankruptcy-description.md) was built again. Column names and types stay the same. Numbers you saved before this date will differ.

* **Every score knows only its past.** Each year is scored by models fitted only on failures and survivals that were known before it. Before, models fitted on all history scored it, so they had seen the failures they were scored on.
* **Months before 2001 have no score,** because no model could know them.
* **More companies:** 1,871,339 rows and 17,058 names, against 1,840,715 and 14,464. A company no longer needs 24 months of history to be in. Blank-cheque companies (SPACs) are among them and hold many of the highest scores.
* **Later splits are out.** Prices, volumes and share counts are those of the month. Before, they were adjusted for splits that came later.
* **Blank stays blank.** Before, gaps in the filings were filled, about half of them with a later number.
* **`probability_convolution` and `probability_encoder` are empty.** They were fitted once on all history and cannot be fitted on the past alone. `probability` is now the average of the other two models.
* **`probability_fundamental` and `sans_market` are filled for every scored month.** Before, they ended in September 2025.
* **The label in `bankruptcy/description` is empty while its 24 months are running.**
* **Withdrawn, because they came from the old model:** `bankruptcy/daily`, `bankruptcy/versions` and `bankruptcy/shapleys/tickers`, and all charts except `line`, `shapley`, `stack`, `box`, `waterfall` and `compare`. A call answers with the reason (status 410). Use `bankruptcy` and `bankruptcy/shapleys`.
* **What the ranking is worth** is now [on the page](../realtime-datasets/equity-datasets/bankruptcy-predictions.md#how-good-is-the-ranking).

### **Corrected history: factor regressions**

**Live since: 2026-12-24**

[`factors/coefficients`](../realtime-datasets/schema/factors-coefficients.md), [`factors/standard_errors`](../realtime-datasets/schema/factors-standard_errors.md), [`factors/t_statistics`](../realtime-datasets/schema/factors-t_statistics.md) and [`factors/model_metrics`](../realtime-datasets/schema/factors-model_metrics.md) were built again on the corrected scores. Column names and types stay the same.

* **Each column holds the factor it is named after.** Before, the names in the first three tables were one place off.
* **A factor return is one that somebody could have earned.** Companies are sorted by their scores of the Friday before. Before, they were sorted by the scores of the end of the same week.
* **The fit uses the last 156 weeks, three years.** Before, it used 36 weeks for up to 26 numbers, which left the loadings mostly noise.
* **Errors and t-statistics are those of the fit.** Before, they were a rule of thumb.
* **Fewer rows:** 7,482,229 rows of 16,844 companies, from 7 January 2000. Before, there were 8,764,882 rows of 20,221 tickers. A company needs a return in at least 104 of the 156 weeks, so its first row comes later.

### **Corrected history: asset allocation**

**Live since: 2026-12-24**

The history of [`allocation/all`](../realtime-datasets/schema/allocation-all.md) and [`allocation/returns`](../realtime-datasets/schema/allocation-returns.md) was made anew. Column names, types and units stay the same.

* **Each month comes from models trained on earlier months only,** with [small exceptions](../realtime-datasets/economic-datasets/asset-rotation.md#what-to-know-before-you-use-it). Before, one model was trained on all months and then described those same months.
* **The tables get shorter,** because no model could have been trained before that. `allocation/all` starts in May 1986 and has 583 rows, before 901. `allocation/returns` starts in December 1985 and has 588, before 906.
* **The months that stay have other values.** The new scores correlate 0.02 to 0.34 with those served until now.
* **The same answer on every machine.** The figures served before depended a little on the computer they were made on.
* **The new history shows no gain that an investor could have earned.** The page of the dataset has the figures.
* **The past stays as it is from run to run.** The 96 forecast rows do not: do not use them as a forecast.

### **Economic indicators: gaps filled from earlier months only**

**Live since: 2026-12-24**

* **[`macro/features`](../realtime-datasets/schema/macro-features.md):** gaps are now filled from earlier months only. Before, a filled month was guessed from values on both sides of it. 76,819 filled cells have a new value, by 0.05 standard deviations on average.
* **Published numbers are unchanged,** 139,972 cells. They are now exactly FRED's latest revised figures; before, rounding put them off by at most 1 in 100,000.
* **7,059 cells before a series' first value are now empty.** Before, they held a filled value.

### **Corrected history: short selling**

**Live since: 2026-12-23**

The whole history was built again. Column names stay the same. Numbers you saved before this date will differ. "Before" always means the data served until that day.

[`short/over_shorted`](../realtime-datasets/schema/short-over_shorted.md), [`short/maker`](../realtime-datasets/schema/short-maker.md) and [`short/volume`](../realtime-datasets/schema/short-volume.md)

* **`short_percentage` is now the share of all shares outstanding that is sold short:** 0.05 is 5%. Before, it held a rank from 0 to 1.
* **`days_to_cover` is now short interest divided by daily volume.** Before, it was upside down.
* **The short interest of the right company.** 0.48% of the rows (655 tickers) held the short interest of another company, mostly after mergers or where a symbol was used again. Corrected. Which company a figure belongs to is confirmed by FINRA's own files since 29 December 2017; before that date it is not.
* **Units of the day.** Shares and volumes are those of the day. Before, they were restated for later splits. For 119 companies the price vendor had also raised the volume before a spin-off or a special dividend (Abbott before 2013: 2.1 times). That is taken out again.
* **`over_shorted`, `over_shorted_chg` and `short_prediction` come from a model fitted on earlier weeks only, live since 2026-12-24.** On 23 December 2026 the three columns were empty. Before that day, the model had seen the whole history. The score says whether a company is shorted more than usual for a company like this. It does not predict returns or short squeezes.
* **Blank means unknown.** Before, an unknown share count was written as 0.
* **`short/volume` counts the same venues in every week since 2011:** the NYSE group and FINRA's off-exchange facilities. Before, FINRA's venues ended in June 2023 and the level fell by about 70%. Cboe's venues are left out, because its free files end there.
* **A symbol that changed hands:** each day's volume goes to the company that held the symbol on that day.

### **Corrected history: accounting, ratios and factors**

**Live since: 2026-12-23**

The whole history was built again. Column names and types stay the same. Numbers you saved before this date will differ. "Before" always means the data served until that day.

[`accounting/weekly`](../realtime-datasets/schema/accounting-weekly.md)

* **What was filed, not a straight line.** Each week shows the newest filing the company had made by that Friday. Before, the weeks between two filings already moved towards the next one, which nobody could know yet.
* **Blank where the filing does not state a number.** Before, the table showed 0 or a filled-in number.
* **`cash_operating_profit` has a corrected formula:** operating cash flow + income tax + interest expense + research and development expense. The old one left out the cost of revenue and counted depreciation twice, so it was far too high: the new value is 79% lower at the median. Walmart in the week of 8 November 2024: $14.3 billion, before $147.7 billion.
* **`total_operating_net_income` now takes off the cost of revenue.** `net_income_excluding_discontinued` and `operating_accruals` were built on the old number and are corrected too.
* **`comprehensive_net_income` now adds the change in other comprehensive income.** Before, it was the same number as net income.
* **`total_nonoperating_assets` is now cash and investments.** Before, it held long-term operating assets. With `total_operating_assets` it now adds up to total assets.
* **`dividends_total`** is now in the reporting currency.
* **A late company has missing weeks:** its rows stop 13 weeks after its next report was due and come back when it files. Before, those weeks were filled.
* **More rows:** 9,162,270 for 17,936 tickers. Before, there were 8,529,644 for 17,121.

[`ratios/normal`](../realtime-datasets/schema/ratios-normal.md) and [`ratios/relative`](../realtime-datasets/schema/ratios-relative.md)

* **Income and cash flow cover a year.** Before, they covered one quarter: the P/E was typically 3.8 times too high and the return on equity about 4 times too low (medians, where both are positive).
* **Dividends paid are now a positive number.** `income_dividend_payout_ratio`, `rough_dividend_payout_ratio` and `dividends_cfo_ratio` change their sign: before, a company with profits that paid dividends showed a negative ratio.
* **Three ratios have a new meaning:** `cash_flow_reinvestment_ratio` counts capital expenditure as spending, `cash_flow_to_price_ratio` takes it off instead of adding it, and `equity_net_payout_yield` is dividends plus share buybacks minus share issues. Before, the last one was dividends minus net income.
* **Blank instead of a stand-in** where a ratio cannot be calculated. Before, it showed 0 or a very large number.
* **Averages:** return on assets, equity and invested capital, and asset turnover, divide by the mean of the last four quarter-ends.
* **`ratios/relative` ranks price, volume and per-share amounts as traded on the day.** Before, it ranked them after adjusting for later splits, so a rank could simply show who split later.

[`factors/accounting`](../realtime-datasets/schema/factors-accounting.md) and [`factors/comprehensive`](../realtime-datasets/schema/factors-comprehensive.md)

* **`solvency` is turned round:** a high score now means little debt, as its description says.
* **`illiquidity`:** a high score now means hard to trade. Before, it mixed a small spread and a small price impact, which are signs of easy trading, with low turnover.
* **`value`:** a loss now counts as expensive. Before, it counted as cheap.
* **`dividend_yield`** now ranks dividends. Before, it was a copy of `price_volatility`.
* **`low_depreciation_growth`, `current_liquidity` and `low_rnd`** now use their own inputs. Before, each held those of another score.
* **Blank where the input is unknown.** Before, the score was 50 or the company's own median over all years, later ones included.
* **Not yet replaced, do not use:** `factors/coefficients`, `factors/standard_errors`, `factors/t_statistics` and `factors/model_metrics` still use the old method and the old scores. In the first three the columns are one place off.

### **Corrected history: corporate risk**

**Live since: 2026-12-23**

The whole history was built again. Column names and types stay the same. Numbers you saved before this date will differ. **15 columns now run the other way.** If you use one of them, turn your signal round.

* **[`corprisk/accounting`](../realtime-datasets/schema/corprisk-accounting.md), 2 columns:** `oshaughnessy_1` and `oshaughnessy_2`. High now means expensive or indebted (1) and expensive or unprofitable (2), as in `oshaughnessy_3`. Before, cheap companies scored high, and debt lowered the risk.
* **[`corprisk/events`](../realtime-datasets/schema/corprisk-events.md), 13 columns:** `assetacquisitioncompletion`, `definitiveagreement`, `ethicsamendments`, `financialexhibits`, `operationsresults`, `regfddisclosure`, `securitiesactupdate`, `securityholdermodifications`, `shareholdernominations`, `acquisitions`, `mergers`, `spinoffs` and `split`. High now means many of these events, 0 means none. Before, high meant few. They still lower the overall event risk.

**Old and new numbers have little in common.** Their rank correlation within a week is 0.60 on average for the accounting scores, 0.30 for the event scores and 0.42 for the overall `risk`. For `misstatement` it is 0.03: treat it as a new column. (80 Fridays from 2006 to 2025, companies in both.)

Also changed:

* **Every score is a place within its own week,** made from what was filed by then. Before, it was a place among all years, so new data moved old scores.
* **Blank means unknown.** Before, a gap was filled from a later filing or with a middle value.
* **0 in an event column means none.** Before, a company without that event got the average of its sector. Blank now means that the kind did not exist yet.
* **A loss counts as the most expensive.** Before, a loss gave a negative P/E, which ranked next to the lowest ones.
* **A changed number counts from the filing one year later,** when the company shows the old quarter again. Before, it counted from the old quarter itself.
* **Fewer rows** in all tables but `corprisk/events`. Preferred shares, second share classes and other listings that file nothing themselves are out, and so are the weeks before a company's first known figure.
* **What the scores say about failure** is now [on the page](../realtime-datasets/equity-datasets/risk-indicators.md#what-the-scores-say-about-failure), next to five simple measures.

### **Corrected history: Turing risk index**

**Live since: 2026-12-23**

The values of [`risks`](../realtime-datasets/schema/risks.md), `risks/market`, `risks/business` and `risks/politics` change on every date. Column names, types and dates stay the same.

* **The scale uses the past alone.** Each row is placed on a scale made from the trend and range up to its own day. Before, the scale came from the whole history, so 1998 already knew 2008 and 2020. The late 1990s and the years 2001 and 2002 now score higher.
* **A figure enters on the day it came out,** where an archive has that day, otherwise on its publisher's usual day. It stays until the next one. Before, the days between two releases already moved towards the next one.
* **Five columns hold what had been posted by each day:** `ADS_BUSINESS_NEG`, `CFNAI_FNEG`, `WEI_NEG`, `CFSEC_NEG` and `GLOBAL_POLICY_UNC_M`. Their sources work out the whole past again at every release. Before, all of it was the latest version, which already knew what came later. The [column list](../realtime-datasets/schema/risks.md#before-you-use-it) has the day from which each one holds.
* **The other columns still show today's revised figures.** A past row is not what a reader saw on that day.
* **Blank instead of filler.** A column is blank until its input has five years of its own history. Before, its first value was repeated back to 1960.
* **Two columns have ended** because their public files stopped: `NAIIM_NEG` is blank from 2026-08-29 and `AAII_NEG` from 2026-09-19.
* **`CAPE` was wrong.** It is now built from the number Robert Shiller publishes.
* **`MISERY_INDEX`** now adds inflation to unemployment. Before, it added the level of prices.
* **The publisher's own headline number** replaces an average of several columns in the Federal Reserve and European Commission surveys, bond distress and several uncertainty indexes. You can check each one at its source.
* **`CHINA_POLICY_UNC_M` is a different index,** because the old one stopped in May 2026.
* **The recession and GARCH models** are fitted again each January on what was known by then. Before, they were fitted once on the whole history.

### **Small corrections: congressional trading, complaints, Wikipedia**

**Live since: 2026-12-23**

* [`congress`](../realtime-datasets/schema/congress.md): 657 trades reported between February and September 2025 were in the table twice. Each one is there once now.
* [`complaints/public`](../realtime-datasets/schema/complaints-public.md): 7,616 complaints about 16 small companies stood under a listed company that is not theirs. They are now in [`complaints/private`](../realtime-datasets/schema/complaints-private.md).
* [`wikipedia/views`](../realtime-datasets/schema/wikipedia-views.md): 263,110 rows have the SEID of the right company now. Before, they had that of another one.

### **Corrected history: insider trading**

**Live since: 2026-12-23**

The whole history of [`insider/trading`](../realtime-datasets/schema/insider-trading.md) was built again. Column names, types and weeks stay the same. Numbers you saved before this date will differ. "Before" always means the data served until that day.

* **Past data only.** Every number uses filings and prices up to its Friday, and `flow_prediction` is fitted only on returns that had ended by then. Before, ranks, typical trade sizes and the model were made over the whole history.
* **Prices of the day.** A trade is compared with the closing price of its own day. Before, that price was restated for later splits.
* **One trade counts once.** Amendments that repeat a trade, and joint filers who report the same one, are left out.
* **No filler.** 16 columns, such as `days_to_file`, `holding_period` and `sale_to_purchase_ratio`, held 0.5 in every row. They now hold measured ranks.
* **Blank means nothing to compare.** 60 of the 69 value columns can be blank, for example when neither side of a ratio has a trade in the last 52 weeks. Before, no column was ever blank: 0.5 stood there. Drop or fill blanks before you fit a model.
* **Ratios have a new definition:** A / (A + B) where it was A / B, and (A - B) / (|A| + |B|) for the net ones. They are defined when one side is zero. The first one orders companies as A / B did.
* **Weeks without news are gone.** A company without a filing in the last 52 weeks has no row. Before, its last values were repeated. 134,203 rows go and 4,761 come. No company disappears, and 488 new tickers come in.
* **Every row has a SEID.** Before, 34,744 rows had none.
* **Expect other ranks.** Over the rows that both have, the old and the new `flow_prediction` have a rank correlation of 0.55, `market_impact` of 0.66 and `transaction_value` of 0.39.

## The sovai package

### **Sovai 0.3.1**

**Release Date: December 26, 2026**

A small release with repairs only. No function, argument or column is new, and none is gone. Update with `pip install -U sovai`, or `pip install -U "sovai[full]"`.

* **You sign in once per computer.** `sov.token_auth()` and `sov.basic_auth()` save the token in your own settings folder: `~/.config/sovai/credentials`, on Windows `%APPDATA%\sovai\credentials`. Before, they wrote it to a file `.env` in the folder you worked in, where it could end up in a git repository. **Look whether one of your repositories has such a file.** A `.env` you have is still read, and before the new place.
* **`market/prices` and `market/closeadj` no longer give a paper the prices of another one.** For 127 notes, funds and preferred shares without rows of their own, 0.3.0 gives those of another paper of the same issuer, with a warning: `tickers="FNGU"` the Bank of Montreal, `tickers="FMCCJ"` the common share of Freddie Mac. Now you get no rows, and the warning says why. Funds are in `market/fundprices`, `FNGU` too.
* **A former ticker is no longer taken for a fund.** `tickers="HBC"`, the old ticker of HSBC, gives all 6,900 days of HSBC in `market/prices`. 0.3.0 gives none.
* **The analysis tools leave date columns out.** Several datasets have a second date, such as `transaction_date` in `congress` or `decision_date` in `visas/h1b`. 13 tools of 0.3.0 stop with an error there: `distance`, `relative_distance`, `cluster`, `cointegration`, `select_features`, `orthogonalize_features`, `neutralize_features`, `importance`, `feature_importance`, `importance_reorder`, `reduce_dimensions`, `extract_features` and `pca`.
* **Run these four again if your table had a second date:** `anomalies`, `pca_regime_change`, `percentile` and `fractional_difference`. 0.3.0 gives a result without an error, but reads the date as a number.
* **`extract_features` returns the companies in the order of your table.** The order was another one at every call.
* **A SEID in `tickers=` gives what it gives in `seids=`,** also an ID that was merged into another one. 0.3.0 gives no rows for such an ID.
* **A download that is cut off leaves nothing behind.** When a program was stopped while it read a whole dataset, older versions left the file in the temporary folder, up to gigabytes each time. You can delete every `sovai-*.parquet` there while no program is downloading.

Known limits, the same as in 0.3.0

* `extract_features` can stop with a `ShapeError` when a column has one and the same value in every row. This happens on small tables, for example on the `visas/h1b` of `NVDA` or `JPM` since 2024. [How to leave such columns out](../feature-processing/extract-features.md#before-you-use-it).
* In other tables than `market/prices` and `market/closeadj`, most preferred shares and notes still get the rows of the common share of their company.

### **Sovai 0.3.0**

**Release Date: December 24, 2026**

**In short: what changes for a script that works today**

* **Update.** 0.2.88 gives no row, or one, for a company whose ticker changed (FB, UTX, ANTM, XYZ, FISV), and none for any SEID, without an error.
* **`sov.data()` calls stay as they are** and give the same rows, or more where rows were missing. Gaps and unknown tickers now give a warning. A failed download is an error.
* **One thing can stop a script:** an argument that a dataset cannot apply is an error now. 0.2.88 gave all rows, or none. The usual cases are dates on `spending/entities` and `spending/location`, and `tickers=` on macro, risk and market-wide news data. The message is a `ValueError` that names the datasets which take the argument.
* **Plots, reports and tools need `sovai[full]`.** Plain `sovai` is the data alone: about 15 packages instead of 135.
* **`sov.sec_search()` needs one more line:** `pip install 'edgar-tool>=2'`. That program has a licence of its own (GPLv3) and is no longer part of `sovai[full]`.
* **These tools give other numbers, because the old ones were wrong.** Run what depends on them again: `importance`, `select_features`, `orthogonalize_features`, `regime_change`, `pca_regime_change`, `change_point`,
  `weight_optimization` (its `daily_weights` had wrong dates), `signal_evaluator`, `fractional_difference`, `anomalies("global")`, `percentile` of unknown values, `distance(orient="time-series")` when companies start on different dates, and some of its measures.
* **`importance("random_projection")` and `importance("sparse_projection")` raise an error:** they never looked at the data.
* **The heavy tools use 2 processes, not every core.** Give `n_jobs=-1`, or set `SOVAI_N_JOBS`, to have all of them.

What is new

* **Company IDs:** `sov.seid()` turns a ticker, name, CIK, LEI, ISIN, CUSIP or FIGI into a [SEID](seid.md). `sov.entities()`, `sov.subsidiaries()` and `sov.parent()` look companies up. `sov.data(endpoint, seids=[...])` works on every dataset with a `seid` column.
* **Former tickers:** `"FB"` gives all 3,668 days of Meta in `market/prices`. Since June 2025 a fund trades as `FB`. A table that holds the fund too, such as `short/volume`, gives the fund's rows from then on, so ask for `"META"` or the SEID. `"XYZ"` gives 129 congress trades of Block, where 0.2.88 gives 7. Another 5, filed as `SQ` after the change of ticker, have no company ID yet, so only `"SQ"` finds them. `"ALL"` is Allstate; for every company leave `tickers=` out.
* **Dates:** a year or a month means all of it. `end_date="2024"` ended on the first of January. Every dataset has the same type of date, so any two join on `date`.
* **`limit=`** keeps the newest rows on every dataset. It was ignored on most.
* **`senators/transactions`** gives all 11,820 trades. 0.2.88 stops at the newest 5,000 without a word, unless you pass `limit=20000`.
* **`market/fundprices`** has the prices of ETFs, other funds and indexes. `allocation/future` has the forecast months of the [asset rotation](../realtime-datasets/economic-datasets/asset-rotation.md), `allocation/past` the observed ones, and the charts mark the forecasts.
* **Fresh answers:** results are kept for an hour at most, and never across a new version of the data. Before, for 12 hours.
* **Faster:** many days or companies read several times faster, and `full_history=True` on the largest tables takes a third of the time and half the memory.
* **Unknown stays unknown:** no tool, chart or report turns an empty cell into a number, or leaves a company out, without a warning. A company or a day without any known value gets no result from `pca`, `reduce_dimensions`, `distance`, `relative_distance`, `cointegration`, `cluster`, `anomalies`, `extract_features` and `technical_indicators`. Where a tool needs every value, it fills a single gap with the last known value of the company, or else the median of the column, and its help says so.
* **Works again:** `frame.filter(["market_cap > 10b", "debt_ratio < 0.5"])`, `frame.merge_data("market_cap")`, weight optimization on a fresh install, `sov.sec_filing()` with today's edgartools, and every chart and report, each run on live data.
* **Dashboards** never take a port that is in use. They stopped other programs to get it.
* **pandas 2 and 3**, Python 3.10 to 3.13.
* **Licence:** from 0.3.0 the package is under a proprietary licence; the terms are in its `LICENSE` file. Earlier versions keep the licence they were published with.

Check your code

* Without `sovai[full]`, `sov.data()` returns a plain pandas DataFrame. Packages such as seaborn, networkx and s3fs no longer come with `pip install sovai`.
* A rejected token raises an error, and no longer overwrites your `.env`.
* `frame.signal_evaluator()` refuses a signal that is not on a scale from 0 to 100.
* `frame.weight_optimization()` gives lower, honest results: it no longer chooses its settings on the days it is tested on.
* `frame.cointegration()` warns that it is no test for cointegration.
* `frame.filter()` no longer reads conditions in plain words.
* The bankruptcy charts and reports speak of a "Bankruptcy score", not a probability: the order of the companies holds, the percentage does not. Column names stay.
* `sov.plot("earnings/surprise", chart_type="tree")` raises an error that says why: it showed `surprise_probability`, which is no longer calculated. In 0.2.88 it fails with "403 Forbidden". `chart_type="line"` shows the reported surprise.
* `sovai.extensions.pfa_feature_selector` and `sovai.extensions.cum_sum_torch` were unused and are removed.
* `sov.explain()`, `sov.sec_graph()` and `sov.code()` are experimental: a language model writes what they say. The first two need your own key.

### **Sovai 0.2.88**

**Release Date: December 22, 2026**

* **Plots, reports and tools**: the documented `sov.plot`, `sov.report` and DataFrame tools work again, also with pandas 3. Two exceptions: [nowcasting](../time-series/nowcasting-series.md) needs pandas 2, and [weight optimization](../asset-managment/weight-optimization.md) needs an older cvxpy.
* **Memory**: a large read needs about the size of the table, where it needed 2.5 times that. Large whole-table answers are written to disk first.
* **Patents**: the full-text `description` column is left out unless you ask for it with `columns=`.
* **Speed**: DTW distance is exact and about five times faster. Clustering of large companies finishes in under a minute.
* **Install**: `sovai[full]` now brings everything the SEC and feature-extraction tools need.
* **Known errors**: several analysis methods give wrong results in this version, for example feature importance, signal evaluation and weight optimization. Version 0.3.0 repairs them: update, and run what depends on them again.

### **Sovai 0.2.87**

**Release Date: October 8, 2026**

* `accounting/weekly`, `insider/trading` and `clinical/trials` read directly from object storage.

### **Sovai 0.2.86**

**Release Date: October 5, 2026**

* **Storage**: all data is read from our new cloud storage.
* **Discovery**: `sov.datasets()` lists what is served, `sov.schema()` lists the columns.
* **SEID**: government tables can be read by company ID with `by="seid"`. See [SEID](seid.md).
* **Login**: the token is sent in a header, not in the address, and a busy server no longer gives an empty table.

Every release is on [PyPI](https://pypi.org/project/sovai/#history). Releases between 0.2.6 and 0.2.86 have no notes here.

### **Sovai 0.2.6**

**Release Date: April 10, 2024 (BUG FIXES, NEW FUNCTIONALITY)**

* Updated `README.dev.md` with fixes for the auto release action and enhancements to the documentation to improve developer onboarding and usage clarity.
* **License and Setup**: Updated `LICENSE`, `Makefile`, and `requirements.txt` as part of a global refactor, transitioning dependency management to Poetry and reinforcing the testing framework.
