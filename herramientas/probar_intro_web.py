#!/usr/bin/env python3
# © 2026 NXplosion Labs
# SPDX-License-Identifier: LicenseRef-NXplosion
"""
Comprueba la intro de la portada y la de Platinum Hunter en los 22 idiomas, sin navegador.

  python3 herramientas/probar_intro_web.py

Sin argumentos y desde cualquier sitio. Cuenta las comprobaciones y dice cuáles fallan.
"""
import html
import json
import os
import subprocess
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, "herramientas"))
import generar_web as gw  # noqa: E402

ok, fallos = 0, []


def check(cond, que):
    global ok
    if cond:
        ok += 1
    else:
        fallos.append(que)


# Cada intro: página, vídeo, imagen de espera y tope en ms (si el vídeo se atasca, la página entra igual)
INTROS = [
    ("index.html", "assets/desierto-nxplosion.mp4", "assets/intro-espera.jpg", 16000),
    ("platinum-hunter.html", "assets/ph/ph-intro.mp4", "assets/ph/ph-espera.jpg", 20000),
]

# 1. La web generada está al día con la plantilla y los textos
fallos_txt, archivos = gw.generar()
check(not fallos_txt, "textos completos en los 22 idiomas")
for ruta, contenido in archivos.items():
    actual = open(ruta, encoding="utf-8").read() if os.path.exists(ruta) else None
    check(actual == contenido, f"{os.path.relpath(ruta, RAIZ)} al día")

# 2. Los ficheros de cada intro, y que el vídeo cabe en su tope
for _, video, espera, tope in INTROS:
    mp4 = os.path.join(RAIZ, video)
    check(os.path.exists(os.path.join(RAIZ, espera)), f"{espera} existe")
    check(os.path.exists(mp4), f"{video} existe")
    if not os.path.exists(mp4):
        continue
    try:
        info = json.loads(subprocess.run(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_type,codec_name", "-of", "json", mp4],
            capture_output=True, text=True, timeout=30).stdout)
    except (FileNotFoundError, subprocess.TimeoutExpired):
        continue  # sin ffprobe no se mide; el resto de comprobaciones sigue
    dur = float(info["format"]["duration"])
    tipos = {s["codec_type"]: s["codec_name"] for s in info["streams"]}
    check(dur * 1000 + 900 < tope, f"{video} dura menos que su tope (dura {dur:.2f} s)")
    check(tipos.get("video") == "h264", f"{video} en H.264 (es {tipos.get('video')})")
    check(tipos.get("audio") == "aac", f"{video} con sonido en AAC (es {tipos.get('audio')})")

# 3. Cada página: vídeo con su ruta, botones en su idioma, oculta sin JavaScript y con salida siempre
for code, carpeta, *_ in gw.IDIOMAS:
    t = gw.textos(code)
    base = "../" if carpeta else ""
    for pagina, video, espera, tope in INTROS:
        ruta = os.path.join(RAIZ, carpeta, pagina)
        n = f"{code}, {pagina}"
        check(os.path.exists(ruta), f"{n}: existe")
        if not os.path.exists(ruta):
            continue
        h = open(ruta, encoding="utf-8").read()
        check(f"{base}{video}" in h, f"{n}: el vídeo, con la ruta {base}{video}")
        check(f"{base}{espera}" in h, f"{n}: la imagen de espera, con la ruta {base}{espera}")
        for clave in ("intro_skip", "s_sound"):
            check(html.escape(t[clave], quote=True) in h, f"{n}: botón «{t[clave]}»")
        check(f'aria-label="{html.escape(t["intro_ver"], quote=True)}"' in h, f"{n}: el botón de ver tiene nombre")
        check('id="intro" hidden' in h, f"{n}: la intro sale oculta sin JavaScript")
        check("prefers-reduced-motion" in h, f"{n}: respeta «reducir movimiento»")
        check("nx-salta" in h, f"{n}: no repite la intro al moverse por la web")
        check(f"clearTimeout(tope);tope=setTimeout(entra,{tope})" in h, f"{n}: el tope cuenta desde que el vídeo corre")
        check("{{" not in h and "[[" not in h, f"{n}: no quedan campos sin sustituir")

total = ok + len(fallos)
print(f"{ok} de {total} comprobaciones pasan")
for f in fallos:
    print("  FALLA:", f)
sys.exit(1 if fallos else 0)
