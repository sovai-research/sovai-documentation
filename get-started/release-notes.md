---
description: What changed in the data and in the sovai package.
---

# ⚒️ Release Notes

## Data

### **Corrected history: short selling**

**Live since: date to be filled in on the day of publication**

The whole history was built again. Column names stay the same. Numbers you saved before this date will differ. "Before" always means the data served until that day.

[`short/over_shorted`](../realtime-datasets/schema/short-over_shorted.md), [`short/maker`](../realtime-datasets/schema/short-maker.md) and [`short/volume`](../realtime-datasets/schema/short-volume.md)

* **`short_percentage` is now the share of all shares outstanding that is sold short:** 0.05 is 5%. Before, it held a rank from 0 to 1.
* **`days_to_cover` is now short interest divided by daily volume.** Before, it was upside down.
* **The short interest of the right company.** 0.48% of the rows (655 tickers) held the short interest of another company, mostly after mergers or where a symbol was used again. Corrected. Which company a figure belongs to is confirmed by FINRA's own files since 29 December 2017; before that date it is not.
* **Units of the day.** Shares and volumes are those of the day. Before, they were restated for later splits. For 119 companies the price vendor had also raised the volume before a spin-off or a special dividend (Abbott before 2013: 2.1 times). That is taken out again.
* **`over_shorted`, `over_shorted_chg` and `short_prediction` are empty for now.** Before, their model had seen the whole history, so old scores looked better than they could have been at the time. The new model learns from the past only. Its score comes back when it is steady.
* **Blank means unknown.** Before, an unknown share count was written as 0.
* **`short/volume` counts the same venues in every week since 2011:** the NYSE group and FINRA's off-exchange facilities. Before, FINRA's venues ended in June 2023 and the level fell by about 70%. Cboe's venues are left out, because its free files end there.
* **A symbol that changed hands:** each day's volume goes to the company that held the symbol on that day.

### **Corrected history: accounting, ratios and factors**

**Live since: date to be filled in on the day of publication**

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

[`ratios/normal`](../realtime-datasets/schema/ratios-normal.md) and [`ratios/relative`](../realtime-datasets/schema/ratios-relative.md)

* **Income and cash flow cover a year.** Before, they covered one quarter: the P/E was typically 3.8 times too high and the return on equity about 4 times too low (medians, where both are positive).
* **Dividends paid are now a positive number.** `income_dividend_payout_ratio`, `rough_dividend_payout_ratio` and `dividends_cfo_ratio` change their sign: before, a company with profits that paid dividends showed a negative ratio.
* **Three ratios have a new meaning:** `cash_flow_reinvestment_ratio` counts capital expenditure as spending, `cash_flow_to_price_ratio` takes it off instead of adding it, and `equity_net_payout_yield` is dividends plus share buybacks minus share issues. Before, the last one was dividends minus net income.
* **Blank instead of a stand-in** where a ratio cannot be calculated. Before, it showed 0 or a very large number.
* **Averages:** return on assets, equity and invested capital, and asset turnover, divide by the mean of the last four quarter-ends.
* **`ratios/relative` ranks price, volume and per-share amounts as traded on the day.** Before, it ranked them after adjusting for later splits, so a rank could simply show who split later.

[`factors/accounting`](../realtime-datasets/schema/factors-accounting.md), [`factors/comprehensive`](../realtime-datasets/schema/factors-comprehensive.md) and the factor regressions

