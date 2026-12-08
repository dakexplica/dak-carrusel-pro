#!/usr/bin/env python3
"""carrusel-pro · baja imágenes reales y libres de uso, y logos reales de marcas y apps.

  python3 imagenes.py fotos "<qué buscas>" [cuántas=4] [carpeta=imagenes]
      → fotos libres de uso (Wikimedia Commons + Openverse, gratis y sin claves), las MEJORES primero (calidad
        0-100), y una hoja fotos-<qué>.jpg con todas numeradas para mirarlas de un vistazo. Si la búsqueda es
        larga y no da, la acorta sola (BUSQUÉ «…»). Guarda los créditos en creditos.txt.
  python3 imagenes.py logo "<marca o app>" [carpeta=imagenes] [--dominio ejemplo.com]
      → el logo real (Wikimedia Commons). Si no está, el ícono oficial de su página (con --dominio, o el conocido).

Sin claves ni cuentas. Imprime una línea por archivo:  FOTO <ruta> | <autor> | <licencia>   o   LOGO <ruta> | <fuente>
Si no encuentra nada:  NADA <motivo>   (sin internet, o la búsqueda no dio resultados).

Reglas: las fotos son de licencias libres (CC0, CC BY, CC BY-SA o dominio público) y se da crédito en la descripción
cuando la licencia lo pide. Los logos de marcas se usan solo para NOMBRAR esa marca o app (p. ej. «hazlo en Canva»),
nunca para hacer parecer que la marca patrocina o firma el carrusel.
"""
import sys as _sys
for _s in (_sys.stdout, _sys.stderr):   # Windows: la consola es cp1252 y un ✓ o un emoji tumbaría el script
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
import io, json, os, re, sys, urllib.parse, urllib.request

try:
    from PIL import Image
except ImportError:
    print("FALTA Pillow: pip install pillow"); sys.exit(1)

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
UA = "carrusel-pro/2.0 (https://github.com/dakexplica/dak-carrusel-pro)"
LIBRES = ("cc0", "public domain", "pd", "cc by", "cc-by", "cc by-sa", "cc-by-sa", "no restrictions")

# dominios de apps conocidas, para el ícono de respaldo
DOMINIOS = {
    "instagram": "instagram.com", "tiktok": "tiktok.com", "whatsapp": "whatsapp.com", "facebook": "facebook.com",
    "youtube": "youtube.com", "linkedin": "linkedin.com", "x": "x.com", "twitter": "x.com", "canva": "canva.com",
    "adobe express": "adobe.com", "google drive": "drive.google.com", "gmail": "gmail.com", "claude": "claude.ai",
    "chatgpt": "chatgpt.com", "notion": "notion.so", "spotify": "spotify.com", "shopify": "shopify.com",
    "mercado libre": "mercadolibre.com", "amazon": "amazon.com", "netflix": "netflix.com", "uber": "uber.com",
    "gemini": "gemini.google.com", "excel": "microsoft.com", "telegram": "telegram.org", "pinterest": "pinterest.com",
    "slack": "slack.com", "zoom": "zoom.us", "google sheets": "sheets.google.com", "teams": "microsoft.com",
}


def pedir(url, timeout=15, limite=12_000_000):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read(limite)


def nombre_archivo(t):
    t = re.sub(r"[^a-z0-9]+", "-", t.lower().encode("ascii", "ignore").decode()).strip("-")
    return t[:40] or "imagen"


def limpia_html(t):
    return re.sub(r"<[^>]+>", "", t or "").strip()


