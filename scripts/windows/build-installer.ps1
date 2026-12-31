[CmdletBinding()]
param(
    [string]$Version
)

$ErrorActionPreference = "Stop"
$repoRoot = (Resolve-Path (Join-Path $PSScriptRoot "../..")).Path
Set-Location $repoRoot

if (-not $Version) {
    $project = Get-Content -Raw (Join-Path $repoRoot "pyproject.toml")
    $match = [regex]::Match($project, '(?m)^version\s*=\s*"([^"]+)"')
    if (-not $match.Success) {
        throw "Could not determine the package version from pyproject.toml"
    }
    $Version = $match.Groups[1].Value
}

$pythonCommand = (Get-Command py -ErrorAction SilentlyContinue).Source
if (-not $pythonCommand) {
    $pythonCommand = (Get-Command python -ErrorAction SilentlyContinue).Source
}
if (-not $pythonCommand) {
    throw "Python 3 is required to build the Windows installer"
}

& $pythonCommand -m PyInstaller --onefile --clean --noconfirm `
    --specpath "$env:TEMP\rellune-pyinstaller" `
    --name rellune --paths . packaging/windows/entrypoint.py

$iscc = (Get-Command iscc -ErrorAction SilentlyContinue).Source
if (-not $iscc) {
    $knownPaths = @(
        "${env:ProgramFiles(x86)}\Inno Setup 6\ISCC.exe",
        "$env:LOCALAPPDATA\Programs\Inno Setup 6\ISCC.exe"
    )
    foreach ($knownPath in $knownPaths) {
        if (Test-Path $knownPath) {
            $iscc = $knownPath
            break
        }
    }
}
if (-not $iscc) {
    throw "Inno Setup 6 (ISCC.exe) is required to build the Windows installer"
}

& $iscc "/DAppVersion=$Version" "packaging/windows/Rellune.iss"
if ($LASTEXITCODE -ne 0) {
    throw "Inno Setup failed with exit code $LASTEXITCODE"
}

$installer = Get-ChildItem "dist/installer/Rellune-$Version-Windows-x64-Setup.exe"
$hash = (Get-FileHash $installer.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
"$hash  $($installer.Name)" | Set-Content -Encoding ascii "$($installer.FullName).sha256"
Write-Host "Created $($installer.FullName)"
