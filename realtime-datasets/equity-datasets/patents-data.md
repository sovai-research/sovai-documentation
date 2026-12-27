---
icon: brackets-square
---

# Patents Data

<!-- BEGIN GENERATED: FACTS -->

{% hint style="warning" %}
**The number of applications rises for a reason that has nothing to do with the companies.** An application that names no organisation is left out: 1,818,288 of 7,934,187, or 22.9%. That was about 76% in 2005, 49% in 2009, 27% in 2013, 12% in 2015, 6% in 2020 and 4% in 2026 (read in one week of each year). So nearly every company seems to apply for more from year to year. To count over time use `patents/grants`: 7.3% are left out there, about 10% in 2005 and 5% in 2026.
{% endhint %}

{% hint style="warning" %}
**Some patents are not under their owner yet.** About 19,000 documents stand under `PRIVATE` though the organisation was a listed company or belonged to one, such as Michelin, Funai and Epistar. At least 1.3% of the rows stand under a ticker that ended more than a year before the document, such as `DNA1` (Genentech) or `AV1` (Avaya). And a company that was bought later can stand under today's owner for earlier years too: Sprint Spectrum's documents of 2005 to March 2020 are under `TMUS`. `SHERF` returns Sprint Communications, not Sherritt. The documents are all in the table, with the right name in `org_name`: only the owner is missing or not that of the day.
{% endhint %}

| Dataset | History | Rows | Tickers | Rows with a SEID |
|---|---|--:|--:|--:|
| [`patents/applications`](../schema/patents-applications.md) | 2005-01-06 to 2026-12-17 | 6,224,218 | 13,513 | 98.9% |
| [`patents/grants`](../schema/patents-grants.md) | 2005-01-04 to 2026-12-15 | 6,167,744 | 13,485 | 98.8% |

**Publication lag.** 6 days after the grant (one export).

**Point-in-time.** Yes. The date is the day the Patent Office made the grant public; the link to a company follows today's company list.

**Frequency.** The USPTO publishes applications every Thursday and grants every Tuesday. This dataset is refreshed twice a month, on the 8th and the 22nd.

Counted in the served files on 2026-12-27. Since 2026-12-23 there is no automatic refresh: the data is refreshed by hand, so check the last date before you rely on it.

<!-- END GENERATED: FACTS -->

## Patent Data

`Tutorials` are the best documentation — <mark style="color:blue;">`Patent Data Tutorial`</mark>&#x20;

<table data-column-title-hidden data-view="cards"><thead><tr><th>Category</th><th>Details</th></tr></thead><tbody><tr><td><strong>Input Datasets</strong></td><td>US patent office (USPTO) publications, Company Information</td></tr><tr><td><strong>Models Used</strong></td><td>Parsing, Company Name Matching/Mapping</td></tr><tr><td><strong>Model Outputs</strong></td><td>Ticker-Mapped Patent Applications and Grants</td></tr></tbody></table>

## Description

This dataset provides detailed information on patent applications and grants published by the US patent office, matched to listed companies and to private organisations. It includes textual data like titles, abstracts, descriptions, and claims, alongside metadata such as filing/grant dates, IPC classifications, and application/grant IDs.

This data enables analysis of corporate innovation, R\&D activity, technological focus, competitive intelligence, and potential intellectual property value across different companies and sectors.

### Data Access

```python
import sovai as sov

# Access Patent Applications
df_apps = sov.data("patents/applications", tickers=["AAPL", "AMZN"]) # Example tickers

# Access Patent Grants
df_grants = sov.data("patents/grants", tickers=["AAPL", "AMZN"]) # Example tickers
```

Always pass `tickers=`. The full-text `description` column is left out by default because it is most of the data; every other column is returned, and you get `description` by naming it in `columns=` (`ticker` and `date` are always kept):

```python
df_grants = sov.data("patents/grants", tickers=["AAPL"], start_date="2026-01-01",
                     columns=["title", "abstract", "claims", "description"])
```

The full text is large, so ask for a short period. All years of a big filer such as AAPL need 6 GB of memory or more.

#### Accessing Specific Tickers and Dates

You can retrieve data for specific tickers and define date ranges:

```python
# Applications for specific tickers from a start date
df_specific_apps = sov.data("patents/applications",
                            tickers=["000066.SZ", "AMZN", "AAPL"],
                            start_date="2014-11-20") # Example from notebook

# Grants for a specific ticker from a start date
df_specific_grants = sov.data("patents/grants",
                             tickers=["AMZN"],
                             start_date="2014-11-20") # Example from notebook
```

## Columns

<!-- BEGIN GENERATED: COLUMNS -->

Every column with its type, unit and meaning, what the date means, and when a row is known:

* [`patents/applications`](../schema/patents-applications.md): US patent applications (23 columns)
* [`patents/grants`](../schema/patents-grants.md): US patent grants (24 columns)

<!-- END GENERATED: COLUMNS -->

### Use Cases

1. **R\&D Trend Analysis**: Track innovation trends within companies, sectors, or specific technology areas.
2. **Competitive Intelligence**: Monitor competitors' patenting activities to understand their strategic focus and technological advancements.
3. **Innovation Benchmarking**: Compare the volume, quality, and technological focus of patent portfolios across companies.
4. **Technology Landscaping**: Map out key technologies and identify white spaces or crowded areas within a specific domain.
5. **M\&A Due Diligence**: Assess the intellectual property portfolio of potential acquisition targets.
6. **Investment Analysis**: Use patent data as an indicator of a company's innovation potential and future growth prospects.
7. **Litigation Risk Assessment**: Identify potential patent infringement risks by analyzing overlapping claims or technologies.
8. **Identifying Key Inventors/Assignees**: Track prolific inventors or shifts in patent ownership.
9. **Geographic Innovation Analysis**: Analyze where patent activity is concentrated geographically.
10. **Linking Patents to Products**: Understand which patents might underpin key products or services of a company.

This dataset provides a valuable resource for understanding corporate innovation landscapes and intellectual property trends.
