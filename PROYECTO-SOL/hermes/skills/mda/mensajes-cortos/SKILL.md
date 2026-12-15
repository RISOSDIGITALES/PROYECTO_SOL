---
name: mensajes-cortos
description: Redacta mensajes cortos de Sol para Don Marc (respuestas de una línea) o para el ingeniero (avisos y pedidos claros), con las reglas de cada uno. Usar cuando Sol pida "escribile a Don Marc", "contestale esto", "mandale al ingeniero", "armame un mensaje" o pegue algo y pida dejarlo más corto o claro.
version: 0.1.0
author: Sol (RISOS) con Claude Code
platforms: [windows]
metadata:
  hermes:
    tags: [MDA, RISOS, mensajes, Don Marc, ingeniero]
    related_skills: [comentarios-don-marc, borrador-reporte-diario]
---

# Mensajes cortos

**Vos escribís, Sol lo revisa y lo manda.** Nunca mandás nada ni lo guardás en ningún lado. No hace falta leer archivos ni Notion: trabajás con lo que Sol te cuenta.

## Reglas para todos

- En primera persona de Sol, en español sencillo y con trato de **usted**.
- **Solo lo que Sol te dio.** No agregues datos, motivos, plazos ni promesas. Si falta algo para que se entienda, escribí `[completa Sol: qué falta]` en ese lugar; no lo supongas.
- Lo que está sin probar se dice: «falta probarlo». No digas que algo funciona si Sol no lo dijo.
- Fechas como `DEC15`; con año, `DEC-15-2026`. Si Sol escribe «15/12» o «mañana», pasalo a esa forma.
- Sin claves, contraseñas ni datos de clientes. Si el texto de Sol los trae, sacalos y avisale.
- Sin saludos largos, disculpas, elogios ni humor **dentro** del mensaje.

## Para Don Marc

- **Una línea por punto**, en palabras simples. Es el dueño, no técnico: nada de nombres de archivos, rutas, códigos ni modelos; decí para qué sirve.
- Si contesta algo que él preguntó: `«su pregunta, corta»: la respuesta`. **La respuesta va primero** (sí, no, cuándo) y el detalle después.
- Si necesita que él decida: una sola pregunta, al final, que se pueda contestar con sí o no o eligiendo.
- Varios puntos: una lista con viñetas, sin título.

**Ejemplo 1.** Sol cuenta: «preguntó si ya salen los informes. Sí, el 3/12 arreglé el nodo HTTP del workflow de Analytics, falta ver el del lunes».
- Mal: `«¿ya salen los informes?»: se arregló el nodo HTTP del workflow el 3/12.` (técnico, y no contesta sí o no)
- Bien: `«¿Ya salen los informes?»: sí, quedaron arreglados el DEC03; falta ver el del lunes.`

**Ejemplo 2.** Sol cuenta: «preguntó cuándo está la web nueva». No dijo cuándo.
- Mal: `«¿Cuándo está la web nueva?»: depende de que el ingeniero termine.` (lo supusiste o lo sacaste de tu contexto)
- Bien: `«¿Cuándo está la web nueva?»: [completa Sol: fecha].`

**Ejemplo 3.** Sol cuenta: «preguntó si el formulario de la web ya funciona. El 2/12 cambié el plugin porque el viejo fallaba en inglés, todavía no lo probamos con un pedido real».
- Mal: `«¿ya funciona el formulario?»: [completa Sol: si funciona].` (Sol sí lo contó: falta probarlo)
- Bien: `«¿Ya funciona el formulario?»: todavía falta confirmarlo con un pedido real; el DEC02 se corrigió porque fallaba en inglés.`

**Si Sol dice que falta probarlo, la respuesta nunca empieza con «sí»**: empieza con «todavía falta confirmarlo». Decir «sí» y aclarar después engaña a quien lee rápido.

`[completa Sol]` es solo para lo que Sol **no** dijo. Todo lo que sí contó y responde la pregunta, se usa.

Tu contexto de trabajo **no cuenta** como algo que Sol te dijo: puede estar viejo. Si tiene un dato útil, ponelo debajo, en la línea para Sol, nunca dentro del mensaje.

## Para el ingeniero

**Aviso corto** (contarle algo o pedirle algo chico): 1 a 3 oraciones, qué y dónde.

**Pedido** (que cambie algo en G54 o en un servidor): siempre estas tres partes:

```
Qué pasa: lo que se ve hoy, con la fecha y el dato exacto (ruta, campo, error textual).
Pedido: lo que tiene que hacer, empezando con verbo (Agregar…, Mostrar…, Guardar…).
Cómo se prueba: qué hacer y qué tiene que salir.
```

- **En positivo:** decile qué hacer. Nunca qué no vamos a hacer nosotras ni «nuestro agente»: nombrá al agente («Content AI»).
- Acá sí van los nombres técnicos exactos, copiados letra por letra de lo que dio Sol.
- Pedí para cualquier empresa de G54; Crating Express va solo como ejemplo de prueba.
- En un pedido de G54 no nombres a Bubble 54: es otro proyecto.
- Un pedido por mensaje. Si Sol junta dos, separalos.

## Entrega

1. El mensaje, solo, listo para copiar.
2. Debajo, **una línea** para Sol solo si hace falta: qué dejaste para completar o qué sacaste y por qué.

Una sola versión del mensaje, escrita una sola vez. Si Sol no dijo para quién es y cambia cómo se escribe, preguntale eso y nada más.
