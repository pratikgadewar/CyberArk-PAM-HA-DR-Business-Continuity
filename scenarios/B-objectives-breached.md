# B — Synthetic exercise misses both objectives

An accepted recovery point is 09:20 UTC and outage is 10:00. Business service acceptance is 11:20; the assessment occurs at 11:30. All ten gates contain fictional PASS attestations.

| Metric | Target | Observed | Gap |
|---|---:|---:|---:|
| RPO | 15 min | 40 min | 25 min over |
| RTO | 60 min | 80 min | 20 min over |

Decision: HOLD. Completion of workflow checks cannot override a time-objective breach. Review recovery-point selection and bottlenecks with owners, update corrective actions and rehearse again. These observations do not establish a real root cause.

[Input fixture](../sample-data/recovery-breach.json) · [Actual offline evaluator result](../docs/recovery-breach-result.json)
