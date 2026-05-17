$ErrorActionPreference = "Stop"

$Root = Split-Path -Parent $MyInvocation.MyCommand.Path
$Required = @("yt-dlp.exe")
$Recommended = @("ffmpeg.exe", "ffprobe.exe")
$Optional = @("aria2c.exe")

function Test-Tool {
    param(
        [string] $Name,
        [string] $Level
    )

    $Path = Join-Path $Root $Name
    if (Test-Path -LiteralPath $Path) {
        Write-Host "[OK]      $Level $Name"
        return $true
    }

    Write-Host "[MISSING] $Level $Name"
    return $false
}

$MissingRequired = $false

foreach ($Tool in $Required) {
    if (-not (Test-Tool -Name $Tool -Level "required")) {
        $MissingRequired = $true
    }
}

foreach ($Tool in $Recommended) {
    Test-Tool -Name $Tool -Level "recommended" | Out-Null
}

foreach ($Tool in $Optional) {
    Test-Tool -Name $Tool -Level "optional" | Out-Null
}

if ($MissingRequired) {
    Write-Host ""
    Write-Host "Run install_dependencies.ps1 or place missing executables beside smart.py."
    exit 1
}

Write-Host ""
Write-Host "Core dependency check passed."
