@echo off
setlocal
set "NO_PROXY=localhost,127.0.0.1,::1,%NO_PROXY%"
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" python -m venv .venv
if errorlevel 1 goto failed
".venv\Scripts\python.exe" -c "import gradio,imageio_ffmpeg,yt_dlp,yt_dlp_ejs" 2>nul
if errorlevel 1 ".venv\Scripts\python.exe" -m pip install "yt-dlp[default]" imageio-ffmpeg gradio
if errorlevel 1 goto failed
".venv\Scripts\python.exe" app.py
:failed
pause

