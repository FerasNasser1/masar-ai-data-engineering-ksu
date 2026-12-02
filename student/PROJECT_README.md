# Masar Mini-Lakehouse

A data engineering project for synthetic transport data. Masar keeps a record of each delivery, builds a trusted trip table, and checks trips and location events before they reach downstream consumers.

**Project by Feras Nasser Alnasser · Days 1–4 complete**  
[Open the executed Day 4 notebook in Colab](https://colab.research.google.com/github/FerasNasser1/masar-ai-data-engineering-ksu/blob/main/day04/STUDENT.ipynb) · [Day 4 evidence index](results/day04/export.json)

## Course credit

Developed as part of **Modern Data Engineering for AI Systems (SDA-DSC-214)**, using course materials by **Meaad Al-Marri**. [SDAIA Academy](https://github.com/SDAIAAcademy) · #SDAIAAcademy

The course labs were executed in Colab. This repository records the measured results from each run and carries the verified state forward through the daily handoffs. [Course repository](https://github.com/almiyead-rgb/masar-ai-data-engineering-ksu) · [Original Masar project](https://github.com/almiyead-rgb/masar-modern-data-engineering)

## Project overview

Masar receives trip and driver files and GPS event messages. A repeated delivery can inflate revenue, a late trip can leave a reporting day incomplete, and a fare correction needs to update the right trip while preserving its history. The pipeline keeps original receipts for traceability and produces typed trip records that can be checked before approval.

The current outputs are **75 approved trips** and **217 distinct GPS events**. These are the inputs for the planned Day 5 Gold, AI, and BI labs.

## Key results

| Day | Lab | Observed result | Evidence |
|---|---|---|---|
| 1 | 01 · Architecture and Bronze | Two deliveries produced **144 trip receipts** for **72 distinct trips**, alongside **6 drivers** and **216 GPS events**. Bronze retained both deliveries and their source provenance. | [Bronze notes](day01/LAB01_NOTES.md) · [Architecture and cost decision](DECISIONS.md) |
| 1 | 02 · Cost and scans | The CSV and Delta version 0 reads each returned **72 fares totaling SAR 1,794.60**. Local median scan times across four repetitions were **0.148 s** for CSV and **0.971 s** for Delta. | [Scan notes](day01/LAB02_NOTES.md) · [Benchmark and plans](BENCHMARKS.md) |
| 2 | 03 · ELT, Silver, and dbt | After late arrivals and replay, **150 Bronze receipts** produced **75 Silver trips totaling SAR 1,875.60**. The four dbt phases returned **72, 72, 75, and 75 rows**. | [Silver notes](day02/LAB03_NOTES.md) · [dbt run](results/day02/dbt_validation_0vprr7ln/reports/dbt_attempt.json) |
| 3 | 04 · Delta reliability | Revision 2 changed trip `SYN_T0001` from **SAR 18.00 to SAR 23.00**. Replay preserved the correction and Silver remained at **75 trips totaling SAR 1,880.60**. Recovery on a copy restored all 75 rows. | [Correction and recovery notes](day03/LAB04_NOTES.md) · [Run evidence](results/day03/) |
| 4 | 05 · Kafka streaming | Kafka delivered **219 message receipts** representing **217 distinct events**. Restarting the Spark query from the same checkpoint added zero receipts. | [Streaming notes](day04/LAB05_NOTES.md) · [Streaming report](results/day04/day01_bronze_oqw7py05/reports/day04_stream_latest.json) |
| 4 | 06 · Quality and governance | Great Expectations rejected the **82-row** mixed candidate. **7 rows** went to quarantine, and a separate validation approved **75 trips totaling SAR 1,880.60**. | [Quality notes](day04/LAB06_NOTES.md) · [Quality report](results/day04/day01_bronze_oqw7py05/reports/day04_quality_latest.json) |

### Day 4 streaming and quality

| Kafka phase | Message receipts | Distinct event IDs |
|---|---:|---:|
| Base delivery | 216 | 216 |
| Checkpoint restart | 216 | 216 |
| Replay | 218 | 216 |
| Late event | 219 | 217 |

The replayed messages kept their original `event_id` values. The late message had a new ID, so it added one event even though its event timestamp was older.

The mixed candidate’s rejection rate was **8.54%**. Quarantine preserved the failed rows and reasons, including the negative fare on `SYN_BAD002`. The newly validated snapshot matched corrected Silver and contained **25 trips in each of Dammam, Jeddah, and Riyadh**. [Monitoring and quarantine decisions](day04/LAB06_NOTES.md)

## Technical pipeline

```mermaid
flowchart TD
    T["Trip and driver files"] --> B["Bronze · delivery receipts"]
    B --> S["Silver · typed trips and approved revisions"]
    B -.-> D["dbt · separate transformations and tests"]
    K["GPS events via Kafka"] --> R["Spark stream · raw receipts and checkpoint"]
    R --> E["Distinct events by event_id"]
    S --> Q["Great Expectations and row policy"]
    Q --> X["Quarantine · failed rows and reasons"]
    Q --> A["Approved trips · new candidate passed"]
    E -.-> G["Day 5 plan · Gold and AI/BI outputs"]
    A -.-> G
```

- **Spark and Delta Lake** run in Colab. Bronze keeps receipt-level provenance. Silver uses `trip_id` to identify a trip and `source_revision` to decide whether a correction applies. Delta table versions support history reads and recovery tests.
- **dbt** ran on separate Bronze snapshots to check transformation logic, tests, freshness, and lineage. The **Kafka** exercise records broker positions for message receipts and uses `event_id` for the distinct-event snapshot.
- **Great Expectations** and the row policy evaluate whole candidates. Failed rows are recorded in quarantine, and the accepted subset must pass a fresh validation before promotion. The full daily state is saved separately in Drive for recovery.

## Repository structure

| Path | What it contains |
|---|---|
| [`data/masar-small-v1/`](../data/masar-small-v1/) | Fixed synthetic inputs and their source manifest |
| [`src/masar/`](../src/masar/) · [`day02/dbt/`](../day02/dbt/) | Shared course implementation and dbt project |
| [`day01/`](../day01/) · [`day02/`](../day02/) · [`day03/`](../day03/) · [`day04/`](../day04/) | Executed notebooks and daily course guides |
| [`student/`](./) | Lab notes, reflections, architecture decisions, benchmark, and governance |
| [`student/results/`](results/) | Small run reports and evidence indexes for GitHub review |

## Quick start

Use **Google Colab CPU** with runtime version **2026.07**. Run the setup cell and check the dependency report before executing the lab cells. Keep the daily handoffs in `MyDrive/Masar_Project/` and run the notebooks in order. [Course setup](../docs/SETUP.md)

| Day | Executed notebook | Starting state | Handoff to save |
|---|---|---|---|
| 1 | [Open in Colab](https://colab.research.google.com/github/FerasNasser1/masar-ai-data-engineering-ksu/blob/main/day01/STUDENT.ipynb) | Fixed source files | `day01_handoff.zip` |
| 2 | [Open in Colab](https://colab.research.google.com/github/FerasNasser1/masar-ai-data-engineering-ksu/blob/main/day02/STUDENT.ipynb) | Restore `day01_handoff.zip` | `day02_handoff.zip` |
| 3 | [Open in Colab](https://colab.research.google.com/github/FerasNasser1/masar-ai-data-engineering-ksu/blob/main/day03/STUDENT.ipynb) | Restore `day02_handoff.zip` | `day03_handoff.zip` |
| 4 | [Open in Colab](https://colab.research.google.com/github/FerasNasser1/masar-ai-data-engineering-ksu/blob/main/day04/STUDENT.ipynb) | Restore `day03_handoff.zip` and start the local Kafka broker | `day04_handoff.zip` |

Save the executed notebook with its outputs and commit the small evidence files to GitHub. The Drive archive retains the Delta tables and transaction logs used by the next notebook. Day 5 starts by restoring `day04_handoff.zip`. [Saving guide](../docs/GIT_WORKFLOW.md) · [Day 5 guide](../day05/README.md)

## Dataset and environment

**MASAR_SMALL_V1** uses synthetic trip CSVs, driver CSVs, and GPS NDJSON. The dataset and scenario dates stay fixed across runs. [Data dictionary](../data/DICTIONARY.md) · [Source manifest](../data/masar-small-v1/manifest.json)

The Day 4 dependency report recorded Python **3.12.13**, Java **17**, Spark **3.5.8**, Delta Lake **3.3.3**, dbt Core **1.9.8**, dbt Spark **1.9.1**, and Great Expectations **1.7.0**. The lab broker used Kafka **4.0.2**. The Day 4 run used course commit [`e5d3d697`](https://github.com/almiyead-rgb/masar-ai-data-engineering-ksu/commit/e5d3d6977e9ae159b2df23e6d41625fd1029131f). [Environment record](../environment/colab-lock.json)

## Governance and limitations

- The lab implements fixed synthetic inputs, a loopback-only Kafka broker, traceable receipts, quarantine, and a separate approved snapshot. The ownership, access, and retention decisions describe how a deployed system would govern these outputs. [Governance record](GOVERNANCE.md)
- The scan timings describe this small fixture in one Colab session. The freshness checks use the supplied scenario clock.
- The checkpoint test resumed a Spark query with its original Kafka topic and destination. After VM loss, restore Day 3 and start a fresh broker, topic, and checkpoint to repeat Day 4. Day 5 can use the saved Delta snapshots from the Day 4 handoff.
- Gold, AI and BI outputs, and the final release are planned for Day 5.

## Daily reflections

[Day 1 · Receipt history](day01/REFLECTION.md) · [Day 2 · Silver replay](day02/REFLECTION.md) · [Day 3 · Fare revision](day03/REFLECTION.md) · [Day 4 · Candidate approval](day04/REFLECTION.md)

## Project version

The project is maintained on [`main`](https://github.com/FerasNasser1/masar-ai-data-engineering-ksu/tree/main). The [verified Day 4 evidence commit](https://github.com/FerasNasser1/masar-ai-data-engineering-ksu/commit/a8f6dc4a3f4df1f695f8d8c8414fd7c9375f8f78) contains the executed notebook and lab evidence. Record the final submission SHA after completing Day 5. [Submission guide](../project/SUBMISSION.md)
