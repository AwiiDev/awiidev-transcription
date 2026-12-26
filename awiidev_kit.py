"""Kit commun AwiiDev pour les outils Gradio : thèmes, en-tête, pied de page, mentions.

Chaque outil a sa propre identité visuelle (« skin ») ; la marque reste commune
(logo, mentions, pied de page). Pour un déploiement (Hugging Face Spaces),
copier ce fichier à côté de app.py.

    kit.launch(demo, skin="studio")    # détourage : sombre, violet
    kit.launch(demo, skin="registre")  # PDF vers Excel : quadrillé, vert
    kit.launch(demo, skin="lecture")   # chat documents : éditorial, brique
"""
from __future__ import annotations

import html

import gradio as gr

VIOLET = "#5E17EB"

SITE = "https://awiidev.site"
FACEBOOK = "https://facebook.com/awiidev"
GITHUB = "https://github.com/AwiiDev"
WHATSAPP = "https://wa.me/213660905135"

LOGO_SVG = (
    '<svg class="aw-logo" viewBox="99 146 316 220" aria-hidden="true">'
    '<g transform="translate(54.79,37.50)" fill="currentColor">'
    '<path d="M220.48,111.00L262.14,111.00L95.08,326.00L44.42,326.00L205.96,118.11Q211.48,111.00 220.48,111.00Z"/>'
    '<path d="M271.00,111.00L311.00,111.00L311.00,326.00L271.00,326.00L218.64,289.20A20.00 20.00 0 0 1 241.64,256.47L271.00,277.11L271.00,176.19L160.12,318.89Q154.60,326.00 145.60,326.00L103.94,326.00Z"/>'
    '<path d="M318.0,111.0H347.0A11 11 0 0 1 358.0,122.0V315.0A11 11 0 0 1 347.0,326.0H318.0Z"/>'
    "</g></svg>"
)

# ------------------------------------------------------------------ identités

SKINS = {
    # Studio photo : fond nuit, surfaces graphite, accent violet de la marque.
    "studio": dict(
        fonts="family=Bricolage+Grotesque:opsz,wght@12..96,400..800&family=IBM+Plex+Sans+Arabic:wght@400;600",
        font="Bricolage Grotesque", font_ar="IBM Plex Sans Arabic",
        bg="#0F0E0D", surface="#191816", surface2="#22201D", line="#2F2C28",
        text="#F1ECE3", muted="#A39C90", input="#141311",
        accent="#8A57F1", accent_ink="#FFFFFF", accent_soft="#2A1A52",
        primary="#8A57F1", primary_hover="#9C70F4", primary_text="#FFFFFF",
        radius="14px", button_radius="999px",
    ),
    # Registre : papier blanc quadrillé, angles droits, vert tableur.
    "registre": dict(
        fonts="family=Archivo:wdth,wght@75..125,400..800&family=IBM+Plex+Sans+Arabic:wght@400;600",
        font="Archivo", font_ar="IBM Plex Sans Arabic",
        bg="#F6F6F2", surface="#FFFFFF", surface2="#EEF1EC", line="#D5DAD2",
        text="#15201A", muted="#5B675F", input="#FFFFFF",
        accent="#1E6B41", accent_ink="#FFFFFF", accent_soft="#DCEBE1",
        primary="#1E6B41", primary_hover="#175534", primary_text="#FFFFFF",
        radius="2px", button_radius="2px",
    ),
    # Onde : blanc froid, encre marine, orange signal (studio d'enregistrement).
    "onde": dict(
        fonts="family=Schibsted+Grotesk:wght@400..800&family=IBM+Plex+Sans+Arabic:wght@400;600",
        font="Schibsted Grotesk", font_ar="IBM Plex Sans Arabic",
        bg="#F3F4F6", surface="#FFFFFF", surface2="#E9ECF1", line="#D6DBE3",
        text="#0E1530", muted="#5A6378", input="#FFFFFF",
        accent="#E8541E", accent_ink="#FFFFFF", accent_soft="#FCE3D8",
        primary="#0E1530", primary_hover="#060B1C", primary_text="#FFFFFF",
        radius="12px", button_radius="12px",
    ),
    # Lecture : papier crème, titres à empattements, accent brique.
    "lecture": dict(
        fonts="family=Newsreader:opsz,wght@6..72,400..700&family=Bricolage+Grotesque:opsz,wght@12..96,400..700"
              "&family=Noto+Naskh+Arabic:wght@400;600",
        font="Bricolage Grotesque", font_ar="Noto Naskh Arabic", serif="Newsreader",
        bg="#F2ECE1", surface="#FAF6EF", surface2="#E9E1D3", line="#D8CDBB",
        text="#211B16", muted="#6B6156", input="#FFFDF9",
        accent="#9C3B22", accent_ink="#FFFFFF", accent_soft="#F1DDD3",
        primary="#211B16", primary_hover="#000000", primary_text="#FAF6EF",
        radius="10px", button_radius="8px",
    ),
    # Atelier : bureau couleur pierre, feuilles blanches, surligneur cobalt (numérisation).
    "atelier": dict(
        fonts="family=Instrument+Sans:wdth,wght@75..100,400..700&family=Noto+Kufi+Arabic:wght@400..700",
        font="Instrument Sans", font_ar="Noto Kufi Arabic",
        bg="#DEDAD1", surface="#FFFFFF", surface2="#F1EFEA", line="#CBC6BA",
        text="#1B1A17", muted="#5F5B53", input="#FFFFFF",
        accent="#2846C8", accent_ink="#FFFFFF", accent_soft="#E2E7FA",
        primary="#2846C8", primary_hover="#1D37A6", primary_text="#FFFFFF",
        radius="6px", button_radius="6px",
    ),
}


