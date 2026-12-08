#!/usr/bin/env python3
"""carrusel-pro · TODO DE UNA VEZ: del guion al carrusel listo para subir (el camino normal de la skill).

  python3 hacer.py <trabajo>/guion.json [--guardar-marca]

Hace, en orden y solo lo que haga falta (todo gratis, sin claves ni cuentas):
  1. Marca  · "marca": {"web": "<su página>"}  → su logo, sus colores y su letra (marca.py web).
              "marca": "guardada"              → la que se guardó la vez pasada (~/.carrusel-pro/marca.json).
  2. Fotos  · en cada lámina con "buscar": "<2 o 3 palabras en inglés de lo que se VE>" baja fotos libres
              (Openverse y Wikimedia Commons) y pone la mejor; nunca repite foto. Créditos a la descripción.
  3. Logos  · los logos REALES de las apps y marcas que nombran los textos (Instagram, Canva, Claude…).
  4. Página · "captura": "https://…" en una lámina captura → la página dentro de un iPhone.
  5. Dibuja las láminas, escribe descripcion.txt (con los créditos) y la vista de cómo se ve publicado.

Escribe en <trabajo>/listo/ (o "salida" del guion) y al final imprime un resumen:
  LISTO <carpeta> · MIRA <imagen que hay que revisar con los ojos> · AVISO <algo que conviene arreglar>
  · LETRA <qué letra usó> · CREDITO <foto que pide crédito>
--guardar-marca: guarda la marca (logo, colores, letra, @) en ~/.carrusel-pro/ para la próxima vez.
"""
import sys as _sys
for _s in (_sys.stdout, _sys.stderr):   # Windows: la consola es cp1252 y un ✓ o un emoji tumbaría el script
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
import json, os, re, shutil, subprocess, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
try:
    import carrusel
except SystemExit:
    raise
GUARDADA = os.path.expanduser("~/.carrusel-pro")

# apps y marcas que se reconocen solas en los textos → nombre para imagenes.py logo
APPS = {
    "claude": "claude", "chatgpt": "chatgpt", "openai": "chatgpt", "gemini": "gemini", "canva": "canva",
    "instagram": "instagram", "tiktok": "tiktok", "linkedin": "linkedin", "whatsapp": "whatsapp",
    "youtube": "youtube", "spotify": "spotify", "notion": "notion", "shopify": "shopify", "excel": "excel",
    "google drive": "google drive", "gmail": "gmail", "telegram": "telegram", "pinterest": "pinterest",
    "threads": "threads", "facebook": "facebook", "netflix": "netflix", "uber": "uber",
    "google calendar": "google calendar", "adobe express": "adobe express", "slack": "slack",
    "google sheets": "google sheets", "microsoft teams": "teams", "amazon": "amazon",
}
CLAVES_TEXTO = ("titulo", "subtitulo", "texto", "etiqueta", "autor", "post", "col_a", "col_b", "antes", "despues", "cifra")

avisos, mirar, creditos = [], [], []


def corre(args, cwd, timeout=240):
    """Corre otro script de ESTA skill (misma carpeta, mismo Python; nada de afuera) y devuelve sus líneas.
    Nunca se cae: si falla, devuelve lo que hubo."""
    try:
        r = subprocess.run([sys.executable, os.path.join(AQUI, args[0])] + args[1:], cwd=cwd, capture_output=True,
                           text=True, encoding="utf-8", errors="replace", timeout=timeout)
        salida = (r.stdout or "") + (r.stderr or "")
    except subprocess.TimeoutExpired:
        salida = "NADA tardó demasiado (sin internet o la página no responde)"
    lineas = [l.strip() for l in salida.splitlines() if l.strip()]
    for l in lineas:
        if l.startswith("NUEVA "):
            print(l)                       # aviso de versión nueva (silencioso si no hay)
    return lineas


def sin_acento(t):
    import unicodedata
    return "".join(ch for ch in unicodedata.normalize("NFD", str(t).lower()) if unicodedata.category(ch) != "Mn")


