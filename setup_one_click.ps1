[CmdletBinding()]
param (
    [string]$Python = 'python',
    [switch]$OpenLibrary
)

$ErrorActionPreference = 'Stop'
$workspace = $PSScriptRoot
$venv = Join-Path $workspace '.venv'
& $Python -m venv $venv
if ($LASTEXITCODE -ne 0) { throw 'Could not create the project virtual environment.' }

$venvPython = Join-Path $venv 'Scripts/python.exe'
& $venvPython -m pip install --editable $workspace
if ($LASTEXITCODE -ne 0) { throw 'AgentFleet installation failed.' }

$agentfleet = Join-Path $venv 'Scripts/agentfleet.exe'
& $agentfleet --version
if ($LASTEXITCODE -ne 0) { throw 'AgentFleet entry point is unavailable.' }

Write-Host "AgentFleet is available at $agentfleet"
if ($OpenLibrary) {
    Invoke-Item -LiteralPath (Join-Path $workspace '03_Dynamic_Prompt_Library/index.html')
}
