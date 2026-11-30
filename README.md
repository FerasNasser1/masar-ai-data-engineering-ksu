# Masar Mini-Lakehouse · Day 1

**Modern Data Engineering for AI Systems (SDA-DSC-214)** · Feras Alnasser

| Lab | What ran in Google Colab | Evidence |
|---|---|---|
| 01 · Source inspection and Bronze | Validated the source files and replayed one trip delivery into Delta. The readback found 144 receipts, 72 trips, 6 drivers and 216 GPS events. | [Lab 01 notes](student/day01/LAB01_NOTES.md) |
| 02 · Cost and storage reads | Compared scheduled and always-on compute. Timed CSV and Delta scans over the same 72 fares totaling SAR 1,794.60. | [Lab 02 notes](student/day01/LAB02_NOTES.md) |

[Executed notebook](day01/STUDENT.ipynb) · [Open in Colab](https://colab.research.google.com/github/FerasNasser1/masar-ai-data-engineering-ksu/blob/main/day01/STUDENT.ipynb) · [Architecture decision](student/DECISIONS.md) · [Benchmark](student/BENCHMARKS.md) · [Reflection](student/day01/REFLECTION.md)

To reproduce the run, select the Colab CPU runtime **2026.07** and run the notebook in order. Setup retrieves the fixed Day 1 dependencies from the academy’s pinned source revision. The full Bronze handoff is saved privately on Drive.

Based on course materials by **Meaad Al-Marri** for [SDAIA Academy](https://github.com/SDAIAAcademy). [Course repository](https://github.com/almiyead-rgb/masar-ai-data-engineering-ksu) · [Original Masar project](https://github.com/almiyead-rgb/masar-modern-data-engineering) · #SDAIAAcademy