def _hue(accent: str) -> gr.themes.Color:
    return gr.themes.Color(*([accent] * 11))


def theme(skin: str = "studio") -> gr.themes.Base:
    s = SKINS[skin]
    font = [gr.themes.GoogleFont(s["font"]), s["font_ar"], "system-ui", "sans-serif"]
    t = gr.themes.Base(
        primary_hue=_hue(s["accent"]),
        secondary_hue=gr.themes.colors.stone,
        neutral_hue=gr.themes.colors.stone,
        font=font,
        font_mono=font,
        radius_size=gr.themes.sizes.radius_md,
        spacing_size=gr.themes.sizes.spacing_lg,
        text_size=gr.themes.sizes.text_md,
    )
    v = dict(
        body_background_fill=s["bg"],
        body_text_color=s["text"],
        body_text_color_subdued=s["muted"],
        background_fill_primary=s["surface"],
        background_fill_secondary=s["surface2"],
        border_color_primary=s["line"],
        block_background_fill=s["surface"],
        block_border_color=s["line"],
        block_label_background_fill="transparent",
        block_label_text_color=s["muted"],
        block_title_text_color=s["text"],
        block_info_text_color=s["muted"],
        block_radius=s["radius"],
        block_shadow="none",
        panel_background_fill=s["surface"],
        panel_border_color=s["line"],
        input_background_fill=s["input"],
        input_border_color=s["line"],
        input_border_color_focus=s["accent"],
        input_radius=s["radius"],
        input_shadow="none",
        input_shadow_focus="none",
        input_placeholder_color=s["muted"],
        checkbox_background_color=s["input"],
        checkbox_border_color=s["line"],
        checkbox_background_color_selected=s["accent"],
        checkbox_border_color_selected=s["accent"],
        checkbox_label_background_fill=s["surface"],
        checkbox_label_background_fill_selected=s["accent_soft"],
        checkbox_label_border_color=s["line"],
        checkbox_label_border_color_selected=s["accent"],
        checkbox_label_text_color=s["text"],
        checkbox_label_text_color_selected=s["text"],
        button_primary_background_fill=s["primary"],
        button_primary_background_fill_hover=s["primary_hover"],
        button_primary_text_color=s["primary_text"],
        button_primary_border_color=s["primary"],
        button_secondary_background_fill="transparent",
        button_secondary_background_fill_hover=s["surface2"],
        button_secondary_text_color=s["text"],
        button_secondary_border_color=s["line"],
        button_large_radius=s["button_radius"],
        button_medium_radius=s["button_radius"],
        button_small_radius=s["button_radius"],
        button_large_text_weight="600",
        button_medium_text_weight="600",
        slider_color=s["accent"],
        color_accent=s["accent"],
        color_accent_soft=s["accent_soft"],
        link_text_color=s["text"],
        link_text_color_hover=s["accent"],
        table_border_color=s["line"],
        table_even_background_fill=s["surface"],
        table_odd_background_fill=s["surface2"],
    )
    # Chaque outil garde son identité, quel que soit le mode clair/sombre du système.
    known = set(t.__dict__)
    v.update({k + "_dark": val for k, val in v.items() if k + "_dark" in known})
    return t.set(**{k: val for k, val in v.items() if k in known})


def head(skin: str) -> str:
    return (
        '<link rel="preconnect" href="https://fonts.googleapis.com">'
        '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
        f'<link href="https://fonts.googleapis.com/css2?{SKINS[skin]["fonts"]}&display=swap" rel="stylesheet">'
    )


# ------------------------------------------------------------------ styles

