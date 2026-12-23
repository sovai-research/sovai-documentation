---
description: What changed in the sovai package.
---

# ⚒️ Release Notes

### **Sovai 0.3.0**

**Not released yet (checked on December 23, 2026)**

**In short: what changes for a script that works today**

* **Update.** 0.2.88 gives no row, or one, for a company whose ticker changed (FB, UTX, ANTM, XYZ, FISV), and none for any SEID, without an error.
* **`sov.data()` calls stay as they are** and give the same rows, or more where rows were missing. Gaps, unknown tickers and ignored arguments now give a warning. A failed download is an error.
* **Plots, reports and tools need `sovai[full]`.** Plain `sovai` is the data alone: 15 packages instead of 135.
* **These tools give other numbers, because the old ones were wrong.** Run what depends on them again: `importance`, `select_features`, `orthogonalize_features`, `regime_change`, `pca_regime_change`, `change_point`,
  `weight_optimization` (its `daily_weights` had wrong dates), `signal_evaluator`, `fractional_difference`, `anomalies("global")`, `percentile` of unknown values, and some measures of `distance`.
* **`importance("random_projection")` and `importance("sparse_projection")` raise an error:** they never looked at the data.
* **The heavy tools use 2 processes, not every core.** Give `n_jobs=-1`, or set `SOVAI_N_JOBS`, to have all of them.

What is new

* **Company IDs:** `sov.seid()` turns a ticker, name, CIK, LEI, ISIN, CUSIP or FIGI into a [SEID](seid.md). `sov.entities()`, `sov.subsidiaries()` and `sov.parent()` look companies up. `sov.data(endpoint, seids=[...])` works on every dataset with a `seid` column.
* **Former tickers:** `"FB"` gives the whole history of Meta, and `"SQ"` and `"XYZ"` both that of Block. `"ALL"` is Allstate; for every company leave `tickers=` out.
* **Dates:** a year or a month means all of it. `end_date="2024"` ended on the first of January. Every dataset has the same type of date, so any two join on `date`.
* **`limit=`** keeps the newest rows on every dataset. It was ignored on most.
* **`market/fundprices`** has the prices of ETFs, other funds and indexes. `allocation/future` has the forecast months of the [asset rotation](../realtime-datasets/economic-datasets/asset-rotation.md), `allocation/past` the observed ones, and the charts mark the forecasts.
* **Fresh answers:** results are kept for an hour at most, and never across a new version of the data. Before, for 12 hours.
* **Faster:** many days or companies read several times faster, and `full_history=True` on the largest tables takes a third of the time and half the memory.
* **Unknown stays unknown:** no tool, chart or report turns an empty cell into a number, or leaves a company out, without a warning.
* **Works again:** `frame.filter(["market_cap > 10b", "debt_ratio < 0.5"])`, `frame.merge_data("market_cap")`, weight optimization on a fresh install, and every chart and report, each run on live data.
* **pandas 2 and 3**, Python 3.10 to 3.13.

Check your code

* Without `sovai[full]`, `sov.data()` returns a plain pandas DataFrame. Packages such as seaborn, networkx and s3fs no longer come with `pip install sovai`.
* A rejected token raises an error, and no longer overwrites your `.env`.
* `frame.signal_evaluator()` refuses a signal that is not on a scale from 0 to 100.
* `frame.weight_optimization()` gives lower, honest results: it no longer chooses its settings on the days it is tested on.
* `frame.cointegration()` warns that it is no test for cointegration.
* `frame.filter()` no longer reads conditions in plain words.
* `sov.explain()`, `sov.sec_graph()` and `sov.code()` are experimental: a language model writes what they say. The first two need your own key.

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
