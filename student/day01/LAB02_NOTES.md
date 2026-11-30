# Lab 02 · Cost and equivalent scans

**Run:** 29 November 2026 in the same Colab CPU session and Bronze workspace as [Lab 01](LAB01_NOTES.md). The two labs used the same source manifest and notebook revision.

The cost model returned 1,460 TU for always-on compute and 185 TU for scheduled compute at two work hours per day. Increasing active time to 23.75 hours reversed the choice. [Assumptions, break-even and decision](../DECISIONS.md)

For the scan, Spark used the trip CSV and Delta version 0. Version 1 has 144 receipts following replay, so it would double the input size and fare total. The two equivalent scans each returned 72 fares and SAR 1,794.60. Four repetitions per input gave medians of 0.148 s for CSV and 0.971 s for Delta. Each round collected the result and checked it. The plans show CSV and Parquet scans feeding equivalent aggregates. Timings varied across rounds even when the business result stayed the same.

[Measurements and limits](../BENCHMARKS.md) · [Actual scan report](../results/day01/day01_bronze_oqw7py05/reports/benchmark.json) · [Cost model output](../results/day01/day01_bronze_oqw7py05/reports/cost_model_result.json)
