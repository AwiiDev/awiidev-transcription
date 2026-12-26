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
short_description: Vos audios et vidéos en texte et sous-titres. Gratuit.
---

# Transcription — AwiiDev

Vos audios et vidéos en texte et en sous-titres : réunions, cours, interviews, messages vocaux.
Le texte arrive **phrase par phrase**, avec l'heure de chaque passage, en **français, arabe ou anglais**.
Tout se passe sur la machine : aucun fichier n'est envoyé sur internet.

![Transcription](screenshots/cover.webp)

## Ce que fait l'outil

- Lit les fichiers **audio et vidéo** (MP3, WAV, M4A, OGG, MP4, MKV…) ou un enregistrement au micro.
- Affiche la **forme d'onde réelle** du fichier, avec l'avancement du calcul.
- Montre le texte **au fur et à mesure**, avec le minutage de chaque phrase.
- Détecte la langue tout seul, ou utilise celle que vous choisissez.
- Peut **traduire en anglais** directement à partir de l'audio.
- Exporte en **TXT**, **SRT** et **VTT** (sous-titres pour YouTube, Premiere, CapCut…).
- Rejoue l'audio **avec les sous-titres** synchronisés.

Deux qualités : **Rapide** (modèle `base`) et **Précise** (modèle `small`, recommandé).
Sur un processeur à 8 cœurs, la qualité Précise met moins de temps que la durée de l'audio
(43 secondes de réunion transcrites en 20 à 37 secondes).

## Installation

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows  (Linux/macOS : source .venv/bin/activate)
pip install -r requirements.txt
python app.py                   # puis ouvrir http://127.0.0.1:7860
```

Les modèles (environ 600 Mo) sont téléchargés au premier lancement, puis tout fonctionne hors ligne.

## Réglages (variables d'environnement)

| Variable | Rôle | Par défaut |
|---|---|---|
| `AWIIDEV_THREADS` | nombre de cœurs du processeur utilisés | tous |

## Captures

![Transcription terminée](screenshots/01-transcription.webp)

| Accueil | Mobile |
|---|---|
| ![Accueil](screenshots/03-accueil.webp) | ![Mobile](screenshots/04-mobile.webp) |

Les captures montrent une réunion fictive, lue par une voix de synthèse.

## Outil 100 % gratuit — non revendable

Vous pouvez l'utiliser librement, à titre personnel ou professionnel.
Il est interdit de le revendre, ou de le proposer payant sous un autre nom. Voir [LICENSE.md](LICENSE.md).

## Licences

faster-whisper, Whisper, CTranslate2, Silero VAD (MIT), PyAV (BSD-3), FFmpeg (LGPL 2.1),
Hugging Face Hub, Tokenizers, Gradio (Apache 2.0). Textes complets dans [LICENSES](LICENSES/).

## Contact

[awiidev.site](https://awiidev.site) · [Facebook](https://facebook.com/awiidev) · [GitHub](https://github.com/AwiiDev) · WhatsApp +213 660 90 51 35
