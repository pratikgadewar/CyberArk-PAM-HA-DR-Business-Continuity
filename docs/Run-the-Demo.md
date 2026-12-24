
# Run the Offline Recovery Demo

## Requirements

- Python 3.10+ (standard library)
- PowerShell 7+ for formatted reporting
- No CyberArk installation required
- No credentials, network access or external dependencies required

Open Terminal at the repository root.

## Python Automated Testing

```bash
python3 -m unittest discover -s tests -v
```

All 18 automated Python tests were successfully executed on macOS on 25 December 2026.

## Python Recovery Assessment

```bash
python3 automation/assess_recovery.py sample-data/recovery-met.json
python3 automation/assess_recovery.py sample-data/recovery-breach.json
python3 automation/assess_recovery.py sample-data/recovery-incomplete.json
```

## PowerShell Runtime Validation

### Scenario A — Recovery Objectives Met

```bash
pwsh -NoProfile -File ./automation/Test-DRRecovery.ps1 -InputPath ./sample-data/recovery-met.json
```

### Scenario B — Recovery Objectives Breached

```bash
pwsh -NoProfile -File ./automation/Test-DRRecovery.ps1 -InputPath ./sample-data/recovery-breach.json
```

### Scenario C — Incomplete Recovery Evidence

```bash
pwsh -NoProfile -File ./automation/Test-DRRecovery.ps1 -InputPath ./sample-data/recovery-incomplete.json
```

On Windows, supply `-PythonCommand python` if necessary.

The PowerShell wrapper invokes the local Python evaluator, displays the recovery objectives and evidence gates, and returns the corresponding decision exit code.

## Verified Execution Results

**Execution date:** 25 December 2026  
**Environment:** macOS, Python and PowerShell

| Metric | Scenario A | Scenario B | Scenario C |
|---|---|---|---|
| RPO Target | 15 min | 15 min | 15 min |
| RPO Observation | 5 min | 40 min | Unknown |
| RPO Status | MET | BREACHED | UNKNOWN |
| RTO Target | 60 min | 60 min | 60 min |
| RTO Observation | 35 min | 80 min | Unknown |
| RTO Status | MET | BREACHED | UNKNOWN |
| Passed Gates | 10 | 10 | 2 |
| Failed Gates | 0 | 0 | 0 |
| Pending Gates | 0 | 0 | 8 |
| Decision | REVIEW_READY | HOLD | HOLD |

All three PowerShell scenarios were successfully executed and matched the expected offline assessment outcomes.

## Decision Exit Codes

| Exit Code | Meaning |
|---|---|
| 0 | REVIEW_READY — Ready for human review |
| 2 | HOLD — Objective breach or incomplete evidence |
| 3 | Invalid input |

HOLD is an intentional assessment outcome, not an unexpected script failure.

## Execution Evidence

- [Python Automated Test Results](evidence/python-test-results.txt)
- [PowerShell — Objectives Met](evidence/powershell-recovery-met.txt)
- [PowerShell — Objectives Breached](evidence/powershell-recovery-breach.txt)
- [PowerShell — Incomplete Evidence](evidence/powershell-recovery-incomplete.txt)

## Input Contract

The evaluator accepts a strict JSON object containing:

- `scenario_id` — fictional DEMO-prefixed identifier.
- `outage_at` — simulated outage timestamp.
- `recovery_point_at` — accepted recovery-point timestamp or null.
- `service_restored_at` — accepted end-to-end restoration timestamp or null.
- `assessed_at` — assessment timestamp.
- `rpo_target_minutes` — integer between 0 and 525600.
- `rto_target_minutes` — integer between 0 and 525600.
- `checks` — exactly ten distinct gate IDs, G01 to G10.

All timestamps use UTC in YYYY-MM-DDTHH:MM:SSZ format.

Each check contains `gate_id`, `status` (PASS, FAIL or PENDING), and `evidence_id` (fictional DEMO-prefixed identifier, or blank for FAIL/PENDING).

Unknown or duplicate fields, invalid chronology, unknown or duplicate gates and missing PASS evidence are rejected.

## Assessment Logic

- RPO is calculated only when a recovery point is supplied and G03 is PASS.
- RTO is calculated only when a restoration timestamp is supplied and G05 through G10 are PASS.
- Unconfirmed restoration beyond the RTO target is classified as BREACHED, while its restoration duration remains unknown.
- Unconfirmed restoration at or below the RTO target remains UNKNOWN.
- Comparisons use seconds before display rounding.
- REVIEW_READY requires all ten gates to PASS and both recovery objectives to be MET.

## Security and Scope

This project uses synthetic recovery scenarios and fictional evidence.

The evaluator does not validate the authenticity of attestations, connect to a live CyberArk Vault, perform replication, initiate failover or failback, or modify production infrastructure.

The example recovery objectives are educational assumptions, not CyberArk product defaults or guarantees.

REVIEW_READY indicates completeness for human review only. It does not authorize production recovery.

Never publish real credentials, customer data, internal hostnames, Vault logs or confidential recovery evidence.
