# CSV and Delta scan measurements

The question was how long Spark took to count rows, count non-null fares and sum decimal fares over the same 72 source trips. The Delta read used version 0. The current version includes a second delivery. The program compared all original columns via a digest and reconciled both aggregates against independent decimal arithmetic.

| Source | Four elapsed times (seconds) | Median | Min–max |
|---|---|---:|---:|
| CSV | 0.237, 0.158, 0.137, 0.113 | 0.148 s | 0.113–0.237 s |
| Delta v0 | 1.501, 0.930, 1.011, 0.932 | 0.971 s | 0.930–1.501 s |

Both produced **72 rows, 72 non-null fares and SAR 1,794.60**. The CSV plan scanned the fare column from CSV. The Delta plan scanned the Parquet files selected by its snapshot. Both cast the fare to decimal and performed partial and final aggregations.

The Colab CPU run used Spark 3.5.8 and Delta 3.3.3, one warm-up per source and four timed rounds with the first source alternating. Each sample includes constructing the query, planning, executing and collecting it. Startup and ingestion fall outside the timer. Spark did not explicitly cache the frames. OS, JVM and metadata caches could remain warm. CSV had the lower median here. Four repeats on 72 rows cannot predict a production ranking, distributed throughput or cloud cost.

[Full precision and execution order](results/day01/day01_bronze_oqw7py05/reports/benchmark.json) · [CSV plan](results/day01/day01_bronze_oqw7py05/reports/plans/csv.txt) · [Delta plan](results/day01/day01_bronze_oqw7py05/reports/plans/delta_v0.txt)
