# Actual execution record

The five student notebooks completed in order in **two independent course runs**.
Every day used a fresh Python kernel. Days 2–5 restored the prior day's checked
handoff ZIP into a fresh source checkout after the previous directory was removed.
Student notebooks stay clean. The observed results below were exported from the
first completed run and checked against the second.

| Verification | Observed result |
|---|---|
| Host | GitHub Actions runner |
| Python | 3.12.16 |
| Complete course runs / notebook executions | 2 / 10 |
| Actual engines | PySpark 3.5.8, Delta 3.3.3, dbt-core 1.9.8 / dbt-spark 1.9.1, Kafka 4.0.2, GX 1.7.0 |
| Runtime Java | 17 |
| Google Colab host executed | False |
| Interactive Colab, Drive and GitHub save rehearsal | Not verified by this runner |
| Production-scale deployment tested | False |
| Record time (UTC) | 2026-11-29T09:44:57.225422+00:00 |

## Inspect the evidence

- [Observed metrics for all five days](../observed/metrics.json)
- [Machine-readable verification](verification.json)
- [First run notebooks](../evidence/student-course/notebooks/run_1/)
- [Second run notebooks](../evidence/student-course/notebooks/run_2/)
- [First run reports](../evidence/student-course/reports/run_1/)
- [Second run reports](../evidence/student-course/reports/run_2/)
- [Expected business results](../expected/README.md)

Business metrics are reproducible. Elapsed time, generated identifiers, file
names and local paths vary. A matching result file does not establish attendance,
authorship or a project grade. Empty learner reflections remain visibly pending.

Google Colab is the student execution environment. This record states exactly
which host ran validation; it does not substitute a local run for a hosted Colab
trial. Use the [instructor rehearsal checklist](COLAB_REHEARSAL.md) to check the
selected runtime and interactive saves before the actual course dates.

## Reproduce

In the pinned Python and Java environment, install `requirements-validation.txt`,
then run `python scripts/execute_student_course.py --runs 2`. The runner clears all
saved notebook outputs before execution and stops on a failed engine cell or
business-result mismatch. [Return to the course](../README.md).
