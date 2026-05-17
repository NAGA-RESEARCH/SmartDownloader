param(
    [switch] $IncludeAria2
)

$ErrorActionPreference = "Stop"
$ProgressPreference = "SilentlyContinue"

$Root = Split-Path -Parent $MyInvocation.MyCommand.Path
$TempRoot = Join-Path $Root "temp\dependency_install"

New-Item -ItemType Directory -Force -Path $TempRoot | Out-Null

function Download-File {
    param(
        [string] $Url,
        [string] $OutFile
    )

    Write-Host "Downloading $Url"
    Invoke-WebRequest -Uri $Url -OutFile $OutFile -UseBasicParsing
}

function Copy-FirstMatch {
    param(
        [string] $SearchRoot,
        [string] $FileName,
        [string] $Destination
    )

    $Match = Get-ChildItem -LiteralPath $SearchRoot -Recurse -Filter $FileName | Select-Object -First 1
    if (-not $Match) {
        throw "Could not find $FileName inside $SearchRoot"
    }

    Copy-Item -LiteralPath $Match.FullName -Destination $Destination -Force
    Write-Host "Installed $FileName"
}

Write-Host "Installing portable downloader dependencies into:"
Write-Host $Root
Write-Host ""

$YtDlpUrl = "https://github.com/yt-dlp/yt-dlp/releases/latest/download/yt-dlp.exe"
$YtDlpOut = Join-Path $Root "yt-dlp.exe"
Download-File -Url $YtDlpUrl -OutFile $YtDlpOut
Write-Host "Installed yt-dlp.exe"

$FfmpegUrl = "https://www.gyan.dev/ffmpeg/builds/ffmpeg-release-essentials.zip"
$FfmpegZip = Join-Path $TempRoot "ffmpeg-release-essentials.zip"
$FfmpegExtract = Join-Path $TempRoot "ffmpeg"
Download-File -Url $FfmpegUrl -OutFile $FfmpegZip
if (Test-Path -LiteralPath $FfmpegExtract) {
    Remove-Item -LiteralPath $FfmpegExtract -Recurse -Force
}
Expand-Archive -LiteralPath $FfmpegZip -DestinationPath $FfmpegExtract -Force
Copy-FirstMatch -SearchRoot $FfmpegExtract -FileName "ffmpeg.exe" -Destination (Join-Path $Root "ffmpeg.exe")
Copy-FirstMatch -SearchRoot $FfmpegExtract -FileName "ffprobe.exe" -Destination (Join-Path $Root "ffprobe.exe")

if ($IncludeAria2) {
    Write-Host "Resolving latest aria2 Windows build from GitHub releases"
    $Release = Invoke-RestMethod -Uri "https://api.github.com/repos/aria2/aria2/releases/latest"
    $Asset = $Release.assets |
        Where-Object { $_.name -match "win-64bit.*\.zip$" } |
        Select-Object -First 1

    if (-not $Asset) {
        throw "Could not find a Windows 64-bit aria2 zip in the latest release."
    }

    $AriaZip = Join-Path $TempRoot $Asset.name
    $AriaExtract = Join-Path $TempRoot "aria2"
    Download-File -Url $Asset.browser_download_url -OutFile $AriaZip
    if (Test-Path -LiteralPath $AriaExtract) {
        Remove-Item -LiteralPath $AriaExtract -Recurse -Force
    }
    Expand-Archive -LiteralPath $AriaZip -DestinationPath $AriaExtract -Force
    Copy-FirstMatch -SearchRoot $AriaExtract -FileName "aria2c.exe" -Destination (Join-Path $Root "aria2c.exe")
}

Write-Host ""
Write-Host "Done. Run check_dependencies.ps1 to verify the folder."