# ---------- 1. marca ----------
def marca(g, trabajo):
    m = g.get("marca")
    if m == "guardada" or (isinstance(m, dict) and m.get("guardada")):
        ruta = os.path.join(GUARDADA, "marca.json")
        if os.path.exists(ruta):
            mg = json.load(open(ruta, encoding="utf-8"))
            extra = m if isinstance(m, dict) else {}
            g["marca"] = dict(mg, **{k: v for k, v in extra.items() if k != "guardada"})
            g.setdefault("plantilla", mg.get("plantilla") or "minimal")
            print(f"MARCA la guardada: {mg.get('nombre') or mg.get('usuario')}")
        else:
            avisos.append("no hay marca guardada todavía: sale con el estilo elegido (pásale su página para la próxima)")
            g["marca"] = {}
        return
    if not isinstance(m, dict):
        g["marca"] = {}
        return
    web = m.get("web")
    if not web or m.get("colores"):
        return
    carpeta = os.path.join(trabajo, "marca")
    mj = os.path.join(carpeta, "marca.json")
    if not (os.path.exists(mj) and json.load(open(mj, encoding="utf-8")).get("web", "").rstrip("/").split("//")[-1]
            .startswith(re.sub(r"^https?://", "", web).rstrip("/").split("/")[0])):
        lineas = corre(["marca.py", "web", web, carpeta], trabajo, timeout=180)
        for l in lineas:
            if l.startswith(("INSTAGRAM", "NO_ABRE")):
                print(l)
        if not os.path.exists(mj):
            avisos.append("su página no se dejó leer: salió con el estilo elegido. Pídele una captura de su página "
                          "o sus colores y su logo (marca.py capturas …)")
            return
    mm = json.load(open(mj, encoding="utf-8"))
    nuevo = {k: mm[k] for k in ("nombre", "colores", "logo", "fuentes") if mm.get(k)}
    nuevo.update({k: v for k, v in m.items() if k != "web"})      # lo que ya trae el guion manda
    g["marca"] = nuevo
    if not g.get("plantilla"):
        g["plantilla"] = mm.get("estilo_sugerido") or "minimal"
    if os.path.exists(os.path.join(carpeta, "marca.jpg")):
        mirar.append(("su marca (logo, colores y letra)", os.path.join(carpeta, "marca.jpg")))
    if mm.get("letra_parecida"):
        print(f"LETRA su letra «{mm.get('letra_web')}» es de pago o propia: usé la gratis más parecida, "
              f"{mm['letra_parecida']} (díselo en una línea)")


# ---------- 2. fotos ----------
def fotos(g, trabajo):
    img = os.path.join(trabajo, "img")
    usadas = {s.get("foto") for s in g["slides"] if s.get("foto")}
    for i, s in enumerate(g["slides"], 1):
        q = s.pop("buscar", None)
        if not q or s.get("foto"):
            continue
        tipo = s.get("tipo", "punto")
        grande = tipo in ("foto", "portada")
        lineas = corre(["imagenes.py", "fotos", q, "6" if grande else "4", img], trabajo)
        cand = []
        for l in lineas:
            if l.startswith("FOTO "):
                partes = [p.strip() for p in l[5:].split("|")]
                cand.append({"ruta": partes[0], "autor": partes[1] if len(partes) > 1 else "",
                             "lic": partes[2] if len(partes) > 2 else "", "notas": l})
            elif l.startswith("BUSQUÉ"):
                print(f"FOTOS lámina {i}: {l}")
        cand = [c for c in cand if os.path.exists(c["ruta"]) and c["ruta"] not in usadas]

        def nota(c, k):
            return k in c["notas"]
        buenas = [c for c in cand if not nota(c, "chica")]
        if grande:
            mejores = [c for c in buenas if not nota(c, "mediana")]
            if tipo == "portada":
                # a toda la lámina (estilo pro): mejor vertical; en caja bajo el título: mejor horizontal
                from PIL import Image
                sangre = s.get("a_sangre", g.get("plantilla") == "pro")
                def forma(c):
                    w, h = Image.open(c["ruta"]).size
                    return h > w if sangre else w >= h * 1.15
                mejores = [c for c in mejores if forma(c)] or mejores
            buenas = mejores or buenas
        elige = (buenas or cand or [None])[0]
        if not elige:
            avisos.append(f"lámina {i}: no encontré fotos libres de «{q}»" +
                          (" (va con su dibujo)" if s.get("dibujo") else ": va sin foto. Prueba otras palabras o pídele una suya"))
            if tipo == "foto":
                s["tipo"] = "punto"
            continue
        s["foto"] = elige["ruta"]
        usadas.add(elige["ruta"])
        hoja = os.path.join(img, "fotos-" + re.sub(r"[^a-z0-9]+", "-", sin_acento(q)).strip("-")[:40] + ".jpg")
        if os.path.exists(hoja):
            mirar.append((f"las fotos que encontré para la lámina {i} (puse la mejor; si otra cuenta mejor la idea, cámbiala)", hoja))
        lic = elige["lic"].lower()
        if "by" in lic:                      # CC BY / CC BY-SA piden crédito; CC0 y dominio público no
            creditos.append(f"Foto: {elige['autor']} ({elige['lic']})")


