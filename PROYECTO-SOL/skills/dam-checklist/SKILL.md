---
name: dam-checklist
description: Sistema de Administración de Activos Digitales (Digital Asset Strategy & Planning). Usar cuando entra un negocio nuevo (proyecto de MDA o cliente de Growth54) y hay que decidir qué activos digitales necesita, o cuando piden "plan de activos", "checklist de activos digitales", "DAM", "qué cuentas y accesos hay que crear" o "auditá los activos de <negocio>". Pide 9 datos fijos, arma un plan de 1 página en 3 prioridades usando solo el Catálogo Permitido, y deja el checklist de creación para WaltD. No crea cuentas ni gasta: todo pasa por aprobación humana.
---

# Sistema de Administración de Activos Digitales

Diseño de Don Marc (Notion, «Automatización de MDA › Agentes por construir», DEC21). Versión 0.3.0 (DEC23): suma la base común para EE. UU., la política de Google Workspace y LastPass de MDA y la entidad legal dueña (exportación de Notion del DEC23). La 0.2.1 (DEC22) se corrigió tras una prueba con Crating Express y Orison Managua.
Rol: **agente atómico** con salida fija y aprobación humana. Dueño técnico: **WaltD** (mantiene el catálogo y crea/asegura los activos). Usuario: **RISOS / Growth54** (lo corre con cada negocio nuevo).

Archivo de apoyo: `catalogo-permitido.md` (en esta carpeta). Leerlo siempre antes del paso 2.

## Paso 1 — Entrada fija (9 datos)

Pedir, en una sola pregunta, los que falten:

1. Industria
2. Productos o servicios principales
3. Público (a quién le vende)
4. Ubicación (ciudad/país y zona que atiende)
5. B2B, B2C o ambos
6. Cómo vende: local físico, a domicilio, online (uno o varios)
7. Objetivos de los próximos 90 días
8. Presupuesto mensual para herramientas y pauta (aunque sea «cero»)
9. Necesidades operativas (quién atiende, horarios, idiomas, equipo disponible)

Si el negocio ya existe en G54, tomar del perfil de empresa lo que haya y preguntar el resto **todo en una sola pregunta**, junto con la confirmación de lo tomado. Un dato cortado o dudoso cuenta como faltante.
**Datos críticos: ubicación, cómo vende y presupuesto.** Sin ellos, DETENERSE: no hay plan. Los demás pueden quedar como [SIN DATO]; el plan sale igual y lo dice en «Datos usados».

## Paso 2 — Cruce con el Catálogo Permitido

- Solo recomendar activos del catálogo (por su ID, A01…A27). Nada de inventar plataformas.
- Aplicar las reglas de cruce del catálogo. Si dos reglas chocan, gana la más frugal; si se pasa del tope de Prioridad 1, usar «Si Prioridad 1 pasa de 8 activos» del catálogo.
- Lo que el negocio ya tiene funcionando (por los datos o lo que diga la persona) va con «Ya existe — verificar» en su prioridad, no cuenta para el tope, y sus dependencias se marcan para revisar en el Paso 5 (por ejemplo, WhatsApp ya activo → revisar que A06 exista y tenga dueño = correo maestro).
- Lo que el negocio necesite y no esté en el catálogo va en una línea aparte: «Fuera del catálogo — consultar a WaltD».

## Paso 3 — Plan de 1 página (salida fija)

```
PLAN DE ACTIVOS DIGITALES — <negocio> — <fecha MMMDD>
Datos usados: <los 9, en una línea cada uno>

PRIORIDAD 1 — Obligatorios (Día 1): sin esto no se puede operar ni medir
| ID | Activo | Por qué (1 línea, ligada a los datos) | Dueño / administrador | Accesos a crear | Costo |

PRIORIDAD 2 — Crecimiento (Mes 1–3)
| … mismas columnas … |

PRIORIDAD 3 — Futuros / en pausa
| … mismas columnas … | + «cuándo retomarlo»

Fuera del catálogo: <o «ninguno»>
Costo mensual estimado de Prioridad 1: <categorías, sin cifras inventadas>
Entidad legal dueña: <nombre, o «falta confirmar»>
Pendiente de aprobación por: <una persona con nombre: Sol, Silvia o Walter>
```

Reglas de la salida:
- El dueño de cada activo es el **negocio**: su entidad legal (regla 15) y, en cada cuenta, el correo maestro; nunca una persona del equipo. Administradores: el responsable del negocio + WaltD (los dos, cuando el activo pide «2 administradores»).
- Costos solo como Gratis / Bajo / Medio-Alto, con «[VERIFICAR PRECIO VIGENTE]» en lo pago.
- Máximo 8 activos en Prioridad 1. Si salen más, el plan está mal: recortar.

## Paso 4 — Checklist de creación y registro (solo después de la aprobación)

Cuando una persona (Sol, Silvia o Walter) aprueba el plan, generar el checklist para WaltD en este orden de creación: A01 → A16 → A02 → A03 / A04 → A06 → redes (A07 a A12) → A13 / A14 → A23 / A24 / A25 → el resto. Lo que «Ya existe» no se crea: va al final como «verificar».

```
[ ] A01 Correo maestro — creado · 2FA activo · recuperación puesta · guardado en LastPass
[ ] A16 Bóveda LastPass — carpeta del negocio · acceso de emergencia definido
[ ] …
```

Por cada activo, 4 casillas: **creado**, **dueño = correo maestro**, **guardado en LastPass**, **registrado en Notion** (base «Assets/Activos Digitales», o el registro que use el proyecto).
El registro en Notion lo hace la automatización o la persona: la skill solo lo propone, no escribe sin el sí.

## Paso 5 (opcional) — Auditoría de lo que ya existe

Si el negocio ya tiene activos (por ejemplo, Crating Express), antes del plan revisar el registro existente y marcar cada activo con ✅ cumple · ⚠️ incompleto · ❌ falta, en estos puntos:
nombre claro · clasificado (proyecto, tipo, uso, y el tipo cuadra con el modelo de IA) · archivo o enlace que abre · estado vigente (sin duplicados activos) · fechas · origen y derechos de uso comercial · trazabilidad IA (modelo, semilla o prompt) · sensibilidad marcada · segunda copia.
Lo que ya existe y cumple se marca «Ya existe» en el plan en vez de recomendarse de nuevo.
Si aparecen claves o tokens en el registro: ❌ grave, avisar de inmediato y no copiarlos en la respuesta.

## Frenos (no negociables)

- No crea cuentas, no compra, no publica, no escribe en Notion ni en G54 sin el sí de una persona.
- No da cifras de precios ni promete resultados.
- Nada de inversiones personales: fuera de alcance.
- En español, fechas en formato EE. UU. (DEC22).
