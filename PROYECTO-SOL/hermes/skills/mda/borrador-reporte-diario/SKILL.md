---
name: borrador-reporte-diario
description: Arma el borrador del reporte diario de Sol para Don Marc a partir de los ítems del día en el changelog del repositorio. Usar cuando Sol pida "el reporte", "el resumen del día" o "el borrador para Notion".
version: 0.2.0
author: Sol (RISOS) con Claude Code
platforms: [windows]
metadata:
  hermes:
    tags: [MDA, RISOS, reporte, Notion]
    related_skills: [comentarios-don-marc]
---

# Borrador del reporte diario

Tarea 3 del inventario de tareas repetitivas de RISOS. **Vos armás el borrador; Sol lo corrige y lo pega en Notion.** Nunca lo guardás en ningún archivo ni lo publicás.

## De dónde sale

1. Corré en la terminal **un solo comando** (solo lee), con la fecha que pide Sol; sin fecha, usa la de hoy:
   `python3 "C:/SOLANGE RESPALDOS/PROYECTO_SOL GIT RESPALDO/PROYECTO-SOL/hermes/leer-dia.py" 2026-12-15`
   Te da los ítems del día, los pendientes que nombran esa fecha y el último reporte como ejemplo de tono. **No abras el CLAUDE.md**: es enorme y con eso alcanza.
2. Si dice «0» ítems, no inventes: decíselo a Sol y preguntale qué hizo.
3. **Leé todos los ítems antes de escribir: los últimos corrigen a los primeros.** Si un ítem posterior cambia o deja de lado algo anterior («Dejado de lado», «Desde el ítem…», «corregido»), contá solo cómo quedó al final; si vale la pena, agregá que se probó otra cosa antes. El motivo de cada cambio es el que dice el ítem, no uno supuesto.
4. Antes de entregar, hacé la lista de números de ítem y repasá uno por uno: cada uno tiene que estar en el borrador, aunque sea en media frase junto a otros. Lo que se probó y lo que falta probar no se mezclan: no digas que algo funciona si el ítem dice que falta confirmarlo.
5. Lo que el changelog no tiene (reuniones, el counter, interrupciones, cómo se sintió el día) preguntáselo a Sol en una sola pregunta corta antes de escribir, o dejá el borrador sin eso y avisá que falta.

## Cómo se escribe (reglas fijas de Don Marc y de Sol)

- **Voz:** primera persona de Sol contando su propio día («hoy revisé», «encontré», «decidí»). El trabajo hecho con Claude Code o con vos es trabajo de ella. Nada de «te dije» ni «me pediste».
- **Largo:** 2 o 3 párrafos, sin excepción, aunque el día haya sido largo. Juntá en una frase varias cosas parecidas.
- **Formato:** párrafos corridos, sin viñetas, sin títulos, sin negritas.
- **Orden:** cronológico. Empieza casi siempre con «Arranqué con la rutina: ...».
- **Contenido:** el hilo humano (qué se pidió, qué encontró, cómo siguió), qué salió mal y cómo se resolvió. El detalle técnico (IDs, nombres de nodos, comandos) queda afuera: ya está en el changelog.
- **Cierre:** dónde quedó y por qué. Termina con «Todo quedó subido y el uso semanal está en X %». El porcentaje no lo sabés: pedíselo a Claude con el timbre (tema `uso`, ver «Cómo avisarle a Claude Code» en tu contexto). Si no está escuchando, dejá `X` y pedíselo a Sol.
- **Nombres:** «Don Marc», «el ingeniero», «Crating Express» o «CE». Sin correos, teléfonos ni claves.
- **Fechas:** si nombrás una fecha, en formato de EE. UU. (`DEC05`).

## Líneas para Don Marc (al final, después del cierre)

- Van aparte del texto, con viñeta, **una línea por punto**: la pregunta o el tema entre comillas y la respuesta. Esto no acorta el reporte.
- Solo si hay algo que responderle: una pregunta suya que figura en los ítems del día **sin responder**, o una línea que los pendientes marquen como aprobada por Sol. Las aprobadas se copian **tal cual**, sin cambiar una palabra.
- Si los ítems dicen «respondido» o «cerrado», no se repite. Si no hay nada, no pongas esta parte.

## Qué no hacés

- No escribís en Notion ni en el repositorio, no hacés commit ni push.
- No agregás logros que no estén en el changelog o que Sol no te haya contado.
- No respondés a Don Marc: eso es la habilidad `comentarios-don-marc`, y la respuesta la manda Sol. Acá solo van las líneas cortas de arriba.

## Entrega

Mostrá el borrador entero en el chat, listo para copiar, y debajo una sola línea con lo que falta confirmar (por ejemplo, el % de uso o algo que no estaba en el changelog).
