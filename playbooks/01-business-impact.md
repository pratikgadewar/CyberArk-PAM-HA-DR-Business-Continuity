# 01 — Business impact and objectives

**Purpose:** establish which PAM-enabled business workflows must recover and who accepts the outcome before an exercise.

| Workflow | Failure impact | Example verification | Accountable reviewer |
|---|---|---|---|
| Privileged interactive access | Administrators cannot perform approved work | Authorized user starts permitted test access | Operations owner |
| Password management | Scheduled maintenance delayed; credential state uncertain | Approved test account verifies and changes correctly | PAM owner |
| Session brokering | Administrative work or recording interrupted | Launch and review controlled test session | Security owner |
| Application credential retrieval | Dependent service may be unavailable | Test application retrieves authorized synthetic credential in lab | Application owner |
| Audit | Incident investigation and compliance evidence delayed | Authorized audit retrieval and denied unauthorized access | Audit owner |

RPO describes the required recovery point; in the simulation it is represented as maximum acceptable minutes of data age at the outage. RTO describes the acceptable recovery time. In the exercise it is measured from outage to accepted business service restoration. The metrics are distinct; recent replication does not prove restoration will be fast.

1. Agree objectives with business owners using [business impact register](../templates/business-impact.csv).
2. Record recovery dependencies, ownership, escalation and approved communication paths.
3. Define test accounts, allowed actions, negative cases and evidence standards before any rehearsal.
4. Define who can accept the residual risk and what triggers a hold.
5. Approve the exercise boundary; do not rely on a simulated assessment as production approval.

**Exit criterion:** objectives and critical workflow acceptance are documented with accountable owners.
