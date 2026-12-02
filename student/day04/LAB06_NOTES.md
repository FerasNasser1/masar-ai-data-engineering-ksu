# Day 4 · Lab 06 evidence notes

## Identity

2026-12-02 (Riyadh), Colab CPU 2026.07, Python 3.12.13, Java 17, Spark 3.5.8, course commit `e5d3d6977e9ae159b2df23e6d41625fd1029131f`. MASAR_SMALL_V1 manifest SHA-256: `20a7e45bed2980b9394c10e8532da3b9f40f614366bb2df26a88610253e768e3`. Great Expectations 1.7.0. Quality run `1ff909bc70554323993ca43c21f53657`.

## What ran

The Lab 06 notebook cell validated corrected Day 3 Silver, built an isolated mixed candidate, wrote the rejected rows to quarantine, and validated a new candidate before writing the approved Delta snapshot.

## Evidence and interpretation

| GX phase | Rows | Result | Evidence |
|---|---:|---|---|
| trusted | 75 | Passed | [GX result](../results/day04/day01_bronze_oqw7py05/reports/day04_quality/1ff909bc70554323993ca43c21f53657/gx_trusted/checkpoint_result.json) |
| mixed | 82 | Rejected | [GX result](../results/day04/day01_bronze_oqw7py05/reports/day04_quality/1ff909bc70554323993ca43c21f53657/gx_mixed/checkpoint_result.json) |
| rechecked | 75 | Passed | [GX result](../results/day04/day01_bronze_oqw7py05/reports/day04_quality/1ff909bc70554323993ca43c21f53657/gx_rechecked/checkpoint_result.json) |

The mixed candidate reconciled as **82 = 75 + 7**. Each approved row represents one trip. The failed rows had these recorded reasons:

| Quarantine reason | Rows |
|---|---:|
| `INVALID_CITY` | 1 |
| `INVALID_DISTANCE` | 1 |
| `INVALID_DURATION` | 1 |
| `INVALID_FARE` | 1 |
| `INVALID_TIMESTAMP` | 1 |
| `MISSING_TRIP_ID` | 1 |
| `UNKNOWN_DRIVER` | 1 |

For example, trip `SYN_BAD002` had a fare of SAR -5.00. It failed the non-negative fare rule and was quarantined. A signal for this defect is the count of quarantined rows carrying `INVALID_FARE`. The candidate was blocked even though the other rows met row-level checks.

[Quality report](../results/day04/day01_bronze_oqw7py05/reports/day04_quality_latest.json) · [Quarantine reasons](../results/day04/day01_bronze_oqw7py05/reports/day04_quality/1ff909bc70554323993ca43c21f53657/mixed_policy.json)

## Monitoring observations

- Mixed candidate rejection rate: 7/82 = 8.54%. I counted rows, so multiple failed expectations on one row would still count once.
- At the fixed scenario clock `2026-06-04T03:04:00Z`, source-event age was 33,540 s against a 43,200 s limit, and delivery age was 240 s against a 300 s limit. Both passed. These are fixture-based freshness checks. The Kafka consumer reports carry the runtime progress.
- The approved 12-field business schema and full contents matched corrected Silver. City-share total variation distance was 0.00 against a 0.10 warning threshold. Approved city counts were Dammam 25, Jeddah 25, Riyadh 25.
- Incident record for run `1ff909bc70554323993ca43c21f53657`: trusted validation passed, then the deliberate mixed candidate failed with seven defects under `MASAR_QUALITY_V1`. This was a data-quality failure. The next successful phase was revalidation of the new 75-row candidate.

## Rerun and recovery

The rejected candidate and quarantine stayed available for diagnosis. The separately validated snapshot `mini_lakehouse/silver/validated_day04/1ff909bc70554323993ca43c21f53657` matched the corrected Silver business digest and fare total of SAR 1880.60. The approval applies to that new snapshot, which is the Day 5 input. The handoff retains the three GX Data Docs directories and their assets.
