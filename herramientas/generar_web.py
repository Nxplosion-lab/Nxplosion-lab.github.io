#!/usr/bin/env python3
"""
Genera la web de NXplosion Labs en 22 idiomas a partir de tres plantillas y un archivo de textos por idioma.

  herramientas/web/inicio.html        plantilla de la portada
  herramientas/web/privacidad.html    plantilla de la política de privacidad
  herramientas/web/normas.html        plantilla de las normas de la comunidad de Platinum Hunter
  herramientas/web/textos/<idioma>.json

El español va en la raíz (index.html, privacy.html y normas.html, que son las direcciones que usan la app y Google Play);
cada otro idioma en su carpeta (en/, fr/, ja/…). También crea sitemap.xml y robots.txt.

  python3 herramientas/generar_web.py           escribe la web
  python3 herramientas/generar_web.py --check   solo comprueba (textos completos y web al día); sale con error si no
"""
import html
import json
import os
import re
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WEB = os.path.join(RAIZ, "herramientas", "web")
URL = "https://nxplosionlabs.com/"

# código de textos, carpeta, región, bandera (archivo en assets/banderas o None), lang de HTML, hreflang
IDIOMAS = [
    ("es", "", "europe", "es", "es", "es"),
    ("en", "en", "europe", "en", "en", "en"),
    ("fr", "fr", "europe", "fr", "fr", "fr"),
    ("de", "de", "europe", "de", "de", "de"),
    ("it", "it", "europe", "it", "it", "it"),
    ("pt-PT", "pt-pt", "europe", "pt-PT", "pt-PT", "pt-PT"),
    ("nl", "nl", "europe", "nl", "nl", "nl"),
    ("pl", "pl", "europe", "pl", "pl", "pl"),
    ("ru", "ru", "europe", "ru", "ru", "ru"),
    ("uk", "uk", "europe", "uk", "uk", "uk"),
    ("tr", "tr", "europe", "tr", "tr", "tr"),
    ("es-419", "es-419", "americas", "es-419", "es-419", "es-419"),
    ("pt-BR", "pt-br", "americas", "pt-BR", "pt-BR", "pt-BR"),
    ("ja", "ja", "asia", "ja", "ja", "ja"),
    ("ko", "ko", "asia", "ko", "ko", "ko"),
    ("zh-Hans", "zh-hans", "asia", "zh-Hans", "zh-Hans", "zh-Hans"),
    ("zh-Hant", "zh-hant", "asia", None, "zh-Hant", "zh-Hant"),
    ("hi", "hi", "asia", "hi", "hi", "hi"),
    ("id", "id", "asia", "id", "id", "id"),
    ("th", "th", "asia", "th", "th", "th"),
    ("vi", "vi", "asia", "vi", "vi", "vi"),
    ("ar", "ar", "asia", "ar", "ar", "ar"),
]
RTL = {"ar"}
CAMPOS_HTML = {"hero_title", "privacy_html", "rules_html", "mc_privacy_html", "s_lead2", "s_music_by"}  # llevan etiquetas: no se escapan
# tipo de página: plantilla y archivo de salida ("" en la ruta pública de la portada)
PAGINAS = {
    "inicio": ("inicio.html", "index.html", ""),
    "privacidad": ("privacidad.html", "privacy.html", "privacy.html"),
    "normas": ("normas.html", "normas.html", "normas.html"),
    # Web propia de Platinum Hunter, enlazada desde la portada
    "platinum_hunter": ("platinum_hunter.html", "platinum-hunter.html", "platinum-hunter.html"),
    # Web propia de Saborium, enlazada desde la portada
    "saborium": ("saborium.html", "saborium.html", "saborium.html"),
    # Moodcell: su propia política (la app enlaza nxplosion-lab.github.io/moodcell/privacidad, que lleva aquí)
    "privacidad_moodcell": ("privacidad_moodcell.html", "moodcell-privacy.html", "moodcell-privacy.html"),
}

