# C — Synthetic recovery has incomplete evidence

At 10:25 UTC, twenty-five minutes after the fictional outage, no accepted point or end-to-end service restoration time is available. Only scope and recovery-approach review have fictional PASS evidence; eight gates are pending.

RPO is UNKNOWN. RTO is UNKNOWN: elapsed time remains below 60 minutes, but that cannot establish success. If the outage exceeds the example RTO without confirmed restoration, the evaluator reports a breach with no observed restoration duration.

Decision: HOLD. Assign missing evidence to accountable reviewers and escalate uncertainties; do not infer recoverability from the incomplete record.

[Input fixture](../sample-data/recovery-incomplete.json) · [Actual offline evaluator result](../docs/recovery-incomplete-result.json)
