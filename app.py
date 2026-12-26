"""AwiiDev · Transcription — vos audios et vidéos en texte et en sous-titres.

Basé sur faster-whisper (MIT, SYSTRAN) et les modèles Whisper (MIT, OpenAI).
Tout se passe sur la machine : les fichiers ne sont envoyés à aucun service.

Variables d'environnement :
  AWIIDEV_EDITION   "complete" = sans la limite de la démo (10 minutes par fichier)
  AWIIDEV_THREADS   nombre de cœurs du processeur à utiliser (défaut : tous)
"""
from __future__ import annotations

import html
import os
import sys
import tempfile
import time
from functools import lru_cache
from pathlib import Path

HERE = Path(__file__).resolve().parent
for p in (HERE, HERE.parent / "kit"):
    if (p / "awiidev_kit.py").exists():
        sys.path.insert(0, str(p))
        break

import av  # noqa: E402
import gradio as gr  # noqa: E402
import numpy as np  # noqa: E402
from faster_whisper import WhisperModel  # noqa: E402

import awiidev_kit as kit  # noqa: E402

FULL = os.environ.get("AWIIDEV_EDITION", "").lower() == "complete"
DEMO_MINUTES = 10
THREADS = int(os.environ.get("AWIIDEV_THREADS") or os.cpu_count() or 4)

MODELS = {"Rapide": "base", "Précise": "small"}
LANGS = {"Détection automatique": None, "Français": "fr", "Arabe": "ar", "Anglais": "en"}
LANG_NAMES = {"fr": "français", "ar": "arabe", "en": "anglais", "es": "espagnol", "de": "allemand", "it": "italien", "tr": "turc"}
TASKS = ["Transcrire (même langue)", "Traduire en anglais"]

i18n = gr.I18n(
    fr={
        "file": "Fichier audio ou vidéo (MP3, WAV, M4A, MP4…)", "quality": "Qualité", "lang": "Langue parlée",
        "task": "Résultat", "run": "Transcrire", "files": "Téléchargements (TXT, SRT, VTT)", "text": "Texte brut",
        "listen": "Écouter avec les sous-titres",
    },
    ar={
        "file": "ملف صوتي أو فيديو (MP3، WAV، M4A، MP4…)", "quality": "الجودة", "lang": "لغة الكلام",
        "task": "النتيجة", "run": "تحويل إلى نص", "files": "التحميلات (TXT، SRT، VTT)", "text": "النص الخام",
        "listen": "استمع مع الترجمة",
    },
)


@lru_cache(maxsize=2)
def model(name: str) -> WhisperModel:
    return WhisperModel(MODELS[name], device="cpu", compute_type="int8", cpu_threads=THREADS)


# ---------------------------------------------------------------- audio

def peaks(path: str, bars: int = 140) -> tuple[np.ndarray, float]:
    """Forme d'onde réelle du fichier (crêtes par tranche) et durée en secondes."""
    chunks = []
    with av.open(path) as box:
        stream = next(s for s in box.streams if s.type == "audio")
        res = av.AudioResampler(format="s16", layout="mono", rate=8000)
        for frame in box.decode(stream):
            for f in res.resample(frame):
                chunks.append(f.to_ndarray().reshape(-1))
    data = np.abs(np.concatenate(chunks).astype(np.float32)) if chunks else np.zeros(1, np.float32)
    duration = len(data) / 8000
    edges = np.linspace(0, len(data), bars + 1).astype(int)
    p = np.array([data[a:b].max() if b > a else 0 for a, b in zip(edges[:-1], edges[1:])])
    p = p / (p.max() or 1)
    return np.clip(p, 0.04, 1), duration