BASE_CSS = """
:root, .dark { color-scheme: VAR_SCHEME; }
.gradio-container { width: 100% !important; max-width: min(1180px, 100vw) !important; margin: 0 auto !important;
  padding: 0 28px !important; box-sizing: border-box; background: transparent !important; }
.gradio-container .column, .gradio-container .row > * { min-width: 0; }
.aw-df { min-width: 0; max-width: 100%; overflow-x: auto; }
footer { display: none !important; }
.aw-html, .aw-html > .html-container, .aw-html .prose { padding: 0 !important; }
html[dir="rtl"] .gradio-container, .aw-ar { font-family: var(--aw-font-ar), sans-serif; }
.gradio-container a { color: inherit; }

.aw-head { display: flex; align-items: center; justify-content: space-between; gap: 24px; padding: 24px 0 20px; }
.aw-brand { display: flex; align-items: center; gap: 12px; color: inherit !important; text-decoration: none !important; }
.aw-logo { width: 36px; height: auto; color: var(--aw-accent); }
.aw-brand b { font-size: 18px; font-weight: 700; letter-spacing: -0.01em; }
.aw-brand small { font-size: 13px; color: var(--aw-muted); font-weight: 500; }
.aw-nav { display: flex; gap: 18px; font-size: 15px; }
.aw-nav a { color: inherit !important; text-decoration: none !important; opacity: .72; }
.aw-nav a:hover { opacity: 1; text-decoration: underline !important; text-underline-offset: 4px; }

.aw-hero h1 { margin: 0; }
.aw-hero p { margin: 0; }
.aw-pill { display: inline-block; padding: 5px 12px; font-size: 13px; font-weight: 600; border: 1.5px solid currentColor; }

.aw-notice { margin: 8px 0 4px; padding: 16px 20px; border-inline-start: 3px solid var(--aw-accent);
  background: var(--aw-surface); font-size: 15px; line-height: 1.55; }
.aw-notice b { display: block; margin-bottom: 2px; }

.aw-foot { margin-top: 48px; padding: 26px 0 34px; border-top: 1px solid var(--aw-line); display: grid;
  grid-template-columns: 1.4fr 1fr; gap: 28px; font-size: 14px; line-height: 1.6; }
.aw-foot h4 { margin: 0 0 6px; font-size: 13px; letter-spacing: .08em; text-transform: uppercase; }
.aw-foot p { margin: 0; color: var(--aw-muted); }

@media (max-width: 720px) {
  .gradio-container { padding: 0 16px !important; }
  .aw-nav { display: none; }
  .aw-foot { grid-template-columns: 1fr; }
}
"""

