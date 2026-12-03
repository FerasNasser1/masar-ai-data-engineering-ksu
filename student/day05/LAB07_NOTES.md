# Day 5 · Lab 07 evidence notes

## Identity

2026-12-03 (Riyadh), Colab CPU 2026.07, Python 3.12.13, Java 17, Spark 3.5.8, course commit `e5d3d6977e9ae159b2df23e6d41625fd1029131f`. MASAR_SMALL_V1 manifest SHA-256: `20a7e45bed2980b9394c10e8532da3b9f40f614366bb2df26a88610253e768e3`.

## What ran

I restored the Day 4 handoff and ran the validated serving release and controlled recovery cell in `day05/STUDENT.ipynb`. The two Day 4 inputs were the approved trip and distinct-event Delta snapshots. The release manifest records the input paths, pinned versions, counts and prerequisite report hashes.

## Evidence and interpretation

1. The first complete release, `3b7921c71d6d4c29b2688f60ce76d22f`, contained eight validated products.
2. The injected failure stopped candidate `29a3eed963dc4bfaa82a449a1e72cf26` after writing `gold.zone_hourly_demand`. Its release manifest was absent. The previous pointer stayed byte-for-byte unchanged, and the reader still read the first complete release.
3. The recovered build selected `0c039f9c2b304233acffd65a322381e1` and recorded matching canonical business content for all eight products. The result is eight validated products from a new release ID.

[Recovery report](../results/day05/day01_bronze_oqw7py05/reports/day05_recovery.json) · [Failed candidate report](../results/day05/day01_bronze_oqw7py05/reports/day05_failures/29a3eed963dc4bfaa82a449a1e72cf26.json) · [Selected release manifest](../results/day05/day01_bronze_oqw7py05/mini_lakehouse/serving_releases/0c039f9c2b304233acffd65a322381e1/release.json)

## Rerun and recovery

The reader follows the pointer and rechecks the manifest hash, pinned Delta versions, row counts and business content. This protects the supplied local reader while an incomplete candidate remains available for diagnosis. Each Delta table commits independently. The exercise used one Spark session and a deliberately injected failure.

## Decision and next step

Lab 08 reads the recovered release through the verified pointer. Only complete releases with a manifest and validated readback are candidates for selection.
