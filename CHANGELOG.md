# Qué cambió

## 1.2.0 · más fácil y sin errores
- **Todo de una vez:** con solo el tema (y tu página, si quieres tu marca) ya no pregunta de más: busca fotos reales, pone los logos de las apps que mencionas, saca tu marca, dibuja las láminas, escribe la descripción con los créditos y te enseña cómo se ve publicado. Antes eran muchos pasos sueltos y era fácil que algo fallara.
- **Instrucciones más cortas y claras** (de 275 a ~100 renglones): lo largo pasó a `references/`, así Claude sigue el camino correcto sin perderse.
- **Nunca gasta tus créditos:** Canva es opcional y solo se usa para subir tus láminas gratis; si una herramienta pide pago, créditos o Pro, se detiene y te pregunta. Si Canva falla, te entrega el carrusel igual.
- **Colores que se leen:** si tu marca usa un color muy claro (un verde limón sobre blanco), lo oscurece solo en textos y números para que se lean, sin cambiar tu marca.
- **Fotos mejor elegidas y encuadradas:** distingue las fotos chicas de las medianas, ya no confunde café o madera con una persona, la foto de la portada llena su espacio sin cortar cabezas y no repite fotos.
- **Tu letra:** si es de pago, usa sola la gratis más parecida a su estilo y te lo dice, sin preguntarte.
- **Más logos reales:** Slack, Google Sheets, Microsoft Teams y Zoom, además de los de antes; y los logos de tu marca con rutas relativas ya no se pierden.
- **Listas más legibles:** con pocas ideas, letra más grande y líneas suaves entre ellas.
- Colores en lista suelta (`["#0F172A", "#2563EB"]`) ya funcionan: elige solo fondo, texto y acento.

## 1.1.2 · más transparente para los escáneres de seguridad
- **El aviso de versión es obviamente inofensivo:** solo lee el `version.json` público de este repo en GitHub (una lectura, sin mandar ningún dato tuyo) y lo explica al principio de `scripts/version.py`. Antes, un escáner de skills lo marcaba como «crítico» por cómo estaba escrito, aunque nunca mandó nada.
- Menos falsas alarmas: textos de la skill reescritos para que los escáneres no los confundan con comandos, la captura de tu página explica por qué Chrome no abre tu llavero, y el instalador va con versión fija (`npx skills@1.9.1`).
- Para probar el aviso sin internet: `python3 scripts/version.py --probar <version.json>`.

## 1.1.1 · Windows
- **En Windows ya funciona de punta a punta:** antes, la revisión de lo que falta se detenía en algunas computadoras con Windows por un símbolo (✓) que la consola no sabía mostrar. Probado con todos los scripts.

## 1.1.0 · nunca gasta tus créditos, y fotos mucho mejores
- **Freno de gasto:** la skill diseña todo ella misma y gratis. **Nunca usa la IA de Canva** (ni Canva Pro, stock de pago o generadores de imágenes) por su cuenta: antes de usar cualquier herramienta de un conector revisa si gasta, y si gasta no la usa sin tu sí. «Hazlo en Canva» = te lo diseña gratis y te lo sube a tu Canva.
- **Canva gratis, paso a paso:** te sube cada lámina a **Subidos → Imágenes** y te dice cómo armarlo ahí en 2 toques.
- **Fotos libres mucho mejores:** busca primero fotos de estudio (CC0), acorta sola las búsquedas largas, descarta escaneos de libros viejos y licencias que no dejan modificar la foto, elige las mejores (no las primeras) y te las enseña todas numeradas para escoger.
- **El cierre ya no corta el texto:** si la frase final es larga, baja de renglón; y sin dibujo, el cierre queda centrado (antes dejaba media lámina vacía).
- **La vista de TikTok se lee mejor:** la descripción blanca lleva sombra también sobre láminas claras.
- **La mini guía se ofrece bien la primera vez** (antes, el aviso de versión podía hacer que nunca saliera) y recuerda tu nombre y en qué paso vas.
- En Windows usa `py` si `python3` no existe.

## 1.0.0 · primera versión
- **Se adapta a tu marca:** le das el link de tu página (o una captura de tu perfil de Instagram) y saca tu logo, tus colores, **tu letra** y hasta fotos tuyas. Si tu letra es de pago, usa la gratis más parecida y te lo dice; o te enseña 3 para elegir. Sin marca, sale un diseño neutro y limpio.
- **Con lo tuyo, como quieras dárselo:** una carpeta, imágenes arrastradas al chat, un documento o texto pegado. Junta tu logo, tus fotos, tu letra y tus notas aunque estén revueltos, escribe las láminas con tus ideas y pone tus fotos donde mejor quedan (también lámina de foto a pantalla completa).
- **Imágenes reales:** fotos libres de uso del tema (con su crédito) y los logos reales de las apps que mencionas (Instagram, Canva, WhatsApp…).
- **Láminas de todo tipo:** tu página dentro de un iPhone, paso a paso, comparación (antes/ahora), fila de logos y publicación tipo X.
- **Así se ve publicado:** te enseña tu carrusel dentro de un iPhone, en Instagram y en TikTok, antes de subirlo.
- **LinkedIn:** también te lo deja en PDF, que es como LinkedIn muestra los carruseles.
- **Rápida:** una sola ronda de preguntas y a trabajar.
- **Fotos que nunca cortan caras:** ordena tus fotos de mejor a peor, descarta las borrosas o chicas y encuadra a la persona sin cortarle la cabeza. Las capturas de pantalla salen completas, en un iPhone o una MacBook.
- **Logos de todo lo que mencionas:** el de tu marca y el de cada app o empresa que nombras; si falta uno, la skill lo nota sola.
- **Estilo Pro:** limpio y serio para LinkedIn y marca personal, con tu foto a toda la portada. Colores de una sola marca para que combinen.
- **Canva (opcional, también la cuenta gratis):** te sube el carrusel a tu Canva para retocarlo, sin gastar créditos. La IA de Canva solo si tú la pides. También Adobe Express y Google Drive.
- **Con vida aunque no uses Canva:** fondos que alternan con el color de tu marca, fotos con sombra y tus logos en la portada y el cierre.
- Revisa sola lo que te falta y te pide permiso antes de instalar nada. Aviso silencioso de versiones nuevas.
- Mini guía interactiva de 3 pasos (~5 min): tu primer carrusel, con tu marca y listo para subir.

> Cada vez que subimos una versión, cambian dos cosas: el número en `version.json` y este archivo. La skill avisa de una versión nueva **solo si existe**; si no hay, no dice nada.