SKIN_CSS = {
    "studio": """
.aw-head { border-bottom: 1px solid var(--aw-line); }
.aw-hero { padding: 54px 0 34px; text-align: center; display: flex; flex-direction: column; align-items: center; }
.aw-kicker { display: inline-flex; gap: 8px; align-items: center; font-size: 13px; font-weight: 600; color: var(--aw-muted);
  margin: 0 0 18px !important; }
.aw-kicker i { width: 8px; height: 8px; border-radius: 50%; background: var(--aw-accent); display: inline-block; }
.aw-hero h1 { font-size: clamp(40px, 6vw, 76px); line-height: .98; letter-spacing: -0.04em; font-weight: 760; max-width: 15ch; }
.aw-hero p { font-size: 18px; line-height: 1.55; max-width: 56ch; color: var(--aw-muted); margin-top: 18px !important; }
.aw-hero .aw-ar { margin-top: 8px !important; font-size: 17px; }
.aw-pill { border-radius: 999px; color: var(--aw-text); border-color: var(--aw-line); background: var(--aw-surface); }
.aw-pill--pro { color: #C6B2FF; }

/* panneaux photo : damier pour voir la transparence */
.aw-canvas .image-container, .aw-canvas .image-frame, .aw-canvas [data-testid="image"] {
  background-color: #1B1A18;
  background-image: linear-gradient(45deg, #24221F 25%, transparent 25%), linear-gradient(-45deg, #24221F 25%, transparent 25%),
    linear-gradient(45deg, transparent 75%, #24221F 75%), linear-gradient(-45deg, transparent 75%, #24221F 75%);
  background-size: 22px 22px; background-position: 0 0, 0 11px, 11px -11px, -11px 0; }
.aw-toolbar { background: var(--aw-surface) !important; border: 1px solid var(--aw-line) !important; border-radius: 16px !important;
  padding: 14px 16px !important; gap: 14px !important; }
.aw-toolbar > * { border: 0 !important; background: transparent !important; }
.aw-notice { border-radius: 12px; border: 1px solid var(--aw-line); border-inline-start: 3px solid var(--aw-accent); }
""",
    "registre": """
gradio-app { background-image: linear-gradient(var(--aw-grid) 1px, transparent 1px), linear-gradient(90deg, var(--aw-grid) 1px, transparent 1px) !important;
  background-size: 28px 28px !important; background-position: -1px -1px !important; }
.aw-head { border-bottom: 2px solid var(--aw-text); }
.aw-brand b { font-stretch: 112%; text-transform: uppercase; letter-spacing: .02em; }
.aw-hero { padding: 40px 0 28px; display: grid; grid-template-columns: 1fr auto; gap: 8px 40px; align-items: end;
  border-bottom: 1px solid var(--aw-line); margin-bottom: 18px; }
.aw-kicker { grid-column: 1 / -1; display: inline-flex; gap: 0; font-size: 12px; font-weight: 700; text-transform: uppercase;
  letter-spacing: .12em; margin: 0 0 10px !important; color: var(--aw-accent) !important; }
.aw-kicker i { display: none; }
.aw-hero h1 { font-size: clamp(36px, 5.2vw, 64px); line-height: 1; letter-spacing: -0.02em; font-weight: 800; font-stretch: 88%;
  max-width: 16ch; }
.aw-hero h1 + p { grid-column: 1; }
.aw-hero p { font-size: 17px; line-height: 1.55; max-width: 60ch; color: var(--aw-muted); margin-top: 14px !important; }
.aw-hero .aw-ar { grid-column: 1; margin-top: 6px !important; font-size: 16px; }
.aw-hero > p:last-child { grid-column: 2; grid-row: 2 / span 3; align-self: end; margin: 0 !important; }
.aw-pill { border-radius: 0; background: var(--aw-accent); color: #fff; border-color: var(--aw-accent); font-stretch: 110%;
  text-transform: uppercase; letter-spacing: .06em; font-size: 12px; padding: 8px 12px; }
.aw-step { display: flex; align-items: center; gap: 12px; margin: 6px 0 2px; padding-bottom: 8px;
  border-bottom: 1px solid var(--aw-line); }
.aw-step b { width: 28px; height: 28px; display: grid; place-items: center; flex: none; font-size: 14px; font-weight: 800;
  background: var(--aw-text); color: var(--aw-surface); }
.aw-step span { font-size: 17px; font-weight: 700; font-stretch: 105%; }
.aw-step em { margin-inline-start: auto; font-style: normal; color: var(--aw-muted); font-family: var(--aw-font-ar), sans-serif; font-size: 15px; }
.aw-panel { border: 1px solid var(--aw-line) !important; background: var(--aw-surface) !important; padding: 18px !important;
  border-top: 3px solid var(--aw-accent) !important; }
.aw-notice { border: 1px solid var(--aw-line); border-inline-start: 4px solid var(--aw-accent); }
.aw-foot { border-top: 2px solid var(--aw-text); }
table { font-variant-numeric: tabular-nums; }
@media (max-width: 720px) { .aw-hero { grid-template-columns: 1fr; } .aw-hero > p:last-child { grid-column: 1; grid-row: auto; margin-top: 14px !important; } }
""",
    "onde": """
.aw-head { border-bottom: 1px solid var(--aw-line); }
.aw-hero { padding: 48px 0 30px; display: grid; grid-template-columns: minmax(0, 1.25fr) minmax(0, 1fr); gap: 0 48px; align-items: center; }
.aw-hero > * { grid-column: 1; }
.aw-hero::after { content: ""; grid-column: 2; grid-row: 1 / span 5; height: 150px; align-self: center;
  background: var(--aw-wave) center / 100% 100% no-repeat; }
.aw-kicker { display: inline-flex; align-items: center; gap: 10px; font-size: 13px; font-weight: 700; letter-spacing: .06em;
  text-transform: uppercase; color: var(--aw-accent) !important; margin: 0 0 14px !important; }
.aw-kicker i { width: 10px; height: 10px; border-radius: 50%; background: var(--aw-accent); display: inline-block; }
.aw-hero h1 { font-size: clamp(38px, 5vw, 64px); line-height: 1.02; letter-spacing: -0.03em; font-weight: 780; max-width: 15ch; }
.aw-hero p { font-size: 18px; line-height: 1.55; max-width: 54ch; color: var(--aw-muted); margin-top: 16px !important; }
.aw-hero .aw-ar { margin-top: 6px !important; font-size: 17px; }
.aw-pill { border-radius: 8px; color: var(--aw-text); border-color: var(--aw-line); background: var(--aw-surface); }
.aw-pill--pro { color: var(--aw-accent); border-color: var(--aw-accent); }
.aw-notice { border-radius: 12px; border: 1px solid var(--aw-line); border-inline-start: 3px solid var(--aw-accent); }
.aw-deck { background: var(--aw-text) !important; border-radius: 18px !important; padding: 18px !important; gap: 12px !important; }
.aw-deck, .aw-deck label, .aw-deck span, .aw-deck .block-title, .aw-deck p { color: #E8EBF2 !important; }
.aw-deck > div, .aw-deck .block, .aw-deck fieldset { background: #182141 !important; border-color: #26305A !important; }
.aw-deck input[type=radio] { accent-color: var(--aw-accent); }
.aw-deck fieldset label, .aw-deck .wrap > label { background: #202B55 !important; border: 1px solid #2E3966 !important; color: #E8EBF2 !important; }
.aw-deck fieldset label *, .aw-deck .wrap > label * { color: #E8EBF2 !important; }
.aw-deck label.selected, .aw-deck label:has(input:checked) { background: #3A2230 !important; border-color: var(--aw-accent) !important; }
.aw-deck button.primary { background: var(--aw-accent) !important; border-color: var(--aw-accent) !important; color: #fff !important; }
.aw-deck button.primary:hover { background: #CF4413 !important; }
.aw-wavecard { background: var(--aw-surface); border: 1px solid var(--aw-line); border-radius: 16px; padding: 18px 20px; }
.aw-wavecard svg { display: block; width: 100%; height: 84px; }
.aw-stats { display: flex; flex-wrap: wrap; gap: 8px 22px; margin-top: 12px; font-size: 14px; color: var(--aw-muted); }
.aw-stats b { color: var(--aw-text); font-variant-numeric: proportional-nums; font-feature-settings: "tnum" 0; }
.aw-segs { margin-top: 14px; max-height: 520px; overflow-y: auto; border-top: 1px solid var(--aw-line); }
.aw-seg { display: grid; grid-template-columns: 92px minmax(0, 1fr); gap: 14px; padding: 12px 4px; border-bottom: 1px solid var(--aw-line); }
.aw-seg time { font-variant-numeric: proportional-nums; font-feature-settings: "tnum" 0; font-size: 13px; font-weight: 700; color: var(--aw-accent); padding-top: 3px; }
.aw-seg p { margin: 0; font-size: 17px; line-height: 1.6; unicode-bidi: plaintext; text-align: start; }
.aw-empty2 { padding: 40px 10px; text-align: center; color: var(--aw-muted); }
.aw-empty2 b { display: block; color: var(--aw-text); font-size: 20px; margin-bottom: 6px; }
@media (max-width: 720px) { .aw-hero { grid-template-columns: 1fr; } .aw-hero::after { display: none; }
  .aw-seg { grid-template-columns: 1fr; gap: 2px; } }
""",
    "lecture": """
.aw-head { border-bottom: 1px solid var(--aw-line); }
.aw-hero { padding: 56px 0 34px; max-width: 760px; }
.aw-kicker { font-family: var(--aw-serif), serif; font-style: italic; font-size: 18px; color: var(--aw-accent) !important;
  margin: 0 0 14px !important; display: flex; gap: 12px; align-items: center; }
.aw-kicker i { display: inline-block; width: 40px; height: 1px; background: var(--aw-accent); }
.aw-hero h1 { font-family: var(--aw-serif), serif; font-size: clamp(40px, 5.6vw, 70px); line-height: 1.02;
  letter-spacing: -0.02em; font-weight: 500; max-width: 16ch; }
.aw-hero p { font-size: 18px; line-height: 1.65; max-width: 58ch; color: var(--aw-muted); margin-top: 18px !important; }
.aw-hero .aw-ar { font-family: var(--aw-font-ar), serif; font-size: 19px; margin-top: 8px !important; }
.aw-pill { border-radius: 999px; color: var(--aw-accent); background: transparent; }
.aw-notice { background: transparent; border-inline-start: 0; border-top: 1px solid var(--aw-line); border-bottom: 1px solid var(--aw-line);
  padding: 14px 0; font-family: var(--aw-serif), serif; font-size: 17px; }
.aw-notice b { display: inline; margin-inline-end: 6px; font-family: var(--aw-serif), serif; font-style: italic; font-weight: 600;
  color: var(--aw-accent); }
.aw-desk { background: var(--aw-surface2) !important; border-radius: 14px !important; padding: 18px !important; gap: 14px !important; }
.aw-desk h3 { font-family: var(--aw-serif), serif; font-size: 24px; font-weight: 500; margin: 2px 0 0; }
.aw-status { font-size: 15px; color: var(--aw-muted); }
.aw-chat { border: 0 !important; background: transparent !important; }
.aw-chat .message-wrap { gap: 22px; }
.aw-chat .bubble-wrap, .aw-chat .wrapper { background: transparent !important; }
.aw-chat .message p, .aw-chat .message li, .aw-chat .message strong { unicode-bidi: plaintext; text-align: start; }
.aw-chat .message.bot { background: transparent !important; border: 0 !important; box-shadow: none !important;
  border-inline-start: 2px solid var(--aw-accent) !important; border-radius: 0 !important; padding: 4px 0 4px 18px !important;
  font-family: var(--aw-serif), serif !important; font-size: 18px !important; line-height: 1.65 !important; }
.aw-chat [data-testid="bot"] { background: transparent !important; border: 0 !important; padding: 0 !important; }
.aw-chat .message.bot * { font-family: inherit !important; }
.aw-chat .message.user { background: var(--aw-text) !important; color: var(--aw-surface) !important;
  border: 0 !important; border-radius: 14px 14px 2px 14px !important; }
.aw-chat .message.user * { color: inherit !important; background: transparent !important; border: 0 !important; }
.aw-ask { background: var(--aw-input) !important; border: 1px solid var(--aw-line) !important; border-radius: 14px !important;
  padding: 6px !important; align-items: center !important; }
.aw-ask > :not(button) { border: 0 !important; background: transparent !important; box-shadow: none !important; }
.aw-ask textarea, .aw-ask input { border: 0 !important; background: transparent !important; font-size: 17px !important; }
.aw-foot h4 { font-family: var(--aw-serif), serif; text-transform: none; letter-spacing: 0; font-size: 18px; font-weight: 600; }
.aw-empty { max-width: 46ch; margin: 0 auto; text-align: center; color: var(--aw-muted); }
.aw-empty h3 { font-family: var(--aw-serif), serif; font-weight: 500; font-size: 28px; color: var(--aw-text); margin: 0 0 10px; }
.aw-empty p { font-size: 16px; line-height: 1.6; margin: 0 0 6px; }
@media (max-width: 720px) { .aw-chat { height: 420px !important; } .aw-empty h3 { font-size: 23px; } }
""",
    "atelier": """
.aw-head { border-bottom: 1px solid var(--aw-line); }
.aw-hero { padding: 46px 0 32px; display: grid; grid-template-columns: minmax(0, 1.3fr) minmax(0, 1fr); gap: 0 56px; align-items: center; }
.aw-hero > * { grid-column: 1; }
.aw-hero::after { content: ""; grid-column: 2; grid-row: 1 / span 5; height: 230px; align-self: center;
  background: var(--aw-sheet) center / contain no-repeat; }
.aw-kicker { display: inline-flex; align-items: center; gap: 10px; font-size: 13px; font-weight: 650; letter-spacing: .08em;
  text-transform: uppercase; color: var(--aw-accent) !important; margin: 0 0 14px !important; }
.aw-kicker i { width: 22px; height: 10px; background: var(--aw-accent); opacity: .85; display: inline-block; }
.aw-hero h1 { font-size: clamp(38px, 5vw, 66px); line-height: 1; letter-spacing: -0.035em; font-weight: 650; font-stretch: 88%; max-width: 14ch; }
.aw-hero p { font-size: 18px; line-height: 1.55; max-width: 54ch; color: var(--aw-muted); margin-top: 16px !important; }
.aw-hero .aw-ar { margin-top: 6px !important; font-size: 16px; line-height: 1.8; }
.aw-pill { border-radius: 4px; color: var(--aw-accent); border-color: var(--aw-accent); background: var(--aw-surface); }
.aw-notice { border-radius: 6px; border: 1px solid var(--aw-line); border-inline-start: 3px solid var(--aw-accent); }
.aw-tray { background: var(--aw-surface2) !important; border: 1px solid var(--aw-line) !important; border-radius: 10px !important;
  padding: 16px !important; gap: 12px !important; position: sticky; top: 16px; align-self: flex-start; }
@media (max-width: 720px) { .aw-tray { position: static; } }
.aw-tray .aw-tray-t { font-size: 13px; font-weight: 650; letter-spacing: .08em; text-transform: uppercase; color: var(--aw-muted); }
.aw-board { display: grid; gap: 14px; }
.aw-sheet { position: relative; background: #fff; box-shadow: 0 1px 0 rgba(27,26,23,.08), 0 18px 40px -22px rgba(27,26,23,.45);
  line-height: 0; }
.aw-sheet img { width: 100%; height: auto; display: block; }
.aw-sheet svg { position: absolute; inset: 0; width: 100%; height: 100%; }
.aw-sheet .ok { fill: rgba(40,70,200,.16); stroke: none; }
.aw-sheet .low { fill: rgba(222,140,20,.28); stroke: #C77700; stroke-width: 2; }
.aw-meter { display: flex; flex-wrap: wrap; gap: 6px 22px; font-size: 14px; color: var(--aw-muted); padding: 2px 2px 0; }
.aw-meter b { color: var(--aw-text); font-weight: 650; }
.aw-meter .aw-live { color: var(--aw-accent); font-weight: 650; }
.aw-legend { display: flex; flex-wrap: wrap; gap: 6px 16px; font-size: 13px; color: var(--aw-muted); }
.aw-legend span { white-space: nowrap; }
.aw-legend i { display: inline-block; width: 18px; height: 10px; margin-inline-end: 6px; vertical-align: -1px; }
.aw-legend .ok { background: rgba(40,70,200,.30); } .aw-legend .low { background: rgba(222,140,20,.45); border: 1px solid #C77700; }
.aw-check { background: var(--aw-surface); border: 1px solid var(--aw-line); border-inline-start: 3px solid #C77700; border-radius: 6px; padding: 12px 16px; }
.aw-check b { display: block; font-size: 14px; margin-bottom: 6px; }
.aw-check p { margin: 4px 0; font-size: 15px; unicode-bidi: plaintext; text-align: start; }
.aw-check p span { color: var(--aw-muted); font-size: 13px; margin-inline-end: 8px; }
.aw-out [data-testid="block-info"] { display: block; padding-right: 56px; }
.aw-out textarea { font-size: 17px !important; line-height: 1.75 !important; unicode-bidi: plaintext; text-align: start; }
.aw-empty3 { border: 1.5px dashed var(--aw-line); border-radius: 10px; padding: 56px 20px; text-align: center; color: var(--aw-muted);
  background: rgba(255,255,255,.35); }
.aw-empty3 b { display: block; color: var(--aw-text); font-size: 21px; margin-bottom: 6px; font-weight: 650; }
@media (max-width: 720px) { .aw-hero { grid-template-columns: 1fr; } .aw-hero::after { display: none; }
  .aw-legend span:last-child { display: none; } .aw-meter { gap: 4px 16px; } }
""",
}


