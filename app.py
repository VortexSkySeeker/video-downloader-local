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
audio = "♫ Музыка · MP3"


def inspect(url):
    if not url.strip().startswith(("http://", "https://")):
        raise gr.Error("Вставьте ссылку на трек или видео.")
    with YoutubeDL(opts) as client:
        info = client.extract_info(url.strip(), download=False)
    if info.get("entries") is not None or info.get("is_live"):
        raise gr.Error("Выберите отдельный опубликованный ролик.")
    heights = sorted({f["height"] for f in info.get("formats", [])
                      if f.get("height") and f.get("vcodec") != "none" and not f.get("has_drm")}, reverse=True)
    formats = info.get("formats") or [info]
    music_only = all(f.get("vcodec") == "none" for f in formats)
    choices = [audio] if music_only else [best, *[f"{h}p" for h in heights], audio]
    return info["title"], gr.Dropdown(choices=choices, value=choices[0]), url.strip()


def download(url, checked, quality):
    if not checked or url.strip() != checked:
        raise gr.Error("Проверьте ссылку перед скачиванием.")
    if quality == audio:
        settings = dict(format="ba/b", postprocessors=[dict(
            key="FFmpegExtractAudio", preferredcodec="mp3", preferredquality="0")])
    else:
        limit = "" if quality == best else f"[height={int(quality[:-1])}]"
        settings = dict(format=f"bv*{limit}+ba/b{limit}")
    dest = Path.home() / "Downloads"
    dest.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dest) as folder:
        with YoutubeDL(dict(opts, **settings,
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


style = """
.gradio-container {max-width: 760px !important; margin: auto; padding-top: 5vh !important}
#mast {background: linear-gradient(110deg,#142543,#30306a); color: white;
       border-radius: 20px; padding: 28px 32px; border-left: 6px solid #65dfc7}
#mast h1 {font-size: clamp(26px,5vw,40px); margin: 0; color: white}
#mast p {color: #c5d6e8; margin: 8px 0 0}
#save {background: #245c55; color: white; border-radius: 12px}
#credit {text-align: center; padding: 16px; font-size: 14px}
"""

with gr.Blocks(title="Видео и музыка") as app:
    gr.HTML('<header id="mast"><h1>Видео и музыка</h1>'
            '<p>SoundCloud · YouTube · TikTok · Instagram</p></header>')
    url = gr.Textbox(label="Ссылка на трек или видео", placeholder="https://…")
    check = gr.Button("⌕  Проверить ссылку")
    title = gr.Textbox(label="Название", interactive=False)
    quality = gr.Dropdown([best, audio], value=best, label="Качество и формат")
    checked = gr.State("")
    save = gr.Button("↓  Скачать", variant="primary", elem_id="save")
    result = gr.Textbox(label="Файл в папке загрузок", interactive=False)
    gr.HTML('<footer id="credit">by VortexSkySeeker</footer>')
    check.click(inspect, url, [title, quality, checked])
    save.click(download, [url, checked, quality], result)

if __name__ == "__main__":
    app.launch(inbrowser=True, server_name="127.0.0.1", share=False, show_error=True, css=style)
