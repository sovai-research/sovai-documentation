---
description: >-
  Daily news measures per company since 2017, and news sentiment for 106 themes
  since 2016.
icon: newspaper
---

# News Sentiment

<!-- BEGIN GENERATED: FACTS -->

| Dataset | History | Rows | Tickers | Rows with a SEID |
|---|---|--:|--:|--:|
| [`news/daily`](../schema/news-daily.md) | 2017-01-01 to 2026-12-23 | 12,966,026 | 31,219 | 100% |
| [`news/sentiment`](../schema/news-sentiment.md) | 2017-01-01 to 2026-12-23 | 12,966,026 | 31,219 | 100% |
| [`news/tone`](../schema/news-tone.md) | 2017-01-01 to 2026-12-23 | 12,966,026 | 31,219 | 100% |
| [`news/positive`](../schema/news-positive.md) | 2017-01-01 to 2026-12-23 | 12,966,026 | 31,219 | 100% |
| [`news/negative`](../schema/news-negative.md) | 2017-01-01 to 2026-12-23 | 12,966,026 | 31,219 | 100% |
| [`news/polarity`](../schema/news-polarity.md) | 2017-01-01 to 2026-12-23 | 12,966,026 | 31,219 | 100% |
| [`news/activeness`](../schema/news-activeness.md) | 2017-01-01 to 2026-12-23 | 12,966,026 | 31,219 | 100% |
| [`news/magnitude`](../schema/news-magnitude.md) | 2017-01-01 to 2026-12-23 | 12,966,026 | 31,219 | 100% |
| [`news/pronouns`](../schema/news-pronouns.md) | 2017-01-01 to 2026-12-23 | 12,966,026 | 31,219 | 100% |
| [`news/article_count`](../schema/news-article_count.md) | 2017-01-01 to 2026-12-23 | 12,966,026 | 31,219 | 100% |
| [`news/word_count`](../schema/news-word_count.md) | 2017-01-01 to 2026-12-23 | 12,966,026 | 31,219 | 100% |
| [`news/match_quality`](../schema/news-match_quality.md) | 2017-01-01 to 2026-12-23 | 12,966,026 | 31,219 | 100% |
| [`news/within_article`](../schema/news-within_article.md) | 2017-01-01 to 2026-12-23 | 12,966,026 | 31,219 | 100% |
| [`news/relevance`](../schema/news-relevance.md) | 2017-01-01 to 2026-12-23 | 12,966,026 | 31,219 | 100% |
| [`news/associated_people`](../schema/news-associated_people.md) | 2017-01-01 to 2026-12-23 | 12,966,026 | 31,219 | 100% |
| [`news/associated_companies`](../schema/news-associated_companies.md) | 2017-01-01 to 2026-12-23 | 12,966,026 | 31,219 | 100% |
| [`news/sentiment_score`](../schema/news-sentiment_score.md) | 2016-07-01 to 2026-12-20 | 42,075 | - | - |
| [`news/polarity_score`](../schema/news-polarity_score.md) | 2016-07-01 to 2026-12-20 | 42,075 | - | - |
| [`news/topic_probability`](../schema/news-topic_probability.md) | 2016-07-01 to 2026-12-20 | 42,075 | - | - |

**Publication lag.** 1 day (two exports).

**Point-in-time.** Partly. A row uses only the articles of its day, which are complete the next day, but the table of company names that links them was made in December 2026. (Read from the pipeline code, not tested.)

**Frequency.** Daily, including weekends. Designed to refresh once a day.

Counted in the served files on 2026-12-25. Since 2026-12-23 there is no automatic refresh: the data is refreshed by hand, so check the last date before you rely on it.

<!-- END GENERATED: FACTS -->

