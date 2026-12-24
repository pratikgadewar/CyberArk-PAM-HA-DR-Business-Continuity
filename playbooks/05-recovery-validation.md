# 05 — Service recovery and BCP exercise

Exercise checks are meaningful only when evidence is collected and reviewed. The following matrix describes what a supervised environment would need to demonstrate. The included JSON attestations are fictional inputs, not proof these checks were performed.

| Gate | Required evidence | Acceptance owner |
|---|---|---|
| G01 | Scope and authority recorded | Incident lead |
| G02 | Former writer isolated | Vault/infrastructure owner |
| G03 | Recovery point accepted for integrity | DR owner |
| G04 | Approved recovery approach reviewed | Change owner |
| G05 | Authorized login/access and denied unauthorized access | PVWA owner |
| G06 | Approved test-account password-management workflow and failure behavior | CPM owner |
| G07 | Controlled session and recording/review | PSM owner |
| G08 | Test application retrieval and authorization denial | Application owner |
| G09 | Audit visibility, approvals and security controls | Security reviewer |
| G10 | Business workflow acceptance | Business owner |

For a tabletop exercise use only fictional data. Record outage, selected confirmed recovery point, assessment and end-to-end restoration timestamps. Calculate the data-age interval and restoration duration independently. Escalate any objective breach or missing gate; do not pass an unknown recovery point.

Use [service validation matrix](../templates/service-validation.csv) and [exercise input](../templates/exercise-input.json). The [offline evaluator](../automation/assess_recovery.py) validates structured input, not evidence authenticity.
