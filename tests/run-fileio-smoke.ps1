param(
    [Parameter(Mandatory = $true)]
    [string] $ScummVM,

    [string] $ExtraPath,

    [string] $CD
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

if ($CD) {
    $gamePath = (Resolve-Path -LiteralPath $CD).Path
    $supportPath = Split-Path -Parent $executable
    if ($ExtraPath) {
        $supportPath = (Resolve-Path -LiteralPath $ExtraPath).Path
    }
    Copy-Item -LiteralPath (Join-Path $PSScriptRoot 'fileio-xtra-smoke.lingo') -Destination $scratch
    $retailConfig = Join-Path $scratch 'safecracker.ini'
    '[scummvm]', 'enable_unsupported_game_warning=false' | Set-Content -LiteralPath $retailConfig
    $arguments = @(
        "--config=$retailConfig"
        "--path=$gamePath"
        "--savepath=$scratch"
        "--extrapath=$scratch"
        "--themepath=$supportPath"
        '--debugflags=fewframesonly'
        '--start-movie=startup=fileio-xtra-smoke.lingo'
        'safecracker:safecracker'
    )
    $ErrorActionPreference = 'Continue'
    $output = & $executable @arguments 2>&1 | ForEach-Object { "$_" }
    $exitCode = $LASTEXITCODE
    $ErrorActionPreference = 'Stop'
    if ($exitCode -ne 0 -or
        -not ($output -match '^-- "SAFECRACKER_FILEIO_XTRA_DONE"$') -or
        ($output -match 'LB::b_scummvmassert|Xtra not found')) {
        $output | Write-Output
        throw 'Safecracker FileIO Xtra smoke test failed.'
    }
    Write-Output 'Safecracker FileIO Xtra smoke test passed.'
}
