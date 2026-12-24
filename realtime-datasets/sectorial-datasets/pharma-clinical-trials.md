---
description: >-
  Clinical trials from ClinicalTrials.gov, linked to the companies that sponsor
  them.
icon: prescription
---

# Pharma Clinical Trials

<!-- BEGIN GENERATED: FACTS -->

| Dataset | History | Rows | Tickers | Rows with a SEID |
|---|---|--:|--:|--:|
| [`clinical/trials`](../schema/clinical-trials.md) | 1999-09-17 to 2026-12-18 | 672,669 | 2,849 | 99.2% |

**History.** Register read on 21 December 2026, with updates to 18 December.

**Publication lag.** Half of the trials are public within 7 days of being submitted, 1 in 10 only after 44 days, 1 in 100 after 668 days. They are served at the next export.

**Point-in-time.** Partly. A trial is public from `first_posted_date`, and `success_prediction` stays as it was given. Every other field shows today's version of the record, not the version of that day.

**Frequency.** New and changed studies are picked up once a week, on Friday.

Counted in the served files on 2026-12-23. Since 2026-12-23 there is no automatic refresh: the data is refreshed by hand, so check the last date before you rely on it.

<!-- END GENERATED: FACTS -->

`Tutorials` are the best documentation — [<mark style="color:blue;">`Clinical Trials Tutorial`</mark>](https://colab.research.google.com/github/sovai-research/sovai-public/blob/main/notebooks/datasets/Clinical%20Trials.ipynb)

<table data-column-title-hidden data-view="cards"><thead><tr><th>Category</th><th>Details</th></tr></thead><tbody><tr><td><strong>Input Datasets</strong></td><td>ClinicalTrials.gov study records</td></tr><tr><td><strong>Models Used</strong></td><td>LightGBM</td></tr><tr><td><strong>Model Outputs</strong></td><td>One score: chance that the trial finishes</td></tr></tbody></table>

## Description

One row per trial and sponsor: the registry record (design, phase, conditions, treatments, sites, dates and status), linked to the sponsor's ticker and SEID.

### The score

`success_prediction` is the chance that a trial is completed and not stopped. It does not say whether the drug works.

* **It uses only what was public.** Each trial is scored with a model fitted on 1 January of the year it was registered, on endings that were public by then. A score once given does not change.
* **It is a modest score.** For trials registered from 2008 to 2018 it ranks finished above stopped trials with 0.54 to 0.66, where 0.5 is guessing and 1 is perfect. The success rate of the phase alone gives 0.51 to 0.59. It was better in every year. Measured on whether a trial was stopped within four years.
* **It is blank on 19% of rows:** trials registered before 2008, trials already over when they were registered, and trials without a study type.
* **It reads today's version of the facts a sponsor stated at registration** (phase, design, sponsor and so on). We hold no earlier versions. In our tests later edits did not lean towards the outcome.

`duration_prediction`, `success_composite` and `economic_effect` are blank on every row. From past information alone they said too little to be useful. The columns stay so that existing code keeps working. The actual or planned length is in `study_duration_days`.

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
