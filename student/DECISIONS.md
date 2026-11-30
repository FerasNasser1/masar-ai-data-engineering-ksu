# Architecture and cost decision

Masar needs to explain which trips contributed to a city’s revenue, including what happened when a file arrived twice. I chose a lakehouse because the raw CSV and GPS lines can be retained alongside transactional tables that Spark can replay and query at a particular version.

| Option | Fit for Masar |
|---|---|
| Warehouse | A good fit for governed BI tables. The original GPS lines and arrival evidence would still need a landing and retention design. |
| File-based data lake | Keeps mixed inputs cheaply. Plain files alone leave snapshot selection, replay rules and consistent reads to the pipeline. |
| Lakehouse with Delta | Keeps the raw inputs and adds versioned tables. It costs some extra work to manage the transaction log, schemas and backups. |

```mermaid
flowchart TD
  A["Trip and driver CSVs"] --> B["Bronze · raw deliveries in Delta"]
  G["GPS event lines"] --> B
  B --> S["Silver · one trusted row per trip (planned)"]
  S --> R["Gold · BI and AI products (planned)"]
```

Colab CPU runs Spark while each job is active. It writes to runtime-local storage. The separate Drive handoff keeps the Delta files and log after the runtime ends. Bronze records the source filename, checksum, batch and ingestion time so each delivery can be traced. In production, access and retention rules would be needed for raw location records.

## Compute schedule

For this batch workload I would start with scheduled compute. Both scenarios retain 100 GiB at 0.20 teaching units (TU) per GiB-month. Four cores cost 0.50 TU per core-hour over 30 days.

| Monthly assumption | Always on | Scheduled |
|---|---:|---:|
| Billed hours per day | 24 | 2 hours of work + 0.25 startup |
| Compute | 1,440 TU | 135 TU |
| Storage | 20 TU | 20 TU |
| Additional monthly overhead | 0 TU | 30 TU |
| Total | **1,460 TU** | **185 TU** |

The modeled saving is 1,275 TU per month. At 23.25 work hours per day the two totals meet. At 23.75 work hours plus startup, scheduled operation costs 1,490 TU against 1,460 TU always on. A tighter freshness requirement could also justify keeping compute online. These hypothetical rates omit transfer, tax, request fees and service-level costs. [Model inputs and sensitivity](results/day01/day01_bronze_oqw7py05/reports/cost_model_result.json)
