import os
import shutil
import tempfile
from pathlib import Path

import gradio as gr
import imageio_ffmpeg
from yt_dlp import YoutubeDL
from yt_dlp.utils import sanitize_filename

ffmpeg = Path(__file__).parent.resolve() / ".venv/Scripts/ffmpeg.exe"
if not ffmpeg.exists():
    shutil.copyfile(imageio_ffmpeg.get_ffmpeg_exe(), ffmpeg)
opts = dict(noplaylist=True, quiet=True, ffmpeg_location=str(ffmpeg),
            socket_timeout=30, js_runtimes={"node": {}})
best = "Лучшее доступное"


def inspect(url):
    if not url.strip().startswith(("http://", "https://")):
        raise gr.Error("Вставьте ссылку на видео.")
    with YoutubeDL(opts) as client:
        info = client.extract_info(url.strip(), download=False)
    if info.get("entries") is not None or info.get("is_live"):
        raise gr.Error("Выберите отдельный опубликованный ролик.")
    heights = sorted({f["height"] for f in info.get("formats", [])
                      if f.get("height") and f.get("vcodec") != "none" and not f.get("has_drm")}, reverse=True)
    return info["title"], gr.Dropdown(choices=[best]+[f"{h}p" for h in heights], value=best), url.strip()


def download(url, checked, quality):
    if not checked or url.strip() != checked:
        raise gr.Error("Проверьте ссылку перед скачиванием.")
    limit = "" if quality == best else f"[height={int(quality[:-1])}]"
    dest = Path.home() / "Downloads"
    dest.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dest) as folder:
        with YoutubeDL(dict(opts, format=f"bv*{limit}+ba/b{limit}",
                            outtmpl=folder + "/video.%(ext)s")) as client:
            info = client.extract_info(checked)
        source, = Path(folder).glob("video.*")
        name = sanitize_filename(info["title"]).strip(". ")[:120] or "Видео"
        for index in range(10000):
            target = dest / (name + (f" ({index})" if index else "") + source.suffix)
            try:
                os.rename(source, target)
                return str(target)
            except FileExistsError:
                continue
        raise gr.Error("Слишком много одноимённых файлов.")


with gr.Blocks(title="Скачать видео") as app:
    gr.Markdown("# Скачать видео\nYouTube · TikTok · Instagram")
    url = gr.Textbox(label="Ссылка на видео", placeholder="https://…")
    check = gr.Button("Проверить ссылку")
    title = gr.Textbox(label="Видео", interactive=False)
    quality = gr.Dropdown([best], value=best, label="Качество")
    checked = gr.State("")
    save = gr.Button("Скачать", variant="primary")
    result = gr.Textbox(label="Файл в папке загрузок", interactive=False)
    check.click(inspect, url, [title, quality, checked])
    save.click(download, [url, checked, quality], result)

app.launch(inbrowser=True, server_name="127.0.0.1", share=False, show_error=True)
