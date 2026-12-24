# Reference architecture and boundaries

The diagram shows logical failure domains, not a supported installation topology. Primary Vault services, the recovery-side data copy, and the PAM-dependent workflows must be considered separately. A healthy component alone does not demonstrate a healthy business service.

| Logical layer | Evidence to request | Owner |
|---|---|---|
| Vault data service | Authorized availability, data integrity and selected recovery point | Vault owner |
| Recovery data copy | Last confirmed recoverable point, replication history, restore rehearsal outcome | DR owner |
| PVWA | Authorized authentication and permitted account visibility; denied access remains denied | Portal owner |
| CPM | Approved test-account verify/change and safe failure handling | Password management owner |
| PSM | Approved test connection, recording and review | Session owner |
| CP/CCP | Approved test application retrieval and denial of unapproved requests | Application owner |
| Supporting services | Identity, DNS, time, certificates, storage, network, monitoring and audit | Dependency owners |

A local HA design addresses component failure within the supported availability topology; a DR design addresses a wider recovery boundary. Neither term implies zero recovery time or zero loss. The appropriate architecture and procedures depend on the installed version, topology and business impact analysis.

Arrows depict intended dependency and evidence flow, not a network configuration. Never infer that multiple Vault writers may be active concurrently. During an actual recovery follow the applicable vendor and organization-specific approved procedures. Ensure the responsible owner verifies isolation, data integrity and authority before a recovery change.

The PNG is included for GitHub rendering. Optional diagram editing: run `python3 architecture/draw-architecture.py` from the root with matplotlib installed. Runtime assessments/tests require only the Python standard library.
