# GitHub Upload Steps

## 1. Create Repository

Create a new GitHub repository, for example:

`naga-labs-smartdownloader`

## 2. Push Source

From this folder:

```powershell
cd E:\NagaLabs_SmartDownloader_GitHub_Ready
git init
git add .
git commit -m "Initial portable downloader source"
git branch -M main
git remote add origin https://github.com/<your-username>/naga-labs-smartdownloader.git
git push -u origin main
```

## 3. Create Release

On GitHub:

1. Open the repository.
2. Go to Releases.
3. Click `Draft a new release`.
4. Tag: `v1.0.0`
5. Title: `Naga Labs SmartDownloader Portable v1.0.0`
6. Upload:

```text
E:\NagaLabs_SmartDownloader_Portable_v1.0.0.zip
```

7. Paste release notes from `RELEASE_NOTES_v1.0.0.md`.
8. Publish release.

## Why Release Asset?

GitHub blocks files larger than 100 MiB in normal Git repositories, and the bundled FFmpeg files are around that limit. Release assets are the right place for the portable ZIP.