def commons(busqueda, cuantas, ancho, extra=""):
    q = urllib.parse.urlencode({
        "action": "query", "format": "json", "generator": "search", "gsrnamespace": 6,
        "gsrsearch": f"{busqueda} {extra}".strip(), "gsrlimit": max(10, cuantas * 4),
        "prop": "imageinfo", "iiprop": "url|size|extmetadata", "iiurlwidth": ancho,
        "iiextmetadatafilter": "LicenseShortName|Artist|UsageTerms"})
    datos = json.loads(pedir("https://commons.wikimedia.org/w/api.php?" + q))
    paginas = sorted((datos.get("query", {}).get("pages", {}) or {}).values(), key=lambda p: p.get("index", 99))
    res = []
    for p in paginas:
        ii = (p.get("imageinfo") or [{}])[0]
        md = ii.get("extmetadata", {})
        lic = limpia_html(md.get("LicenseShortName", {}).get("value", ""))
        res.append({"url": ii.get("thumburl") or ii.get("url"), "w": ii.get("width", 0), "h": ii.get("height", 0),
                    "autor": limpia_html(md.get("Artist", {}).get("value", ""))[:80] or "Wikimedia Commons",
                    "licencia": lic or "ver página", "pagina": ii.get("descriptionurl", ""), "titulo": p.get("title", "")})
    return res


def openverse(busqueda, cuantas, fuente=None):
    """Openverse (gratis, sin clave): solo fotografías con licencia que deja usarlas en redes y modificarlas.
    fuente="stocksnap" = fotos de estudio CC0 de alta calidad (se prueba primero)."""
    p = {"q": busqueda, "page_size": max(8, cuantas * 3), "license_type": "commercial,modification",
         "category": "photograph"}
    if fuente:
        p["source"] = fuente
    datos = json.loads(pedir("https://api.openverse.org/v1/images/?" + urllib.parse.urlencode(p), timeout=12))
    return [{"url": r.get("url"), "w": r.get("width") or 0, "h": r.get("height") or 0,
             "autor": (r.get("creator") or "Openverse")[:80],
             "licencia": ("CC0" if r.get("license") == "cc0" else
                          "Public domain" if r.get("license") == "pdm" else f"CC {r.get('license', '').upper()}").strip(),
             "pagina": r.get("foreign_landing_url", ""), "titulo": r.get("title", ""),
             "fuente": r.get("source", "")} for r in datos.get("results", [])]


def licencia_ok(lic):
    """Libre para usar en un carrusel: CC0, dominio público, CC BY, CC BY-SA. Nunca NC (no comercial) ni ND
    (no se puede modificar: ponerle texto encima ya es modificarla)."""
    l = lic.lower()
    if re.search(r"\b(nc|nd)\b|non.?commercial|no.?deriv", l):
        return False
    return any(k in l for k in LIBRES)


def es_escaneo(r):
    """Láminas de libros viejos y escaneos (Commons está lleno): no sirven de foto del tema."""
    t = f"{r.get('titulo', '')} {r.get('autor', '')}".lower()
    return bool(re.search(r"internet archive|book images|\((1[5-9]\d\d)\)|\b1[5-9]\d\d\b.*(page|plate|book)|"
                          r"\.(png|tif|tiff|djvu|pdf)$|harper|magazine|illustration from", t))


def variantes(busqueda):
    """La búsqueda tal cual y, si no da, cada vez más corta (las búsquedas largas casi nunca dan nada)."""
    pal = busqueda.split()
    vs = [" ".join(pal[:n]) for n in range(len(pal), 1, -1)] or [busqueda]
    if len(pal) >= 3:
        vs.append(" ".join(pal[-2:]))         # a veces lo importante va al final («woman … desk»)
    return list(dict.fromkeys(vs))