# Música de fondo por página: fichero de assets/, punto de vuelta y final del trozo que se repite (segundos del fichero).
# El botón y el código, una sola vez, en musica.html. La portada lleva los suyos porque su música va atada a la intro.
MUSICA = {
    "platinum_hunter": ("apocalyptic-dawn.m4a", "16.5", "48.5"),
    "saborium": ("culinary-glow.m4a", "38.941417", "84.655729"),
}


def textos(code):
    with open(os.path.join(WEB, "textos", f"{code}.json"), encoding="utf-8") as f:
        return json.load(f)


def etiquetas(s):
    return re.findall(r"</?[a-z0-9]+", s)


def comprobar_textos(todos):
    """Mismas claves que el español y las mismas etiquetas HTML en lo que lleva HTML."""
    base = todos["es"]
    fallos = []
    for code, t in todos.items():
        faltan = set(base) - set(t)
        sobran = set(t) - set(base)
        vacios = [k for k, v in t.items() if not str(v).strip()]
        if faltan: fallos.append(f"{code}: faltan {sorted(faltan)}")
        if sobran: fallos.append(f"{code}: sobran {sorted(sobran)}")
        if vacios: fallos.append(f"{code}: vacíos {vacios}")
        for k in CAMPOS_HTML:
            if k in t and etiquetas(t[k]) != etiquetas(base[k]):
                fallos.append(f"{code}: las etiquetas de {k} no coinciden con el español")
    return fallos


def letras(s, code):
    """Ancho de la palabra más larga, en letras latinas: con él los títulos gigantes se ajustan para no partirse ni salirse."""
    s = s.replace("\u2060", "")  # marca invisible que impide partir una palabra
    if code in ("ja", "zh-Hans", "zh-Hant"):  # se parten entre caracteres, que son anchos
        return max(9, min(12, round(len(s) * 2.3)))
    if code == "th":  # sin espacios: el navegador parte por sílabas
        return 12
    ancho = {"ko": 2.3, "hi": 1.3, "ar": 1.25, "vi": 1.6}.get(code, 1)
    return max(1, round(max(len(p) for p in re.split(r"[ \n]|(?<=-)", s)) * ancho))


def bandera(flag, base):
    if flag is None:
        return '<span class="zh">繁</span>'
    return f'<img src="{base}assets/banderas/{flag}.png" alt="" width="32" height="24">'