`Tutorials` are the best documentation — [<mark style="color:blue;">`News Sentiment Analysis Tutorial`</mark>](https://colab.research.google.com/github/sovai-research/sovai-public/blob/main/notebooks/datasets/News.ipynb)

<table data-column-title-hidden data-view="cards"><thead><tr><th>Category</th><th>Details</th></tr></thead><tbody><tr><td><strong>Input Datasets</strong></td><td>News Scrapers, Public Event Data</td></tr><tr><td><strong>Models Used</strong></td><td>Company-name matching</td></tr><tr><td><strong>Model Outputs</strong></td><td>Sentiment Scores</td></tr></tbody></table>

## Description

This dataset provides comprehensive news sentiment analysis, offering ticker-matched and theme-matched data on various aspects of news coverage.

It covers sentiment, tone, polarity, relevance and article count. Values for a company are averages over the articles matched to it that day.

**Most companies have no row before their first trading day.** For most companies that went public after January 2017, earlier articles are not counted. For some, mostly foreign companies, they are, so rows can start before the shares traded in the United States. Do not read the first row as the listing date.

**In total, article counts are far lower than in the file served before.** The old file counted many articles for companies they do not name, and these false matches are gone. Some companies have more than before, because the old file missed them.

**Do not join old and new counts into one series.** If you saved figures from the old file, replace them for all days. Every day has been matched again.

**How we checked the company links.** On 6,800 mentions that language models labelled without seeing our answers, 93.4% of the links are right, and 84.6% of the mentions are found. All labellers are models of one family, so their agreement overstates certainty. The history served before 25 December 2026 had about 5 right links in 100.

## Data Access

#### Sentiment Data - All Companies

```python
import sovai as sov
sov.data("news/sentiment", start_date="2026-12-01")
```

#### Sentiment Data - Latest Data

```python
import sovai as sov
sov.data("news/sentiment")
```

#### Sentiment Data -Filtered Dataset

```python
import sovai as sov
df_news = sov.data("news/sentiment", start_date="2026-01-01", tickers=["MSFT","TSLA"])
```

As you have done for `sentiment` above you can do for news `tone`, `polarity`, `activeness` etc.

### All Variations

```python
import sovai as sov

# Sentiment Dataset
df_sentiment = sov.data("news/sentiment")
# How positive or negative the articles are, from -1 to 1.

# Tone Dataset
df_tone = sov.data("news/tone")
# Share of positive words minus share of negative words.

# Positive Sentiment Dataset
df_positive = sov.data("news/positive")
# Share of words with a positive tone.

# Negative Sentiment Dataset
df_negative = sov.data("news/negative")
# Share of words with a negative tone.

# Polarity Dataset
df_polarity = sov.data("news/polarity")
# Share of words that carry any tone. How charged the text is, not its direction.

# Match Quality Dataset
df_match = sov.data("news/match_quality")
# How sure the link between the name and the company is (90 to 100).

# Pronouns Dataset
df_pronouns = sov.data("news/pronouns")
# Share of words that are self or group references.

# Activeness Dataset
df_activeness = sov.data("news/activeness")
# Share of active words.

# Associated People Dataset
df_associated_people = sov.data("news/associated_people")
# Average length, in characters, of the list of people named. Not a count.

# Article Count Dataset
df_article_count = sov.data("news/article_count")
# Number of matched mentions of the company.

# Associated Companies Dataset
df_associated_companies = sov.data("news/associated_companies")
# Average length, in characters, of the list of organisations named. Not a count.
```

### Themed Sentiment

**df\_sentiment\_score** = `sov.data("news/sentiment_score")` The day's **sentiment per theme**. Above zero: favorable news about the theme; below zero: unfavorable.

```python
import sovai as sov
df_sentiment_score = sov.data("news/sentiment_score")
```

<figure><img src="../../.gitbook/assets/news_sentiment_1 (2).png" alt=""><figcaption></figcaption></figure>

The first picture is from 26 December 2026. The other one is from 2024 and shows the layout, not today's values.

**df\_polarity\_score** = `sov.data("news/polarity_score")` Sentiment **weighted by trust in the source**: the same score as above with less weight on weak sources. It does not measure how strong an opinion is.

```python
import sovai as sov
df_polarity_score = sov.data("news/polarity_score")
```

**df\_topic** = `sov.data("news/topic_probability")` How much of the day's news is about each theme, **weighted by trust in the source**. Despite the name it is not a probability, and the themes do not add up to 100.

All use various statistical measures (mean, median, etc.) across financial/economic topics over time.

```python
import sovai as sov
df_topic = sov.data("news/topic_probability")
```

### Vizualisations

The two charts per company, `strategy` and `econometric`, are left out: they run across 1 January 2019, where the source changes.

#### Analysis

This one draws the three theme tables.

```python
import sovai as sov

sov.plot("news", chart_type="analysis")
```

<figure><img src="../../.gitbook/assets/news_sentiment_4 (2).png" alt=""><figcaption></figcaption></figure>

## Columns

<!-- BEGIN GENERATED: COLUMNS -->

Every column with its type, unit and meaning, what the date means, and when a row is known:

* [`news/daily`](../schema/news-daily.md): News sentiment and tone, daily by company (18 columns)
* [`news/sentiment`](../schema/news-sentiment.md): News sentiment, daily by company (4 columns)
* [`news/tone`](../schema/news-tone.md): News tone, daily by company (4 columns)
* [`news/positive`](../schema/news-positive.md): News positive words, daily by company (4 columns)
* [`news/negative`](../schema/news-negative.md): News negative words, daily by company (4 columns)
* [`news/polarity`](../schema/news-polarity.md): News polarity, daily by company (4 columns)
* [`news/activeness`](../schema/news-activeness.md): News activeness, daily by company (4 columns)
* [`news/magnitude`](../schema/news-magnitude.md): News emotional magnitude, daily by company (4 columns)
* [`news/pronouns`](../schema/news-pronouns.md): News self and group references, daily by company (4 columns)
* [`news/article_count`](../schema/news-article_count.md): News article count, daily by company (4 columns)
* [`news/word_count`](../schema/news-word_count.md): News word count, daily by company (4 columns)
* [`news/match_quality`](../schema/news-match_quality.md): News match quality, daily by company (4 columns)
* [`news/within_article`](../schema/news-within_article.md): News mentions per article, daily by company (4 columns)
* [`news/relevance`](../schema/news-relevance.md): News relevance, daily by company (4 columns)
* [`news/associated_people`](../schema/news-associated_people.md): People named alongside the company (text length), daily by company (4 columns)
* [`news/associated_companies`](../schema/news-associated_companies.md): Organisations named alongside the company (text length), daily by company (4 columns)
* [`news/sentiment_score`](../schema/news-sentiment_score.md): News sentiment by theme, daily (108 columns)
* [`news/polarity_score`](../schema/news-polarity_score.md): News sentiment by theme, weighted by source trust, daily (108 columns)
* [`news/topic_probability`](../schema/news-topic_probability.md): News attention by theme, daily (108 columns)

<!-- END GENERATED: COLUMNS -->

## Use Case

This dataset provides a comprehensive analysis of various entities (such as companies and individuals) based on their media coverage and associated articles. It's designed to assist investors in understanding the market sentiment, media focus, and the overall perception of entities in which they might be interested. The data is extracted and processed from a wide range of articles, ensuring a broad and in-depth view of each entity.

This dataset is an invaluable resource for investors seeking to gauge public perception, media sentiment, and the prominence of entities in the news. It can be used for:

* Sentiment analysis to understand the market mood.
* Identifying trends in media coverage related to specific entities.
* Assessing the impact of news on stock performance.
* Conducting peer comparison based on media presence and sentiment.

***