def candidatas(busqueda, cuantas):
    """Junta resultados de Wikimedia Commons y Openverse (los dos gratis y sin claves), de la búsqueda más
    precisa a la más corta, hasta tener de dónde elegir."""
    vistas, lista, usada = set(), [], busqueda

    def junta(res, v, pide_titulo=False):
        nonlocal usada
        pal = [p.lower() for p in v.split() if len(p) > 2]
        for r in res:
            firma = (r["titulo"].lower(), r["w"], r["h"])          # la misma foto con otra dirección
            if r["url"] in vistas or firma in vistas or not licencia_ok(r["licencia"]) or es_escaneo(r) \
                    or (r["w"] or 9999) < 800:
                continue
            # Commons encuentra la palabra en cualquier parte de la ficha: se pide que esté en el título
            if pide_titulo and pal and not all(p in r["titulo"].lower() for p in pal):
                continue
            if not lista:
                usada = v
            vistas.add(r["url"]); vistas.add(firma); lista.append(r)

    # 1) Openverse: fotos de estudio (StockSnap, CC0) y luego fotografías en general; las más relevantes
    for v in variantes(busqueda):
        for fuente in ("stocksnap", None):
            try:
                junta([r for r in openverse(v, cuantas, fuente) if r["url"]], v)
            except Exception:
                pass
        if len(lista) >= cuantas * 2:
            return lista, usada
    if len(lista) >= cuantas:
        return lista, usada
    # 2) Wikimedia Commons (más resolución, menos relevancia): solo si falta de dónde elegir
    for v in variantes(busqueda):
        try:
            junta([r for r in commons(v, cuantas, 1600, "filetype:bitmap") if r["url"]], v, pide_titulo=True)
        except Exception:
            pass
        if len(lista) >= cuantas * 3:
            break
    return lista, usada


def hoja_contacto(rutas, salida):
    """Todas las fotos bajadas en una sola imagen, numeradas, para mirarlas de un vistazo y elegir."""
    try:
        from PIL import ImageDraw, ImageFont
        ims = [Image.open(r).convert("RGB") for r in rutas]
        alto, m = 520, 24
        ims = [im.resize((max(1, int(im.width * alto / im.height)), alto)) for im in ims]
        W = sum(i.width for i in ims) + m * (len(ims) + 1)
        hoja = Image.new("RGB", (W, alto + 2 * m), (244, 245, 247))
        d = ImageDraw.Draw(hoja)
        f = ImageFont.truetype(os.path.join(AQUI, "..", "fuentes", "InstrumentSans-Bold.ttf"), 44)
        x = m
        for k, im in enumerate(ims):
            hoja.paste(im, (x, m))
            d.ellipse([x + 12, m + 12, x + 72, m + 72], fill=(17, 17, 17))
            t = str(k + 1)
            d.text((x + 42 - f.getlength(t) / 2, m + 16), t, font=f, fill=(255, 255, 255))
            x += im.width + m
        hoja.save(salida, quality=85)
        return salida
    except Exception:
        return None


