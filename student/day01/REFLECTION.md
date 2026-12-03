# Day 1 reflection

## Question

Bronze contains 144 trip receipt rows, but only 72 unique trip IDs. How many business trips do you have, and why should the raw receipt history be retained?

## My first answer

> There are 72 business trips from 144 receipts. I kept all the receipts so I can figure out if the repeated receipts matter or not.

## Evidence from my run

Bronze recorded 72 receipts in `base_001` and another 72 in `replay_002`. Across both deliveries, I counted 72 distinct trip IDs. [Bronze report](../results/day01/day01_bronze_oqw7py05/reports/bronze.json)

## What I corrected after discussion

The count stayed at 72. Keeping both deliveries lets me check which batch each receipt came from and see when the same trip arrived again.
