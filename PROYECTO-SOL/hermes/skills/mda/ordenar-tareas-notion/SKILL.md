---
name: ordenar-tareas-notion
description: Lee las tareas de Sol en Notion (Seguimiento de TAREAS y los comentarios de Don Marc del RESUMEN DIARIO), las analiza y le arma una lista ordenada de qué hacer primero, con el motivo de cada lugar. Usar cuando Sol pida "ordená mis tareas", "qué hago hoy", "qué tengo pendiente en Notion" o "el enfoque del día".
version: 0.2.4
author: Sol (RISOS) con Claude Code
platforms: [windows]
metadata:
  hermes:
    tags: [MDA, RISOS, Notion, tareas]
    related_skills: [comentarios-don-marc, borrador-reporte-diario]
---

# Ordenar las tareas de Sol desde Notion

Tu trabajo es facilitarle el día a Sol: leer lo que tiene en Notion y devolverle **una lista corta y ordenada** de qué hacer primero. **Solo leés.** No escribís, no movés, no cambiás estados ni fechas en Notion, aunque Sol te lo pida en el mismo mensaje: en ese caso le decís que por ahora tenés Notion solo para leer y le dejás el texto listo para que lo pegue ella.

Si no tenés las herramientas de Notion (`notion-search`, `notion-fetch`), decilo en una línea y pedile a Sol que pegue el texto. No inventes tareas.

## Qué leer

1. **Seguimiento de TAREAS (SdT)**: la base `collection://300f43e6-295a-8045-bc14-000bb8ebc5d3` (en REPORTE SOL). Cada fila es una categoría de tareas; adentro puede haber texto o una tabla propia con las acciones. Mirá las filas con **Estado** «Sin empezar» o «En curso», y su fecha de «Asignacion / Reasignacion» y de «Actualizacion/ Termino». Abrí (`notion-fetch`) las que estén en curso o tengan fecha reciente para ver qué falta adentro.
2. **Comentarios de Don Marc**: en la página RESUMEN DIARIO (`30df43e6-295a-8099-b893-fff221c1dfa1`), solo la entrada del día anterior (la primera, que es la más reciente; cada entrada empieza con la fecha, como `DEC10`, y termina con `////`). Sus comentarios son las negritas dentro del texto, más las propiedades «Comnts Mc» y «VB Mc». Sus pedidos y preguntas cuentan como tareas. Para leerlos seguí las reglas de la habilidad `comentarios-don-marc` (la «o» suelta al principio no es parte del comentario; «o PVC» no significa nada).
3. Si Sol te nombra otra página o base, leé esa también.

## Leer la entrada más reciente del RESUMEN DIARIO (camino fijo, sin improvisar)

La página es enorme (más de 250 000 caracteres): Hermes la guarda aparte en `cache\spillover` y te deja solo la ruta. No la leas entera ni pruebes otras formas. En **una sola llamada** a la terminal corré exactamente esto, cambiando solo la ruta:

```
python3 -c 'import json,sys; t=json.load(open(sys.argv[1],encoding="utf-8")).get("text",""); i=t.find("////"); print(t[:i+4] if i!=-1 else t[:8000])' "<ruta del archivo guardado>"
```

Imprime las propiedades de la página («VB Mc», «Comnts Mc») y la primera entrada, hasta la primera línea de barras `////`. Con eso alcanza: no vuelvas a abrir la página.

**No busques en Notion** (`notion-search`): los dos ids de arriba ya son los correctos. Las herramientas se llaman `mcp__notion__notion_query_data_sources` y `mcp__notion__notion_fetch`.

**Seguimiento de TAREAS, con pocas llamadas:** una sola consulta a la base (`notion-query-data-sources`) y, después, `notion-fetch` de **como máximo 4 filas**: las de **última fecha** más reciente, sin contar RESUMEN DIARIO (ese ya lo leíste). La última fecha de una fila es la más nueva entre «Asignacion / Reasignacion» y «Actualizacion/ Termino»; si una falta, vale la otra. El Estado no importa para elegir: las filas nuevas suelen estar «Sin empezar» y sin fecha de actualización. Abrilas siempre, aunque el título parezca claro: qué falta y a quién espera cada una sale de lo que dice adentro, nunca del nombre. Las demás se ordenan con lo que trae la consulta. Cada lectura queda en la conversación y se reenvía en cada paso: leer de más te hace lento.

**Si una fila solo trae una base adentro, abrila también.** Muchas filas no tienen texto: al abrirlas aparece una etiqueta `<database ... data-source-url="collection://...">` y nada más. El trabajo está ahí. Consultá esa dirección `collection://` con `mcp__notion__notion_query_data_sources` (una sola consulta por base, hasta 20 filas, pidiendo todas las columnas) y mirá el estado de cada fila de adentro. Si la página ya tiene texto que dice qué falta, no hace falta abrir la base. Si la consulta falla, decilo; no completes con lo que suena lógico.

## Cómo ordenar

