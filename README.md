# AWS Stock Data Pipeline

A cloud data pipeline built with AWS to process and analyze stock market data 
without relying on local servers.

## What it does

Takes stock price data from a local PostgreSQL database, uploads it to AWS S3, 
transforms it with Glue ETL, and makes it queryable with Athena SQL — all 
running in the cloud.

## Architecture

```
PostgreSQL (local)
↓
CSV export
↓
S3 raw/                  → stores raw stock_prices.csv
↓
AWS Glue Crawler         → detects schema automatically
↓
AWS Glue ETL job         → renames columns, outputs Parquet
↓
S3 processed/            → clean Parquet files land here
↓
AWS Athena               → SQL queries directly on S3
```

## AWS Services used

| Service | Purpose |
|---------|---------|
| S3 | Data lake storage (raw + processed) |
| Glue Crawler | Auto-detects CSV schema |
| Glue ETL | Transforms and cleans data |
| Athena | Serverless SQL on S3 |
| IAM | Access control and permissions |

## Files

| File | Description |
|------|-------------|
| `stock-etl-job.py` | Glue ETL script |
| `athena_queries/stock_summary.sql` | Stock summary query by ticker |

## Sample Athena query result

| Ticker | Days | Avg Close | Max | Min |
|--------|------|-----------|-----|-----|
| AAPL | 118 | $265.24 | $285.92 | $246.47 |
| AMZN | 118 | $226.00 | $254.00 | $198.79 |
| GOOGL | 118 | $309.39 | $343.45 | $267.11 |
| MSFT | 118 | $443.01 | $539.83 | $356.77 |

## What I learned

- How S3 works as a data lake with raw and processed layers
- The difference between Glue Crawler and Glue ETL
- Why Parquet is better than CSV for analytics
- How Athena queries S3 directly without a database server
- IAM roles and permissions — who can access what