def css(skin: str) -> str:
    s = SKINS[skin]
    grid = "rgba(30,107,65,.09)" if skin == "registre" else "transparent"
    root = (
        ":root, .dark {"
        f"--aw-bg:{s['bg']};--aw-surface:{s['surface']};--aw-surface2:{s['surface2']};--aw-line:{s['line']};"
        f"--aw-text:{s['text']};--aw-muted:{s['muted']};--aw-input:{s['input']};--aw-accent:{s['accent']};"
        f"--aw-grid:{grid};--aw-font-ar:'{s['font_ar']}';--aw-serif:'{s.get('serif', s['font'])}';"
        "}\n"
    )
    if skin == "onde":
        root += ":root, .dark { --aw-wave: url(\"data:image/svg+xml;utf8," + _wave_svg(s["text"], s["accent"]).replace("#", "%23") + "\"); }\n"
    if skin == "atelier":
        root += ":root, .dark { --aw-sheet: url(\"data:image/svg+xml;utf8," + _sheet_svg(s["accent"]).replace("#", "%23") + "\"); }\n"
    scheme = "dark" if skin == "studio" else "light"
    return root + BASE_CSS.replace("VAR_SCHEME", scheme) + SKIN_CSS[skin]


def _wave_svg(ink: str, accent: str, bars: int = 64) -> str:
    """Barres de forme d'onde décoratives (déterministes), la première moitié en accent."""
    import math
    out = []
    for i in range(bars):
        h = 18 + 70 * abs(math.sin(i * 0.47) * math.cos(i * 0.13 + 1.1)) + 12 * abs(math.sin(i * 1.9))
        x = i * 10
        color = accent if i < bars * 0.46 else ink
        out.append(f"<rect x='{x}' y='{(100 - h) / 2:.1f}' width='5' height='{h:.1f}' rx='2.5' fill='{color}' fill-opacity='{1 if i < bars * 0.46 else 0.18}'/>")
    return f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {bars * 10} 100' preserveAspectRatio='none'>{''.join(out)}</svg>"


