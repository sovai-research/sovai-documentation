# API Overview

Every public function of the `sovai` package, with its arguments and what it returns. The pages describe version 0.3.1. `sov.data()`, the company identifiers and the sign-in come with `pip install sovai`; plots, reports, tools and the methods on tables need `sovai[full]`.

## Core API

| Function                                                        | Description                             |
| --------------------------------------------------------------- | --------------------------------------- |
| [`sov.data()`](data.md)       | Read any of the served datasets         |
| [`sov.datasets()`, `sov.schema()`](sovai.md) | List the datasets and their columns |
| [`sov.seid()`, `sov.entities()`](identifiers.md) | Look companies up |
| [`sov.plot()`](plots.md)      | Generate pre-built visualizations       |
| [`sov.report()`](reports.md)  | Generate analytical reports             |
| [`sov.compute()`](compute.md) | Run computations on data                |
| [`sov.explain()`](tools.md)   | Experimental: a language model explains a chart or a table, with your own key |

## Authentication

| Function                                                              | Description                      |
| --------------------------------------------------------------------- | -------------------------------- |
| [`sov.token_auth()`](token-auth.md) | Authenticate with API token      |
| [`sov.basic_auth()`](basic-auth.md) | Authenticate with email/password |
| [`sov.read_key()`](api-config.md)   | Read the token from a `.env` file |

## Extensions

The [Extensions](extensions/README.md) module adds analytics methods directly to DataFrames: anomaly detection, clustering, feature extraction, signal evaluation, and more.

## Plot Library

The [Plot Library](plots-1/README.md) contains 50+ pre-built chart types organized by dataset category.
