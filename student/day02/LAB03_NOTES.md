# Lab 03 · ELT and trusted Silver

The notebook restored the verified Day 1 Bronze tables. Spark standardized city labels, cast fares to decimal values, parsed timestamps into UTC, and kept the local trip date in Asia/Riyadh. Staging preserved 144 trip receipts, 6 drivers, and 216 GPS events. Driver key and relationship checks ran before the trip-to-driver join. The pipeline checks for conflicting business values at the same revision before keeping one record per trip ID.

| Scenario | Bronze receipts | Silver trips |
|---|---:|---:|
| Base | 144 | 72 |
| Transform rerun | 144 | 72 |
| New late batch | 147 | 75 |
| Same-batch retry | 147 | 75 |
| Late data redelivered | 150 | 75 |

The same-batch retry left Bronze at 147 receipts. The newly identified delivery raised Bronze to 150 receipts. The Silver business digest was identical across the late batch and both retries. The final fare total was SAR 1875.60. The local business dates and counts were 2026-06-01 (27), 2026-06-02 (24), 2026-06-03 (24). Filtering on a trip’s occurrence date would miss a historical trip delivered today. The supplied dbt model looks back on its ingestion timestamp.

dbt ran against a separate copy of the original Bronze snapshots. The four phases returned 72, 72, 75, and 75 trips. The runtime generated a catalog covering 6 models and 3 sources. The dbt command report records the premerge tests, source freshness, full builds and documentation. In the models, `source()` binds the Bronze source tables and `ref()` binds dependencies between staging, candidates, Silver, and the city/day mart. GPS events have their own branch so three events per trip cannot multiply fares.

[Staging checks](../results/day02/day01_bronze_oqw7py05/reports/day02_staging_latest.json) · [Silver scenario report](../results/day02/day01_bronze_oqw7py05/reports/day02_silver.json) · [Final Silver readback](../results/day02/day01_bronze_oqw7py05/reports/day02_expected_vs_actual.json) · [dbt run and catalog report](../results/day02/dbt_validation_0vprr7ln/reports/dbt_attempt.json)
