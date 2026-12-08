# El guion · cómo se escribe cada lámina

> Lo lee Claude en el Paso 3. Modelo completo: `ejemplos/cafeteria.json`. El guion va en `<trabajo>/guion.json` (las rutas pueden ser relativas a él).

## Lo de arriba del guion

```json
{
  "marca": {"web": "https://su-pagina.com", "usuario": "@su_cuenta"},
  "plantilla": "minimal",
  "formato": "instagram",
  "slides": [ … ],
  "descripcion": "Gancho de la primera línea\nDos frases de valor.\n#hashtag #hashtag"
}
```

- **`marca`** (una de estas):
  - `{"web": "<link>", "usuario": "@…"}` → `hacer.py` saca logo, colores y letra de su página.
  - `"guardada"` → la que se guardó la vez pasada (`~/.carrusel-pro/marca.json`).
  - A mano (de sus archivos, de una captura o inventada): con los campos nombre, usuario, colores, logo, fuentes y logos, copiados de `marca.json`.
  - Los colores van como fondo, tinta y acento, o como una lista suelta de códigos (por ejemplo #0F172A y #2563EB): el motor elige solo fondo, texto y acento que se lean.
  - Sin marca: `{"usuario": "@…"}` y nada más (diseño neutro y limpio).
- **`usuario`**: su @ de Instagram o TikTok; en LinkedIn, nombre y cargo o empresa («Ana López · Fuerza Lab»). Nunca «tu_cuenta».
- **`plantilla`**: `pro` (limpio y serio: LinkedIn, B2B, marca personal) · `editorial` (comida, moda, belleza) · `minimal` (tecnología, servicios) · `bloque` (ventas, deporte) · `cuaderno` (tips cercanos). Si no la pones y hay `web`, usa la que le va a su página.
- **`formato`**: `instagram` · `tiktok` · `linkedin` (saca también el PDF) · `ambos` (Instagram + TikTok) · `todos`.
- **`descripcion`**: gancho en la primera línea (≤ 70 caracteres), 2 o 3 frases de valor, CTA que aplique y de 3 a 6 hashtags. `hacer.py` le agrega solo los créditos de las fotos.
- Opcionales:
  - `logos_auto` en false: no pone solos los logos de las apps.
  - `idioma`: «en» u otro (si no, se detecta).
  - `salida`: el nombre de la carpeta de resultados, dentro del trabajo (si no, `listo`).

## Las reglas del texto

- **Portada = gancho:** un número, un resultado, una contradicción o una pregunta que duela. Máximo 10 palabras; el subtítulo da una razón para deslizar.
- **Una idea por lámina:** título de 3 a 7 palabras, texto de máximo 30. De 6 a 9 láminas: portada, de 4 a 7 de valor y cierre.
- **Énfasis:** 1 o 2 palabras clave por título entre `*asteriscos*`.
- **Si la portada promete «5 errores» o «3 pasos»**, cada uno va en su lámina `punto` con `num` 1, 2, 3… seguidos (o todos juntos en una `lista`/`pasos`); las demás láminas van sin número.
- **Datos solo con fuente** (lámina `dato` con `fuente`). Nunca inventes cifras, reseñas ni testimonios; `post` es para SU publicación o una cita real con autor.
- **Cierre:** resume la idea + un CTA que siempre aplique («Guárdalo», «Compártelo con alguien que lo necesite», «Síguenos para más»). Nunca «comenta X y te lo mando».
- Varias láminas `punto` seguidas están bien: que cambien entre ellas (foto en una, dibujo en otra).

## Tipos de lámina

Cada lámina: tipo → campos → cuándo.
- `portada` → etiqueta, titulo, subtitulo, y `buscar`, `foto` o `dibujo` (o nada) → siempre la primera.
- `punto` → num, titulo, texto, y `buscar`, `foto` o `dibujo` → un consejo o idea.
- `foto` → `buscar` o `foto`, titulo, texto → una foto que impacta, a toda la lámina.
- `lista` → titulo, items, dibujo → 3 a 5 cosas cortas.
- `pasos` → titulo, items («Paso: detalle») → un cómo se hace.
- `comparacion` → titulo, col_a, col_b, filas [[a, b]…] → antes/ahora, sin/con, mito/realidad.
- `antes_despues` → titulo, antes, despues → un cambio en dos cajas.
- `dato` → cifra, texto, fuente, dibujo → una cifra con fuente.
- `captura` → titulo, texto, `captura` (link de la página o imagen) → la página de la persona, una app o un chat real, dentro de un iPhone.
- `logos` → titulo, texto, logos [{nombre}] (máx. 6) → las apps o herramientas que nombra.
- `post` → titulo, nombre, usuario, avatar, post → una publicación propia o una cita real.
- `cita` → texto, autor → una frase con autor real.
- `cierre` → titulo, cta, dibujo → siempre la última.

## Las imágenes de cada lámina (todo gratis)

- **`"foto": "<ruta>"`** → SUS fotos (van primero, siempre). Una foto marcada `chica` o `borrosa` va en `punto`, nunca a toda la lámina.
- **`"buscar": "<2 o 3 palabras en inglés de lo que SE VE>"`** → `hacer.py` baja fotos libres reales (Openverse y Wikimedia Commons; nunca NC ni ND), pone la mejor y deja una hoja numerada para revisar. Ej.: «coffee grinder», «woman laptop», «gym weights». Búsquedas largas casi no dan nada.
- **`"dibujo": "<nombre>"`** → un dibujo limpio para lo que no tiene foto: `taza`, `foco`, `reloj`, `dinero`, `grafica`, `cohete`, `corazon`, `telefono`, `lupa`, `check`, `estrella`, `libro`, `chispas`, `termometro`, `bolsa`, `mensaje`, `rayo`, `robot`. Para algo a la medida, figuras propias (formato y `EJEMPLOS` en `scripts/iconos.py`). No en todas las láminas.
- **`"captura": "https://su-pagina.com"`** en una lámina `captura` → su página como se ve en un celular, dentro de un iPhone. Sus propias capturas de celular se ponen tal cual (`"captura": "img/mi-captura.png"`).
- **Logos:** no hace falta pedirlos. `hacer.py` pone solos los logos reales de las apps que nombran los textos (Instagram, Canva, Slack, Notion…). En una lámina `logos`, basta `{"nombre": "Canva"}`. Su propio logo sale de su marca.
- **El motor nunca corta una cara ni una captura:** encuadra buscando a la persona; si recortar haría perder mucho, la foto sale completa. Una captura horizontal va completa en una MacBook.
- Un ejemplo con todo: `{"tipo": "logos", "titulo": "Se conecta con *tus apps*", "logos": [{"nombre": "Canva"}, {"nombre": "Instagram"}]}`.

## Colores que combinan

- **Una sola marca manda los colores.** Si el carrusel nombra otras (su club, la app de la que habla), esas aparecen solo con su logo, nunca con su color.
- El acento de su marca se usa exacto; si es muy claro para leerse sobre el fondo (un verde limón sobre blanco), el motor lo oscurece solo en textos y números, sin que tengas que hacer nada.
