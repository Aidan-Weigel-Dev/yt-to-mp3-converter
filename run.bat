@echo off
cd /d "%~dp0"
py -c "import yt_dlp" 2>nul || python -m pip install yt-dlp
where ffmpeg >nul 2>&1 || (
    winget install -e --id Gyan.FFmpeg --accept-source-agreements --accept-package-agreements
    echo FFmpeg installed. Close this window and run run.bat again.
    pause
    exit /b
)
py yt_to_mp3.py
pause