# Governance evidence

## Dataset and ownership

`data/masar-small-v1` supplies synthetic trips, drivers, and GPS events for learning ingestion, quality, traceability, and controlled downstream use. Permitted use is the course exercise and review. The analyst documents all roles here. In a deployed design, the data owner approves purpose and access, the operator investigates failed runs, the steward maintains quality rules and reviews changes with the owner, and consumers choose the approved snapshot for analysis.

## Lineage and access

**Events.** The producer sent the original source lines into topic `masar-day04-971b0c37ad41413cb2630498fee0d2da`, keeping source hashes and acknowledgments:

| Source | Acknowledgments | SHA-256 |
|---|---:|---|
| `gps.ndjson` | 216 | `5f9c4c39558681d3cec62189721e95526d7c61f757851a9ef1e2d8c1fc2af288` |
| `gps_replay.ndjson` | 2 | `0a1cfa80c4aaf6f48beb08a97677f50da670f71b9e592c0a9a02431a31f65a89` |
| `gps_late.ndjson` | 1 | `511de48578a8caf7ce5613c150ca052a069bbadd1e4ea444cc6cc5136ffa1d91` |

Receipts linked to `(topic, partition, offset)` in `mini_lakehouse/bronze/gps_stream/971b0c37ad41413cb2630498fee0d2da` and checkpoint `checkpoints/day04/gps_971b0c37ad41413cb2630498fee0d2da`. A batch read of those receipts created `mini_lakehouse/silver/gps_events_day04/971b0c37ad41413cb2630498fee0d2da` with one row per event ID. [Streaming evidence](results/day04/day01_bronze_oqw7py05/reports/day04_stream_latest.json)

**Trips.** Corrected Day 3 Silver fed isolated candidate `mini_lakehouse/staging/day04_quality/1ff909bc70554323993ca43c21f53657`. GX and `MASAR_QUALITY_V1` blocked it and recorded defects at `mini_lakehouse/quarantine/day04/1ff909bc70554323993ca43c21f53657`. A new candidate passed revalidation and was read back from `mini_lakehouse/silver/validated_day04/1ff909bc70554323993ca43c21f53657`, the approved trip input for Day 5. [Quality evidence](results/day04/day01_bronze_oqw7py05/reports/day04_quality_latest.json)

**Access design.** Operators and stewards would investigate detailed raw identifiers and quarantine. Consumers would read approved outputs. A BI consumer would use aggregate tables without raw GPS or receipt identifiers. The lab implements a loopback-only broker, fixed inputs, isolated run paths, validation, quarantine, and traceable reports. Authentication, TLS, and user- or row-level access controls belong to the deployment design.

## Quality and retention

The failed 82-row candidate and seven reasons are retained for diagnosis. Only the separately revalidated 75-trip snapshot is approved. Keep the synthetic sources and handoffs through assessment and the organizer's review period. The broker's 168-hour retention setting belongs to the exercise and is separate from Delta version retention. The handoff preserves Delta data and logs, reports, GX Data Docs, and Spark checkpoints. It does not transfer the broker's data volume.

For training cleanup after the review period, the owner would confirm what can be removed, the operator would identify expired project copies and their backups, and the steward would record the decision and verify the cleanup. A real deployment would need its own approved privacy and retention rules. [Lab monitoring](day04/LAB06_NOTES.md)
