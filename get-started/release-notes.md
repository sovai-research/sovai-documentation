---
description: What changed in the data and in the sovai package.
---

# ⚒️ Release Notes

## Data

### **The owner on the day of the row: contracts, visas, patents, trials, complaints and lobbying**

**Live since: date to be filled in on the day of publication**

For 165 businesses that changed hands, `ticker` and `seid` now follow the owner on the day of the row. Column names and types stay the same.
[Who owns a row](owners.md) has the rules.

* **Before, a row carried one company for all years.** Contracts of Hu-Friedy from 2015 to 2026 all stood under STERIS, which owned it from June 2021 to May 2024. Now its rows
  stand under Cantel Medical from October 2019, under STERIS from June 2021, and under no listed company before and after.
* **More rows have the ticker `PRIVATE`.** Of the 257,269 contract awards of these businesses, 204,829 have a listed owner, before 257,203. In the other years a private company or a fund owned
  the business, or the owner is not known. In visas and patents more rows have a listed owner than before.
* **You can look the reason up** when there is no owner.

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
