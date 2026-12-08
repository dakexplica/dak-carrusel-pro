#!/usr/bin/env python3
"""carrusel-pro · toma una captura de una página web, como se ve en un celular (para la lámina `captura`).

  python3 captura.py <link> [salida.png] [--compu]

Usa lo que haya en la compu, en este orden: Playwright (si está instalado) o Google Chrome / Chromium / Edge
en modo invisible. Si no hay ninguno, imprime NO_HAY y hay que pedirle a la persona una captura de su celular.
Imprime:  CAPTURA <ruta>   o   NO_HAY <motivo>
Solo abre páginas públicas; nunca entra a cuentas.
"""
import sys as _sys
for _s in (_sys.stdout, _sys.stderr):   # Windows: la consola es cp1252 y un ✓ o un emoji tumbaría el script
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
import os, shutil, subprocess, sys, tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)

OCULTAR = """[id*=cookie i],[class*=cookie i],[id*=consent i],[class*=consent i],[id*=onetrust i],[class*=onetrust i],
[id*=didomi i],[class*=cmp i],[id*=gdpr i],[class*=gdpr i],[aria-label*=cookie i],[class*=CookieBanner],
[id*=popup i][class*=modal i]{display:none!important} body,html{overflow:auto!important}"""

CELULAR = (390, 844, 3)      # iPhone 15: ancho, alto, escala
COMPU = (1440, 900, 2)


def con_playwright(url, salida, w, h, esc, movil):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        nav = p.chromium.launch()   # Playwright ya arranca su Chromium aislado, sin tocar el llavero de la compu
        ctx = nav.new_context(viewport={"width": w, "height": h}, device_scale_factor=esc, is_mobile=movil,
                              has_touch=movil, locale="es-MX")
        pag = ctx.new_page()
        try:
            pag.goto(url, wait_until="networkidle", timeout=15000)
        except Exception:                 # páginas que nunca se quedan quietas (anuncios, chats): basta con que cargue
            pag.wait_for_load_state("load", timeout=15000)
        pag.wait_for_timeout(1500)
        # avisos de cookies y ventanas que tapan la página (sin aceptar nada por la persona: solo se ocultan)
        import json as _j
        pag.evaluate(LIMPIAR % _j.dumps(OCULTAR))
        pag.evaluate("window.scrollTo(0,0)")
        pag.screenshot(path=salida)
        nav.close()


