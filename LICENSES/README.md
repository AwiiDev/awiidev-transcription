# Licences des projets utilisés

| Projet | Rôle | Licence | Fichier |
|---|---|---|---|
| [faster-whisper](https://github.com/SYSTRAN/faster-whisper) — © 2023 SYSTRAN | moteur de transcription | MIT | `faster-whisper-MIT.txt` |
| [Whisper](https://github.com/openai/whisper) — © 2022 OpenAI | modèles de reconnaissance vocale (`base`, `small`) | MIT | `whisper-MIT.txt` |
| [CTranslate2](https://github.com/OpenNMT/CTranslate2) — © SYSTRAN | calcul rapide sur processeur | MIT | `ctranslate2-MIT.txt` |
| [Silero VAD](https://github.com/snakers4/silero-vad) — © Silero Team | détection des passages parlés | MIT | `silero-vad-MIT.txt` |
| [PyAV](https://github.com/PyAV-Org/PyAV) | lecture des fichiers audio et vidéo | BSD-3 | `pyav-BSD-3.txt` |
| [FFmpeg](https://ffmpeg.org) (bibliothèques livrées avec PyAV) | décodage audio et vidéo | LGPL 2.1 | `ffmpeg-LGPL-2.1.txt` |
| [Hugging Face Hub](https://github.com/huggingface/huggingface_hub), [Tokenizers](https://github.com/huggingface/tokenizers) | téléchargement des modèles, découpage du texte | Apache 2.0 | `Apache-2.0.txt` |
| [Gradio](https://github.com/gradio-app/gradio) | interface web | Apache 2.0 | `Apache-2.0.txt` |

Les modèles sont téléchargés au premier lancement depuis les dépôts `Systran/faster-whisper-base`
et `Systran/faster-whisper-small` (conversion MIT des modèles Whisper).

FFmpeg est utilisé tel quel, en bibliothèques dynamiques, sans modification : il peut être remplacé
par une autre version compatible, comme le permet la LGPL.

Ces mentions doivent rester avec l'outil. La forme d'onde, l'affichage phrase par phrase,
les exports TXT / SRT / VTT et l'interface sont écrits par AwiiDev.
