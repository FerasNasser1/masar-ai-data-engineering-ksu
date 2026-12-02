# Day 4 reflection

## Question

A candidate contains 82 rows and fails validation because seven rows are invalid. What must happen before the remaining 75 rows can be approved?

## My first answer

I’ll put the 7 bad rows aside and keep the reasons they failed. Then I’ll check the 75 rows again as a new candidate and only approve them if they pass.

## Evidence from my run

In reports/day04_quality_latest.json, the 82-row mixed candidate failed GX. Seven rows were quarantined, and the separate 75-row candidate passed revalidation with an approved total of SAR 1,880.60.

## What I corrected after discussion

The run confirmed my first answer.
