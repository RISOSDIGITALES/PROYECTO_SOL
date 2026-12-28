---
name: dam-checklist
description: Sistema de Administración de Activos Digitales (Digital Asset Strategy & Planning). Usar cuando entra un negocio nuevo (proyecto de MDA o cliente de Growth54) y hay que decidir qué activos digitales necesita, o cuando piden "plan de activos", "checklist de activos digitales", "DAM", "qué cuentas y accesos hay que crear" o "auditá los activos de <negocio>". Pide 9 datos fijos, arma un plan de 1 página en 3 prioridades usando solo el Catálogo Permitido, y deja el checklist de creación para WaltD. No crea cuentas ni gasta: todo pasa por aprobación humana.
---

# Sistema de Administración de Activos Digitales

Diseño de Don Marc (Notion, «Automatización de MDA › Agentes por construir», DEC21). Versión 0.3.2 (DEC28): la bóveda (A16) nunca es una suscripción paga de LastPass, decisión de Don Marc del DEC28; en MDA va en la bóveda que MDA ya tiene. La 0.3.1 (DEC24) precisó la redacción precisada tras una segunda prueba con Crating Express y un cliente ficticio de G54, para que dos personas con los mismos datos armen el mismo plan. La 0.3.0 (DEC23) sumó la base común para EE. UU., la política de Google Workspace y LastPass de MDA y la entidad legal dueña (exportación de Notion del DEC23). La 0.2.1 (DEC22) se corrigió tras una prueba con Crating Express y Orison Managua.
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

Y 3 preguntas de contexto que usan las reglas: **¿proyecto de MDA o cliente de Growth54?** (regla 13), **entidad legal dueña** (regla 15) y **qué activos digitales tiene hoy** (lista; lo que no nombre se toma como nuevo).

Si el negocio ya existe en G54, tomar del perfil de empresa lo que haya y preguntar el resto **todo en una sola pregunta**, junto con la confirmación de lo tomado. Un dato cortado o dudoso cuenta como faltante.
**Datos críticos: ubicación, cómo vende y presupuesto.** Sin ellos, DETENERSE: no hay plan. Los demás pueden quedar como [SIN DATO]; el plan sale igual y lo dice en «Datos usados».

## Paso 1b — Auditoría de lo que ya existe (obligatoria si el negocio ya opera)

Si el negocio ya tiene activos (por ejemplo, Crating Express), antes del plan revisar el registro existente (o, si no hay registro, lo que diga la persona) y marcar cada activo con ✅ cumple · ⚠️ incompleto · ❌ falta.
**Cuentas** (redes, dominio, correo, perfiles, herramientas): dueño = correo maestro · 2 administradores · 2FA activo · guardada en la bóveda (A16). Si el dueño hoy es otra cuenta, anotar la tarea «transferir propiedad a A01».
**Archivos** (logos, fotos, videos, música, piezas hechas con IA): nombre claro · clasificado (proyecto, tipo, uso, y el tipo cuadra con el modelo de IA) · archivo o enlace que abre · estado vigente (sin duplicados activos) · fechas · origen y derechos de uso comercial · trazabilidad IA (modelo, semilla o prompt) · sensibilidad marcada · segunda copia.
Todo lo que existe, cumpla o no, se marca «Ya existe — verificar» en el plan (con sus ⚠️) en vez de recomendarse de nuevo. Lo que no se puede confirmar (no hay registro ni la persona lo sabe) se marca «Verificar si existe».
Si aparecen claves o tokens en el registro: ❌ grave, avisar de inmediato y no copiarlos en la respuesta.

## Paso 2 — Cruce con el Catálogo Permitido

