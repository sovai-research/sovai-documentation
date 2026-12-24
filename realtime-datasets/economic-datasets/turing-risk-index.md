---
description: >-
  A daily index of market, business and political risk, with the series behind it,
  all on the scale of the VIX.
---

# 🏳️ Turing Risk Index

<!-- BEGIN GENERATED: FACTS -->

| Dataset | History | Rows | Tickers | Rows with a SEID |
|---|---|--:|--:|--:|
| [`risks`](../schema/risks.md) | 1960-01-01 to 2026-12-23 | 24,464 | - | - |
| [`risks/market`](../schema/risks-market.md) | 1960-01-01 to 2026-12-23 | 24,464 | - | - |
| [`risks/business`](../schema/risks-business.md) | 1960-01-01 to 2026-12-23 | 24,464 | - | - |
| [`risks/politics`](../schema/risks-politics.md) | 1960-01-01 to 2026-12-23 | 24,464 | - | - |

**History.** A column is blank until its input has five years of its own history: `TURING_RISK` starts in 1965, `POLITICAL_RISK` in October 1990 and `VIX` in 1995.

**Publication lag.** None: the row for a day is served on that day (three exports), with the figures that have entered by then. The next run adds that day's own values.

**Point-in-time.** Partly. The scale and the models of each row use the past alone. A figure enters on the day it came out where an archive has that day, otherwise on its publisher's usual day. Except for five columns the figures are today's revised ones, so a past row is not what a reader saw on that day. (Built again independently from the raw series on 23 December 2026: every column equal on every day.)

**Frequency.** Daily rows. Designed to refresh once a day at 12:00 UTC.

Counted in the served files on 2026-12-23. Since 2026-12-23 there is no automatic refresh: the data is refreshed by hand, so check the last date before you rely on it.

<!-- END GENERATED: FACTS -->

