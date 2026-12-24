# 04 — Failback and reconciliation

A recovered service is not automatically ready to return to the original site. Build a separate authorized change plan.

- Identify the currently authoritative service state, scope of recovery-site activity, and integrity evidence.
- Reconcile approved test records, account status, audit visibility and application dependencies; record unresolved inconsistencies without exposing secret values.
- Require a documented recovery-point and fallback plan for the proposed return.
- Verify former-site readiness, approved version-specific procedure, single-writer assurance and authority.
- Define independent post-return acceptance and monitoring before closure.

| Hold condition | Resolution responsibility |
|---|---|
| Conflicting data or uncertain writer ownership | Vault owner and incident lead |
| Unknown password rotation/session state | CPM/PSM owners |
| Missing audit or application validation | Security and application owners |
| Missing business approval or fallback plan | Change owner |

Use [failback reconciliation](../templates/failback-reconciliation.md) and [service validation matrix](../templates/service-validation.csv). This document deliberately avoids production state-changing commands.
