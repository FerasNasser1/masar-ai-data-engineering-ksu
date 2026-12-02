# Day 4 · Lab 05 evidence notes

## Identity

2026-12-02 (Riyadh), Colab CPU 2026.07, Python 3.12.13, Java 17, Spark 3.5.8, course commit `e5d3d6977e9ae159b2df23e6d41625fd1029131f`. MASAR_SMALL_V1 manifest SHA-256: `20a7e45bed2980b9394c10e8532da3b9f40f614366bb2df26a88610253e768e3`.

## What ran

I restored the Day 3 handoff and ran the broker and Lab 05 cells in `day04/STUDENT.ipynb`. The local broker used topic `masar-day04-971b0c37ad41413cb2630498fee0d2da`. Spark consumed to `mini_lakehouse/bronze/gps_stream/971b0c37ad41413cb2630498fee0d2da` and created the distinct-event snapshot at `mini_lakehouse/silver/gps_events_day04/971b0c37ad41413cb2630498fee0d2da`.

## Evidence and interpretation

| Phase | Message receipts | Distinct event IDs | Query execution ID |
|---|---:|---:|---|
| base | 216 | 216 | `646ee27e-1b41-4a21-b82b-15abc70987f9` |
| restart | 216 | 216 | `f2cfcf1c-cb62-4005-babd-767368c92de9` |
| replay | 218 | 216 | `30394d6a-ff09-4a78-8668-c03bd94e1308` |
| late | 219 | 217 | `a31ee135-f6ca-4c08-ac1d-943abb0b99a1` |

Each receipt is one `(topic, partition, offset)`. Each business event is one `event_id`. The two replayed deliveries added transport receipts. The late message carried a new event ID and an older event time, so it added one business event. Event time describes when the observation happened. The broker timestamp and Spark ingestion time record when the pipeline received and processed the message. The producer acknowledgments and consumed offsets reconciled, and every event linked to a trusted trip.

[Streaming report](../results/day04/day01_bronze_oqw7py05/reports/day04_stream_latest.json) · [Producer receipts and consumer reports](../results/day04/day01_bronze_oqw7py05/reports/day04/971b0c37ad41413cb2630498fee0d2da/)

## Rerun and recovery

The base and restart shared query ID `ef3edbe6-254f-4601-b247-44d382c4def9`, checkpoint `checkpoints/day04/gps_971b0c37ad41413cb2630498fee0d2da`, and raw Delta destination. Their execution IDs differed. The restart appended zero receipts and left the business digest unchanged. The final 217-event snapshot was deduplicated from a batch read of raw Delta.

## Decision and next step

Keep the receipt history and use the distinct-event snapshot downstream so replay does not inflate business volume. For this run the final transport and event counts were 219 and 217, as expected. The checkpoint evidence covers a query restart with the original topic and destination. After runtime loss, restore Day 3 and start a fresh streaming experiment with a new topic and checkpoint.