def _sheet_svg(accent: str) -> str:
    """Deux feuilles posées sur le bureau ; une ligne surlignée sur celle du dessus."""
    lines = [(34, 150), (34, 176), (34, 128), (34, 168), (34, 92), (34, 172), (34, 160), (34, 110)]
    rows = "".join(f"<rect x='{x}' y='{52 + i * 18}' width='{w}' height='6' rx='1' fill='#1B1A17' fill-opacity='.22'/>"
                   for i, (x, w) in enumerate(lines))
    return (
        "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 330 230'>"
        "<g transform='rotate(-5 120 120)'><rect x='70' y='18' width='220' height='200' fill='#F4F2EE' stroke='#CBC6BA'/></g>"
        "<g transform='rotate(2.5 160 120)'><rect x='40' y='12' width='240' height='206' fill='#FFFFFF' stroke='#CBC6BA'/>"
        f"<g transform='translate(40 0)'>{rows}"
        f"<rect x='28' y='{52 + 3 * 18 - 5}' width='180' height='16' fill='{accent}' fill-opacity='.20'/>"
        f"<rect x='28' y='{52 + 3 * 18 - 5}' width='3' height='16' fill='{accent}'/></g></g></svg>"
    )


# ------------------------------------------------------------------ blocs HTML

def header(tool: str = "") -> str:
    name = f"<small>· {html.escape(tool)}</small>" if tool else ""
    return (
        '<header class="aw-head">'
        f'<a class="aw-brand" href="{SITE}" target="_blank" rel="noopener">{LOGO_SVG}<b>AwiiDev</b>{name}</a>'
        '<nav class="aw-nav">'
        f'<a href="{SITE}/#work" target="_blank" rel="noopener">Réalisations</a>'
        f'<a href="{SITE}/#outils" target="_blank" rel="noopener">Outils</a>'
        f'<a href="{WHATSAPP}" target="_blank" rel="noopener">WhatsApp</a>'
        "</nav></header>"
    )