- Solo recomendar activos del catálogo (por su ID, A01…A27). Nada de inventar plataformas.
- Leer primero las **Definiciones** del catálogo y aplicar las reglas de cruce. Si dos reglas chocan, gana la de menor costo, salvo las reglas 1 y 9, que nunca ceden; si se pasa del tope de Prioridad 1, usar «Si Prioridad 1 pasa de 8 activos» del catálogo.
- Tres estados: **nuevo**, **Ya existe — verificar** (existe, cumpla o no) y **Verificar si existe** (la persona dijo que no sabe). Solo lo nuevo va en las tablas de prioridad y cuenta para el tope; lo existente y lo dudoso van en el bloque «Ya existe» de la salida, una línea por activo. Si lo dudoso resulta no existir, entra como nuevo en la prioridad que le toque. Las dependencias de lo existente se revisan igual (por ejemplo, WhatsApp ya activo → revisar que A06 exista y tenga dueño = correo maestro).
- Lo que el negocio necesite y no esté en el catálogo va en una línea aparte: «Fuera del catálogo — consultar a WaltD».

## Paso 3 — Plan de 1 página (salida fija)

```
PLAN DE ACTIVOS DIGITALES — <negocio> — <fecha MMMDD>
Datos usados: <los 9, en una línea cada uno>

Dueño de todos los activos: <entidad legal> (cuenta = correo maestro) · Administradores: <responsable del negocio> + WaltD

PRIORIDAD 1 — Obligatorios (Día 1): sin esto no se puede operar ni medir
| ID | Activo | Por qué (1 línea, ligada a los datos y la regla) | Accesos a crear | Costo |

PRIORIDAD 2 — Crecimiento (Mes 1–3)
| … mismas columnas … |

PRIORIDAD 3 — Futuros / en pausa
| … mismas columnas … | + «cuándo retomarlo»

YA EXISTE — una línea por activo: ID · activo · ya existe — verificar / verificar si existe · ⚠️ a resolver (por ejemplo, «transferir propiedad a A01»)

Fuera del catálogo: <o «ninguno»>
Costo de Prioridad 1 (solo lo nuevo): <categorías, sin cifras inventadas>
Costo recurrente de lo que ya existe: <categorías; avisar si choca con el presupuesto>
Entidad legal dueña: <nombre, o «falta confirmar»>
Pendiente de aprobación por: <una persona con nombre: Sol, Silvia o Walter>
```

Reglas de la salida:
- El dueño de cada activo es el **negocio**: su entidad legal (regla 15) y, en cada cuenta, el correo maestro; nunca una persona del equipo. Va una sola vez arriba de las tablas; si un activo es la excepción, se dice en su fila.
- Costos solo como Gratis / Bajo / Medio-Alto (las mismas del catálogo), con «[VERIFICAR PRECIO VIGENTE]» en lo pago.
- Máximo 8 lugares **nuevos** en Prioridad 1 (un paquete del catálogo cuenta como 1). Si salen más, el plan está mal: recortar.

## Paso 4 — Checklist de creación y registro (solo después de la aprobación)

Cuando una persona (Sol, Silvia o Walter) aprueba el plan, generar el checklist para WaltD en este orden de creación: A01 → A16 → A17 → A02 → A03 / A04 → A06 → redes (A07 a A12) → A05 → A23 / A24 (importando de A05) → A13 / A14 → A25 (importando de A14) → el resto. A01 se anota en la bóveda apenas existe A16. Lo que «Ya existe» no se crea: va al final como «verificar», con su tarea «transferir propiedad a A01» si la tiene.

Por cada activo, 4 casillas fijas: **creado**, **dueño = correo maestro** (en A01: dueño = entidad legal), **guardado en la bóveda (A16)**, **registrado en Notion** (base «Assets/Activos Digitales», o el registro que use el proyecto); y en la misma línea, lo extra que pida su columna «Accesos» del catálogo.

```
[ ] A01 Correo maestro — creado · dueño = entidad legal · guardado en la bóveda · registrado en Notion · extra: 2FA, recuperación
[ ] A16 Bóveda de contraseñas — creado · dueño = correo maestro · guardado en la bóveda · registrado en Notion · extra: carpeta con WaltD, acceso de emergencia
[ ] …
```
El registro en Notion lo hace la automatización o la persona: la skill solo lo propone, no escribe sin el sí.

## Frenos (no negociables)

- No crea cuentas, no compra, no publica, no escribe en Notion ni en G54 sin el sí de una persona.
- No da cifras de precios ni promete resultados.
- Nada de inversiones personales: fuera de alcance.
- En español, fechas en formato EE. UU. (DEC22).