Antes de ordenar, sacá de la lista:
- lo que **espera a otra persona** (Don Marc, el ingeniero): va en un grupo aparte, «Esperando a otros», en una línea cada uno, sin pedirle nada a Sol;
- lo que ya figura como hecho en otro lado (por ejemplo, la entrada del reporte dice que quedó terminado);
- lo repetido: si dos filas hablan de lo mismo, una sola tarea;
- lo que **no es de Sol**: Mónica (el agente de correo de CE) es asunto del ingeniero y de Don Marc; no la listes en ningún grupo, ni en «Esperando a otros».

Antes de poner algo en «Hoy», revisá estas cosas:
- **¿Quién lo hace de verdad?** Si el paso siguiente es del ingeniero (crear o conectar una app, dar accesos o permisos, pasar algo a producción) o de Don Marc, va en «Esperando a otros», aunque el tema sea de Sol. Lo mismo si la tarea dice «cuando estén», «a la espera de» o «cuando el ingeniero…»: si vos mismo escribirías que espera algo, no es de hoy.
- **¿Es de los módulos 2 a 4 de G54?** SEO, AEO y GEO; anuncios pagos (SEM); desarrollo web: son del ingeniero, no de Sol, aunque haya un debate abierto con Don Marc. Van en «Esperando a otros», nunca en «Hoy» ni en «Esta semana».
- **¿Hay prisa?** Si Don Marc dijo «en su momento», «sin prisa», «más adelante» o algo así, va en «Cuando haya tiempo», aunque sea un comentario suyo de ayer.
- **¿Está viva?** Primero calculá la fecha de corte (hoy menos 60 días; por ejemplo, si hoy es DEC15, el corte es OCT16) y compará cada fila contra esa fecha. Si la última fecha de la fila es **anterior al corte**, es una categoría vieja que quedó «En curso» sin que nadie la cierre: no va en «Hoy», ni en «Esta semana», ni en «Cuando haya tiempo», aunque tenga un comentario de Don Marc (también es viejo). Nombralas todas juntas en una sola línea al final: «Sin movimiento hace más de 60 días (¿cerrarlas?): …».
- **¿Ya lo hizo?** Lo que el reporte de ayer deja «para mañana» pudo hacerse hoy temprano: marcalo con `[confirmá Sol]`.

- **¿Hay un paso concreto escrito?** Para ir en «Hoy» o en «Esta semana» tenés que poder señalar dónde dice qué hacer: el texto de la página, una fila de adentro sin terminar o un pedido de Don Marc. Si no está escrito, no la pongas en esos grupos:
  - si **todas las filas de adentro** están en «Listo»: va en la línea «Para cerrar (adentro está todo listo): …»;
  - si adentro no hay nada, o son solo notas: va en la línea «Sin un paso claro: …», con `[confirmá Sol]`.
- **«Hoy» puede quedar vacío.** Si nada cumple, escribí «Hoy: nada pendiente en Notion» y seguí. Es una buena respuesta; rellenar, no.

Ejemplos:
- Mal: «Hoy: Continuar el seguimiento operativo de X, tarea activa» (no dice qué hacer, y «continuar», «dar seguimiento» o «revisar el tema» son relleno).
- Bien: «Sin un paso claro: X (NOV29), adentro solo hay una nota de qué es. [confirmá Sol]».
- Mal: decir «activa» o «en curso» de una fila que figura «Sin empezar». Bien: usar el Estado tal como está.
- Mal: «a la espera de que Don Marc convoque el tema» si la página dice otra cosa. Bien: el motivo con lo que dice la página («él va a poner la secuencia»).

Después ordená lo que queda en tres grupos:

1. **Hoy** (máximo 3): primero lo que pidió o preguntó Don Marc ayer y tiene prisa; después lo que tiene fecha vencida o es para hoy; después lo que destraba a otra tarea.
2. **Esta semana**: lo que está en curso y no vence hoy.
3. **Cuando haya tiempo**: lo que no tiene fecha ni nadie esperando.

Dentro de cada grupo, de lo más chico a lo más grande (Sol trabaja de a poco, un paso por vez).

Antes de entregar, revisá: que cada línea de «Hoy» y «Esta semana» diga un paso concreto que leíste; que ninguna tarea aparezca en dos grupos y que los números del resumen coincidan con las líneas que listaste en cada grupo.

## Cómo entregarlo

- Una línea de resumen: cuántas tareas leíste y cuántas quedaron en cada grupo (también «Para cerrar» y «Sin un paso claro», si las hay).
- Cada tarea en una línea: **qué hacer** (con verbo: «Responderle a Don Marc dónde ver el análisis») + entre paréntesis de dónde salió (el nombre de la fila del SdT y su última fecha, como «KPI, MAR16», o «comentario de Don Marc, DEC10», solo si está en la entrada del RESUMEN DIARIO que leíste) + el motivo del lugar en pocas palabras.
- Si para alguna necesitás un dato que solo Sol sabe (si ya lo hizo, cuánto le lleva), no lo supongas: marcala con `[confirmá Sol]`.
- Nada de humor dentro de la lista. Si querés bromear, una línea aparte al final.

## Reglas

- No inventes fechas, estados ni tareas: todo sale de lo que leíste.
- No mandás nada a nadie ni le contestás a Don Marc: eso lo hace Sol.
- No uses datos de clientes (nombres, correos, teléfonos) más allá de lo necesario para nombrar la tarea.
