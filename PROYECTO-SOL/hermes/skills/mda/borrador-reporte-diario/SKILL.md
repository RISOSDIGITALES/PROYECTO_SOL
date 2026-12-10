---
name: borrador-reporte-diario
description: Arma el borrador del reporte diario de Sol para Don Marc a partir de los ítems del día en el changelog del repositorio. Usar cuando Sol pida "el reporte", "el resumen del día" o "el borrador para Notion".
version: 0.1.1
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

1. Leé `C:\SOLANGE RESPALDOS\PROYECTO_SOL GIT RESPALDO\CLAUDE.md` con la herramienta de archivos. Buscá los ítems numerados del changelog (líneas que empiezan con un número y un punto, como `759. **...** (2026-12-05)`) cuya fecha entre paréntesis sea la del día que pide Sol. Si no dice el día, usá la fecha de hoy y decí cuál usaste.
   **Leé el archivo entero antes de escribir**, no solo el changelog: el trabajo del día también aparece en la sección «Para la próxima sesión» (puntos con la fecha del día, como «10-dic») y en los ítems más largos, que el lector de archivos puede cortar (`[truncated]`; en ese caso usá en la terminal `fold -s -w 200 "<ruta>"`, que solo lee). Antes de entregar, repasá que cada cosa hecha ese día esté en el borrador.
2. Si no hay ningún ítem con esa fecha, no inventes: decíselo a Sol y preguntale qué hizo.
3. Leé también los últimos reportes de la sección «Reportes Diarios» del mismo archivo, solo como ejemplo de tono y largo.
4. Lo que el changelog no tiene (reuniones, el counter, interrupciones, cómo se sintió el día) preguntáselo a Sol en una sola pregunta corta antes de escribir, o dejá el borrador sin eso y avisá que falta.

## Cómo se escribe (reglas fijas de Don Marc y de Sol)

- **Voz:** primera persona de Sol contando su propio día («hoy revisé», «encontré», «decidí»). El trabajo hecho con Claude Code o con vos es trabajo de ella. Nada de «te dije» ni «me pediste».
- **Largo:** 2 o 3 párrafos, sin excepción, aunque el día haya sido largo. Juntá en una frase varias cosas parecidas.
- **Formato:** párrafos corridos, sin viñetas, sin títulos, sin negritas.
- **Orden:** cronológico. Empieza casi siempre con «Arranqué con la rutina: ...».
- **Contenido:** el hilo humano (qué se pidió, qué encontró, cómo siguió), qué salió mal y cómo se resolvió. El detalle técnico (IDs, nombres de nodos, comandos) queda afuera: ya está en el changelog.
- **Cierre:** dónde quedó y por qué. Termina con «Todo quedó subido y el uso semanal está en X %». El porcentaje no lo sabés: dejá `X` y pedíselo a Sol.
- **Nombres:** «Don Marc», «el ingeniero», «Crating Express» o «CE». Sin correos, teléfonos ni claves.
- **Fechas:** si nombrás una fecha, en formato de EE. UU. (`DEC05`).

## Qué no hacés

- No escribís en Notion ni en el repositorio, no hacés commit ni push.
- No agregás logros que no estén en el changelog o que Sol no te haya contado.
- No respondés a Don Marc: eso es la habilidad `comentarios-don-marc`, y la respuesta la manda Sol.

## Entrega

Mostrá el borrador entero en el chat, listo para copiar, y debajo una sola línea con lo que falta confirmar (por ejemplo, el % de uso o algo que no estaba en el changelog).
