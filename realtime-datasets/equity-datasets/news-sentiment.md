---
description: >-
  Daily news measures per company since 2017, and news sentiment for 106 themes
  since 2016.
icon: newspaper
---

# News Sentiment

<!-- BEGIN GENERATED: FACTS -->

{% hint style="danger" %}
**Do not use the per-company news figures until they are rebuilt.** Most articles are filed under the wrong company. We checked 14 days between June 2017 and December 2026, 9.9 million article counts in all: about 5 of every 100 belong to the company they are filed under, and no more than about 8 in 100 can. Example: on 3 July 2018 A.P. Moller-Maersk (`AMKAF`) shows 11,276 articles; our corrected matching finds 28. The others are mostly stories from the news agency AP. Counts, sentiment and tone per company are averages over those articles, so they are wrong too. The figures also miss companies: on the same days about 4 in 10 of the companies really named in the news have no row at all. A rebuild with a corrected matching rule is prepared. The three tables by theme are not affected.
{% endhint %}

{% hint style="danger" %}
**Do not compare counts or averages across 19 June 2026.** Another source and method begin on that day, and the file changes. All article counts together are 80,021 on 18 June and 868,649 on 19 June. Amazon goes from 6 to 915 articles a day, Microsoft from 60 to 635 (average of the 90 days before and of all days since). 226 companies with news on at least 30 of the 90 days before have no rows after 18 June. Only days from 19 June 2026 on can be compared with each other. The days from 20 September 2024 to 18 June 2026 are also thin: a typical one covers about 3,300 companies, against 10,100 before and 16,700 after. 88 of them are fuller, and 15 June to 1 July 2025 is missing, because GDELT, the source, has no files for these 17 days. 14 June and 2 July 2025 are incomplete for the same reason (72 and 87 of the 96 files). Treat these days as missing, not as days without news. Also missing are 25 and 26 February 2017, 29 August 2017 and 10, 12 and 13 April 2018. Some of the largest companies have no rows at all before 19 June 2026: Prologis (`PLD`), Equinix (`EQIX`), American Tower (`AMT`), Simon Property (`SPG`), and Meta and Elevance under their present tickers (until then they are under `FB` and `ANTM`).
{% endhint %}

| Dataset | History | Rows | Tickers | Rows with a SEID |
|---|---|--:|--:|--:|
| [`news/daily`](../schema/news-daily.md) | 2017-01-01 to 2026-12-20 | 32,781,560 | 39,153 | 87.5% |
| [`news/sentiment`](../schema/news-sentiment.md) | 2017-01-01 to 2026-12-20 | 32,781,560 | 39,153 | 87.5% |
| [`news/tone`](../schema/news-tone.md) | 2017-01-01 to 2026-12-20 | 32,781,560 | 39,153 | 87.5% |
| [`news/positive`](../schema/news-positive.md) | 2017-01-01 to 2026-12-20 | 32,781,560 | 39,153 | 87.5% |
| [`news/negative`](../schema/news-negative.md) | 2017-01-01 to 2026-12-20 | 32,781,560 | 39,153 | 87.5% |
| [`news/polarity`](../schema/news-polarity.md) | 2017-01-01 to 2026-12-20 | 32,781,560 | 39,153 | 87.5% |
| [`news/activeness`](../schema/news-activeness.md) | 2017-01-01 to 2026-12-20 | 32,781,560 | 39,153 | 87.5% |
| [`news/magnitude`](../schema/news-magnitude.md) | 2017-01-01 to 2026-12-20 | 32,781,560 | 39,153 | 87.5% |
| [`news/pronouns`](../schema/news-pronouns.md) | 2017-01-01 to 2026-12-20 | 32,781,560 | 39,153 | 87.5% |
| [`news/article_count`](../schema/news-article_count.md) | 2017-01-01 to 2026-12-20 | 32,781,560 | 39,153 | 87.5% |
| [`news/word_count`](../schema/news-word_count.md) | 2017-01-01 to 2026-12-20 | 32,781,560 | 39,153 | 87.5% |
| [`news/match_quality`](../schema/news-match_quality.md) | 2017-01-01 to 2026-12-20 | 32,781,560 | 39,153 | 87.5% |
| [`news/within_article`](../schema/news-within_article.md) | 2017-01-01 to 2026-12-20 | 32,781,560 | 39,153 | 87.5% |
| [`news/relevance`](../schema/news-relevance.md) | 2017-01-01 to 2026-12-20 | 32,781,560 | 39,153 | 87.5% |
| [`news/associated_people`](../schema/news-associated_people.md) | 2017-01-01 to 2026-12-20 | 32,781,560 | 39,153 | 87.5% |
| [`news/associated_companies`](../schema/news-associated_companies.md) | 2017-01-01 to 2026-12-20 | 32,781,560 | 39,153 | 87.5% |
| [`news/sentiment_score`](../schema/news-sentiment_score.md) | 2016-07-01 to 2026-12-20 | 42,075 | - | - |
| [`news/polarity_score`](../schema/news-polarity_score.md) | 2016-07-01 to 2026-12-20 | 42,075 | - | - |
| [`news/topic_probability`](../schema/news-topic_probability.md) | 2016-07-01 to 2026-12-20 | 42,075 | - | - |