def navegadores():
    rutas = [
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Chromium.app/Contents/MacOS/Chromium",
        "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    ]
    for n in ("google-chrome", "chromium", "chromium-browser", "microsoft-edge"):
        r = shutil.which(n)
        if r:
            rutas.append(r)
    return [r for r in rutas if os.path.exists(r)]


# Lo que se corre DENTRO de la página antes de la captura (solo lee y oculta; nunca hace clic ni acepta nada):
# espera a que las imágenes terminen de cargar y esconde avisos de cookies, ventanas y barras pegadas que tapan.
LIMPIAR = r"""
(async () => {
  const ocultar = el => el.style.setProperty('display', 'none', 'important');
  const chico = el => (el.innerText || '').length < 2500 && el !== document.body && el !== document.documentElement;
  // 1) avisos conocidos (OneTrust, Didomi, Cookiebot…), solo si son un aviso y no la página entera
  const sel = %s.split('{')[0];
  for (const el of document.querySelectorAll(sel)) { if (chico(el)) ocultar(el); }
  // 2) cualquier cosa pegada a la pantalla que hable de cookies o privacidad, o una capa oscura que tapa todo
  const palabras = /cookie|consent|consentimiento|privacidad|privacy|gdpr|rgpd|newsletter|suscr[ií]bete|subscribe/i;
  for (const el of document.querySelectorAll('body *')) {
    const cs = getComputedStyle(el);
    if (cs.position !== 'fixed' && cs.position !== 'sticky') continue;
    const r = el.getBoundingClientRect();
    const grande = r.width * r.height > innerWidth * innerHeight * 0.6;
    const abajo = r.bottom >= innerHeight - 4 && r.top > innerHeight * 0.3;
    if (chico(el) && palabras.test(el.innerText || '') && (abajo || grande || parseInt(cs.zIndex) > 100)) ocultar(el);
    else if (grande && (el.innerText || '').trim().length < 40 && /rgba?\(0, 0, 0/.test(cs.backgroundColor)) ocultar(el);
  }
  document.documentElement.style.setProperty('overflow', 'auto', 'important');
  document.body.style.setProperty('overflow', 'auto', 'important');
  for (const img of document.images) { img.loading = 'eager'; }
  const fin = Date.now() + 8000;
  while (Date.now() < fin) {
    const vis = [...document.images].filter(i => i.getBoundingClientRect().top < innerHeight);
    if (vis.every(i => i.complete && (i.naturalWidth > 0 || !i.currentSrc))) break;
    await new Promise(r => setTimeout(r, 250));
  }
  await new Promise(r => setTimeout(r, 1200));   // fundidos y fotos que se aclaran al cargar
  return 'ok';
})()
"""


class _Conexion:
    pass


def _ws_abrir(url_ws):
    """Cliente WebSocket mínimo (solo para hablar con el Chrome invisible que abrimos aquí, en 127.0.0.1)."""
    import base64, socket, urllib.parse
    u = urllib.parse.urlparse(url_ws)
    if u.hostname not in ("127.0.0.1", "localhost"):
        raise ValueError("solo local")
    s = socket.create_connection((u.hostname, u.port), timeout=30)
    clave = base64.b64encode(os.urandom(16)).decode()
    s.sendall((f"GET {u.path} HTTP/1.1\r\nHost: {u.hostname}:{u.port}\r\nUpgrade: websocket\r\n"
               f"Connection: Upgrade\r\nSec-WebSocket-Key: {clave}\r\nSec-WebSocket-Version: 13\r\n\r\n").encode())
    resp = b""
    while b"\r\n\r\n" not in resp:
        resp += s.recv(4096)
    c = _Conexion(); c.sock = s; c.resto = resp.split(b"\r\n\r\n", 1)[1]
    return c


def _ws_mandar(s, texto):
    import struct
    datos = texto.encode()
    cab = bytearray([0x81])
    n = len(datos)
    if n < 126:
        cab.append(0x80 | n)
    elif n < 65536:
        cab.append(0x80 | 126); cab += struct.pack(">H", n)
    else:
        cab.append(0x80 | 127); cab += struct.pack(">Q", n)
    masc = os.urandom(4)
    cab += masc
    s.sock.sendall(bytes(cab) + bytes(b ^ masc[i % 4] for i, b in enumerate(datos)))


def _ws_leer(s):
    import struct
    def exacto(n):
        while len(s.resto) < n:
            trozo = s.sock.recv(65536)
            if not trozo:
                raise ConnectionError("cerrado")
            s.resto += trozo
        d, s.resto = s.resto[:n], s.resto[n:]
        return d
    mensaje = b""
    while True:
        b0, b1 = exacto(2)
        n = b1 & 0x7F
        if n == 126:
            n = struct.unpack(">H", exacto(2))[0]
        elif n == 127:
            n = struct.unpack(">Q", exacto(8))[0]
        mensaje += exacto(n)
        if b0 & 0x80:
            return mensaje.decode("utf-8", "replace")


def chrome_base(nav, perfil):
    """Chrome invisible con un perfil temporal y vacío. Las banderas del llavero son para que Chrome NUNCA abra el
    llavero de la compu ni pida contraseñas (en Mac, sin ellas, saldría una ventana pidiendo permiso)."""
    return [nav, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--user-data-dir={perfil}",
            "--use-mock-keychain", "--password-store=basic", "--no-first-run", "--no-default-browser-check"]


def puerto_libre():
    import socket
    with socket.socket() as so:
        so.bind(("127.0.0.1", 0))
        return int(so.getsockname()[1])


def con_chrome_limpio(url, salida, w, h, esc, movil):
    """Chrome invisible manejado desde aquí: espera a que cargue, oculta avisos de cookies y luego captura."""
    import base64, http.client, json, time
    for nav in navegadores():
        perfil = tempfile.mkdtemp(prefix="carrusel-captura-")
        puerto = puerto_libre()   # solo se habla con este Chrome, en esta misma compu (127.0.0.1)
        args = chrome_base(nav, perfil) + [f"--remote-debugging-port={puerto}",
                                           "--remote-debugging-address=127.0.0.1", "about:blank"]
        proc = subprocess.Popen(args, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        try:
            lista = None
            for _ in range(100):
                try:
                    con = http.client.HTTPConnection("127.0.0.1", puerto, timeout=5)
                    con.request("GET", "/json/list")
                    lista = json.loads(con.getresponse().read())
                    con.close()
                    if any(x.get("type") == "page" for x in lista):
                        break
                except Exception:
                    pass
                time.sleep(0.1)
            if not lista:
                continue
            pagina = next(x for x in lista if x.get("type") == "page")
            s = _ws_abrir(pagina["webSocketDebuggerUrl"])
            n = [0]

            def cdp(metodo, params=None, espera=None, limite=30):
                n[0] += 1
                _ws_mandar(s, json.dumps({"id": n[0], "method": metodo, "params": params or {}}))
                fin = time.time() + limite
                visto_evento = espera is None
                resultado = None
                while time.time() < fin:
                    m = json.loads(_ws_leer(s))
                    if m.get("id") == n[0]:
                        resultado = m.get("result", {})
                        if visto_evento:
                            return resultado
                    elif espera and m.get("method") == espera:
                        visto_evento = True
                        if resultado is not None:
                            return resultado
                return resultado or {}

            cdp("Page.enable")
            cdp("Emulation.setDeviceMetricsOverride", {"width": w, "height": h, "deviceScaleFactor": esc,
                                                         "mobile": movil})
            if movil:
                cdp("Emulation.setTouchEmulationEnabled", {"enabled": True})
                cdp("Network.setUserAgentOverride", {"userAgent": "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) "
                    "AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1",
                    "acceptLanguage": "es-MX,es"})
            cdp("Page.navigate", {"url": url}, espera="Page.loadEventFired", limite=25)
            time.sleep(1.5)
            cdp("Runtime.evaluate", {"expression": LIMPIAR % json.dumps(OCULTAR), "awaitPromise": True,
                                     "returnByValue": True}, limite=20)
            cdp("Runtime.evaluate", {"expression": "window.scrollTo(0,0)"})
            r = cdp("Page.captureScreenshot", {"format": "png", "captureBeyondViewport": False})
            if r.get("data"):
                with open(salida, "wb") as fh:
                    fh.write(base64.b64decode(r["data"]))
            s.sock.close()
        except Exception:
            pass
        finally:
            proc.terminate()
            try:
                proc.wait(timeout=5)
            except Exception:
                proc.kill()
            shutil.rmtree(perfil, ignore_errors=True)
        if os.path.exists(salida) and os.path.getsize(salida) > 5000:
            return True
    return False


def con_chrome(url, salida, w, h, esc, movil):
    for nav in navegadores():
        perfil = tempfile.mkdtemp(prefix="carrusel-captura-")
        args = chrome_base(nav, perfil) + [
                f"--window-size={w},{h}", f"--force-device-scale-factor={esc}", f"--screenshot={salida}",
                "--virtual-time-budget=6000"]
        if movil:
            args.append("--user-agent=Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 "
                        "(KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")
        try:
            subprocess.run(args + [url], capture_output=True, timeout=60)
        except Exception:
            pass
        shutil.rmtree(perfil, ignore_errors=True)
        if os.path.exists(salida) and os.path.getsize(salida) > 5000:
            return True
    return False


def main():
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    if not a:
        print(__doc__); sys.exit(1)
    url = a[0] if a[0].startswith("http") else "https://" + a[0]
    salida = a[1] if len(a) > 1 else "captura.png"
    movil = "--compu" not in sys.argv
    w, h, esc = CELULAR if movil else COMPU
    os.makedirs(os.path.dirname(os.path.abspath(salida)), exist_ok=True)
    hecho = False
    try:
        con_playwright(url, salida, w, h, esc, movil)
        hecho = os.path.exists(salida)
    except Exception:
        hecho = False
    if not hecho:
        hecho = con_chrome_limpio(url, salida, w, h, esc, movil)
    if not hecho:   # último recurso: captura directa (sin poder ocultar avisos)
        hecho = con_chrome(url, salida, w, h, esc, movil)
    if hecho and movil:
        try:
            from PIL import Image
            import marcos
            marcos.con_barra(Image.open(salida)).save(salida)   # como una captura de celular de verdad
        except Exception:
            pass
    print(f"CAPTURA {salida}" if hecho else
          "NO_HAY no tengo un navegador para tomar la captura. Pídele a la persona una captura de su celular.")
    try:
        import version; version.avisar()
    except Exception:
        pass


if __name__ == "__main__":
    main()
