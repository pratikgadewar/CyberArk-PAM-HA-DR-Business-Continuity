# CyberArk PAM HA/DR & Business Continuity Playbook

### Recovery readiness · Replication evidence · Business service continuity

**Portfolio:** Pratik Gadewar  
**Role:** CyberArk PAM Consultant / IAM Engineer  
**Scope:** Independent reference project with synthetic exercise evidence

![Domain](https://img.shields.io/badge/Domain-CyberArk%20PAM-245A75)
![Focus](https://img.shields.io/badge/Focus-HA%2FDR%20%26%20BCP-188076)
![Tests](https://img.shields.io/badge/Python%20Tests-18%20Passed-16825D)
![Scope](https://img.shields.io/badge/Scope-Offline%20Simulation-D47A36)
![PowerShell](https://img.shields.io/badge/PowerShell-Runtime%20Verified-16825D)

## Project overview

A business continuity and recovery assurance reference for self-hosted privileged access management. It connects Vault recovery-point evidence, dependent PAM workflows, recovery objectives, ownership and business acceptance. The offline evaluator distinguishes a completed exercise from a breached objective or unresolved evidence.

**Scope boundary:** No actual Vault, DR site, account, production system or customer data was used. The architecture is conceptual, the objectives are fictional examples, and the automation does not perform failover or verify live infrastructure. It is not a vendor installation or recovery procedure.

## Architecture

![Conceptual primary and recovery services with evidence-gated continuity](architecture/recovery-reference.png)

[Architecture and dependency notes](architecture/README.md) explain the logical recovery boundary. Supported topology, replication behavior, recovery methods and sequencing must come from documentation for the installed release and approved organizational procedures.

## Recovery playbooks

| Area | Documentation | Outcome |
|---|---|---|
| Continuity planning | [01 — Business impact and objectives](playbooks/01-business-impact.md) | RPO/RTO, ownership and dependency priorities |
| Replication monitoring | [02 — Replication and backup evidence](playbooks/02-replication-monitoring.md) | Distinguish freshness from recoverability |
| Incident recovery | [03 — Recovery decision and failover](playbooks/03-failover-decision.md) | Evidence, escalation and single-writer assurance |
| Return to service | [04 — Failback and reconciliation](playbooks/04-failback.md) | Controlled return, data integrity and monitoring |
| Exercise validation | [05 — Service recovery and BCP exercise](playbooks/05-recovery-validation.md) | End-to-end validation and sign-off |
| Lessons learned | [06 — Post-exercise review](playbooks/06-post-exercise-review.md) | Corrective actions and evidence retention |

## Offline exercise results

The evaluator uses a synthetic UTC timeline and ten mandatory evidence gates. Recovery point age is calculated from the accepted point to the outage; service recovery time is calculated from the outage to the accepted end-to-end restoration. Example targets are 15 minutes RPO and 60 minutes RTO, not vendor guarantees.

| Scenario | RPO observation | RTO observation | Gates (pass/fail/pending) | Decision |
|---|---|---|---|---|
| [A — Objectives met](scenarios/A-objectives-met.md) | 5 min / 15 min | 35 min / 60 min | 10 / 0 / 0 | REVIEW_READY |
| [B — Objectives breached](scenarios/B-objectives-breached.md) | 40 min / 15 min | 80 min / 60 min | 10 / 0 / 0 | HOLD |
| [C — Incomplete evidence](scenarios/C-incomplete-evidence.md) | Unknown | Unknown (25 min elapsed) | 2 / 0 / 8 | HOLD |

REVIEW_READY means the *fictional input* meets example objectives and contains all required attestations; it is not approval for production recovery. Missing evidence never becomes a pass. Gate completion cannot override a breached objective.

- [Python recovery evaluator](automation/assess_recovery.py)
- [PowerShell reporting wrapper](automation/Test-DRRecovery.ps1)
- [Input contract and demo instructions](docs/Run-the-Demo.md)
- [Automated tests](tests/test_recovery.py) and [actual Python test output](docs/python-test-output.txt)
- [Met result](docs/recovery-met-result.json) · [Breach result](docs/recovery-breach-result.json) · [Incomplete result](docs/recovery-incomplete-result.json)


## Verified Runtime Execution

**Execution date:** 25 December 2026  
**Environment:** macOS, Python and PowerShell

| Verification | Result |
|---|---|
| Automated Python tests | 18/18 Passed |
| PowerShell recovery assessment | Successfully executed |
| Scenario A — Objectives met | REVIEW_READY |
| Scenario B — Objectives breached | HOLD |
| Scenario C — Incomplete evidence | HOLD |
| Recovery readiness gates | 10 evaluated per scenario |

### Execution Evidence

- [Python Automated Test Results](docs/evidence/python-test-results.txt)
- [PowerShell — Objectives Met](docs/evidence/powershell-recovery-met.txt)
- [PowerShell — Objectives Breached](docs/evidence/powershell-recovery-breach.txt)
- [PowerShell — Incomplete Evidence](docs/evidence/powershell-recovery-incomplete.txt)

All observed outcomes matched the expected offline exercise results.

The execution demonstrates recovery assessment logic, RPO/RTO calculations, mandatory evidence validation and controlled recovery decision reporting using synthetic data.

**Scope:** No live CyberArk infrastructure was accessed, modified or recovered.


## Reusable templates

| Template | Purpose |
|---|---|
| [Business impact register](templates/business-impact.csv) | Record workflow criticality and agreed objectives |
| [Replication evidence register](templates/replication-evidence.csv) | Capture integrity, timestamp and review status |
| [Recovery decision record](templates/recovery-decision.md) | Record authority, evidence and blockers |
| [Exercise input](templates/exercise-input.json) | Synthetic ten-gate JSON input |
| [Service validation matrix](templates/service-validation.csv) | Functional and security acceptance |
| [Failback reconciliation](templates/failback-reconciliation.md) | Compare changes and recovery-site activity |
| [Exercise report](templates/exercise-report.md) | Observed timings, exceptions and ownership |

## Quick start

From the repository root, with Python 3.10+:

```bash
python3 -m unittest discover -s tests -v
python3 automation/assess_recovery.py sample-data/recovery-met.json
python3 automation/assess_recovery.py sample-data/recovery-breach.json
python3 automation/assess_recovery.py sample-data/recovery-incomplete.json
```

Exit codes: 0 = REVIEW_READY; 2 = intentional HOLD; 3 = invalid input. No network access is needed. For PowerShell instructions see [Run the demo](docs/Run-the-Demo.md).

## References and related projects

[Reference sources and boundaries](docs/References.md)

- [Enterprise PAM Lab](https://github.com/pratikgadewar/CyberArk-PAM-End-to-End-Enterprise-Lab)
- [Troubleshooting & RCA Handbook](https://github.com/pratikgadewar/CyberArk-PAM-Troubleshooting-RCA-Handbook)
- [REST API & PowerShell Automation](https://github.com/pratikgadewar/CyberArk-PAM-REST-API-PowerShell-Automation)
- [Enterprise Upgrade & Migration](https://github.com/pratikgadewar/CyberArk-PAM-Enterprise-Upgrade-Migration)

> Independent educational portfolio. Use only fictional identifiers and evidence. Never publish real Vault logs, backups, secrets, hostnames or operational approval records.
