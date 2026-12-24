<#
.SYNOPSIS
  Format a synthetic DR recovery assessment from the local Python evaluator.
.DESCRIPTION
  Offline only. No CyberArk connection, credentials, service commands or
  infrastructure changes. HOLD (exit 2) is an intentional assessment outcome.
#>
[CmdletBinding()]
param(
    [string]$InputPath = (Join-Path $PSScriptRoot '../sample-data/recovery-met.json'),
    [string]$PythonCommand = 'python3'
)
$ErrorActionPreference = 'Stop'
if (-not (Get-Command $PythonCommand -ErrorAction SilentlyContinue)) {
    throw "Python command unavailable: $PythonCommand"
}
$file = (Resolve-Path -LiteralPath $InputPath).Path
$evaluator = Join-Path $PSScriptRoot 'assess_recovery.py'
$json = & $PythonCommand $evaluator $file
$code = $LASTEXITCODE
if ($code -notin @(0, 2)) {
    Write-Error "Recovery assessment failed (exit $code)." -ErrorAction Continue
    exit 3
}
$result = ($json -join [Environment]::NewLine) | ConvertFrom-Json
Write-Host ("Scenario: {0}" -f $result.scenario_id)
$result.objectives | Format-Table objective, target_minutes, observed_minutes, status -AutoSize
$result.checks | Format-Table gate_id, status, evidence_id, check -AutoSize
Write-Host ("Decision: {0} | PASS={1} FAIL={2} PENDING={3}" -f $result.decision, $result.counts.PASS, $result.counts.FAIL, $result.counts.PENDING)
if ($result.blockers.Count -gt 0) {
    Write-Host ("Blockers: {0}" -f ($result.blockers -join '; '))
}
Write-Host $result.scope
exit $code
