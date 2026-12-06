param(
    [Parameter(Mandatory = $true)]
    [string] $ScummVM,

    [string] $ExtraPath
)

$ErrorActionPreference = 'Stop'
$executable = (Resolve-Path -LiteralPath $ScummVM).Path
$scratch = Join-Path ([System.IO.Path]::GetTempPath()) (
    'safecracker-fileio-' + [Guid]::NewGuid().ToString('N')
)
New-Item -ItemType Directory -Path $scratch | Out-Null
New-Item -ItemType File -Path (Join-Path $scratch 'lingotests') | Out-Null
New-Item -ItemType Directory -Path (Join-Path $scratch 'directortest-fileio-blocked.txt') | Out-Null
Copy-Item -LiteralPath (Join-Path $PSScriptRoot 'fileio-smoke.lingo') -Destination $scratch

$arguments = @(
    "--config=$(Join-Path $scratch 'scummvm.ini')"
    "--path=$scratch"
    "--savepath=$scratch"
)
if ($ExtraPath) {
    $arguments += "--extrapath=$((Resolve-Path -LiteralPath $ExtraPath).Path)"
}
$arguments += 'director:directortest'

Write-Host "Fixture and synthetic saves: $scratch"
$ErrorActionPreference = 'Continue'
$output = & $executable @arguments 2>&1 | ForEach-Object { "$_" }
$exitCode = $LASTEXITCODE
$ErrorActionPreference = 'Stop'
$output | Write-Output

if ($exitCode -ne 0 -or
    -not ($output -match '^-- "SAFECRACKER_FILEIO_SMOKE_DONE"$') -or
    ($output -match 'BUILDBOT|ASSERTION FAILED')) {
    throw 'Director FileIO smoke test failed.'
}
