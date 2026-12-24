# A — Synthetic recovery objectives met

A tabletop assumes an outage at 10:00 UTC, an accepted recovery point at 09:55, and business service acceptance at 10:35. Assessment is at 10:40.

| Metric | Target | Input-derived observation |
|---|---:|---:|
| RPO | 15 min | 5 min |
| RTO | 60 min | 35 min |

All ten gates have fictional PASS attestations. Decision: REVIEW_READY; the record is complete for human review, not production approval.

[Input fixture](../sample-data/recovery-met.json) · [Actual offline evaluator result](../docs/recovery-met-result.json)
