@echo off
setlocal
cd /d "%~dp0"
if exist SmartDownloader.exe (
    SmartDownloader.exe
) else (
    python smart.py
)
pause
