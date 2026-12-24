# 02 — Replication and backup evidence

**Purpose:** separate replication freshness, integrity and recoverability.

| Observation | Interpretation | Appropriate next review |
|---|---|---|
| Replication freshness within target | Useful signal, not proof that data can be recovered | Verify consistency and rehearsal evidence |
| Stale replica or no confirmed point | Potential recovery-point gap | Review authorized monitoring, dependencies and latest accepted point |
| Repeated replication failure | Ongoing exposure; cause not established | Correlate time, storage health, permitted connectivity and changes |
| Backup present but untested | Restore capability unknown | Arrange approved isolated restoration rehearsal |
| Suspicious data modification | Integrity and incident scope uncertain | Preserve evidence and escalate to security response |

Collect sanitized timestamps in UTC, expected monitoring cadence, observed outcome, and independent review of recoverability. A health alert or timestamp alone is insufficient to attest recovery-point integrity. Missing timestamps remain unknown. A checked recovery point must be earlier than or equal to the outage for this exercise model.

Do not access or publish raw credentials, key material, backup contents or live configuration. Do not restart replication, overwrite data or modify the recovery site from this guide. Use the installed-version vendor documentation and authorized teams for any intervention.

Use [replication evidence register](../templates/replication-evidence.csv) and [recovery decision record](../templates/recovery-decision.md).