# ---------- 3. logos ----------
def logos(g, trabajo):
    img = os.path.join(trabajo, "img")
    m = g["marca"]
    propia = sin_acento(m.get("nombre", ""))
    # lámina «logos» con solo el nombre: se baja cada logo
    for i, s in enumerate(g["slides"], 1):
        for it in s.get("logos", []):
            if it.get("img") or not it.get("nombre"):
                continue
            ruta = baja_logo(it["nombre"], img, trabajo)
            if ruta:
                it["img"] = ruta
            else:
                avisos.append(f"lámina {i}: no encontré el logo de «{it['nombre']}»: pídele el PNG o quítalo")
        if s.get("logos"):
            s["logos"] = [it for it in s["logos"] if it.get("img")]
    if g.get("logos_auto") is False:
        return
    texto = " ".join(str(sl.get(k, "")) for sl in g["slides"] for k in CLAVES_TEXTO)
    texto += " " + " ".join(str(x) for sl in g["slides"] for k in ("items", "filas") for x in (sl.get(k) or []))
    texto = sin_acento(texto)
    en_lamina = " ".join(sin_acento(it.get("nombre", "")) for sl in g["slides"] for it in sl.get("logos", []))
    ya = " ".join(sin_acento(os.path.basename(r)) for r in m.get("logos", []))
    nuevos = []
    for palabra, app in APPS.items():
        if re.search(r"\b" + palabra + r"\b", texto) and app not in propia and app.split()[0] not in ya \
                and app not in en_lamina and app not in [n for n, _ in nuevos]:
            nuevos.append((app, palabra))
    lista = list(m.get("logos", []))
    for app, _ in nuevos:
        if len(lista) >= 4:
            avisos.append(f"mencionas «{app}» pero ya van 4 logos arriba: si importa, ponlo en una lámina logos")
            continue
        ruta = baja_logo(app, img, trabajo)
        if ruta:
            lista.append(ruta)
    if lista:
        m["logos"] = lista


def baja_logo(nombre, img, trabajo):
    ruta = os.path.join(img, "logo-" + re.sub(r"[^a-z0-9]+", "-", sin_acento(nombre)).strip("-") + ".png")
    if os.path.exists(ruta):
        return ruta
    for l in corre(["imagenes.py", "logo", nombre, img], trabajo, timeout=90):
        if l.startswith("LOGO "):
            r = l[5:].split("|")[0].strip()
            if "revísalo" in l:
                mirar.append((f"el logo de {nombre} (búsqueda automática: revisa que sea el actual)", r))
            return r
    return None


# ---------- 4. capturas de su página ----------
def capturas(g, trabajo):
    for i, s in enumerate(g["slides"], 1):
        u = s.get("captura")
        if not (isinstance(u, str) and u.startswith("http")):
            continue
        ruta = os.path.join(trabajo, "img", f"pagina-{i}.png")
        if not os.path.exists(ruta):
            os.makedirs(os.path.dirname(ruta), exist_ok=True)
            corre(["captura.py", u, ruta], trabajo, timeout=120)
        if os.path.exists(ruta):
            s["captura"] = ruta
        else:
            avisos.append(f"lámina {i}: no pude tomar la captura de su página (no hay navegador). Pídele una captura "
                          "desde su celular; mientras, la lámina va sin ella")
            s.pop("captura", None)
            s["tipo"] = "punto"


