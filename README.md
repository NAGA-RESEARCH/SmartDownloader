# SmartDownloader — Portable YT-DLP Downloader Suite

A portable Windows terminal downloader built by **NAGA Research** around `yt-dlp`, `ffmpeg`, and optional `aria2c`, designed to run from its own folder without depending on system `PATH` or global installs.

[![Release v1.0.0](https://img.shields.io/badge/Release-v1.0.0-111111?style=for-the-badge)](https://github.com/NAGA-RESEARCH/SmartDownloader/releases/tag/v1.0.0)
[![Python 3.8+](https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge)](https://www.python.org/)
[![Maintained by NAGA RESEARCH](https://img.shields.io/badge/Maintained%20by-NAGA%20RESEARCH-111111)](https://github.com/NAGA-RESEARCH)

---

## Features

- **Standard, 1080p & 4K Video Downloads:** Clean quality selection with `yt-dlp` and `ffmpeg` muxing.
- **MP3 Audio Extraction:** Automatic audio extraction with embedded thumbnails (`embed_thumbnail_for_audio`).
- **Playlists, Subtitles & Thumbnails:** Dedicated download modes for playlists, `en,hi` subtitles, thumbnails, and combined media.
- **Format Information Viewer:** Inspect available video/audio streams before downloading.
- **Download Archive & Logs:** Tracks completed downloads in `YT_Downloads/archive.txt` plus `logs/history.log` and `logs/errors.log`.
- **Portable Folder Philosophy:** Runs self-contained beside `yt-dlp.exe`, `ffmpeg.exe`, `ffprobe.exe`, and optional `aria2c.exe`.

---

## Quick Start

### Option 1: Portable Release
Download the latest release from [Releases](https://github.com/NAGA-RESEARCH/SmartDownloader/releases) and run `SmartDownloader.exe` (or double-click `run.bat`).

### Option 2: From Source (Windows PowerShell)

```powershell
git clone https://github.com/NAGA-RESEARCH/SmartDownloader.git
cd SmartDownloader
.\install_dependencies.ps1
.\check_dependencies.ps1
python smart.py
```

To include optional `aria2c` parallel downloading support:

```powershell
.\install_dependencies.ps1 -IncludeAria2
```

> `aria2c.exe` is disabled by default in `config/settings.json` (`"use_aria2c_if_available": false`) because some googlevideo streams time out across split connections.

Dependency sources used by `install_dependencies.ps1`:
- `yt-dlp`: https://github.com/yt-dlp/yt-dlp/releases
- `ffmpeg` / `ffprobe`: https://www.gyan.dev/ffmpeg/builds/
- `aria2`: https://aria2.org/

---

## Output Structure

- `YT_Downloads/Videos`
- `YT_Downloads/Audio`
- `YT_Downloads/Playlists`
- `YT_Downloads/Thumbnails`
- `YT_Downloads/Subtitles`
- `logs/history.log` & `logs/errors.log`

---

## Configuration (`config/settings.json`)

| Key | Default | Purpose |
|-----|---------|---------|
| `default_video_quality` | `bestvideo+bestaudio/best` | Default `yt-dlp` format selector |
| `audio_format` | `mp3` | Output format for audio extraction |
| `subtitle_languages` | `en,hi` | Default subtitle languages |
| `write_archive` | `true` | Skip already-downloaded URLs via `archive.txt` |
| `use_aria2c_if_available` | `false` | Enable `aria2c` external downloader |
| `retries` / `fragment_retries` | `10` | Automatic retry count |
| `cookies_file` | `config/cookies.txt` | Netscape cookies file path |
| `cookies_from_browser` | `""` | Browser name (e.g. `"chrome"`) when not using `cookies.txt` |

---

## YouTube Bot / 429 Errors

If YouTube shows `HTTP Error 429` or `Sign in to confirm you're not a bot`:

1. **Portable cookies file:** Export cookies in Netscape format to `config/cookies.txt` and re-run `SmartDownloader.exe`.
2. **Browser cookies:** Set `"cookies_from_browser": "chrome"` (or your browser) in `config/settings.json` and leave `cookies_file` unused.

> Never share your `cookies.txt` file — it contains session credentials.

---

Maintained by **[NAGA Research](https://github.com/NAGA-RESEARCH)**.