* **`solvency` is turned round:** a high score now means little debt, as its description says.
* **`illiquidity`:** a high score now means hard to trade. Before, it mixed a small spread and a small price impact, which are signs of easy trading, with low turnover.
* **`value`:** a loss now counts as expensive. Before, it counted as cheap.
* **`dividend_yield`** now ranks dividends. Before, it was a copy of `price_volatility`.
* **`low_depreciation_growth`, `current_liquidity` and `low_rnd`** now use their own inputs. Before, each held those of another score.
* **Blank where the input is unknown.** Before, the score was 50 or the company's own median over all years, later ones included.
* **`factors/coefficients`, `factors/standard_errors` and `factors/t_statistics`:** each column now holds the factor it is named after. Before, the names were shifted by one. Errors and t-statistics are now those of the regression; before, they were a rule of thumb.
* **The factor regressions now use the last 156 weeks, three years.** Before, they used 36 weeks for up to 26 numbers, which left the loadings mostly noise. A company needs a return in at least 104 of the 156 weeks, so its first row comes later.

## The sovai package

### **Sovai 0.3.0**

**Not released yet (checked on December 23, 2026)**

* **Companies**: `sov.seid()`, `sov.entities()`, `sov.subsidiaries()` and `sov.parent()`. `sov.data(..., seids=[...])` works on every dataset with a `seid` column. See [Company Identifiers](../api-reference/identifiers.md).
* **Complete answers**: a download that fails part of the way raises `DataReadError`, where it used to return the rows it had. Unknown tickers, companies without rows and ignored dates give a `SovaiDataWarning`.
* **Lighter**: `pip install sovai` brings 15 packages instead of 135. Reading many days or companies is several times faster.
* **Full histories**: `full_history=True` on the largest tables takes about a third of the time and half the memory. Distances over dates are much faster, with the same numbers.
* **Charts and reports**: every one was run on live data and repaired. Dashboards open on the company you ask for, and the news and corporate-risk charts work with Plotly 6.
* **Weight optimization**: works again on a fresh install.
* **Filter**: `frame.filter(["market_cap > 10b", "debt_ratio < 0.5"])` and `frame.merge_data("market_cap")` work again.
* **Check your code**: plots, reports and the analysis methods need `sovai[full]`. Without it `sov.data()` returns a plain pandas DataFrame. Packages such as seaborn, networkx and s3fs no longer come with `pip install sovai`. A rejected token raises an error. `frame.filter()` no longer reads conditions in plain words.

### **Sovai 0.2.88**

**Release Date: December 22, 2026**

* **Plots, reports and tools**: the documented `sov.plot`, `sov.report` and DataFrame tools work again, also with pandas 3. Two exceptions: [nowcasting](../time-series/nowcasting-series.md) needs pandas 2, and [weight optimization](../asset-managment/weight-optimization.md) needs an older cvxpy.
* **Memory**: a large read needs about the size of the table, where it needed 2.5 times that. Large whole-table answers are written to disk first.
* **Patents**: the full-text `description` column is left out unless you ask for it with `columns=`.
* **Speed**: DTW distance is exact and about five times faster. Clustering of large companies finishes in under a minute.
* **Install**: `sovai[full]` now brings everything the SEC and feature-extraction tools need.

### **Sovai 0.2.87**

**Release Date: October 8, 2026**

* `accounting/weekly`, `insider/trading` and `clinical/trials` read directly from object storage.

### **Sovai 0.2.86**

**Release Date: October 5, 2026**

* **Storage**: all data is read from Cloudflare R2.
* **Discovery**: `sov.datasets()` lists what is served, `sov.schema()` lists the columns.
* **SEID**: government tables can be read by company ID with `by="seid"`. See [SEID](seid.md).
* **Login**: the token is sent in a header, not in the address, and a busy server no longer gives an empty table.

Every release is on [PyPI](https://pypi.org/project/sovai/#history). Releases between 0.2.6 and 0.2.86 have no notes here.

### **Sovai 0.2.6**

**Release Date: April 10, 2024 (BUG FIXES, NEW FUNCTIONALITY)**

* Updated `README.dev.md` with fixes for the auto release action and enhancements to the documentation to improve developer onboarding and usage clarity.
* **License and Setup**: Updated `LICENSE`, `Makefile`, and `requirements.txt` as part of a global refactor, transitioning dependency management to Poetry and reinforcing the testing framework.