**Publication lag.** 1 day (two exports).

**Point-in-time.** Partly. A row uses only the articles of its day, which are complete the next day, but the history to 18 June 2026 was made with an older method and is thin from 20 September 2024. (Read from the pipeline code, not tested.)

**Frequency.** Daily, including weekends. Designed to refresh once a day.

Counted in the served files on 2026-12-23. Since 2026-12-23 there is no automatic refresh: the data is refreshed by hand, so check the last date before you rely on it.

<!-- END GENERATED: FACTS -->

`Tutorials` are the best documentation — [<mark style="color:blue;">`News Sentiment Analysis Tutorial`</mark>](https://colab.research.google.com/github/sovai-research/sovai-public/blob/main/notebooks/datasets/News.ipynb)

<table data-column-title-hidden data-view="cards"><thead><tr><th>Category</th><th>Details</th></tr></thead><tbody><tr><td><strong>Input Datasets</strong></td><td>News Scrapers, Public Event Data</td></tr><tr><td><strong>Models Used</strong></td><td>Company-name matching</td></tr><tr><td><strong>Model Outputs</strong></td><td>Sentiment Scores</td></tr></tbody></table>

## Description

This dataset provides comprehensive news sentiment analysis, offering ticker-matched and theme-matched data on various aspects of news coverage.

It covers sentiment, tone, polarity, relevance and article count. Values for a company are averages over the articles matched to it that day.

**Most companies have no row before their first trading day.** For most companies that went public after January 2017, earlier articles are not counted. For some, mostly foreign companies, they are, so rows can start before the shares traded in the United States. Do not read the first row as the listing date.

**In total, article counts are far lower than in the file served before.** The old file counted many articles for companies they do not name, and these false matches are gone. Some companies have more than before, because the old file missed them.

**Do not join old and new counts into one series.** If you saved figures from the old file, replace them for all days. Every day has been matched again.

**How we checked the company links.** We compared the served file with the links of a corrected rule on the same days, and allowed for what that rule misses. The corrected rule was itself checked on 6,800 mentions that language models labelled without seeing its answers: 93.4% of its links are right, and it finds 84.6% of the mentions. For days since 19 June 2026 the served links could also be scored directly: 4.7% are right, and they cover 39% of the mentions. All labellers are models of one family, so their agreement overstates certainty.

## Data Access

#### Sentiment Data - All Companies

The examples start after 18 June 2026, because older days cannot be compared with newer ones.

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
df_news = sov.data("news/sentiment", start_date="2026-06-19", tickers=["MSFT","TSLA"])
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
# How closely the name in the article matches the company's name (80 to 100).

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

Pictures are from 2024 and show the layout, not today's values.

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

The two charts per company, `strategy` and `econometric`, are left out until the rebuild: they run across 19 June 2026, where the file changes.

#### Analysis

This one draws the three theme tables, which are not affected.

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
