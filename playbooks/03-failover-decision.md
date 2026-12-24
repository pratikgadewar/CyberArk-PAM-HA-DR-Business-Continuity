# 03 — Recovery decision and failover

**Purpose:** plan evidence and authority, not execute a failover.

| Decision checkpoint | Evidence / reviewer | Hold if |
|---|---|---|
| Classify impact | Incident lead confirms scope and escalation | Scope or security incident status unknown |
| Define active writer boundary | Vault and infrastructure owners attest isolation of former writer | Conflicting activity or uncertain isolation |
| Select recoverable point | DR owner and reviewer confirm integrity and age | Point stale, untrusted or not established |
| Review recovery approach | Authorized owner checks release, topology, backup and approval | Unsupported or unapproved approach |
| Validate dependent services | PAM, application and security owners validate defined workflows | Any mandatory workflow or security check fails |
| Accept outcome | Business owner and incident lead record sign-off | Objective breach or unresolved blocker |

Choose only from preapproved organizational recovery options. Record decision, reason, evidence, owner, risk acceptance and communication in [recovery decision record](../templates/recovery-decision.md). The offline evaluator assesses the completed tabletop record; it neither initiates nor authorizes switching a Vault.

If a real incident involves compromise, preserve evidence and involve security before accepting any recovery point. Use the supported vendor procedure and authorized change/incident path for actual recovery. Never operate both sides as writers on the basis of this reference.
