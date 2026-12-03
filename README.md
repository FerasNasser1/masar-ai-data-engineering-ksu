# Masar Mini-Lakehouse

**Feras Nasser Alnasser** · Modern Data Engineering for AI Systems ·

[Open the complete five-day notebook in Colab](https://colab.research.google.com/github/FerasNasser1/masar-ai-data-engineering-ksu/blob/main/Masar_Project.ipynb)

[Project write-up](student/PROJECT_README.md) · [Lab notes and reflections](#lab-evidence) · [Repository structure](#repository-structure)

Developed as part of SDA-DSC-214 using course materials by Meaad Al-Marri. [SDAIA Academy](https://github.com/SDAIAAcademy) #SDAIAAcademy



## Project overview

A transport company receives trip files more than once, corrects fares after delivery, and receives GPS events out of order. Masar keeps the original receipts, applies approved corrections, and checks the data before publishing tables for reporting and forecasting.

## Key results

| Check | Observed result | Run evidence |
|---|---|---|
| Replayed trip files | 144 Bronze receipts represented 72 distinct trips. | [Bronze report](student/results/day01/day01_bronze_oqw7py05/reports/bronze.json) |
| Late arrivals and fare correction | Three late trips brought Silver to 75 trips. Correcting one fare from SAR 18 to SAR 23 brought the total to SAR 1,880.60. | [dbt run](student/results/day02/dbt_validation_0vprr7ln/reports/dbt_attempt.json) · [Delta transactions](student/results/day03/day01_bronze_oqw7py05/reports/day03_transactions.json) |
| Streaming and quality | 219 Kafka receipts represented 217 distinct events. Seven of 82 candidate rows were quarantined. The remaining 75 passed revalidation. | [Streaming report](student/results/day04/day01_bronze_oqw7py05/reports/day04_stream_latest.json) · [Quality report](student/results/day04/day01_bronze_oqw7py05/reports/day04_quality_latest.json) |
| Final release | Eight products were exported. All 75 trips reconciled across BI reports. Three AI feature rows had unobserved future labels. | [Serving report](student/results/day05/day01_bronze_oqw7py05/reports/day05_serving_latest.json) · [Eight CSV exports](student/PROJECT_README.md#final-data-products) |

## Lab evidence

| Day | Labs | Notes and reflection |
|---|---|---|
| 1 | Bronze ingestion and scan comparison | [Lab 01](student/day01/LAB01_NOTES.md) · [Lab 02](student/day01/LAB02_NOTES.md) · [Reflection](student/day01/REFLECTION.md) |
| 2 | Silver transformations and dbt | [Lab 03](student/day02/LAB03_NOTES.md) · [Reflection](student/day02/REFLECTION.md) |
| 3 | Delta corrections, constraints, and recovery | [Lab 04](student/day03/LAB04_NOTES.md) · [Reflection](student/day03/REFLECTION.md) |
| 4 | Kafka streaming, quality, and governance | [Lab 05](student/day04/LAB05_NOTES.md) · [Lab 06](student/day04/LAB06_NOTES.md) · [Reflection](student/day04/REFLECTION.md) |
| 5 | Gold release, BI, and AI features | [Lab 07](student/day05/LAB07_NOTES.md) · [Lab 08](student/day05/LAB08_NOTES.md) · [Reflection](student/day05/REFLECTION.md) |

## Technical pipeline

PySpark ingests the source files into Bronze Delta tables. Silver merges trips by `trip_id`, and dbt tests the transformations. Kafka and Spark handle GPS events. Great Expectations validates the candidate before the approved data feeds Gold, BI, and AI products. [Architecture and decisions](student/DECISIONS.md)

## Repository structure

```text
masar-ai-data-engineering-ksu/
├── README.md                              # Overview and evidence links
├── Masar_Project.ipynb                     # One notebook for Labs 01–08, with outputs
├── data/
│   ├── DICTIONARY.md                      # Source fields and meanings
│   └── masar-small-v1/                    # Fixed synthetic dataset
│       ├── trips.csv, drivers.csv, gps.ndjson
│       ├── late_trips.csv, correction.csv
│       ├── gps_replay.ndjson, gps_late.ndjson
│       ├── quality_cases.csv, schema_change.csv
│       └── manifest.json                  # Input file hashes
├── day01/ … day05/                        # One folder for each day
│   ├── STUDENT.ipynb                      # Executed daily Colab notebook
│   ├── README.md, CONCEPTS.md, COMPLETION.md
│   └── labs/                             # Lab briefs and walkthroughs
├── day02/dbt/                             # Silver models, tests, and profiles
├── day05/sql/                             # Spark SQL query for BI verification
├── src/masar/                             # Shared course pipeline code
│   ├── sources.py, bronze.py               # Source checks and Bronze ingestion
│   ├── silver.py, dbt_lab.py               # Silver transformations and dbt
│   ├── delta_lab.py                        # Delta corrections and recovery
│   ├── streaming.py, kafka_local.py, quality_gate.py
│   └── serving.py                          # Gold release, BI, and AI
├── student/                               # My write-up and run evidence
│   ├── PROJECT_README.md                   # Architecture, run order, results, and limits
│   ├── DECISIONS.md, BENCHMARKS.md, GOVERNANCE.md
│   ├── day01/                              # LAB01_NOTES, LAB02_NOTES, REFLECTION
│   ├── day02/                              # LAB03_NOTES, REFLECTION
│   ├── day03/                              # LAB04_NOTES, REFLECTION
│   ├── day04/                              # LAB05_NOTES, LAB06_NOTES, REFLECTION
│   ├── day05/                              # LAB07_NOTES, LAB08_NOTES, REFLECTION
│   └── results/                            # Daily reports, manifests, and eight final CSVs
├── docs/                                  # Setup and expected results
├── project/                               # Project brief and submission checklist
└── assessment/                            # Grading rubric
```

[Lab notes and reflections](#lab-evidence) · [Run reports](student/results/) · [Final CSV exports](student/PROJECT_README.md#final-data-products) · [Private handoff instructions](student/PROJECT_README.md#quick-start)

## Quick start

Open the notebooks in order using Google Colab CPU, runtime `2026.07`. Start Day 1 with the supplied dataset. For each later day, restore the preceding day's Drive handoff before running the lab cells. [Detailed run instructions](student/PROJECT_README.md#quick-start)

[Day 1](https://colab.research.google.com/github/FerasNasser1/masar-ai-data-engineering-ksu/blob/main/day01/STUDENT.ipynb) · [Day 2](https://colab.research.google.com/github/FerasNasser1/masar-ai-data-engineering-ksu/blob/main/day02/STUDENT.ipynb) · [Day 3](https://colab.research.google.com/github/FerasNasser1/masar-ai-data-engineering-ksu/blob/main/day03/STUDENT.ipynb) · [Day 4](https://colab.research.google.com/github/FerasNasser1/masar-ai-data-engineering-ksu/blob/main/day04/STUDENT.ipynb) · [Day 5](https://colab.research.google.com/github/FerasNasser1/masar-ai-data-engineering-ksu/blob/main/day05/STUDENT.ipynb)

## Dataset and limitations

The course uses a fixed synthetic transport dataset. The scan timings describe one local Colab run. The three future trip counts remain unknown. [Benchmark measurements](student/BENCHMARKS.md) · [Data governance](student/GOVERNANCE.md)

## Course credit

Developed as part of Modern Data Engineering for AI Systems (SDA-DSC-214), using course materials by Meaad Al-Marri. [SDAIA Academy](https://github.com/SDAIAAcademy) · [Original Masar project](https://github.com/almiyead-rgb/masar-modern-data-engineering) · #SDAIAAcademy
