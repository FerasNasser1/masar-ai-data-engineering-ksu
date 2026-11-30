# Lab 01 · Bronze ingestion and replay

**Run:** 29 November 2026, Google Colab CPU, Python 3.12.13, Java 17, PySpark 3.5.8, Delta 3.3.3. [Notebook code at execution](https://github.com/FerasNasser1/masar-ai-data-engineering-ksu/commit/4a346e7782d44e72deb6b12dd5022a9f12f2ef69)

The source manifest SHA-256 was `20a7e45bed2980b9394c10e8532da3b9f40f614366bb2df26a88610253e768e3`. The source check validated all ten manifest entries. The base trip CSV has 6 distinct driver IDs and 72 distinct trip IDs. One driver can make several trips, so the business key is `trip_id`.

| Feed | Source rows | Bronze receipts after replay | Business grain |
|---|---:|---:|---|
| Trips | 72 | 144 | One journey per trip ID |
| Drivers | 6 | 6 | One driver per driver ID |
| GPS | 216 | 216 | One observation per event ID |

The first batch wrote version 0 of the trip table. Replaying the same file under a second batch appended version 1. Spark read both versions, confirmed each batch’s payload matches the source, and verified the Delta logs and data files. Trip `SYN_T0001` appeared in both batches with the same filename and SHA-256 but different batch IDs and ingestion times. Those two rows explain one trip’s delivery history.

| Data-quality concern | What this run showed |
|---|---|
| City labels split a group | Observed. Ten labels change under trimming and title case, including four copies of `" riyadh "`. Bronze retained the original text. |
| GPS events refer to missing trips | Possible with late deliveries. The source check found zero unmatched events in this fixture. |
| A malformed location reaches downstream processing | Possible with future inputs. The source check found zero invalid coordinates. |
| Revenue is counted twice after replay | The replay occurred. Summing both batches would count each fare twice. Day 2 will apply a business-key rule. |

[Source profile](../results/day01/day01_bronze_oqw7py05/reports/source_inspection.json) · [Bronze counts, batch digests and file hashes](../results/day01/day01_bronze_oqw7py05/reports/bronze.json) · [Runtime](../results/day01/runtime_preflight.json)
