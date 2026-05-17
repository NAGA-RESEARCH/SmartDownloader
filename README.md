# Naga Labs Portable Smart YT-DLP Downloader Suite

Portable terminal downloader based on the project architecture document.

## Folder Philosophy

This app is designed to run from its own folder without depending on system `PATH` or global installs.

Required executable:

- `yt-dlp.exe`

Recommended executables:

- `ffmpeg.exe`
- `ffprobe.exe`

Optional executable:

- `aria2c.exe`

Place these files directly beside `smart.py`.

`aria2c.exe` is installed as an optional tool, but it is disabled by default in `config\settings.json` because some YouTube/Googlevideo links can timeout when split across parallel connections.

## Run

For the portable release, run:

```powershell
SmartDownloader.exe
```

You can also double-click `SmartDownloader.exe` or `run.bat`.

For source/development mode:

```powershell
cd F:\naga_labs\portable_downloader
python smart.py
```

## Install Dependencies

Run this from PowerShell:

```powershell
cd F:\naga_labs\portable_downloader
.\install_dependencies.ps1
```

To include optional parallel downloading support:

```powershell
.\install_dependencies.ps1 -IncludeAria2
```

Then verify:

```powershell
.\check_dependencies.ps1
```

Sources used by the installer:

- yt-dlp official GitHub releases: https://github.com/yt-dlp/yt-dlp/releases
- FFmpeg Windows builds by gyan.dev: https://www.gyan.dev/ffmpeg/builds/
- aria2 official/GitHub releases: https://aria2.org/

## Current Features

- Standard video download
- MP3 audio extraction
- Playlist download
- Thumbnail download
- Subtitle download
- Combined media download
- 1080p mode
- 4K mode
- Format information viewer
- Dynamic path handling
- Download archive tracking
- History and error logs

## Output Folders

- `YT_Downloads\Videos`
- `YT_Downloads\Audio`
- `YT_Downloads\Playlists`
- `YT_Downloads\Thumbnails`
- `YT_Downloads\Subtitles`

Logs are stored in `logs`.

## YouTube Bot / 429 Errors

If YouTube shows `HTTP Error 429` or `Sign in to confirm you're not a bot`, use cookies.

Portable option:

1. Export YouTube/browser cookies as Netscape `cookies.txt`.
2. Save it as `config\cookies.txt`.
3. Run `SmartDownloader.exe` again.

Current-PC option:

Edit `config\settings.json` and set `cookies_from_browser` to one browser name, for example:

```json
"cookies_from_browser": "chrome"
```

Leave `cookies_from_browser` empty when using `config\cookies.txt`.

Do not share your cookies file. It can contain login/session access.
