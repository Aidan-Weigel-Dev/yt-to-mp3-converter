import os
import importlib
import threading
from pathlib import Path

import msvcrt

_abort: bool = False


def _watch_for_keypress() -> None:
    global _abort
    msvcrt.getch()
    _abort = True
    print("\nKey pressed - terminating...")
    os._exit(1)


def get_output_path(downloads_dir: Path, base_name: str = "yt_song") -> Path:
    candidate: Path = downloads_dir / f"{base_name}.mp3"
    if not candidate.exists():
        return candidate

    counter: int = 1
    while True:
        candidate = downloads_dir / f"{base_name} ({counter}).mp3"
        if not candidate.exists():
            return candidate
        counter += 1


def download_as_mp3(url: str) -> None:
    try:
        yt_dlp = importlib.import_module("yt_dlp")
    except ModuleNotFoundError as exc:
        if exc.name != "yt_dlp":
            raise
        raise RuntimeError(
            "yt-dlp is not installed. Install it with: python -m pip install yt-dlp"
        ) from exc

    downloads_dir: Path = Path.home() / "Downloads"
    downloads_dir.mkdir(parents=True, exist_ok=True)

    output_path: Path = get_output_path(downloads_dir)
    output_template: str = str(output_path.with_suffix(""))

    ydl_opts: dict[str, object] = {
        "format": "bestaudio/best",
        "outtmpl": output_template + ".%(ext)s",
        "postprocessors": [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "192",
            }
        ],
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

    print(f"Saved to: {output_path}")


if __name__ == "__main__":
    url: str = input("Enter YouTube URL: ").strip()
    listener: threading.Thread = threading.Thread(target=_watch_for_keypress, daemon=True)
    listener.start()

    print("Press any key at any time to abort the download.")
    # url: str = input("Enter YouTube URL: ").strip()
    download_as_mp3(url)
