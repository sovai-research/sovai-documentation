---
description: >-
  The government spending data provides comprehensive information about
  government contracts, transactions, product specifications, entity details,
  locations, competition, and compensation.
icon: file-signature
---

# Government Contracts

<!-- BEGIN GENERATED: FACTS -->

{% hint style="warning" %}
**Contract spending is incomplete.** Only one action per award and fiscal year is kept, so a year holds 28% to 43% of the dollars that the agencies report, and a single month without other gaps 12% to 76%. From 7 May to 30 September 2024 and from 8 to 30 September 2025 half or more of the usual actions are missing, and from 5 to 15 August and 16 to 30 September 2024 there are none. From 3 September 2026 on the days are thin too: the Defense Department publishes 90 days late. The newest action is from 4 November 2026. Do not add up amounts as total spending.
{% endhint %}

| Dataset | History | Rows | Tickers | Rows with a SEID |
|---|---|--:|--:|--:|
| [`spending/awards`](../schema/spending-awards.md) | 2007-10-01 to 2026-11-04 | 71,246,514 | 7,506 | 97.1% |
| [`spending/transactions`](../schema/spending-transactions.md) | 2007-10-01 to 2026-11-04 | 78,716,955 | 7,517 | 96.9% |
| [`spending/contracts`](../schema/spending-contracts.md) | 2007-10-01 to 2026-11-04 | 78,716,955 | 7,517 | 96.9% |
| [`spending/product`](../schema/spending-product.md) | 2007-10-01 to 2026-11-04 | 78,716,955 | 7,517 | 96.9% |
| [`spending/entities`](../schema/spending-entities.md) | no date | 2,747,965 | 7,506 | 90.5% |
| [`spending/location`](../schema/spending-location.md) | 2007-10-01 to 2026-11-04 | 78,701,394 | 7,508 | 96.9% |
| [`spending/competition`](../schema/spending-competition.md) | 2007-10-01 to 2026-11-04 | 78,716,955 | 7,517 | 96.9% |
| [`spending/compensation`](../schema/spending-compensation.md) | 2007-10-01 to 2026-11-04 | 78,716,955 | 7,517 | 96.9% |

**Publication lag.** About 70% of the contract actions are the Defense Department's, and they come 90 days late. When a month ends, about 28% of its actions are public, one month later 30%, two months later 32%, three months later 98%. For the other agencies alone it is 91% when the month ends. Derived from each record's first-report day and the 90-day Defense rule. The newest action was 22 days old at the last export with new data, on 26 November 2026.

**Point-in-time.** Partly. Rows are dated on the day the contract was signed, not the day it became public, and that day is not stored.

**Frequency.** Built to refresh weekly. The source itself moves about once a month, so most weekly runs bring little.

Counted in the served files on 2026-12-23. Since 2026-12-23 there is no automatic refresh: the data is refreshed by hand, so check the last date before you rely on it.

<!-- END GENERATED: FACTS -->

`Tutorials` are the best documentation — [<mark style="color:blue;">`Government Contracts Tutorial`</mark>](https://colab.research.google.com/github/sovai-research/sovai-public/blob/main/notebooks/datasets/Government%20Spending.ipynb)

<table data-column-title-hidden data-view="cards"><thead><tr><th>Category</th><th>Details</th></tr></thead><tbody><tr><td><strong>Input Datasets</strong></td><td>Governmental Filings</td></tr><tr><td><strong>Models Used</strong></td><td>Parsing, Regex, Entity Recognition</td></tr><tr><td><strong>Model Outputs</strong></td><td>Standardized Contracts</td></tr></tbody></table>

## Description

This dataset provides comprehensive information about government contracts, including details on transactions, product specifications, entities, locations, competition, and compensation.

It offers investors valuable insights into companies' relationships with government agencies, allowing for risk assessment, comparative analysis, and informed decision-making in the context of government spending and contracts.

## Data Access

#### Contracts Data

Data about contract award details, potential total value, federal action obligations, performance duration, and recipient details.

```python
import sovai as sov
df_contracts = sov.data("spending/contracts", tickers=["MSFT","TSLA"])
```

<figure><img src="../../.gitbook/assets/government_contracts_1 (2).png" alt=""><figcaption></figcaption></figure>

Pictures are from 2024 and show the layout, not today's values.

#### Transactions Data:

The data includes information about individual transactions related to contracts, such as federal action obligations, transaction descriptions, and last modified dates.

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

Data about the entities involved in contracts, such as recipient unique identifiers, recipient names, parent company details, and matching information with other datasets like Bloomberg.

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
df_compensation = sov.data("spending/compensation")
```

## Columns

<!-- BEGIN GENERATED: COLUMNS -->

Every column with its type, unit and meaning, what the date means, and when a row is known:

* [`spending/awards`](../schema/spending-awards.md): Government contract awards (24 columns)
* [`spending/transactions`](../schema/spending-transactions.md): Government contract actions (9 columns)
* [`spending/contracts`](../schema/spending-contracts.md): Government contract terms (13 columns)
* [`spending/product`](../schema/spending-product.md): Government contract products (12 columns)
* [`spending/entities`](../schema/spending-entities.md): Government contract recipients (10 columns)
* [`spending/location`](../schema/spending-location.md): Government contract locations (19 columns)
* [`spending/competition`](../schema/spending-competition.md): Government contract competition (8 columns)
* [`spending/compensation`](../schema/spending-compensation.md): Pay of contractors' top officers (17 columns)

<!-- END GENERATED: COLUMNS -->

## Use Cases

* **Revenue exposure**: see how much of a company's business comes from the government, and which agencies pay it.
* **New awards**: follow award dates and amounts by company or by agency.
* **Competition**: see how many offers a contract drew.
* **Private suppliers**: `seid` identifies contractors that are not listed, so you can follow them by name change and owner.

***
