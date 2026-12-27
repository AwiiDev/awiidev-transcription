# Licences of the projects used

| Project | Role | Licence | File |
|---|---|---|---|
| [faster-whisper](https://github.com/SYSTRAN/faster-whisper) — © 2023 SYSTRAN | transcription engine | MIT | `faster-whisper-MIT.txt` |
| [Whisper](https://github.com/openai/whisper) — © 2022 OpenAI | speech recognition models (`base`, `small`) | MIT | `whisper-MIT.txt` |
| [CTranslate2](https://github.com/OpenNMT/CTranslate2) — © SYSTRAN | fast inference on the processor | MIT | `ctranslate2-MIT.txt` |
| [Silero VAD](https://github.com/snakers4/silero-vad) — © Silero Team | speech detection | MIT | `silero-vad-MIT.txt` |
| [PyAV](https://github.com/PyAV-Org/PyAV) | reading audio and video files | BSD-3 | `pyav-BSD-3.txt` |
| [FFmpeg](https://ffmpeg.org) (libraries shipped with PyAV) | audio and video decoding | LGPL 2.1 | `ffmpeg-LGPL-2.1.txt` |
| [Hugging Face Hub](https://github.com/huggingface/huggingface_hub), [Tokenizers](https://github.com/huggingface/tokenizers) | model download, text tokenisation | Apache 2.0 | `Apache-2.0.txt` |
| [Gradio](https://github.com/gradio-app/gradio) | web interface | Apache 2.0 | `Apache-2.0.txt` |

The models download on first launch from the `Systran/faster-whisper-base`
and `Systran/faster-whisper-small` repositories (MIT conversion of the Whisper models).

FFmpeg is used as is, as dynamic libraries, without modification: it can be replaced
with another compatible version, as the LGPL allows.

These notices must stay with the tool. The waveform, the sentence-by-sentence display,
the TXT / SRT / VTT exports and the interface are written by AwiiDev.
