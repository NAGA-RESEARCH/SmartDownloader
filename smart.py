import json
import os
import subprocess
import sys
from datetime import datetime
from pathlib import Path


if getattr(sys, "frozen", False):
    ROOT_DIR = Path(sys.executable).resolve().parent
else:
    ROOT_DIR = Path(__file__).resolve().parent
YTDLP = ROOT_DIR / "yt-dlp.exe"
FFMPEG = ROOT_DIR / "ffmpeg.exe"
FFPROBE = ROOT_DIR / "ffprobe.exe"
ARIA2C = ROOT_DIR / "aria2c.exe"

DOWNLOADS_DIR = ROOT_DIR / "YT_Downloads"
VIDEOS_DIR = DOWNLOADS_DIR / "Videos"
AUDIO_DIR = DOWNLOADS_DIR / "Audio"
PLAYLISTS_DIR = DOWNLOADS_DIR / "Playlists"
THUMBNAILS_DIR = DOWNLOADS_DIR / "Thumbnails"
SUBTITLES_DIR = DOWNLOADS_DIR / "Subtitles"
ARCHIVE_FILE = DOWNLOADS_DIR / "archive.txt"
TEMP_DIR = ROOT_DIR / "temp"
LOGS_DIR = ROOT_DIR / "logs"
CONFIG_DIR = ROOT_DIR / "config"
SETTINGS_FILE = CONFIG_DIR / "settings.json"
HISTORY_LOG = LOGS_DIR / "history.log"
ERROR_LOG = LOGS_DIR / "errors.log"
BANNER_FILE = ROOT_DIR / "assets" / "banner.txt"


DEFAULT_SETTINGS = {
    "default_video_quality": "bestvideo+bestaudio/best",
    "audio_format": "mp3",
    "audio_quality": "0",
    "subtitle_languages": "en,hi",
    "write_archive": True,
    "use_aria2c_if_available": False,
    "retries": 10,
    "fragment_retries": 10,
    "socket_timeout": 30,
    "embed_thumbnail_for_audio": True,
    "restrict_filenames": False,
    "cookies_file": "config/cookies.txt",
    "cookies_from_browser": "",
}


def ensure_structure():
    for directory in [
        VIDEOS_DIR,
        AUDIO_DIR,
        PLAYLISTS_DIR,
        THUMBNAILS_DIR,
        SUBTITLES_DIR,
        TEMP_DIR,
        LOGS_DIR,
        CONFIG_DIR,
        ROOT_DIR / "assets",
    ]:
        directory.mkdir(parents=True, exist_ok=True)

    if not SETTINGS_FILE.exists():
        SETTINGS_FILE.write_text(
            json.dumps(DEFAULT_SETTINGS, indent=2),
            encoding="utf-8",
        )

    ARCHIVE_FILE.touch(exist_ok=True)
    HISTORY_LOG.touch(exist_ok=True)
    ERROR_LOG.touch(exist_ok=True)