def pagina(plantilla, code, carpeta, flag, html_lang, todos, tipo):
    t = todos[code]
    base = "" if carpeta == "" else "../"
    _, nombre, pag = PAGINAS[tipo]
    ruta = (carpeta + "/" if carpeta else "") + pag
    alternates = "".join(
        f'<link rel="alternate" hreflang="{hl}" href="{URL}{(c + "/" if c else "") + pag}">'
        for _, c, _, _, _, hl in IDIOMAS
    ) + f'<link rel="alternate" hreflang="x-default" href="{URL}{pag}">'

    # Selector: la pastilla y la hoja con los 22 idiomas agrupados por región
    picker = (
        f'<button class="lang" type="button" onclick="document.getElementById(\'langs\').showModal()" aria-haspopup="dialog">'
        f'{bandera(flag, base)}{html.escape(t["lang_name"])}<span class="cv">▼</span></button>'
    )
    grupos = ""
    for reg, clave in (("europe", "region_europe"), ("americas", "region_americas"), ("asia", "region_asia")):
        items = ""
        for c2, carp2, r2, f2, hl2, _ in IDIOMAS:
            if r2 != reg:
                continue
            destino = base + (carp2 + "/" if carp2 else "") + pag
            if destino == "":
                destino = "./"
            on = " on" if c2 == code else ""
            items += (
                f'<a class="it{on}" href="{destino}" hreflang="{hl2}" lang="{hl2}" data-lang="{carp2 or "es"}">'
                f'{bandera(f2, base)}{html.escape(todos[c2]["lang_name"])}</a>'
            )
        grupos += f'<div class="rg">{html.escape(t[clave])}</div><div class="grid">{items}</div>'
    dialog = (
        f'<dialog class="langs" id="langs" onclick="if(event.target===this)this.close()">'
        f'<div class="sheet"><div class="grab"></div><h3>{html.escape(t["lang_title"])}</h3>{grupos}</div></dialog>'
    )
    # Recuerda el idioma elegido; en la raíz, abre la web en el idioma del navegador si no se ha elegido otro
    mapa = json.dumps({c: (carp or "es") for c, carp, *_ in IDIOMAS})
    script = (
        "<script>(function(){"
        "document.querySelectorAll('#langs a[data-lang]').forEach(function(a){a.addEventListener('click',function(){"
        "try{localStorage.setItem('nx-lang',a.dataset.lang)}catch(e){}})});"
    )
    if carpeta == "":
        script += (
            f"var M={mapa};var pag={json.dumps(pag)};"
            "function elegir(){var s=null;try{s=localStorage.getItem('nx-lang')}catch(e){}if(s)return s;"
            "var ls=(navigator.languages&&navigator.languages.length?navigator.languages:[navigator.language||'']);"
            "for(var i=0;i<ls.length;i++){var l=(ls[i]||'').toLowerCase();if(!l)continue;"
            "if(l==='es-es'||l==='es')return 'es';if(l.indexOf('es-')===0)return 'es-419';"
            "if(l==='pt-br')return 'pt-br';if(l.indexOf('pt')===0)return 'pt-pt';"
            "if(l.indexOf('zh')===0)return(/hant|tw|hk|mo/.test(l)?'zh-hant':'zh-hans');"
            "var b=l.split('-')[0];if(b==='in')b='id';for(var k in M){if(k.toLowerCase()===b)return M[k]}}return 'es'}"
            "var d=elegir();if(d&&d!=='es'){window.nxRedirige=1;location.replace(d+'/'+pag+location.search+location.hash)}"
        )
    script += "})();</script>"

    valores = {
        "html_lang": html_lang,
        "dir": "rtl" if code in RTL else "ltr",
        "base": base,
        "home": "./",
        "privacy": "privacy.html",
        "rules": "normas.html",
        "cap": "es" if code in ("es", "es-419") else "en",  # capturas de la app: solo hay en español e inglés
        "canonical": URL + ruta,
        "alternates": alternates,
        "picker": picker,
        "dialog": dialog,
        "script": script,
    }

    def sustituir(m):
        k = m.group(1)
        if k.startswith("n_"):
            return str(letras(t[k[2:]].replace("Google Play", "Google\u00a0Play"), code))
        if k in valores:
            return valores[k]
        v = t[k]
        if tipo in ("platinum_hunter", "saborium") and k in ("play_soon", "ph_final"):
            v = v.replace("Google Play", "Google\u00a0Play")  # en grande, la marca no se parte
        return v if k in CAMPOS_HTML else html.escape(v, quote=True)

    salida = re.sub(r"\{\{([a-z0-9_]+)\}\}", sustituir, plantilla)
    destino = os.path.join(RAIZ, carpeta, nombre) if carpeta else os.path.join(RAIZ, nombre)
    return destino, salida


