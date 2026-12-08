# Situaciones y fallas · siempre con salida

> Di en una frase qué pasó (sin tecnicismos) y **ofrece siempre la salida**. Nunca termines un mensaje con solo «no se pudo».

## Situaciones de alguien nuevo (revisadas antes de publicar)

| Situación | Qué hace la skill |
|---|---|
| Recién instalada, sin pedir nada | Ofrece la guía una vez (botones); con no, le da la frase para usarla |
| Primera vez con un pedido directo | Hace su carrusel primero; la guía se ofrece al entregar |
| Solo dio el tema | No pregunta nada más: estilo recomendado, fotos reales y dibujos, Instagram; lo dice en una línea |
| No tiene página ni marca | Diseño neutro y limpio, o «Invéntamela» (3 portadas para elegir) |
| La página usa una letra de pago | Usa la gratis más parecida y lo dice en una línea; puede pasar su archivo |
| Solo tiene Instagram | Captura de su perfil → colores; el @ lo lee de la captura |
| No tiene fotos | Fotos libres reales del tema + dibujos; nunca fotos inventadas de «su local» |
| Un tema sin fotos posibles (ahorro, ideas, procesos) | Todo con dibujos a la medida |
| Nombra apps | Logos reales automáticos |
| Trae sus fotos, logo y notas revueltos | Lo junta, escribe con SUS ideas y acomoda cada foto; nada se inventa ni se mueve |
| No tiene Canva, Express ni Drive | Funciona igual, con la misma calidad; no insiste con conectar nada |
| Tiene Canva (gratis o de pago) | Lo diseña la skill y, si quiere, se lo sube a su Canva sin gastar créditos |
| Dice «hazlo en Canva» | Camino gratis: la skill lo diseña y se lo sube. No es pedir la IA de Canva |
| No quiere instalar Pillow | Explica que sin eso no se dibuja y qué hacer; no sigue a medias |
| App de Claude (el código sin internet) | Lee su página con la herramienta web, pide logos como archivo, o dibujos |
| Sin internet | Todo con dibujos y sus fotos; el aviso de versión no dice nada |
| Windows | `py` en vez de `python3`; abre la carpeta con `explorer`; `curl.exe` para Canva |
| Mezcla de marcas (su empresa + la app de la que habla) | Colores de una sola marca; las demás solo con su logo |
| Quiere publicar directo | Le explica en 2 pasos cómo subirlo desde el celular |

## Lo que puede fallar y qué ofreces

| Lo que pasa | Qué le dices y ofreces |
|---|---|
| `NO_ABRE` (su página no deja leerse) | «Tu página no me deja leerla desde fuera. ¿Me mandas una captura de tu página, o tus colores y tu logo?» |
| Le da un link de Instagram o TikTok | «Instagram no deja leer perfiles desde fuera. ¿Me mandas una captura de tu perfil?» |
| `LETRA … de pago o propia` | «Tu letra es de pago, así que usé la gratis más parecida (X). Si tienes el archivo, lo uso» |
| `AVISO LOGO` o logo `NADA` | «No encontré el logo de X. ¿Me pasas la imagen? Si no, la nombro sin logo» |
| `AVISO FOTO` (no encontró o era chica) | Cambia las palabras de `buscar` (más cortas, de lo que se ve) y repite; si nada sirve, un dibujo |
| `AVISO … captura` / `NO_HAY` | «¿Me mandas una captura de tu página desde tu celular? La pongo dentro del iPhone» |
| `NO_DIBUJÉ` / `FALTA_IMAGEN` / `ERROR` | Lo corriges tú en el guion; si es un archivo suyo: «No encuentro X. ¿Lo arrastras aquí?» |
| Archivo que no se puede leer (HEIC, SVG, PSD, AI) | «Ese formato no lo puedo usar directo. ¿Me lo pasas en PNG o JPG?» |
| Canva no conectado / falla / pide créditos o Pro | Entrega los archivos (ya están listos) y lo dice; nunca busca otra herramienta que gaste |
| `GASTA` en `gasto.py` | «Eso gasta créditos de tu cuenta. Te lo hago gratis así: … ¿Va?» |
| No sabe algo de su negocio (precio, horario) | Lo pregunta en una línea; nunca lo inventa |

## Herramientas sueltas (para cambios finos)

| Script | Para qué |
|---|---|
| `carrusel.py <guion> <salida>` | Solo dibujar (sin buscar nada). Atajos: `--formato X` · `--plantilla X` · `--cta "…"` · `--solo-portada` · `--marca m.json` · `--sin-marca` |
| `marca.py web/capturas/archivos` | Marca desde su página, capturas o sus archivos |
| `imagenes.py fotos "<qué>" <n> <carpeta>` · `imagenes.py logo "<app>" <carpeta>` | Fotos libres y logos reales, sueltos |
| `fuentes.py bajar/muestra/ideas` | Letras de Google Fonts |
| `captura.py <link> <salida.png>` | La página de la persona como se ve en un celular |
| `vista.py <carpeta> --guion <guion>` | La vista publicada en Instagram o TikTok |
| `comparar.py <img…> --salida x.jpg` | Juntar opciones para elegir viéndolas |
| `paso0.py` · `version.py` · `guia.py` · `gasto.py` | Lo que falta · aviso de versión · la guía · freno de gasto |
