# Video Downloader Local

## Русский

Локальная программа для Windows, которая скачивает отдельные ролики с YouTube, TikTok, Instagram и других сайтов, поддерживаемых yt-dlp. В браузере можно посмотреть доступные разрешения и выбрать нужное. В режиме **«Лучшее доступное»** программа выбирает качество автоматически. Если видео и звук отдаются отдельно, FFmpeg объединяет их в один файл.

1. Установите Python с командой `python` в PATH. Для YouTube также рекомендуется Node.js.
2. Скачайте и распакуйте репозиторий, затем запустите `Start.cmd`. При первом запуске потребуется интернет для установки зависимостей. Интерфейс откроется в браузере.
3. Вставьте адрес ролика и нажмите **«Проверить ссылку»**. Выберите качество и нажмите **«Скачать»**.

Вставьте ссылку на трек SoundCloud, чтобы скачать музыку в MP3. Для видео можно выбрать «♫ Музыка · MP3», чтобы сохранить только звук.

Готовый файл появится в `%USERPROFILE%\Downloads`. Полный путь отобразится в интерфейсе. Чтобы остановить программу, закройте окно командной строки.

## English

A local Windows app for downloading individual videos from YouTube, TikTok, Instagram and other sites supported by yt-dlp. The browser interface lists the available resolutions. Select one or let the app pick the best available quality. When the source provides separate video and audio tracks, FFmpeg combines them into one file.

1. Install Python and make sure the `python` command is on your PATH. Node.js is also recommended for YouTube.
2. Download and extract the repository, then run `Start.cmd`. The first launch needs an internet connection to install dependencies. The interface opens in your browser.
3. Paste a video URL and click **Проверить ссылку** (Check link). Pick a resolution or **Лучшее доступное** (Best available), then click **Скачать** (Download).

Paste a SoundCloud track URL to download music as MP3. For videos, select **♫ Музыка · MP3** to save the audio track.

The app saves the file in `%USERPROFILE%\Downloads` and displays its full path. Close the command window to stop the app.

