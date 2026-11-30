# Masar Mini-Lakehouse

Masar receives trip and driver CSVs and GPS event lines. When the same trip file arrives twice, summing fares over both deliveries would double revenue. The first stage keeps a trace of each delivery so later reports can count each trip once.

| Completed stage | Result | Evidence |
|---|---|---|
| Lab 01 · Bronze ingestion | Two deliveries, 144 receipts, 72 distinct business trips, 6 drivers and 216 GPS events | [Lab notes](day01/LAB01_NOTES.md) |
| Lab 02 · Cost and scans | Both reads returned 72 fares totaling SAR 1,794.60 | [Scan measurements](BENCHMARKS.md) |

## Reproduce Day 1

Open the [Day 1 notebook in Colab](https://colab.research.google.com/github/FerasNasser1/masar-ai-data-engineering-ksu/blob/main/day01/STUDENT.ipynb), choose CPU and runtime 2026.07, and run the cells in order. The notebook checks the source manifest, builds Bronze, replays trips, then compares equivalent CSV and Delta snapshots.

The Day 1 handoff belongs in `MyDrive/Masar_Project/day01_handoff.zip`. Day 2 can restore the Bronze tables, transaction logs and run reports from that archive.

[Architecture and cost assumptions](DECISIONS.md) · [Day 1 reflection](day01/REFLECTION.md) · [Run reports](results/day01/day01_bronze_oqw7py05/reports)

Developed for **Modern Data Engineering for AI Systems (SDA-DSC-214)** using course materials by Meaad Al-Marri. [Original Masar project](https://github.com/almiyead-rgb/masar-modern-data-engineering) · [SDAIA Academy](https://github.com/SDAIAAcademy) · #SDAIAAcademy