def hero(kicker: str, title: str, text: str, text_ar: str = "", pill: str = "free") -> str:
    label = {"free": "100 % gratuit", "pro": "Version complète sur devis", "full": "Version complète"}.get(pill, "")
    pill = "free" if pill == "free" else "pro"
    ar = f'<p class="aw-ar" dir="rtl" lang="ar">{html.escape(text_ar)}</p>' if text_ar else ""
    return (
        '<section class="aw-hero">'
        f'<p class="aw-kicker"><i></i>{html.escape(kicker)}</p>'
        f"<h1>{html.escape(title)}</h1>"
        f"<p>{html.escape(text)}</p>{ar}"
        f'<p style="margin-top:20px"><span class="aw-pill aw-pill--{pill}">{label}</span></p>'
        "</section>"
    )


def step(n, label: str, label_ar: str = "") -> str:
    ar = f'<em dir="rtl" lang="ar">{html.escape(label_ar)}</em>' if label_ar else ""
    return f'<div class="aw-step"><b>{html.escape(str(n))}</b><span>{html.escape(label)}</span>{ar}</div>'


def desk_title(label: str, text: str = "") -> str:
    sub = f'<p class="aw-status" style="margin:4px 0 0">{html.escape(text)}</p>' if text else ""
    return f'<div class="aw-desktitle"><h3>{html.escape(label)}</h3>{sub}</div>'