`Tutorials` — [<mark style="color:blue;">`Business, Political, and Market Risk Tutorial`</mark>](https://colab.research.google.com/github/sovai-research/sovai-public/blob/main/notebooks/datasets/Turing%20Risk%20Index.ipynb)

<table data-column-title-hidden data-view="cards"><thead><tr><th>Category</th><th>Details</th></tr></thead><tbody><tr><td>Input Datasets</td><td>54 series: volatility, spreads, surveys and uncertainty indexes.</td></tr><tr><td>Models Used</td><td>Value-at-risk, turbulence and recession models</td></tr><tr><td>Model Outputs</td><td>Market, Business, and Political risk indicators,</td></tr></tbody></table>

## Description

One daily number for overall risk, built from three parts: market, business and political risk. The table also holds the series behind each part.

These are index values, not raw data. Each value shows where a series stood that day in its own history up to that day: 9.14 is the lowest it had been and 82.69 the highest, after its trend up to then is taken out. A column is blank until its input has five years of history.

The scale and the models of each row use the past alone. A figure enters on the day it came out, where ALFRED, the archive of the St. Louis Fed, has that day; otherwise on its publisher's usual day. Five columns show what had been posted by each day. The others show today's revised figures, so a past row is not what a reader saw that day. Several of these indexes were first published years after their first date. The [column list](../schema/risks.md#before-you-use-it) names the five, every column that is revised, and the columns that have real release days.

Use the total from January 1992 on. Before that it rests on few inputs.

## Data Access

#### Retrieving Data

```python
import sovai as sov 
df_risks = sov.data("risks")
```

<figure><img src="../../.gitbook/assets/turing_risk_index_1 (2).png" alt=""><figcaption></figcaption></figure>

Pictures are from 2024 and show the layout, not today's values.

#### Market Risks

Isolating market risk indicators

```python
import sovai as sov
df_market = sov.data("risks/market")
```

#### Business Risks

Isolating business risk indicators

```python
import sovai as sov
df_business = sov.data("risks/business")
```

#### Political Risks

Isolating political risk indicators

```python
import sovai as sov
df_political = sov.data("risks/politics")
```

## Columns

<!-- BEGIN GENERATED: COLUMNS -->

Every column with its type, unit and meaning, what the date means, and when a row is known:

* [`risks`](../schema/risks.md): Turing risk index, all series (60 columns)
* [`risks/market`](../schema/risks-market.md): Market risk (60 columns)
* [`risks/business`](../schema/risks-business.md): Business risk (60 columns)
* [`risks/politics`](../schema/risks-politics.md): Political risk (60 columns)

<!-- END GENERATED: COLUMNS -->

## Computations

#### Custom Aggregates

We can use the inputs to come up with new aggregartes of the original input data, doing that we can come up with new indices. Here I have come up with a few new ones.

```python
df_risks_agg = sov.compute('risk-aggregates', df=df_risks)
```

<figure><img src="../../.gitbook/assets/turing_risk_index_2 (2).png" alt=""><figcaption></figcaption></figure>

| Column                    | Description                                                                       |
| ------------------------- | --------------------------------------------------------------------------------- |
| VOLATILITY\_RISK          | A score calculated from market volatility indicators like ENSEMBLE and VIX.       |
| RECESSION\_PROBABILITY    | An average probability score of recession forecasted at 6, 12, and 24 months.     |
| GEOPOLITICAL\_RISK        | A score summarizing various geopolitical risk indicators.                         |
| DOMESTIC\_POLITICAL\_RISK | A composite score of US-specific political risk indicators.                       |
| BOND\_RISK                | An average score of bond market risks including credit and term spreads.          |
| ECONOMIC\_SENTIMENT       | A sentiment score based on economic indicators such as housing and vehicle sales. |
| INVESTOR\_SENTIMENT       | A score reflecting the sentiment of investors based on surveys.                   |
| CONSUMER\_SENTIMENT       | A score summarizing consumer confidence and economic outlook indicators.          |
| MANUFACTURING\_SENTIMENT  | A sentiment score derived from manufacturing sector surveys.                      |
| SERVICES\_SENTIMENT       | An index reflecting sentiment in the non-manufacturing industries.                |

Blank inputs are left out of these averages, so an average can jump on the day an input starts or stops. Since 2026-09-19 `INVESTOR_SENTIMENT` rests on the ZEW survey alone.

#### Pandas Plots

```python
df_risks[["MARKET_RISK","BUSINESS_RISK","POLITICAL_RISK","TURING_RISK"]].tail(15400).plot()
```

## Use Cases

### Overview

The table describes a wide range of risks across different sectors of the economy and financial markets. Utilizing an extensive collection of time-series data, the database aids investors in navigating the complex landscape of market, business, and political risks.

#### Potential Use Cases

1. **Strategic Investment Decisions**: Investors can use the database to understand the impact of various risks on asset classes, thereby tailoring their investment strategies to mitigate potential downsides or capitalize on emerging opportunities.
2. **Risk Management**: By quantifying and forecasting risk, the database serves as a critical component in the formulation of risk management policies for financial institutions.
3. **Economic Analysis**: Policymakers and economic analysts can leverage the insights to gauge economic health and prepare for potential market shifts caused by political or business developments.

### Key Components

#### Risk Indices

1. **Turing Risk Index**: A composite measure combining Market, Business, and Political Risks to provide an overarching view of the risk environment.
2. **Market Risk Score**: Evaluates the potential volatility and the downside risk within global markets using advanced statistical models.
3. **Business Risk Score**: Aggregates various measures of business conditions, sector sentiment, and economic indicators.
4. **Political Risk Score**: Measures the level of uncertainty in domestic and international policy-making spheres.

### Technical Use Cases

#### Market Dynamics

**Rolling Correlation**: Pinpoint emerging risks by monitoring the evolving correlations among key risk indices, useful for adjusting asset allocations.

#### Volatility Forecasting

**Rolling Standard Deviation**: Use trends in risk volatility to inform timing for investment decisions and risk hedging strategies.

#### Risk-Return Relationship

**Concurrent Correlation**: Apply insights from the risk-return interplay to refine predictive models for asset pricing and strategic investment planning.

#### Stock Risk Profiling

**Beta Distributions**: Leverage beta scores to align investment choices with risk profiles, potentially aiding in the construction of bespoke investment solutions.

#### Predictive Analytics

**Causal Analysis & Risk Forecasting**: Incorporate statistical significance testing and advanced forecasting methods to predict market movements and inform proactive risk management.

#### Trend Analysis

**Heatmap Visualization & Historical Comparison**: Utilize visual trend analysis and historical parallels to anticipate shifts in the risk environment and adapt investment strategies accordingly.

***
