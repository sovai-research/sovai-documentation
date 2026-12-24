# API Overview

Complete API reference for the SovAI Python SDK, auto-generated from source code.

This section contains auto-generated API documentation for the `sovai` Python SDK.

Every public function, class, and module is documented with its signature, parameters, return types, and docstring.

## Core API

| Function                                                        | Description                             |
| --------------------------------------------------------------- | --------------------------------------- |
| [`sov.data()`](data.md)       | Read any of the served datasets         |
| [`sov.datasets()`, `sov.schema()`](sovai.md) | List the datasets and their columns |
| [`sov.seid()`, `sov.entities()`](identifiers.md) | Look companies up (from 0.3.0, not released yet) |
| [`sov.plot()`](plots.md)      | Generate pre-built visualizations       |
| [`sov.report()`](reports.md)  | Generate analytical reports             |
| [`sov.compute()`](compute.md) | Run computations on data                |
| [`sov.explain()`](tools.md)   | AI-powered chart and table explanations |

## Authentication

| Function                                                              | Description                      |
| --------------------------------------------------------------------- | -------------------------------- |
| [`sov.token_auth()`](token-auth.md) | Authenticate with API token      |
| [`sov.basic_auth()`](basic-auth.md) | Authenticate with email/password |
| [`sov.read_key()`](api-config.md)   | Read token from .env file        |

## Extensions

The [Extensions](extensions/README.md) module adds analytics methods directly to DataFrames: anomaly detection, clustering, feature extraction, signal evaluation, and more.

## Plot Library

The [Plot Library](plots-1/README.md) contains 50+ pre-built chart types organized by dataset category.
