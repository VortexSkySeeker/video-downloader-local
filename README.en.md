<div align="center">
  <img src="assets/banner.png" width="100%" alt="Video Downloader Local">
  <p><a href="README.md">Русский</a> &nbsp; · &nbsp; <strong>English</strong></p>
  <p><strong>Download videos and music from your browser on Windows</strong></p>
  <p>🎬 Resolution picker &nbsp; · &nbsp; 🎧 MP3 audio &nbsp; · &nbsp; 💻 Runs locally</p>
  <p><a href="https://github.com/VortexSkySeeker/video-downloader-local/archive/refs/heads/main.zip"><strong>Download ZIP</strong></a> &nbsp; · &nbsp; <a href="#start">Quick start</a> &nbsp; · &nbsp; <a href="#quality">Quality</a> &nbsp; · &nbsp; <a href="#help">Help</a></p>
</div>

Paste a link to a single YouTube, TikTok or Instagram video, or a SoundCloud track. The app shows the title and available download options. Support for other sites depends on [yt-dlp](https://github.com/yt-dlp/yt-dlp).

<a id="start"></a>
## 🚀 Quick start

1. Install [Python for Windows](https://www.python.org/downloads/windows/). Run `python --version` in PowerShell to check that Windows can find Python. [Node.js](https://nodejs.org/) is also recommended for YouTube.
2. Download the ZIP above, extract the entire folder and double-click [`Start.cmd`](Start.cmd). On the first run, the script creates a `.venv` environment and downloads the dependencies, including FFmpeg.
3. The app opens in your browser. The interface is in Russian. Paste the URL into **Ссылка на трек или видео** (Track or video link) and click **Проверить ссылку** (Check link).
4. Confirm the title, choose an option under **Качество и формат** (Quality and format) and click **Скачать** (Download).

The app saves files in `%USERPROFILE%\Downloads` and shows the full path under **Файл в папке загрузок** (Downloaded file). If the name is taken, the app adds a number, such as `Concert (1).mp3`.

<a id="quality"></a>
## 🎚️ Choosing a format

| Goal | Select | Result |
| --- | --- | --- |
| Highest available quality | **Лучшее доступное** (Best available) | The app picks the best available video and audio streams |
| A specific resolution | **720p** or **1080p**, for example | The menu lists the resolutions available for the current link |
| Audio from a video | **♫ Музыка · MP3** (Music · MP3) | FFmpeg saves the soundtrack as an MP3 file |
| An audio-only track | **♫ Музыка · MP3** (Music · MP3) | The app selects this option automatically for audio-only links |

FFmpeg merges separate video and audio streams into a single file. The app handles one recording at a time. Playlists and live streams are unsupported.

<a id="help"></a>
## 🧰 FAQ

**Why do I need to check the link again?**

Click **Проверить ссылку** after changing the URL. Each recording may have a different set of available resolutions.

**Where does the interface run?**

[Gradio](https://github.com/gradio-app/gradio) starts a local server on `127.0.0.1`. If the browser tab doesn’t open automatically, copy the local address from the command window into your browser. The app needs internet access to retrieve details and download media from the source site.

**How do I stop the app?**

Wait for the download to finish, then close the command window. Double-click `Start.cmd` to start the app again.

---

<sub>By [VortexSkySeeker](https://github.com/VortexSkySeeker)　 /　 [Source code](app.py)　 /　 [Icon](assets/icon.svg)</sub>
