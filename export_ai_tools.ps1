[CmdletBinding(DefaultParameterSetName = 'One')]
param (
    [Parameter(Position = 0, ParameterSetName = 'One')]
    [string]$Source = (Get-Location).Path,

    [Parameter(Mandatory, ParameterSetName = 'All')]
    [switch]$All,

    [Parameter(ParameterSetName = 'All')]
    [string]$WorkspaceRoot = $env:AGENTFLEET_SYNC_ROOT
)

$sync = Join-Path $PSScriptRoot 'sync_global_ecosystem.py'
if ($All) {
    if (-not $WorkspaceRoot) { throw 'Provide -WorkspaceRoot or set AGENTFLEET_SYNC_ROOT.' }
    & python $sync --all --workspace-root $WorkspaceRoot
} else {
    & python $sync --from $Source
}
exit $LASTEXITCODE
