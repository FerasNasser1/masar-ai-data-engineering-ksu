# Day 1 reflection

## Question

Bronze contains 144 trip receipt rows, but only 72 unique trip IDs. How many business trips do you have, and why should the raw receipt history be retained?

## My first answer

> There are 72 business trips from 144 receipts. I kept all the receipts so I can figure out if the repeated receipts matter or not.



## Evidence from my run

The Bronze readback counted 144 receipts and 72 distinct trip IDs. reports/bronze.json gives the trip counts by delivery: {'replay_002': 72, 'base_001': 72}.