def wave_svg(p: np.ndarray, done: float) -> str:
    n = len(p)
    rects = []
    for i, v in enumerate(p):
        h = 6 + 88 * float(v)
        on = (i + 0.5) / n <= done
        rects.append(
            f'<rect x="{i * 10}" y="{(100 - h) / 2:.1f}" width="6" height="{h:.1f}" rx="3" '
            f'fill="{"var(--aw-accent)" if on else "var(--aw-text)"}" fill-opacity="{1 if on else .16}"/>'
        )
    return f'<svg viewBox="0 0 {n * 10} 100" preserveAspectRatio="none" aria-hidden="true">{"".join(rects)}</svg>'


def stamp(t: float, sep: str = ",") -> str:
    ms = int(round(t * 1000))
    h, ms = divmod(ms, 3_600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d}{sep}{ms:03d}"


def short(t: float) -> str:
    t = int(t)
    return f"{t // 3600:02d}:{t % 3600 // 60:02d}:{t % 60:02d}" if t >= 3600 else f"{t // 60:02d}:{t % 60:02d}"


def view(p, duration, segs, info, done, elapsed, finished) -> str:
    words = sum(len(s["text"].split()) for s in segs)
    lang = ""
    if info is not None:
        name = LANG_NAMES.get(info.language, info.language)
        lang = f"<span>Langue <b>{html.escape(name)}</b> ({info.language_probability:.0%})</span>"
    state = "Terminé" if finished else f"En cours… {done:.0%}"
    rows = "".join(
        f'<div class="aw-seg"><time>{short(s["start"])}</time><p dir="auto">{html.escape(s["text"])}</p></div>' for s in segs
    ) or '<div class="aw-empty2"><b>Écoute en cours…</b>Les premières phrases arrivent dans quelques secondes.</div>'
    return (
        f'<div class="aw-wavecard">{wave_svg(p, done)}'
        f'<div class="aw-stats"><span><b>{state}</b></span><span>Durée <b>{short(duration)}</b></span>'
        f"{lang}<span>Mots <b>{words}</b></span><span>Phrases <b>{len(segs)}</b></span>"
        f"<span>Temps de calcul <b>{elapsed:.0f} s</b></span></div></div>"
        f'<div class="aw-segs">{rows}</div>'
    )


def write_files(segs, stem: str) -> list[str]:
    out = Path(tempfile.mkdtemp(prefix="awiidev-transcription-"))
    txt = out / f"{stem}.txt"
    srt = out / f"{stem}.srt"
    vtt = out / f"{stem}.vtt"
    txt.write_text("\n".join(s["text"] for s in segs) + "\n", encoding="utf-8")
    srt.write_text(
        "\n".join(f"{i}\n{stamp(s['start'])} --> {stamp(s['end'])}\n{s['text']}\n" for i, s in enumerate(segs, 1)),
        encoding="utf-8",
    )
    vtt.write_text(
        "WEBVTT\n\n" + "\n".join(f"{stamp(s['start'], '.')} --> {stamp(s['end'], '.')}\n{s['text']}\n" for s in segs),
        encoding="utf-8",
    )
    return [str(txt), str(srt), str(vtt)]


EMPTY = ('<div class="aw-wavecard"><div class="aw-empty2"><b>Déposez un audio ou une vidéo.</b>'
         "Réunion, cours, interview, message vocal : le texte apparaît ici au fur et à mesure, avec l'heure de chaque phrase."
         '<p dir="rtl" lang="ar" class="aw-ar" style="margin-top:8px">ضع ملفاً صوتياً أو فيديو، ويظهر النص هنا تدريجياً.</p></div></div>')


