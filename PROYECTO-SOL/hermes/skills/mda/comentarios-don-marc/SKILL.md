---
name: comentarios-don-marc
description: Saca los comentarios de Don Marc de una entrada del RESUMEN DIARIO de Notion que Sol pega en el chat, los ordena en vistos buenos, preguntas y pedidos, y propone respuestas de una línea. Usar cuando Sol pegue el texto del reporte con las negritas de Don Marc o pida "qué dijo Don Marc".
version: 0.2.0
author: Sol (RISOS) con Claude Code
platforms: [windows]
metadata:
  hermes:
    tags: [MDA, RISOS, Notion, Don Marc]
    related_skills: [borrador-reporte-diario]
---

# Comentarios de Don Marc

Tarea 2 del inventario de tareas repetitivas de RISOS. Si tenés las herramientas de Notion (`notion-fetch`, solo lectura), podés leer vos mismo la entrada en la página RESUMEN DIARIO (`30df43e6-295a-8099-b893-fff221c1dfa1`); si no, **trabajás solo con el texto que Sol pega.** Nunca escribís en Notion. Sol decide qué se hace con cada punto y es ella quien le contesta a Don Marc.

## Leer la entrada más reciente del RESUMEN DIARIO (camino fijo, sin improvisar)

La página es enorme (más de 250 000 caracteres): Hermes la guarda aparte en `cache\spillover` y te deja solo la ruta. No la leas entera ni pruebes otras formas. En **una sola llamada** a la terminal corré exactamente esto, cambiando solo la ruta:

```
python3 -c 'import json,sys; t=json.load(open(sys.argv[1],encoding="utf-8")).get("text",""); i=t.find("////"); print(t[:i+4] if i!=-1 else t[:8000])' "<ruta del archivo guardado>"
```

Imprime las propiedades de la página («VB Mc», «Comnts Mc») y la primera entrada, hasta la primera línea de barras `////`. Con eso alcanza: no vuelvas a abrir la página.

## Cómo encontrar sus comentarios

Don Marc comenta escribiendo en negrita dentro del texto del reporte de Sol. Según cómo lo copie Sol, la negrita llega así:

- `<b>...</b>` o `<strong>...</strong>` (copiado como HTML o desde la herramienta de Notion);
- `**...**` (copiado como Markdown).

Si Sol te da un archivo en vez de pegar el texto, leelo entero antes de ordenar: tu lector de archivos corta las líneas muy largas (aparece `[truncated]`). En ese caso usá en la terminal `fold -s -w 200 "<ruta del archivo>"`, que solo lee. Nunca ordenes los comentarios con una entrada cortada.

Si el texto no tiene ninguna de esas marcas, no adivines cuál es de él y cuál de Sol: pedile que lo copie con formato (en Notion, «Copiar como Markdown») o que te marque las frases de él.

Además, Don Marc llena dos propiedades de la página: **«VB Mc»** (visto bueno) y **«Comnts Mc»** (comentario general). Si Sol las pega, incluilas.

Muchas negritas empiezan con una «o» suelta (`oBien Sol`): es un tic de cómo escribe, no forma parte del comentario. Quitala al citarlo.

Las marcas «o PVC» (o «PVC» solo) no significan nada: ignoralas, no las pongas en ningún grupo ni preguntes por ellas. Una aclaración entre paréntesis como «(CE)» tampoco es un visto bueno: es una nota sobre la frase; no hace falta responderla.

## Cómo ordenarlos

Usá solo la entrada del día que pide Sol (cada día empieza con la fecha, como `DEC04`, y termina con una línea de barras `////`). Si no dice cuál, tomá la primera, que es la más reciente.

Para cada comentario, decí a qué frase del reporte responde (pocas palabras) y ponelo en uno de estos grupos:

1. **Visto bueno:** «ok», «Bien Sol», «Gracias». Van todos juntos en una sola línea, sin repetirlos.
2. **Preguntas:** todo lo que pide una respuesta de Sol. Para cada una, proponé una respuesta de una línea, en primera persona de Sol, que ella tiene que confirmar o corregir. **Si la pregunta es sobre algo que solo Sol sabe** (de quién fue una idea, si lo hizo sola, cuánto tardó, qué opina), **no supongas ninguna respuesta, ni siquiera la más probable**: escribí solo `[completa Sol]`. Proponé texto únicamente cuando la respuesta está escrita en la entrada o en el repositorio.
3. **Pedidos y decisiones:** algo que Don Marc quiere que se haga, cambie o espere. Cada uno como un pendiente corto con verbo («Coordinar con Silvia cuándo activar Orison»).
4. **Dudoso:** una marca que no se entiende (por ejemplo `o???` sin contexto). No la interpretes: decí que conviene preguntarle a él.

Si la entrada no tiene ningún comentario, decilo en una línea y mencioná qué dicen «VB Mc» y «Comnts Mc» si las pegó.

## Reglas

- Citá a Don Marc corto y sin corregirle la ortografía; no le cambies el sentido.
- No opines sobre Don Marc ni sobre cómo lee o escribe (nada de «parece que leyó rápido»): solo ordenás lo que dijo.
- Respuestas de una línea por punto: el reporte no se acorta, lo que se agrega es breve.
- No mandás nada, no escribís en Notion ni en el repositorio. Si Sol quiere guardar los pendientes, le mostrás el texto y lo pega ella (o lo hace Claude Code).
