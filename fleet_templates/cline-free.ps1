[CmdletBinding()]
param (
    [Parameter(Mandatory)][string]$Dir,
    [Parameter(Mandatory)][string]$Prompt,
    [Parameter(Mandatory)][string[]]$ApprovedFreeModel,
    [ValidateRange(30, 3600)][int]$TimeoutSeconds = 600
)
$workspace = (Resolve-Path -LiteralPath $Dir -ErrorAction Stop).Path
foreach ($model in $ApprovedFreeModel) {
    $arguments = @('-m', $model, '-c', $workspace, '-t', $TimeoutSeconds, '-p', $Prompt)
    $output = & cline @arguments 2>&1
    $result = $LASTEXITCODE
    if ($result -eq 0) {
        $output
        exit 0
    }
    if (($output -join ' ') -notmatch '\b429\b|quota exhausted|rate limit') {
        $output
        exit $result
    }
    Write-Warning "Quota unavailable for $model. Trying the next approved model."
}
exit 2