# ---------- 5. guardar la marca ----------
def guardar_marca(g):
    m = dict(g.get("marca") or {})
    os.makedirs(GUARDADA, exist_ok=True)

    def copia(r):
        if r and os.path.exists(r):
            dst = os.path.join(GUARDADA, os.path.basename(r))
            if os.path.abspath(r) != os.path.abspath(dst):
                shutil.copy(r, dst)
            return dst
        return r
    if m.get("logo"):
        m["logo"] = copia(m["logo"])
    m["fuentes"] = {k: copia(v) for k, v in (m.get("fuentes") or {}).items() if isinstance(v, str)}
    m.pop("logos", None)                     # los logos de apps dependen de cada carrusel
    m["plantilla"] = g.get("plantilla")
    json.dump(m, open(os.path.join(GUARDADA, "marca.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(f"GUARDADA {os.path.join(GUARDADA, 'marca.json')} (la próxima vez: \"marca\": \"guardada\")")


def main():
    a = sys.argv[1:]
    if not a or a[0] in ("-h", "--help"):
        print(__doc__); sys.exit(1)
    ruta = os.path.abspath(a[0])
    try:
        g = json.load(open(ruta, encoding="utf-8"))
    except json.JSONDecodeError as e:
        print(f"ERROR el guion tiene un error de escritura en la línea {e.lineno}, columna {e.colno} ({e.msg}). Corrígelo y repite.")
        sys.exit(2)
    except OSError:
        print(f"ERROR no existe el guion «{a[0]}»."); sys.exit(2)
    trabajo = os.path.dirname(ruta)
    os.makedirs(os.path.join(trabajo, "img"), exist_ok=True)
    # la carpeta de salida siempre queda DENTRO del trabajo (solo el nombre, nunca una ruta a otro lado)
    salida = os.path.join(trabajo, re.sub(r"[^A-Za-z0-9_-]", "", str(g.get("salida", "listo"))) or "listo")
    marca(g, trabajo)
    carrusel.preparar(g, trabajo)
    capturas(g, trabajo)
    g.setdefault("plantilla", "minimal")
    fotos(g, trabajo)
    logos(g, trabajo)
    if g["marca"].get("usuario", "").strip() in ("", "@", "@tu_cuenta", "tu_cuenta"):
        avisos.append("falta su @ (o su nombre y cargo en LinkedIn) para el pie: pregúntaselo y vuelve a correr")
    try:
        rutas = carrusel.render(g, salida)
    except SystemExit as e:
        print("NO_DIBUJÉ: corrige lo de arriba en el guion y vuelve a correr hacer.py")
        sys.exit(e.code or 2)
    # guion final con todo resuelto (rutas completas): sirve para la vista y para rehacer con carrusel.py
    final = os.path.join(salida, "guion-final.json")
    with open(final, "w", encoding="utf-8") as fh:
        fh.write(json.dumps(g, ensure_ascii=False, indent=1))
    carpetas = sorted({os.path.dirname(r) for r in rutas})
    desc = (g.get("descripcion") or "").strip()
    if creditos:
        desc = (desc + "\n\n" if desc else "") + " · ".join(dict.fromkeys(creditos))
    for c in carpetas + ([salida] if salida not in carpetas else []):
        if desc:
            open(os.path.join(c, "descripcion.txt"), "w", encoding="utf-8").write(desc + "\n")
    if not g.get("descripcion"):
        avisos.append("el guion no trae \"descripcion\": escríbela (gancho, 2-3 frases, CTA, 3-6 hashtags) y vuelve a correr")
    for c in carpetas:
        mirar.append(("todas las láminas de un vistazo" + (f" ({os.path.basename(c)})" if c != salida else ""),
                      os.path.join(c, "_revision.jpg")))
    for c in carpetas:
        red = os.path.basename(c) if os.path.basename(c) in ("instagram", "tiktok") else "instagram"
        for l in corre(["vista.py", c, "--guion", final, "--red", red], trabajo, timeout=120):
            if l.startswith("VISTA "):
                mirar.append((f"cómo se ve publicado en {red.capitalize()}" +
                              (" (LinkedIn usa las mismas láminas; súbele el PDF)" if os.path.basename(c) == "linkedin" else ""),
                              l[6:].strip()))
    if "--guardar-marca" in a:
        guardar_marca(g)
    print(f"LISTO {salida}  ({len(rutas)} láminas" + (", con PDF para LinkedIn" if any(
        os.path.exists(os.path.join(c, "carrusel.pdf")) for c in carpetas) else "") + ")")
    for que, r in mirar:
        print(f"MIRA {r}  ← {que}")
    for c in dict.fromkeys(creditos):
        print(f"CREDITO {c}")
    for av in avisos:
        print(f"AVISO {av}")
    try:
        import version; version.avisar()
    except Exception:
        pass


if __name__ == "__main__":
    main()
