# Masar Mini-Lakehouse

Masar receives trip and driver CSVs and GPS event lines. When the same trip file arrives twice, summing fares over both deliveries would double revenue. The first stage keeps a trace of each delivery so later reports can count each trip once.

| Completed stage | Result | Evidence |
|---|---|---|
| Lab 01 · Bronze ingestion | Two deliveries, 144 receipts, 72 distinct business trips, 6 drivers and 216 GPS events | [Lab notes](day01/LAB01_NOTES.md) |
| Lab 02 · Cost and scans | Both reads returned 72 fares totaling SAR 1,794.60 | [Scan measurements](BENCHMARKS.md) |
| Lab 03 · ELT, Silver, and dbt | All five Silver scenarios passed. After replay, 150 Bronze receipts produced 75 Silver trips totaling SAR 1,875.60. dbt returned 72, 72, 75, and 75 rows across its four runs. | [Lab notes](day02/LAB03_NOTES.md) · [Run evidence](results/day02/) |
| Lab 04 · Delta reliability and corrections | SYN_T0001 was corrected once to SAR 23.00. Silver retained 75 trips totaling SAR 1,880.60. The replay, rejection, and recovery checks passed. | [Lab notes](day03/LAB04_NOTES.md) · [Run evidence](results/day03/) |

## Reproduce Day 1

Open the [Day 1 notebook in Colab](https://colab.research.google.com/github/FerasNasser1/masar-ai-data-engineering-ksu/blob/main/day01/STUDENT.ipynb), choose CPU and runtime 2026.07, and run the cells in order. The notebook checks the source manifest, builds Bronze, replays trips, then compares equivalent CSV and Delta snapshots.

The Day 1 handoff belongs in `MyDrive/Masar_Project/day01_handoff.zip`. Day 2 can restore the Bronze tables, transaction logs and run reports from that archive.

[Architecture and cost assumptions](DECISIONS.md) · [Day 1 reflection](day01/REFLECTION.md) · [Run reports](results/day01/day01_bronze_oqw7py05/reports)

## Reproduce Day 2

Open the [Day 2 notebook in Colab](https://colab.research.google.com/github/FerasNasser1/masar-ai-data-engineering-ksu/blob/main/day02/STUDENT.ipynb) and restore `day01_handoff.zip` before running Lab 03. Save `day02_handoff.zip` in `MyDrive/Masar_Project/` for Day 3.

[Day 2 reflection](day02/REFLECTION.md)

## Reproduce Day 3

Open the [Day 3 notebook in Colab](https://colab.research.google.com/github/FerasNasser1/masar-ai-data-engineering-ksu/blob/main/day03/STUDENT.ipynb) and restore `day02_handoff.zip` before running Lab 04. Save `day03_handoff.zip` in `MyDrive/Masar_Project/` for Day 4.

[Day 3 reflection](day03/REFLECTION.md)

Developed for **Modern Data Engineering for AI Systems (SDA-DSC-214)** using course materials by Meaad Al-Marri. [Original Masar project](https://github.com/almiyead-rgb/masar-modern-data-engineering) · [SDAIA Academy](https://github.com/SDAIAAcademy) · #SDAIAAcademy
