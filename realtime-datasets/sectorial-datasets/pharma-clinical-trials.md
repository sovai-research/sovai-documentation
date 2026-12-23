---
description: >-
  Clinical trials from ClinicalTrials.gov, linked to their sponsors and scored by
  SovAI's models.
icon: prescription
---

# Pharma Clinical Trials

<!-- BEGIN GENERATED: FACTS -->

| Dataset | History | Rows | Tickers | Rows with a SEID |
|---|---|--:|--:|--:|
| [`clinical/trials`](../schema/clinical-trials.md) | 1999-09-17 to 2026-12-18 | 672,669 | 2,849 | 99.2% |

**Publication lag.** Half of the trials are public within 7 days of being submitted, 1 in 10 only after 44 days, 1 in 100 after 668 days. They are served at the next export.

**Point-in-time.** Partly. A trial is public from `first_posted_date`, but every other field shows today's version of the record, not the version of that day.

**Frequency.** New and changed studies are picked up once a week, on Friday.

Counted in the served files on 2026-12-23. Since 2026-12-23 there is no automatic refresh: the data is refreshed by hand, so check the last date before you rely on it.

<!-- END GENERATED: FACTS -->

`Tutorials` are the best documentation — [<mark style="color:blue;">`Clinical Trials Tutorial`</mark>](https://colab.research.google.com/github/sovai-research/sovai-public/blob/main/notebooks/datasets/Clinical%20Trials.ipynb)

<table data-column-title-hidden data-view="cards"><thead><tr><th>Category</th><th>Details</th></tr></thead><tbody><tr><td><strong>Input Datasets</strong></td><td>ClinicalTrials.gov study records</td></tr><tr><td><strong>Models Used</strong></td><td>LightGBM</td></tr><tr><td><strong>Model Outputs</strong></td><td>Success prediction; Expected duration</td></tr></tbody></table>

## Description

One row per trial and sponsor: the registry record (design, phase, conditions, treatments, sites, dates and status), linked to the sponsor's ticker and SEID, with three model scores for success, market effect and duration.

`success_prediction` ranks trials. Read it as a score, not as the chance that a trial succeeds. `clinical/predict` is a short name for the score columns of `clinical/trials`.

## Data Access

#### Prediction Data:

```python
import sovai as sov
df_clinical = sov.data("clinical/predict", full_history=True)
```

<figure><img src="../../.gitbook/assets/phrama_clinical_trials_1 (2).png" alt=""><figcaption></figcaption></figure>

#### Description Data

```python
import sovai as sov
df_clinical = sov.data("clinical/trials", full_history=True)
```

This gives the trials of listed companies, 110,553 of the 672,669 rows. Read by dates to have every sponsor, or by ticker: `tickers=["PRIVATE"]` for private companies, `tickers=["GOV"]` for universities, hospitals and governments.

<figure><img src="../../.gitbook/assets/phrama_clinical_trials_2 (2).png" alt=""><figcaption></figcaption></figure>

### Accessing Specific Tickers

You can also retrieve data for specific tickers. For example:

```python
import sovai as sov
df_pfizer = sov.data("clinical/predict", tickers=["PFE"]) 
```

## Columns

<!-- BEGIN GENERATED: COLUMNS -->

Every column with its type, unit and meaning, what the date means, and when a row is known:

* [`clinical/trials`](../schema/clinical-trials.md): Clinical trials (78 columns)

<!-- END GENERATED: COLUMNS -->

## Use Cases

* **Pipeline tracking**: follow a sponsor's trials by phase, condition and status.
* **Catalysts**: list trials by primary completion date.
* **Screening**: rank trials by the model scores within a phase or condition.
* **Private sponsors**: `seid` identifies sponsors that are not listed, so you can follow them too.