def run(path, quality, lang, task):
    if not path:
        raise gr.Error("Ajoutez d'abord un fichier audio ou vidéo.")
    try:
        p, duration = peaks(path)
    except Exception:
        raise gr.Error("Ce fichier ne contient pas de son lisible.")
    if not FULL and duration > DEMO_MINUTES * 60:
        raise gr.Error(f"La démo accepte {DEMO_MINUTES} minutes par fichier. Ce fichier dure {short(duration)}.")

    t0 = time.time()
    yield view(p, duration, [], None, 0, 0, False), None, "", gr.update()
    segments, info = model(quality).transcribe(
        path,
        language=LANGS[lang],
        task="translate" if task == TASKS[1] else "transcribe",
        beam_size=1,
        vad_filter=True,
        vad_parameters={"min_silence_duration_ms": 500},
    )
    segs = []
    for s in segments:
        text = s.text.strip()
        if not text:
            continue
        segs.append({"start": s.start, "end": s.end, "text": text})
        yield view(p, duration, segs, info, min(1, s.end / max(duration, 1)), time.time() - t0, False), None, "", gr.update()

    if not segs:
        raise gr.Error("Aucune parole détectée dans ce fichier.")
    files = write_files(segs, Path(path).stem or "transcription")
    subtitles = [{"timestamp": [s["start"], s["end"]], "text": s["text"]} for s in segs]
    yield (
        view(p, duration, segs, info, 1, time.time() - t0, True),
        files,
        "\n".join(s["text"] for s in segs),
        gr.update(value=path, subtitles=subtitles, visible=True),
    )


# ---------------------------------------------------------------- interface

with gr.Blocks(title="Transcription — AwiiDev") as demo:
    gr.HTML(kit.header("Transcription"), elem_classes="aw-html")
    gr.HTML(
        elem_classes="aw-html",
        value=kit.hero(
            "Audio et vidéo",
            "Vos audios et vidéos, en texte.",
            "Réunions, cours, interviews, messages vocaux : le texte arrive phrase par phrase, avec l'heure de chaque passage, "
            "et les sous-titres prêts pour vos vidéos. En français, en arabe ou en anglais, sans rien envoyer sur internet.",
            "حوّل اجتماعاتك ودروسك ورسائلك الصوتية إلى نص وترجمة مصاحبة، بالفرنسية أو العربية أو الإنجليزية.",
            pill="full" if FULL else "pro",
        ),
    )
    if not FULL:
        gr.HTML(kit.pro_notice(f"Cette démo accepte des fichiers de {DEMO_MINUTES} minutes au plus."), elem_classes="aw-html")

    with gr.Row(equal_height=False):
        with gr.Column(scale=2, min_width=300, elem_classes="aw-deck"):
            src = gr.Audio(sources=["upload", "microphone"], type="filepath", label="Audio ou vidéo · ملف صوتي أو فيديو")
            quality = gr.Radio(list(MODELS), value="Précise", label=i18n("quality"))
            lang = gr.Radio(list(LANGS), value="Détection automatique", label=i18n("lang"))
            task = gr.Radio(TASKS, value=TASKS[0], label=i18n("task"))
            go = gr.Button(i18n("run"), variant="primary", size="lg")
        with gr.Column(scale=3):
            board = gr.HTML(EMPTY, elem_classes="aw-html")
            files = gr.File(label=i18n("files"), file_count="multiple", interactive=False)
            player = gr.Audio(label="Écouter avec les sous-titres · استمع مع الترجمة", interactive=False, visible=False)
            with gr.Accordion(i18n("text"), open=False):
                text = gr.Textbox(show_label=False, lines=8, buttons=["copy"])

    gr.HTML(
        elem_classes="aw-html",
        value=kit.footer(
            [
                ("faster-whisper", "MIT", "https://github.com/SYSTRAN/faster-whisper"),
                ("Whisper", "MIT", "https://github.com/openai/whisper"),
                ("CTranslate2", "MIT", "https://github.com/OpenNMT/CTranslate2"),
                ("PyAV", "BSD-3", "https://github.com/PyAV-Org/PyAV"),
                ("Gradio", "Apache 2.0", "https://github.com/gradio-app/gradio"),
            ]
        ),
    )

    go.click(run, [src, quality, lang, task], [board, files, text, player], concurrency_limit=1)


if __name__ == "__main__":
    kit.launch(demo, skin="onde", i18n=i18n)
