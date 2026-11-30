[CmdletBinding()]
param (
    [Parameter(Mandatory)][ValidateRange(1, 5)][int]$Worker,
    [Parameter(Mandatory)][string]$Dir,
    [Parameter(Mandatory)][string]$Prompt,
    [ValidateSet('plan', 'accept-edits')][string]$Mode = 'plan',
    [string]$ProfileRoot = $env:AGENTFLEET_AGY_PROFILES
)
if (-not $ProfileRoot) { throw 'Set AGENTFLEET_AGY_PROFILES to the local profile launcher directory.' }
$launcher = Join-Path $ProfileRoot "worker-$Worker.ps1"
if (-not (Test-Path -LiteralPath $launcher -PathType Leaf)) { exit 5 }
$workspace = (Resolve-Path -LiteralPath $Dir -ErrorAction Stop).Path
Push-Location -LiteralPath $workspace
try {
    & $launcher -p $Prompt --mode $Mode
    $result = $LASTEXITCODE
} finally {
    Pop-Location
}
exit $result