def free_notice(source_url: str) -> str:
    return (
        '<div class="aw-notice">'
        "<b>Outil 100 % gratuit — il ne peut pas être revendu.</b>"
        "Utilisation libre, personnelle ou professionnelle. "
        "Revendre cet outil, ou le proposer payant sous un autre nom, est interdit. "
        f'<a href="{html.escape(source_url)}" target="_blank" rel="noopener">Code et licences</a>.'
        '<div class="aw-ar" dir="rtl" lang="ar" style="margin-top:6px">'
        "أداة مجانية 100٪ — يُمنع بيعها أو إعادة بيعها تحت اسم آخر."
        "</div></div>"
    )


def pro_notice(limit_text: str) -> str:
    return (
        '<div class="aw-notice">'
        "<b>Démo limitée.</b>"
        f"{html.escape(limit_text)} "
        f'Pour la version complète, installée chez vous : <a href="{WHATSAPP}" target="_blank" rel="noopener">'
        "écrivez-nous sur WhatsApp</a>."
        "</div>"
    )


def footer(credits: list[tuple[str, str, str]]) -> str:
    """credits : liste de (nom, licence, url) des projets open source utilisés."""
    items = "; ".join(
        f'<a href="{html.escape(u)}" target="_blank" rel="noopener">{html.escape(n)}</a> ({html.escape(l)})'
        for n, l, u in credits
    )
    return (
        '<div class="aw-foot" role="contentinfo">'
        "<div><h4>AwiiDev</h4>"
        "<p>Logiciels et outils sur mesure — 3, rue du Djurdjura, Ben Aknoun, Alger.<br>"
        f'<a href="{SITE}" target="_blank" rel="noopener">awiidev.site</a> · '
        f'<a href="{FACEBOOK}" target="_blank" rel="noopener">Facebook</a> · '
        f'<a href="{GITHUB}" target="_blank" rel="noopener">GitHub</a> · '
        f'<a href="{WHATSAPP}" target="_blank" rel="noopener">WhatsApp +213 660 90 51 35</a></p></div>'
        f"<div><h4>Licences</h4><p>Construit avec des projets open source : {items}. "
        "Leurs licences sont livrées avec l'outil (dossier LICENSES).</p></div>"
        "</div>"
    )


def launch(demo: gr.Blocks, skin: str = "studio", **kwargs) -> None:
    kwargs.setdefault("footer_links", [])
    demo.launch(theme=theme(skin), css=css(skin), head=head(skin), **kwargs)
