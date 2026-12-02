#!/usr/bin/env python3
"""Freno de gasto de dak-carrusel-pro: ¿esta herramienta gasta créditos o dinero de la persona?

  python3 gasto.py <herramienta> [<herramienta>…]   → una línea por herramienta:
        GRATIS <herramienta> | <para qué sirve en esta skill>
        GASTA  <herramienta> | <por qué> → NO la uses. Solo si la persona la pidió con esas palabras y,
                                          después de tu aviso de que gasta créditos, dijo «sí» en este chat.
        NO_SE  <herramienta> | no está en la lista → trátala como GASTA: pregunta antes.
  python3 gasto.py --lista   → todas las herramientas que conoce

Corre esto ANTES de llamar cualquier herramienta de un conector (Canva, Adobe, Magnific/Freepik, ElevenLabs,
generadores de imágenes…). La skill diseña sola y gratis: no necesita ninguna herramienta que gaste.
Se puede pasar el nombre completo (p. ej. mcp__xxxx__create-design) o solo el final (create-design).
Sin dependencias (solo Python).
"""
import sys as _sys
for _s in (_sys.stdout, _sys.stderr):   # Windows: la consola es cp1252 y un ✓ o un emoji tumbaría el script
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
import re, sys

# Canva: lo que NO gasta nada, también con la cuenta gratis
CANVA_GRATIS = {
    "create-upload-url": "subir cada lámina (PNG) a su Canva → Proyectos → Subidos → Imágenes",
    "upload-asset-from-url": "subir una imagen que YA está en un link público que la persona te dio",
    "search-designs": "buscar un diseño suyo (solo lectura)",
    "read-design": "leer un diseño suyo (solo lectura)",
    "get-assets": "ver datos de las imágenes de un diseño suyo",
    "get-export-formats": "ver en qué formatos se puede exportar un diseño suyo",
    "export-design": "descargar un diseño suyo (PNG, PDF…)",
    "edit-design": "cambiar texto o imágenes de un diseño SUYO que te señaló (sin IA); guardar solo con su ok",
    "list-folder-items": "ver qué hay en una carpeta suya",
    "search-folders": "buscar una carpeta suya",
    "help": "contestar dudas de cómo se usa Canva",
    "resolve-shortlink": "abrir un link corto de Canva que te pasó",
    "list-comments": "leer comentarios de un diseño suyo",
    "list-replies": "leer respuestas a comentarios",
}
# Canva: lo que usa la IA de Canva (créditos) o funciones de pago (Pro / Teams / Enterprise)
CANVA_GASTA = {
    "create-design": "IA de Canva: genera el diseño con créditos de IA (en la cuenta gratis son pocos y se acaban)",
    "generate-design": "IA de Canva (créditos)",
    "generate-design-structured": "IA de Canva (créditos)",
    "create-design-from-candidate": "termina un diseño hecho con IA de Canva (créditos)",
    "request-outline-review": "es el primer paso de un diseño con IA de Canva (créditos)",
    "generate-image": "IA de Canva para imágenes (créditos)",
    "get-generate-image-job": "parte de generar imágenes con IA (créditos)",
    "get-create-design-async-job": "parte de generar diseños con IA (créditos)",
    "resize-design": "Redimensionar (Magic Switch) es de Canva Pro",
    "remove-background": "Quitar fondo es de Canva Pro",
    "separate-image-layers": "IA de Canva (créditos)",
    "create-video": "IA de Canva para video (créditos)",
    "create-design-from-brand-template": "plantillas de marca: Canva Enterprise",
    "create-brand-template-draft": "plantillas de marca: Canva Enterprise",
    "publish-brand-template": "plantillas de marca: Canva Enterprise",
    "get-brand-template-dataset": "plantillas de marca: Canva Enterprise",
    "list-brand-kits": "kit de marca: Canva Pro",
    "import-design-from-url": "no sirve aquí: pide un link público y nunca se suben sus archivos a otro sitio para eso",
    "merge-designs": "cambia páginas de sus diseños (borrar es para siempre): solo si te lo pide y aprueba",
}
# Otros conectores o servicios que cobran o gastan créditos (nombres o pedazos de nombre)
OTROS_GASTA = [
    (r"firefly|generative|generate_image|image_generate|images_generate|text_to_image|fill_area|generative_expand",
     "IA generativa (Adobe Firefly u otra): gasta créditos"),
    (r"license_and_download_stock|stock_download|stock_to_creation", "foto de stock con licencia de pago"),
    (r"magnific|freepik|images_|video_generate|video_|models3d|audio_tts|audio_music|audio_sfx|voice",
     "Magnific/Freepik, video, voz o música con IA: gasta créditos"),
    (r"elevenlabs|tts|speech|music|sound_effect", "voz o audio con IA (ElevenLabs u otra): gasta créditos"),
    (r"dall|openai|gemini|imagen|midjourney|stability|replicate|ai_gateway", "generador de imágenes de pago"),
    (r"buy|purchase|checkout|subscribe|upgrade", "compra o suscripción"),
]


def corto(nombre):
    return re.sub(r"^mcp__[^_]+(?:_[^_]+)*?__", "", nombre.strip()).strip()


def revisa(nombre):
    n = corto(nombre)
    if n in CANVA_GRATIS:
        return f"GRATIS {n} | {CANVA_GRATIS[n]}"
    if n in CANVA_GASTA:
        return (f"GASTA  {n} | {CANVA_GASTA[n]} → NO la uses. Lo gratis: diseñar con esta skill y subir las "
                "láminas con create-upload-url. Solo si la persona la pidió con esas palabras y dijo «sí» a tu aviso.")
    for patron, porque in OTROS_GASTA:
        if re.search(patron, n.lower()):
            return f"GASTA  {n} | {porque} → NO la uses sin el «sí» de la persona después de avisarle."
    return f"NO_SE  {n} | no está en la lista → trátala como si gastara: pregunta antes de usarla."


def main():
    a = sys.argv[1:]
    if not a or a[0] in ("-h", "--help"):
        print(__doc__); sys.exit(1)
    if a[0] == "--lista":
        for k, v in CANVA_GRATIS.items():
            print(f"GRATIS {k} | {v}")
        for k, v in CANVA_GASTA.items():
            print(f"GASTA  {k} | {v}")
        return
    for n in a:
        print(revisa(n))


if __name__ == "__main__":
    main()
