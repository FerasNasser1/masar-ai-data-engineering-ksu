# Day 5 reflection

## Question

Your BI fact table has 75 rows, while the AI feature table has three. Does this show that 72 trips were lost? Explain what a row represents in each table.

## My first answer

No, we didn’t lose 72 trips. The BI table has one row for each trip, while the AI table has one row for each city and prediction hour. The AI table combines past trips to make features.

## Evidence from my run

The Day 5 notebook counted 75 rows in bi.fact_trips and three rows in ai.zone_hourly_features. The BI totals still added up to 75 trips and SAR 1,880.60, and the three AI rows corresponded to the three city proxies at the same cutoff and prediction hour.

## What I corrected after discussion

The run confirmed my first answer.
