---
description: >-
  Clinical trials from ClinicalTrials.gov, linked to the companies that sponsor
  them.
icon: prescription
---

# Pharma Clinical Trials

<!-- BEGIN GENERATED: FACTS -->

{% hint style="danger" %}
**Do not use `success_prediction`, `success_composite` and `duration_prediction` as forecasts.** The model was given the trial's current status, the reason it stopped and whether results are posted, so it has seen the outcome: `success_prediction` is 0.63 on average for completed trials, 0.18 for terminated and 0.13 for withdrawn ones (measured 2026-12-23). `economic_effect` is no better than chance. Corrected scores, made only from what was known when a trial was registered, are being prepared. The facts of the trials (sponsor, phase, dates, conditions, SEID) are not affected.
{% endhint %}

| Dataset | History | Rows | Tickers | Rows with a SEID |
|---|---|--:|--:|--:|
| [`clinical/trials`](../schema/clinical-trials.md) | 1999-09-17 to 2026-12-18 | 672,669 | 2,849 | 99.2% |

**History.** The table is filed by week, under its Friday. The newest `date` in a row is 16 December 2026.

**Publication lag.** Half of the trials are public within 7 days of being submitted, 1 in 10 only after 44 days, 1 in 100 after 668 days. They are served at the next export.

**Point-in-time.** Partly. A trial is public from `first_posted_date`, but every other field shows today's version of the record, not the version of that day.

**Frequency.** New and changed studies are picked up once a week, on Friday.

Counted in the served files on 2026-12-23. Since 2026-12-23 there is no automatic refresh: the data is refreshed by hand, so check the last date before you rely on it.

<!-- END GENERATED: FACTS -->

`Tutorials` are the best documentation — [<mark style="color:blue;">`Clinical Trials Tutorial`</mark>](https://colab.research.google.com/github/sovai-research/sovai-public/blob/main/notebooks/datasets/Clinical%20Trials.ipynb)

<table data-column-title-hidden data-view="cards"><thead><tr><th>Category</th><th>Details</th></tr></thead><tbody><tr><td><strong>Input Datasets</strong></td><td>ClinicalTrials.gov study records</td></tr><tr><td><strong>Models Used</strong></td><td>LightGBM</td></tr><tr><td><strong>Model Outputs</strong></td><td>Four score columns, not for use as forecasts</td></tr></tbody></table>

## Description

One row per trial and sponsor: the registry record (design, phase, conditions, treatments, sites, dates and status), linked to the sponsor's ticker and SEID.

Four columns hold model scores that have seen the outcome of the trials. Do not use them as forecasts: see the box at the top.

## Data Access

#### All Trials

```python
import sovai as sov
df_clinical = sov.data("clinical/trials", full_history=True)
```

With package 0.2.88 this gives the trials of companies listed in the US today, 110,553 of the 672,669 rows. Read by dates to have every sponsor, or by ticker: `tickers=["PRIVATE"]` for private companies, `tickers=["GOV"]` for universities, hospitals and governments.

<figure><img src="../../.gitbook/assets/phrama_clinical_trials_2 (2).png" alt=""><figcaption></figcaption></figure>

Pictures are from 2024 and show the layout, not today's values.

### Accessing Specific Tickers

You can also retrieve data for specific tickers. For example:

```python
import sovai as sov
df_pfizer = sov.data("clinical/trials", tickers=["PFE"])
```

## Columns

<!-- BEGIN GENERATED: COLUMNS -->

Every column with its type, unit and meaning, what the date means, and when a row is known:

* [`clinical/trials`](../schema/clinical-trials.md): Clinical trials (78 columns)

<!-- END GENERATED: COLUMNS -->

## Use Cases

* **Pipeline tracking**: follow a sponsor's trials by phase, condition and status.
* **Calendar**: list trials by primary completion date. For unfinished trials it is the sponsor's newest plan.
* **Private sponsors**: `seid` identifies sponsors that are not listed, so you can follow them too.
