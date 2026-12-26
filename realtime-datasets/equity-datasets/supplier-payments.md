---
description: >-
  How fast large UK companies pay their suppliers, and how often they pay late.
icon: file-invoice
---

# Supplier Payments

<!-- BEGIN GENERATED: FACTS -->

| Dataset | History | Rows | Tickers | Rows with a SEID |
|---|---|--:|--:|--:|
| [`payment/practices`](../schema/payment-practices.md) | 2017-11-07 to 2026-12-24 | 117,456 | 1,715 | 55.7% |

**Publication lag.** 2 days after the newest report was filed (one export).

**Point-in-time.** Yes. The date is the filing day, so the report was public that day; the link to a listed owner follows today's knowledge of who owned the company then. (From the register's own filing dates.)

**Frequency.** New reports arrive every working day, most of them in January and July. Refreshed by hand for now.

Counted in the served files on 2026-12-26. Since 2026-12-23 there is no automatic refresh: the data is refreshed by hand, so check the last date before you rely on it.

<!-- END GENERATED: FACTS -->

## Description

Large UK companies must publish twice a year how they pay their suppliers. The government's register shows each report by itself. This dataset joins them: each reporting company is linked to the listed company that owned it on the filing day, so that you can look at a whole group. Foreign owners are included, for example a US company with UK subsidiaries.

It is a record, not a trading signal. We tested whether slow or late payment is followed by lower returns, higher volatility, weaker cash flow or failure, and found no effect we could measure.

## Data Access

#### Filtered Dataset

```python
import sovai as sov
df_pay = sov.data("payment/practices", tickers=["BP", "SHEL"], start_date="2024-01-01")
```

#### One figure for each group and half year

```python
import sovai as sov
df_pay = sov.data("payment/practices", tickers=["BP", "SHEL"], start_date="2024-01-01").reset_index()
last = df_pay.sort_values("revision").drop_duplicates(["company_number", "period_end"], keep="last")
last.groupby(["ticker", "period_end"])[["average_days_to_pay", "pct_not_paid_on_time"]].mean()
```

#### All Data

```python
import sovai as sov
df_pay = sov.data("payment/practices", full_history=True)
```

## Columns

<!-- BEGIN GENERATED: COLUMNS -->

Every column with its type, unit and meaning, what the date means, and when a row is known:

* [`payment/practices`](../schema/payment-practices.md): UK supplier payment reports (30 columns)

<!-- END GENERATED: COLUMNS -->

## Use Cases

* **Compare groups:** which companies pay late, and which use long terms.
* **Supplier and credit work:** see how a customer treats those it owes money to.
* **Governance:** follow whether a company keeps to its own payment terms.

***