def load_settings():
    try:
        settings = json.loads(SETTINGS_FILE.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        settings = {}
    return {**DEFAULT_SETTINGS, **settings}


def resolve_portable_path(value):
    if not value:
        return None

    path = Path(value)
    if not path.is_absolute():
        path = ROOT_DIR / path
    return path


def timestamp():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def log_history(message):
    with HISTORY_LOG.open("a", encoding="utf-8") as file:
        file.write(f"[{timestamp()}] {message}\n")


def log_error(message):
    with ERROR_LOG.open("a", encoding="utf-8") as file:
        file.write(f"[{timestamp()}] {message}\n")


def print_banner():
    if BANNER_FILE.exists():
        print(BANNER_FILE.read_text(encoding="utf-8"))
    else:
        print("Naga Labs Portable Smart YT-DLP Downloader Suite")
    print(f"Root: {ROOT_DIR}")
    print()


def require_ytdlp():
    if YTDLP.exists():
        return True

    print("Missing dependency: yt-dlp.exe")
    print(f"Place yt-dlp.exe inside: {ROOT_DIR}")
    log_error("yt-dlp.exe missing")
    return False


def base_command(settings):
    command = [
        str(YTDLP),
        "--paths",
        f"temp:{TEMP_DIR}",
        "--no-mtime",
        "--retries",
        str(settings["retries"]),
        "--fragment-retries",
        str(settings["fragment_retries"]),
        "--socket-timeout",
        str(settings["socket_timeout"]),
    ]

    if FFMPEG.exists():
        command.extend(["--ffmpeg-location", str(ROOT_DIR)])

    if settings["write_archive"]:
        command.extend(["--download-archive", str(ARCHIVE_FILE)])

    if settings["restrict_filenames"]:
        command.append("--restrict-filenames")

    cookies_file = resolve_portable_path(settings.get("cookies_file", ""))
    if cookies_file and cookies_file.exists():
        command.extend(["--cookies", str(cookies_file)])
    elif settings.get("cookies_from_browser"):
        command.extend(["--cookies-from-browser", settings["cookies_from_browser"]])

    if settings["use_aria2c_if_available"] and ARIA2C.exists():
        command.extend(["--downloader", str(ARIA2C), "--downloader-args", "aria2c:-x 8 -s 8 -k 1M"])

    return command


def output_template(directory):
    relative_dir = directory.relative_to(ROOT_DIR)
    return str(relative_dir / "%(title).200s [%(id)s].%(ext)s")


def video_command(url, settings):
    return base_command(settings) + [
        "-f",
        settings["default_video_quality"],
        "-o",
        output_template(VIDEOS_DIR),
        url,
    ]


def audio_command(url, settings):
    command = base_command(settings) + [
        "-x",
        "--audio-format",
        settings["audio_format"],
        "--audio-quality",
        settings["audio_quality"],
        "-o",
        output_template(AUDIO_DIR),
    ]

    if settings["embed_thumbnail_for_audio"]:
        command.extend(["--embed-thumbnail", "--add-metadata"])

    command.append(url)
    return command


def playlist_command(url, settings):
    relative_dir = PLAYLISTS_DIR.relative_to(ROOT_DIR)
    return base_command(settings) + [
        "--yes-playlist",
        "-o",
        str(relative_dir / "%(playlist_title).150s" / "%(playlist_index)03d - %(title).200s [%(id)s].%(ext)s"),
        url,
    ]


def thumbnail_command(url, settings):
    return base_command(settings) + [
        "--skip-download",
        "--write-thumbnail",
        "--convert-thumbnails",
        "jpg",
        "-o",
        output_template(THUMBNAILS_DIR),
        url,
    ]


def subtitle_command(url, settings):
    return base_command(settings) + [
        "--skip-download",
        "--write-subs",
        "--write-auto-subs",
        "--sub-langs",
        settings["subtitle_languages"],
        "--convert-subs",
        "srt",
        "-o",
        output_template(SUBTITLES_DIR),
        url,
    ]


def combined_command(url, settings):
    return base_command(settings) + [
        "--write-thumbnail",
        "--write-subs",
        "--write-auto-subs",
        "--sub-langs",
        settings["subtitle_languages"],
        "--embed-metadata",
        "-o",
        output_template(VIDEOS_DIR),
        url,
    ]


def video_1080_command(url, settings):
    return base_command(settings) + [
        "-f",
        "bv*[height<=1080]+ba/b[height<=1080]/best",
        "-o",
        output_template(VIDEOS_DIR),
        url,
    ]


def video_4k_command(url, settings):
    return base_command(settings) + [
        "-f",
        "bv*[height<=2160]+ba/b[height<=2160]/best",
        "-o",
        output_template(VIDEOS_DIR),
        url,
    ]


def formats_command(url, settings):
    return base_command(settings) + ["-F", url]


def run_command(command, label, url):
    print()
    print(f"Starting: {label}")
    print("Press Ctrl+C to cancel current operation.")
    print()

    log_history(f"START {label}: {url}")

    try:
        result = subprocess.run(command, cwd=ROOT_DIR)
    except KeyboardInterrupt:
        print("\nCancelled.")
        log_history(f"CANCELLED {label}: {url}")
        return
    except OSError as exc:
        print(f"Failed to run command: {exc}")
        log_error(f"{label}: {exc}")
        return

    if result.returncode == 0:
        print("\nComplete.")
        log_history(f"SUCCESS {label}: {url}")
    else:
        print(f"\nFailed with exit code {result.returncode}. See logs/errors.log.")
        log_error(f"{label} exit code {result.returncode}: {url}")


def read_url():
    url = input("Paste URL: ").strip()
    if not url:
        print("No URL entered.")
        return None
    return url


def menu():
    print("Choose operation:")
    print("1. Standard video download")
    print("2. MP3 audio extraction")
    print("3. Playlist download")
    print("4. Thumbnail download")
    print("5. Subtitle download")
    print("6. Combined media download")
    print("7. 1080p download mode")
    print("8. 4K download mode")
    print("9. Format information viewer")
    print("0. Exit")
    return input("Select: ").strip()


def main():
    ensure_structure()
    settings = load_settings()
    print_banner()

    if not require_ytdlp():
        return 1

    operations = {
        "1": ("Video", video_command),
        "2": ("Audio MP3", audio_command),
        "3": ("Playlist", playlist_command),
        "4": ("Thumbnail", thumbnail_command),
        "5": ("Subtitles", subtitle_command),
        "6": ("Combined Media", combined_command),
        "7": ("1080p Video", video_1080_command),
        "8": ("4K Video", video_4k_command),
        "9": ("Format Info", formats_command),
    }

    while True:
        choice = menu()
        if choice == "0":
            print("Goodbye.")
            return 0

        operation = operations.get(choice)
        if not operation:
            print("Invalid choice.")
            continue

        url = read_url()
        if not url:
            continue

        label, builder = operation
        command = builder(url, settings)
        run_command(command, label, url)
        print()


if __name__ == "__main__":
    raise SystemExit(main())
