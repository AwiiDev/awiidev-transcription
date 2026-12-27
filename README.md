---
title: Transcription — AwiiDev
emoji: 🎙️
colorFrom: blue
colorTo: gray
sdk: gradio
sdk_version: 6.34.0
app_file: app.py
pinned: false
license: other
short_description: Your audio and video files to text and subtitles. Free.
---

# Transcription — AwiiDev

Turn your audio and video files into text and subtitles: meetings, lectures, interviews, voice messages.
The text comes **sentence by sentence**, with a timestamp for each passage, in **French, Arabic or English**.
Everything runs on your machine: no file is sent to the internet.

![Transcription](screenshots/cover.webp)

## What it does

- Reads **audio and video** files (MP3, WAV, M4A, OGG, MP4, MKV…) or a microphone recording.
- Shows the file's **real waveform**, with the progress of the transcription.
- Displays the text **as it goes**, with the timing of each sentence.
- Detects the language automatically, or uses the one you choose.
- Can **translate into English** directly from the audio.
- Exports to **TXT**, **SRT** and **VTT** (subtitles for YouTube, Premiere, CapCut…).
- Plays the audio back **with synchronised subtitles**.

Two quality levels: **Fast** (`base` model) and **Precise** (`small` model, recommended).
On an 8-core processor, Precise takes less time than the length of the audio
(43 seconds of meeting transcribed in 20 to 37 seconds).

## Installation

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows  (Linux/macOS: source .venv/bin/activate)
pip install -r requirements.txt
python app.py                   # then open http://127.0.0.1:7860
```

The models (about 600 MB) download on first launch; after that everything works offline.

## Settings (environment variables)

| Variable | Purpose | Default |
|---|---|---|
| `AWIIDEV_THREADS` | number of processor cores used | all |

## Screenshots

![Finished transcription](screenshots/01-transcription.webp)

| Home | Mobile |
|---|---|
| ![Home](screenshots/03-accueil.webp) | ![Mobile](screenshots/04-mobile.webp) |

The screenshots show a fictitious meeting read by a synthetic voice. The interface is in French and Arabic, following your browser language.

## 100% free, not for resale

You can use it freely, for personal or professional purposes.
You may not resell it, or offer it as a paid product under another name. See [LICENSE.md](LICENSE.md).

## Licences

faster-whisper, Whisper, CTranslate2, Silero VAD (MIT), PyAV (BSD-3), FFmpeg (LGPL 2.1),
Hugging Face Hub, Tokenizers, Gradio (Apache 2.0). Full texts in [LICENSES](LICENSES/).

## Contact

[awiidev.site](https://awiidev.site) · [Facebook](https://facebook.com/awiidev) · [GitHub](https://github.com/AwiiDev) · WhatsApp +213 660 90 51 35
