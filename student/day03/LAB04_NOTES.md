# Day 3 · Lab 04 evidence notes

## Identity

- Run date: 2026-12-01 (Riyadh). Course commit: `e5d3d6977e9ae159b2df23e6d41625fd1029131f`.
- Google Colab CPU runtime 2026.07, Python 3.12.13, Java 17 and Spark 3.5.8.
- Dataset: MASAR_SMALL_V1. Manifest SHA-256: `20a7e45bed2980b9394c10e8532da3b9f40f614366bb2df26a88610253e768e3`.

## What ran

I restored the Day 2 handoff in `day03/STUDENT.ipynb` and ran Lab 04a (transactions and corrections) and Lab 04b (maintenance and recovery).

## Evidence and interpretation

| Check | Observation |
|---|---|
| Approved correction | Source revision 2 changed `SYN_T0001` from SAR 18.00 to SAR 23.00. Silver still held 75 rows with one row per `trip_id`, and fares totaled SAR 1880.60. |
| Delta history | Time travel read the earlier Delta version 1 with the SAR 18.00 fare. The correction was recorded in version 2. |
| Rejected write | A batch with one valid row and one negative-fare row failed the constraint on a copy. The committed version, schema and business content stayed the same. |
| Schema | The unexpected surcharge column was rejected first. An explicit `mergeSchema` write succeeded on the copy, giving 75 rows and 74 null surcharges. The one populated surcharge was SAR 2.00. |
| Compaction | `OPTIMIZE` changed the copy from 4 to 1 files and 28486 to 12739 bytes. Business content matched. |
| Recovery | The copy went from 75 to 74 to 75 rows. RESTORE created version 2 and recovered the original business digest. |
| Cleanup preview | VACUUM ran in dry-run mode with 168 hours of retention. It deleted 0 files. |

[Transaction report](../results/day03/day01_bronze_oqw7py05/reports/day03_transactions.json) · [Maintenance report](../results/day03/day01_bronze_oqw7py05/reports/day03_maintenance_latest.json)

## Rerun and recovery

The correction, its exact replay, and the stale replay all had business digest `1321d375742d806a1f0fef82be9e2862af04f5d18f3a976792a6b1d9aa1b4383`. The older revision was ignored. The same revision with a different fare was rejected before MERGE. Comparing business digests keeps the check independent of timestamps and physical file names.

## Decision and next step

Use `trip_id` as the merge key and update an existing trip only with a higher approved `source_revision`. Source revision orders versions of a single business record. Delta version identifies a commit for the whole table. This run used one writer and local Delta tables, so it gives no evidence about concurrent writers or compaction speed. Keep the corrected Silver state in the Day 3 handoff for Day 4.
