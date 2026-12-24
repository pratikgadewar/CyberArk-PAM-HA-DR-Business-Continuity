# Run the offline recovery demo

## Requirements

Python 3.10+ (standard library); optional PowerShell 7+ for formatted reporting. No CyberArk installation, network access, credentials or external dependencies. Open Terminal at the repository root.

## Python tests

```bash
python3 -m unittest discover -s tests -v
python3 automation/assess_recovery.py sample-data/recovery-met.json
python3 automation/assess_recovery.py sample-data/recovery-breach.json
python3 automation/assess_recovery.py sample-data/recovery-incomplete.json
```

Expected decisions: REVIEW_READY (RPO 5, RTO 35, 10 PASS), HOLD (RPO 40, RTO 80, 10 PASS), HOLD (unknown RPO/RTO, 2 PASS and 8 PENDING). Exit 0 means ready for review, 2 means intentional hold, and 3 means invalid input.

## PowerShell wrapper

```bash
pwsh -NoProfile -File ./automation/Test-DRRecovery.ps1 -InputPath ./sample-data/recovery-met.json
pwsh -NoProfile -File ./automation/Test-DRRecovery.ps1 -InputPath ./sample-data/recovery-breach.json
pwsh -NoProfile -File ./automation/Test-DRRecovery.ps1 -InputPath ./sample-data/recovery-incomplete.json
```

On Windows supply `-PythonCommand python` if necessary. The wrapper formats the same evaluator results and returns the corresponding exit code. Python tests were executed during preparation; PowerShell was unavailable in that environment and has not yet been runtime-tested.

## Input contract

Strict JSON object: scenario_id (DEMO-prefixed); outage_at, recovery_point_at, service_restored_at, assessed_at (UTC YYYY-MM-DDTHH:MM:SSZ; recovery point and restoration may be null); rpo_target_minutes and rto_target_minutes (integer 0–525600); checks (exactly ten distinct IDs G01–G10).

Each check contains gate_id, status (PASS/FAIL/PENDING), and evidence_id (fictional DEMO-prefixed label, or blank for FAIL/PENDING). Unknown/duplicate fields, invalid chronology, unknown/duplicate gates and missing PASS evidence are rejected.

The evaluator treats RPO as an age comparison only with a supplied point and G03 PASS. RTO is computed only with a supplied restoration timestamp and G05–G10 PASS. An unconfirmed restoration after the RTO threshold is a breach but its restoration duration stays unknown. Unconfirmed recovery at or below the threshold remains UNKNOWN. Comparison uses seconds before display rounding. All ten gates and both MET objectives are required for REVIEW_READY.

The model does not validate the truth of evidence, decide whether a topology is supported, connect to the Vault, or perform recovery actions. Example timestamps and objectives are synthetic; they are not product defaults.

## Record local results

After executing the demo, save only sanitized fictional output in a new docs/evidence directory. Do not publish real logs, identifiers, secrets, recovery files or customer details. Update the README verification status only after the PowerShell wrapper has actually been executed successfully on the local machine.