def fotos(busqueda, cuantas, carpeta):
    os.makedirs(carpeta, exist_ok=True)
    lista, usada = candidatas(busqueda, cuantas)
    if not lista:
        print("NADA no encontré fotos libres para eso (o no hay internet). Prueba con 2 o 3 palabras en inglés "
              "de lo que se VE en la foto (p. ej. «coffee cup», «woman laptop»).")
        raise SystemExit(3)
    if usada != busqueda:
        print(f"BUSQUÉ «{usada}» (con «{busqueda}» completo no había fotos libres)")
    try:
        import encuadre
    except Exception:
        encuadre = None
    bajadas = []                               # baja más de las que pide y se queda con las MEJORES, no las primeras
    tope = min(len(lista), cuantas * 2 + 2, 12)
    for orden, r in enumerate(lista[:tope]):
        try:
            im = Image.open(io.BytesIO(pedir(r["url"])))
            im.load()
        except Exception:
            continue
        if min(im.size) < 500:
            continue
        tmp = os.path.join(carpeta, f".tmp-{len(bajadas)}.jpg")
        im.convert("RGB").save(tmp, quality=90)
        try:
            pts, notas = encuadre.puntaje(tmp) if encuadre else (min(im.size) // 20, [])
        except Exception:
            pts, notas = min(im.size) // 20, []
        try:                                   # sin color = foto vieja o escaneo: casi nunca es lo que se busca
            from PIL import ImageStat
            mini = im.convert("RGB").resize((64, 64))
            sat = ImageStat.Stat(mini.convert("HSV")).mean[1] / 255
            if sat < 0.10:
                pts -= 35; notas = [n for n in notas if n != "persona"] + ["sin color"]
        except Exception:
            pass
        if "captura de pantalla" in notas:
            pts -= 30                          # un cartel o una gráfica, no una foto del tema
        if r.get("fuente") == "stocksnap":
            pts += 10                          # fotos de estudio, nítidas y bien iluminadas
        pts += int(20 * (1 - orden / max(1, tope)))   # relevancia: las primeras de la búsqueda más precisa pesan más
        if re.search(r"(^|[^a-z])(dsc|img|dcim)_?\d|\d{4}-\d{2}-\d{2}[_ -]\d{2}", r["titulo"].lower()):
            pts -= 15                          # título de cámara («IMG_2024…»): nadie la describió, suele no ser del tema
        bajadas.append((pts, notas, tmp, r))
    if not bajadas:
        print("NADA las fotos encontradas no se pudieron bajar. Prueba otra búsqueda."); raise SystemExit(3)
    bajadas.sort(key=lambda b: -b[0])
    creditos, rutas = [], []
    for n, (pts, notas, tmp, r) in enumerate(bajadas, 1):
        if n > cuantas:
            os.remove(tmp); continue
        ruta = os.path.join(carpeta, f"{nombre_archivo(busqueda)}-{n}.jpg")
        os.replace(tmp, ruta); rutas.append(ruta)
        extra = f" | calidad {pts}/100" + (f" ({', '.join(notas)})" if notas else "")
        print(f"FOTO {ruta} | {r['autor']} | {r['licencia']} | {re.sub(r'^File:', '', r['titulo'])[:65]}{extra}")
        creditos.append(f"{os.path.basename(ruta)} · {r['autor']} · {r['licencia']} · {r['pagina']}")
    with open(os.path.join(carpeta, "creditos.txt"), "a", encoding="utf-8") as f:
        f.write("\n".join(creditos) + "\n")
    hoja = hoja_contacto(rutas, os.path.join(carpeta, f"fotos-{nombre_archivo(busqueda)}.jpg"))
    if hoja:
        print(f"MIRA {hoja} (todas numeradas, de mejor a peor: elige viéndolas)")


# Logos revisados a mano (archivo exacto en Wikimedia). Lo más usado en carruseles de IA y redes.
CONOCIDOS = {
    "instagram": "Instagram logo 2022.svg", "tiktok": "Tiktok icon.svg", "whatsapp": "WhatsApp.svg",
    "linkedin": "LinkedIn icon.svg", "facebook": "2023 Facebook icon.svg", "youtube": "YouTube full-color icon (2017).svg",
    "x": "X logo 2023.svg", "twitter": "X logo 2023.svg", "claude": "Claude AI symbol.svg",
    "google drive": "Google Drive icon (2020).svg", "drive": "Google Drive icon (2020).svg",
    "adobe express": "Adobe Express 2026 icon.svg", "gmail": "Gmail icon (2020).svg", "chatgpt": "ChatGPT-Logo.svg",
    "openai": "ChatGPT-Logo.svg", "notion": "Notion-logo.svg", "spotify": "Spotify icon.svg",
    "shopify": "Shopify logo 2018.svg", "telegram": "Telegram logo.svg", "pinterest": "Pinterest-logo.png",
    "gemini": "Google Gemini logo.svg", "excel": "Microsoft Office Excel (2019–present).svg",
    "google calendar": "Google Calendar icon (2020).svg", "threads": "Threads (app) logo.svg",
    "canva": ("en.wikipedia.org", "Canva Logo.svg"),
    "netflix": "Netflix 2015 logo.svg", "amazon": "Amazon logo.svg", "uber": "Uber logo 2018.svg",
    "calendar": "Google Calendar icon (2020).svg", "slack": "Slack icon 2019.svg", "zoom": "Zoom Communications Logo.svg",
    "google sheets": "Google Sheets logo (2014-2020).svg", "teams": "Microsoft Office Teams (2018–present).svg",
}


def archivo_wiki(wiki, nombre, ancho=600):
    q = urllib.parse.urlencode({"action": "query", "format": "json", "titles": "File:" + nombre,
                                "prop": "imageinfo", "iiprop": "url", "iiurlwidth": ancho})
    paginas = json.loads(pedir(f"https://{wiki}/w/api.php?" + q))["query"]["pages"].values()
    p = list(paginas)[0]
    return p["imageinfo"][0]["thumburl"] if "imageinfo" in p else None


def puntaje(titulo, marca):
    t = titulo.lower().replace("file:", "").replace("_", " ")
    m = marca.lower()
    if m not in t:
        return -99
    pts = 3 if t.startswith(m) else 0
    pts += 2 if re.search(r"\b(logo|icon|symbol|isotipo|logotipo)\b", t) else 0
    pts -= 6 if re.search(r"combined|with|parody|fan|wikipedia|user|screenshot|old|former|antiguo|19\d\d|200\d|201[0-6]", t) else 0
    return pts


def guardar(url, ruta):
    im = Image.open(io.BytesIO(pedir(url)))
    im.load()
    im.convert("RGBA").save(ruta)


def logo(marca, carpeta, dominio=None):
    os.makedirs(carpeta, exist_ok=True)
    ruta = os.path.join(carpeta, f"logo-{nombre_archivo(marca)}.png")
    clave = marca.lower().strip()
    # 1) los revisados a mano
    if clave in CONOCIDOS:
        wiki, archivo = CONOCIDOS[clave] if isinstance(CONOCIDOS[clave], tuple) else ("commons.wikimedia.org", CONOCIDOS[clave])
        try:
            url = archivo_wiki(wiki, archivo)
            if url:
                guardar(url, ruta)
                print(f"LOGO {ruta} | logo oficial ({archivo})"); return
        except Exception:
            pass
    # 2) búsqueda en Wikimedia, quedándose solo con archivos que se llaman como la marca
    try:
        cand = commons(f"{marca} logo", 4, 600, "filetype:drawing") + commons(f"{marca} icon", 2, 600, "filetype:drawing")
    except Exception:
        cand = []
    cand = sorted([r for r in cand if puntaje(r["titulo"], marca) >= 3], key=lambda r: -puntaje(r["titulo"], marca))
    for r in cand:
        try:
            guardar(r["url"], ruta)
            print(f"LOGO {ruta} | Wikimedia Commons ({r['titulo']}) · revísalo con la vista: puede ser una versión vieja"); return
        except Exception:
            continue
    # 3) el ícono de su página
    dominio = dominio or DOMINIOS.get(clave)
    if dominio:
        try:
            im = Image.open(io.BytesIO(pedir(f"https://www.google.com/s2/favicons?domain={dominio}&sz=256")))
            im.load()
            if min(im.size) >= 96:
                im.convert("RGBA").save(ruta)
                print(f"LOGO {ruta} | ícono de {dominio} (pequeño: úsalo chico)"); return
        except Exception:
            pass
    print(f"NADA no encontré el logo de {marca}. Pide el PNG (mejor sin fondo) o su página web (--dominio ejemplo.com).")
    raise SystemExit(3)


def main():
    a = sys.argv[1:]
    if len(a) < 2 or a[0] not in ("fotos", "logo"):
        print(__doc__); sys.exit(1)
    if a[0] == "fotos":
        cuantas = int(a[2]) if len(a) > 2 and a[2].isdigit() else 4
        carpeta = a[3] if len(a) > 3 else (a[2] if len(a) > 2 and not a[2].isdigit() else "imagenes")
        fotos(a[1], min(cuantas, 10), carpeta)
    else:
        dominio = None
        if "--dominio" in a:
            i = a.index("--dominio"); dominio = a[i + 1]; del a[i:i + 2]
        logo(a[1], a[2] if len(a) > 2 else "imagenes", dominio)
    try:
        import version; version.avisar()
    except Exception:
        pass


if __name__ == "__main__":
    main()
