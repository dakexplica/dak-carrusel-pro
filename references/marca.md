# Su marca y lo suyo · detalle del Paso 2

> Con marca, todo sale de ella (colores, logo, su letra, sus fotos) y el carrusel no se parece al de nadie. Sin marca, diseño neutro y limpio. Nunca se exige nada.

## Con página web (lo normal)
- En el guion: `"marca": {"web": "<link>", "usuario": "@…"}`. `hacer.py` corre `marca.py web` y trae colores, logo, su letra (ya bajada) y el estilo que le va. Deja `MIRA …/marca.jpg`: enséñaselo en una línea («Saqué tu logo, tus colores y tu letra. ¿Así?» · **Así está bien** · **Otra letra** · **Otros colores**).
- La línea `LETRA` dice si su letra es de pago o propia y qué gratis parecida usó: **díselo en una línea**, sin preguntar. Si tiene el archivo `.ttf`/`.otf`, se usa tal cual: `"fuentes": {"titulo": "<ruta>"}`.
- **¿Es SU marca?** Si da la página de otra empresa y no es claro que trabaja ahí: «¿Es tu marca o la quieres de inspiración?». De inspiración: sus colores y su letra, pero **su propio** nombre y @, nunca el logo ni el @ de esa empresa.
- `NO_ABRE` (la página no deja leerse): pide una captura de su página o sus colores.

## Otra letra
- Con un nombre: `python3 <skill>/scripts/fuentes.py bajar "<Letra>" <trabajo>/marca/fuentes` (Google Fonts, gratis).
- Si no sabe cuál: `fuentes.py muestra "<A>" "<B>" "<C>" --texto "<su título>" --carpeta <trabajo>/marca` con 3 de `fuentes.py ideas` y que elija viendo `muestras.jpg`.

## Solo Instagram (sin página)
Instagram no deja leer perfiles desde fuera (ni a nosotros ni a nadie). Pide **una captura de su perfil** y corre `python3 <skill>/scripts/marca.py capturas <img…> --carpeta <trabajo>/marca`. Copia al guion `colores` de `marca.json`; el @ lo lees tú en la captura.

## Lo suyo, como lo dé (fotos, logo, notas revueltas)
Carpeta, imágenes arrastradas al chat, texto pegado, un PDF o Word, o todo mezclado.
1. `python3 <skill>/scripts/marca.py archivos <cada archivo o carpeta> --carpeta <trabajo>/marca`. En la app de Claude, lo subido está en `/mnt/user-data/uploads/`. En Claude Code, si pegó una imagen sin archivo, pídele que la **arrastre** al chat o que diga en qué carpeta está.
2. Lee su contenido (la línea `TEXTOS`, lo pegado; un Word en Mac: `textutil -convert txt <archivo> -output <trabajo>/texto.txt`). **El carrusel sale de SUS ideas:** ordénalas, escoge el gancho, quita lo repetido. No inventes; si falta algo importante (precio, horario), pregúntalo en una línea.
3. `marca.py archivos` ordena sus fotos de mejor a peor (`MEJORES …`) y deja `tus-fotos.jpg` numerada: usa las de arriba, la más llamativa en la portada. Las `CAPTURAS` van en lámina `captura`. Fotos libres o dibujos solo para huecos, y dilo.
4. En el guion: `"marca": {"nombre", "usuario", "colores", "logo", "fuentes"}` copiados de `marca.json`, y `"foto": "<ruta>"` en cada lámina. Nunca muevas, renombres ni borres sus archivos.

## Invéntamela
3 identidades distintas (fondo/tinta/acento, una letra de `fuentes.py ideas`, estilo). Renderiza solo la portada de cada una (`carrusel.py <guion> <carpeta> --solo-portada --marca <m.json>`), júntalas con `comparar.py` y que elija viéndolas.

## Guardarla para la próxima
`hacer.py <guion> --guardar-marca` la guarda en `~/.carrusel-pro/` (logo, letra, colores, @). La siguiente vez basta `"marca": "guardada"` y la pregunta es «¿Uso tu marca guardada, <nombre>?». En la app de Claude no se guardan archivos: dale el bloque `marca` del guion para pegar en las instrucciones de un Proyecto.
