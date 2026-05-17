# Naga Labs SmartDownloader Portable v1.0.0

## Release Asset

Upload this ZIP to GitHub Releases, not as a normal repository file:

`E:\NagaLabs_SmartDownloader_Portable_v1.0.0.zip`

## What Is Included

- `SmartDownloader.exe`
- `yt-dlp.exe`
- `ffmpeg.exe`
- `ffprobe.exe`
- `aria2c.exe`
- Portable config, logs, temp, and output folders
- README and helper scripts

## User Instructions

1. Download and extract the ZIP.
2. Open the extracted `portable_downloader` folder.
3. Run `SmartDownloader.exe`.
4. Downloaded files appear in `YT_Downloads`.

## Notes

- No Python installation is required on the target PC.
- No system yt-dlp or ffmpeg installation is required.
- If YouTube shows `HTTP Error 429` or `Sign in to confirm you're not a bot`, add a Netscape-format cookies file at `config\cookies.txt`.
- Do not share real `cookies.txt` files.

## GitHub Upload Plan

- Commit this source folder to the repository.
- Do not commit the bundled EXE/dependency binaries.
- Create a GitHub Release named `v1.0.0`.
- Attach `NagaLabs_SmartDownloader_Portable_v1.0.0.zip` as the release asset.
