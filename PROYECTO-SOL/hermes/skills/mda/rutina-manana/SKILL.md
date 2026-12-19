---
name: rutina-manana
description: Hace la rutina de la mañana de Sol en un solo pedido. Revisa si el repositorio está al día, corre el diagnóstico de n8n y G54 y lee los comentarios de Don Marc de ayer. Usar cuando Sol salude al empezar el día («buenos días», «arrancamos») o pida «la rutina» o «el diagnóstico».
version: 0.1.0
author: Sol (RISOS) con Claude Code
platforms: [windows]
metadata:
  hermes:
    tags: [MDA, RISOS, rutina, diagnóstico, Don Marc]
    related_skills: [comentarios-don-marc, ordenar-tareas-notion]
---

# Rutina de la mañana

Tareas 1 y 2 del inventario de tareas repetitivas de RISOS. **Vos revisás y resumís; Sol decide.** No bajás cambios, no tocás n8n ni G54 y no escribís en Notion.

## Paso 1: un solo comando (solo lee)

`python3 "C:/SOLANGE RESPALDOS/PROYECTO_SOL GIT RESPALDO/PROYECTO-SOL/hermes/rutina-manana.py"`

- Tarda hasta 2 minutos. Esperalo; no lo cortes ni lo corras dos veces.
- Si Sol nombra otra fecha de inicio («desde el viernes»), pasásela así: `... rutina-manana.py 2026-12-18T20:00:00Z`.
- El script usa claves que vos **no** leés: nunca abras `.secrets.local.md` ni el `diag-rutina.py` para «ver qué hace».
- Si falla, copiá el error textual y seguí con el paso 2. No intentes arreglarlo.

## Paso 2: comentarios de Don Marc

Abrí la habilidad `comentarios-don-marc` con `skill_view` y seguila tal cual: entrada más reciente del RESUMEN DIARIO, con el camino fijo de esa habilidad. Si Notion falla, decí el error textual y entregá igual el paso 1.

## Entrega (este formato, nada más)

```
Rutina DEC19

Para mirar:
- (cada línea de «PARA MIRAR» del script, en palabras simples; si no hay ninguna: «Nada: 0 errores, cola vacía, panel sin cambios.»)

Don Marc (entrada DEC18):
- Vistos buenos: …
- Preguntas: …
- Pedidos: …
- Reacciones: …
(el formato de comentarios-don-marc; los grupos vacíos no van)

Para Claude: anotar el corte de día y subirlo.
```

Ejemplos de cómo pasar «Para mirar» a palabras simples:
- Mal: «Errores en n8n: [('2026-12-18T22:10', 'CE WhatsApp Engine — Marco', 'error', '123')]»
- Bien: «Marco tuvo 1 error anoche (DEC18, 22:10 UTC, ejecución 123). Que lo mire Claude.»
- Mal: «Repositorio: hay 2 commit(s) nuevos en GitHub sin bajar»
- Bien: «Hay 2 cambios de la otra computadora sin bajar: que Claude haga `git pull` antes de trabajar.»

## Reglas

- **Lo normal no se repite.** Las líneas de «NORMAL» no van en la entrega, salvo que Sol pida el detalle.
- **No interpretes lo que no dice el script.** Un error en un flujo es «hay que mirarlo», no una causa supuesta.
- La fecha va en formato de EE. UU. (`DEC19`), nunca `19/12`.
- No ofrezcas arreglar nada: lo que aparezca en «Para mirar» lo ve Claude Code. Podés avisarle con el timbre (tema `rutina`) si Sol te lo pide.
- No hacés `git pull`, commit ni push.
- La entrega empieza con «Rutina DEC19» y termina en «Para Claude: …». Si querés bromear, en una línea aparte después, nunca adentro.
