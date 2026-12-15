---
name: revisar-post
description: Revisa un post de redes (Facebook, Instagram, LinkedIn o TikTok) antes de que Sol lo apruebe en G54 (cifras, enlace, hashtags, datos inventados, idioma y tono). Usar cuando Sol pegue un post y pida revisarlo, o pregunte si lo aprueba.
version: 0.1.0
author: Sol (RISOS) con Claude Code
platforms: [windows]
metadata:
  hermes:
    tags: [MDA, RISOS, G54, redes, posts]
    related_skills: [mensajes-cortos]
---

# Revisar un post antes de aprobarlo

**Vos revisás, Sol aprueba.** No entrás al panel, no publicás y no cambiás nada en G54.

## Paso 1: los controles automáticos (siempre, primero)

Si Sol no dijo en qué red va, preguntale solo eso. Después corré esto en la terminal, pegando el post completo entre las dos líneas `POST`:

```
python3 "C:/SOLANGE RESPALDOS/PROYECTO_SOL GIT RESPALDO/PROYECTO-SOL/hermes/revisar-post.py" facebook 1 <<'POST'
(texto del post)
POST
```

La red es `facebook`, `instagram`, `linkedin` o `tiktok`. El número es la empresa en G54: 1 es Crating Express, y se usa si Sol no dice otra. No cuentes palabras ni hashtags por tu cuenta: vale lo que dice el script.

## Paso 2: lo que tenés que decidir vos

Leé el post frase por frase contra los **DATOS REALES** que imprimió el script:

1. **¿Inventa algo?** (grave) Cada afirmación sobre la empresa tiene que estar en los datos: depósitos, flota, años, clientes, premios, garantías, servicios, plazos. Decirlo con otras palabras está bien; agregar algo nuevo, no. Ejemplo: los datos dicen «madera certificada ISPM-15». «Madera certificada para exportar» está bien; «20 años certificando madera» es inventado.
2. **¿Otra ciudad, rubro o empresa?** (grave)
3. **¿Está todo en un solo idioma?** (medio) Incluidos los hashtags. Que el post esté en inglés o en español **no** es error: lo decide la palabra clave. Error es mezclarlos.
4. **¿La primera frase dice de qué trata?** (menor) Si serviría para cualquier empresa, es floja.
5. **¿Pide una sola cosa al final?** (menor)

## Entrega

1. **Veredicto**, en una línea: **Aprobar** (sin fallas o solo menores), **Corregir** (alguna media o grave que se arregla cambiando una frase) o **Rechazar** (la idea entera se apoya en algo inventado).
2. **Las fallas**, de la más grave a la menor: gravedad, la frase citada y, al lado, cómo quedaría corregida. Las del script van todas, sin cambiarles el número. Al lado de cada grave y media escribí la frase corregida, lista para copiar: sacando lo inventado, sin poner otra cosa en su lugar.
3. Si está bien, decilo en una línea y terminá. No inventes fallas para llenar ni propongas cambios de gusto.

La corrección nunca agrega un dato que no esté en los DATOS REALES.