def generar():
    todos = {c: textos(c) for c, *_ in IDIOMAS}
    fallos = comprobar_textos(todos)
    plantillas = {}
    for tipo, (archivo, _, _) in PAGINAS.items():
        with open(os.path.join(WEB, archivo), encoding="utf-8") as f:
            plantillas[tipo] = f.read()
    with open(os.path.join(WEB, "musica.html"), encoding="utf-8") as f:
        estilos, _, resto = f.read().partition("<!-- CORTE")
    cuerpo = resto.partition("-->\n")[2]
    for tipo, (fichero, vuelta, fin) in MUSICA.items():
        suyo = cuerpo.replace("[[fichero]]", fichero).replace("[[vuelta]]", vuelta).replace("[[fin]]", fin)
        plantillas[tipo] = plantillas[tipo].replace("[[musica_css]]", estilos.strip()).replace("[[musica]]\n", suyo)
    # Las pegatinas que se arrastran (estilos y código), una sola vez, para las páginas de las dos apps
    with open(os.path.join(WEB, "pegatinas.html"), encoding="utf-8") as f:
        estilos, _, resto = f.read().partition("<!-- CORTE")
    for tipo in ("platinum_hunter", "saborium"):
        plantillas[tipo] = plantillas[tipo].replace("[[pegatinas_css]]", estilos.strip()).replace("[[pegatinas]]\n", resto.partition("-->\n")[2])
    archivos = {}
    if not fallos:
        for code, carpeta, _, flag, html_lang, _ in IDIOMAS:
            for tipo in PAGINAS:
                destino, salida = pagina(plantillas[tipo], code, carpeta, flag, html_lang, todos, tipo)
                archivos[destino] = salida
        # La dirección que enlaza la app Moodcell: lleva a su política en el idioma del navegador
        archivos[os.path.join(RAIZ, "moodcell", "privacidad", "index.html")] = (
            '<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Moodcell · Política de privacidad</title>'
            f'<link rel="canonical" href="{URL}moodcell-privacy.html">'
            '<meta http-equiv="refresh" content="0; url=../../moodcell-privacy.html"></head>'
            '<body><a href="../../moodcell-privacy.html">Moodcell · Política de privacidad</a></body></html>\n'
        )
        # Dirección antigua de la versión en inglés
        archivos[os.path.join(RAIZ, "en.html")] = (
            '<!doctype html><html lang="en"><head><meta charset="utf-8"><title>NXplosion Labs</title>'
            f'<link rel="canonical" href="{URL}en/"><meta http-equiv="refresh" content="0; url=en/"></head>'
            '<body><a href="en/">NXplosion Labs</a></body></html>\n'
        )
        urls = []
        for _, carpeta, *_ in IDIOMAS:
            pre = URL + (carpeta + "/" if carpeta else "")
            urls += [pre + pag for _, _, pag in PAGINAS.values()]
        archivos[os.path.join(RAIZ, "sitemap.xml")] = (
            '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            + "".join(f"  <url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n"
        )
        archivos[os.path.join(RAIZ, "robots.txt")] = f"User-agent: *\nAllow: /\nSitemap: {URL}sitemap.xml\n"
        # Dónde avisar de un fallo de seguridad (RFC 9116). «Expires» se renueva aquí, a mano, antes de
        # esa fecha: web-en-linea.yml falla cada día cuando le quedan menos de 30 días.
        archivos[os.path.join(RAIZ, ".well-known", "security.txt")] = (
            "Contact: mailto:seguridad@nxplosionlabs.com\n"
            "Expires: 2027-12-01T00:00:00.000Z\n"
            "Preferred-Languages: es, en\n"
            f"Canonical: {URL}.well-known/security.txt\n"
        )
    return fallos, archivos


def main():
    check = "--check" in sys.argv
    fallos, archivos = generar()
    if fallos:
        print("Textos incompletos:\n  " + "\n  ".join(fallos))
        sys.exit(1)
    desfasados = []
    for ruta, contenido in archivos.items():
        actual = open(ruta, encoding="utf-8").read() if os.path.exists(ruta) else None
        if actual != contenido:
            desfasados.append(os.path.relpath(ruta, RAIZ))
            if not check:
                os.makedirs(os.path.dirname(ruta), exist_ok=True)
                with open(ruta, "w", encoding="utf-8") as f:
                    f.write(contenido)
    if check and desfasados:
        print("La web no está al día con los textos; ejecuta herramientas/generar_web.py:\n  " + "\n  ".join(desfasados))
        sys.exit(1)
    print(f"{len(IDIOMAS)} idiomas, {len(archivos)} archivos" + (f", {len(desfasados)} actualizados" if not check else ", todo al día"))


if __name__ == "__main__":
    main()
