# Day 5 · Lab 08 evidence notes

## Identity

2026-12-03 (Riyadh), Colab CPU 2026.07, Python 3.12.13, Java 17, Spark 3.5.8, course commit `e5d3d6977e9ae159b2df23e6d41625fd1029131f`. MASAR_SMALL_V1 manifest SHA-256: `20a7e45bed2980b9394c10e8532da3b9f40f614366bb2df26a88610253e768e3`. Selected release `0c039f9c2b304233acffd65a322381e1`.

## What ran

The Lab 08 notebook cell read the pinned release, executed the Spark SQL BI query, checked the historical AI inputs and future-label states, and exported each product to CSV. The saved report records the eight CSV paths, row counts and SHA-256 hashes. I checked their readback and file hashes.

## Product grains and evidence

| Product | What one row represents | Rows | Export |
|---|---|---:|---|
| `gold.zone_hourly_demand` | One city proxy and observed UTC trip-start hour | 75 | [CSV](../results/day05/day01_bronze_oqw7py05/reports/serving/be08448af43141368bc2513d7eca5403/gold_zone_hourly_demand.csv) |
| `gold.driver_daily` | One driver and local trip-start date | 18 | [CSV](../results/day05/day01_bronze_oqw7py05/reports/serving/be08448af43141368bc2513d7eca5403/gold_driver_daily.csv) |
| `bi.dim_zone` | One city proxy | 3 | [CSV](../results/day05/day01_bronze_oqw7py05/reports/serving/be08448af43141368bc2513d7eca5403/bi_dim_zone.csv) |
| `bi.dim_driver` | One driver | 6 | [CSV](../results/day05/day01_bronze_oqw7py05/reports/serving/be08448af43141368bc2513d7eca5403/bi_dim_driver.csv) |
| `bi.dim_date` | One observed local date | 3 | [CSV](../results/day05/day01_bronze_oqw7py05/reports/serving/be08448af43141368bc2513d7eca5403/bi_dim_date.csv) |
| `bi.fact_trips` | One trip ID | 75 | [CSV](../results/day05/day01_bronze_oqw7py05/reports/serving/be08448af43141368bc2513d7eca5403/bi_fact_trips.csv) |
| `ai.zone_hourly_features` | One city proxy, decision cutoff, and prediction hour | 3 | [CSV](../results/day05/day01_bronze_oqw7py05/reports/serving/be08448af43141368bc2513d7eca5403/ai_zone_hourly_features.csv) |
| `ai.zone_hourly_labels` | One city proxy and prediction hour | 3 | [CSV](../results/day05/day01_bronze_oqw7py05/reports/serving/be08448af43141368bc2513d7eca5403/ai_zone_hourly_labels.csv) |

[Serving report](../results/day05/day01_bronze_oqw7py05/reports/day05_serving_latest.json) · [BI query](../../day05/sql/bi_zone_summary.sql) · [Product contracts](../../day05/DATA_PRODUCTS.md)

## BI reconciliation

| City proxy | Trips | Fare total (SAR) |
|---|---:|---:|
| `Z_DAMMAM` | 25 | 670.40 |
| `Z_JEDDAH` | 25 | 625.20 |
| `Z_RIYADH` | 25 | 585.00 |
| **Total** | **75** | **1,880.60** |

The fact table retains one row per trip. GPS events are counted by trip before the join, which keeps fares at trip grain. The fact event counts sum to 217, and trips with no recorded events remain in the fact.

## AI features and labels

The three feature rows use decision cutoff `2026-06-04T03:05:00Z` and prediction hour `2026-06-04T04:00:00Z`. The feature window uses trips completed during the preceding 24 hours whose source revisions were available by the cutoff. For `Z_DAMMAM`, the run recorded 8 completed trips and a historical average duration of 1470.00 seconds.

The model-input allowlist is `zone_key`, `completed_trips_24h`, `avg_duration_seconds_24h`, `history_available`. The separate label export has three rows with `UNOBSERVED` status and empty target values. A zero would represent an observed count of zero. These are time-aligned example data products for a possible model.

## Decision and next step

Use the saved contracts for CSV types, nulls and units. Keep the eight exports, selected release manifest, and full handoff together with the executed notebook. The consumer checks cover local Spark SQL and historical feature preparation.
