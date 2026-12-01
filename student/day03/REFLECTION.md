# Day 3 reflection

## Question

A fare was corrected from SAR 18 to SAR 23. If the same approved revision arrives again, should it become SAR 28? Explain why.

## My first answer

No, it will stay at SAR 23 because that same revision was already applied, so it won’t add the SAR 5 again.

## Evidence from my run

reports/day03_transactions.json shows 75 Silver rows with matching business digests after the correction, its replay, and the stale replay. The notebook query returned SAR 23.00 for SYN_T0001.

## What I corrected after discussion

The run confirmed my first answer.
